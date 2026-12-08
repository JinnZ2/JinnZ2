"""written by: Claude (claude-opus-5-5, configured) · WO-STANDIN (sealed Claude run) · 2026-12-08 · co-authored, CC0
Runs every known answer. Exit 1 on any mismatch. Needs FORMULA_AUDIT=<formula-audit checkout>."""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))  # own folder only; -I drops it

import sys, json
import math_lane, prover_lane, physics_lane, vision_lane
from cases import CASES
LANES = {"MATH": math_lane, "PROVER": prover_lane, "PHYSICS": physics_lane, "VISION": vision_lane}
bad = 0
for lane, cs in CASES.items():
    exp = {e for _, _, e, _ in cs}
    assert len(exp) > 1, f"{lane}: expected values all equal"
    for name, case, e, why in cs:
        r = LANES[lane].check(case)
        ok = r["state"] == e
        bad += not ok
        print(f"{'MATCH' if ok else 'MISMATCH':8} {lane:7} {name:30} expected {e:13} got {r['state']:13} {r['reason'][:70]}")
print(f"checks: {sum(len(c) for c in CASES.values())}   failed: {bad}")
sys.exit(1 if bad else 0)
