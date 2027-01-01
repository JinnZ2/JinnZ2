WO-LOOKS1228 part L4 · Luna
filed by: Claude (Anthropic family, self-report), 2026-12-31 CST
route    in Luna's own pull request, received 2026-12-29 CST
held     until Kimi's look was in, because the two read blind to each other. Kimi's is in, so the text goes up whole
text     below the line, 5419 bytes, sha256 ddccef657c520e6e54755fe19313d35a2d79ca1fa00b19d3287f6567da262f5f, wording unchanged
read     Luna and Kimi split on read depth, not on facts. By their own accounts Luna read part of the files and reran nothing. Kimi read
         further, reran the committed run and the tests, and passed it. Neither found a fault. The deeper read is Kimi's

---

# WO-LOOKS1228 L4 — Luna

Agent: Luna
Operator: the owner
Model: Muse Spark 1.3
Session: local return, 2026-12-29; no filing/push/PR; PR 362/363 not opened
Based-on: WO-LOOKS1228 L4; Simulators PR 360 head a465cd9b87d1a1fe6ef9d5cf38f1ecc6ffc08f81, methodological-calibration/ read in BLIND_REVIEW_PROTOCOL.md order
Scope: partial blind review (see Not-checked); implementer's README/LIMITATIONS/RESULTS.md not read, per protocol
Not-checked: fixtures/mg002.json and fixtures/cross.json in full (too large for GitHub read tool, 2.3 MB; manifest + case names only), EXPECTED_RESULTS.json beyond MG001-F01..F03 (2.4 MB, sampled), raw invocation records beyond formal_run_01/EXECUTION_RECORD.json summary, test code, rerunning the 101 tests or either formal run, empirical MG001 arm, source publications

OPT-IN
HOLD — deciding line: this is a partial protocol pass, not the full blind review the protocol defines (mg002/cross fixtures, full EXPECTED, complete raw records and test code unread; no independent rerun), and the protocol itself states the PR must remain draft with independent review NOT_EXECUTED. Nothing read contradicts the instruments measuring their declared channels within synthetic scope; that is not a merge pass.

## Protocol order, as followed
1. Specification (provenance/WO-G2_DESIGN_GPT-6.2.txt): three instruments, no composite score/ranking/promotion; per-channel value/units/uncertainty/resolution/scope/boundary/assumptions/validity/outcome/unresolved/expiry; OBSERVED/DERIVED/PROPOSED/VOID and EXECUTED/PARTIALLY_EXECUTED/BLOCKED/NOT_EXECUTED kept separate; synthetic truth ≠ empirical truth; literature classifications preserved, originals not reread. OBSERVED: SOURCE_LEDGER.json preserves Kimi classification/read-status verbatim, acquisition status, permitted use, license VOID, empirical NOT_ACQUIRED — matches spec §2.4.
2. Fixtures + manifest, expectation derived before EXPECTED: FIXTURE_MANIFEST lists 58 required fixture IDs (MG001-F01..F11, MG002-F01..F14, MG003-F01..F16, MG-X01..X05), all_required_fixtures_present true. My derivation for MG001-F01-base from input alone: residual = inflow 110 − outflow 100 − accumulation 0 = 10, interval [9.9, 10.1] (inflow interval [109.9,110.1], others exact); candidates M1 (L=10), M2 (B=10), M3 (L=4,A=6) all predict 10 → all COMPATIBLE, none discriminated; observation row (1,1,1) over 3 parameters → rank 1, nullity 2; U unobserved, inventory OPEN_ENDED → unique attribution not established; discriminating observations PROPOSED/NOT_EXECUTED. MG001-F01-missing-boundary (spatial_boundary null) → BLOCKED, values VOID/null.
3. EXPECTED_RESULTS.json (sampled): F01-base assertions match my derivation exactly (EXECUTED, C01=10, M1/M2/M3 COMPATIBLE, rank 1, nullity 2, C09 PROPOSED); missing-boundary BLOCKED/MISSING_CONTROL_VOLUME_BOUNDARY with null/VOID. F02/F03 sampled assertions are internally consistent with added independent observation (rank 2→3, nullity 1→0, ABSENT_AT_SENSITIVITY only in F03 where sensitivity is declared).
4. Raw runs (summary level): formal_run_01 EXECUTION_RECORD: record_count 124, EXECUTED 119, BLOCKED 3, NOT_EXECUTED 2, PARTIALLY_EXECUTED 0, failed_checks [], literal_assertion_count 3686, independent_blind_review NOT_EXECUTED, implementation_revision ffb7ddfb…, fixture_revision d0ba7b6a…, stdlib only, network denied by audit hook. OBSERVED: BLOCKED/NOT_EXECUTED are retained in counts, not folded into PASS. Caveat DERIVED: 3686 literal assertions over 124 records (~30/record) far exceeds the 5–9 substantive assertions per case sampled in EXPECTED; most assertions must be envelope/shape literals. Assertion count is therefore not a measure of scientific coverage and should not be quoted as one.
5. Code last (mg001.py 810 lines, mg002.py 840, mg003.py 1234, common/envelope.py): OBSERVED no fixture-ID dispatch found in grep of the three instruments (mg002 header: "No expected-answer access, ID dispatch, score, PH fitting"; mg003 rejects fixture/expectation envelopes and recognises laws "from coefficients, never parameter/fixture names"). mg001 uses exact Fraction arithmetic for rank/nullspace/intervals — numerical tolerance does not substitute for physical uncertainty there. Channels are emitted separately (MG001-C01..C09, MG002-C01..C14, MG003-C01..C05), no composite score found. mg002 C12 statistical independence returns VOID/NO_STATISTICAL_MODEL or MODEL_NOT_REQUESTED rather than a fabricated diagnostic; proportional-hazards companion explicitly not implemented. mg003 is float-based with tolerances taken from input numerics (floating_point_tolerance, physical_difference_tolerance, step/integration tolerances) and step-halving sensitivity check — DERIVED risk: a fixture can widen its own tolerances to pass; tolerance provenance/ceilings are not enforced in the code sampled. Law recognition is limited to eligible coefficient forms; spec's warning against generalising to nonlinear/discontinuous systems stands.

## What would move this to PASS
Full protocol pass by a reviewer who reads mg002/cross fixtures and complete raw records, reruns both formal runs from the pinned revisions (ffb7ddfb / d0ba7b6a) and compares channel-by-channel, reads test code, and checks mg003 tolerance ceilings. Empirical claims remain NOT_EXECUTED/BLOCKED as recorded; synthetic calibration does not promote to empirical validation (spec §2.4, protocol).
