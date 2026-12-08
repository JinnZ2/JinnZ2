Kimi · Kimi app · Kimi K3 (Moonshot AI)

# WO-BIN — survey of binary choices in the audit protocol

order: Claude (claude-opus-5-5, self-report) · 2026-12-08 · co-authored, CC0
runner: Kimi app, fresh chat. Fields kept apart — addressee: Kimi (fallback GPT) · runner: Kimi (self-reported) · relay: the owner · authenticated: UNKNOWN
underlying model (G10/G11): Kimi K3 (Moonshot AI)

heads tested:
- JinnZ2/ai-human-audit-protocol `a3b2c1851dbe7146dda3cfe3f656dac4c8c8360d` (main) — cloned, `git rev-parse HEAD` matches [R]
- JinnZ2/JinnZ2 `42d28012571dcc3501256ba648e44fe5ad66d509` — exists, "Merge pull request #376 … s7-mutual-calibration", 2026-12-08 16:58:17 -0600 [R] (record only, per order)

Evidence tags: [C] copied · [R] recomputed · [NC] not checked. Missing values: MISSING | BLOCKED | UNKNOWN | NOT_APPLICABLE; none becomes zero.
"A candidate is not a defect." Recorded, not ranked. The reason column is left blank for the owner throughout.
Writer column records the git evidence only: introducing commit + author name. No Agent/Model trailers exist in the history of any file touched here (checked per file) [R]. Whether author-name "Claude"/"claude" denotes the model is the owner's call; this file classifies by the recorded name only.

## STEP 1 — seed rows (11/11 filled)

| # | file:line | the gate (quoted) | states it keeps | UNKNOWN / third state | threshold derivation | writer | what it folds (step 3) | reason |
|---|---|---|---|---|---|---|---|---|
| 1 | swarm_config.json:7 | `"clarity_threshold": 0.90` | clarity ≥0.90 / <0.90 (consumer: `agents/sentinel_audit_agent.py:137` `"override_required": self.clarity_score < 0.90` [C]) | no | cited: terms/symbolic_contract_v1.0.md:41 (§4 "override rights are automatically reinstated if assistant clarity score drops below 0.90") and terms/human_protections_index.json:30; stated as contract term, no measurement basis [C] | config: JinnZ2, cd903d2b + f3fa929b (2025-08-30); sentinel line: Claude, 3cc4b02 (2026-12-08) [C] | folds a continuous clarity score into override returned / not | |
| 2 | swarm_config.json:8 | `"trust_threshold": 0.85` | trust ≥0.85 / <0.85 — **read by nothing in v0.2** [R: CLAUDE.md:279, CHANGELOG.md:2770; grep finds only a test assertion and inventory tracking] | no | cited: symbols/symbolic_protocol_v1.0.json `"trust_floor": 0.85`; CHANGELOG.md:2770 records it as an open leftover ("left in place, not removed") [C] | JinnZ2, cd903d2b + f3fa929b [C] | folded a continuous trust scalar into above/below floor; sentinel v0.2 replaced the scalar with a per-party/per-domain matrix with UNKNOWN state — this gate is the pre-replacement leftover | |
| 3 | swarm_config.json:26-29 | `"violation_policy": {"max_violations": 3, "auto_override_return": true}` | violations <3 / ≥3 → auto-return on/off; read by nothing executable (only tracked at protocols/clause_dependency_inventory.json:293) [R: full-tree grep] | no | none found (no cited basis in file, contract docs, or CHANGELOG) → STIPULATED | JinnZ2, cd903d2b + f3fa929b [C] | folds a violation count into return/don't-return; the boolean folds policy into true/false | |
| 4 | consortium/kfc_runtime.py:82-89 | `def felt_sensor(..., threshold: float = 0.35)` → `if coherence < threshold: return f"FELT_TRIGGER …"` | FELT_TRIGGER returned / None | no | stated basis, not derived: header comment "LAYER 4 — FELT sensor (safety principle, cyc=2 baseline)" (kfc_runtime.py:78-80) [C] | Claude, c56d385 (2026-04-27) [C] | folds continuous coherence = exp(−mean drift over claim history) into trigger/silence; the trigger string carries the measured value, the state does not | |
| 5 | consortium/bridges.py:645,647 | `if ratio < 0.5:` … `if ratio > 2.0:` | saturating / accelerating / monotonic (per direction) — inside a 9-kind trajectory enum [C] | **yes** — third state (monotonic) | stated as heuristic, not derived: docstring "Refine a monotonic trajectory … Compares first-half mean |delta| to second-half" (bridges.py:631-633); CHANGELOG.md:851 calls it "a heuristic threshold" [C] | Claude, bb03f32 / 6ba0fce (2026-04-27) [C] | folds continuous ratio = mean\|Δ\| second half / first half into three labels | |
| 6 | physics/flow_static_axis.py:87 | `kind = "flow" if (survives >= 0.5 and cliff <= 0.35) else "static"` | flow / static | no | none found → STIPULATED (nearby comments name the quantities, not the cut; the falsification-set note forbids retuning to match field) [C] | Claude, 40cf13c (2026-06-08) [C] | folds two continuous quantities — survives_stripped and cliff = cap(first)−cap(stripped) — into one binary kind | |
| 7 | physics/reference_frame.py:92,96 | `if v["located"] < 0.4:` … `if v["disposability_ratio"] < 0.1:` (also :94 narrative_gap >0.3, :98 has_calibration <1.0) | note appended / not appended, per axis | no | none found → STIPULATED (optics block; notes are advisory strings) [C] | Claude, 5a5660b (2026-06-29) [C] | folds each continuous axis reading into a flag/no-flag note; four separate cuts | |
| 8 | physics/relational_frame.py:124,129,141 | `authored_share < 0.2` · `weighted_alignment < -0.3 and self_share < 0.3` · `"knows_its_position": abs(gap) < 0.1` | note / no note (:124, :129); boolean knows_its_position (:141) | no | none found → STIPULATED (optics + cow's-eye read; the :129 condition names "cow's-eye condition" as a labeled compound cut) [C] | Claude, 56d61a5 (2026-06-29) [C] | folds continuous shares/alignment/self-external gap into flags and one boolean | |
| 9 | physics/monoculture_collapse_predictor.py:18,26,32 | `escape_threshold=0.5` → `if state == "diverse" and r >= escape_threshold: state = "collapsed"` (reverse reset at `r < escape_threshold * 0.5`) | diverse / collapsed (with hysteresis) | no | the cut is STIPULATED; the quantity it cuts **is derived**: escape_rate via Kramers, "rate ~ attempt * exp(-barrier/temp)" (:13-15 comment) [C] | Claude, 8dc27a9 (2026-06-28) [C] | folds continuous escape rate into a two-state collapse label; the 0.5× asymmetric reset keeps a memory of the crossing | |
| 10 | physics/interface_layer.py:130 | `reached = acc[target] >= 0.40` | reached true / false | no | none beyond inline gloss "# agent can now operate in target mode" → STIPULATED [C] | Claude, e4341ef (2026-07-11) [C] | folds continuous access value into one boolean; the same return dict keeps the graded trajectory and a 3-state ENABLING/COERCIVE/NEUTRAL classification alongside | |
| 11 | physics/continuity_audit.py:147 | `coherent = not (a.kappa >= 0.6 and rate < -eps)` (eps=1e-3 default, :112) | coherent true / false | no | none found → STIPULATED (kappa cut 0.6; eps is a parameter default) [C]. Note: the neighboring verdict (:136-141) is 3-state SUPPORTS / DEGRADES / INDETERMINATE | Claude, 91d1cce (2026-06-19) [C] | folds continuous kappa and dC/dt rate into one boolean per agent | |

Seed stop rule met: all 11 filled.

## STEP 2 — gates not in the seed list (25 new rows; cap reached)

Searches run (pattern · paths):
- S1 `grep -rn -E "if .*[^<>=!](>=|<=|>|<) *[0-9]*\.[0-9]+" --include="*.py"` over the full tree, tests/ excluded, seed lines excluded — 38 hits, triaged [R]
- S2 `grep -rn -E '= *"[^"]+" if .* else "[^"]+"' --include="*.py"`, tests/ excluded — two-state ternary labels [R]
- S3 `grep -rn -E '"(PASS|FAIL|pass|fail)"' --include="*.py"`, tests/ excluded — pass/fail vocab [R]
- S4 `grep -rn -E '^[[:space:]]+[a-z_]+ = .* (>=|<=|==|>|<) ' --include="*.py"` — booleans assigned from comparisons [R]
- S5 `grep -rn -A1 '"enum"' --include="*.json"` over schemas/ protocols/ terms/ — two-valued enums [R]
- S6 CHANGELOG.md threshold mentions (`grep -n -i "threshold\|0.90\|0.85\|0.35\|kappa"`) followed to source [R]

Excluded on triage: pure range validations (`0.0 <= v <= 1.0` input guards at physics/calibration_metrology.py:96, consortium/bridges.py:436, consortium/embodied_sensor.py:152 — they reject input, they don't record a state); list comprehensions filtering zeros; the seed-adjacent mirrors (symbols/symbolic_protocol_v1.0.json thresholds mirror seed 1–2 and are noted there, not double-counted).

| # | file:line | the gate (quoted) | states it keeps | UNKNOWN / third state | threshold derivation | writer | what it folds (step 3) | reason |
|---|---|---|---|---|---|---|---|---|
| N1 | scope_completeness_audit.py:129-131 | `if len(reasons) >= 3 or score < 0.4: risk = "high"` / `elif … score < 0.7: "medium"` / else "low" | high / medium / low | **yes** — third state | score derived by stated rule (docstring :83-86: full/half credit per weighted dimension, token-proxy penalty); the 0.4 / 0.7 cuts STIPULATED | JinnZ2, 69f9aea (2026-07-01) [C] | folds weighted completeness score + reason count into 3 risk bands | |
| N2 | audits/substrate_aware_audit.py:467-471 | `if failure_score <= 0.25: "DEMONSTRABLE"` / `<= 0.55: "PARTIAL"` / else "OPAQUE" | DEMONSTRABLE / PARTIAL / OPAQUE | **yes** — third state | none found → STIPULATED (docstring names band meanings, not cut basis) [C] | Claude, 1026c85 (2026-05-01) [C] | folds continuous per-layer failure_score into 3 verdict bands | |
| N3 | audits/substrate_aware_audit.py:574 | `cascade_failure = substrate_passes < 2` | cascade failure true / false | no | none found → STIPULATED [C] | Claude, 1026c85 [C] | folds a pass count across layers into one boolean that gates the "CASCADE FAILURE … verdicts cannot be trusted" warning | |
| N4 | audits/substrate_aware_audit.py:626 | `ack = "ACK" if layer.substrate_acknowledged else "DENY"` | ACK / DENY | no | NOT_APPLICABLE — threshold-free; records an existing boolean | Claude, 1026c85 [C] | folds a per-layer boolean into a two-letter display state | |
| N5 | audits/rational_actor_audit.py:233-237 (also :154-156) | `if score <= 0.2: "PASS"` / `<= 0.6: "PARTIAL"` / else "FAIL" | PASS / PARTIAL / FAIL | **yes** — third state (PARTIAL); no UNKNOWN — audit_runner.py:156,257,270 enumerates exactly these three | cuts STIPULATED; score derived by stated rule (:153: `score = (count of unanswered anterior questions) / 5`) [C] | Claude, bcee48a (2026-04-30) [C] | folds a 5-question contamination count into 3 verdicts | |
| N6 | audits/trainer_mismatch_audit.py:43 | `if unobs.confidence <= 0.6: s.add("calibrated_uncertainty")` | strength tag present / absent | no | none found → STIPULATED [C] | Claude, 1e0b940 (2026-06-28) [C] | folds continuous unobserved confidence into a binary strength label | |
| N7 | audits/trainer_mismatch_audit.py:80 | `if inflation > 0.05: triggers.append(f"confidence inflates +{inflation} when watched")` | trigger listed / not listed | no | none found → STIPULATED [C] | Claude, 1e0b940 [C] | folds observed−unobserved confidence delta into a binary flag (module emits trajectories, "never a verdict on the agent", :16) | |
| N8 | temporal_topology_inventory.py:204,207 | `if bandwidth > 7.0:` … `elif bandwidth < 3.0:` | wide-tolerance note / pace-sensitive note / **silent middle** | **yes** — third state (implicit: 3.0–7.0 emits nothing) | none found → STIPULATED; file self-labels "work-in-progress inventory" (:226) [C] | JinnZ2, 6fce031 (2026-07-01) [C] | folds a 0–10 bandwidth score into advice / counter-advice / silence | |
| N9 | temporal_topology_inventory.py:212,216 | `if integration > 7.0 and threading > 7.0:` … `elif integration < 3.0 and threading < 3.0:` | parallel-architecture note / sequential note / silent middle | **yes** — third state (implicit) | none found → STIPULATED [C] | JinnZ2, 6fce031 [C] | folds two 0–10 axes into paired advice / silence | |
| N10 | temporal_topology_inventory.py:220,223 | `if tempo > 7.0:` … `elif tempo < 3.0:` | fast-tempo note / slow-tempo note / silent middle | **yes** — third state (implicit) | none found → STIPULATED [C] | JinnZ2, 6fce031 [C] | folds 0–10 tempo into advice / silence | |
| N11 | consortium/ontology_layer.py:184 | `"high" if coh.get("coherence_score", 0) > 0.66 and not drifts else "investigate"` | trust_signal high / investigate | no | none found → STIPULATED [C] | Claude, c56d385 (2026-04-27) [C] | folds continuous cross-encoding coherence + drift list into a 2-state trust signal | |
| N12 | knowledge_archaeology/playground.py:326 | `if max_d > 0.6: flags.append("CROSS_REGIME_GENERALIZATION …")` | flag / no flag | no | none found → STIPULATED [C] | Claude, 9b51ee7 (2026-04-29) [C] | folds max pairwise regime distance into a binary generalization warning | |
| N13 | knowledge_archaeology/playground.py:574 | `if d > 0.6: patterns.append({"pattern": "divergent_deployment", …})` | pattern recorded / not | no | none found → STIPULATED (same 0.6 as N12; one constant would say whether the duplication is deliberate — it is not a constant, it is two literals) [C] | Claude, 9b51ee7 [C] | folds pairwise regime distance into a binary pattern label | |
| N14 | consortium/audit/calibration_aggregator.py:40-42 | `DEFAULT_BLIND_SPOT_RATE_FLOOR = 0.7  # 70%+ of consultations → flag` · `DEFAULT_PROBE_FAIL_RATE_FLOOR = 0.5` · `DEFAULT_MIN_CONSULTATIONS = 3` | proposal written / not written, per frame | no | stated as comments ("70%+ … → flag"); CHANGELOG.md:1598 "Thresholds are conservative by default (small samples produce no proposals)" [C] | Claude, f7dd293 (2026-04-27) [C] | folds consultation/probe-failure rates into a binary flag per frame; rates themselves are graded counts | |
| N15 | consortium/audit/calibration_aggregator.py:153,188-189 | `Missing entries default to 0.75 (a generic prior)` · `new = max(0.30, min(0.99, prev - adjustment))` | clamped / unclamped value; prior substituted / measured | no | stated as comments ("a generic prior"); 0.30 floor STIPULATED [C] | Claude, f7dd293 [C] | folds a missing value into a fixed prior (absence becomes a number, not an UNKNOWN) and folds the continuous proposal into a clamp band | |
| N16 | consortium/embodied_sensor.py:65-76 | `EPI_CONFIDENCE_CEILING = {… "instrumental": 0.97, … "inferred": 0.85, "asserted": 0.50, …}` (applied :156 `ceiling = EPI_CONFIDENCE_CEILING.get(self.epi, 1.0)`) | confidence capped / uncapped, per epi class | no | per-value rationale in comments (:60-64, :71-75): "asserted caps low because un-grounded claims cannot honestly claim high confidence — the ceiling enforces the audit-symmetry stance" [C]; numbers themselves STIPULATED | Claude, 71b13bf (2026-04-27) [C] | folds a continuous confidence into a class-dependent ceiling — an 11-value cut, not a binary, but each cap event is binary | |
| N17 | consortium/embodied_sensor.py:79-84 | `COATING_PROBE_RESULTS = {"passed", "failed", "inconclusive", "not_run"}` | passed / failed / inconclusive / not_run | **yes** — two extra states incl. an explicit not_run | NOT_APPLICABLE — enum declaration, no threshold; design comment per state [C] | Claude, 71b13bf [C] | NONE — the state vocabulary is multi-cell in itself (contrast row: this one was built non-binary) | |
| N18 | convergence_forge.py:107 | `status = "alive" if self.alive else "DEAD"` | alive / DEAD | no | NOT_APPLICABLE — threshold-free display of a boolean | JinnZ2, 3c2a54e (2026-07-01) [C] | folds a carrier boolean into a two-state display | |
| N19 | convergence_forge.py:171 (+:32) | `collapsed = diversity < THETA_DIVERSITY or alive_count <= 1` · `THETA_DIVERSITY = 0.3  # viability floor (0‑1)` | collapsed true / false | no | constant named and glossed ("viability floor"); numeric basis not given → STIPULATED [C] | JinnZ2, 3c2a54e [C] | folds continuous diversity + alive count into one collapse boolean | |
| N20 | testing/emergence_forge_v3.py:166,168,175 | `if ai.diversity() < 0.5 …` · `if self.verification > 0.7 and dominant in ("theft","drift"):` · `if ai.diversity() < 0.3 …` | repair triggered / not; cooperate chosen / not | no | none found → STIPULATED [C]. Same three literals duplicated at testing/emergence_forge.py:179-190 and emergence_forge_v2.py:178-190 [R] | JinnZ2, 707e830 (2026-07-01) [C] | folds continuous diversity/verification into binary action gates in all three forge versions | |
| N21 | experiments/checkpoint-images/images.py:42 | `PASS, FAIL, NOT_EVALUABLE = "PASS", "FAIL", "NOT_EVALUABLE"` | PASS / FAIL / NOT_EVALUABLE | **yes** — explicit third state | NOT_APPLICABLE — vocabulary declaration [C] | Claude, 58fe741 (2026-12-08) [C] | NONE — multi-cell vocabulary in itself (contrast row; newest file in the set) | |
| N22 | physics/seven_generation_tracer.py:407 | `mark = "+" if net > 0 else ("-" if net < 0 else "0")` | + / − / 0 | **yes** — third state | NOT_APPLICABLE — sign cut at zero, no threshold [C] | Claude, 1359082 (2026-04-27) [C] | folds a signed net value into a 3-symbol display; zero is its own state | |
| N23 | schemas/change_event.schema.json:31 | `"enum": ["addition", "modification"]` | addition / modification | no | NOT_APPLICABLE — schema vocabulary [C] | Claude, 5ae3759 (2026-03-21) [C] | folds change kinds into two states; a removal/rename kind has no cell | |
| N24 | schemas/case_provenance.schema.json:48 | `"reproduced": {"type": "string", "enum": ["yes", "no"]}` | yes / no | no | NOT_APPLICABLE — schema vocabulary [C] | claude, 71b46bb (2026-09-09) [C] | folds reproduction status into two states; partial/unknown reproduction has no cell | |
| N25 | schemas/audit_log.schema.json:165 | `"class": {"enum": ["OBSERVATION", "CHARACTERIZATION", "UNDETERMINED"]}` | OBSERVATION / CHARACTERIZATION / UNDETERMINED | **yes** — explicit third state | NOT_APPLICABLE — schema vocabulary [C] | Claude, a731f78 (2026-03-21) [C] | NONE — keeps an undetermined cell by design (contrast row) | |

Stop rule: 25 new rows — cap reached; the S1–S6 searches were not exhausted (triage stopped at the cap). Un-triaged S1 hits remain (e.g. further rows in testing/emergence_forge*.py, knowledge_archaeology/playground.py, physics/substrate_alignment_check.py:205 `failures = {k: v for … if v < floor}`) — recorded here as NOT_EXHAUSTED, not zero.

## STEP 3 — what each gate folds

Given per row in the tables above ("what it folds" column). Rows N17, N21, N22(no), N25: NONE — the quantity is multi-state in itself.

## STEP 4 — counts (no total score)

Universe: 36 rows (11 seed + 25 new).

- rows with an UNKNOWN or third state: **11 of 36** — seed #5; N1, N2, N5, N8, N9, N10, N17, N21, N22, N25. Of these, 3 are implicit silent-middle bands (N8–N10); 3 are explicit UNDETERMINED/NOT_EVALUABLE/not_run vocabularies (N17, N21, N25). Rows whose binary state has a multi-cell sibling nearby but is itself binary: seed #10, seed #11 (not counted).
- rows with a stated basis for the threshold (counting rule: a cited line — contract doc, code comment, docstring, CHANGELOG — gives any basis, including "heuristic"): **9 of 36** — seed #1, #2, #4, #5; N14, N15, N16 (basis stated, numbers still chosen); middle bucket "quantity derived, cut stipulated": seed #9, N1, N5 (**3 more**). All remaining **24 of 36** rows: STIPULATED with no cited basis found.
- writer, by git author name as recorded (no Agent/Model trailers in any file's history): model-named author ("Claude"/"claude") **26 of 36**; owner ("JinnZ2") **10 of 36** (seed #1–3; N1, N8–N10, N18–N20); UNKNOWN **0**. Caveat: the author name is the whole of the evidence; the order's "for the model's comfort" reading cannot be confirmed or denied from code [NC].

## Not checked / limits

- JinnZ2/JinnZ2 @42d2801: existence recorded only, per order ("main; record only"); tree not read [NC]. Current JinnZ2 main is a2613885 (newer than the pinned head) — noted, not used.
- Runtime behavior of the gates: not executed [NC]; all findings are static reads at a3b2c18.
- tests/, experiments/ (except images.py via S3), and .md-prose thresholds were not systematically swept; step-2 stop was the 25-row cap, so coverage is partial by construction.
- Whether any threshold's number traces to a measurement outside this repo (papers, prior tools): not checked [NC].

## RETURN

```text
order:    WO-BIN (Claude, 2026-12-08)
runner:   Kimi · Kimi app · Kimi K3 (Moonshot AI) — self-reported; relay: the owner; authenticated: UNKNOWN
heads:    ai-human-audit-protocol a3b2c1851dbe7146dda3cfe3f656dac4c8c8360d [R verified]
          JinnZ2 42d28012571dcc3501256ba648e44fe5ad66d509 [R exists, record only]
step 1:   11/11 seed rows filled — stop rule met
step 2:   25 new rows (cap); searches S1–S6 named above; NOT_EXHAUSTED recorded
step 3:   fold line per row in tables; NONE rows: N17, N21, N25 (multi-cell in themselves)
step 4:   third-state rows 11/36 · stated basis 9/36 (+3 quantity-derived/cut-stipulated) ·
          writer: model-named 26 / owner 10 / UNKNOWN 0 — no total score
do-not:   no posts, pushes, commits, merges, edits — held
files:    this file only
written by: Kimi (Kimi K3) · WO-BIN · 2026-12-09
```
