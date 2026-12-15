"""written by: Claude (claude-opus-5-5, configured) · WO-STANDIN (sealed Claude run) · 2026-12-08 · co-authored, CC0
PHYSICS lane. Behavior compressed: a PhysicsNeMo surrogate predicts a field that should obey its law.
This lane checks a GIVEN field against the law; it predicts nothing.
Three checks, exact (Fractions; floats are converted exactly, never rounded):
  units         formula dimensions agree        (wraps formula-audit unitaudit)
  conservation  a 1D field series, sum(u)*dx changes by exactly the declared flux in/out
                each step, within tolerance (boundary: insulated | periodic | flux)
  heat_residual explicit FTCS heat step  u' - u - r*(u[i-1]-2u[i]+u[i+1]) = 0 in the interior,
                boundaries per declared condition; max |residual| <= tolerance
SCOPE: no 2D/3D, no Navier-Stokes, no learned surrogate, no adaptive meshes; an unlisted law
or dimension is OUT_OF_SCOPE. A missing boundary condition is NOT_EVALUABLE, never assumed."""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))  # own folder only; -I drops it

from fractions import Fraction as F
from common import result, formula_audit_path, cli
LANE = "PHYSICS"

def _f(x):
    return F(x) if not isinstance(x, str) else F(x)

def _units(case):
    if formula_audit_path() is None:
        return result(LANE, "NOT_EVALUABLE", "formula-audit not found (set FORMULA_AUDIT)")
    from unitaudit.check import check_formula
    r = check_formula({"formula": case["formula"], "symbols": case["symbols"]})
    v = r["verdict"]
    return result(LANE, {"PASS": "PASS", "FAIL": "FAIL"}.get(v, "NOT_EVALUABLE"),
                  f"unitaudit {v}" + (f": {r.get('void_reason') or r.get('located_error')}" if v != "PASS" else ""))

def _series(case):
    s = case.get("series")
    if not s or len(s) < 2 or len({len(u) for u in s}) != 1 or len(s[0]) < 3:
        return None, "series needs >= 2 steps of equal length >= 3"
    return [[_f(x) for x in u] for u in s], None

def _conservation(case):
    s, err = _series(case)
    if err:
        return result(LANE, "NOT_EVALUABLE", err)
    bc = case.get("boundary")
    if bc not in ("insulated", "periodic", "flux"):
        return result(LANE, "NOT_EVALUABLE", "boundary not declared (insulated | periodic | flux); not assumed")
    dx, tol = _f(case.get("dx", 1)), _f(case.get("tolerance", 0))
    flux = [_f(x) for x in case.get("net_flux_in", [])] if bc == "flux" else [F(0)] * (len(s) - 1)
    if len(flux) != len(s) - 1:
        return result(LANE, "NOT_EVALUABLE", "flux boundary needs one net_flux_in per step")
    worst, at = F(0), None
    for k in range(len(s) - 1):
        d = abs((sum(s[k + 1]) - sum(s[k])) * dx - flux[k])
        if d > worst:
            worst, at = d, k
    st = "PASS" if worst <= tol else "FAIL"
    return result(LANE, st, f"max |change - flux| = {worst} (tol {tol})", step=at, max_error=str(worst))

def _heat(case):
    s, err = _series(case)
    if err:
        return result(LANE, "NOT_EVALUABLE", err)
    bc = case.get("boundary")
    if bc not in ("insulated", "periodic", "fixed"):
        return result(LANE, "NOT_EVALUABLE", "boundary not declared (insulated | periodic | fixed); not assumed")
    if "r" not in case:
        return result(LANE, "NOT_EVALUABLE", "r = alpha*dt/dx^2 not given")
    r, tol = _f(case["r"]), _f(case.get("tolerance", 0))
    if r > F(1, 2):
        return result(LANE, "OUT_OF_SCOPE", f"r = {r} > 1/2: explicit scheme unstable; residual check not meaningful")
    n, worst, at = len(s[0]), F(0), None
    for k in range(len(s) - 1):
        u, v = s[k], s[k + 1]
        for i in range(n):
            if bc == "periodic":
                l, rr = u[i - 1], u[(i + 1) % n]
            elif bc == "insulated":           # mirror (zero gradient, conservative ghost cell)
                l = u[i - 1] if i > 0 else u[i]
                rr = u[i + 1] if i < n - 1 else u[i]
            else:                              # fixed: ends must not change
                if i in (0, n - 1):
                    d = abs(v[i] - u[i])
                    if d > worst:
                        worst, at = d, (k, i)
                    continue
                l, rr = u[i - 1], u[i + 1]
            d = abs(v[i] - u[i] - r * (l - 2 * u[i] + rr))
            if d > worst:
                worst, at = d, (k, i)
    st = "PASS" if worst <= tol else "FAIL"
    return result(LANE, st, f"max |residual| = {worst} (tol {tol})", at=at, max_error=str(worst))

CHECKS = {"units": _units, "conservation": _conservation, "heat_residual": _heat}

def check(case):
    c = CHECKS.get(case.get("check"))
    if c is None:
        return result(LANE, "OUT_OF_SCOPE", f"no check {case.get('check')!r}; lane has {sorted(CHECKS)}")
    try:
        return c(case)
    except (ValueError, TypeError, ZeroDivisionError, KeyError) as e:
        return result(LANE, "NOT_EVALUABLE", f"bad input: {type(e).__name__}: {e}")

if __name__ == "__main__":
    cli(check)
