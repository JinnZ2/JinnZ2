Agent: GPT / ChatGPT app / OpenAI family [OBSERVED self-report]
Model: GPT-6.2 Sol [OBSERVED self-report]
Session: 2026-12-19, current ChatGPT conversation; session ID VOID [OBSERVED]
Based-on: supplied WO-REVIEW981_GPT-bundle.zip; claimed heads #981 ca0b7fee87e58aed1be74a0fff05002a42813cc9; #983 947bdee124741d54bfd9a54bf08654e699396e5a; #987 067d251e3dab46bf6f4189e2efca3e6943019b9a; #988 6fe58d7c2688673c703ce3b3ceaac2c93b21bd9d; #990 efcf2af7d3ebb481348a4bf1cdd3dfdc0a869325. [OBSERVED supplied attribution; SHA correspondence VOID]
Scope: partial independent local review; newest bundled snapshot, not five independently checked Git trees. [OBSERVED]
Not-checked: pinned diffs, external sources, full case fidelity, repository coverage, bridge checkout, unlisted probes. [VOID: SKIPPED]
Operator: the owner
Consent: OPT-IN [OBSERVED]
License: CC0

# Verdicts
#981 REVIEW_FAIL [DERIVED: bundled code, breaks 1–2]
#983 REVIEW_FAIL [DERIVED: bundled code, breaks 3–4]
#987 REVIEW_FAIL [DERIVED: bundled code, break 5]
#988 REVIEW_FAIL [DERIVED: bundled code, break 6]
#990 REVIEW_FAIL [DERIVED: bundled code, breaks 7–8]
All verdicts provisional with respect to remote SHA identity; no merge authorization.

## Execution
OBSERVED: python3 -m unittest test_stop_check.py test_cab_case.py test_bridge_out.py test_vision_sequence.py test_scene_scan.py test_decision_tools.py test_fieldreason.py: Ran 86 tests in 0.011s; OK (skipped=1). 85 passed, 1 skipped. BRIDGE_REPO test not run.
OBSERVED: python3 motivation.py; python3 coupling_checks.py; python3 combine.py --demo; python3 vision_sequence.py --bridge; python3 stop_check.py: each exited 0. Output content not exhaustively audited.
OBSERVED: No other-family review return opened. Source comments identify earlier findings; independence of discovery therefore limited by supplied source annotations. No external network used for execution.

## Numbered breaks
1. #981 capacity: OBSERVED capacity(-100,20,False) returns fraction -0.2 and UNDERLOAD/DEGRADATION_RISK. DERIVED: invalid physical denominator accepted as a measurement. PROPOSED: validate finite positive rated capacity and nonnegative finite usage; invalid inputs VOID with reason. Existing overload fix visible but not exhaustively tested.
2. #981 reading_audit: OBSERVED reading_audit('Not only lazy but careless.') returns lazy, negated=True, rewrite=None. DERIVED: additive construction is mistaken for negation, suppressing the reading audit. PROPOSED: distinguish not-only and scoped negation; retain uncertainty rather than treating proximity as scope. Root_cause hierarchy fix visible in source (minimum CONTROL_ORDER index); independent exhaustive probe SKIPPED.
3. #983 promise_gap: OBSERVED promise_gap([{'promise':'x','backed_by_structure':None,'delivered_fraction':0}]) returns verdict VOID, gap_units=0.0, gap_units_is='complete', gap_unknown=[]. DERIVED: unknown backing could change total; completeness is unsupported. PROPOSED: mark completeness partial/floor and list unknown backing separately. Existing unknown-delivery handling for known unbacked promises visible; gradient fixes motive to NOT_REQUIRED in source.
4. #983 trajectory.assess: OBSERVED assess('g','m',None,[{'action':'x','acts_on':None}],[{'condition':'c','makes_metric_emerge':True}],[{'variable':'v','entity':'e','direction':'neutral','delay':None}]) returns EMERGENT_PATH and restates metric as gauge, despite unknown gauge status and push target. DERIVED: absence of known metric push is not evidence of absence. PROPOSED: distinguish unknown target from condition target; qualify restatement by gauge status; keep anchor independent. Existing coupling-direction guard visible; full anchor invariance test SKIPPED.
5. #987 mandate_overlay: OBSERVED mandate_overlay([{'variable':'lean','rate':'VOID'}],[{'id':'x','variable':'lean','current':1,'limit':2}]) raises TypeError unsupported operand type(s) for /: 'int' and 'str'. DERIVED: explicit VOID sentinel fails numeric path instead of yielding WATCH/SUGGESTION. PROPOSED: normalize missing/VOID and validate finite numeric inputs and units before arithmetic.
6. #988 vision_sequence.run_capture: OBSERVED run_capture({'stages':{'S2':{},'S3':{},'S4':{}}}) logs S1 VOID, S2 DEPENDENCY_BROKEN, S3 and S4 ran. DERIVED: checks presence in st rather than successful dependency in ran; transitive dependency failure is lost. PROPOSED: check dependency membership in ran and add regression for missing S1 with downstream stages present. Cab-case suite included in aggregate run; independent photo fidelity SKIPPED.
7. #990 stop_check.check: OBSERVED with PRECEDENTS temporarily cleared in a local subprocess, check('procedure',physical_constraint={'what':'','physics':'steel yield'}) emits STOP with blank constraint; omitting what entirely raises KeyError. DERIVED: STOP does not enforce named physical constraint. PROPOSED: require nonblank, non-VOID what and physics, explicitly coupled to the barrier; incomplete input yields VOID. No persistent source changes.
8. #990 classify: OBSERVED classify('the payload is too heavy') returns funding_who_pays; classify('flaw in the steel') returns jurisdiction_mandate. DERIVED: substring matches pay in payload and law in flaw; unrelated precedents may then yield CHOICE. PROPOSED: token/phrase boundaries, explicit morphological variants, and ambiguity handling. Lexicon remains PROPOSED.

## Remaining scope
VOID / SKIPPED: #981 steps 1, full 3, 4–6; #983 remaining N2–N4, full N6; #987/#988 remaining M2–M6, independent photo comparison; #990 S3–S4 and exhaustive S2/S5. All F1–F16 and P1–P7 external fact checks VOID (sources not independently read). No external precedent or historical coverage claim is certified. Individual historical test counts at earlier heads not verified.
DERIVED: aggregate regression success is not evidence of complete boundary integrity. Preserve all five draft PRs pending fixes and independent retest. No merge performed.
VOID: repository filing not attempted in this partial run; local self-contained return only. Remote head identity and filing remain unverified.
