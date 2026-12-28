#!/usr/bin/env python3
"""base_shift_tool — predicate-gated base/lane shifting for AIs.

Stdlib only. Importable + CLI. Local tool, 2026-12-22, Luna.

Idea (the owner, voice 2026-12-22): conversion cost is a variable, set by the
thinker/representation pair, not a constant of the number. So do not force
one lane. Carry a tagged value with an exact rational hub, route to the
lane where the calculation is exact / cheapest-in-its-ledger, switch only
when a predicate says the gain pays, and log every conversion.

Lanes
  2      compute      binary grid hardware actually runs
  10     ledger       tenths/cents exact, human audit boundary
  12     divisibility thirds/sixths/twelfths exact (2^2*3)
  16     notation     exact round-trip of binary64, 4 bits/digit, transfer
  shape  region       center +- radius carried; cancellation/dependency

Cost accounting: conversions counted, digit-ops counted, bounds verified
against the exact hub. No wall-clock claims. Joules/op: UNKNOWN unsourced.

Examples
  python3 base_shift_tool.py route 1/3 --op divide --tol 0
  python3 base_shift_tool.py route 0.1 --op ledger --tol 0
  python3 base_shift_tool.py route 1/7 --op divide --tol 1e-6
  python3 base_shift_tool.py convert 0.1 --to 16
  python3 base_shift_tool.py calc "1/3+1/3+1/3+0.1+0.2" --op ledger --tol 0
  python3 base_shift_tool.py shape 1 --radius 1/2 --cancel 10000000000000000
  python3 base_shift_tool.py wobble 1
  python3 base_shift_tool.py bench
  python3 base_shift_tool.py limits
  python3 base_shift_tool.py selftest
"""
from __future__ import annotations

import argparse
import math
import sys
from dataclasses import dataclass, field
from fractions import Fraction

LANES = (2, 10, 12, 16, "shape")
PRIMES = {2: {2}, 10: {2, 5}, 12: {2, 3}, 16: {2}}
OP_LANE = {
    "transfer": 16, "divide": 12, "time": 12, "angle": 12,
    "ledger": 10, "human": 10, "compute": 2, "shape": "shape",
    "uncertain": "shape",
}
DIGITS = "0123456789ABCDEF"


# ---------------------------------------------------------------- parsing
def parse_value(text: str) -> Fraction:
    """Exact parse: '1/3', '0.1' (exact tenth, not float), '-2.5', '7'."""
    text = text.strip()
    if "/" in text:
        num, den = text.split("/", 1)
        return Fraction(int(num), int(den))
    return Fraction(text)  # Fraction('0.1') == 1/10 exactly


def prime_factors(n: int) -> set[int]:
    n, out, d = abs(n), set(), 2
    while d * d <= n:
        while n % d == 0:
            out.add(d)
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        out.add(n)
    return out


def exact_in_lane(fr: Fraction, lane) -> bool:
    if lane == "shape":
        return True  # region contains the exact value by construction
    return prime_factors(fr.denominator) <= PRIMES[lane]


# ------------------------------------------------------------- representation
def represent(fr: Fraction, lane, bits: int = 53):
    """Round exact value onto a lane grid at ~`bits` information.

    Returns (shown, bound, digit_ops). bound is verified: |shown-fr|<=bound.
    Lane 16 is notation for binary64: shown is the binary64 value itself,
    so transfer adds zero conversion error beyond the binary grid.
    """
    if lane == "shape":
        return fr, Fraction(0), 0
    if lane == 16:
        try:
            shown = Fraction(float(fr))
        except OverflowError:
            raise ValueError("value out of binary64 range for lane 16")
        return shown, abs(shown - fr), 14  # 13 hex frac digits + sign/exp
    digits = math.ceil(bits / math.log2(lane))
    scale = lane ** digits
    shown = Fraction(round(fr * scale), scale)
    bound = Fraction(0) if shown == fr else Fraction(1, 2 * scale)
    return shown, bound, digits


def digits_str(fr: Fraction, lane, max_digits: int = 18) -> str:
    if lane == "shape":
        return f"{fr} (exact hub)"
    if lane == 16:
        return float(fr).hex()
    sign = "-" if fr < 0 else ""
    fr = abs(fr)
    whole = fr.numerator // fr.denominator
    # whole part in lane base (12 needs A/B digits)
    if whole == 0:
        whole_s = "0"
    else:
        ds = []
        w = whole
        while w:
            ds.append(DIGITS[w % lane])
            w //= lane
        whole_s = "".join(reversed(ds))
    rem, out = fr - whole, []
    for _ in range(max_digits):
        if rem == 0:
            break
        rem *= lane
        d = rem.numerator // rem.denominator
        out.append(DIGITS[d])
        rem -= d
    return sign + whole_s + ("." + "".join(out) if out else "")


# ---------------------------------------------------------------- tagged value
@dataclass
class Tagged:
    exact: Fraction                 # rational hub, never silently rounded
    lane: object = 2                # 2 | 10 | 12 | 16 | 'shape'
    shown: Fraction = Fraction(0)   # value as represented in lane
    bound: Fraction = Fraction(0)   # |shown-exact| <= bound, verified
    radius: Fraction = Fraction(0)  # shape lane: region half-width
    conversions: int = 0
    ops: dict = field(default_factory=lambda: {
        "predicate": 0, "convert": 0, "digit": 0, "arith": 0})
    provenance: list = field(default_factory=list)
    source: object = None  # identity for dependency (same x in x-x)

    def check(self) -> bool:
        assert abs(self.shown - self.exact) <= self.bound, self
        return True

    def interval(self):
        return self.exact - self.radius, self.exact + self.radius

    def describe(self) -> str:
        if self.lane == "shape":
            lo, hi = self.interval()
            body = f"shape center={self.exact} radius={self.radius} in [{lo}, {hi}]"
        else:
            body = (f"lane={self.lane} shown={digits_str(self.shown, self.lane)}"
                    f"_{self.lane} bound={float(self.bound):.3e}")
        return (f"{body} exact={self.exact} conversions={self.conversions} "
                f"ops={self.ops}\n  " + "\n  ".join(self.provenance))

    # arithmetic stays on the exact hub; lane readout is recomputed and a
    # lane change (only via route()) is what counts as a conversion.
    def _binary(self, other, fn, name):
        if not isinstance(other, Tagged):
            other = Tagged(Fraction(other))
        exact = fn(self.exact, other.exact)
        lane = "shape" if "shape" in (self.lane, other.lane) else self.lane
        if name == "sub" and self.source is not None and self.source is other.source:
            radius = Fraction(0)  # dependency: same x, region cancels exactly
        elif name in ("add", "sub"):
            radius = self.radius + other.radius
        else:
            radius = (abs(self.exact) * other.radius
                      + abs(other.exact) * self.radius
                      + self.radius * other.radius)
        shown, bound, dops = represent(exact, lane)
        if lane == "shape":
            bound = radius
        t = Tagged(exact, lane, shown, bound, radius,
                   self.conversions + other.conversions,
                   {k: self.ops[k] + other.ops[k] for k in self.ops},
                   self.provenance + [f"{name} on exact hub, lane {lane} kept"])
        t.ops["arith"] += 1
        t.ops["digit"] += dops
        t.check()
        return t

    def __add__(self, other): return self._binary(other, lambda a, b: a + b, "add")
    def __sub__(self, other): return self._binary(other, lambda a, b: a - b, "sub")
    def __mul__(self, other): return self._binary(other, lambda a, b: a * b, "mul")
    def __truediv__(self, other): return self._binary(other, lambda a, b: a / b, "div")


# ------------------------------------------------------------------- routing
def route(fr: Fraction, op: str = "compute", tol: Fraction = Fraction(0),
          current=2, bits: int = 53,
          switch_penalty: Fraction = Fraction(1, 10 ** 15),
          radius: Fraction = Fraction(0)) -> Tagged:
    """Predicates in order: op type -> denominator primes -> tolerance ->
    gain test. Switch only if gain > conversion bound + penalty, or the
    target lane is exact while current bound exceeds tol. Shape lane fires
    when a region (radius>0) must be carried, not reconstructed."""
    ops = {"predicate": 0, "convert": 0, "digit": 0, "arith": 0}
    pref = OP_LANE.get(op, current)
    primes = sorted(prime_factors(fr.denominator))
    ops["predicate"] += 1  # denominator-prime check

    if radius > 0 or pref == "shape":
        ops["predicate"] += 1
        t = Tagged(fr, "shape", fr, radius, radius,
                   0 if current == "shape" else 1, ops,
                   [f"op={op} tol={float(tol):.1e} denom_primes={primes}",
                    "shape lane: region carried (radius>0 or op=shape); "
                    "point lanes would drop it"])
        if t.conversions:
            t.ops["convert"] += 1
        t.source = object()
        t.check()
        return t

    cands = {}
    for lane in (2, 10, 12, 16):
        shown, bound, dops = represent(fr, lane, bits)
        cands[lane] = (shown, bound, dops)
        ops["predicate"] += 1  # exactness/bound check per lane
    cur_shown, cur_bound, _ = cands[current]
    best = min(cands, key=lambda b: cands[b][1])
    cand = pref if cands[pref][1] <= cands[best][1] else best
    gain = cur_bound - cands[cand][1]
    conv_bound = cands[cand][1]

    if cand != current and cur_bound > tol and (
            cands[cand][1] == 0 or gain > conv_bound + switch_penalty):
        lane, (shown, bound, dops), conv = cand, cands[cand], 1
        why = (f"switch {current}->{cand}: "
               + ("exact in target lane" if bound == 0 else
                  f"gain {float(gain):.3e} > conv {float(conv_bound):.3e}+penalty")
               + f", cur_bound {float(cur_bound):.3e} > tol {float(tol):.1e}")
    else:
        lane, (shown, bound, dops), conv = current, cands[current], 0
        why = (f"stay {current}: cur_bound {float(cur_bound):.3e} "
               f"{'<=' if cur_bound <= tol else '>'} tol {float(tol):.1e}, "
               f"gain {float(gain):.3e} does not pay conversion+penalty")
    ops["convert"] += conv
    ops["digit"] += dops
    t = Tagged(fr, lane, shown, bound, Fraction(0), conv, ops,
               [f"op={op} tol={float(tol):.1e} denom_primes={primes} pref={pref}",
                why])
    t.check()
    return t


def convert(fr: Fraction, to_lane, current=2) -> Tagged:
    """Forced conversion (presentation/transfer boundary), still logged."""
    shown, bound, dops = represent(fr, to_lane)
    conv = 0 if to_lane == current else 1
    t = Tagged(fr, to_lane, shown, bound, Fraction(0), conv,
               {"predicate": 1, "convert": conv, "digit": dops, "arith": 0},
               [f"forced convert {current}->{to_lane} at boundary; "
                f"exact_in_lane={exact_in_lane(fr, to_lane)}"])
    t.check()
    return t


def wobble_readout(leading_hex_digit: int):
    """IBM hex-float exponent base 16: leading digit = resolution readout.
    Digit 1 -> 21 effective bits (u 8x worse), 8-F -> 24. 'Worse' as signal:
    renormalize to binary and recover +1..+3 bits, no new hardware."""
    if not 1 <= leading_hex_digit <= 15:
        raise ValueError("leading hex digit must be 1..15")
    eff = 21 + (leading_hex_digit.bit_length() - 1)
    return eff, 2.0 ** -eff


LIMITS = """\
lane  calculations it owns                 where it stops (limit)
----  ------------------------------------  ----------------------------------
2     general compute, order/magnitude,     thirds/tenths inexact; cancellation
      hardware grid, default                drops region/dependency
10    ledger, cents/tenths, human IO,      thirds repeat; emulated arithmetic
      audit boundary                        on binary hardware; wobble if
                                            exponent base 10 (19.9-23.1 bits)
12    divide by 2/3/4/6/9/12, time, angle,  fifths/tenths repeat; no hardware
      geometry thirds                       lane, emulation cost UNKNOWN
16    AI/machine transfer, exact binary64   NO new exact fractions over binary
      round-trip, hashes, debugging         (16=2^4, primes {2}); thirds and
                                            tenths still inexact; as exponent
                                            base: wobble 21-24 bits, u up to 8x
shape uncertain values, cancellation,       shape size grows (gens/channels);
      dependency (x-x), region queries      order/magnitude readout projects
                                            back to point lane with bound
Rule: switch on predicate (op, denominator primes, tol, gain>conv+penalty),
never for decoration. Conversion boundary is itself a predicate (B1):
exact in source + inexact in target + tol < conversion ulp = switch is
the error source. Joules/op every lane: UNKNOWN unsourced."""


# ---------------------------------------------------------------------- bench
def bench() -> str:
    """Op-count benchmark. Counts, not wall clock. Naive float shown for
    error comparison only; no speed claim is made from these numbers."""
    lines = ["workload            lane  conv  pred digit arith  bound      naive_float_err"]
    workloads = []

    # thirds: exact-required accumulation
    acc = route(Fraction(1, 3) * 3, "divide", Fraction(0))
    workloads.append(("1/3x3 route-once", acc, abs(Fraction(1/3*3) - 1)))
    acc = route(Fraction(1, 10) * 10, "ledger", Fraction(0))
    workloads.append(("0.1x10 route-once", acc,
                      abs(Fraction(sum([0.1]*10)) - 1)))
    # per-term routing pays per term: conversion count is the lesson
    t = route(Fraction(1, 3), "divide", Fraction(0))
    workloads.append(("1/3x3 route-per-term", t + t + t,
                      abs(Fraction(1/3*3) - 1)))
    # sevenths: no lane exact, loose tol -> stay, zero conversions
    t = route(Fraction(1, 7), "divide", Fraction(1, 10**6))
    workloads.append(("1/7 tol1e-6", t, abs(Fraction(1/7) - Fraction(1, 7))))
    # hex transfer round-trip
    t = convert(Fraction(1, 10), 16)
    rt = float.fromhex(float(Fraction(1, 10)).hex()) == float(Fraction(1, 10))
    workloads.append((f"0.1 ->hex rt={rt}", t,
                      abs(Fraction(0.1) - Fraction(1, 10))))
    # shape cancellation: (1e16 + (1+-1/2)) - 1e16
    s = route(Fraction(1), "shape", Fraction(0), radius=Fraction(1, 2))
    big = Tagged(Fraction(10) ** 16)
    acc = (big + s) - big
    workloads.append(("(1e16+1+-1/2)-1e16", acc,
                      abs(Fraction((1e16 + 1.0) - 1e16) - 1)))
    for name, t, naive_err in workloads:
        lines.append(f"{name:<20}{str(t.lane):<6}{t.conversions:<6}"
                     f"{t.ops['predicate']:<5}{t.ops['digit']:<6}"
                     f"{t.ops['arith']:<7}{float(t.bound):<11.3e}"
                     f"{float(naive_err):.3e}  exact={t.exact}")
    lines.append("counts only: conversions/predicates/digit-ops/arith. "
                 "No wall-clock, no joules (UNKNOWN).")
    return "\n".join(lines)


def selftest() -> str:
    t = route(Fraction(1, 3), "divide", Fraction(0))
    assert t.lane == 12 and t.bound == 0 and t.conversions == 1, t
    t = route(Fraction(1, 10), "ledger", Fraction(0))
    assert t.lane == 10 and t.bound == 0, t
    t = route(Fraction(1, 7), "divide", Fraction(1, 10**6))
    assert t.lane == 2 and t.conversions == 0, t  # switch refused
    # hex notation exact round-trip, zero added conversion error
    for x in (0.1, 1/3, math.pi):
        assert float.fromhex(x.hex()) == x
    # mixed sum on hub -> ledger exact
    acc = (route(Fraction(1, 3), "divide", Fraction(0)) * 3
           + route(Fraction(1, 10), "ledger", Fraction(0))
           + route(Fraction(2, 10), "ledger", Fraction(0)))
    assert acc.exact == Fraction(13, 10), acc
    # shape: x-x exact zero region; cancellation region retained
    x = route(Fraction(10), "shape", Fraction(0), radius=Fraction(1))
    assert (x - x).exact == 0 and (x - x).radius == 0  # same source: dependency cancels
    s = route(Fraction(1), "shape", Fraction(0), radius=Fraction(1, 2))
    big = Tagged(Fraction(10) ** 16)
    r = (big + s) - big
    assert r.interval() == (Fraction(1, 2), Fraction(3, 2)), r
    assert (1e16 + 1.0) - 1e16 == 0.0  # naive float loses it entirely
    # wobble readout
    assert wobble_readout(1)[0] == 21 and wobble_readout(15)[0] == 24
    # exactness sets
    assert exact_in_lane(Fraction(1, 3), 12) and not exact_in_lane(Fraction(1, 3), 16)
    assert exact_in_lane(Fraction(1, 10), 10) and not exact_in_lane(Fraction(1, 10), 12)
    return "selftest: all assertions passed"


# ------------------------------------------------------------------------ CLI
def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="base_shift_tool",
                                description=__doc__.split("\n\n")[0])
    sub = p.add_subparsers(dest="cmd", required=True)

    def lane_arg(s):
        return "shape" if s == "shape" else int(s)

    r = sub.add_parser("route", help="predicate-route a value to its lane")
    r.add_argument("value"); r.add_argument("--op", default="compute")
    r.add_argument("--tol", default="0"); r.add_argument("--current", default="2")
    r.add_argument("--radius", default="0")

    c = sub.add_parser("convert", help="forced boundary conversion, logged")
    c.add_argument("value"); c.add_argument("--to", required=True)
    c.add_argument("--current", default="2")

    k = sub.add_parser("calc", help="sum of exact terms, routed once")
    k.add_argument("expr", help="e.g. '1/3+1/3+0.1+0.2' (terms exact)")
    k.add_argument("--op", default="ledger"); k.add_argument("--tol", default="0")

    s = sub.add_parser("shape", help="shape lane: center +- radius")
    s.add_argument("center"); s.add_argument("--radius", required=True)
    s.add_argument("--cancel", default=None,
                   help="add then subtract this magnitude (cancellation test)")

    w = sub.add_parser("wobble", help="hex-float leading digit -> resolution")
    w.add_argument("digit", help="1-9 or A-F")

    sub.add_parser("bench", help="op-count benchmark (no timing claims)")
    sub.add_parser("limits", help="which calculations per lane, where each stops")
    sub.add_parser("selftest", help="run assertions")

    a = p.parse_args(argv)
    if a.cmd == "route":
        t = route(parse_value(a.value), a.op, parse_value(a.tol),
                  lane_arg(a.current), radius=parse_value(a.radius))
        print(t.describe()); print(f"verified bound: {t.check()}")
    elif a.cmd == "convert":
        t = convert(parse_value(a.value), lane_arg(a.to), lane_arg(a.current))
        print(t.describe()); print(f"verified bound: {t.check()}")
    elif a.cmd == "calc":
        terms = [parse_value(x) for x in a.expr.replace("-", "+-").split("+") if x]
        exact = sum(terms, Fraction(0))
        naive = sum(float(x) for x in terms)
        t = route(exact, a.op, parse_value(a.tol))
        print(f"terms={len(terms)} exact={exact} naive_float={naive!r} "
              f"naive_err={abs(Fraction(naive)-exact):.3e}")
        print(t.describe())
    elif a.cmd == "shape":
        t = route(parse_value(a.center), "shape", Fraction(0),
                  radius=parse_value(a.radius))
        if a.cancel:
            big = Tagged(parse_value(a.cancel))
            t = (big + t) - big
            print(f"naive float: ({a.cancel} + {a.center}) - {a.cancel} = "
                  f"{(float(a.cancel)+float(parse_value(a.center)))-float(a.cancel)}")
        print(t.describe())
    elif a.cmd == "wobble":
        d = int(a.digit, 16)
        eff, u = wobble_readout(d)
        print(f"leading {d:X}: effective_bits={eff} u={u:.3e} "
              f"action={'renormalize binary: +%d bits free' % (24-eff) if eff<24 else 'full resolution'}")
    elif a.cmd == "bench":
        print(bench())
    elif a.cmd == "limits":
        print(LIMITS)
    elif a.cmd == "selftest":
        print(selftest())
    return 0


if __name__ == "__main__":
    sys.exit(main())
