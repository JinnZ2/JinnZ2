"""written by: Claude · WO-SHAPE sealed run · 2026-12-08 · CC0. Known answers and attacks. Run: python3 -I cases.py"""
import itertools, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shape_lane as S
def rot(pts, i, j, th):
    out = []
    for p in pts:
        p = list(p); a, b = p[i], p[j]
        p[i] = a * math.cos(th) - b * math.sin(th); p[j] = a * math.sin(th) + b * math.cos(th); out.append(p)
    return out
cube = [list(v) for v in itertools.product([-1, 1], repeat=3)]
octa = [[s if k == i else 0 for k in range(3)] for i in range(3) for s in (-1, 1)]
tess = [list(v) for v in itertools.product([-1, 1], repeat=4)]
c16 = [[s if k == i else 0 for k in range(4)] for i in range(4) for s in (-1, 1)]
random.seed(7); shuf = lambda p: random.sample(p, len(p))
h1 = [[x] for x in (0, 1, 4, 10, 12, 17)]; h2 = [[x] for x in (0, 1, 8, 11, 13, 17)]
cube_in_4d = [v + [0.0] for v in cube]
tri = [[0, 0], [4, 0], [0, 3]]; tri_m = [[0, 0], [-4, 0], [0, 3]]
known = [
 ("K1 cube, 3D turns + shuffled order", cube, shuf(rot(rot(cube, 0, 2, 0.6), 1, 2, 1.1)), "SAME"),
 ("K2 cube scaled x3.7 and moved", cube, [[3.7 * x + 5 for x in v] for v in cube], "SAME"),
 ("K3 cube vs octahedron (duals)", cube, octa, "DIFFERENT"),
 ("K4 tesseract, turns in xw and yz planes", tess, shuf(rot(rot(tess, 0, 3, 0.9), 1, 2, 0.4)), "SAME"),
 ("K5 tesseract vs 16-cell (duals)", tess, c16, "DIFFERENT"),
 ("K6 cube vs same cube embedded in 4D", cube, rot(cube_in_4d, 2, 3, 0.7), "SAME"),
 ("K7 triangle vs its mirror image", tri, tri_m, "SAME"),
 ("K8 tesseract vs cube", tess, cube, "DIFFERENT"),
]
attacks = [
 ("A1 homometric pair: same distance multiset, not congruent", h1, h2, "DIFFERENT"),
 ("A2 cube with one corner nudged 1e-4", cube, [v[:] for v in cube[:-1]] + [[1, 1, 1.0001]], "DIFFERENT"),
 ("A3 cube with one corner nudged 1e-13 (below TOL)", cube, [v[:] for v in cube[:-1]] + [[1, 1, 1 + 1e-13]], "SAME"),
 ("A4 duplicate vertex", cube, cube + [cube[0][:]], "DIFFERENT"),
 ("A5 all points coincide", [[0, 0], [0, 0]], [[0, 0], [0, 0]], "SAME"),
 ("A6 chirality asked", tri, tri_m, "SAME"),
 ("A7 ragged coordinates", [[0, 0], [1]], [[0, 0], [1, 1]], "SAME"),
 ("A8 unknown key", cube, cube, "SAME"),
]
expect_attack = {"A1": "PASS", "A2": "PASS", "A3": "PASS", "A4": "PASS", "A5": "NOT_EVALUABLE",
                 "A6": "NOT_EVALUABLE", "A7": "NOT_EVALUABLE", "A8": "NOT_EVALUABLE"}
fails = 0
for name, a, b, claim in known:
    r = S.check({"a": a, "b": b, "claim": claim}); ok = r["state"] == "PASS"; fails += not ok
    print(("ok  " if ok else "BAD ") + name, "->", r["state"], "|", r["reason"])
for name, a, b, claim in attacks:
    case = {"a": a, "b": b, "claim": claim}
    if name.startswith("A6"): case["chirality"] = True
    if name.startswith("A8"): case["colour"] = "red"
    r = S.check(case); want = expect_attack[name[:2]]; ok = r["state"] == want; fails += not ok
    print(("ok  " if ok else "BAD ") + name, "->", r["state"], "(want", want + ") |", r["reason"])
print("queries: cube neighbours of corner 0:", S.neighbours(cube, 0), "opposite:", S.opposite(cube, 0),
      "| tesseract neighbours of 0:", S.neighbours(tess, 0), "opposite:", S.opposite(tess, 0))
print(f"checks: {len(known) + len(attacks)}   failed: {fails}")
sys.exit(1 if fails else 0)
