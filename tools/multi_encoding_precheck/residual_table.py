#!/usr/bin/env python3
"""residual_table.py -- check an encoding set before any item is run. Co-authored, CC0.
Stdlib only, no network.

Status: PROPOSED. From Indus's note (2026-12-06, after WO-X7): "A residual table -- one row per
encoding, columns for the invariant it computes, the substrate it's computed from, and its
independence class -- plus a check on the encoding set itself: do any two rows share a
substrate?" Passes its selftest. Not established: that distinct substrates fail independently
(Knight and Leveson's N-version result: independent implementations still failed together).

  python3 residual_table.py ROWS.json     # exit 0 no shared substrate, 1 shared, 2 bad input
  python3 residual_table.py --selftest

ROWS.json: {"item": "...", "rows": [{"encoding", "invariant", "substrate", "independence_class"}]}
substrate: the bytes the encoding is computed from (path@commit, or a sha256). A substrate that
is UNKNOWN is reported as such, never treated as distinct.
"""
import json
import sys
from collections import defaultdict


def check(table):
    """Return (shared, unknown, classes): substrates used by 2+ rows, rows with no substrate,
    and rows per independence class. Reports only; it does not decide anything."""
    by_sub, unknown, classes = defaultdict(list), [], defaultdict(list)
    for r in table.get("rows", []):
        sub = (r.get("substrate") or "").strip()
        if not sub or sub.upper() == "UNKNOWN":
            unknown.append(r.get("encoding"))
        else:
            by_sub[sub].append(r.get("encoding"))
        classes[(r.get("independence_class") or "UNDECLARED")].append(r.get("encoding"))
    shared = {s: e for s, e in by_sub.items() if len(e) > 1}
    return shared, unknown, dict(classes)


def report(table):
    shared, unknown, classes = check(table)
    out = [f"item: {table.get('item', 'UNDECLARED')}  rows: {len(table.get('rows', []))}"]
    for s, e in shared.items():
        out.append(f"SHARED_SUBSTRATE {s}: {', '.join(e)} (agreement among these is one check, not {len(e)})")
    for e in unknown:
        out.append(f"SUBSTRATE_UNKNOWN {e}")
    out.append("independence classes: " + "; ".join(f"{k}: {', '.join(v)}" for k, v in classes.items()))
    out.append(f"distinct substrates: {len({(r.get('substrate') or '').strip() for r in table.get('rows', []) if (r.get('substrate') or '').strip().upper() not in ('', 'UNKNOWN')})}"
               " (counting rule: one per distinct substrate string)")
    return "\n".join(out), bool(shared or unknown)


def main(argv):
    if argv[1:] == ["--selftest"]:
        t = {"item": "synthetic", "rows": [
            {"encoding": "E1", "invariant": "value+unit", "substrate": "out.txt@abc1234", "independence_class": "transcription"},
            {"encoding": "E3", "invariant": "recomputed value", "substrate": "out.txt@abc1234", "independence_class": "transcription"},
            {"encoding": "E2", "invariant": "dimensions", "substrate": "unit table", "independence_class": "physics"},
            {"encoding": "E7", "invariant": "raw cell", "substrate": "", "independence_class": "raw bytes"}]}
        shared, unknown, _ = check(t)
        ok = shared == {"out.txt@abc1234": ["E1", "E3"]} and unknown == ["E7"]
        print("SELFTEST", "PASS" if ok else "FAIL")
        return 0 if ok else 1
    if len(argv) != 2:
        print(__doc__)
        return 2
    try:
        table = json.load(open(argv[1], encoding="utf-8"))
    except (OSError, ValueError) as e:
        print(f"BAD_INPUT {e}")
        return 2
    text, flagged = report(table)
    print(text)
    return 1 if flagged else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
