#!/usr/bin/env python3
"""Base-shift router prototype. Stdlib only. Exact truth = Fraction.
Scope: fractional-digit lanes for |x| modest; binary64/hex lane via float.hex.
Switch rule: switch only if exactness gain > conversion error + switch penalty.
Cost counted in conversions/digits; joules UNKNOWN (unsourced)."""
from dataclasses import dataclass, field
from fractions import Fraction
import math

PRIMES = {2: {2}, 10: {2, 5}, 12: {2, 3}, 16: {2}}

def prime_factors(n):
    n, out, d = abs(n), set(), 2
    while d * d <= n:
        while n % d == 0:
            out.add(d); n //= d
        d += 1
    if n > 1: out.add(n)
    return out

def exact_in_base(fr, base):
    return prime_factors(fr.denominator) <= PRIMES[base]

def represent(fr, base, digits):
    """Round to `digits` fractional base-`base` digits. Returns (value, bound)."""
    scale = base ** digits
    rounded = Fraction(round(fr * scale), scale)
    return rounded, Fraction(1, 2 * scale)

def digits_str(fr, base, digits):
    sign = '-' if fr < 0 else ''
    fr = abs(fr); whole = fr.numerator // fr.denominator
    rem = fr - whole; out = []
    for _ in range(digits):
        rem *= base; d = rem.numerator // rem.denominator
        out.append('0123456789ABCDEF'[d]); rem -= d
        if rem == 0: break
    return sign + format(whole, 'x' if base == 16 else 'd') + ('.' + ''.join(out) if out else '')

@dataclass
class Tagged:
    exact: Fraction            # rational hub value, never silently rounded
    lane: int                  # current representation base
    shown: Fraction            # represented value in lane
    bound: Fraction            # |shown-exact| <= bound, verified
    provenance: list = field(default_factory=list)
    conversions: int = 0
    def check(self):
        assert abs(self.shown - self.exact) <= self.bound, (self, abs(self.shown-self.exact))
        return True

def route(fr, op, tol, current=2, bits=53, switch_penalty=Fraction(1, 10**15)):
    """Predicates: denominator primes, operation type, tolerance.
    Lanes: 16 notation/transfer, 12 divisibility, 10 ledger, 2 compute.
    Returns Tagged; switch only if gain > conversion bound + penalty."""
    pref = {'transfer': 16, 'divide': 12, 'ledger': 10, 'compute': 2}.get(op, current)
    cands = {}
    for base in (2, 10, 12, 16):  # equal information: ~53 bits per lane
        digits = math.ceil(bits / math.log2(base))
        val, bound = represent(fr, base, digits)
        if exact_in_base(fr, base) and abs(val - fr) == 0:
            bound = Fraction(0)
        cands[base] = (val, bound)
    cur_val, cur_bound = cands[current]
    # candidate: preferred lane if exact or strictly better; else best bound
    best = min(cands, key=lambda b: cands[b][1])
    cand = pref if cands[pref][1] <= cands[best][1] else best
    gain = cur_bound - cands[cand][1]
    conv_bound = cands[cand][1]  # conversion lands on target grid: its bound
    if cand != current and gain > conv_bound + switch_penalty and cur_bound > tol:
        lane, (val, bound), conv = cand, cands[cand], 1
        why = f"switch {current}->{cand}: gain {float(gain):.3e} > conv {float(conv_bound):.3e}+penalty, cur_bound>tol"
    elif cand != current and cands[cand][1] == 0 and cur_bound > tol:
        lane, (val, bound), conv = cand, cands[cand], 1
        why = f"switch {current}->{cand}: exact in target lane, cur_bound>tol"
    else:
        lane, (val, bound), conv = current, (cur_val, cur_bound), 0
        why = f"stay {current}: gain {float(gain):.3e} not > conv+penalty or cur_bound<=tol"
    t = Tagged(fr, lane, val, bound, [f"op={op} tol={float(tol):.1e} denom_primes={sorted(prime_factors(fr.denominator))}", why], conv)
    t.check(); return t

def wobble_readout(leading_hex_digit):
    """Worse-as-signal: leading digit IS the resolution readout (IBM hex float)."""
    eff = 21 + (leading_hex_digit.bit_length() - 1)  # digit 1->21 ... 8-F->24
    return eff, 2.0 ** -eff

if __name__ == '__main__':
    print("==1 route 1/3, divide op, tol 0 exact-required (base12 divisibility lane)==")
    t = route(Fraction(1, 3), 'divide', Fraction(0))  # exact-required: repeated thirds accumulate
    print(f"lane={t.lane} shown={digits_str(t.shown, t.lane, 4)}_{t.lane} bound={float(t.bound):.3e} conv={t.conversions}")
    print("  " + " | ".join(t.provenance)); print(f"  verified |shown-exact|<={float(t.bound):.3e}: {t.check()}")
    print(f"  naive binary64 err={abs(Fraction(1/3)-Fraction(1,3)):.3e}")

    print("==2 route 0.1, ledger op, tol 0 exact-required (base10 ledger lane)==")
    t = route(Fraction(1, 10), 'ledger', Fraction(0))  # exact-required: ledger audit
    print(f"lane={t.lane} shown={digits_str(t.shown, t.lane, 4)}_{t.lane} bound={float(t.bound):.3e} conv={t.conversions}")
    print("  " + " | ".join(t.provenance))
    print(f"  naive binary64 err={abs(Fraction(0.1)-Fraction(1,10)):.3e}")

    print("==3 hex notation lane: binary64 <-> hex string exact round-trip==")
    for x in (0.1, 1/3, math.pi):
        h = x.hex(); back = float.fromhex(h)
        print(f"{x!r} -> {h} -> exact={back == x} err={abs(Fraction(back)-Fraction(x)):.3e}")

    print("==4 mixed sum 1/3+1/3+1/3+0.1+0.2: naive float vs rational hub -> ledger==")
    naive = 1/3 + 1/3 + 1/3 + 0.1 + 0.2
    exact = Fraction(1,3)*3 + Fraction(1,10) + Fraction(2,10)
    t = route(exact, 'ledger', Fraction(0))
    print(f"naive={naive!r} err_vs_exact={abs(Fraction(naive)-exact):.3e}")
    print(f"hub exact={exact} lane={t.lane} shown={digits_str(t.shown,t.lane,4)}_{t.lane} bound={float(t.bound):.3e} conv={t.conversions} verified={t.check()}")

    print("==5 switch refused: 1/7 tol 1e-6, no lane exact, gain < penalty==")
    t = route(Fraction(1, 7), 'divide', Fraction(1, 10**6))
    print(f"lane={t.lane} bound={float(t.bound):.3e} conv={t.conversions} | " + " | ".join(t.provenance))

    print("==6 wobble-as-signal: leading hex digit = resolution readout==")
    for d in (1, 2, 4, 8, 15):
        eff, u = wobble_readout(d)
        print(f"leading {d:X}: effective_bits={eff} u={u:.3e} action={f'renormalize binary: +{24-eff} bits free' if eff<24 else 'full resolution'}")

    print("==7 cost ledger (counted, separate)==")
    print("conversions counted per route above; ~53 bits/lane; joules/op=UNKNOWN unsourced")
    print("all error bounds verified vs Fraction: True")
