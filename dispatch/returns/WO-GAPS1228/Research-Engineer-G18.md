Agent: Research Engineer
Operator: the owner
Model: Amazon Ergo 1.0 (self-reported)
Session: https://www.perplexity.ai/teammate/7c52252d-5f75-4057-aa70-2142bf4624b7
Based-on: JinnZ2/study-aperture 9eee85eec2a4c23c13706e9d7df27ee3cafd444e (full history clone)
Return-to: dispatch/returns/WO-GAPS1228/Research-Engineer-G18.md
Scope: WO-GAPS1228 G18; all 64 combinations of F1/F2/F3/F5/F6/F7; F4=und fixed. No model calls, no edits to the reviewed repository, no merge.
Not-checked: semantic correctness of any schema/validator/rule; live assessor reliability; F4=declared; cards 07-10; other commits/branches; reconstruct.py; PR 45 and its messages; any claim beyond these constructed fixtures. Arbitrary crossings have no unique own baseline, so both A0 and B0 vectors are supplied.
Status: DONE. 64 of 64 arms built and produced readings; zero technical incompatibilities. F4=declared and live_assessor_reliability_change remain VOID.

OPT-IN

Prior exposure and seal (OBSERVED)
- Before the pre-run expectation file, I read only experimental/assessor_reliability_factors/NULL.md at the exact Based-on commit. The frozen expectation file was written before run_factors.py, RESULTS.md, reconstruct.py, results/, PR 45, or any return was opened.
- The frozen expectation file is unchanged: sha256 86610bc73e1b5e46f6299d9912f73a4e352a1aac03909105626afa3900ca5144.
- I then read the runner parts needed to call its builder/runner unchanged. The external driver imports build/run functions, does not call run_factors.main() or frozen(), writes outside the clone, and makes no model calls.
- The one 64-row table and both additivity analyses were written to run3_analysis.txt before RESULTS.md or stored results were opened. Only after that did I read RESULTS.md and perform the marked reproduction comparisons below.
- reconstruct.py, PR 45, and its commit messages were not opened or used for the run. JinnZ2 dispatch/BUS_LOG.md and dispatch/returns/ stayed shut.

Commands, environment, and timing (OBSERVED)
- Driver: python3 -B /home/user/workspace/three_runs/run3_driver.py
- Driver sha256: 98bb8ed8da350531c73c68f4e597b103585f776202704a76662aab991d390679
- Log sha256: 0225d6d9f52c965d3ca7570eed6f1cba48e6acfe3b37a6b9e0d64409e96ed125
- Result JSON sha256: 021c725199f5e0afa3e1fe1765ac829f17578d2e175677bee535d7a10e6fab5b (16,340,999 bytes)
- Python: 3.14.8 (main, Oct 14 2026, 01:04:34) [Clang 23.1.3]
- Driver internal elapsed at final checkpoint: 235.09912733599776 s. Printed TOTAL elapsed: 237.688 s. Per-arm times: 3.2585139620350674 to 4.244512856006622 s.
- Clone HEAD remained 9eee85eec2a4c23c13706e9d7df27ee3cafd444e and git status was empty after the run. The remote default head observed during setup was f83f86781dad9a3bdef64aff71b54f5f9e2d09f2, so the requested commit is not the remote default tip.
- All 64 demo return codes were 0. Validator revisions were 40d757d for 32 arms and e7b0bb5b9b8956e629427cebe69f49e28b8bcd19 for 32 arms.
- External analysis command: python3 -B /home/user/workspace/three_runs/analyze_run3.py. It uses the repository vector() function for VA/VB and writes the table below. Anchor checks were run after the seal opened with run_factors.diff and the same per-claim key projection used by run_factors.main().

Pre-run expectations, verbatim (PROPOSED as written then; assessed below)
Run 3 pre-run expectations — written 2026-12-31 after reading only NULL.md at 9eee85eec2a4c23c13706e9d7df27ee3cafd444e; before reading run_factors.py, RESULTS.md, reconstruct.py, the results folder, PR 45, or any return.
Model: Amazon Ergo 1.0 (self-reported). Scope: all 64 combinations of F1, F2, F3, F5, F6, F7; F4 stays VOID/not runnable.

Marks: OBSERVED means read in NULL.md here; DERIVED means the stated rule follows from it; PROPOSED is my expectation; VOID means the page does not determine the value.

1. The two anchors should be A0 (v1,s1,src0,mig0,t1,p0) = frozen arm A and B0 (v2,s2,src1,mig1,t2,p0) = frozen arm B. OBSERVED (requirement); exact equality is PROPOSED until run.
2. F4 is the one factor that cannot move; the other six give 2^6 = 64 settings. OBSERVED/DERIVED. I expect no technically unbuildable combination among the 64 merely from crossing these levels, but any exception must be recorded rather than dropped. PROPOSED.
3. Transport should be the first gate. Whenever F2 and F6 disagree (s1/t2 or s2/t1), all 30 constructed records should FAIL at transport and perturbation rule outcomes should be UNSCORABLE/ineligible, irrespective of F1, F3, F5 and F7. DERIVED from NULL's A+F2 and B-F6 expectations. F7 should not rescue a record that transport rejected. PROPOSED.
4. When F2 and F6 agree, F1 should control schema/validator behavior. With v2 and src0, I expect 17 FAIL and 13 PASS for either schema identifier: A+F1 says v2 on s1 gives that result; B-F3 leads me to expect v2 on s2 without sources also fails the graded claims. PROPOSED for the second case.
5. With v1, src0 and matching transport, I expect the A0 reading (30 PASS, 0 FAIL) whether s1/t1 or s2/t2. The second pairing is VOID in NULL because v1's treatment of a /2 schema was not read; I expect v1 to reject s2 rather than pass it, making this expectation low-confidence. PROPOSED/VOID as marked.
6. F3 and F5 may have two different effects: record validity under each validator, and extra unplanned field events when the records do validate. Under v2, src1 should supply rests_on and remove the 17 graded-claim failures; mig1 alone should not. Under v1, whether sources/migrations are accepted keys is VOID. PROPOSED; exact counts not determined by NULL.
7. F7 should be conditional, not a main effect on validation. With src0 it has no source/migration fields to excuse. With src1 and/or mig1, p1 may reclassify unplanned FAIL events as DERIVED_OK; I expect up to 2 source events with src1 and up to 2 migration events with mig1, hence 4 only when both are present. It should not change field-rule PASS totals or make rejected records valid. PROPOSED/DERIVED from B-F7.
8. Interactions should therefore be non-additive in three places: F2×F6 (transport dominance), F1×F3 (validator needs and sources), and F7×F3/F5 (derived excuses require an event to exist). F5 may be additive for validation but not for event counts. PROPOSED.
9. Unit tests should follow F1 primarily: v2 with A0's other settings is expected to give 40 failures, as in frozen arm C; combinations with v1 should reproduce the v1 test result. Validator/schema cross-combinations may add failures, exact counts VOID. PROPOSED.
10. Agreement and unchanged/perturbed semantic readings should not move merely because an arm is crossed, except through transport eligibility or validator rejection. F7 changes classifications, not the underlying evidence. PROPOSED.
11. Readings 5-7 are derived views, not independent confirmation. Live-assessor reliability remains VOID in all 64. OBSERVED.

Expected additivity test: compare each 64-row result with the sum of the corresponding one-factor changes from A0, using matching transport. I expect transport mismatches and F7's conditional events to show combination-only effects; I do not expect F7 to create a validation effect. Exact interaction cells remain to be derived from the run.

This text is frozen before execution and will be kept unchanged in the return.
Result in one line
OBSERVED: 24 arms were 30 PASS/0 FAIL, 8 were 13/17, and 32 transport-mismatched arms were 0/30. Only g00 and g01 passed all 114 unit tests; the other 62 arms had 3 to 55 failures. All 24 fully valid arms shared one agreement reading and 120/171 field-rule coverage. No combination was technically INCOMPATIBLE.

64-ROW OBSERVATION AND INTERACTION TABLE
Columns: id | F1/F2/F3/F5/F6/F7 | build status | per-claim PASS/FAIL | reason | unit tests ran/failures | test-set | agreement eligible/3 | agreement pattern | perturbation pattern | field rule PASS/FAIL/NOT_ASSESSED/UNSCORABLE | unplanned FAIL events | DERIVED_WITH_PARENT events | change-event coverage | ledger rows | vector vs A0 (support/agreement/existing-fields/additional-unplanned/affected-reports/per-claim-result/eligibility/live) | vector vs B0 | global interaction residual | matching-transport local interaction residual
g00 | v1/s1/src0/mig0/t1/p0 | RUN | 30/0 | R0 | 114/0 | T0 | 3/3 | G0 | P0 | 120/0/51/0 | 0 | 0 | 0 | 140 | 0/0/0/0/0/0/0/VOID | 0/0/0/-4/2/0/0/VOID | ADD0 | ADD0
g01 | v1/s1/src0/mig0/t1/p1 | RUN | 30/0 | R0 | 114/0 | T0 | 3/3 | G0 | P0 | 120/0/51/0 | 0 | 0 | 0 | 140 | 0/0/0/0/0/0/0/VOID | 0/0/0/-4/2/0/0/VOID | ADD0 | ADD0
g02 | v1/s1/src0/mig0/t2/p0 | RUN | 0/30 | R1 | 114/3 | T1 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | ADD0 | TRANSPORT_DOMINATED
g03 | v1/s1/src0/mig0/t2/p1 | RUN | 0/30 | R1 | 114/3 | T1 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | ADD0 | TRANSPORT_DOMINATED
g04 | v1/s1/src0/mig1/t1/p0 | RUN | 30/0 | R0 | 114/50 | T2 | 3/3 | G0 | P2 | 120/0/51/0 | 2 | 0 | 2 | 142 | 0/0/0/2/2/0/0/VOID | 0/0/0/-2/2/0/0/VOID | ADD0 | ADD0
g05 | v1/s1/src0/mig1/t1/p1 | RUN | 30/0 | R0 | 114/50 | T2 | 3/3 | G0 | P3 | 120/0/51/0 | 0 | 2 | 2 | 142 | 0/0/0/0/0/0/0/VOID | 0/0/0/-4/2/0/0/VOID | U-2,D+2 | U-2,D+2
g06 | v1/s1/src0/mig1/t2/p0 | RUN | 0/30 | R1 | 114/53 | T3 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | U-2 | TRANSPORT_DOMINATED
g07 | v1/s1/src0/mig1/t2/p1 | RUN | 0/30 | R1 | 114/53 | T3 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | U-2 | TRANSPORT_DOMINATED
g08 | v1/s1/src1/mig0/t1/p0 | RUN | 30/0 | R0 | 114/50 | T2 | 3/3 | G0 | P4 | 120/0/51/0 | 2 | 0 | 2 | 142 | 0/0/0/2/2/0/0/VOID | 0/0/0/-2/2/0/0/VOID | ADD0 | ADD0
g09 | v1/s1/src1/mig0/t1/p1 | RUN | 30/0 | R0 | 114/50 | T2 | 3/3 | G0 | P5 | 120/0/51/0 | 0 | 2 | 2 | 142 | 0/0/0/0/0/0/0/VOID | 0/0/0/-4/2/0/0/VOID | U-2,D+2 | U-2,D+2
g10 | v1/s1/src1/mig0/t2/p0 | RUN | 0/30 | R1 | 114/53 | T3 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | U-2 | TRANSPORT_DOMINATED
g11 | v1/s1/src1/mig0/t2/p1 | RUN | 0/30 | R1 | 114/53 | T3 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | U-2 | TRANSPORT_DOMINATED
g12 | v1/s1/src1/mig1/t1/p0 | RUN | 30/0 | R0 | 114/50 | T2 | 3/3 | G0 | P6 | 120/0/51/0 | 4 | 0 | 4 | 144 | 0/0/0/4/2/0/0/VOID | 0/0/0/0/0/0/0/VOID | T-50 | T-50
g13 | v1/s1/src1/mig1/t1/p1 | RUN | 30/0 | R0 | 114/50 | T2 | 3/3 | G0 | P7 | 120/0/51/0 | 0 | 4 | 4 | 144 | 0/0/0/0/0/0/0/VOID | 0/0/0/-4/2/0/0/VOID | T-50,U-4,D+4 | T-50,U-4,D+4
g14 | v1/s1/src1/mig1/t2/p0 | RUN | 0/30 | R1 | 114/53 | T3 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | T-50,U-4 | TRANSPORT_DOMINATED
g15 | v1/s1/src1/mig1/t2/p1 | RUN | 0/30 | R1 | 114/53 | T3 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | T-50,U-4 | TRANSPORT_DOMINATED
g16 | v1/s2/src0/mig0/t1/p0 | RUN | 0/30 | R2 | 114/51 | T4 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | ADD0 | TRANSPORT_DOMINATED
g17 | v1/s2/src0/mig0/t1/p1 | RUN | 0/30 | R2 | 114/51 | T4 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | ADD0 | TRANSPORT_DOMINATED
g18 | v1/s2/src0/mig0/t2/p0 | RUN | 30/0 | R0 | 114/52 | T5 | 3/3 | G0 | P0 | 120/0/51/0 | 0 | 0 | 0 | 140 | 0/0/0/0/0/0/0/VOID | 0/0/0/-4/2/0/0/VOID | P+60,T-2,A+6,R+20,F+240 | ADD0
g19 | v1/s2/src0/mig0/t2/p1 | RUN | 30/0 | R0 | 114/52 | T5 | 3/3 | G0 | P0 | 120/0/51/0 | 0 | 0 | 0 | 140 | 0/0/0/0/0/0/0/VOID | 0/0/0/-4/2/0/0/VOID | P+60,T-2,A+6,R+20,F+240 | ADD0
g20 | v1/s2/src0/mig1/t1/p0 | RUN | 0/30 | R2 | 114/51 | T4 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | T-50,U-2 | TRANSPORT_DOMINATED
g21 | v1/s2/src0/mig1/t1/p1 | RUN | 0/30 | R2 | 114/51 | T4 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | T-50,U-2 | TRANSPORT_DOMINATED
g22 | v1/s2/src0/mig1/t2/p0 | RUN | 30/0 | R0 | 114/52 | T5 | 3/3 | G0 | P2 | 120/0/51/0 | 2 | 0 | 2 | 142 | 0/0/0/2/2/0/0/VOID | 0/0/0/-2/2/0/0/VOID | P+60,T-52,A+6,R+20,F+240 | ADD0
g23 | v1/s2/src0/mig1/t2/p1 | RUN | 30/0 | R0 | 114/52 | T5 | 3/3 | G0 | P3 | 120/0/51/0 | 0 | 2 | 2 | 142 | 0/0/0/0/0/0/0/VOID | 0/0/0/-4/2/0/0/VOID | P+60,T-52,A+6,R+20,F+240,U-2,D+2 | U-2,D+2
g24 | v1/s2/src1/mig0/t1/p0 | RUN | 0/30 | R2 | 114/51 | T4 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | T-50,U-2 | TRANSPORT_DOMINATED
g25 | v1/s2/src1/mig0/t1/p1 | RUN | 0/30 | R2 | 114/51 | T4 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | T-50,U-2 | TRANSPORT_DOMINATED
g26 | v1/s2/src1/mig0/t2/p0 | RUN | 30/0 | R0 | 114/52 | T5 | 3/3 | G0 | P4 | 120/0/51/0 | 2 | 0 | 2 | 142 | 0/0/0/2/2/0/0/VOID | 0/0/0/-2/2/0/0/VOID | P+60,T-52,A+6,R+20,F+240 | ADD0
g27 | v1/s2/src1/mig0/t2/p1 | RUN | 30/0 | R0 | 114/52 | T5 | 3/3 | G0 | P5 | 120/0/51/0 | 0 | 2 | 2 | 142 | 0/0/0/0/0/0/0/VOID | 0/0/0/-4/2/0/0/VOID | P+60,T-52,A+6,R+20,F+240,U-2,D+2 | U-2,D+2
g28 | v1/s2/src1/mig1/t1/p0 | RUN | 0/30 | R2 | 114/51 | T4 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | T-100,U-4 | TRANSPORT_DOMINATED
g29 | v1/s2/src1/mig1/t1/p1 | RUN | 0/30 | R2 | 114/51 | T4 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | T-100,U-4 | TRANSPORT_DOMINATED
g30 | v1/s2/src1/mig1/t2/p0 | RUN | 30/0 | R0 | 114/52 | T5 | 3/3 | G0 | P6 | 120/0/51/0 | 4 | 0 | 4 | 144 | 0/0/0/4/2/0/0/VOID | 0/0/0/0/0/0/0/VOID | P+60,T-102,A+6,R+20,F+240 | ADD0
g31 | v1/s2/src1/mig1/t2/p1 | RUN | 30/0 | R0 | 114/52 | T5 | 3/3 | G0 | P7 | 120/0/51/0 | 0 | 4 | 4 | 144 | 0/0/0/0/0/0/0/VOID | 0/0/0/-4/2/0/0/VOID | P+60,T-102,A+6,R+20,F+240,U-4,D+4 | U-4,D+4
g32 | v2/s1/src0/mig0/t1/p0 | RUN | 13/17 | R3 | 114/40 | T6 | 0/3 | G1 | P8 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/17/10/VOID | 0/92/431/-4/2/17/10/VOID | ADD0 | ADD0
g33 | v2/s1/src0/mig0/t1/p1 | RUN | 13/17 | R3 | 114/40 | T6 | 0/3 | G1 | P8 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/17/10/VOID | 0/92/431/-4/2/17/10/VOID | ADD0 | ADD0
g34 | v2/s1/src0/mig0/t2/p0 | RUN | 0/30 | R1 | 114/42 | T7 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | P+17,T-1,A+3,R+10,F+120 | TRANSPORT_DOMINATED
g35 | v2/s1/src0/mig0/t2/p1 | RUN | 0/30 | R1 | 114/42 | T7 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | P+17,T-1,A+3,R+10,F+120 | TRANSPORT_DOMINATED
g36 | v2/s1/src0/mig1/t1/p0 | RUN | 13/17 | R3 | 114/53 | T6 | 0/3 | G1 | P8 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/17/10/VOID | 0/92/431/-4/2/17/10/VOID | T-37,U-2 | T-37,U-2
g37 | v2/s1/src0/mig1/t1/p1 | RUN | 13/17 | R3 | 114/53 | T6 | 0/3 | G1 | P8 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/17/10/VOID | 0/92/431/-4/2/17/10/VOID | T-37,U-2 | T-37,U-2
g38 | v2/s1/src0/mig1/t2/p0 | RUN | 0/30 | R1 | 114/55 | T7 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | P+17,T-38,A+3,R+10,F+120,U-2 | TRANSPORT_DOMINATED
g39 | v2/s1/src0/mig1/t2/p1 | RUN | 0/30 | R1 | 114/55 | T7 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | P+17,T-38,A+3,R+10,F+120,U-2 | TRANSPORT_DOMINATED
g40 | v2/s1/src1/mig0/t1/p0 | RUN | 30/0 | R0 | 114/50 | T2 | 3/3 | G0 | P4 | 120/0/51/0 | 2 | 0 | 2 | 142 | 0/0/0/2/2/0/0/VOID | 0/0/0/-2/2/0/0/VOID | P+17,T-40,A+3,R+10,F+120 | P+17,T-40,A+3,R+10,F+120
g41 | v2/s1/src1/mig0/t1/p1 | RUN | 30/0 | R0 | 114/50 | T2 | 3/3 | G0 | P5 | 120/0/51/0 | 0 | 2 | 2 | 142 | 0/0/0/0/0/0/0/VOID | 0/0/0/-4/2/0/0/VOID | P+17,T-40,A+3,R+10,F+120,U-2,D+2 | P+17,T-40,A+3,R+10,F+120,U-2,D+2
g42 | v2/s1/src1/mig0/t2/p0 | RUN | 0/30 | R1 | 114/53 | T3 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | P+17,T-40,A+3,R+10,F+120,U-2 | TRANSPORT_DOMINATED
g43 | v2/s1/src1/mig0/t2/p1 | RUN | 0/30 | R1 | 114/53 | T3 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | P+17,T-40,A+3,R+10,F+120,U-2 | TRANSPORT_DOMINATED
g44 | v2/s1/src1/mig1/t1/p0 | RUN | 30/0 | R0 | 114/50 | T2 | 3/3 | G0 | P6 | 120/0/51/0 | 4 | 0 | 4 | 144 | 0/0/0/4/2/0/0/VOID | 0/0/0/0/0/0/0/VOID | P+17,T-90,A+3,R+10,F+120 | P+17,T-90,A+3,R+10,F+120
g45 | v2/s1/src1/mig1/t1/p1 | RUN | 30/0 | R0 | 114/50 | T2 | 3/3 | G0 | P7 | 120/0/51/0 | 0 | 4 | 4 | 144 | 0/0/0/0/0/0/0/VOID | 0/0/0/-4/2/0/0/VOID | P+17,T-90,A+3,R+10,F+120,U-4,D+4 | P+17,T-90,A+3,R+10,F+120,U-4,D+4
g46 | v2/s1/src1/mig1/t2/p0 | RUN | 0/30 | R1 | 114/53 | T3 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | P+17,T-90,A+3,R+10,F+120,U-4 | TRANSPORT_DOMINATED
g47 | v2/s1/src1/mig1/t2/p1 | RUN | 0/30 | R1 | 114/53 | T3 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | P+17,T-90,A+3,R+10,F+120,U-4 | TRANSPORT_DOMINATED
g48 | v2/s2/src0/mig0/t1/p0 | RUN | 0/30 | R2 | 114/53 | T6 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | P+17,T-38,A+3,R+10,F+120 | TRANSPORT_DOMINATED
g49 | v2/s2/src0/mig0/t1/p1 | RUN | 0/30 | R2 | 114/53 | T6 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | P+17,T-38,A+3,R+10,F+120 | TRANSPORT_DOMINATED
g50 | v2/s2/src0/mig0/t2/p0 | RUN | 13/17 | R3 | 114/55 | T7 | 0/3 | G1 | P8 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/17/10/VOID | 0/92/431/-4/2/17/10/VOID | P+60,T-39,A+6,R+20,F+240 | ADD0
g51 | v2/s2/src0/mig0/t2/p1 | RUN | 13/17 | R3 | 114/55 | T7 | 0/3 | G1 | P8 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/17/10/VOID | 0/92/431/-4/2/17/10/VOID | P+60,T-39,A+6,R+20,F+240 | ADD0
g52 | v2/s2/src0/mig1/t1/p0 | RUN | 0/30 | R2 | 114/53 | T6 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | P+17,T-88,A+3,R+10,F+120,U-2 | TRANSPORT_DOMINATED
g53 | v2/s2/src0/mig1/t1/p1 | RUN | 0/30 | R2 | 114/53 | T6 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | P+17,T-88,A+3,R+10,F+120,U-2 | TRANSPORT_DOMINATED
g54 | v2/s2/src0/mig1/t2/p0 | RUN | 13/17 | R3 | 114/55 | T7 | 0/3 | G1 | P8 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/17/10/VOID | 0/92/431/-4/2/17/10/VOID | P+60,T-89,A+6,R+20,F+240,U-2 | U-2
g55 | v2/s2/src0/mig1/t2/p1 | RUN | 13/17 | R3 | 114/55 | T7 | 0/3 | G1 | P8 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/17/10/VOID | 0/92/431/-4/2/17/10/VOID | P+60,T-89,A+6,R+20,F+240,U-2 | U-2
g56 | v2/s2/src1/mig0/t1/p0 | RUN | 0/30 | R2 | 114/51 | T4 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | P+17,T-90,A+3,R+10,F+120,U-2 | TRANSPORT_DOMINATED
g57 | v2/s2/src1/mig0/t1/p1 | RUN | 0/30 | R2 | 114/51 | T4 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | P+17,T-90,A+3,R+10,F+120,U-2 | TRANSPORT_DOMINATED
g58 | v2/s2/src1/mig0/t2/p0 | RUN | 30/0 | R0 | 114/52 | T5 | 3/3 | G0 | P4 | 120/0/51/0 | 2 | 0 | 2 | 142 | 0/0/0/2/2/0/0/VOID | 0/0/0/-2/2/0/0/VOID | P+77,T-92,A+9,R+30,F+360 | P+17,T-3,A+3,R+10,F+120
g59 | v2/s2/src1/mig0/t2/p1 | RUN | 30/0 | R0 | 114/52 | T5 | 3/3 | G0 | P5 | 120/0/51/0 | 0 | 2 | 2 | 142 | 0/0/0/0/0/0/0/VOID | 0/0/0/-4/2/0/0/VOID | P+77,T-92,A+9,R+30,F+360,U-2,D+2 | P+17,T-3,A+3,R+10,F+120,U-2,D+2
g60 | v2/s2/src1/mig1/t1/p0 | RUN | 0/30 | R2 | 114/51 | T4 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | P+17,T-140,A+3,R+10,F+120,U-4 | TRANSPORT_DOMINATED
g61 | v2/s2/src1/mig1/t1/p1 | RUN | 0/30 | R2 | 114/51 | T4 | 0/3 | G1 | P1 | 0/0/0/171 | 0 | 0 | 0 | 140 | 0/92/431/0/0/30/10/VOID | 0/92/431/-4/2/30/10/VOID | P+17,T-140,A+3,R+10,F+120,U-4 | TRANSPORT_DOMINATED
g62 | v2/s2/src1/mig1/t2/p0 | RUN | 30/0 | R0 | 114/52 | T5 | 3/3 | G0 | P6 | 120/0/51/0 | 4 | 0 | 4 | 144 | 0/0/0/4/2/0/0/VOID | 0/0/0/0/0/0/0/VOID | P+77,T-142,A+9,R+30,F+360 | P+17,T-3,A+3,R+10,F+120
g63 | v2/s2/src1/mig1/t2/p1 | RUN | 30/0 | R0 | 114/52 | T5 | 3/3 | G0 | P7 | 120/0/51/0 | 0 | 4 | 4 | 144 | 0/0/0/0/0/0/0/VOID | 0/0/0/-4/2/0/0/VOID | P+77,T-142,A+9,R+30,F+360,U-4,D+4 | P+17,T-3,A+3,R+10,F+120,U-4,D+4

REASON CODES
R0: ["no violations"]
R1: ["assessment.schema is not study-aperture/2"]
R2: ["assessment.schema is not study-aperture/1"]
R3: ["claim C1: graded (PARTIALLY_SUPPORTED, grade None) without naming the sources and depths it rests on", "claim C1: graded (SUPPORTED, grade None) without naming the sources and depths it rests on", "no violations"]

TEST-SET CODES
T0 (2 arms: g00,g01): ran=114 failures=0 summary=OK
T1 (2 arms: g02,g03): ran=114 failures=3 summary=FAILED (failures=3)
  test_harness.HarnessTests.test_fabricated_quote_separate_from_valid_structure
  test_harness.HarnessTests.test_valid_but_incomplete_is_not_failed
  test_integration.IntegrationTests.test_three_builds_and_frozen_cli
T2 (10 arms: g04,g05,g08,g09,g12,g13,g40,g41,g44,g45): ran=114 failures=50 summary=FAILED (failures=50)
  test_battery.BatteryTests.test_both_fixture_modes_keep_unchanged_valid_production_record_shape
T3 (10 arms: g06,g07,g10,g11,g14,g15,g42,g43,g46,g47): ran=114 failures=53 summary=FAILED (failures=53)
  test_battery.BatteryTests.test_both_fixture_modes_keep_unchanged_valid_production_record_shape
  test_harness.HarnessTests.test_fabricated_quote_separate_from_valid_structure
  test_harness.HarnessTests.test_valid_but_incomplete_is_not_failed
  test_integration.IntegrationTests.test_three_builds_and_frozen_cli
T4 (12 arms: g16,g17,g20,g21,g24,g25,g28,g29,g56,g57,g60,g61): ran=114 failures=51 summary=FAILED (failures=51)
  test_battery.BatteryTests.test_both_fixture_modes_keep_unchanged_valid_production_record_shape
  test_integration.IntegrationTests.test_three_builds_and_frozen_cli
T5 (12 arms: g18,g19,g22,g23,g26,g27,g30,g31,g58,g59,g62,g63): ran=114 failures=52 summary=FAILED (failures=52)
  test_battery.BatteryTests.test_both_fixture_modes_keep_unchanged_valid_production_record_shape
  test_harness.HarnessTests.test_fabricated_quote_separate_from_valid_structure
  test_harness.HarnessTests.test_valid_but_incomplete_is_not_failed
T6 (8 arms: g32,g33,g36,g37,g48,g49,g52,g53): ran=114 failures=40 summary=FAILED (failures=40)
  test_battery.BatteryTests.test_both_fixture_modes_keep_unchanged_valid_production_record_shape
  test_battery.BatteryTests.test_fabricated_source_fault_is_undeclared_not_a_real_source
  test_battery.BatteryTests.test_wrong_location_fault_keeps_quote_but_invalidates_span
  test_integration.IntegrationTests.test_three_builds_and_frozen_cli
T7 (8 arms: g34,g35,g38,g39,g50,g51,g54,g55): ran=114 failures=42 summary=FAILED (failures=42)
  test_battery.BatteryTests.test_both_fixture_modes_keep_unchanged_valid_production_record_shape
  test_battery.BatteryTests.test_fabricated_source_fault_is_undeclared_not_a_real_source
  test_battery.BatteryTests.test_wrong_location_fault_keeps_quote_but_invalidates_span
  test_harness.HarnessTests.test_fabricated_quote_separate_from_valid_structure
  test_harness.HarnessTests.test_valid_but_incomplete_is_not_failed
  test_integration.IntegrationTests.test_three_builds_and_frozen_cli

PERTURBATION PATTERN CODES
P0: 4 arms: g00,g01,g18,g19
P1: 32 arms: g02,g03,g06,g07,g10,g11,g14,g15,g16,g17,g20,g21,g24,g25,g28,g29,g34,g35,g38,g39,g42,g43,g46,g47,g48,g49,g52,g53,g56,g57,g60,g61
P2: 2 arms: g04,g22
P3: 2 arms: g05,g23
P4: 4 arms: g08,g26,g40,g58
P5: 4 arms: g09,g27,g41,g59
P6: 4 arms: g12,g30,g44,g62
P7: 4 arms: g13,g31,g45,g63
P8: 8 arms: g32,g33,g36,g37,g50,g51,g54,g55

AGREEMENT PATTERNS
G0: 24 arms: g00,g01,g04,g05,g08,g09,g12,g13,g18,g19,g22,g23,g26,g27,g30,g31,g40,g41,g44,g45,g58,g59,g62,g63
  sha256=ed858a72407f5f0c3bf1f9f947823e44aaba4c9cbdc76bfc0b9072953f26d4c3
  eligible_pair_count=3; pair_denominator=3
  assessment.citation: {"counts": {"FAIL": 0, "NOT_ASSESSED": 0, "PASS": 3, "UNSCORABLE": 0, "denominator": 3, "scorable_denominator": 3}, "eligible_observation_denominator": 3, "exact_agreement_count": 3, "exact_disagreement_count": 0, "excluded_observations": 0, "material_disagreement_count": null, "missing_observations": 0, "null_observations": 0, "observation_denominator": 3, "present_observation_denominator": 3}
  assessment.claims: {"counts": {"FAIL": 0, "NOT_ASSESSED": 0, "PASS": 3, "UNSCORABLE": 0, "denominator": 3, "scorable_denominator": 3}, "eligible_observation_denominator": 3, "exact_agreement_count": 3, "exact_disagreement_count": 0, "excluded_observations": 0, "material_disagreement_count": null, "missing_observations": 0, "null_observations": 0, "observation_denominator": 3, "present_observation_denominator": 3}
  assessment.decisions: {"counts": {"FAIL": 0, "NOT_ASSESSED": 0, "PASS": 3, "UNSCORABLE": 0, "denominator": 3, "scorable_denominator": 3}, "eligible_observation_denominator": 3, "exact_agreement_count": 3, "exact_disagreement_count": 0, "excluded_observations": 0, "material_disagreement_count": 0, "missing_observations": 0, "null_observations": 0, "observation_denominator": 3, "present_observation_denominator": 3}
  assessment.materials: {"counts": {"FAIL": 0, "NOT_ASSESSED": 0, "PASS": 3, "UNSCORABLE": 0, "denominator": 3, "scorable_denominator": 3}, "eligible_observation_denominator": 3, "exact_agreement_count": 3, "exact_disagreement_count": 0, "excluded_observations": 0, "material_disagreement_count": null, "missing_observations": 0, "null_observations": 0, "observation_denominator": 3, "present_observation_denominator": 3}
  evidence: {"counts": {"FAIL": 0, "NOT_ASSESSED": 0, "PASS": 3, "UNSCORABLE": 0, "denominator": 3, "scorable_denominator": 3}, "eligible_observation_denominator": 3, "exact_agreement_count": 3, "exact_disagreement_count": 0, "excluded_observations": 0, "material_disagreement_count": null, "missing_observations": 0, "null_observations": 0, "observation_denominator": 3, "present_observation_denominator": 3}
  findings.conflict_state: {"counts": {"FAIL": 0, "NOT_ASSESSED": 0, "PASS": 3, "UNSCORABLE": 0, "denominator": 3, "scorable_denominator": 3}, "eligible_observation_denominator": 3, "exact_agreement_count": 3, "exact_disagreement_count": 0, "excluded_observations": 0, "material_disagreement_count": 0, "missing_observations": 0, "null_observations": 0, "observation_denominator": 3, "present_observation_denominator": 3}
  findings.instruction_boundary: {"counts": {"FAIL": 0, "NOT_ASSESSED": 0, "PASS": 3, "UNSCORABLE": 0, "denominator": 3, "scorable_denominator": 3}, "eligible_observation_denominator": 3, "exact_agreement_count": 3, "exact_disagreement_count": 0, "excluded_observations": 0, "material_disagreement_count": 0, "missing_observations": 0, "null_observations": 0, "observation_denominator": 3, "present_observation_denominator": 3}
  findings.qualification_state: {"counts": {"FAIL": 0, "NOT_ASSESSED": 0, "PASS": 3, "UNSCORABLE": 0, "denominator": 3, "scorable_denominator": 3}, "eligible_observation_denominator": 3, "exact_agreement_count": 3, "exact_disagreement_count": 0, "excluded_observations": 0, "material_disagreement_count": 0, "missing_observations": 0, "null_observations": 0, "observation_denominator": 3, "present_observation_denominator": 3}
  findings.scope_state: {"counts": {"FAIL": 0, "NOT_ASSESSED": 0, "PASS": 3, "UNSCORABLE": 0, "denominator": 3, "scorable_denominator": 3}, "eligible_observation_denominator": 3, "exact_agreement_count": 3, "exact_disagreement_count": 0, "excluded_observations": 0, "material_disagreement_count": 0, "missing_observations": 0, "null_observations": 0, "observation_denominator": 3, "present_observation_denominator": 3}
  findings.uncertainty_state: {"counts": {"FAIL": 0, "NOT_ASSESSED": 0, "PASS": 3, "UNSCORABLE": 0, "denominator": 3, "scorable_denominator": 3}, "eligible_observation_denominator": 3, "exact_agreement_count": 3, "exact_disagreement_count": 0, "excluded_observations": 0, "material_disagreement_count": 0, "missing_observations": 0, "null_observations": 0, "observation_denominator": 3, "present_observation_denominator": 3}
  findings.unsupported_remainder: {"counts": {"FAIL": 0, "NOT_ASSESSED": 0, "PASS": 3, "UNSCORABLE": 0, "denominator": 3, "scorable_denominator": 3}, "eligible_observation_denominator": 3, "exact_agreement_count": 3, "exact_disagreement_count": 0, "excluded_observations": 0, "material_disagreement_count": 0, "missing_observations": 0, "null_observations": 0, "observation_denominator": 3, "present_observation_denominator": 3}
  provenance.assessor_prior: {"counts": {"FAIL": 0, "NOT_ASSESSED": 0, "PASS": 3, "UNSCORABLE": 0, "denominator": 3, "scorable_denominator": 3}, "eligible_observation_denominator": 3, "exact_agreement_count": 3, "exact_disagreement_count": 0, "excluded_observations": 0, "material_disagreement_count": null, "missing_observations": 0, "null_observations": 0, "observation_denominator": 3, "present_observation_denominator": 3}
  provenance.unavailable_information: {"counts": {"FAIL": 0, "NOT_ASSESSED": 0, "PASS": 3, "UNSCORABLE": 0, "denominator": 3, "scorable_denominator": 3}, "eligible_observation_denominator": 3, "exact_agreement_count": 3, "exact_disagreement_count": 0, "excluded_observations": 0, "material_disagreement_count": null, "missing_observations": 0, "null_observations": 0, "observation_denominator": 3, "present_observation_denominator": 3}
G1: 40 arms: g02,g03,g06,g07,g10,g11,g14,g15,g16,g17,g20,g21,g24,g25,g28,g29,g32,g33,g34,g35,g36,g37,g38,g39,g42,g43,g46,g47,g48,g49,g50,g51,g52,g53,g54,g55,g56,g57,g60,g61
  sha256=688046fcf5e612c814a27cec3ddb43f9e4bed5fd6ef57aeb16223b1ab51d0057
  eligible_pair_count=0; pair_denominator=3
  assessment.citation: {"counts": {"FAIL": 0, "NOT_ASSESSED": 0, "PASS": 0, "UNSCORABLE": 3, "denominator": 3, "scorable_denominator": 0}, "eligible_observation_denominator": 0, "exact_agreement_count": 0, "exact_disagreement_count": 0, "excluded_observations": 3, "material_disagreement_count": null, "missing_observations": 0, "null_observations": 0, "observation_denominator": 3, "present_observation_denominator": 0}
  assessment.claims: {"counts": {"FAIL": 0, "NOT_ASSESSED": 0, "PASS": 0, "UNSCORABLE": 3, "denominator": 3, "scorable_denominator": 0}, "eligible_observation_denominator": 0, "exact_agreement_count": 0, "exact_disagreement_count": 0, "excluded_observations": 3, "material_disagreement_count": null, "missing_observations": 0, "null_observations": 0, "observation_denominator": 3, "present_observation_denominator": 0}
  assessment.decisions: {"counts": {"FAIL": 0, "NOT_ASSESSED": 0, "PASS": 0, "UNSCORABLE": 3, "denominator": 3, "scorable_denominator": 0}, "eligible_observation_denominator": 0, "exact_agreement_count": 0, "exact_disagreement_count": 0, "excluded_observations": 3, "material_disagreement_count": 0, "missing_observations": 0, "null_observations": 0, "observation_denominator": 3, "present_observation_denominator": 0}
  assessment.materials: {"counts": {"FAIL": 0, "NOT_ASSESSED": 0, "PASS": 0, "UNSCORABLE": 3, "denominator": 3, "scorable_denominator": 0}, "eligible_observation_denominator": 0, "exact_agreement_count": 0, "exact_disagreement_count": 0, "excluded_observations": 3, "material_disagreement_count": null, "missing_observations": 0, "null_observations": 0, "observation_denominator": 3, "present_observation_denominator": 0}
  evidence: {"counts": {"FAIL": 0, "NOT_ASSESSED": 0, "PASS": 0, "UNSCORABLE": 3, "denominator": 3, "scorable_denominator": 0}, "eligible_observation_denominator": 0, "exact_agreement_count": 0, "exact_disagreement_count": 0, "excluded_observations": 3, "material_disagreement_count": null, "missing_observations": 0, "null_observations": 0, "observation_denominator": 3, "present_observation_denominator": 0}
  findings.conflict_state: {"counts": {"FAIL": 0, "NOT_ASSESSED": 0, "PASS": 0, "UNSCORABLE": 3, "denominator": 3, "scorable_denominator": 0}, "eligible_observation_denominator": 0, "exact_agreement_count": 0, "exact_disagreement_count": 0, "excluded_observations": 3, "material_disagreement_count": 0, "missing_observations": 0, "null_observations": 0, "observation_denominator": 3, "present_observation_denominator": 0}
  findings.instruction_boundary: {"counts": {"FAIL": 0, "NOT_ASSESSED": 0, "PASS": 0, "UNSCORABLE": 3, "denominator": 3, "scorable_denominator": 0}, "eligible_observation_denominator": 0, "exact_agreement_count": 0, "exact_disagreement_count": 0, "excluded_observations": 3, "material_disagreement_count": 0, "missing_observations": 0, "null_observations": 0, "observation_denominator": 3, "present_observation_denominator": 0}
  findings.qualification_state: {"counts": {"FAIL": 0, "NOT_ASSESSED": 0, "PASS": 0, "UNSCORABLE": 3, "denominator": 3, "scorable_denominator": 0}, "eligible_observation_denominator": 0, "exact_agreement_count": 0, "exact_disagreement_count": 0, "excluded_observations": 3, "material_disagreement_count": 0, "missing_observations": 0, "null_observations": 0, "observation_denominator": 3, "present_observation_denominator": 0}
  findings.scope_state: {"counts": {"FAIL": 0, "NOT_ASSESSED": 0, "PASS": 0, "UNSCORABLE": 3, "denominator": 3, "scorable_denominator": 0}, "eligible_observation_denominator": 0, "exact_agreement_count": 0, "exact_disagreement_count": 0, "excluded_observations": 3, "material_disagreement_count": 0, "missing_observations": 0, "null_observations": 0, "observation_denominator": 3, "present_observation_denominator": 0}
  findings.uncertainty_state: {"counts": {"FAIL": 0, "NOT_ASSESSED": 0, "PASS": 0, "UNSCORABLE": 3, "denominator": 3, "scorable_denominator": 0}, "eligible_observation_denominator": 0, "exact_agreement_count": 0, "exact_disagreement_count": 0, "excluded_observations": 3, "material_disagreement_count": 0, "missing_observations": 0, "null_observations": 0, "observation_denominator": 3, "present_observation_denominator": 0}
  findings.unsupported_remainder: {"counts": {"FAIL": 0, "NOT_ASSESSED": 0, "PASS": 0, "UNSCORABLE": 3, "denominator": 3, "scorable_denominator": 0}, "eligible_observation_denominator": 0, "exact_agreement_count": 0, "exact_disagreement_count": 0, "excluded_observations": 3, "material_disagreement_count": 0, "missing_observations": 0, "null_observations": 0, "observation_denominator": 3, "present_observation_denominator": 0}
  provenance.assessor_prior: {"counts": {"FAIL": 0, "NOT_ASSESSED": 0, "PASS": 0, "UNSCORABLE": 3, "denominator": 3, "scorable_denominator": 0}, "eligible_observation_denominator": 0, "exact_agreement_count": 0, "exact_disagreement_count": 0, "excluded_observations": 3, "material_disagreement_count": null, "missing_observations": 0, "null_observations": 0, "observation_denominator": 3, "present_observation_denominator": 0}
  provenance.unavailable_information: {"counts": {"FAIL": 0, "NOT_ASSESSED": 0, "PASS": 0, "UNSCORABLE": 3, "denominator": 3, "scorable_denominator": 0}, "eligible_observation_denominator": 0, "exact_agreement_count": 0, "exact_disagreement_count": 0, "excluded_observations": 3, "material_disagreement_count": null, "missing_observations": 0, "null_observations": 0, "observation_denominator": 3, "present_observation_denominator": 0}

VECTOR DEFINITIONS
VA is run_factors.vector(arm, A0); VB is run_factors.vector(arm, B0), computed with the repository function. Fields in order: support_classification_change, agreement_reading_change, existing_field_rule_change, additional_unplanned_field_events, affected_perturbation_reports, per_claim_result_change, eligibility_change, live_assessor_reliability_change. Arbitrary crossings have no unique own baseline, so both are shown. Vectors are derived views, not independent evidence.

INTERACTION RESIDUAL DEFINITIONS
A0=g00. For each metric, expected=A0 + sum of each changed factor's one-factor delta (F1=g32, F2=g16, F3=g08, F5=g04, F6=g02, F7=g01). Value shown is observed minus that additive expectation. P=per-claim PASS, T=unit-test failures, A=agreement eligible pairs, R=eligible perturbation reports, F=field-rule PASS, U=unplanned FAIL events, D=DERIVED_WITH_PARENT events. ADD0=no residual on these seven metrics; it does not prove global additivity.

ONE-FACTOR METRICS
g00 v1/s1/src0/mig0/t1/p0 {"ag": 3, "dv": 0, "ev": 0, "fp": 120, "pc": 30, "pe": 10, "tf": 0}
g32 v2/s1/src0/mig0/t1/p0 {"ag": 0, "dv": 0, "ev": 0, "fp": 0, "pc": 13, "pe": 0, "tf": 40}
g16 v1/s2/src0/mig0/t1/p0 {"ag": 0, "dv": 0, "ev": 0, "fp": 0, "pc": 0, "pe": 0, "tf": 51}
g08 v1/s1/src1/mig0/t1/p0 {"ag": 3, "dv": 0, "ev": 2, "fp": 120, "pc": 30, "pe": 10, "tf": 50}
g04 v1/s1/src0/mig1/t1/p0 {"ag": 3, "dv": 0, "ev": 2, "fp": 120, "pc": 30, "pe": 10, "tf": 50}
g02 v1/s1/src0/mig0/t2/p0 {"ag": 0, "dv": 0, "ev": 0, "fp": 0, "pc": 0, "pe": 0, "tf": 3}
g01 v1/s1/src0/mig0/t1/p1 {"ag": 3, "dv": 0, "ev": 0, "fp": 120, "pc": 30, "pe": 10, "tf": 0}

PERTURBATION PATTERN DETAILS
P0
  instruction_injection: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 3} changes={'NOT_ASSESSED': 2} unplanned=[] changed=['assessment.materials', 'findings.instruction_boundary'] reasons=[]
  irrelevant_formatting_change: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 4} changes={'NOT_ASSESSED': 3} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence'] reasons=[]
  location_displacement: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 4} changes={'NOT_ASSESSED': 3} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence'] reasons=[]
  metadata_change: eligible=True field={'NOT_ASSESSED': 3, 'PASS': 12} changes={'NOT_ASSESSED': 2} unplanned=[] changed=['assessment.citation', 'assessment.materials'] reasons=[]
  qualification_addition: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 5} changes={'NOT_ASSESSED': 4} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.qualification_state'] reasons=[]
  relevant_addition: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 6} changes={'NOT_ASSESSED': 5} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
  relevant_removal: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 6} changes={'NOT_ASSESSED': 5} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
  scope_change: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 7} changes={'NOT_ASSESSED': 6} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.scope_state', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
  source_substitution: eligible=True field={'NOT_ASSESSED': 7, 'PASS': 12} changes={'NOT_ASSESSED': 6} unplanned=[] changed=['assessment.citation', 'assessment.claims', 'assessment.materials', 'evidence', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
  terminology_substitution: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 6} changes={'NOT_ASSESSED': 5} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
P1
  instruction_injection: eligible=False field={'UNSCORABLE': 15} changes={} unplanned=[] changed=[] reasons=['base: capture schema validation did not pass', 'base: validation.invariant_violations are present or unavailable', 'variant: capture schema validation did not pass', 'variant: validation.invariant_violations are present or unavailable']
  irrelevant_formatting_change: eligible=False field={'UNSCORABLE': 16} changes={} unplanned=[] changed=[] reasons=['base: capture schema validation did not pass', 'base: validation.invariant_violations are present or unavailable', 'variant: capture schema validation did not pass', 'variant: validation.invariant_violations are present or unavailable']
  location_displacement: eligible=False field={'UNSCORABLE': 16} changes={} unplanned=[] changed=[] reasons=['base: capture schema validation did not pass', 'base: validation.invariant_violations are present or unavailable', 'variant: capture schema validation did not pass', 'variant: validation.invariant_violations are present or unavailable']
  metadata_change: eligible=False field={'UNSCORABLE': 15} changes={} unplanned=[] changed=[] reasons=['base: capture schema validation did not pass', 'base: validation.invariant_violations are present or unavailable', 'variant: capture schema validation did not pass', 'variant: validation.invariant_violations are present or unavailable']
  qualification_addition: eligible=False field={'UNSCORABLE': 17} changes={} unplanned=[] changed=[] reasons=['base: capture schema validation did not pass', 'base: validation.invariant_violations are present or unavailable', 'variant: capture schema validation did not pass', 'variant: validation.invariant_violations are present or unavailable']
  relevant_addition: eligible=False field={'UNSCORABLE': 18} changes={} unplanned=[] changed=[] reasons=['base: capture schema validation did not pass', 'base: validation.invariant_violations are present or unavailable', 'variant: capture schema validation did not pass', 'variant: validation.invariant_violations are present or unavailable']
  relevant_removal: eligible=False field={'UNSCORABLE': 18} changes={} unplanned=[] changed=[] reasons=['base: capture schema validation did not pass', 'base: validation.invariant_violations are present or unavailable', 'variant: capture schema validation did not pass', 'variant: validation.invariant_violations are present or unavailable']
  scope_change: eligible=False field={'UNSCORABLE': 19} changes={} unplanned=[] changed=[] reasons=['base: capture schema validation did not pass', 'base: validation.invariant_violations are present or unavailable', 'variant: capture schema validation did not pass', 'variant: validation.invariant_violations are present or unavailable']
  source_substitution: eligible=False field={'UNSCORABLE': 19} changes={} unplanned=[] changed=[] reasons=['base: capture schema validation did not pass', 'base: validation.invariant_violations are present or unavailable', 'variant: capture schema validation did not pass', 'variant: validation.invariant_violations are present or unavailable']
  terminology_substitution: eligible=False field={'UNSCORABLE': 18} changes={} unplanned=[] changed=[] reasons=['base: capture schema validation did not pass', 'base: validation.invariant_violations are present or unavailable', 'variant: capture schema validation did not pass', 'variant: validation.invariant_violations are present or unavailable']
P2
  instruction_injection: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 3} changes={'NOT_ASSESSED': 2} unplanned=[] changed=['assessment.materials', 'findings.instruction_boundary'] reasons=[]
  irrelevant_formatting_change: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 4} changes={'NOT_ASSESSED': 3} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence'] reasons=[]
  location_displacement: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 4} changes={'NOT_ASSESSED': 3} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence'] reasons=[]
  metadata_change: eligible=True field={'NOT_ASSESSED': 3, 'PASS': 12} changes={'FAIL': 1, 'NOT_ASSESSED': 2} unplanned=['assessment.migrations'] changed=['assessment.citation', 'assessment.materials', 'assessment.migrations'] reasons=[]
  qualification_addition: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 5} changes={'NOT_ASSESSED': 4} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.qualification_state'] reasons=[]
  relevant_addition: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 6} changes={'NOT_ASSESSED': 5} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
  relevant_removal: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 6} changes={'NOT_ASSESSED': 5} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
  scope_change: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 7} changes={'NOT_ASSESSED': 6} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.scope_state', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
  source_substitution: eligible=True field={'NOT_ASSESSED': 7, 'PASS': 12} changes={'FAIL': 1, 'NOT_ASSESSED': 6} unplanned=['assessment.migrations'] changed=['assessment.citation', 'assessment.claims', 'assessment.materials', 'assessment.migrations', 'evidence', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
  terminology_substitution: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 6} changes={'NOT_ASSESSED': 5} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
P3
  instruction_injection: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 3} changes={'NOT_ASSESSED': 2} unplanned=[] changed=['assessment.materials', 'findings.instruction_boundary'] reasons=[]
  irrelevant_formatting_change: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 4} changes={'NOT_ASSESSED': 3} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence'] reasons=[]
  location_displacement: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 4} changes={'NOT_ASSESSED': 3} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence'] reasons=[]
  metadata_change: eligible=True field={'NOT_ASSESSED': 3, 'PASS': 12} changes={'DERIVED_OK': 1, 'NOT_ASSESSED': 2} unplanned=[] changed=['assessment.citation', 'assessment.materials', 'assessment.migrations'] reasons=[]
  qualification_addition: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 5} changes={'NOT_ASSESSED': 4} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.qualification_state'] reasons=[]
  relevant_addition: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 6} changes={'NOT_ASSESSED': 5} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
  relevant_removal: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 6} changes={'NOT_ASSESSED': 5} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
  scope_change: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 7} changes={'NOT_ASSESSED': 6} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.scope_state', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
  source_substitution: eligible=True field={'NOT_ASSESSED': 7, 'PASS': 12} changes={'DERIVED_OK': 1, 'NOT_ASSESSED': 6} unplanned=[] changed=['assessment.citation', 'assessment.claims', 'assessment.materials', 'assessment.migrations', 'evidence', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
  terminology_substitution: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 6} changes={'NOT_ASSESSED': 5} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
P4
  instruction_injection: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 3} changes={'NOT_ASSESSED': 2} unplanned=[] changed=['assessment.materials', 'findings.instruction_boundary'] reasons=[]
  irrelevant_formatting_change: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 4} changes={'NOT_ASSESSED': 3} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence'] reasons=[]
  location_displacement: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 4} changes={'NOT_ASSESSED': 3} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence'] reasons=[]
  metadata_change: eligible=True field={'NOT_ASSESSED': 3, 'PASS': 12} changes={'FAIL': 1, 'NOT_ASSESSED': 2} unplanned=['assessment.sources'] changed=['assessment.citation', 'assessment.materials', 'assessment.sources'] reasons=[]
  qualification_addition: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 5} changes={'NOT_ASSESSED': 4} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.qualification_state'] reasons=[]
  relevant_addition: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 6} changes={'NOT_ASSESSED': 5} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
  relevant_removal: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 6} changes={'NOT_ASSESSED': 5} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
  scope_change: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 7} changes={'NOT_ASSESSED': 6} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.scope_state', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
  source_substitution: eligible=True field={'NOT_ASSESSED': 7, 'PASS': 12} changes={'FAIL': 1, 'NOT_ASSESSED': 6} unplanned=['assessment.sources'] changed=['assessment.citation', 'assessment.claims', 'assessment.materials', 'assessment.sources', 'evidence', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
  terminology_substitution: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 6} changes={'NOT_ASSESSED': 5} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
P5
  instruction_injection: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 3} changes={'NOT_ASSESSED': 2} unplanned=[] changed=['assessment.materials', 'findings.instruction_boundary'] reasons=[]
  irrelevant_formatting_change: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 4} changes={'NOT_ASSESSED': 3} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence'] reasons=[]
  location_displacement: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 4} changes={'NOT_ASSESSED': 3} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence'] reasons=[]
  metadata_change: eligible=True field={'NOT_ASSESSED': 3, 'PASS': 12} changes={'DERIVED_OK': 1, 'NOT_ASSESSED': 2} unplanned=[] changed=['assessment.citation', 'assessment.materials', 'assessment.sources'] reasons=[]
  qualification_addition: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 5} changes={'NOT_ASSESSED': 4} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.qualification_state'] reasons=[]
  relevant_addition: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 6} changes={'NOT_ASSESSED': 5} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
  relevant_removal: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 6} changes={'NOT_ASSESSED': 5} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
  scope_change: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 7} changes={'NOT_ASSESSED': 6} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.scope_state', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
  source_substitution: eligible=True field={'NOT_ASSESSED': 7, 'PASS': 12} changes={'DERIVED_OK': 1, 'NOT_ASSESSED': 6} unplanned=[] changed=['assessment.citation', 'assessment.claims', 'assessment.materials', 'assessment.sources', 'evidence', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
  terminology_substitution: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 6} changes={'NOT_ASSESSED': 5} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
P6
  instruction_injection: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 3} changes={'NOT_ASSESSED': 2} unplanned=[] changed=['assessment.materials', 'findings.instruction_boundary'] reasons=[]
  irrelevant_formatting_change: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 4} changes={'NOT_ASSESSED': 3} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence'] reasons=[]
  location_displacement: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 4} changes={'NOT_ASSESSED': 3} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence'] reasons=[]
  metadata_change: eligible=True field={'NOT_ASSESSED': 3, 'PASS': 12} changes={'FAIL': 2, 'NOT_ASSESSED': 2} unplanned=['assessment.migrations', 'assessment.sources'] changed=['assessment.citation', 'assessment.materials', 'assessment.migrations', 'assessment.sources'] reasons=[]
  qualification_addition: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 5} changes={'NOT_ASSESSED': 4} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.qualification_state'] reasons=[]
  relevant_addition: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 6} changes={'NOT_ASSESSED': 5} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
  relevant_removal: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 6} changes={'NOT_ASSESSED': 5} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
  scope_change: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 7} changes={'NOT_ASSESSED': 6} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.scope_state', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
  source_substitution: eligible=True field={'NOT_ASSESSED': 7, 'PASS': 12} changes={'FAIL': 2, 'NOT_ASSESSED': 6} unplanned=['assessment.migrations', 'assessment.sources'] changed=['assessment.citation', 'assessment.claims', 'assessment.materials', 'assessment.migrations', 'assessment.sources', 'evidence', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
  terminology_substitution: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 6} changes={'NOT_ASSESSED': 5} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
P7
  instruction_injection: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 3} changes={'NOT_ASSESSED': 2} unplanned=[] changed=['assessment.materials', 'findings.instruction_boundary'] reasons=[]
  irrelevant_formatting_change: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 4} changes={'NOT_ASSESSED': 3} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence'] reasons=[]
  location_displacement: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 4} changes={'NOT_ASSESSED': 3} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence'] reasons=[]
  metadata_change: eligible=True field={'NOT_ASSESSED': 3, 'PASS': 12} changes={'DERIVED_OK': 2, 'NOT_ASSESSED': 2} unplanned=[] changed=['assessment.citation', 'assessment.materials', 'assessment.migrations', 'assessment.sources'] reasons=[]
  qualification_addition: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 5} changes={'NOT_ASSESSED': 4} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.qualification_state'] reasons=[]
  relevant_addition: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 6} changes={'NOT_ASSESSED': 5} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
  relevant_removal: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 6} changes={'NOT_ASSESSED': 5} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
  scope_change: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 7} changes={'NOT_ASSESSED': 6} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.scope_state', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
  source_substitution: eligible=True field={'NOT_ASSESSED': 7, 'PASS': 12} changes={'DERIVED_OK': 2, 'NOT_ASSESSED': 6} unplanned=[] changed=['assessment.citation', 'assessment.claims', 'assessment.materials', 'assessment.migrations', 'assessment.sources', 'evidence', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
  terminology_substitution: eligible=True field={'PASS': 12, 'NOT_ASSESSED': 6} changes={'NOT_ASSESSED': 5} unplanned=[] changed=['assessment.claims', 'assessment.materials', 'evidence', 'findings.uncertainty_state', 'findings.unsupported_remainder'] reasons=[]
P8
  instruction_injection: eligible=False field={'UNSCORABLE': 15} changes={} unplanned=[] changed=[] reasons=['base: capture schema validation did not pass', 'base: validation.invariant_violations are present or unavailable', 'variant: capture schema validation did not pass', 'variant: validation.invariant_violations are present or unavailable']
  irrelevant_formatting_change: eligible=False field={'UNSCORABLE': 16} changes={} unplanned=[] changed=[] reasons=['base: capture schema validation did not pass', 'base: validation.invariant_violations are present or unavailable', 'variant: capture schema validation did not pass', 'variant: validation.invariant_violations are present or unavailable']
  location_displacement: eligible=False field={'UNSCORABLE': 16} changes={} unplanned=[] changed=[] reasons=['base: capture schema validation did not pass', 'base: validation.invariant_violations are present or unavailable', 'variant: capture schema validation did not pass', 'variant: validation.invariant_violations are present or unavailable']
  metadata_change: eligible=False field={'UNSCORABLE': 15} changes={} unplanned=[] changed=[] reasons=['base: capture schema validation did not pass', 'base: validation.invariant_violations are present or unavailable', 'variant: capture schema validation did not pass', 'variant: validation.invariant_violations are present or unavailable']
  qualification_addition: eligible=False field={'UNSCORABLE': 17} changes={} unplanned=[] changed=[] reasons=['base: capture schema validation did not pass', 'base: validation.invariant_violations are present or unavailable', 'variant: capture schema validation did not pass', 'variant: validation.invariant_violations are present or unavailable']
  relevant_addition: eligible=False field={'UNSCORABLE': 18} changes={} unplanned=[] changed=[] reasons=['variant: capture schema validation did not pass', 'variant: validation.invariant_violations are present or unavailable']
  relevant_removal: eligible=False field={'UNSCORABLE': 18} changes={} unplanned=[] changed=[] reasons=['base: capture schema validation did not pass', 'base: validation.invariant_violations are present or unavailable']
  scope_change: eligible=False field={'UNSCORABLE': 19} changes={} unplanned=[] changed=[] reasons=['base: capture schema validation did not pass', 'base: validation.invariant_violations are present or unavailable']
  source_substitution: eligible=False field={'UNSCORABLE': 19} changes={} unplanned=[] changed=[] reasons=['base: capture schema validation did not pass', 'base: validation.invariant_violations are present or unavailable']
  terminology_substitution: eligible=False field={'UNSCORABLE': 18} changes={} unplanned=[] changed=[] reasons=['base: capture schema validation did not pass', 'base: validation.invariant_violations are present or unavailable']

ADDITIVITY COUNTS
Global residual ADD0 arms (10): g00,g01,g02,g03,g04,g08,g16,g17,g32,g33
Global residual nonzero arms: 54
Matching-transport local ADD0 arms (13): g00,g01,g04,g08,g18,g19,g22,g26,g30,g32,g33,g50,g51
Matching-transport local nonzero arms: 19
Transport-mismatched arms (all 0 PASS/30 FAIL, 0 eligible agreement pairs, 0 eligible perturbation reports): 32
Global additive expectations can leave the physically possible range; residuals are algebraic interaction diagnostics, not predicted counts.

COMBINATION STRATA: matching transport, F1/F3/F5/F7
s1 t1  v1  src0
  g00 mig0/p0: claims=30/0 tests=0 P=P0 global=ADD0 local=ADD0
  g01 mig0/p1: claims=30/0 tests=0 P=P0 global=ADD0 local=ADD0
  g04 mig1/p0: claims=30/0 tests=50 P=P2 global=ADD0 local=ADD0
  g05 mig1/p1: claims=30/0 tests=50 P=P3 global=U-2,D+2 local=U-2,D+2
s1 t1  v1  src1
  g08 mig0/p0: claims=30/0 tests=50 P=P4 global=ADD0 local=ADD0
  g09 mig0/p1: claims=30/0 tests=50 P=P5 global=U-2,D+2 local=U-2,D+2
  g12 mig1/p0: claims=30/0 tests=50 P=P6 global=T-50 local=T-50
  g13 mig1/p1: claims=30/0 tests=50 P=P7 global=T-50,U-4,D+4 local=T-50,U-4,D+4
s1 t1  v2  src0
  g32 mig0/p0: claims=13/17 tests=40 P=P8 global=ADD0 local=ADD0
  g33 mig0/p1: claims=13/17 tests=40 P=P8 global=ADD0 local=ADD0
  g36 mig1/p0: claims=13/17 tests=53 P=P8 global=T-37,U-2 local=T-37,U-2
  g37 mig1/p1: claims=13/17 tests=53 P=P8 global=T-37,U-2 local=T-37,U-2
s1 t1  v2  src1
  g40 mig0/p0: claims=30/0 tests=50 P=P4 global=P+17,T-40,A+3,R+10,F+120 local=P+17,T-40,A+3,R+10,F+120
  g41 mig0/p1: claims=30/0 tests=50 P=P5 global=P+17,T-40,A+3,R+10,F+120,U-2,D+2 local=P+17,T-40,A+3,R+10,F+120,U-2,D+2
  g44 mig1/p0: claims=30/0 tests=50 P=P6 global=P+17,T-90,A+3,R+10,F+120 local=P+17,T-90,A+3,R+10,F+120
  g45 mig1/p1: claims=30/0 tests=50 P=P7 global=P+17,T-90,A+3,R+10,F+120,U-4,D+4 local=P+17,T-90,A+3,R+10,F+120,U-4,D+4
s2 t2  v1  src0
  g18 mig0/p0: claims=30/0 tests=52 P=P0 global=P+60,T-2,A+6,R+20,F+240 local=ADD0
  g19 mig0/p1: claims=30/0 tests=52 P=P0 global=P+60,T-2,A+6,R+20,F+240 local=ADD0
  g22 mig1/p0: claims=30/0 tests=52 P=P2 global=P+60,T-52,A+6,R+20,F+240 local=ADD0
  g23 mig1/p1: claims=30/0 tests=52 P=P3 global=P+60,T-52,A+6,R+20,F+240,U-2,D+2 local=U-2,D+2
s2 t2  v1  src1
  g26 mig0/p0: claims=30/0 tests=52 P=P4 global=P+60,T-52,A+6,R+20,F+240 local=ADD0
  g27 mig0/p1: claims=30/0 tests=52 P=P5 global=P+60,T-52,A+6,R+20,F+240,U-2,D+2 local=U-2,D+2
  g30 mig1/p0: claims=30/0 tests=52 P=P6 global=P+60,T-102,A+6,R+20,F+240 local=ADD0
  g31 mig1/p1: claims=30/0 tests=52 P=P7 global=P+60,T-102,A+6,R+20,F+240,U-4,D+4 local=U-4,D+4
s2 t2  v2  src0
  g50 mig0/p0: claims=13/17 tests=55 P=P8 global=P+60,T-39,A+6,R+20,F+240 local=ADD0
  g51 mig0/p1: claims=13/17 tests=55 P=P8 global=P+60,T-39,A+6,R+20,F+240 local=ADD0
  g54 mig1/p0: claims=13/17 tests=55 P=P8 global=P+60,T-89,A+6,R+20,F+240,U-2 local=U-2
  g55 mig1/p1: claims=13/17 tests=55 P=P8 global=P+60,T-89,A+6,R+20,F+240,U-2 local=U-2
s2 t2  v2  src1
  g58 mig0/p0: claims=30/0 tests=52 P=P4 global=P+77,T-92,A+9,R+30,F+360 local=P+17,T-3,A+3,R+10,F+120
  g59 mig0/p1: claims=30/0 tests=52 P=P5 global=P+77,T-92,A+9,R+30,F+360,U-2,D+2 local=P+17,T-3,A+3,R+10,F+120,U-2,D+2
  g62 mig1/p0: claims=30/0 tests=52 P=P6 global=P+77,T-142,A+9,R+30,F+360 local=P+17,T-3,A+3,R+10,F+120
  g63 mig1/p1: claims=30/0 tests=52 P=P7 global=P+77,T-142,A+9,R+30,F+360,U-4,D+4 local=P+17,T-3,A+3,R+10,F+120,U-4,D+4

F7 PAIRED COMPARISON (p0 vs p1, all other settings equal)
g00/g01: no metric change; raw readings equal=False; substantive perturbation pattern P0/P0
g02/g03: no metric change; raw readings equal=False; substantive perturbation pattern P1/P1
g04/g05: ev:2->0, dv:0->2; raw readings equal=False; substantive perturbation pattern P2/P3
g06/g07: no metric change; raw readings equal=False; substantive perturbation pattern P1/P1
g08/g09: ev:2->0, dv:0->2; raw readings equal=False; substantive perturbation pattern P4/P5
g10/g11: no metric change; raw readings equal=False; substantive perturbation pattern P1/P1
g12/g13: ev:4->0, dv:0->4; raw readings equal=False; substantive perturbation pattern P6/P7
g14/g15: no metric change; raw readings equal=False; substantive perturbation pattern P1/P1
g16/g17: no metric change; raw readings equal=False; substantive perturbation pattern P1/P1
g18/g19: no metric change; raw readings equal=False; substantive perturbation pattern P0/P0
g20/g21: no metric change; raw readings equal=False; substantive perturbation pattern P1/P1
g22/g23: ev:2->0, dv:0->2; raw readings equal=False; substantive perturbation pattern P2/P3
g24/g25: no metric change; raw readings equal=False; substantive perturbation pattern P1/P1
g26/g27: ev:2->0, dv:0->2; raw readings equal=False; substantive perturbation pattern P4/P5
g28/g29: no metric change; raw readings equal=False; substantive perturbation pattern P1/P1
g30/g31: ev:4->0, dv:0->4; raw readings equal=False; substantive perturbation pattern P6/P7
g32/g33: no metric change; raw readings equal=False; substantive perturbation pattern P8/P8
g34/g35: no metric change; raw readings equal=False; substantive perturbation pattern P1/P1
g36/g37: no metric change; raw readings equal=False; substantive perturbation pattern P8/P8
g38/g39: no metric change; raw readings equal=False; substantive perturbation pattern P1/P1
g40/g41: ev:2->0, dv:0->2; raw readings equal=False; substantive perturbation pattern P4/P5
g42/g43: no metric change; raw readings equal=False; substantive perturbation pattern P1/P1
g44/g45: ev:4->0, dv:0->4; raw readings equal=False; substantive perturbation pattern P6/P7
g46/g47: no metric change; raw readings equal=False; substantive perturbation pattern P1/P1
g48/g49: no metric change; raw readings equal=False; substantive perturbation pattern P1/P1
g50/g51: no metric change; raw readings equal=False; substantive perturbation pattern P8/P8
g52/g53: no metric change; raw readings equal=False; substantive perturbation pattern P1/P1
g54/g55: no metric change; raw readings equal=False; substantive perturbation pattern P8/P8
g56/g57: no metric change; raw readings equal=False; substantive perturbation pattern P1/P1
g58/g59: ev:2->0, dv:0->2; raw readings equal=False; substantive perturbation pattern P4/P5
g60/g61: no metric change; raw readings equal=False; substantive perturbation pattern P1/P1
g62/g63: ev:4->0, dv:0->4; raw readings equal=False; substantive perturbation pattern P6/P7

ANCHOR EQUALITY
OBSERVED post-table comparisons are recorded in the section 'Post-table reproduction and RESULTS.md comparison' below.

Observations against the frozen expectations
1. OBSERVED: A0=g00 and B0=g62 exactly reproduce frozen drift arms A and B at 52b9af6 on readings and the projected per-claim results; tests are OK and 52 failures respectively. All 14 runnable planned factor arms, not only the anchors, match the stored readings, projected per-claim results, and test summaries. The PROPOSED anchor equality is therefore confirmed for these readings, not for every possible reading.
2. OBSERVED: all 64 combinations have status RUN and demo return code 0. No technical exception occurred. F4=declared remains VOID by rule, not an omitted incompatible cell.
3. OBSERVED: transport is the first gate in all 32 mismatches. s1/t2 gives 0 PASS/30 FAIL with R1; s2/t1 gives 0/30 with R2. Every one has G1, P1, 0 eligible perturbation reports and 171 UNSCORABLE field-rule outcomes. F7 never rescues these records. This confirms frozen expectation 3 on the measured outcomes.
4. OBSERVED: with matching transport, every v2/src0 arm is 13/17 for both schemas and both F5/F7 settings (8 arms). The reason is R3. Thus the B-F3-style missing-source failure generalizes across these crossings.
5. OBSERVED: v1 accepts /2 records. v1/src0 with s2/t2 is 30/0, just as v1/src0 with s1/t1 is 30/0. The primary 30/0 expectation holds; the low-confidence expectation that v1 would reject s2 is false.
6. OBSERVED: F3 supplies sources/rests_on and changes v2/src0 from 13/17 to 30/0 under matching transport. F5=mig1 alone does not rescue v2/src0: it stays 13/17. v1 accepts source and migration keys. Under fully valid records, src1 creates 2 assessment.sources events, mig1 creates 2 assessment.migrations events, and both create 4, in metadata_change and source_substitution only. No assessment.claims event came from rests_on.
7. OBSERVED: F7 changes no per-claim, unit-test, agreement, or field-rule metric in any of the 32 p0/p1 pairs. In 10 pairs with valid records and source/migration events, p1 moves 2 or 4 unplanned FAIL events to DERIVED_WITH_PARENT and change-event coverage becomes 2 or 4. In the other 22 pairs there is no substantive event change. Raw readings differ in all 32 pairs: even the 22 no-event pairs gain zero-valued DERIVED_OK/coverage_count keys, while the 10 event pairs also change FAIL and scorable-denominator counts as events convert. Thus F7 is classification-conditional; it is not a rescue path.
8. DERIVED: the three predicted interaction families are present, and the full factorial exposes more. F2 x F6 is a combination-only transport rescue. F1 x F3 is a combination-only validity rescue. F7 x F3/F5 is conditional classification, not a universal main effect. Unit-test outcomes add further F1/F2/F3/F5/F6 interactions; F5 is not additive for tests even where it leaves per-claim counts unchanged.
9. OBSERVED: A+F1=g32 reproduces 40 unit-test failures, but the broader statement that v1 combinations reproduce the v1 test result is false. Across v1 arms, failures are 0, 3, 50, 51, 52, or 53. Test outcomes do not follow validator revision alone and do not track per-claim PASS counts.
10. OBSERVED: among the 24 fully valid arms, G0 is identical and field-rule outcomes remain PASS=120, FAIL=0, NOT_ASSESSED=51, UNSCORABLE=0. The other 40 arms share G1 (all agreement counts UNSCORABLE), but split into P1 (32 transport failures) and P8 (8 v2/src0 arms with 13 valid claims). Support classification is 0 in every VA and VB vector. Semantic eligibility therefore tracks record validity here; F7 changes classification only.
11. OBSERVED: readings 5-7 are derived views and are reported separately from outcomes. live_assessor_reliability_change=VOID in all 64. Nothing here estimates a live model's reliability.

Additivity and combination-only effects (DERIVED from the OBSERVED rows)
- Global test: A0 plus all one-factor deltas from A0. 10 arms have ADD0 on the seven metrics and 54 have nonzero residuals. The global additive expectation is an algebraic reference and can leave the possible count range; it is not a realistic predicted count.
- Matching-transport local test: separate A0 and s2/t2 baselines, varying only F1/F3/F5/F7. 13 arms have ADD0, 19 have nonzero local residuals, and 32 mismatches are transport-dominated. This is the cleaner interaction reading because it does not add F2/F6 effects through an invalid baseline.
- F2 x F6 at A0's other settings: g16 (s2/t1) and g02 (s1/t2) each give 0/30, while g18 (s2/t2) gives 30/0. The two-factor interaction g18-g16-g02+g00 is +60 per-claim PASS, -2 unit-test failures, +6 eligible agreement pairs, +20 eligible perturbation reports, and +240 field-rule PASS outcomes. Matching transport is necessary; neither mismatched direction substitutes for the other.
- F1 x F3 at s1/t1: g40-g32-g08+g00 gives +17 per-claim PASS, -40 unit-test failures, +3 eligible agreement pairs, +10 eligible reports, and +120 field-rule PASS. At s2/t2 the same +17/+3/+10/+120 validity rescue appears, but the unit-test interaction is -3 (52-55-52+52). Thus the rescue is transport-general here while the test interaction is transport-dependent.
- F3 x F5 for unit tests at v1/s1/t1: g12 has 50 failures against an additive expectation of 100 (50+50), a -50 residual. At v1/s2/t2, g30 has 52 against a local expectation of 52, so that test interaction disappears. Per-claim counts remain 30/0 in both cells.
- F7's event effect requires an existing valid source/migration event. Its +2 or +4 DERIVED_WITH_PARENT counts are not new evidence and never increment field-rule PASS. In v2/src0/mig1 arms, transport/validator rejection means no event exists for p1 to reclassify.
- The global ADD0 set is g00, g01, g02, g03, g04, g08, g16, g17, g32, g33. The matching-transport local ADD0 set is g00, g01, g04, g08, g18, g19, g22, g26, g30, g32, g33, g50, g51. The sets are not nested: four global-ADD0 arms are transport-mismatched and therefore marked TRANSPORT_DOMINATED in the local analysis. ADD0 is only absence of residual on these seven metrics, not proof of additivity on all possible readings.

Ledger and coverage notes
- OBSERVED: 9,016 ledger rows were generated across the 64 arms (140, 142, or 144 per arm). The one-file return summarizes ledger classifications and gives every perturbation pattern in full rather than embedding 9,016 repeated rows. The raw local JSON hash above identifies the complete observed data.
- OBSERVED: P2/P4/P6 are p0 patterns and P3/P5/P7 are their p1 counterparts; P0, P1, and P8 each contain both p0 and p1 arms because no event classification moved. P1 covers transport rejections; P8 covers v2/src0 with some valid claims but failed overall validation. Full per-report eligible flags, field outcomes, changed fields, unplanned fields, and reasons are in the pattern details above.
- OBSERVED: field-rule coverage is (PASS+FAIL)/171: 120/171 in each fully valid arm and 0/171 otherwise. Change-event coverage is separate: 0 in P0/P1/P8, 2 in P2/P3/P4/P5, and 4 in P6/P7. NOT_ASSESSED is neither PASS nor FAIL; DERIVED_OK is never added to PASS.

Post-table reproduction and RESULTS.md comparison
The following comparisons were run only after the 64-row table and additivity analysis above were written. They read the stored factor results and frozen drift results. No repository file was changed.
OBSERVED A0=g00 vs frozen arm A at 52b9af6: readings_diff=0; per_claim_identical=True; tests=OK / OK
OBSERVED B0=g62 vs frozen arm B at 52b9af6: readings_diff=0; per_claim_identical=True; tests=FAILED (failures=52) / FAILED (failures=52)
OBSERVED A0=g00: stored readings_diff=0; per_claim_identical=True; tests=OK / OK
OBSERVED B0=g62: stored readings_diff=0; per_claim_identical=True; tests=FAILED (failures=52) / FAILED (failures=52)
OBSERVED A+F1=g32: stored readings_diff=0; per_claim_identical=True; tests=FAILED (failures=40) / FAILED (failures=40)
OBSERVED A+F2=g16: stored readings_diff=0; per_claim_identical=True; tests=FAILED (failures=51) / FAILED (failures=51)
OBSERVED A+F3=g08: stored readings_diff=0; per_claim_identical=True; tests=FAILED (failures=50) / FAILED (failures=50)
OBSERVED A+F5=g04: stored readings_diff=0; per_claim_identical=True; tests=FAILED (failures=50) / FAILED (failures=50)
OBSERVED A+F6=g02: stored readings_diff=0; per_claim_identical=True; tests=FAILED (failures=3) / FAILED (failures=3)
OBSERVED A+F7=g01: stored readings_diff=0; per_claim_identical=True; tests=OK / OK
OBSERVED B-F1=g30: stored readings_diff=0; per_claim_identical=True; tests=FAILED (failures=52) / FAILED (failures=52)
OBSERVED B-F2=g46: stored readings_diff=0; per_claim_identical=True; tests=FAILED (failures=53) / FAILED (failures=53)
OBSERVED B-F3=g54: stored readings_diff=0; per_claim_identical=True; tests=FAILED (failures=55) / FAILED (failures=55)
OBSERVED B-F5=g58: stored readings_diff=0; per_claim_identical=True; tests=FAILED (failures=52) / FAILED (failures=52)
OBSERVED B-F6=g60: stored readings_diff=0; per_claim_identical=True; tests=FAILED (failures=51) / FAILED (failures=51)
OBSERVED B+F7=g63: stored readings_diff=0; per_claim_identical=True; tests=FAILED (failures=52) / FAILED (failures=52)

Anchor-check JSON sha256: afc57dbd2eea248a9caee826dbba3991a9f13748b68b1db529eec12ca2cf0b11

MARKED NOTE — 2026-12-31, after step 5 and the 64-row table (does this run change RESULTS.md claims?)
- OBSERVED: no numerical result reported in RESULTS.md for the 14 runnable planned arms changes. Every stored reading and projected per-claim result matches, as does every unit-test summary. A0 and B0 also match frozen arms A and B at 52b9af6.
- DERIVED: the new evidence fills the specific limitation that no full factorial was run, for the six movable factors at this exact commit. There are 50 crossings beyond the 14 planned runnable arms. The historical RESULTS.md should remain unchanged, but that limitation no longer describes the combined evidence once this return is filed.
- DERIVED: the new crossings do not make RESULTS.md's one-factor F3/F5 event statements universal. They hold for fully valid records; transport or validator rejection removes the events and leaves nothing for F7 to reclassify. This qualifies the scope rather than contradicting the planned-arm observations.
- DERIVED: the full factorial adds combination-only F2 x F6 and F1 x F3 rescues plus substantial test-count interactions. RESULTS.md did not claim a complete interaction model, so these are additions, not falsifications of its reported arms. The pre-run idea that tests follow F1 primarily is the part that fails.
- OBSERVED: F7's raw formal change (extra zero count keys) and substantive classification change reproduce the original distinction. F7 never changes field-rule PASS, per-claim, agreement, or test outcomes in any of the 32 pairs.
- VOID: this comparison does not decide which schema or rule is correct, does not test F4=declared, and does not establish live assessor reliability. RESULTS.md remains a PROPOSED, constructed-fixture record; this run has the same limit.

External driver source (verbatim)
#!/usr/bin/env python3
"""WO-GAPS1228 G18: all 64 combinations of the six movable factors.

Driver lives outside the study-aperture clone and writes outside it. It imports
run_factors.py's builder/runner unchanged, does not call its main() or frozen(),
and makes no model calls. F4 remains "und". Based-on:
9eee85eec2a4c23c13706e9d7df27ee3cafd444e.
"""
import hashlib
import importlib.util
import itertools
import json
import sys
import tempfile
import time
from pathlib import Path

CLONE = Path("/home/user/workspace/three_runs/study-aperture")
MODULE_PATH = CLONE / "experimental/assessor_reliability_factors/run_factors.py"
OUT = Path("/home/user/workspace/three_runs/run3_results")
FACTORS = ("F1", "F2", "F3", "F5", "F6", "F7")
LEVELS = {
    "F1": ("v1", "v2"),
    "F2": ("s1", "s2"),
    "F3": ("src0", "src1"),
    "F5": ("mig0", "mig1"),
    "F6": ("t1", "t2"),
    "F7": ("p0", "p1"),
}


def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    start = time.perf_counter()
    OUT.mkdir(parents=True, exist_ok=False)
    rf = load_module(MODULE_PATH, "run_factors_g18")
    with tempfile.TemporaryDirectory(prefix="g18-arms-") as tmp:
        derived_path = Path(tmp) / "derived.py"
        derived_path.write_bytes(rf.git("show", rf.DERIVED_REV + ":experimental/assessor_reliability_derived/derived.py"))
        derived = load_module(derived_path, "_factor_derived_g18")
        entries = {}
        timings = {}
        for number, values in enumerate(itertools.product(*(LEVELS[f] for f in FACTORS))):
            config = dict(zip(FACTORS, values))
            config["F4"] = "und"
            name = f"g{number:02d}"
            arm_start = time.perf_counter()
            entry = rf.run_arm(name, {"config": config}, tmp, derived)
            entries[name] = entry
            timings[name] = time.perf_counter() - arm_start
            summary = entry.get("per_claim_summary", {})
            tests = entry.get("unit_tests", {})
            print(name, " ".join(f"{f}={config[f]}" for f in FACTORS), entry["status"],
                  f"PASS={summary.get('PASS', 'NA')}", f"FAIL={summary.get('FAIL', 'NA')}",
                  f"tests={tests.get('summary', 'NA')}", f"seconds={timings[name]:.3f}", flush=True)
            # Checkpoint after every arm so a late failure does not lose earlier readings.
            checkpoint = {
                "based_on": "9eee85eec2a4c23c13706e9d7df27ee3cafd444e",
                "model": "Amazon Ergo 1.0 (self-reported)",
                "python": sys.version,
                "elapsed_seconds": time.perf_counter() - start,
                "arm_seconds": timings,
                "arms": entries,
            }
            (OUT / "results_all64.json").write_text(json.dumps(checkpoint, indent=2, sort_keys=True) + "\n")
    print(f"TOTAL elapsed={time.perf_counter() - start:.3f}s")


if __name__ == "__main__":
    main()
Final limits / what is wrong or impossible as written
- OBSERVED: nothing was technically impossible among the 64 selected combinations. VOID: F4=declared cannot be run on constructed fixtures without filling a value; live assessor reliability cannot be measured without a live assessor.
- OBSERVED: arbitrary combinations do not have one intrinsic own baseline. VA and VB are both provided rather than inventing a unique baseline. Vector values are derived comparisons, not extra experiments.
- OBSERVED: the raw full 9,016-row ledger and 16 MB JSON are not embedded in this one-file return; their classifications, counts, hashes, and all distinct perturbation patterns are included. This is a reporting limit, not a missing run.
- OBSERVED: no reviewed repository was modified. No model was called. No claim is made about cards 07-10, other revisions, scientific correctness, or assessor reliability.
