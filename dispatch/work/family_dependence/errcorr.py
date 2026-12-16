#!/usr/bin/env python3
"""errcorr.py -- pairwise error agreement between model families and the panel's effective size.
written by: Claude (claude-opus-5-5, self-report) · family error correlation · 2026-12-16 · co-authored, CC0
Stdlib only, no network. Scorer for a keyed population; it never decides what is a miss.

Input: a CSV with columns  unit,family,miss   (miss = 1, 0; any other value is not a unit and is
counted as left out, never as 0). One row per family per unit. A unit enters only if every family in
the pair (pairwise) or in the panel (panel rho) answered it.

Method (same as tools/family_dependence/measure.py, from arXiv 2609.22512 at CARRIED depth):
  phi      Pearson on two 0/1 miss vectors over units both answered
  rho      mean phi over defined pairs; n_eff = n / (1 + (n - 1) rho)   (exchangeable assumption)
Added here:
  both / either   both-missed count and P(B misses | A misses), the plain reading of "err together"
  interval        percentile bootstrap over units (seeded, 2000 draws) for phi and n_eff
  thin gate       a pair is NOT_ESTIMABLE when it has < MIN_INFO informative units (a unit missed by
                  at least one of the two) or either family has < MIN_MISS misses; the number is
                  still printed beside the label, never in place of it
  shared misses   units every answering family missed are listed for a KEY re-check first (CHECKS M1)

Usage:  python3 errcorr.py rows.csv        python3 errcorr.py --selftest
"""
import csv
import itertools
import math
import random
import sys

MIN_INFO = 20   # informative units per pair (PROPOSED threshold; 12-06 run had 3-8)
MIN_MISS = 10   # misses per family per pair (PROPOSED; README 12-06: "dozens of misses per family")
DRAWS = 2000


def phi(a, b):
    n = len(a)
    if n == 0:
        return None
    sa, sb = sum(a), sum(b)
    sab = sum(x * y for x, y in zip(a, b))
    va, vb = sa * (n - sa), sb * (n - sb)
    if va == 0 or vb == 0:
        return None
    return (n * sab - sa * sb) / math.sqrt(va * vb)


def neff(n, rho):
    if rho is None:
        return None
    d = 1 + (n - 1) * rho
    return n / d if d > 0 else None


def load(path):
    rows, left = {}, 0
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            m = (r.get("miss") or "").strip()
            if m not in ("0", "1"):
                left += 1
                continue
            rows.setdefault(r["unit"].strip(), {})[r["family"].strip()] = int(m)
    return rows, left


def pair_stats(rows, a, b, seed=0):
    units = sorted(u for u, d in rows.items() if a in d and b in d)
    va = [rows[u][a] for u in units]
    vb = [rows[u][b] for u in units]
    info = sum(1 for x, y in zip(va, vb) if x or y)
    both = sum(1 for x, y in zip(va, vb) if x and y)
    p = phi(va, vb)
    rng = random.Random(seed)
    boots = []
    if units:
        idx = range(len(units))
        for _ in range(DRAWS):
            s = [rng.choice(idx) for _ in idx]
            q = phi([va[i] for i in s], [vb[i] for i in s])
            if q is not None:
                boots.append(q)
    boots.sort()
    ci = (boots[int(0.025 * len(boots))], boots[int(0.975 * len(boots)) - 1]) if len(boots) > 40 else None
    thin = info < MIN_INFO or sum(va) < MIN_MISS or sum(vb) < MIN_MISS
    cond = both / sum(va) if sum(va) else None
    return dict(n=len(units), info=info, miss_a=sum(va), miss_b=sum(vb), both=both, phi=p, ci=ci,
                cond=cond, thin=thin)


def report(rows, out=print):
    fams = sorted({f for d in rows.values() for f in d})
    out(f"families {len(fams)}: {' '.join(fams)} · units {len(rows)}")
    defined, any_thin = [], False
    for a, b in itertools.combinations(fams, 2):
        s = pair_stats(rows, a, b)
        any_thin |= s["thin"]
        ph = "UNDEFINED (no variance)" if s["phi"] is None else f"{s['phi']:+.3f}"
        ci = f" [{s['ci'][0]:+.2f}, {s['ci'][1]:+.2f}]" if s["ci"] else ""
        cond = "VOID" if s["cond"] is None else f"{s['cond']:.2f}"
        tag = "NOT_ESTIMABLE (thin)" if s["thin"] else "ESTIMATE"
        out(f"  {a}-{b}  units {s['n']}  informative {s['info']}  misses {s['miss_a']}/{s['miss_b']}"
            f"  both {s['both']}  P(b|a) {cond}  phi {ph}{ci}  {tag}")
        if s["phi"] is not None:
            defined.append(s["phi"])
    full = [u for u, d in rows.items() if all(f in d for f in fams)]
    shared = [u for u in full if all(rows[u][f] for f in fams)]
    npairs = len(fams) * (len(fams) - 1) // 2
    if defined and len(defined) == npairs:
        rho = sum(defined) / len(defined)
        ne = neff(len(fams), rho)
        nes = "VOID" if ne is None else f"{ne:.2f}"
        out(f"  mean rho {rho:+.3f}  n_eff {nes} of {len(fams)}  "
            f"{'NOT_ESTIMABLE (thin pairs inside)' if any_thin else 'ESTIMATE'}")
    else:
        out(f"  mean rho NOT COMPUTED: {npairs - len(defined)} of {npairs} pairs undefined")
    out(f"  missed by every family (re-check the KEY first): {shared or 'none'}")


def synth(n, fams, p, rho_latent, seed):
    """shared latent difficulty: with prob rho_latent a unit is 'hard' for all (miss each w.p. 0.9),
    else each family misses independently w.p. p."""
    rng = random.Random(seed)
    rows = {}
    for u in range(n):
        hard = rng.random() < rho_latent
        rows[f"u{u}"] = {f: int(rng.random() < (0.9 if hard else p)) for f in fams}
    return rows


def selftest():
    fams = ["F1", "F2", "F3", "F4"]
    ok = True
    ind = synth(400, fams, 0.2, 0.0, 1)
    phis = [pair_stats(ind, a, b)["phi"] for a, b in itertools.combinations(fams, 2)]
    ok &= all(abs(x) < 0.15 for x in phis)
    cor = synth(400, fams, 0.15, 0.25, 2)
    phis_c = [pair_stats(cor, a, b)["phi"] for a, b in itertools.combinations(fams, 2)]
    ok &= all(x > 0.3 for x in phis_c)
    thin = synth(32, fams, 0.05, 0.0, 3)
    ok &= all(pair_stats(thin, a, b)["thin"] for a, b in itertools.combinations(fams, 2))
    zero = {f"u{i}": {"A": 0, "B": int(i % 3 == 0)} for i in range(30)}
    ok &= pair_stats(zero, "A", "B")["phi"] is None
    ok &= abs(neff(4, 0.0) - 4) < 1e-9 and abs(neff(4, 1.0) - 1) < 1e-9
    print(f"independent phis {[round(x, 3) for x in phis]} (want |phi| < 0.15)")
    print(f"correlated  phis {[round(x, 3) for x in phis_c]} (want > 0.3)")
    print(f"thin case all NOT_ESTIMABLE, zero-variance phi UNDEFINED, n_eff bounds 4 and 1")
    print("SELFTEST", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "--selftest":
        sys.exit(selftest())
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    r, left = load(sys.argv[1])
    print(f"rows left out (miss not 0/1): {left}")
    report(r)
