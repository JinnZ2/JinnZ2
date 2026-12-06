#!/usr/bin/env python3
"""nolang.py -- E9, the no-language encoding: deterministic checks with no corpus behind them.
Co-authored, CC0. Stdlib only (fractions), no network, no model.

Owner, by voice 2026-12-06 10:25, on adding a "no language" encoding class: "I would love that ...
that would help all of us to like really anchor ourselves".

Status: PROPOSED. Passes its selftest and the pilot in formal_v0.1.json. Not established: that
the FORMALIZATION is right. Turning a sentence into the record below is a language step, done by
whoever writes the record (here: Claude, who also wrote the keys, so the pilot shares its author
with the answers). E9 removes language from the evaluation, not from the setup.

A formal record (one per claim):
  {"id", "inputs": {name: {"value": "7000", "unit": "USD/t", "anchor": "path@commit: quote"}},
   "expr": [op, arg, arg],            ops: mul, div, add, sub, pow (exponent an integer), ratio
                                       args: an input name, a number string, or a nested expr
   "claimed": {"value": "70", "unit": "USD/kg", "relation": "eq"},   relation: eq (default) |
                                       gt | lt | ge | le  ("more than 2" is gt 2, not eq 2 with a
                                       tolerance; WO-X9: four families had four workarounds)
   "tolerance": "0.05"}               relative; "0" means exact
Units: products of base symbols with integer exponents, written like "USD/t", "kg*m/s^2", "1".
Conversions are explicit inputs (e.g. "kg_per_t": {"value": "1000", "unit": "kg/t"}); nothing is
converted silently.

The tolerance must be a number >= 0. It applies only to relation eq; with gt / lt / ge / le
it must be 0 or absent, and a relative tolerance on a claimed 0 is undefined (both
NOT_EVALUATED, WO-X10). NOT_EVALUATED is never counted as a pass or as "not false".

Verdicts, two separate layers, never merged:
  dimensions  DIM_MATCH | DIM_MISMATCH
  value       VALUE_MATCH | VALUE_MISMATCH | NOT_EVALUATED (dimensions failed)
"""
import json
import re
import sys
from fractions import Fraction

TOKEN = re.compile(r"([A-Za-z_%$]+)(?:\^(-?\d+))?")


def unit(s):
    """'USD/t' -> {'USD': 1, 't': -1}. '1' or '' -> {}."""
    s = (s or "").replace(" ", "")
    if s in ("", "1"):
        return {}
    num, _, den = s.partition("/")
    out = {}
    for part, sign in ((num, 1), (den, -1)):
        if not part or part == "1":
            continue
        for tok in part.split("*"):
            m = TOKEN.fullmatch(tok)
            if not m:
                raise ValueError(f"unit token {tok!r}")
            out[m.group(1)] = out.get(m.group(1), 0) + sign * int(m.group(2) or 1)
    return {k: v for k, v in out.items() if v}


def _mul(a, b, sign=1):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + sign * v
    return {k: v for k, v in out.items() if v}


def evaluate(expr, inputs):
    """Returns (Fraction value, unit dict). Exact arithmetic throughout."""
    if isinstance(expr, str):
        if expr in inputs:
            i = inputs[expr]
            return Fraction(i["value"]), unit(i.get("unit"))
        return Fraction(expr), {}
    op, *args = expr
    vals = [evaluate(a, inputs) for a in args]
    (x, ux), (y, uy) = vals[0], vals[1]
    if op == "mul":
        return x * y, _mul(ux, uy)
    if op in ("div", "ratio"):
        return x / y, _mul(ux, uy, -1)
    if op in ("add", "sub"):
        if ux != uy:
            raise TypeError(f"{op} of unlike units {ux} and {uy}")
        return (x + y if op == "add" else x - y), ux
    if op == "pow":
        if uy or y.denominator != 1:
            raise TypeError("pow needs a whole, unitless exponent")
        n = int(y)
        return x ** n, {k: v * n for k, v in ux.items()}
    raise ValueError(f"op {op!r}")


def check(rec):
    try:
        got, gu = evaluate(rec["expr"], rec["inputs"])
    except TypeError as e:
        return "DIM_MISMATCH", "NOT_EVALUATED", str(e)
    want, wu = Fraction(rec["claimed"]["value"]), unit(rec["claimed"].get("unit"))
    if gu != wu:
        return "DIM_MISMATCH", "NOT_EVALUATED", f"computed unit {gu} vs claimed {wu}"
    rel = rec["claimed"].get("relation", "eq")
    # WO-X10 (Indus, GPT): the tolerance is validated on every path, never dropped silently
    try:
        tol = Fraction(str(rec.get("tolerance", "0")))
    except (ValueError, ZeroDivisionError):
        return "DIM_MATCH", "NOT_EVALUATED", f"tolerance {rec.get('tolerance')!r} is not a number"
    if tol < 0:
        return "DIM_MATCH", "NOT_EVALUATED", f"tolerance {rec.get('tolerance')!r} is negative"
    if rel != "eq":
        ok = {"gt": got > want, "lt": got < want, "ge": got >= want, "le": got <= want}.get(rel)
        if ok is None:
            return "DIM_MATCH", "NOT_EVALUATED", f"relation {rel!r} not in eq, gt, lt, ge, le"
        if tol != 0:
            return "DIM_MATCH", "NOT_EVALUATED", (
                f"tolerance {rec.get('tolerance')!r} with relation {rel!r}: a band on a bound "
                "changes the claim; write tolerance 0 or leave it out, or move the bound")
        return "DIM_MATCH", "VALUE_MATCH" if ok else "VALUE_MISMATCH", \
            f"computed {float(got):.6g} {rel} {float(want):.6g}: {ok} (exact)"
    if want == 0 and tol != 0:
        return "DIM_MATCH", "NOT_EVALUATED", (
            "claimed 0 with a relative tolerance: undefined (Indus, WO-X10); use tolerance 0")
    off = abs(got - want) / abs(want) if want else abs(got)
    v = "VALUE_MATCH" if off <= tol else "VALUE_MISMATCH"
    return "DIM_MATCH", v, f"computed {float(got):.6g}, claimed {float(want):.6g}, {'relative' if want else 'absolute'} off {float(off):.3g}, tolerance {float(tol)}"


def _selftest():
    base = {"inputs": {"p": {"value": "7000", "unit": "USD/t"},
                       "k": {"value": "1000", "unit": "kg/t"}},
            "expr": ["div", "p", "k"], "tolerance": "0"}
    ok = check(dict(base, claimed={"value": "7", "unit": "USD/kg"}))[:2] == ("DIM_MATCH", "VALUE_MATCH")
    ok &= check(dict(base, claimed={"value": "70", "unit": "USD/kg"}))[:2] == ("DIM_MATCH", "VALUE_MISMATCH")
    ok &= check(dict(base, claimed={"value": "7", "unit": "t/yr"}))[0] == "DIM_MISMATCH"
    ok &= check({"inputs": {"a": {"value": "1", "unit": "kg"}, "b": {"value": "1", "unit": "s"}},
                 "expr": ["add", "a", "b"], "claimed": {"value": "2", "unit": "kg"}})[0] == "DIM_MISMATCH"
    two = {"inputs": {"m": {"value": "42.57", "unit": "MMBtu/t"}, "n": {"value": "20.13", "unit": "MMBtu/t"}},
           "expr": ["div", "m", "n"]}
    ok &= check(dict(two, claimed={"value": "2", "unit": "1", "relation": "gt"}))[1] == "VALUE_MATCH"
    ok &= check(dict(two, claimed={"value": "1", "unit": "1", "relation": "lt"}))[1] == "VALUE_MISMATCH"
    ok &= check(dict(two, claimed={"value": "2", "unit": "1", "relation": "about"}))[1] == "NOT_EVALUATED"
    ok &= check(dict(two, claimed={"value": "2", "unit": "1", "relation": "gt"}, tolerance="0.5"))[1] == "NOT_EVALUATED"
    ok &= check(dict(two, claimed={"value": "2", "unit": "1", "relation": "gt"}, tolerance="x"))[1] == "NOT_EVALUATED"
    ok &= check(dict(two, claimed={"value": "2", "unit": "1", "relation": "gt"}, tolerance="0"))[1] == "VALUE_MATCH"
    zero = {"inputs": {"a": {"value": "1/20", "unit": "1"}}, "expr": ["mul", "a", "1"]}
    ok &= check(dict(zero, claimed={"value": "0", "unit": "1"}, tolerance="0.1"))[1] == "NOT_EVALUATED"
    ok &= check(dict(zero, claimed={"value": "0", "unit": "1"}, tolerance="0"))[1] == "VALUE_MISMATCH"
    print("SELFTEST", "PASS" if ok else "FAIL")
    return 0 if ok else 1


def main(argv):
    if argv[1:] == ["--selftest"]:
        return _selftest()
    if len(argv) != 2:
        print(__doc__)
        return 2
    recs = json.load(open(argv[1], encoding="utf-8"))
    for r in recs["records"]:
        d, v, why = check(r)
        print(f"{r['id']}  {d}  {v}  ({why})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
