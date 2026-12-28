#!/usr/bin/env python3
"""Float64 boundary crossings vs exact rational ground truth.
Stdlib only. Run: python3 2026-12-22-float-boundary-test.py
Each case: exact value (Fraction), float64 result, error in ULPs
(1 ULP = spacing between adjacent float64 at that magnitude).
"""
import math, struct
from fractions import Fraction

def ulp_dist(a: float, exact: Fraction) -> str:
    """ULP error of float a vs exact, if exact is representable-near."""
    if not math.isfinite(a):
        return "inf (overflow: no finite ULP distance)"
    try: nearest = float(exact)
    except OverflowError: return "exact beyond float64 range; float result inf/0"
    if Fraction(a) != exact and a == nearest:
        rel=float(abs(Fraction(a)-exact)/abs(exact)) if exact else 0
        return f"<=0.5 ULP at result magnitude (correctly rounded), relative err {rel:.3g}"
    if a == nearest:
        return "0 ULP vs correctly-rounded exact"
    # integer bit distance (same sign, finite)
    ia = struct.unpack(">q", struct.pack(">d", a))[0]
    ib = struct.unpack(">q", struct.pack(">d", nearest))[0]
    if ia < 0: ia = -2**63 - ia
    if ib < 0: ib = -2**63 - ib
    d=abs(ia-ib)
    if d>10**6:
        rel = abs(Fraction(a)-exact)/abs(exact) if exact else Fraction(0)
        return f"abs err {abs(Fraction(a)-exact)}, relative err {float(rel):.3g} (ULP count across magnitudes meaningless)"
    return f"{d} ULP vs correctly-rounded exact ({nearest!r})"

def show(name, exact: Fraction, got: float, note):
    print(f"\n{name}")
    try: approx=f"{float(exact):.17g}"
    except OverflowError: approx="> float64 max"
    print(f"  exact   = {exact}  (~{approx})")
    print(f"  float64 = {got!r}")
    print(f"  error   = {ulp_dist(got, exact)}")
    print(f"  note    = {note}")

print("float64: 53-bit significand, u=2^-53=1.11e-16, max ~1.798e308, min normal 2.225e-308")

# 1. Cancellation / absorption: small term swallowed, then subtraction exposes it
show("1 CANCELLATION (1e16 + 1) - 1e16",
     Fraction(10)**16 + 1 - Fraction(10)**16,
     (1e16 + 1.0) - 1e16,
     "ulp(1e16)=2, so +1 rounds away; result 0, relative error 100%")

# 2. Associativity: order changes result, exact sum fixed
vals_exact = [Fraction(10)**16, Fraction(1), Fraction(-(10**16))]
show("2a ASSOCIATIVITY (1e16 + 1) + (-1e16)",
     sum(vals_exact), (1e16 + 1.0) + (-1e16), "left-to-right")
show("2b ASSOCIATIVITY (1e16 + -1e16) + 1  [same terms, regrouped]",
     sum(vals_exact), (1e16 + -1e16) + 1.0, "regrouped; exact sum identical, float result differs from 2a")

# 3. ULP growth with magnitude: integers stop being exact at 2^53
show("3 ULP GROWTH 2^53 + 1",
     Fraction(2)**53 + 1, float(2**53) + 1.0,
     f"ulp(2^53)={math.ulp(float(2**53))}; spacing doubles each power of two; "
     f"ulp(1e16)={math.ulp(1e16)}, ulp(1.0)={math.ulp(1.0):.3g}")

# 4. Overflow
show("4 OVERFLOW 1e308 * 10",
     Fraction(10)**309, 1e308 * 10.0,
     "exact finite; float64 -> inf; inf-inf=nan downstream")

# 5. Underflow / subnormal precision loss
show("5 UNDERFLOW 1e-310 / 1e10  (exact 1e-320)",
     Fraction(1, 10**320), 1e-310 / 1e10,
     f"below min normal 2.225e-308: subnormal, ulp fixed at {math.ulp(0.0):.3g}, "
     "relative precision collapses toward 0")

# 6. Ill-conditioned subtraction: near-equal operands, condition number huge
# exact: 10000000000000001/10^16 - 1 = 1e-16 ; float input already rounded
x_exact = Fraction(10000000000000001, 10**16)
show("6 CONDITION (1+1e-16) - 1",
     x_exact - 1, float(x_exact) - 1.0,
     "kappa ~ |x|/|x-1| = 1e16; input rounding 0.5ulp ~1.1e-16 swamps answer")

# 7. Compensated (Kahan) vs naive on case 1/2 terms: boundary-edge operation
def kahan(vals):
    s, c = 0.0, 0.0
    for v in vals:
        y = v - c; t = s + y; c = (t - s) - y; s = t
    return s
show("7a KAHAN sum [1e16, 1, -1e16]  (compensated, same float64)",
     sum(vals_exact), kahan([1e16, 1.0, -1e16]),
     "Kahan FAILS here: compensation itself swallowed when |s|>>|y|")
def neumaier(vals):
    s, c = 0.0, 0.0
    for v in vals:
        t = s + v
        c += (s - t) + v if abs(s) >= abs(v) else (v - t) + s
        s = t
    return s + c
show("7b NEUMAIER sum [1e16, 1, -1e16]  (improved compensated)",
     sum(vals_exact), neumaier([1e16, 1.0, -1e16]),
     "branch on magnitudes recovers the swallowed 1; variant scope differs")

print("\nTripwire summary: crossing = relative error >> u, or inf/0, "
      "or result depends on order. Inside scope: rel err ~ few*u.")
