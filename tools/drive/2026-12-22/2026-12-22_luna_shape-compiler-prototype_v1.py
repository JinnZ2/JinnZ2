#!/usr/bin/env python3
"""Mini shape compiler prototype. Stdlib only.
AST -> predicate pass -> lane selection -> shape (affine) or binary (float).
Op counts counted, not timed. Joules UNKNOWN."""
from fractions import Fraction
from dataclasses import dataclass, field

OPS = {"binary": 0, "shape": 0, "predicate": 0, "convert": 0}

# ---- AST ----
@dataclass
class Num: v: Fraction; unc: Fraction = Fraction(0); name: str = ""
@dataclass
class Add: a: object; b: object
@dataclass
class Sub: a: object; b: object
@dataclass
class Mul: a: object; b: object

# ---- shape value: center + sum coeff_i*eps_i, eps in [-1,1] ----
_next = [0]
@dataclass
class Shape:
    center: Fraction
    gens: dict = field(default_factory=dict)
    def interval(self):
        r = sum(abs(c) for c in self.gens.values())
        return (self.center - r, self.center + r)
    def __repr__(self):
        lo, hi = self.interval()
        return f"shape center={self.center} gens={len(self.gens)} in [{lo}, {hi}]"

_cache = {}
def expand(node):
    """EXPANSION: uncertain leaf -> one generator; same named leaf reuses it
    (dependency identity is the shape remembering same-x)."""
    if node.name and node.name in _cache: return _cache[node.name]
    OPS["convert"] += 1
    if node.unc:
        _next[0] += 1
        r = Shape(node.v, {_next[0]: node.unc})
    else:
        r = Shape(node.v)
    if node.name: _cache[node.name] = r
    return r

def contract(s, keep=3):
    """CONTRACTION pass: collapse smallest generators, interval preserved."""
    if len(s.gens) <= keep: return s
    OPS["shape"] += 1
    items = sorted(s.gens.items(), key=lambda kv: -abs(kv[1]))
    kept, rest = dict(items[:keep]), items[keep:]
    _next[0] += 1
    kept[_next[0]] = sum(abs(c) for _, c in rest)
    return Shape(s.center, kept)

def shape_eval(node):
    if isinstance(node, Num): return expand(node)
    a, b = shape_eval(node.a), shape_eval(node.b)
    OPS["shape"] += 1
    if isinstance(node, (Add, Sub)):
        sgn = 1 if isinstance(node, Add) else -1
        g = dict(a.gens)
        for k, c in b.gens.items(): g[k] = g.get(k, Fraction(0)) + sgn * c
        return contract(Shape(a.center + sgn * b.center,
                              {k: c for k, c in g.items() if c}))
    # Mul: linear part exact, quadratic remainder -> new generator (own scope)
    g = {k: c * b.center for k, c in a.gens.items()}
    for k, c in b.gens.items(): g[k] = g.get(k, Fraction(0)) + c * a.center
    ra = sum(abs(c) for c in a.gens.values()); rb = sum(abs(c) for c in b.gens.values())
    if ra and rb:
        _next[0] += 1; g[_next[0]] = ra * rb
    return contract(Shape(a.center * b.center, {k: c for k, c in g.items() if c}))

def binary_eval(node):
    if isinstance(node, Num):
        OPS["convert"] += 1; return float(node.v)
    a, b = binary_eval(node.a), binary_eval(node.b)
    OPS["binary"] += 1
    return a + b if isinstance(node, Add) else a - b if isinstance(node, Sub) else a * b

def magnitude(node):
    """Static magnitude estimate for predicate pass (no eval)."""
    OPS["predicate"] += 1
    if isinstance(node, Num): return abs(node.v)
    if isinstance(node, Mul): return magnitude(node.a) * magnitude(node.b)
    return magnitude(node.a) + magnitude(node.b)

def compile_expr(node, tol=Fraction(1, 10**6)):
    """Passes: 1 predicate insertion 2 lane selection 3 scope check/fallback."""
    # T1 cancellation: Sub of large near-equal magnitudes
    fire = []
    def walk(n):
        if isinstance(n, Sub):
            big = max(magnitude(n.a), magnitude(n.b))
            est = abs(magnitude(n.a) - magnitude(n.b)) or Fraction(1)
            ratio = big / est
            if ratio > 10**8: fire.append(f"T1 cancellation ratio~{float(ratio):.1e}")
        if not isinstance(n, Num): walk(n.a); walk(n.b)
    walk(node)
    # dependency: same named leaf reused
    names = []
    def collect(n):
        if isinstance(n, Num):
            if n.name: names.append(n.name)
        else: collect(n.a); collect(n.b)
    collect(node)
    if len(names) != len(set(names)): fire.append("S1 dependency reuse")
    lane = "shape" if fire else "binary"
    return lane, fire

def run(label, node, truth):
    for k in OPS: OPS[k] = 0
    _cache.clear()
    lane, fire = compile_expr(node)
    if lane == "shape":
        r = shape_eval(node); lo, hi = r.interval()
        ok = lo <= truth <= hi
        print(f"{label}\n  lane=shape predicates={fire}\n  result={r} truth={truth} enclosed={ok}")
    else:
        r = binary_eval(node)
        err = abs(Fraction(r) - truth)
        print(f"{label}\n  lane=binary predicates={fire or 'none (inside scope)'}")
        print(f"  result={r} truth={float(truth)} err={float(err):.2e}")
        ok = err <= Fraction(1, 10**9)
    print(f"  ops counted: {dict(OPS)}")
    return ok

print("== mini shape compiler: AST -> predicates -> lane ==")
big = Num(Fraction(10)**16, name="big")
small = Num(Fraction(1), Fraction(1, 2), "small")
ok1 = run("1 cancellation (1e16 + (1+-1/2)) - 1e16",
          Sub(Add(big, small), big), Fraction(1))
x = Num(Fraction(10), Fraction(1), "x")
ok2 = run("2 dependency x - x, x=10+-1", Sub(x, x), Fraction(0))
ok3 = run("3 ordinary 1.5*2 + 0.25 (no predicate: binary fallback)",
          Add(Mul(Num(Fraction(3, 2)), Num(Fraction(2))), Num(Fraction(1, 4))),
          Fraction(13, 4))
# generator growth + contraction
expr = Num(Fraction(0))
for i in range(20):
    expr = Add(expr, Num(Fraction(1), Fraction(1, 10), f"u{i}"))
for k in OPS: OPS[k] = 0
lane, fire = compile_expr(expr)
r = shape_eval(expr)
print(f"4 twenty uncertain adds: lane={lane} (forced shape eval for contraction demo)")
print(f"  result={r} ops={dict(OPS)}  (20 gens contracted to <=4, interval kept)")
print("== speed audit (counted ops only; no timing, no joules) ==")
print("binary lane: 1 float op/node, region+dependency dropped")
print("shape lane: O(gens) Fraction ops/node, region+dependency kept")
print("predicate pass: O(nodes) static, paid once at compile time")
print("faster only if shape lane removes roundtrips/recompute/incidents")
print("  downstream; slower per-op by gens factor. Anchor required.")
print(f"all checks vs exact truth: {ok1 and ok2 and ok3}")
assert ok1 and ok2 and ok3
