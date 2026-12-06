#!/usr/bin/env python3
"""ledger.py -- the redo / correction-cost ledger (instrument 7 in GPT's tool-list addendum
and Kimi's package report 09). Co-authored, CC0. Stdlib only, no network.

Status: PROPOSED. Passes its tests within tested scope. Not established: any total cost.
Costs are logged in their own units with how they were obtained; nothing is converted
(tokens are not minutes, minutes are not joules) and a cost nobody logged stays UNKNOWN.

One line per event in a JSONL file, appended, never rewritten:
  {"id", "date", "order", "kind", "cause", "found_by", "family", "bore_cost",
   "what", "where", "costs": {"tokens": {"value", "status"}, "minutes": {...},
                              "calls": {...}, "reruns": {...}},
   optional: "schema": 2 (adds "model_turns"; "calls" = shell/tool calls only),
             "corrects": <earlier id> (the earlier line stays; this one corrects it),
             "bearers": [{"who", "role", "costs": {same units}}] (one cost split by who bore it)}

kind   REDO (work done again) | CORRECTION (a wrong statement fixed) |
       RERUN (a check run again after a fix) | OWNER_CORRECTION (the owner caught it)
cause  DROPPED_SLOT (a source dropped a boundary, method, regime...) |
       FORM_ONLY_CHECK (a check tested a value's form, not its content) |
       COUNT_WITHOUT_RULE | POINTER_WITHOUT_TARGET | ATTRIBUTION | ACCESS (blocked,
       paywalled) | SETUP (transport between systems) | CORPUS_DEFAULT (a frame or
       figure repeated from training text) | OTHER
status MEASURED (read off an instrument) | REPORTED (stated by the actor) |
       MODELED (computed from a declared model) | UNKNOWN

Usage:
  python3 tools/coldreader/ledger.py check  FILE.jsonl     # exit 0 valid, 1 violations
  python3 tools/coldreader/ledger.py report FILE.jsonl     # counts by cause and bearer
"""
import json
import sys
from collections import Counter

KINDS = {"REDO", "CORRECTION", "RERUN", "OWNER_CORRECTION"}
CAUSES = {"DROPPED_SLOT", "FORM_ONLY_CHECK", "COUNT_WITHOUT_RULE", "POINTER_WITHOUT_TARGET",
          "ATTRIBUTION", "ACCESS", "SETUP", "CORPUS_DEFAULT", "OTHER"}
STATUS = {"MEASURED", "REPORTED", "MODELED", "UNKNOWN"}
UNITS = ("tokens", "minutes", "calls", "reruns")
# schema 2 (WO-X3, Indus): "calls" counted shell/tool calls only, so a runner with 13 shell
# calls and 40 model turns logged 13; model turns are their own unit from schema 2 on
UNITS_V2 = UNITS + ("model_turns",)
REQUIRED = ("id", "date", "order", "kind", "cause", "found_by", "bore_cost", "what", "where")


def load(path):
    out = []
    with open(path, encoding="utf-8") as fh:
        for n, line in enumerate(fh, 1):
            if line.strip():
                out.append((n, json.loads(line)))
    return out


def check(events):
    v, ids, ids_all = [], set(), set()
    for n, e in events:
        tag = f"line {n} ({e.get('id', '?')})"
        for k in REQUIRED:
            if not e.get(k):
                v.append(f"{tag}: '{k}' missing")
        if e.get("id") in ids:
            v.append(f"{tag}: id repeated")
        ids.add(e.get("id"))
        if e.get("kind") not in KINDS:
            v.append(f"{tag}: kind {e.get('kind')!r} not in {sorted(KINDS)}")
        if e.get("cause") not in CAUSES:
            v.append(f"{tag}: cause {e.get('cause')!r} not in {sorted(CAUSES)}")
        units = UNITS_V2 if e.get("schema") == 2 else UNITS
        if e.get("corrects") is not None and e.get("corrects") not in ids_all:
            v.append(f"{tag}: corrects {e.get('corrects')!r}, which is not an earlier id")
        v += _costs(tag, e.get("costs", {}), units)
        bearers = e.get("bearers")
        if bearers is not None:
            # WO-X3, Indus: one value per unit against four bearers could not be apportioned
            if not isinstance(bearers, list) or not bearers:
                v.append(f"{tag}: bearers must be a non-empty list")
            else:
                for j, b in enumerate(bearers):
                    if not isinstance(b, dict) or not b.get("who") or not b.get("role"):
                        v.append(f"{tag}: bearer {j} needs who and role")
                        continue
                    v += _costs(f"{tag} bearer {b['who']}", b.get("costs", {}), units)
        ids_all.add(e.get("id"))
    return v


def _costs(tag, costs, units):
    v = []
    for u in units:
        c = costs.get(u)
        if c is None:
            v.append(f"{tag}: cost '{u}' absent (log it as UNKNOWN, never drop it)")
            continue
        if c.get("status") not in STATUS:
            v.append(f"{tag}: cost '{u}' status {c.get('status')!r} not in {sorted(STATUS)}")
        if c.get("status") == "UNKNOWN" and c.get("value") is not None:
            v.append(f"{tag}: cost '{u}' has a value but status UNKNOWN")
        if c.get("status") != "UNKNOWN" and not isinstance(c.get("value"), (int, float)):
            v.append(f"{tag}: cost '{u}' status {c.get('status')} needs a number")
        if c.get("value") == 0 and c.get("status") != "MEASURED":
            v.append(f"{tag}: cost '{u}' is 0 without a measurement (0 is a reading, not a blank)")
        if isinstance(c.get("value"), (int, float)) and c["value"] < 0:
            # GPT WO-X3: -1 calls passed and was subtracted from the sum
            v.append(f"{tag}: cost '{u}' is negative; a count or duration cannot be")
    for k in costs:
        if k not in units:
            v.append(f"{tag}: cost unit {k!r} not in {units} (no conversions)")
    return v


def report(events):
    es = [e for _, e in events]
    lines = [f"events: {len(es)} (counting rule: one per ledger line)"]
    for name, key in (("by cause", "cause"), ("by kind", "kind"), ("caught by", "found_by"),
                      ("cost borne by", "bore_cost")):
        lines.append(f"\n{name}:")
        for k, n in Counter(e.get(key) for e in es).most_common():
            lines.append(f"  {n:3d}  {k}")
    corr = [(e["id"], e["corrects"]) for e in es if e.get("corrects")]
    if corr:
        lines.append("\ncorrections (later lines that correct earlier ones; both kept):")
        lines += [f"  {a} corrects {b}" for a, b in corr]
    per = {}
    for e in es:
        for b in e.get("bearers") or []:
            per.setdefault(b.get("who"), []).append(e["id"])
    if per:
        lines.append("\nbearers named per event (structured):")
        lines += [f"  {k}: {len(x)} event(s)" for k, x in sorted(per.items())]
    lines.append("\ncosts, per unit, never added across units:")
    for u in UNITS_V2:
        st = Counter(e.get("costs", {}).get(u, {}).get("status", "ABSENT") for e in es)
        known = [e["costs"][u]["value"] for e in es
                 if e.get("costs", {}).get(u, {}).get("status") in ("MEASURED", "REPORTED", "MODELED")]
        total = f"sum of known = {sum(known)}" if known else "no known values"
        lines.append(f"  {u:8s} {dict(st)}; {total} (a sum over {len(known)} of {len(es)} events)")
    return "\n".join(lines)


def main(argv):
    if len(argv) != 3 or argv[1] not in {"check", "report"}:
        print(__doc__)
        return 2
    ev = load(argv[2])
    if argv[1] == "check":
        v = check(ev)
        for x in v:
            print("VIOLATION", x)
        print("VALID" if not v else f"{len(v)} violation(s)")
        return 1 if v else 0
    print(report(ev))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
