#!/usr/bin/env python3
"""Edge-walk test: claim -> denominator -> predicate -> lane switch -> falsifier.
Exact truth via Fraction where numeric. Exit 0 = all predicates behaved as packet states."""
from fractions import Fraction
import math

def walk(name, claim, denom, predicate_fires, lane_result, falsifier_holds):
    print(f"{name}: claim={claim!r} denominator={denom} predicate_fires={predicate_fires} "
          f"lane={lane_result} falsifier_holds={falsifier_holds}")
    assert predicate_fires and falsifier_holds, name

# 1 Float: "machine error" — cancellation (1e16+1)-1e16
f = (1e16 + 1) - 1e16
exact = Fraction(10**16 + 1) - Fraction(10**16)
walk("float", "machine error", "exact Fraction", f == 0.0 and exact == 1,
     f"shape/exact lane retains {exact}, float lane {f}", exact == 1)

# 2 Newton: "converges quadratically" — double root (x-1)^2, error halves (linear)
x = 2.0
for _ in range(8):
    x = x - (x - 1) ** 2 / (2 * (x - 1))
err = abs(x - 1)
walk("newton", "quadratic convergence", "root multiplicity",
     err > 1e-4, f"err after 8 steps {err:.2e} (linear halving, not quadratic)",
     abs(err - 1/256) < 1e-12)

# 3 Base: "1/3 inexact / worse" — denominator primes {3} subset of base12 {2,3}, not {2}
def terminating(fr, base_primes):
    d = fr.denominator
    for p in base_primes:
        while d % p == 0:
            d //= p
    return d == 1
walk("base", "1/3 cannot be exact", "denominator prime set",
     not terminating(Fraction(1,3), {2}) and terminating(Fraction(1,3), {2,3}),
     "base12 lane 0.4_12 exact, binary lane inexact", Fraction(4,12) == Fraction(1,3))

# 4 Image/hex: "adaptive tiles always save" — dense case metadata overhead loses
# Modeled payload from GPT hex-gradient probe: smooth 1216 vs raw 147456; dense 148608
raw, smooth, dense = 147456, 1216, 148608
walk("image/hex", "adaptive always smaller", "modeled bytes, same function",
     smooth < raw < dense,
     f"smooth {smooth} << raw {raw} < dense {dense} (switch back to raw lane)",
     dense - raw == 1152)

# 5 ABC: "radical loses the number" — shadow compresses, q>1 flags it; order not preserved
def rad(n):
    r, d = 1, 2
    while d * d <= n:
        if n % d == 0:
            r *= d
            while n % d == 0: n //= d
        d += 1
    return r * n if n > 1 else r
q = math.log(9) / math.log(rad(1) * rad(8) * rad(9))
walk("abc", "shadow = number", "radical vs magnitude",
     rad(8) == rad(1024) == 2 and q > 1,
     f"rad(8)=rad(1024)=2, 1+8=9 q={q:.3f}>1 shadow lane flags, binary lane orders",
     rad(8) == 2 and 8 != 1024)

# 6 Render: "aliasing = error" — deviation is signal of sub-pixel structure
# Sample sin at Nyquist edge: alias frequency carries the true frequency folded
true_f, fs = 0.75, 1.0
alias_f = abs(true_f - fs)  # folds to 0.25
samples = [math.sin(2*math.pi*true_f*n) for n in range(8)]
alias_samples = [math.sin(-2*math.pi*alias_f*n) for n in range(8)]
walk("render", "aliasing is pure error", "sample rate / aperture",
     all(abs(a-b) < 1e-12 for a, b in zip(samples, alias_samples)),
     f"true {true_f} folds to {alias_f}: deviation encodes frequency, aperture lane",
     alias_f == 0.25)

# 7 Audit: "caution = safety" — blanket caution inserted where preservation explicit
# Classifier test only; prevalence/mechanism UNKNOWN (one observed interaction)
def audit_verdict(instruction_preserve, caution_inserted):
    return "opposition" if instruction_preserve and caution_inserted else "aligned"
walk("audit", "added caution is always safer", "explicit instruction scope",
     audit_verdict(True, True) == "opposition" and audit_verdict(True, False) == "aligned",
     "matched-variant lane: same task +/- preservation clause; prevalence UNKNOWN",
     audit_verdict(False, True) == "aligned")

print("ALL EDGE WALKS PASS — predicates fire, lane switches hold, falsifiers intact")
print("Joules/op: UNKNOWN (unsourced) in every ledger")
