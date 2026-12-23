#!/usr/bin/env python3
"""Count the verification ledger. stdlib only, runs offline.

usage: python3 tally.py [ledger.jsonl]

Entry status (one per ledger row):
  NOT_LOCATED  exists is N or VOID (source could not be found or read)
  MISMATCH     source found, at least one claim contradicts it
  PARTIAL      source found, no contradiction, at least one claim VOID
  VERIFIED     source found, every checked claim matches
A MISMATCH whose only contradicted claims are dates is split out as
MISMATCH_DATE_ONLY so a one-day time-zone offset is not read as content error.
"""
import json, sys, os
from collections import Counter, defaultdict

# Items the deep pull (P4D) and pull 5 cite again without new claims.
# They are not re-verified; the row named here carries the check.
RECITED = {
    "P4D": ["P3-03 GeoSym127K", "P3-07 ERD", "P3-09 SIM(3)", "P3-10 Poincare CNNs",
            "P3-11 Foundations", "P3-12 Identifiable equivariant", "P3-13 O(2) ViTs",
            "P3-14 PDINet", "P3-15 Algebraic priors", "P3-16 Embedding-space geometry",
            "P3-17 Neural Geometry", "P3-18 Geometric Decomposition",
            "P3-19 SpatialStack", "P3-20 Chain-of-Spatial-Thoughts"],
    "P5": ["E2 Foundations (same work as P3-11)"],
}

def status(r):
    if r["exists"] in ("N", "VOID"):
        return "NOT_LOCATED"
    st = [c["status"] for c in r["claims"]]
    if "MISMATCH" in st:
        bad = [c["claim"] for c in r["claims"] if c["status"] == "MISMATCH"]
        return "MISMATCH_DATE_ONLY" if all(b.lower().startswith("date") for b in bad) else "MISMATCH"
    if "VOID" in st:
        return "PARTIAL"
    return "VERIFIED"

def main(path):
    rows = [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]
    by_pull = defaultdict(Counter)
    total = Counter()
    for r in rows:
        s = status(r)
        by_pull[r["pull"]][s] += 1
        total[s] += 1
    order = ["VERIFIED", "PARTIAL", "MISMATCH", "MISMATCH_DATE_ONLY", "NOT_LOCATED"]
    print("rows", len(rows))
    print("pull   " + "  ".join(f"{k:>18}" for k in order))
    for p in sorted(by_pull):
        print(f"{p:<6} " + "  ".join(f"{by_pull[p][k]:>18}" for k in order))
    print("all    " + "  ".join(f"{total[k]:>18}" for k in order))
    print()
    for r in rows:
        for c in r["claims"]:
            if c["status"] in ("MISMATCH", "VOID"):
                print(f'{c["status"]:<8} {r["key"]:<6} {c["claim"][:70]}')
    print()
    for p, items in RECITED.items():
        print(f"recited in {p}, carried by:", "; ".join(items))

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "ledger.jsonl"))
