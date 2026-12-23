#!/usr/bin/env python3
"""baseline_drift.py - a claim carries the conditions it was true under (owner request, voice call 2026-12-19).
Python 3 stdlib only; no network; runs on a phone.
written by: Claude (claude-opus-5-5) · baseline-drift check · 2026-12-19 · co-authored, CC0

A claim was read under some conditions: a place, a time, a temperature band, who was on the road. When the conditions
move, the claim may no longer hold, even though nobody changed the claim. The worked case (owner, voice call
2026-12-19, as relayed, paraphrase): recalibrating on the road in 2020 when pedestrians appeared on freeways and
overpasses. The baseline "nobody walks there" was never written down as a condition; it was carried silently.

Each claim record carries its conditions. A current observation is compared against them:

  per condition   HOLDS     reading inside the stated range / equal to the stated state
                  SHIFTED   reading outside the range / a different state
                  UNREAD    no current reading for it (VOID, never counted as HOLDS)
  per claim       HOLDS        every condition read and inside its baseline
                  DRIFTED      a condition SHIFTED, or a variable the claim never carried was noticed (NEW_VARIABLE):
                               re-check the claim before leaning on it
                  PARTIAL      nothing shifted, some conditions UNREAD
                  UNANCHORED   the claim carries no conditions at all: it cannot be checked, which is itself the finding
  extra flags     PLACE_SHIFT        the observation is from a different place than the claim's baseline
                  STALE_UNREAD       older than its own recheck interval with conditions left UNREAD
                  NEW_VARIABLE:x     the observer marked a reading notable and the claim never carried x

Range: [lo, hi] (null for an open end). State: "value" or ["allowed", "values"]. Dates: YYYY, YYYY-MM or YYYY-MM-DD.
Every reading carries a tag (OBSERVED / DERIVED / PROPOSED) and a source; a reading without a source is flagged.

usage:
  python3 baseline_drift.py check CLAIM.json OBS.json [--json]      one claim (or {"claims": [...]}) vs observation
  python3 baseline_drift.py scan LEDGER.jsonl OBS.json [--json]     every claim in a JSON Lines ledger
exit: 0 HOLDS / 1 DRIFTED / 3 PARTIAL or UNANCHORED / 2 usage
"""
import argparse
import datetime as dt
import json
import sys

TAGS = ("OBSERVED", "DERIVED", "PROPOSED")


def parse_date(s):
    if not s:
        return None
    parts = str(s).split("-")
    try:
        y = int(parts[0])
        m = int(parts[1]) if len(parts) > 1 else 1
        d = int(parts[2][:2]) if len(parts) > 2 else 1
        return dt.date(y, m, d)
    except (ValueError, IndexError):
        return None


def compare(cond, reading):
    """-> HOLDS / SHIFTED, with a note"""
    val = reading.get("value")
    if "range" in cond:
        lo, hi = (cond["range"] + [None, None])[:2]
        try:
            v = float(val)
        except (TypeError, ValueError):
            return "SHIFTED", f"reading {val!r} is not a number for a range condition"
        if (lo is not None and v < lo) or (hi is not None and v > hi):
            return "SHIFTED", f"{v} outside [{lo}, {hi}]"
        return "HOLDS", f"{v} inside [{lo}, {hi}]"
    allowed = cond.get("state")
    allowed = allowed if isinstance(allowed, list) else [allowed]
    norm = [str(x).strip().lower() for x in allowed]
    if str(val).strip().lower() in norm:
        return "HOLDS", f"{val} = baseline"
    return "SHIFTED", f"{val} (baseline {', '.join(str(x) for x in allowed)})"


def check(claim, obs):
    flags = []
    readings = {}
    for r in obs.get("readings") or []:
        readings.setdefault(r.get("var"), r)
        if r.get("tag") not in TAGS:
            flags.append(f"READING_UNTAGGED:{r.get('var')}")
        if not r.get("source"):
            flags.append(f"READING_NO_SOURCE:{r.get('var')}")
    conds = claim.get("conditions") or []
    rows = []
    for c in conds:
        var = c.get("var")
        if var not in readings:
            rows.append({"var": var, "status": "UNREAD", "note": "no current reading (VOID)"})
            continue
        st, note = compare(c, readings[var])
        rows.append({"var": var, "status": st, "note": note, "source": readings[var].get("source", "VOID"),
                     "tag": readings[var].get("tag", "VOID")})
    carried = {c.get("var") for c in conds}
    new_vars = [r for v, r in readings.items() if r.get("notable") and v not in carried]
    for r in new_vars:
        flags.append(f"NEW_VARIABLE:{r.get('var')}")
    cw, ow = claim.get("where"), obs.get("where")
    if cw and ow and str(cw).strip().lower() != str(ow).strip().lower():
        flags.append("PLACE_SHIFT")
    a, b = parse_date(claim.get("as_of")), parse_date(obs.get("as_of"))
    age = (b - a).days if a and b else None
    if not claim.get("as_of"):
        flags.append("AS_OF_VOID")
    unread = [r for r in rows if r["status"] == "UNREAD"]
    rc = claim.get("recheck_days")
    if rc is not None and age is not None and age > rc and unread:
        flags.append("STALE_UNREAD")

    if not conds:
        verdict = "DRIFTED" if new_vars else "UNANCHORED"
    elif any(r["status"] == "SHIFTED" for r in rows) or new_vars:
        verdict = "DRIFTED"
    elif unread:
        verdict = "PARTIAL"
    else:
        verdict = "HOLDS"
    if not conds:
        flags.insert(0, "CONDITIONS_MISSING")
    return {"claim_id": claim.get("claim_id", "VOID"), "claim": claim.get("claim", "VOID"), "verdict": verdict,
            "as_of": claim.get("as_of", "VOID"), "observed": obs.get("as_of", "VOID"), "age_days": age,
            "conditions": rows, "new_variables": [{"var": r.get("var"), "value": r.get("value"),
                                                   "source": r.get("source", "VOID")} for r in new_vars],
            "flags": flags}


EXIT = {"HOLDS": 0, "DRIFTED": 1, "PARTIAL": 3, "UNANCHORED": 3}


def exit_code(results):
    """a finding (1) outranks an incomplete read (3): findings are never hidden behind a gap"""
    codes = {EXIT[r["verdict"]] for r in results}
    if not results:
        return 2
    return 1 if 1 in codes else (3 if 3 in codes else 0)


def render(res):
    out = [f"BASELINE DRIFT {res['claim_id']}: {res['verdict']}", f"  claim: {res['claim']}",
           f"  baseline as of {res['as_of']}; observation {res['observed']}"
           + (f" ({res['age_days']} days later)" if res["age_days"] is not None else "")]
    for r in res["conditions"]:
        out.append(f"  {r['status']:8s} {r['var']}: {r['note']}" +
                   (f"  [{r['tag']}, {r['source']}]" if r["status"] != "UNREAD" else ""))
    for n in res["new_variables"]:
        out.append(f"  NEW      {n['var']} = {n['value']}  [{n['source']}] - the claim never carried this condition")
    if res["flags"]:
        out.append(f"  flags: {', '.join(res['flags'])}")
    if res["verdict"] == "DRIFTED":
        out.append("  re-check the claim under the conditions now holding before leaning on it")
    elif res["verdict"] == "UNANCHORED":
        out.append("  the claim carries no conditions: ask what it was true under before using it")
    return "\n".join(out)


def _load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _claims(data):
    if isinstance(data, dict) and "claims" in data:
        return data["claims"]
    return data if isinstance(data, list) else [data]


def load_ledger(path):
    out = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#"):
                out.append(json.loads(line))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description="claims carry their conditions; flag them when conditions move")
    sub = ap.add_subparsers(dest="cmd")
    c = sub.add_parser("check")
    c.add_argument("claim")
    c.add_argument("obs")
    c.add_argument("--json", action="store_true")
    s = sub.add_parser("scan")
    s.add_argument("ledger")
    s.add_argument("obs")
    s.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    if a.cmd not in ("check", "scan"):
        ap.print_usage(sys.stderr)
        return 2
    try:
        claims = _claims(_load(a.claim)) if a.cmd == "check" else load_ledger(a.ledger)
        obs = _load(a.obs)
        if isinstance(obs, dict) and "observation" in obs:
            obs = obs["observation"]
    except (OSError, ValueError) as e:
        print(f"cannot read input: {e}", file=sys.stderr)
        return 2
    results = [check(cl, obs) for cl in claims]
    if a.json:
        print(json.dumps(results, indent=2))
    else:
        print("\n\n".join(render(r) for r in results))
    return exit_code(results)


if __name__ == "__main__":
    sys.exit(main())
