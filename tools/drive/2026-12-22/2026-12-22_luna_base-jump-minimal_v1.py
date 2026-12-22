#!/usr/bin/env python3
"""Minimal base-jump card: one exact value, six lanes, what each reveals/hides.

Stdlib only. Exact hub = Fraction. No float truth.
"""
from fractions import Fraction
from math import gcd

DIGITS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def primes(n):
    out, d = set(), 2
    while d * d <= n:
        while n % d == 0:
            out.add(d); n //= d
        d += 1
    if n > 1: out.add(n)
    return out

def base_primes(b): return primes(b)

def terminates(frac, base):
    """Exact in base iff denominator primes subset of base primes (after reduce)."""
    return primes(frac.denominator) <= base_primes(base)

def render(frac, base, max_frac=12):
    sign = "-" if frac < 0 else ""
    frac = abs(frac)
    ip, rem = divmod(frac.numerator, frac.denominator)
    int_digits = []
    if ip == 0: int_digits = ["0"]
    while ip:
        ip, r = divmod(ip, base); int_digits.append(DIGITS[r])
    int_part = "".join(reversed(int_digits))
    if rem == 0:
        return f"{sign}{int_part}_{base}"
    digits, seen, r = [], {}, rem
    while r and len(digits) < max_frac:
        if r in seen:
            cyc = "".join(digits[seen[r]:])
            pre = "".join(digits[:seen[r]])
            return f"{sign}{int_part}.{pre}({cyc})..._{base}"
        seen[r] = len(digits)
        r *= base
        d, r = divmod(r, frac.denominator)
        digits.append(DIGITS[d])
    tail = "" if r == 0 else "..."
    return f"{sign}{int_part}." + "".join(digits) + tail + f"_{base}"

def shape_lane(frac):
    """Prime-shadow shape: support, radical, exponent vector of num/den."""
    def factor(n):
        out, d = {}, 2
        while d * d <= n:
            while n % d == 0:
                out[d] = out.get(d, 0) + 1; n //= d
            d += 1
        if n > 1: out[n] = out.get(n, 0) + 1
        return out
    num, den = factor(abs(frac.numerator)), factor(frac.denominator)
    support = sorted(set(num) | set(den))
    radical = 1
    for p in support: radical *= p
    vec = {p: num.get(p, 0) - den.get(p, 0) for p in support}
    return {"support": support, "radical": radical, "exponent_vector": vec}

LANES = {
    2:  ("compute / grid",   "dyadic steps, ulp, mask/shift",        "thirds, tenths repeat; decimal print hides last bits"),
    10: ("human ledger",     "tenths, money-shaped splits",           "thirds repeat; 0.1 exact here, not in binary"),
    12: ("divisibility",     "halves/thirds/quarters/sixths exact",   "fifths repeat"),
    16: ("binary notation",  "4 bits/digit, hex<->binary exact",      "same exact set as base 2; no new fractions"),
    60: ("time/angle",       "2,3,5 splits exact; clock/degree",      "long digits; sevenths still repeat"),
}

def card(frac):
    print(f"value (exact hub): {frac}  =  {frac.numerator}/{frac.denominator}")
    print(f"denominator primes: {sorted(primes(frac.denominator)) or 'none (integer)'}")
    print("predicate: exact in base B iff denominator primes subset of primes(B)")
    for base in (2, 10, 12, 16, 60):
        name, reveals, hides = LANES[base]
        exact = terminates(frac, base)
        print(f"  base {base:>2} {name:<16} {render(frac, base):<24} "
              f"{'EXACT' if exact else 'repeats'} | reveals: {reveals} | hides: {hides}")
    s = shape_lane(frac)
    print(f"  shape  prime-shadow    support={s['support']} radical={s['radical']} "
          f"vec={s['exponent_vector']} | reveals: divisibility structure | hides: magnitude/order")
    print()

if __name__ == "__main__":
    for v in [Fraction(1, 3), Fraction(1, 10), Fraction(7, 60), Fraction(1, 7)]:
        card(v)
    # assertions = test
    assert terminates(Fraction(1, 3), 12) and terminates(Fraction(1, 3), 60)
    assert not terminates(Fraction(1, 3), 2) and not terminates(Fraction(1, 3), 10)
    assert terminates(Fraction(1, 10), 10) and terminates(Fraction(1, 10), 60)
    assert not terminates(Fraction(1, 10), 2) and not terminates(Fraction(1, 10), 12)
    assert all(not terminates(Fraction(1, 7), b) for b in (2, 10, 12, 16, 60))
    assert render(Fraction(1, 3), 12) == "0.4_12"
    assert shape_lane(Fraction(7, 60))["support"] == [2, 3, 5, 7]
    print("all checks pass")
