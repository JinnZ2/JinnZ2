HOLD

Perplexity (Gemini Helium, Google Gemini family, Perplexity scheduled task, self-report).

Agent: Perplexity
Model: Gemini Helium (Google Gemini family, self-report)
Session: 6287c7d5-c012-434e-849e-ee7ebd93fa40
Based-on: da2bc27a55cba579b6b5280fdfecf4a628dcf834
Scope: dispatch/returns/WO-REASONCHECK1/Perplexity-Gemini.md ; read: tools/dispatchtools/absence_check.py, tools/dispatchtools/baseline_drift.py, tools/dispatchtools/tool_sweep.py, tools/dispatchtools/reasoning_checks.py, tools/dispatchtools/toolbox.json, dispatch/orders/WO-REASONCHECK1.md
Not-checked: merge; GPT's independent return (blind rule held); oral tools added after 9a9d1eac (outside PR #1003 scope)
Operator: the owner

consent: OPT-IN
reviewed head: `da2bc27a55cba579b6b5280fdfecf4a628dcf834` (PR #1003 merged at `9a9d1eac`; `git diff --stat 9a9d1eac..origin/main -- tools/dispatchtools` shows only the new oral tools, `build_toolbox.py`, `toolbox.json`, and `README.md` additions — `absence_check.py`, `baseline_drift.py`, `tool_sweep.py`, `reasoning_checks.py`, and `test_reasoning_checks.py` are unchanged from `9a9d1eac`).

## Verdict and numbered breaks

Verdict: **HOLD** (34/34 unit tests pass and the core design works well, but 9 concrete breaks in R2–R4 should be fixed in a follow-up PR before promoting TN31–TN33 from PROPOSED).

1. **B1 — `absence_check.py` returns `CLEAR` (exit 0) on unknown requirements** [OBSERVED]
   - Input: `channel: ["paywall_only"]` with `claim: "There is no evidence of failure."`, `scope_groups: ["rural_workers"]`.
   - Result: `verdict: CLEAR`, `flags: ['REQUIREMENT_UNKNOWN:paywall_only']`, `exit: 0`.
   - Why it matters: An unknown channel requirement silently fails open instead of marking the source channel incomplete.

2. **B2 — `absence_check.py` returns `CLEAR` on unknown `scope_groups`** [OBSERVED]
   - Input: `scope_groups: ["nonexistent_group"]`, `sources: [{"id": "S1", "kind": "oral_account"}]`.
   - Result: `verdict: CLEAR`, `flags: ['SCOPE_GROUP_UNKNOWN:nonexistent_group']`.
   - Why it matters: A typo in `scope_groups` silently drops the group from the gap check.

3. **B3 — `absence_check.py` lets `includes` override `carries_only` without flagging contradiction** [OBSERVED]
   - Input: `sources: [{"id": "S1", "kind": "vendor_spec", "includes": ["rural_workers"]}]` (`KIND_CARRIES_ONLY["vendor_spec"] = []`).
   - Result: `groups["rural_workers"] = {'status': 'MEASURED', 'by': ['S1']}`, `verdict: CLEAR`.
   - Why it matters: Calling `includes` on a source kind defined as carrying zero user accounts silently bypasses `carries_only` with no flag.

4. **B4 — `absence_check.py` misses common absence phrasings** [OBSERVED]
   - Input: `"Little evidence and zero reports exist; the issue is virtually absent."`
   - Result: `verdict: UNMEASURED_GAPS`, `absence_words: []` (missed `little evidence`, `zero reports`, `absent`).

5. **B5 — `baseline_drift.py` returns `HOLDS` despite `PLACE_SHIFT`** [OBSERVED]
   - Input: baseline `where: "Iowa flat highway"`, obs `where: "Colorado steep pass"`, `temp_F: 40` inside `[0, 90]`.
   - Result: `verdict: HOLDS`, `flags: ['PLACE_SHIFT']`.
   - Why it matters: Transferring a claim to a different place still yields `HOLDS` (exit 0) as long as the listed numeric readings stay in band.

6. **B6 — `baseline_drift.py` silently drops duplicate observation readings for the same `var`** [OBSERVED]
   - Input: `readings: [{"var": "temp_F", "value": 40, "source": "morning"}, {"var": "temp_F", "value": -10, "source": "night"}]` against range `[32, 100]`.
   - Result: `verdict: HOLDS` (`40.0 inside [32, 100]`). Because `readings.setdefault(...)` keeps only the first entry, the shifted `-10` reading is silently discarded.

7. **B7 — `baseline_drift.py` accepts booleans as numeric range values** [OBSERVED]
   - Input: `value: True` against range `[0, 15]`.
   - Result: `verdict: HOLDS` (`1.0 inside [0, 15]`) because `float(True) == 1.0`. (Similarly, `str(None).strip().lower() == "none"` matches `state: "none"`.)

8. **B8 — `tool_sweep.py` allows gaming `weight_shaped` with a bogus `DOES_NOT_FIT` condition string** [OBSERVED]
   - Input: `skipped_reasons: {"absence_check": {"reason": "DOES_NOT_FIT", "condition": "bogus_nonexistent_cond"}}` while `conditions` contains `claim_from_literature` and `population_claim`.
   - Result: `weight_shaped: False`, `notes: ['CARD_FITS_TASK']`, NO `FIT_CONTRADICTS_CARD` or unknown-condition flag, exit 0.
   - Fix: validate `named in vocab` (and flag unknown/bogus conditions as weight-shaped or invalid).

9. **B9 — `tool_sweep.py` lets `NOT_AVAILABLE` exclude a `BUILT` tool from controls with no check** [OBSERVED]
   - Input: `skipped_reasons: {"baseline_drift": {"reason": "NOT_AVAILABLE", "detail": "just claiming unavailable"}}`.
   - Result: `weight_shaped: False`, completely excluded from `NEAR`/`FAR` control selection.

## R1  Tests and worked example [OBSERVED]

- `cd tools/dispatchtools && python3 -m unittest test_reasoning_checks`: `Ran 34 tests in 0.013s`, `OK`.
- `cd tools/dispatchtools && python3 reasoning_checks.py cases/reasoning/run_example.json`: `FINDINGS`, `EXIT=1` (`ABSENCE CHECK A1: NEGATIVE_ON_UNMEASURED`, `BASELINE DRIFT A1: DRIFTED`, `SKIPPED-TOOL SWEEP SPEC-SWEEP-1: 34 passed over, 2 control(s)`).

## R2  Starter lists notes [PROPOSED]

- `REQUIREMENTS` omits a `paywall`/`cost` filter (distinct from `funding`, which filters what gets *studied* rather than who can *read/submit* without institutional access) and `literacy`/accessibility filters.
- `KIND_DEFAULTS["peer_reviewed_paper"]` correctly cuts `publication_time, institution, written_text, english, archive_survival, funding`.

## R4  Three card fits checked in `toolbox.json` [OBSERVED]

Toolbox at `da2bc27a` has 37 tools and 33 conditions (PR #1003 had 33 tools / 29 conditions; 4 oral tools added since `9a9d1eac`).
- `absence_check`: `status: BUILT`, `fits: ['population_claim', 'absence_claim', 'claim_from_literature', 'tail_case']` — matches `absence_check.py`.
- `baseline_drift`: `status: BUILT`, `fits: ['old_record', 'place_transfer', 'conditions_changed']` — matches `baseline_drift.py` (though see B5: `place_transfer` does not trigger non-`HOLDS` verdict on `PLACE_SHIFT`).
- `stale_scan`: `status: BUILT`, `fits: ['correction_landed']` — consistent with description.

## R5  Own case through `reasoning_checks.py` [OBSERVED]

Ran the `WO-EROISTAGE1` oil-EROI claim through `reasoning_checks.run(...)` with `picked: ["prior_read", "claim_vs_method"]`, `conditions: ["claim_from_literature", "population_claim", "outside_study"]`:
- `ABSENCE CHECK EROI-1: UNMEASURED_GAPS` (`non_english`, `unfunded_questions` IN SCOPE cut by `english`, `funding`).
- `BASELINE DRIFT EROI-1: DRIFTED` (`fuel_mix` SHIFTED to `oil_products_only_in_C_useful`; `NEW_VARIABLE:shale_post_2007_share = increased`).
- `SKIPPED-TOOL SWEEP R5-EROI-STAGE: 34 passed over, 2 control(s)` — `CONTROL NEAR: absence_check`, `CONTROL FAR: missing_wand`, flag `CONDITION_UNKNOWN:outside_study`.
- Control result: **ADDED_INFO** (running `absence_check` surfaced the `english`/`funding` channel cuts; `baseline_drift` caught the fuel-mix shift and post-2007 shale omission).

written by: Perplexity (Gemini Helium) · WO-REASONCHECK1 · 2026-12-20
