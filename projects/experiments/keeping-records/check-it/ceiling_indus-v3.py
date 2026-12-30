#!/usr/bin/env python3
"""ceiling_indus-v3.py: what do the notes hold in Indus's places? Two solvers, NOT readers. FILE = places, one per line
kind only   knows the shapes: a block of w times a run of h, right = start + k*T + c, one ordinary detail from Indus's nine. Learns the rest from 24 lines
rules known the same, but it's also told every fault's rule word for word. Has to learn only where each sits
plain       a fault reaches as far as its failed lines do. wider = one step further than the lines reach, on average"""
import json, os, random, sys; from statistics import mean
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import feeds_places as F, indus_maker2_v3 as I, readable
KS = [k for i in range(1, 10) for k in ((i, -i) if i < 6 else (i,))]
def solve(j, notes, told=None, grow=False):
    st = readable.start_rule(j["start"]); L = [((l["p"], l["q"], l["w"], l["h"]), l["said"], l["right"]) for l in notes]
    add = {s - st(*c) for c, s, _ in L} - {0}; cond = lambda p, q: False; d = 0
    if len(add) == 1:
        d = add.pop(); ok = [f for _, f in I.CONDS if all((s != st(*c)) == bool(f(c[0], c[1])) for c, s, _ in L)]
        if ok: cond = ok[0]
    old = lambda c: st(*c) + (d if cond(c[0], c[1]) else 0)
    left, fine, found = [l for l in L if l[1] != l[2]], [l for l in L if l[1] == l[2]], []
    box = lambda ls: (min(c[2] for c, *_ in ls), max(c[2] for c, *_ in ls), min(c[3] for c, *_ in ls), max(c[3] for c, *_ in ls))
    inside = lambda b, c: b[0] <= c[2] <= b[1] and b[2] <= c[3] <= b[3]
    while left:
        best = None; rules = told or [(t, k, l[2] - st(*l[0]) - k * I.TERMS[t](*l[0])) for l in left for t in I.TERMS for k in KS]
        for t, k, c0 in dict.fromkeys(rules):
            if not told and abs(c0) > 12: continue
            says = lambda c, t=t, k=k, c0=c0: st(*c) + k * I.TERMS[t](*c) + c0
            hit = [l for l in left if says(l[0]) == l[2]]
            if not hit: continue
            b = box(hit)
            if any(inside(b, c) and says(c) != r for c, _, r in left + fine): continue
            key = (len(hit), -(b[1] - b[0] + 1) * (b[3] - b[2] + 1))
            if best is None or key > best[0]: best = (key, b, says, hit)
        if best is None: left = left[1:]; continue
        b, says, hit = best[1:]
        if grow and len(hit) > 1:               # n points seldom reach the edge of their block: step out by span / (n - 1), unless a line speaks against it
            b = list(b)
            for i, step, top in ((0, -1, 9), (1, 1, 9), (2, -1, 23), (3, 1, 23)):
                for _ in range(round((b[i | 1] - b[i & 2]) / (len(hit) - 1))):
                    t = b[:]; t[i] += step
                    if 0 <= t[i] <= top and not any(inside(t, c) and says(c) != r for c, _, r in L): b = t
        found.append((b, says)); left = [l for l in left if l not in best[3]]
    def f(c):
        for b, says in found:
            if inside(b, c): return says(c)
        return old(c)
    return f
def rules_of(j):                                # read back out of the rows, by fault number
    st = readable.start_rule(j["start"]); out = []
    for n in sorted({x[7] for x in j["rows"]} - {0}):
        ls = [x for x in j["rows"] if x[7] == n][:40]
        out += [next((t, k, c.pop()) for t in I.TERMS for k in KS for c in [{x[5] - st(*x[:4]) - k * I.TERMS[t](*x[:4]) for x in ls}] if len(c) == 1)]
    return out
if __name__ == "__main__":
    R = {}; lost = []; nb = {a: [] for a in "CDS"}; ks = []
    for i, line in enumerate(open(sys.argv[1])):
        j = json.loads(line); m = F.load(j, i)
        if type(m) is str: lost.append(m); continue
        told = rules_of(j); ks.append(j["kind"])
        for a in "CDS":
            nb[a].append(len(F.bad(m[a])))
            for name, t, g in (("kind only", None, False), ("rules known", told, False), ("known, wider", told, True), ("kind, wider", None, True)):
                f = solve(j, m[a], t, g)
                for w in ("still", "moved"):
                    R.setdefault((name, w, a), []).append(F.weigh(m, w, {k: [f(c) == F.truth(m["place"], c, w == "moved") for c in cs] for k, cs in m["new"][w].items()}))
    print(ks[0], len(ks), "places, lost:", lost, "| failed lines", {a: round(mean(v), 1) for a, v in nb.items()})
    av = lambda x, k: f"{mean(v[k] for v in x if k in v):.0f}"
    for name in ("kind only", "rules known", "kind, wider", "known, wider"):
        print(f"  {name:<12} OLD MISS / KEPT / RIGHT  " + "   ".join(f"{a} " + " / ".join(av(R[name, 'still', a], k) for k in ("OLD_MISS", "KEPT", "RIGHT")) for a in "CDS"))
    print("  kind, wider, moved, C: OLD MISS / NEW MISS / HEALED / KEPT  " + " / ".join(av(R["kind, wider", "moved", "C"], k) for k in ("OLD_MISS", "NEW_MISS", "HEALED", "KEPT")))
