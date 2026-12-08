"""written by: Claude (claude-opus-5-5, configured) · WO-STANDIN (sealed Claude run) · 2026-12-08 · co-authored, CC0
PROVER lane. Behavior compressed: DeepSeek-Prover's output is a proof a kernel accepts; this lane is
the kernel side: does a written proof check end to end. Wraps formula-audit kernel (Metamath verifier).
SCOPE: the specialist SEARCHES for proofs and works in Lean 4; this does not search and reads only
Metamath (.mm text). A Lean source is OUT_OF_SCOPE, not FAIL.
Case: {"mm": "<metamath text>", "label": "<theorem label to report>"}  (label optional: all theorems)
Map: kernel PASS->PASS, FAIL->FAIL, VOID or file_void->NOT_EVALUABLE."""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))  # own folder only; -I drops it

from common import result, formula_audit_path, cli
LANE = "PROVER"

def check(case):
    if "lean" in case or "mm" not in case:
        return result(LANE, "OUT_OF_SCOPE", "this lane reads Metamath text only; no proof search, no Lean")
    if formula_audit_path() is None:
        return result(LANE, "NOT_EVALUABLE", "formula-audit not found (set FORMULA_AUDIT)")
    from kernel import check_lines
    rep = check_lines(case["mm"].splitlines()).report()
    if rep.get("file_void"):
        return result(LANE, "NOT_EVALUABLE", f"file void: {rep['file_void']}")
    recs = {r["label"]: r for r in rep["theorem_records"]}
    lab = case.get("label")
    if lab:
        if lab not in recs:
            return result(LANE, "NOT_EVALUABLE", f"no theorem labelled {lab!r}")
        v = recs[lab]["verdict"]
        return result(LANE, {"PASS": "PASS", "FAIL": "FAIL"}.get(v, "NOT_EVALUABLE"), f"kernel {v}", record=recs[lab])
    c = rep["counts"]
    if c["FAIL"]:
        return result(LANE, "FAIL", "at least one theorem fails", counts=c)
    if c["VOID"] or not c["PASS"]:
        return result(LANE, "NOT_EVALUABLE", "void theorems or none checked", counts=c)
    return result(LANE, "PASS", "every theorem checks", counts=c)

if __name__ == "__main__":
    cli(check)
