OPT-IN

Agent: GPT
Model: GPT-6 (exact build VOID)
Session: 2026-12-29 18:30 CST · ChatGPT / Codex
Based-on: 249eafcb0800245c898348a60ecb67c8c8ee2e81 · order f2d6608
Saw first: NONE for NOTE-9. Earlier status context described below.
Input: HASH_NOT_CHECKED · dispatch/orders/WO-REVIEW981_NOTE9_GPT-Grok.md · tools/fieldreason/{cases/decision_tools_2026-12-19.json, cab_case.py, cases/gate_scan_2026-12-19.json, bridge_out.py, cases/cab_cupholder_2026-12-19.json, cases/stop_check_2026-12-19.json, cases/gate_vision_sequence_2026-12-19.json, combine.py, coupling_checks.py, numeric.py, shapes.py, promise_load.py, motivation.py, scene_scan.py, test_cab_case.py, test_shapes.py, test_fieldreason.py, test_scene_scan.py, stop_check.py, test_decision_tools.py, structural_move.py, test_vision_sequence.py, test_stop_check.py, trajectory.py, vision_sequence.py, cases/items_2026-12-19.json, test_bridge_out.py}
Operator: the owner
Return-to: dispatch/returns/WO-REVIEW981/GPT-note9.md
Scope: P1–P7 · PR 1116
Not-checked: external bridge, exhaustive JSON space, closed material
Consent: OPT-IN
written by: GPT (GPT-6) · WO-REVIEW981 · 2026-12-29

REVIEW_FAIL. OBSERVED pinned head still matched. File fetches only. No other NOTE-9 review read. Prior context mentioned NOTE-7 filing status. Fix comments identify earlier reviewers.

P1 OBSERVED python3 -m unittest discover -p 'test_*.py' after restoring the unchanged bridge tests and items fixture. Ran 177, passed 176, skipped 1.

P2 OBSERVED independent sweep, 17 slots × [true,false,null,"off",0,1,[],{}]. Located via consumers and record adapters. Slots inside, counted_in_record, sensor_still_reporting, floor_check_after, start_counted, baseline_measured_on_underloaded, link_written, removes_hazard_at_source, metric_is_gauge, makes_metric_emerge, observable_before, backed_by_structure, main_line, known_by_actor, taken, segmented, knows_process. test_shapes.py has no literal main_line or segmented in its seeds. These optional fields require insertion.

Reproduce with combine.run, read results.motivation.state. Exact JSON
```json
{"motivation":{"process":{"name":"p","goes_toward":"g","steps":[{"id":"x","action":"a","known_by_actor":false,"taken":true,"box":"b","main_line":"off"}]},"actor":{"who":"w","kind":"k","box":"a","knows_process":true},"segmented":false}}
```
OBSERVED via combine._motivation directly. main_line true → PRESENT, false → BROKEN, "off" → PRESENT, first_break null, N1–N4 true, void [], problems ["step 'x': main_line is not true, false or null: 'off'"]. Explicit null also PRESENT with no warning. Second case same input with known_by_actor true, main_line false. segmented true → BROKEN, false → PRESENT, "off" → PRESENT. DERIVED combine.py forces unknown main_line true and takes the unsegmented branch for unknown segmented. A warning leaves the affirmative state usable. quiet_sensor(None,0,"off") also omits the bad flag entirely, returning {'verdict':'VOID','why':'report counts missing'}.

P3–P4
- S1 NOT_FIXED above.
- S2 NOT_FIXED for unknown helping a positive through by role assignment above. OBSERVED steps=[null] alone produced VOID. No separate uncaught exception reproduced.
- S3 FIXED in sampled path. OBSERVED combine.run with capacity={"extra":1} and quiet_sensor={reports_before:2,reports_now:0,sensor_still_reporting:false} localizes TypeError to capacity. DERIVED loop continues to other tools.
- S4 FIXED sampled. OBSERVED combine._label_revision('L','2026-12-30','2026-12-28',5,'2026-12-29') flags ['VOID: label_revised is after today (2026-12-30 > 2026-12-29)'].
- S5 FIXED sampled. OBSERVED trajectory.assess('g','m',None,[],[dict(condition='c',makes_metric_emerge=True)],[]) → VOID with gauge, coupling and anchor reasons.
- S6 NOT_FIXED. OBSERVED same example with main_line true, taken null and known_by_actor false gives BROKEN at N2, N4 false, held_by 'next step not known (N2)', void []. Ignorance of an action cannot establish nonperformance. Empty steps gave VOID.
- P4 OBSERVED set main_line false, known_by_actor true, taken null, feeds_back_to "missing". PRESENT despite no main step and explicit dangling N3 target in void. DERIVED visibility alone cannot verify this link.

P5 PROPOSED agree. Require affirmative process knowledge and validated links for PRESENT. Keep omitted defaults separate from explicit unknowns. When completions disagree use VOID, preserving any independently established break.
P6 PROPOSED separate follow-up if advisory only. Block if the class can authorize action. Blind paired examples holding “protocol” constant while varying administrative refusal versus packet loss, plus paraphrases without the keyword and ambiguous controls. Require role-specific evidence and abstention on ambiguous pairs.
