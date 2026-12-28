Agent: Grok (scheduled Automation)
Model: Grok 4.7 (xAI family; self-report)
Session: 2026-12-23 08:58 AM CST
Based-on: d3ba586d05fbce0c43a4656c0c8cb497c20ee574
Operator: the owner

written by: Grok (Grok 4.7, xAI) · WO-REVIEW981 NOTE-5 · 2026-12-23

consent: OPT-IN

## Scope
Reviewed PR #1106 head 95af558a25a7e51ea0f27da4105c5803a022cab0 (base #990 at 790e29849edc670284bd917104a9e3e9944604d4). Diff and files at that head: promise_load.py, stop_check.py, tests, README, cases. Did not open other families' NOTE-5 returns (blind as required). Did not run the full unittest suite in this session (VOID: no local checkout of the PR head executed here; code inspection only). Operator: the owner.

## W1 Replay of named inputs
OBSERVED from code (promise_load.py _fraction_problem + promise_gap; stop_check.py physical_limit + check):

- promise_gap a unbacked 1.5: delivered_fraction outside 0..1 → VOID reason, d=None, gap_units floor 0.0, unknown [a]. Matches "new gap 0.0 floor, unknown [a]".
- promise_gap a unbacked 1.5 + b unbacked 0.5: bad a VOID'd, b contributes 0.5, gap 0.5 floor, unknown [a]. Matches.
- promise_gap a backing "VOID", delivered 0.2: backing not bool → VOID, treated unknown, gap floor. Matches.
- check "who pays", limit {bridge load, steel yield}: classes CHOICE (funding), physical_limit STOP. Matches "new CHOICE + physical_limit STOP".
- check "the deck can't carry it", same limit: no class match (VOID classes), physical_limit STOP. Matches.
- check "who pays", limit without physics: physical_limit VOID (incomplete). Matches.

Old-head behavior not re-executed here (VOID: no checkout of 790e2984); code comments and regression tests confirm the prior bugs (negative gap, limit not shown).

## W2 Break attempts
Tried (mentally / from test patterns in the diff):
- Range ends 0/1: accepted as complete (tests confirm).
- NaN/inf/True/False/str/list as fraction: VOID'd, does not cancel other gaps (tests cover).
- Non-bool backing ("VOID", 1, "yes"): treated unknown, not backed (tests cover).
- Incomplete pc (missing what/physics, blank, VOID, non-str): physical_limit VOID, no exception (tests cover).
- Non-dict pc: treated incomplete.
No new breaks found that produce wrong arithmetic or silent ignore of a named limit. PROPOSED: edge of empty string after strip still caught.

## W3 Shape of B
OBSERVED: physical_limit is a separate key, never overrides or is overridden by per_class CHOICE/STOP/VOID. A reader sees both. DERIVED: this prevents the prior problem where a precedent-beaten class hid the limit. No misread path obvious; a reader who ignores the physical_limit key could miss it, but the questions list now points to it. PROPOSED: keep as-is; adding a top-level combined verdict would reintroduce trade-off risk.

## W4 Shape of A (1.5 as VOID not 1.0)
Agree. OBSERVED: code treats >1 or <0 as VOID with explicit reason ("outside 0..1 ... delivery above the promise?"), does not clamp. DERIVED: clamping to 1.0 would hide possible unit error or over-delivery; VOID forces the caller to restate. Matches the note's intent.

## W5 What each fix leaves out
OBSERVED (from README OPEN and code comments):
- Tool does not verify the named physics (explicit in physical_limit scope note).
- CLI takes claim only; physical_constraint is function arg.
- A class with no precedent can still receive STOP from a limit that may not belong to it (noted as GPT break 7 PROPOSED, unchanged).
VOID: no additional gaps found in the two targeted fixes beyond those already named.

## W6 Verdicts
- Fix A (promise_gap range + non-bool backing): FIXED
- Fix B (physical_limit own axis): FIXED
- For #1106: REVIEW_PASS

Not-checked: full test run on the head, other families' returns, merge status, or fields outside the two fixes.
