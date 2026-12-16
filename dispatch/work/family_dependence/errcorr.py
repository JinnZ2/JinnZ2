#!/usr/bin/env python3
"""errcorr.py v0.2 -- pairwise error agreement between model families and the panel's effective size.
written by: Claude (claude-opus-5-5, self-report) · family error correlation · 2026-12-16 · co-authored, CC0
v0.2 (WO-ERRCORR1 amendment S2-A, before the step 2 freeze): Gemini O1 (step-5 list), Gemini O2 (panel
interval, partial panel), Indus 3 / Kimi O2 (cull ledger), GPT 1 (cluster bootstrap), GPT 3 (denominators),
Gemini O4 (shared-operator tag). v0.1 is in git history (PR 822).
Stdlib only, no network. Scorer for a keyed population; it never decides what is a miss.

Input: CSV with columns  unit,family,miss  and optional  cluster,operator
  miss      1 or 0 = a scored unit. Any other token (BLOCKED, MISSING, VOID, UNKNOWN, ...) is NOT a unit:
            it goes to the cull ledger by token, per family and per pair, never into phi and never as 0
  cluster   items that share a stem (translated / reordered forms of one item). The bootstrap resamples
            clusters, not rows, so repeated forms are not counted as independent draws. Default: unit
  operator  the app or route a family ran through (e.g. Perplexity). Pairs on one operator are tagged
            SHARED_OPERATOR so operator-level agreement can be read apart from family-level agreement
One CSV = one population (one sub-arm, one key version). Sub-arms and the sealed-vs-adjudicated keys are
scored as separate runs and reported side by side, never pooled (WO-ERRCORR1 S2-A A4, A5).

Method (as tools/family_dependence/measure.py, from arXiv 2609.22512 at CARRIED depth):
  phi      Pearson on two 0/1 miss vectors over units both families scored
  rho      mean phi over defined pairs; n_eff = n / (1 + (n - 1) rho)   (exchangeable assumption)
Added:
  both / P(b|a)   both-missed count and the conditional miss rate, the plain reading of "err together"
  interval        percentile bootstrap over clusters (seeded, 2000 draws) for each phi, mean rho, n_eff
  thin gate       a pair is NOT_ESTIMABLE with < MIN_INFO informative units or < MIN_MISS misses per side;
                  the number is printed beside the label, never in place of it
  partial panel   if some pairs are undefined, mean rho is printed over the defined ones, tagged
                  PARTIAL_PANEL (k of n) with the undefined pairs listed
  step 5 list     per unit over the families that scored it (>= 2): missed by all, and missed by all
                  but one (>= 2 misses), for the KEY-CHECKER's re-check before scoring (CHECKS M1)

Usage:  python3 errcorr.py rows.csv        python3 errcorr.py --selftest
"""
import csv
import itertools
import math
import random
import sys

MIN_INFO = 20   # informative units per pair (12-06 run had 3-8)
MIN_MISS = 10   # misses per family per pair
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


class Data:
    def __init__(self):
        self.miss = {}      # unit -> {family: 0/1}
        self.cull = {}      # unit -> {family: token}
        self.cluster = {}   # unit -> cluster id
        self.op = {}        # family -> operator

    def add(self, unit, fam, m, cluster="", op=""):
        self.cluster.setdefault(unit, cluster or unit)
        if op:
            self.op[fam] = op
        if m in ("0", "1", 0, 1):
            self.miss.setdefault(unit, {})[fam] = int(m)
        else:
            self.cull.setdefault(unit, {})[fam] = str(m) or "EMPTY"

    def families(self):
        return sorted({f for d in self.miss.values() for f in d} | {f for d in self.cull.values() for f in d})


def load(path):
    D = Data()
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            D.add(r["unit"].strip(), r["family"].strip(), (r.get("miss") or "").strip(),
                  (r.get("cluster") or "").strip(), (r.get("operator") or "").strip())
    return D


def vectors(D, a, b, units=None):
    units = sorted(u for u, d in D.miss.items() if a in d and b in d) if units is None else \
        [u for u in units if a in D.miss.get(u, {}) and b in D.miss.get(u, {})]
    return [D.miss[u][a] for u in units], [D.miss[u][b] for u in units]


def resample(D, rng):
    """one bootstrap draw: clusters with replacement; returns a unit list (with repeats)."""
    by = {}
    for u in D.miss:
        by.setdefault(D.cluster.get(u, u), []).append(u)
    keys = sorted(by)
    out = []
    for _ in keys:
        out.extend(by[rng.choice(keys)])
    return out


def pct(xs):
    xs = sorted(x for x in xs if x is not None)
    if len(xs) < 40:
        return None
    return xs[int(0.025 * len(xs))], xs[int(0.975 * len(xs)) - 1]


def pair_stats(D, a, b):
    va, vb = vectors(D, a, b)
    info = sum(1 for x, y in zip(va, vb) if x or y)
    both = sum(1 for x, y in zip(va, vb) if x and y)
    culled = sum(1 for u, d in D.cull.items()
                 if (a in d or b in d) and (a in d or a in D.miss.get(u, {})) and (b in d or b in D.miss.get(u, {})))
    thin = info < MIN_INFO or sum(va) < MIN_MISS or sum(vb) < MIN_MISS
    return dict(n=len(va), info=info, miss_a=sum(va), miss_b=sum(vb), both=both, phi=phi(va, vb),
                cond=(both / sum(va)) if sum(va) else None, thin=thin, culled=culled,
                shared_op=bool(D.op.get(a)) and D.op.get(a) == D.op.get(b))


def panel(D, fams, units=None):
    ph = {}
    for a, b in itertools.combinations(fams, 2):
        p = phi(*vectors(D, a, b, units))
        if p is not None:
            ph[(a, b)] = p
    if not ph:
        return None, None, ph
    rho = sum(ph.values()) / len(ph)
    return rho, neff(len(fams), rho), ph


def report(D, out=print, seed=0):
    fams = D.families()
    out(f"families {len(fams)}: {' '.join(fams)} · scored units {len(D.miss)} · clusters "
        f"{len(set(D.cluster.get(u, u) for u in D.miss))}")
    out("cull ledger (not units, never scored), per family:")
    for f in fams:
        toks = {}
        for d in D.cull.values():
            if f in d:
                toks[d[f]] = toks.get(d[f], 0) + 1
        scored = sum(1 for d in D.miss.values() if f in d)
        tot = scored + sum(toks.values())
        rate = f"{sum(toks.values()) / tot:.2f}" if tot else "VOID"
        out(f"  {f}: scored {scored} · culled {sum(toks.values())} {toks or ''} · cull rate {rate}")
    rng = random.Random(seed)
    draws = [resample(D, rng) for _ in range(DRAWS)] if D.miss else []
    npairs = len(fams) * (len(fams) - 1) // 2
    for a, b in itertools.combinations(fams, 2):
        s = pair_stats(D, a, b)
        ci = pct([phi(*vectors(D, a, b, d)) for d in draws])
        ph = "UNDEFINED (no variance)" if s["phi"] is None else f"{s['phi']:+.3f}"
        cis = f" [{ci[0]:+.2f}, {ci[1]:+.2f}]" if ci else ""
        cond = "VOID" if s["cond"] is None else f"{s['cond']:.2f}"
        tags = ["NOT_ESTIMABLE (thin)" if s["thin"] else "ESTIMATE"] + (["SHARED_OPERATOR"] if s["shared_op"] else [])
        out(f"  {a}-{b}  units {s['n']}  culled {s['culled']}  informative {s['info']}  misses "
            f"{s['miss_a']}/{s['miss_b']}  both {s['both']}  P(b|a) {cond}  phi {ph}{cis}  {' '.join(tags)}")
    rho, ne, ph = panel(D, fams)
    undefined = [f"{a}-{b}" for a, b in itertools.combinations(fams, 2) if (a, b) not in ph]
    if rho is None:
        out(f"  mean rho NOT COMPUTED: 0 of {npairs} pairs defined")
    else:
        boot = [panel(D, fams, d) for d in draws]
        rci = pct([r for r, _, _ in boot])
        nci = pct([n for _, n, _ in boot])
        any_thin = any(pair_stats(D, a, b)["thin"] for a, b in itertools.combinations(fams, 2))
        tag = "ESTIMATE" if not any_thin and not undefined else "NOT_ESTIMABLE (thin or undefined pairs inside)"
        part = f"  PARTIAL_PANEL ({len(ph)} of {npairs} defined; undefined: {' '.join(undefined)})" if undefined else ""
        nes = "VOID" if ne is None else f"{ne:.2f}"
        out(f"  mean rho {rho:+.3f}" + (f" [{rci[0]:+.2f}, {rci[1]:+.2f}]" if rci else "") +
            f"  n_eff {nes} of {len(fams)}" + (f" [{nci[0]:.2f}, {nci[1]:.2f}]" if nci else "") + f"  {tag}{part}")
    allm, but1 = [], []
    for u, d in sorted(D.miss.items()):
        k, m = len(d), sum(d.values())
        if k >= 2 and m == k:
            allm.append(f"{u}({m}/{k})")
        elif k >= 3 and m >= 2 and m == k - 1:
            but1.append(f"{u}({m}/{k})")
    out(f"  step 5, re-check the KEY first: missed by all scoring families: {allm or 'none'}")
    out(f"  step 5, re-check the KEY first: missed by all but one: {but1 or 'none'}")


def synth(n, fams, p, rho_latent, seed):
    rng = random.Random(seed)
    D = Data()
    for u in range(n):
        hard = rng.random() < rho_latent
        for f in fams:
            D.add(f"u{u}", f, int(rng.random() < (0.9 if hard else p)))
    return D


def selftest():
    fams = ["F1", "F2", "F3", "F4"]
    ok, notes = True, []

    def check(cond, msg):
        nonlocal ok
        ok &= bool(cond)
        notes.append(("PASS " if cond else "FAIL ") + msg)

    ind = synth(400, fams, 0.2, 0.0, 1)
    phis = [pair_stats(ind, a, b)["phi"] for a, b in itertools.combinations(fams, 2)]
    check(all(abs(x) < 0.15 for x in phis), f"independent panel |phi| < 0.15 {[round(x, 3) for x in phis]}")
    cor = synth(400, fams, 0.15, 0.25, 2)
    phis = [pair_stats(cor, a, b)["phi"] for a, b in itertools.combinations(fams, 2)]
    check(all(x > 0.3 for x in phis), f"shared-difficulty panel phi > 0.3 {[round(x, 3) for x in phis]}")
    thin = synth(32, fams, 0.05, 0.0, 3)
    check(all(pair_stats(thin, a, b)["thin"] for a, b in itertools.combinations(fams, 2)), "thin panel all NOT_ESTIMABLE")
    z = Data()
    for i in range(30):
        z.add(f"u{i}", "A", 0)
        z.add(f"u{i}", "B", int(i % 3 == 0))
    check(pair_stats(z, "A", "B")["phi"] is None, "zero-variance phi UNDEFINED")
    check(abs(neff(4, 0.0) - 4) < 1e-9 and abs(neff(4, 1.0) - 1) < 1e-9, "n_eff bounds 4 and 1")
    # Gemini O1: all-but-one and partial coverage reach the step-5 list
    s = Data()
    for f, m in (("A", 1), ("B", 1), ("C", 1), ("D", 0)):
        s.add("x1", f, m)
    for f in ("A", "B", "C"):
        s.add("x2", f, 1)
    s.add("x2", "D", "BLOCKED")
    lines = []
    report(s, lines.append)
    step5 = " ".join(l for l in lines if "step 5" in l)
    check("x1(3/4)" in step5 and "x2(3/3)" in step5, "step-5 list has all-but-one (x1) and all-of-answering (x2)")
    # Indus 3 / Kimi O2: culled tokens never enter phi, are counted
    check(any("D:" in l and "BLOCKED" in l for l in lines) and "D" not in s.miss["x2"], "BLOCKED goes to the cull ledger, not to phi")
    check(pair_stats(s, "C", "D")["culled"] == 1 and pair_stats(s, "C", "D")["n"] == 1, "pair C-D: 1 scored, 1 culled")
    # Gemini O2: partial panel still prints mean rho, tagged
    p = synth(200, ["A", "B", "C"], 0.2, 0.1, 4)
    for u in list(p.miss):
        p.miss[u]["C"] = 0
    lines = []
    report(p, lines.append)
    pl = [l for l in lines if "mean rho" in l][0]
    check("PARTIAL_PANEL (1 of 3" in pl and "[" in pl, "partial panel: mean rho over defined pairs with interval, tagged")
    # Gemini O4: shared operator tag
    o = synth(60, ["G", "M"], 0.2, 0.0, 5)
    o.op = {"G": "Perplexity", "M": "Perplexity"}
    check(pair_stats(o, "G", "M")["shared_op"], "shared operator tagged")
    # GPT 1: cluster bootstrap resamples stems, not forms
    c = Data()
    for i in range(10):
        for form in ("A", "B", "C"):
            for f in ("F1", "F2"):
                c.add(f"i{i}{form}", f, int(i < 5), cluster=f"i{i}")
    d = resample(c, random.Random(0))
    stems = {u[:-1] for u in d}
    check(len(d) == 30 and all(sum(1 for u in d if u[:-1] == s) % 3 == 0 for s in stems),
          "bootstrap draws whole clusters (3 forms each)")
    print("\n".join(notes))
    print("SELFTEST", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "--selftest":
        sys.exit(selftest())
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    report(load(sys.argv[1]))
