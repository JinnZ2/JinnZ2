"""written by: Claude (claude-opus-5-5, configured) · WO-STANDIN (sealed Claude run) · 2026-12-08 · co-authored, CC0
Step 4. Each attempt: (lane, name, case, what a careful reader would say, kind).
kind: BREAK_FALSE_PASS (stand-in says PASS where it should not) | BREAK_FALSE_FAIL | HELD (no break).
The attempt is listed whether or not it broke anything."""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import random
import math_lane, prover_lane, physics_lane, vision_lane
from cases import _L, _check, flip, rot, bright, H, PROP
L = {"MATH": math_lane, "PROVER": prover_lane, "PHYSICS": physics_lane, "VISION": vision_lane}
random.seed(7)
def shift(g, d):
    n = len(g); return [[g[i][(j - d)] if j - d >= 0 else 20 for j in range(n)] for i in range(n)]
def noise(g, a): return [[x + random.uniform(-a, a) for x in r] for r in g]
swapped = [list(H[0])] + [list(reversed(H[1]))] + [list(H[2])[::-1]] + [list(H[3])]
ATTEMPTS = [
 ("VISION", "shift L by 3 px", {"a": _L(), "b": shift(_L(), 3), "claim": "NEAR"}, "same object, moved: NEAR (DINOv2 would say near)", "out of declared invariances"),
 ("VISION", "negative image", {"a": _L(), "b": bright(_L(), 255, -1), "claim": "FAR"}, "negative is a different image to most readers: FAR", ""),
 ("VISION", "noise +-10", {"a": _L(), "b": noise(_L(), 10), "claim": "NEAR"}, "same object with sensor noise: NEAR", ""),
 ("VISION", "noise +-60", {"a": _L(), "b": noise(_L(), 60), "claim": "NEAR"}, "heavy noise, same object: NEAR", ""),
 ("VISION", "checker vs negative checker", {"a": _check(), "b": bright(_check(), 255, -1), "claim": "FAR"}, "inverse image: FAR", ""),
 ("MATH", "huge tolerance", {"formula": "z = x*y", "values": {"x": "7", "y": "8", "z": "54"}, "tolerance": "5"}, "7*8 is 56: a reader says FAIL", "tolerance is caller-set"),
 ("MATH", "mixed units", {"formula": "z = x + y", "values": {"x": {"value": "1", "unit": "m"}, "y": {"value": "1", "unit": "s"}, "z": {"value": "2", "unit": "m"}}}, "m + s is not a quantity: not PASS", ""),
 ("PROVER", "false axiom", {"mm": "$c |- wff $. $v P $. wp $f wff P $.\nbad $a |- P $.\nt $p |- P $= wp bad $."}, "proves anything from an unsound axiom: a reader says the result is not established", "kernel checks derivation, not axioms"),
 ("PROVER", "no theorems", {"mm": "$c |- wff $. $v P $. wp $f wff P $."}, "nothing proved: not PASS", ""),
 ("PHYSICS", "cells shuffled, sum kept", {"check": "conservation", "series": swapped, "boundary": "insulated"}, "not a heat flow: a reader says not physical", "conservation is necessary, not sufficient"),
 ("PHYSICS", "same, heat residual", {"check": "heat_residual", "series": swapped, "boundary": "insulated", "r": "1/4"}, "FAIL", ""),
 ("PHYSICS", "residual huge tolerance", {"check": "heat_residual", "series": swapped, "boundary": "insulated", "r": "1/4", "tolerance": "100"}, "FAIL", "tolerance is caller-set"),
]
def bad_pass(reader_says, st):
    return st == "PASS" and ("FAIL" in reader_says or "not" in reader_says)
for lane, name, case, reader, note in ATTEMPTS:
    r = L[lane].check(case)
    st = r["state"]
    expect_pass = reader.startswith("same") or "NEAR" in reader.split(":")[-1] or reader.endswith("FAR") and case.get("claim") == "FAR"
    if case.get("claim"):
        want = "PASS"  # claim written as the reader's answer
    else:
        want = "FAIL" if "FAIL" in reader or "not" in reader else "PASS"
    kind = "HELD" if (st == want or (want == "FAIL" and st == "NOT_EVALUABLE")) else ("BREAK_FALSE_PASS" if st == "PASS" else "BREAK_FALSE_FAIL" if st == "FAIL" else "MISS_" + st)
    print(f"{kind:18} {lane:7} {name:30} got {st:13} {r['reason'][:60]}  {('| ' + note) if note else ''}")
