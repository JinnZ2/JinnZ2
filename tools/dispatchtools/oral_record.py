#!/usr/bin/env python3
"""oral_record.py - read an oral account as instrument readings, not as a story (owner request, voice 2026-12-19).
Python 3 stdlib only; no network; runs on a phone.
written by: Claude (claude-opus-5-5) · oral-record decoder · 2026-12-19 · co-authored, CC0

Owner, voice call 2026-12-19 (as relayed): "you have to know the animal's behaviors and what they eat and their cycles
before the story makes any sense into a decompressed format", and: if it were just a story, it would not have use
enough to be carried generation to generation. Her request on the same call: tools "for AIs to at least know
something else exists".

An account names agents (animals, the sky), what each did, and when, relative to an anchor. Each behaviour is a
reading on an instrument: the agent's own baseline (what it eats, where it ranges, its cycles, what it avoids).
A reading only means something against a baseline, so the decoder asks for one per agent and never reads past
a missing one.

  per reading   NORMAL            inside the agent's baseline on that axis (0)
                SHIFT             outside it (1)
                AVOIDANCE_BROKEN  the agent went toward a thing its baseline avoids (2)
                VOID              no baseline for the agent, or none on that axis
  per account   DECODED           readings scored, at least one driver class inferred
                NO_DEVIATION      every reading NORMAL: a baseline record, still a record
                PARTIAL           some readings VOID; what could be scored is reported
                VOID_NO_BASELINE  no baseline supplied: the account cannot be read yet. This is never "myth"

Driver classes, inferred from the pattern of readings (rules PROPOSED, DERIVED by Claude; extend per record):
  GUILD_ENTRY     an agent broke avoidance of a predator (moved into its ground, tracked it, competed with it)
  PREY_RESPONSE   an agent the record lists as prey shifted after the predator side changed
  CASCADE         GUILD_ENTRY and PREY_RESPONSE in one account: the food web was rearranged
  DISPLACEMENT    two or more agents shifted range: something moved several species (upstream driver VOID
                  unless the account names it)
  TIME_ANCHOR     a sky event or season marker dates the readings; not a driver unless a reading names it as cause
A consequence the account links to its readings is carried as a WARNING, with its leading readings: anyone who sees
the same leading readings can expect the same consequence. Retellings by outsiders are compared reading by reading:
what they dropped is READING_LOSS.

Not done here: no reading of what the account means to the people who carry it; no claim that a candidate date is
the date (it stays PROPOSED until the carriers or a dated record confirm it); no word coined for a gap.

usage:  python3 oral_record.py ACCOUNT.json [--json]       one account, or {"accounts": [...]}
exit:   0 DECODED or NO_DEVIATION / 1 PARTIAL / 3 VOID_NO_BASELINE / 2 usage
"""
import argparse
import json
import re
import sys

SCORE = {"NORMAL": 0, "SHIFT": 1, "AVOIDANCE_BROKEN": 2}
TOWARD_AXES = ("association", "competition", "range")  # axes where the value can be a thing the agent avoids
LABEL_WORDS = re.compile(r"\b(myth|myths|mythical|legend|legends|folklore|fable|just a story|folk tale)\b", re.I)


def _norm(x):
    return str(x).strip().lower()


def score_reading(r, baselines):
    """-> (status, note)"""
    agent = r.get("agent")
    base = baselines.get(agent)
    if not isinstance(base, dict):
        return "VOID", f"no baseline for {agent}"
    axis, val = r.get("axis"), r.get("value")
    avoids = [_norm(a) for a in base.get("avoids") or []]
    if axis in TOWARD_AXES and _norm(val) in avoids:
        return "AVOIDANCE_BROKEN", f"{agent} went toward {val}, which its baseline avoids"
    key = {"association": "associates", "competition": "competes_with", "timing": "cycles"}.get(axis, axis)
    if key not in base:
        return "VOID", f"baseline for {agent} has no '{key}'"
    allowed = base[key] if isinstance(base[key], list) else [base[key]]
    if _norm(val) in [_norm(a) for a in allowed]:
        return "NORMAL", f"{val} is inside the baseline {key}"
    return "SHIFT", f"{val} is outside the baseline {key} ({', '.join(str(a) for a in allowed) or 'none'})"


def _order(readings, anchors):
    """position of each reading: anchors first, then follow 'after' links; unknown links keep file order"""
    pos = {a.get("id"): i for i, a in enumerate(anchors)}
    base = len(anchors)
    out = {}
    for i, r in enumerate(readings):
        after = r.get("after")
        p = base + i
        if after in pos:
            p = max(p, pos[after] + 1)
        if after in out:
            p = max(p, out[after] + 1)
        out[r.get("id")] = p
        pos[r.get("id")] = p
    return out


def decode(acc):
    flags = []
    baselines = acc.get("baselines") or {}
    anchors = acc.get("anchors") or []
    readings = acc.get("readings") or []
    if not readings:
        flags.append("NO_READINGS")
    for name, b in baselines.items():
        if isinstance(b, dict) and (not b.get("tag") or not b.get("source")):
            flags.append(f"BASELINE_UNSOURCED:{name}")
    rows = []
    for r in readings:
        st, note = score_reading(r, baselines)
        rows.append({"id": r.get("id", "?"), "agent": r.get("agent", "VOID"), "axis": r.get("axis", "VOID"),
                     "observed": r.get("observed", r.get("value", "VOID")), "status": st, "score": SCORE.get(st),
                     "note": note, "after": r.get("after")})
    order = _order(readings, anchors)
    by_id = {x["id"]: x for x in rows}

    drivers = []
    guild = [x for x in rows if x["status"] == "AVOIDANCE_BROKEN"]
    predator_side = {x["agent"] for x in guild}
    for x in guild:
        drivers.append({"class": "GUILD_ENTRY", "by": [x["id"]],
                        "note": f"{x['agent']} broke avoidance: {x['observed']}"})
    prey = []
    for x in rows:
        base = baselines.get(x["agent"]) or {}
        prey_of = [_norm(p) for p in base.get("prey_of") or []] if isinstance(base, dict) else []
        if x["status"] in ("SHIFT", "AVOIDANCE_BROKEN") and prey_of and x["agent"] not in predator_side:
            later = not guild or any(order.get(x["id"], 0) > order.get(g["id"], 0) for g in guild)
            if later:
                prey.append(x)
    for x in prey:
        drivers.append({"class": "PREY_RESPONSE", "by": [x["id"]],
                        "note": f"{x['agent']} (prey) shifted: {x['observed']}"})
    if guild and prey:
        drivers.append({"class": "CASCADE", "by": [g["id"] for g in guild] + [p["id"] for p in prey],
                        "note": "a competitor entered the predator side and the prey changed after it: "
                                "the food web was rearranged"})
    ranged = sorted({x["agent"] for x in rows if x["axis"] == "range" and x["status"] in ("SHIFT",
                                                                                          "AVOIDANCE_BROKEN")})
    if len(ranged) >= 2:
        drivers.append({"class": "DISPLACEMENT", "by": [x["id"] for x in rows if x["agent"] in ranged
                                                        and x["axis"] == "range"],
                        "note": f"{', '.join(ranged)} shifted range; upstream driver "
                                f"{acc.get('upstream_driver') or 'VOID (the account as given does not name it)'}"})
    for a in anchors:
        cause = [x["id"] for x in readings if a.get("id") in (x.get("caused_by") or [])]
        cand = a.get("candidate") or {}
        cand_txt = (" ".join(str(v) for v in (cand.get("event"), cand.get("date")) if v) +
                    f" [{cand.get('tag', 'VOID')}]") if cand else "VOID"
        drivers.append({"class": "TIME_ANCHOR" if not cause else "ANCHOR_AS_CAUSE", "by": [a.get("id", "?")],
                        "note": f"{a.get('text', 'VOID')}; candidate: {cand_txt}"})

    warnings = []
    for c in acc.get("consequences") or []:
        links = [i for i in c.get("links") or [] if i in by_id]
        scored = [by_id[i] for i in links if by_id[i]["status"] != "VOID"]
        lead = sorted((x for x in rows if x["status"] in ("SHIFT", "AVOIDANCE_BROKEN")),
                      key=lambda x: order.get(x["id"], 0))[:2]
        warnings.append({"id": c.get("id", "?"), "text": c.get("text", "VOID"),
                         "linked_readings": links, "scored_links": len(scored),
                         "leading_readings": [x["id"] for x in lead],
                         "status": "WARNING" if scored else "WARNING_UNREAD"})

    losses = []
    for rt in acc.get("retellings") or []:
        kept = set(rt.get("kept") or [])
        dropped = [x["id"] for x in rows if x["id"] not in kept]
        cons_kept = [c.get("id") for c in acc.get("consequences") or [] if c.get("id") in kept]
        losses.append({"who": rt.get("who", "VOID"), "as": rt.get("as", "VOID"), "kept": sorted(kept),
                       "dropped": dropped, "consequence_kept": bool(cons_kept),
                       "note": "the retelling keeps the characters and drops the readings" if dropped else
                               "no reading dropped"})

    scored = [x for x in rows if x["status"] != "VOID"]
    void = [x for x in rows if x["status"] == "VOID"]
    if not baselines:
        verdict = "VOID_NO_BASELINE"
    elif void and not scored:
        verdict = "VOID_NO_BASELINE"
    elif void:
        verdict = "PARTIAL"
    elif any(x["status"] != "NORMAL" for x in rows):
        verdict = "DECODED"
    else:
        verdict = "NO_DEVIATION"
    label_text = " ".join([acc.get("label", "")] + [rt.get("as", "") + " " + rt.get("text", "")
                                                    for rt in acc.get("retellings") or []])
    labels = sorted({m.group(0).lower() for m in LABEL_WORDS.finditer(label_text)})
    if labels and verdict in ("VOID_NO_BASELINE", "PARTIAL"):
        flags.append("LABEL_ON_UNREAD:" + ",".join(labels))
    elif labels:
        flags.append("LABEL_ON_DECODED:" + ",".join(labels))
    gens = (acc.get("carried") or {}).get("generations")
    carried_note = None
    if gens not in (None, "VOID") and warnings:
        carried_note = ("carried across generations and decodes to a warning someone can act on: the cost of "
                        "carrying it is paid by its use (owner's test, voice 2026-12-19)")
    return {"account_id": acc.get("account_id", "VOID"), "verdict": verdict, "readings": rows,
            "drivers": drivers, "warnings": warnings, "retellings": losses, "labels": labels,
            "carried": carried_note, "flags": flags}


EXIT = {"DECODED": 0, "NO_DEVIATION": 0, "PARTIAL": 1, "VOID_NO_BASELINE": 3}


def render(res):
    out = [f"ORAL RECORD {res['account_id']}: {res['verdict']}"]
    if res["verdict"] == "VOID_NO_BASELINE":
        out.append("  no baseline per agent: the readings cannot be scored yet. VOID, not 'myth'.")
    for x in res["readings"]:
        out.append(f"  {x['id']:4s} {x['agent']:10s} {x['axis']:12s} {x['status']:17s} {x['note']}")
    for d in res["drivers"]:
        out.append(f"  DRIVER {d['class']:15s} ({', '.join(d['by'])}) {d['note']}")
    for w in res["warnings"]:
        out.append(f"  {w['status']} {w['id']}: {w['text']} <- {', '.join(w['linked_readings']) or 'VOID'}; "
                   f"leading readings: {', '.join(w['leading_readings']) or 'VOID'}")
    for r in res["retellings"]:
        out.append(f"  RETELLING by {r['who']} as {r['as']}: READING_LOSS {len(r['dropped'])} "
                   f"({', '.join(r['dropped']) or 'none'}); consequence kept: {'yes' if r['consequence_kept'] else 'no'}")
    if res["carried"]:
        out.append(f"  {res['carried']}")
    if res["flags"]:
        out.append(f"  flags: {', '.join(res['flags'])}")
    out.append("  candidate dates stay PROPOSED until the carriers or a dated record confirm them.")
    return "\n".join(out)


def load(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    return data["accounts"] if isinstance(data, dict) and "accounts" in data else (
        data if isinstance(data, list) else [data])


def main(argv=None):
    ap = argparse.ArgumentParser(description="read an oral account as instrument readings against baselines")
    ap.add_argument("account")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    try:
        accs = load(a.account)
    except (OSError, ValueError) as e:
        print(f"cannot read {a.account}: {e}", file=sys.stderr)
        return 2
    res = [decode(x) for x in accs]
    print(json.dumps(res, indent=2) if a.json else "\n\n".join(render(r) for r in res))
    codes = {EXIT[r["verdict"]] for r in res}
    return 1 if 1 in codes else (3 if 3 in codes else 0)


if __name__ == "__main__":
    sys.exit(main())
