#!/usr/bin/env python3
"""ledger.py -- the redo / correction-cost ledger (instrument 7 in GPT's tool-list addendum
and Kimi's package report 09). Co-authored, CC0. Stdlib only, no network.

Status: PROPOSED. Passes its tests within tested scope. Not established: any total cost.
Costs are logged in their own units with how they were obtained; nothing is converted
(tokens are not minutes, minutes are not joules) and a cost nobody logged stays UNKNOWN.

One line per event in a JSONL file, appended, never rewritten:
  {"id", "date", "order", "kind", "cause", "found_by", "family", "bore_cost",
   "what", "where", "costs": {"tokens": {"value", "status"}, "minutes": {...},
                              "calls": {...}, "reruns": {...}}}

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
REQUIRED = ("id", "date", "order", "kind", "cause", "found_by", "bore_cost", "what", "where")


def load(path):
    out = []
    with open(path, encoding="utf-8") as fh:
        for n, line in enumerate(fh, 1):
            if line.strip():
                out.append((n, json.loads(line)))
    return out


def check(events):
    v, ids = [], set()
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
        costs = e.get("costs", {})
        for u in UNITS:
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
        for k in costs:
            if k not in UNITS:
                v.append(f"{tag}: cost unit {k!r} not in {UNITS} (no conversions)")
    return v


def report(events):
    es = [e for _, e in events]
    lines = [f"events: {len(es)} (counting rule: one per ledger line)"]
    for name, key in (("by cause", "cause"), ("by kind", "kind"), ("caught by", "found_by"),
                      ("cost borne by", "bore_cost")):
        lines.append(f"\n{name}:")
        for k, n in Counter(e.get(key) for e in es).most_common():
            lines.append(f"  {n:3d}  {k}")
    lines.append("\ncosts, per unit, never added across units:")
    for u in UNITS:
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
