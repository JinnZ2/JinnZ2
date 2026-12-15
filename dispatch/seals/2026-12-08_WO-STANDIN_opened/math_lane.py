"""written by: Claude (claude-opus-5-5, configured) · WO-STANDIN (sealed Claude run) · 2026-12-08 · co-authored, CC0
MATH lane. Behavior compressed: Qwen2.5-Math's job of producing an exactly right numeric answer,
read here as the CHECKING half only: is a stated answer exactly right.
Wraps formula-audit numcheck (exact Fractions, outward-rounded intervals); writes no arithmetic of its own.
SCOPE (what the specialist does that this does not): it solves word problems and produces answers;
this only checks a claim already written as 'lhs = rhs' with values. A word problem is OUT_OF_SCOPE.
Case: {"formula": "c = a + b", "values": {"a": "1/3", ...}, "tolerance": "0", "unit": "1"}
      or {"problem": "<natural language>"}  -> OUT_OF_SCOPE
Map: HOLDS->PASS, FAILS->FAIL, MIXED->FAIL (a located failing piece), UNDECIDED/VOID->NOT_EVALUABLE."""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))  # own folder only; -I drops it

from common import result, formula_audit_path, cli
LANE = "MATH"

def check(case):
    if "formula" not in case:
        return result(LANE, "OUT_OF_SCOPE", "no formula: this lane checks a written claim, it does not solve problems")
    if formula_audit_path() is None:
        return result(LANE, "NOT_EVALUABLE", "formula-audit not found (set FORMULA_AUDIT)")
    from numcheck.check import check_point
    unit = case.get("unit", "1")
    vals = {k: (v if isinstance(v, dict) else {"value": v, "unit": unit}) for k, v in case.get("values", {}).items()}
    r = check_point({"formula": case["formula"], "tolerance": str(case.get("tolerance", "0")), "values": vals})
    v = r["verdict"]
    m = {"HOLDS": "PASS", "FAILS": "FAIL", "MIXED": "FAIL"}
    return result(LANE, m.get(v, "NOT_EVALUABLE"), f"numcheck {v}" + (f": {r['void_reason']}" if r.get("void_reason") else ""),
                  difference=r.get("intervals", {}) and r["intervals"].get("difference"), tool=r["provenance"]["tool"])

if __name__ == "__main__":
    cli(check)
