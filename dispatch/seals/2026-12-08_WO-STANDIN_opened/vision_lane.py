"""written by: Claude (claude-opus-5-5, configured) · WO-STANDIN (sealed Claude run) · 2026-12-08 · co-authored, CC0
VISION lane. Behavior compressed: DINOv2 maps the same thing seen differently NEAR and different
things FAR in its embedding. This lane reproduces that behavior for a narrow, stated set of changes,
with a hand-built descriptor, no learning.
Invariant by construction to: horizontal/vertical flip, 90-degree rotations (the 8 square symmetries),
brightness offset, contrast gain, integer upscaling (nearest neighbour), image size.
NOT invariant to (SCOPE): crop, translation inside a larger frame, perspective, occlusion,
non-integer scaling, colour, semantics ("is this a dog"). Semantic questions are OUT_OF_SCOPE.
Descriptor: resample to 16x16 by area averaging; z-normalise. Distance = the minimum, over the 8
square symmetries applied to b, of the mean absolute difference between the two z-grids.
(A canonical lexicographic form was the first design; a tiny change can flip which symmetry is
lexicographically least, so two near images could land far apart. The min-over-symmetries distance
has no such switch.)
Verdicts for a pair claim {"a": grid, "b": grid, "claim": "NEAR"|"FAR"}:
  distance <= NEAR_MAX -> measured NEAR;  >= FAR_MIN -> measured FAR;  between -> NOT_EVALUABLE.
  PASS if measured == claim, FAIL otherwise. A flat image (zero variance) is NOT_EVALUABLE.
Thresholds NEAR_MAX 0.10 and FAR_MIN 0.35 are [CHOICE], set from the known-answer cases, not derived."""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))  # own folder only; -I drops it

from fractions import Fraction as F
from common import result, cli
LANE = "VISION"
N = 16
NEAR_MAX, FAR_MIN = 0.10, 0.35

def _grid(g):
    if not isinstance(g, list) or not g or not all(isinstance(r, list) and r for r in g):
        raise ValueError("grid must be a non-empty list of non-empty rows")
    w = len(g[0])
    if any(len(r) != w for r in g):
        raise ValueError("ragged grid")
    return [[float(x) for x in r] for r in g]

def _resample(g):
    h, w = len(g), len(g[0])
    out = []
    for i in range(N):
        y0, y1 = F(i * h, N), F((i + 1) * h, N)
        row = []
        for j in range(N):
            x0, x1 = F(j * w, N), F((j + 1) * w, N)
            tot = F(0)
            for y in range(int(y0), min(h, -(-y1.numerator // y1.denominator))):
                wy = min(y1, y + 1) - max(y0, y)
                if wy <= 0:
                    continue
                for x in range(int(x0), min(w, -(-x1.numerator // x1.denominator))):
                    wx = min(x1, x + 1) - max(x0, x)
                    if wx > 0:
                        tot += wy * wx * F(g[y][x])
            row.append(float(tot / ((y1 - y0) * (x1 - x0))))
        out.append(row)
    return out

def _syms(g):
    t = [list(r) for r in zip(*g)]
    out = []
    for m in (g, t):
        for k in range(4):
            out.append(m)
            m = [list(r) for r in zip(*m[::-1])]
    return out

def descriptor(g):
    g = _resample(_grid(g))
    flat = [x for r in g for x in r]
    mu = sum(flat) / len(flat)
    sd = (sum((x - mu) ** 2 for x in flat) / len(flat)) ** 0.5
    if sd < 1e-12:
        return None
    return [[(x - mu) / sd for x in r] for r in g]

def distance(a, b):
    za, zb = descriptor(a), descriptor(b)
    if za is None or zb is None:
        return None
    fa = [x for r in za for x in r]
    return min(sum(abs(x - y) for x, y in zip(fa, [v for r in s for v in r])) / len(fa) for s in _syms(zb))

def check(case):
    if "question" in case or case.get("claim") not in ("NEAR", "FAR"):
        return result(LANE, "OUT_OF_SCOPE", "lane checks NEAR/FAR pair claims only; no semantic questions")
    try:
        d = distance(case["a"], case["b"])
    except (ValueError, TypeError, KeyError) as e:
        return result(LANE, "NOT_EVALUABLE", f"bad input: {e}")
    if d is None:
        return result(LANE, "NOT_EVALUABLE", "flat image (zero variance): no structure to compare")
    meas = "NEAR" if d <= NEAR_MAX else "FAR" if d >= FAR_MIN else None
    if meas is None:
        return result(LANE, "NOT_EVALUABLE", f"distance {d:.4f} between NEAR_MAX and FAR_MIN", distance=d)
    return result(LANE, "PASS" if meas == case["claim"] else "FAIL", f"measured {meas} at distance {d:.4f}", distance=d)

if __name__ == "__main__":
    cli(check)
