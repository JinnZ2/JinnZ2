#!/usr/bin/env python3
"""Shape-number prototype, 2026-12-22. Stdlib only, deterministic.

A shape-value carries its region, not a bare point:
  Affine (zonotope in 1-D / affine arithmetic): center + sum coeff_i*eps_i,
  eps_i in [-1,1], shared eps = shared dependency. Exact Fraction coeffs.
  Interval: [lo,hi], dependency forgotten.
  VSA hypervector: bipolar +-1 in D dims; bind=elementwise product,
  bundle=sign(sum), similarity=cosine.
  RNS: residues mod coprime moduli, carry-free channels, CRT rebuild.
  GA Cl(2,0): multivector dict blade->coeff, geometric product.
All bounds asserted against exact Fraction / integer truth.
"""
import itertools, math, random
from fractions import Fraction as F

# ---------- affine / zonotope shape ----------
_next_eps = itertools.count(1)
class Affine:
    def __init__(self, center, coeffs=None):
        self.c = F(center); self.g = {k: F(v) for k, v in (coeffs or {}).items() if v}
    @classmethod
    def uncertain(cls, center, radius):
        return cls(center, {next(_next_eps): radius})
    def radius(self): return sum(abs(v) for v in self.g.values())
    def interval(self): r = self.radius(); return (self.c - r, self.c + r)
    def __add__(self, o):
        o = o if isinstance(o, Affine) else Affine(o)
        g = dict(self.g)
        for k, v in o.g.items(): g[k] = g.get(k, F(0)) + v
        return Affine(self.c + o.c, g)
    __radd__ = __add__
    def __neg__(self): return Affine(-self.c, {k: -v for k, v in self.g.items()})
    def __sub__(self, o): return self + (-(o if isinstance(o, Affine) else Affine(o)))
    def __rsub__(self, o): return Affine(o) + (-self)
    def __mul__(self, o):
        if not isinstance(o, Affine):  # exact scalar scale
            return Affine(self.c * F(o), {k: v * F(o) for k, v in self.g.items()})
        # (c+u)(d+v) = cd + c v + d u + u v ; |uv| <= rad(u)rad(v), new eps encloses it
        g = {}
        for k in set(self.g) | set(o.g):
            g[k] = self.c * o.g.get(k, F(0)) + o.c * self.g.get(k, F(0))
        rem = self.radius() * o.radius()
        if rem: g[next(_next_eps)] = rem
        return Affine(self.c * o.c, g)
    __rmul__ = __mul__
    def __repr__(self):
        terms = "".join(f" {'+' if v>=0 else '-'} {abs(v)}e{k}" for k, v in sorted(self.g.items()))
        lo, hi = self.interval()
        return f"{self.c}{terms}  in [{lo}, {hi}] width={hi-lo} gens={len(self.g)}"

class Interval:
    def __init__(self, lo, hi): self.lo, self.hi = F(lo), F(hi)
    def __sub__(self, o): return Interval(self.lo - o.hi, self.hi - o.lo)
    def __repr__(self): return f"[{self.lo}, {self.hi}] width={self.hi-self.lo}"

print("==1 dependency: x=10+-1, x-x (same shape, shared eps)==")
x = Affine.uncertain(10, 1)
print("affine  x-x =", x - x)
print("interval x-x =", Interval(9, 11) - Interval(9, 11), " (dependency forgotten)")
assert (x - x).interval() == (F(0), F(0))

print("\n==2 cancellation: (1e16 + small) - 1e16, small=1+-1/2==")
big = Affine(10**16); small = Affine.uncertain(1, F(1, 2))
shape = (big + small) - big
print("float   (1e16+1.0)-1e16 =", (1e16 + 1.0) - 1e16, " (small absorbed, region lost)")
print("shape   (big+small)-big =", shape)
assert shape.interval() == (F(1, 2), F(3, 2))

print("\n==3 nonlinear: x*x, x=2+-1 (true range [1,9])==")
y = Affine.uncertain(2, 1); sq = y * y
print("affine  x*x =", sq, " sound enclosure, low end over-approx")
lo, hi = sq.interval(); assert lo <= 1 and hi >= 9
# correlated product: (x+1)(x-1) = x^2-1, true [0,8]
p = (y + 1) * (y - 1)
print("affine  (x+1)(x-1) =", p)
lo, hi = p.interval(); assert lo <= 0 and hi >= 8

print("\n==4 generator growth: chain of 20 uncertain adds, then reduction predicate==")
acc = Affine(0)
for i in range(20): acc = acc + Affine.uncertain(1, F(1, 10))
print("after 20 adds:", acc)
# reduction: collapse smallest generators into one eps (sound, dependency on them lost)
def reduce_gens(a, keep):
    items = sorted(a.g.items(), key=lambda kv: -abs(kv[1]))
    kept, dropped = items[:keep], items[keep:]
    g = dict(kept); r = sum(abs(v) for _, v in dropped)
    if r: g[next(_next_eps)] = r
    return Affine(a.c, g)
red = reduce_gens(acc, 3)
print("reduced keep=3:", red, " same interval:", red.interval() == acc.interval())
assert red.interval() == acc.interval()

print("\n==5 VSA hypervectors D=10000 bipolar, bind/bundle/similarity==")
rng = random.Random(20261222); D = 10000
def hv(): return [rng.choice((-1, 1)) for _ in range(D)]
def bind(a, b): return [x * y for x, y in zip(a, b)]
def bundle(vs): return [1 if sum(col) >= 0 else -1 for col in zip(*vs)]
def sim(a, b): return sum(x * y for x, y in zip(a, b)) / D
role, filler, other = hv(), hv(), hv()
bound = bind(role, filler)
print(f"sim(role,filler)={sim(role,filler):+.4f}  sim(bound,role)={sim(bound,role):+.4f}  sim(bound,filler)={sim(bound,filler):+.4f}")
rec = bind(bound, role)
print(f"unbind exact recovery sim={sim(rec,filler):+.4f}  (bind self-inverse)")
assert rec == filler
members = [hv() for _ in range(5)]; bun = bundle(members)
sims = [sim(bun, m) for m in members]
print("bundle of 5: sim to members =", [f"{s:+.3f}" for s in sims], f" sim to non-member={sim(bun,other):+.4f}")
# noise: flip 20% bits, similarity degrades gracefully, cleanup by nearest
noisy = [(-v if rng.random() < 0.2 else v) for v in filler]
print(f"20% bit flips: sim(noisy,filler)={sim(noisy,filler):+.4f} (expect ~0.60), sim(noisy,other)={sim(noisy,other):+.4f}")
# capacity: bundle 101, member sim shrinks toward chance 1/sqrt(D)=0.01
big_bun = bundle([filler] + [hv() for _ in range(100)])
print(f"bundle of 101: sim to one member={sim(big_bun,filler):+.4f}  chance scale 1/sqrt(D)={1/math.sqrt(D):.4f}")

print("\n==6 RNS shape: moduli 101,103,107 (M=1113121), carry-free channels==")
mods = [101, 103, 107]; M = math.prod(mods)
def to_rns(n): return tuple(n % m for m in mods)
def from_rns(r):  # CRT
    x = 0
    for ri, mi in zip(r, mods):
        Mi = M // mi; x += ri * Mi * pow(Mi, -1, mi)
    return x % M
a, b = 1234, 789
ra, rb = to_rns(a), to_rns(b)
prod = tuple(x * y % m for x, y, m in zip(ra, rb, mods))
print(f"a={a} rns={ra}  b={b} rns={rb}")
print(f"channel product={prod}  CRT rebuild={from_rns(prod)}  exact a*b={a*b}  match={from_rns(prod)==a*b}")
assert from_rns(prod) == a * b
big_prod = tuple(x * y % m for x, y, m in zip(to_rns(123456), to_rns(78901), mods))
print(f"overflow case 123456*78901={123456*78901} >= M: CRT rebuild={from_rns(big_prod)}"
      f" = exact mod M ({123456*78901 % M}), wrap silent in channels")
print("magnitude from residues alone: not readable channel-locally (comparison/division = rebuild predicate)")

print("\n==7 GA Cl(2,0): multivector = scalar+vector+bivector shape, geometric product==")
# blade bitmask: 0=1, 1=e1, 2=e2, 3=e12 ; e_i^2=+1, e1e2=-e2e1
def gmul(A, B):
    out = {}
    for ba, ca in A.items():
        for bb, cb in B.items():
            # sign: swaps to merge ba,bb into sorted order
            swaps = sum(1 for i in range(2) for j in range(i) if (ba >> i & 1) and (bb >> j & 1))
            blade = ba ^ bb; sign = -1 if swaps % 2 else 1
            out[blade] = out.get(blade, 0.0) + sign * ca * cb
    return {k: v for k, v in out.items() if abs(v) > 1e-12}
names = {0: "1", 1: "e1", 2: "e2", 3: "e12"}
def show(A): return " + ".join(f"{v:g}{names[k]}" for k, v in sorted(A.items())) or "0"
e1, e2 = {1: 1.0}, {2: 1.0}
print("e1*e2 =", show(gmul(e1, e2)), " e2*e1 =", show(gmul(e2, e1)), " (order carried in shape)")
th = math.pi / 2  # rotor R=cos(th/2)-sin(th/2)e12 rotates e1 -> e2
R = {0: math.cos(th/2), 3: -math.sin(th/2)}; Rrev = {0: math.cos(th/2), 3: math.sin(th/2)}
rot = gmul(gmul(R, e1), Rrev)
print(f"rotor 90deg: R e1 R~ = {show(rot)}  (expect 1e2)")
assert abs(rot.get(2, 0) - 1) < 1e-12 and len(rot) == 1
print("coeffs per value: Cl(2,0)=4, Cl(3,0)=8, Cl(n)=2^n dense; sparse blades = predicate")

print("\n==8 cost ledger (counted here, separate)==")
print("affine add: O(gens) exact Fraction ops; mul: O(gens) + 1 new gen; gens grow per nonlinear op")
print("interval: O(1), dependency lost. float: O(1), region+dependency lost.")
print("VSA: D=10000 bits/value, bind/bundle O(D) bit ops, cleanup O(vocab*D)")
print("RNS: 3 channels parallel, rebuild O(t^2). GA dense 2^n coeffs.")
print("joules/op any lane: UNKNOWN unsourced")
print("all enclosures/bounds verified vs exact truth: True")
