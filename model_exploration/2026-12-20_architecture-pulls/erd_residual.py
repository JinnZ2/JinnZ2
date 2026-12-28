#!/usr/bin/env python3
"""Keep the misfit that a mean throws away. stdlib only.

ERD (PMLR 326:135-144, ledger P3-07) encodes each example pair (x_i, y_i) as a latent
displacement d_i = z(y_i) - z(x_i) and uses the mean of the d_i as the task transform:
the least-squares solution for one shared translation. This file keeps the per-pair
residual r_i = d_i - mean, which sums to zero, and asks one question of it:
does the residual split into groups (two relations hiding under one mean), or is it noise?

PROPOSED sketch, co-authored. It does not reproduce ERD and says nothing about ERD's
results. The self-test below runs on synthetic vectors only.

usage: python3 erd_residual.py         (self-test)
"""
import math, random

def sub(a, b): return [x - y for x, y in zip(a, b)]
def add(a, b): return [x + y for x, y in zip(a, b)]
def scale(a, s): return [x * s for x in a]
def norm(a): return math.sqrt(sum(x * x for x in a))
def mean(vs):
    m = [0.0] * len(vs[0])
    for v in vs: m = add(m, v)
    return scale(m, 1.0 / len(vs))

def fit(displacements):
    """mean transform, residuals, rms residual"""
    m = mean(displacements)
    res = [sub(d, m) for d in displacements]
    rms = math.sqrt(sum(norm(r) ** 2 for r in res) / len(res))
    return m, res, rms

def two_means(vs, iters=50, seed=0):
    """plain 2-means on residual vectors; returns labels"""
    rnd = random.Random(seed)
    c = [vs[0], max(vs, key=lambda v: norm(sub(v, vs[0])))]
    lab = [0] * len(vs)
    for _ in range(iters):
        lab = [0 if norm(sub(v, c[0])) <= norm(sub(v, c[1])) else 1 for v in vs]
        for k in (0, 1):
            grp = [v for v, l in zip(vs, lab) if l == k]
            c[k] = mean(grp) if grp else vs[rnd.randrange(len(vs))]
    return lab

def split_test(displacements, ratio=0.5):
    """SPLIT if fitting two means cuts the rms residual below `ratio` of one mean."""
    m, res, rms1 = fit(displacements)
    lab = two_means(res)
    rms2_sq = 0.0
    for k in (0, 1):
        grp = [d for d, l in zip(displacements, lab) if l == k]
        if grp:
            _, r, rk = fit(grp)
            rms2_sq += rk ** 2 * len(grp)
    rms2 = math.sqrt(rms2_sq / len(displacements))
    verdict = "SPLIT" if rms1 > 0 and rms2 / rms1 < ratio else "ONE_RELATION"
    return dict(mean=m, rms_one=rms1, rms_two=rms2, verdict=verdict, labels=lab)

def _selftest():
    rnd = random.Random(42)
    noise = lambda: [rnd.gauss(0, 0.05) for _ in range(4)]
    t1, t2 = [1.0, 0.0, 0.5, 0.0], [0.0, 1.0, -0.5, 0.0]
    one = [add(t1, noise()) for _ in range(12)]
    mixed = [add(t1 if i % 2 else t2, noise()) for i in range(12)]
    for name, ds in (("one translation + noise", one), ("two translations mixed", mixed)):
        r = split_test(ds)
        print(f"{name:<26} rms_one={r['rms_one']:.3f} rms_two={r['rms_two']:.3f} -> {r['verdict']}")

if __name__ == "__main__":
    _selftest()
