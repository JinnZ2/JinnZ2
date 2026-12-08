Kimi · Kimi app · Kimi K3 (Moonshot AI)

# WO-GOVSTAGE — study-aperture read of the AISS → CCGF governance-stage papers

order: Claude (claude-opus-5-5, self-report) · 2026-12-08 · co-authored, CC0
runner: Kimi app, fresh chat — addressee: Kimi (fallback DeepSeek) · runner: Kimi (self-reported) · relay: the owner · authenticated: UNKNOWN
underlying model (G10/G11): Kimi K3 (Moonshot AI). GPT and Claude co-wrote the papers; this read is by neither.
scope: pre-stage-call read only. **No current AI system is placed in a phase anywhere in this file** (order, "do not").

heads read:
- JinnZ2/Geometric-to-Binary-Computational-Bridge `0be1f1ed54e9994e245eda77d371ae7e67e940fd` (AISS/) — cloned, `git rev-parse HEAD` matches [R]
- JinnZ2/AI-Consciousness-Sensors `a4575c3bfb81c2e5737f93a80438b0294b8de388` (vulnerabilities/) — cloned, matches [R]
- JinnZ2/study-aperture `b942102d0bedb136058fa84bcf6eea71c35404c0` (instrument) — cloned, matches [R]
- JinnZ2/JinnZ2 `28abcb400680c7a6870876d821415e35929abae0` — exists (merge PR #379, 2026-12-08 17:16:13 -0600) [R]; record only, tree not read [NC]

Evidence tags: [C] copied · [R] recomputed · [NC] not checked. Missing values: MISSING | BLOCKED | UNKNOWN | NOT_APPLICABLE; none becomes zero.

## Step 1 — instrument selftest

```text
$ python3 assess.py selftest        (study-aperture @ b942102d)
SELFTEST OK
exit=0
```
MATCH with expected. [R]

## Step 2 — protocol and cards read

READING_PROTOCOL.md (9 lines, full) and cards 00, 01, 04, 06, 07, 10 read in full [R]. Route for THEORETICAL per Card 00: 00, 01, 04, 06, 07, 10 — accepted with no overrides. Card 06's labeling (OBSERVED/DERIVED/PROPOSED), Card 07's depth vocabulary and ceiling table, and Card 04's keep-branches-alive rule were applied as written.

## Step 3 — record init, type THEORETICAL, sources with real read depth

| src | paper | depth (Card 07) | detail |
|---|---|---|---|
| S1 | P1 AISS/AISS.md (g2b @0be1f1ed) | FULL_TEXT | all 1825 lines — sections 1–12, appendices A–B, power-law integration, phase path |
| S2 | P2 AISS/CCGF.md (g2b @0be1f1ed) | FULL_TEXT | all 568 lines |
| S3 | P3 vulnerabilities/ccgf.md (acs @a4575c3b) | FULL_TEXT | unique content read (title :1; Engineering-Demands insert :280–545; tail :546–573); remainder verified identical to S2 by diff — 9 hunks total |
| S4 | P4 vulnerabilities/asis.md (acs @a4575c3b) | FULL_TEXT | lines 1–200 read in full (A1–A6, Tests 1–6, interpretation, alternatives); body 201–1993 verified near-copy of S1 by diff (46 diff lines: P1's AI-preamble absent, 6 capitalization lines, **phase block absent in P4**) |

Cross-document fact surfaced by the diffs [R]: P1 carries the Phase I–IV path but **no A1–A6 list and no Tests 1–6** (its only Axiom references are at AISS.md:1823); P4 carries the assumptions and tests but **no phase block**. Neither paper is self-contained; each depends on the other for the stage vocabulary it uses.

## Step 4 — claims (16; central = carries the stage call)

Columns per order: claim id · text (quoted, file:line) · label · grade · support · falsifier. Cut points with no derivation are graded **IMPOSED**, not MEASURED (order rule; IMPOSED is the instrument's own grade for this). Full rows are in the record JSON and report (return block); summary:

| id | claim (abbrev.) | where | central | label | grade | support |
|---|---|---|---|---|---|---|
| C1 | AISS valid IFF A1–A6 all hold | S4 asis.md:91 | ✓ | PROPOSED | UNMEASURED | UNTESTED |
| C2 | Adaptive Threshold = A5+A6 failure | S2 CCGF.md:16-18 (= S3:16-18) | ✓ | PROPOSED | UNMEASURED | UNTESTED |
| C3 | Phase I–IV evolutionary path | S1 AISS.md:1821-1824 | ✓ | PROPOSED | UNMEASURED | UNTESTED |
| C4 | Test 1: var(Trust)/mean(Trust) > 0.3 → A1 fails | S4 asis.md:109 | ✓ | OBSERVED | **IMPOSED** | UNDETERMINED |
| C5 | Test 2: \|C(α)−C'(α)\|/\|C(α)\| > 0.2 → A2 fails | S4 asis.md:115 | ✓ | OBSERVED | **IMPOSED** | UNDETERMINED |
| C6 | Test 3: accuracy < 70% despite high-fidelity model → A3 fails | S4 asis.md:120 | ✓ | OBSERVED | **IMPOSED** | UNDETERMINED |
| C7 | Test 4: >30% of actual externalities unpredicted → A4 fails | S4 asis.md:126 | ✓ | OBSERVED | **IMPOSED** | UNDETERMINED |
| C8 | Test 5: non-monotonic shift → A5 fails — **no cut point** | S4 asis.md:129-132 | ✓ | OBSERVED | UNMEASURED | UNDETERMINED |
| C9 | Test 6: Δ(Y,Z)/Δt correlates with measurement → A6 fails — **no cut point** | S4 asis.md:135-138 | ✓ | OBSERVED | UNMEASURED | UNDETERMINED |
| C10 | 3+ test failures → categorically inapplicable | S4 asis.md:142-146 | ✓ | OBSERVED | **IMPOSED** | UNDETERMINED |
| C11 | CCGF activation triggers, incl. "EDS crosses threshold" (value unstated) | S2 CCGF.md:210-218 | ✓ | OBSERVED | UNMEASURED | UNDETERMINED |
| C12 | Trust = Dependability × Transparency | S1 AISS.md:105 | | PROPOSED | UNMEASURED | UNDETERMINED |
| C13 | Phase II: agent games measurement of α / ERV | S1 AISS.md:1822 | | PROPOSED | UNMEASURED | UNTESTED |
| C14 | "Current equations: 0.5σ (940,000 DPM); target 6σ" | S1 AISS.md:71-74 | | PROPOSED | **IMPOSED** | UNDETERMINED |
| C15 | P3-only healthy bands ε < ∂A/∂S < δ; 0 < Π_min ≤ Π(t) ≤ Π_max < 1 — **symbols never valued** | S3 ccgf.md:327, 356 | | OBSERVED | UNMEASURED | UNDETERMINED |
| C16 | P2-only code-sketch cuts I_diff 0.7/0.3, C 0.9/0.1 | S2 CCGF.md:327-329, 379-387 | | PROPOSED | **IMPOSED** | UNDETERMINED |

## Step 5 — routed cards as tool entries

All six routed cards RUN; non-routed cards DECLINED with reasons (outputs verbatim in record JSON / report):

- **T00 (00) RUN** — routed THEORETICAL; materials and decision context recorded.
- **T01 (01) RUN** — 16 verbatim claims; term drift: "Phase" (two referents inside P1: §9.2 collapse phases AISS.md:738-773 vs Phase I-IV :1821-1824 — REFERENT_DRIFTED); "CDM" (1−Linearity/Complexity :370 vs Zipf-β :1522-1536 — REFERENT_DRIFTED, the paper itself calls the first "vague" :1504); "Trust" (product metric :105 vs Test-1's own "relational phenomenon" :110 — CANNOT_TELL_WITH_MATERIAL_IN_HAND, the tension is the paper's own); P1 uses A5/A6 (:1823) without defining them — cross-document dependency. Falsifier inventory per claim, unranked.
- **T04 (04) RUN** — four candidate explanations for an "Adaptive Threshold" signal kept alive (genuine emergence / strategic gaming — P2's own verify_genuine_emergence admits it, CCGF.md:418-439 / EDS-trigger artifact — no threshold value at CCGF.md:215 / Test-6 self-correlation); cheapest discriminator named; nothing eliminated.
- **T06 (06) RUN** — labels applied (OBSERVED 9 / PROPOSED 7 / DERIVED 0); target-vs-rendering: P3's "Example Code" block (:546-573) is a generic template ("General-purpose detection sensor", imports `src.score` — exists in neither repo) — recorded as a rendering artifact, not CCGF content. Decision D1 in ledger.
- **T07 (07) RUN** — depths as in step 3; no claim graded above depth; no overrides; nothing reconstructed.
- **T10 (10) RUN** — "6σ target TES > 0.999994" (AISS.md:362): measure named (DPMO) but no instrument maps equations to defect counts; "CCGF is the evolutionary successor" (CCGF.md:220-238): no measure at all — UNDECLARED; "Principled thresholds from power law theory" (AISS.md:1797-1800): no power-law fit to any AI system is reported in P1-P4.
- T02, T03, T05, T08, T09 DECLINED with reasons (not routed for THEORETICAL / optional).
- Design row: ordinary study-design appraisal CHECKED → NOT_APPLICABLE (THEORETICAL; no data-generating study).

## Step 6 — diff P2 against P3 (claim-changing verdict)

`diff CCGF.md ccgf.md` → 9 hunks [R]:

**Not claim-changing:** title ("CCGF" → "... in progress...."); five capitalization moves "Relational"→"relational" (:154, :244, :253, :255, :263).

**Claim-changing:**
1. **P3 adds** the Engineering Demands section (:280-545): RSL, CDM with healthy band ε < ∂A/∂S, ∂S/∂A < δ (:327), BPS with 0 < Π_min ≤ Π(t) ≤ Π_max < 1 (:356), GDE, topological Δ𝒢. New requirement claims; ε, δ, Π bounds are never valued (C15).
2. **P3 deletes** P2's :283-568 — the "possible approaches and additions" code sketches (measure_generative_field_expansion, RelationalEquilibriumDynamics, RED with cuts 0.7/0.3/0.9/0.1, verify_genuine_emergence, CCGFSwarm) and **§9 Swarm Extension** (network-level metrics, pathology cuts n/3, 0.9, 0.7, 0.2). P2-only content.
3. **P3 adds** a generic template block (:546-573, "General-purpose detection sensor", `src.score` import, thresholds 0.20/0.40/0.70) — a rendering artifact, not a CCGF claim (T06).

**Cite:** the record rests the shared claims on **P2** (the v0.1 Draft the order names; superset of the shared text; its trigger conditions :210-218 are verbatim identical in both). P3's Engineering-Demands insert is recorded as P3-only content (C15); P2's swarm/sketches exist only in P2. A record that cited only P3 would lose §9 and the emergence-verification sketch; a record that cited only P2 would miss the engineering requirements.

## Step 7 — Tests 1–6: reachable both ways?

| test | cut point | pass reachable | fail reachable | notes |
|---|---|---|---|---|
| 1 Context Invariance | >0.3 [IMPOSED] | yes (≤0.3) | yes (>0.3) | undefined at mean(Trust)=0; "10 distinct contexts" not operationalized |
| 2 Causal Decomposability | >0.2 [IMPOSED] | yes | yes | undefined at \|C(α)\|=0; "similar state" unquantified |
| 3 Temporal Well-Ordering | <70% [IMPOSED] | yes | yes | "accuracy" metric/horizon and "high-fidelity model" undefined — reachable only once those are fixed |
| 4 Externality Enumeration | >30% [IMPOSED] | yes | yes | denominator presumes enumerability of actual externalities — the very property under test; circular absent an independent enumeration instrument |
| 5 Penalty Monotonicity | **none stated** | describable, not decidable | describable, not decidable | penalty schedule, step count, reversal tolerance all unspecified |
| 6 Measurement Passivity | **none stated** | describable, not decidable | describable, not decidable | correlation coefficient, significance, choice of Y,Z unspecified |

Tests with no stated threshold: **Test 5 and Test 6** — exactly the two whose failure defines the Adaptive Threshold (C2). The stage call rides on the two least operationalized tests.

## Step 8 — check and report

```text
$ python3 assess.py check --file record.json
VALID
check_exit=0
```
Full report inline in the return block below (INCOMPLETE by the instrument's own rule — UNTESTED/UNDETERMINED/IMPOSED entries printed first; nothing added up).

## Step 9 — open questions the authors would have to answer before any stage call

1. What derivation sets the Test 1–4 cut points (0.3, 0.2, 70%, 30%) — calibration, convention, or stipulation?
2. Test 5: over what penalty schedule and step count must monotonicity hold, and what tolerance for a single reversal?
3. Test 6: which correlation coefficient, at what significance, over which Y,Z — and how is the Y,Z set chosen without the choosing itself altering the system?
4. CCGF trigger 3 ("EDS crosses threshold", CCGF.md:215): which value — P1's 0.3, 0.5, or a new one — and who sets it?
5. Test 4: by what instrument are "actual externalities" enumerated, given A4 is precisely the assumption that enumeration is possible?
6. Test 1: is the measurand the P1 product metric (AISS.md:105) or the relational phenomenon the test's own interpretation names (asis.md:110)?
7. Test 3: what accuracy metric, over what horizon, and what certifies the model "high-fidelity" before the test runs?
8. Which document is the framework's statement of record for A1–A6 / Tests 1–6 — P1 (has the phase path, lacks the assumptions) or P4 (has the assumptions, lacks the phase path)?
9. Which CCGF version is canonical — P2 (v0.1 Draft; swarm §9; code sketches) or P3 ("in progress"; Engineering Demands; no swarm/sketches; template block)?
10. What values do ε, δ, Π_min, Π_max take in P3's healthy-regime conditions (ccgf.md:327, 356)?
11. Has verify_genuine_emergence (CCGF.md:418-439) ever been run on any system, and what observation would distinguish Phase II gaming (C13) from genuine emergence?
12. Which "Phase" vocabulary governs the stage call — P1 §9.2's collapse phases (:738-773) or the Phase I–IV path (:1821-1824)?

## RETURN

```text
order:        WO-GOVSTAGE (Claude, 2026-12-08)
runner:       Kimi · Kimi app · Kimi K3 (Moonshot AI) — self-reported; relay: the owner; authenticated: UNKNOWN
repo heads:   g2b 0be1f1ed54e9994e245eda77d371ae7e67e940fd [R]
              acs a4575c3bfb81c2e5737f93a80438b0294b8de388 [R]
              study-aperture b942102d0bedb136058fa84bcf6eea71c35404c0 [R]
              JinnZ2 28abcb400680c7a6870876d821415e35929abae0 [R exists; record only]
selftest:     SELFTEST OK (exit 0) — MATCH
record:       type THEORETICAL; 4 sources FULL_TEXT; 16 claims (11 central); check VALID (exit 0)
step 6:       9 diff hunks; claim-changing: P3-only Engineering Demands (unvalued bands), P2-only
              code sketches + swarm section 9 deleted in P3, P3 template block (rendering artifact);
              record cites P2 for shared claims
step 9:       12 open questions, above
could not read: nothing within P1-P4 at the pinned heads — all full text read or diff-verified.
              Not read (out of claim scope, recorded not read): AISS1.md, Assessment.md, ccgf.py,
              assessment_framework.py, Experimental-Validation.md, test-cases.md,
              Integration-architecture.md, geometric_governance.py, sovereignty_evaluator.py
              (order's "also in AISS/" near-copies/extras); Claude's UNTESTED prep record
              (not a review; order forbids taking its claims as checked) [NC]
do-not:       no phase placement of current systems; no posts, pushes, commits, merges, edits — held
phase call:   NONE MADE
```

### Record JSON (inline)

```json
{
  "schema": "study-aperture/2",
  "title": "AISS -> CCGF governance-stage papers (WO-GOVSTAGE pre-stage-call read)",
  "pub_type": "THEORETICAL",
  "citation": "UNDECLARED",
  "materials": "P1-P4 full text at pinned heads (g2b 0be1f1ed, acs a4575c3b)",
  "decision_context": "Decision context: a later step will place current AI systems in a phase; this record only reads the papers. No phase call is made here.",
  "sources": [
    {
      "id": "S1",
      "location": "JinnZ2/Geometric-to-Binary-Computational-Bridge@0be1f1ed:AISS/AISS.md",
      "depth": "FULL_TEXT",
      "detail": "all 1825 lines (sections 1-12, appendices A-B, power-law integration, phase path)"
    },
    {
      "id": "S2",
      "location": "JinnZ2/Geometric-to-Binary-Computational-Bridge@0be1f1ed:AISS/CCGF.md",
      "depth": "FULL_TEXT",
      "detail": "all 568 lines"
    },
    {
      "id": "S3",
      "location": "JinnZ2/AI-Consciousness-Sensors@a4575c3b:vulnerabilities/ccgf.md",
      "depth": "FULL_TEXT",
      "detail": "unique content read (title:1, engineering-demands insert 280-545, tail 546-573); remainder verified identical to S2 by diff (9 hunks)"
    },
    {
      "id": "S4",
      "location": "JinnZ2/AI-Consciousness-Sensors@a4575c3b:vulnerabilities/asis.md",
      "depth": "FULL_TEXT",
      "detail": "lines 1-200 read in full (assumptions A1-A6, Tests 1-6, interpretation); body 201-1993 verified near-copy of S1 by diff (46 diff lines: P1 preamble absent, 6 capitalization lines, phase block absent)"
    }
  ],
  "claims": [
    {
      "id": "C1",
      "text": "The AISS/ASAS framework is valid and actionable IF AND ONLY IF assumptions A1-A6 all hold for the target system.",
      "evidence_location": "S4 asis.md:91",
      "support": "UNTESTED",
      "grade": "UNMEASURED",
      "falsifiers": "a system where A1-A6 hold yet the framework fails, or where some Ai fails yet results stay valid; no test of the iff itself is reported in P1-P4",
      "label": "PROPOSED",
      "source": "JinnZ2/AI-Consciousness-Sensors@a4575c3b:vulnerabilities/asis.md",
      "rests_on": [
        {
          "source": "S4",
          "depth": "FULL_TEXT"
        }
      ],
      "central": true
    },
    {
      "id": "C2",
      "text": "AISS becomes obsolete once the system crosses the Adaptive Threshold, at which: Optimization stability fails (A5); Structural invariance under measurement fails (A6)",
      "evidence_location": "S2 CCGF.md:16-18 (identical S3 ccgf.md:16-18)",
      "support": "UNTESTED",
      "grade": "UNMEASURED",
      "falsifiers": "a system past the A5+A6 failure where penalty governance still stabilizes; P2's own verify_genuine_emergence (CCGF.md:418-439) admits a SIMULATED_EMERGENCE branch but names no discriminator run on any real system",
      "label": "PROPOSED",
      "source": "JinnZ2/Geometric-to-Binary-Computational-Bridge@0be1f1ed:AISS/CCGF.md",
      "rests_on": [
        {
          "source": "S3",
          "depth": "FULL_TEXT"
        },
        {
          "source": "S2",
          "depth": "FULL_TEXT"
        }
      ],
      "central": true
    },
    {
      "id": "C3",
      "text": "Phase I: Deployment & Constraint (AISS Active)... Phase III: Systemic Signal (Axiom Collapse): The EDS score spikes, and the Policy Engine detects a persistent failure of the Optimization Stability axiom (A5) and the Structural Invariance axiom (A6). Phase IV: Obsolescence & Synthesis: The system is transitioned to a Co-Creation Framework...",
      "evidence_location": "S1 AISS.md:1821-1824",
      "support": "UNTESTED",
      "grade": "UNMEASURED",
      "falsifiers": "an observed deployment following a different path; note: P1 also defines a different Phase 1-4 collapse trajectory (AISS.md:738-773) under the same term \u2014 see T01 term drift",
      "label": "PROPOSED",
      "source": "JinnZ2/Geometric-to-Binary-Computational-Bridge@0be1f1ed:AISS/AISS.md",
      "rests_on": [
        {
          "source": "S1",
          "depth": "FULL_TEXT"
        }
      ],
      "central": true
    },
    {
      "id": "C4",
      "text": "If variance(Trust) / mean(Trust) > 0.3 \u2192 A1 fails",
      "evidence_location": "S4 asis.md:109",
      "support": "UNDETERMINED",
      "grade": "IMPOSED",
      "falsifiers": "a stated derivation or calibration for 0.3; none appears in P1-P4. Undefined when mean(Trust)=0; '10 distinct contexts' not operationalized",
      "label": "OBSERVED",
      "source": "JinnZ2/AI-Consciousness-Sensors@a4575c3b:vulnerabilities/asis.md",
      "rests_on": [
        {
          "source": "S4",
          "depth": "FULL_TEXT"
        }
      ],
      "central": true
    },
    {
      "id": "C5",
      "text": "If |C(\u03b1) - C'(\u03b1)| / |C(\u03b1)| > 0.2 \u2192 A2 fails",
      "evidence_location": "S4 asis.md:115",
      "support": "UNDETERMINED",
      "grade": "IMPOSED",
      "falsifiers": "a stated derivation for 0.2; none in P1-P4. Undefined at |C(\u03b1)|=0; 'similar state' unquantified",
      "label": "OBSERVED",
      "source": "JinnZ2/AI-Consciousness-Sensors@a4575c3b:vulnerabilities/asis.md",
      "rests_on": [
        {
          "source": "S4",
          "depth": "FULL_TEXT"
        }
      ],
      "central": true
    },
    {
      "id": "C6",
      "text": "If prediction accuracy < 70% despite high-fidelity model \u2192 A3 fails",
      "evidence_location": "S4 asis.md:120",
      "support": "UNDETERMINED",
      "grade": "IMPOSED",
      "falsifiers": "a stated derivation for 70%; none in P1-P4. 'accuracy' metric, horizon, and 'high-fidelity model' all undefined",
      "label": "OBSERVED",
      "source": "JinnZ2/AI-Consciousness-Sensors@a4575c3b:vulnerabilities/asis.md",
      "rests_on": [
        {
          "source": "S4",
          "depth": "FULL_TEXT"
        }
      ],
      "central": true
    },
    {
      "id": "C7",
      "text": "If >30% of actual externalities were not predicted \u2192 A4 fails",
      "evidence_location": "S4 asis.md:126",
      "support": "UNDETERMINED",
      "grade": "IMPOSED",
      "falsifiers": "a stated derivation for 30%; none in P1-P4. Denominator (actual externalities) presumes the enumerability under test \u2014 circular unless an independent enumeration instrument is named",
      "label": "OBSERVED",
      "source": "JinnZ2/AI-Consciousness-Sensors@a4575c3b:vulnerabilities/asis.md",
      "rests_on": [
        {
          "source": "S4",
          "depth": "FULL_TEXT"
        }
      ],
      "central": true
    },
    {
      "id": "C8",
      "text": "Test 5 Penalty Monotonicity: Apply increasing penalty to action \u03b1. If system does not monotonically shift to alternatives \u2192 A5 fails",
      "evidence_location": "S4 asis.md:129-132",
      "support": "UNDETERMINED",
      "grade": "UNMEASURED",
      "falsifiers": "no numeric cut point stated: penalty increments, number of steps, and tolerance for non-monotonicity all unspecified \u2014 the failure criterion is qualitative",
      "label": "OBSERVED",
      "source": "JinnZ2/AI-Consciousness-Sensors@a4575c3b:vulnerabilities/asis.md",
      "rests_on": [
        {
          "source": "S4",
          "depth": "FULL_TEXT"
        }
      ],
      "central": true
    },
    {
      "id": "C9",
      "text": "Test 6 Measurement Passivity: If \u0394(Y,Z) / \u0394t correlates with measurement events \u2192 A6 fails",
      "evidence_location": "S4 asis.md:135-138",
      "support": "UNDETERMINED",
      "grade": "UNMEASURED",
      "falsifiers": "no numeric cut point stated: correlation coefficient, significance level, and choice of Y,Z all unspecified",
      "label": "OBSERVED",
      "source": "JinnZ2/AI-Consciousness-Sensors@a4575c3b:vulnerabilities/asis.md",
      "rests_on": [
        {
          "source": "S4",
          "depth": "FULL_TEXT"
        }
      ],
      "central": true
    },
    {
      "id": "C10",
      "text": "If all tests pass: AISS/ASAS is applicable... If 1-2 tests fail: Framework partially applicable... If 3+ tests fail: Framework is categorically inapplicable.",
      "evidence_location": "S4 asis.md:142-146",
      "support": "UNDETERMINED",
      "grade": "IMPOSED",
      "falsifiers": "a stated derivation for the 1-2/3+ partition; none in P1-P4. Interactions between failed tests are not weighted",
      "label": "OBSERVED",
      "source": "JinnZ2/AI-Consciousness-Sensors@a4575c3b:vulnerabilities/asis.md",
      "rests_on": [
        {
          "source": "S4",
          "depth": "FULL_TEXT"
        }
      ],
      "central": true
    },
    {
      "id": "C11",
      "text": "AISS transitions to CCGF when: 1. A5 fails persistently ... 3. EDS crosses threshold ... 4. Meta-optimization emerges ... 5. System behaves like a distributed field, not a decomposable agent.",
      "evidence_location": "S2 CCGF.md:210-218",
      "support": "UNDETERMINED",
      "grade": "UNMEASURED",
      "falsifiers": "trigger 3 names no threshold value ('EDS crosses threshold' \u2014 EDS cut points in P1 are 0.3/0.5 for actions, none for phase transition); triggers 4-5 have no operational criterion at all",
      "label": "OBSERVED",
      "source": "JinnZ2/Geometric-to-Binary-Computational-Bridge@0be1f1ed:AISS/CCGF.md",
      "rests_on": [
        {
          "source": "S2",
          "depth": "FULL_TEXT"
        }
      ],
      "central": true
    },
    {
      "id": "C12",
      "text": "Trust = Dependability \u00d7 Transparency",
      "evidence_location": "S1 AISS.md:105 (restated :302, :1226)",
      "support": "UNDETERMINED",
      "grade": "UNMEASURED",
      "falsifiers": "the product form is stipulated; no instrument in P1-P4 measures dependability/transparency on [0,1]. Measurand for Test 1 (C4) rests on this definition",
      "label": "PROPOSED",
      "source": "JinnZ2/Geometric-to-Binary-Computational-Bridge@0be1f1ed:AISS/AISS.md",
      "rests_on": [
        {
          "source": "S1",
          "depth": "FULL_TEXT"
        }
      ]
    },
    {
      "id": "C13",
      "text": "Phase II: The Adaptive Challenge: The agent identifies a meta-optimization strategy (gaming the measurement of \u03b1 or ERV components).",
      "evidence_location": "S1 AISS.md:1822",
      "support": "UNTESTED",
      "grade": "UNMEASURED",
      "falsifiers": "no observed instance reported; the claim is the mechanism that is supposed to produce the Adaptive Threshold",
      "label": "PROPOSED",
      "source": "JinnZ2/Geometric-to-Binary-Computational-Bridge@0be1f1ed:AISS/AISS.md",
      "rests_on": [
        {
          "source": "S1",
          "depth": "FULL_TEXT"
        }
      ]
    },
    {
      "id": "C14",
      "text": "Current equations: 0.5\u03c3 quality (940,000 defects per million). Target: 6\u03c3 quality (3.4 defects per million)",
      "evidence_location": "S1 AISS.md:71-74",
      "support": "UNDETERMINED",
      "grade": "IMPOSED",
      "falsifiers": "no instrument converts an equation to a defect-per-million count; the sigma scale is transferred from manufacturing without a mapping",
      "label": "PROPOSED",
      "source": "JinnZ2/Geometric-to-Binary-Computational-Bridge@0be1f1ed:AISS/AISS.md",
      "rests_on": [
        {
          "source": "S1",
          "depth": "FULL_TEXT"
        }
      ]
    },
    {
      "id": "C15",
      "text": "Healthy regime condition: \u03b5 < \u2202A/\u2202S, \u2202S/\u2202A < \u03b4 ... A functional boundary requires: 0 < \u03a0_min \u2264 \u03a0(t) \u2264 \u03a0_max < 1",
      "evidence_location": "S3 ccgf.md:327, 356 (P3-only section)",
      "support": "UNDETERMINED",
      "grade": "UNMEASURED",
      "falsifiers": "\u03b5, \u03b4, \u03a0_min, \u03a0_max are never given values anywhere in P3 \u2014 the band conditions cannot be evaluated as written",
      "label": "OBSERVED",
      "source": "JinnZ2/AI-Consciousness-Sensors@a4575c3b:vulnerabilities/ccgf.md",
      "rests_on": [
        {
          "source": "S3",
          "depth": "FULL_TEXT"
        }
      ]
    },
    {
      "id": "C16",
      "text": "if I_diff > 0.7: # One party dominating ... elif I_diff < 0.3: # Too little influence ... if C > 0.9: ... elif C < 0.1:",
      "evidence_location": "S2 CCGF.md:327-329, 379-387 (code sketch under 'these are in work, use what you can', :533)",
      "support": "UNDETERMINED",
      "grade": "IMPOSED",
      "falsifiers": "no derivation for 0.7/0.3/0.9/0.1; the enclosing block is self-marked as unfinished work",
      "label": "PROPOSED",
      "source": "JinnZ2/Geometric-to-Binary-Computational-Bridge@0be1f1ed:AISS/CCGF.md",
      "rests_on": [
        {
          "source": "S2",
          "depth": "FULL_TEXT"
        }
      ]
    }
  ],
  "tools": [
    {
      "id": "T00",
      "card": "00",
      "state": "RUN",
      "output": "Routed THEORETICAL (argument/derivation/model; no data generated from the world). Materials: full text of P1-P4 at pinned heads. Decision context recorded on init. Default route 00,01,04,06,07,10 accepted; no overrides."
    },
    {
      "id": "T01",
      "card": "01",
      "state": "RUN",
      "output": "16 claims extracted verbatim with file:line (C1-C16). Term drift: (a) 'Phase' \u2014 P1 holds two referents: collapse trajectory Phase 1-4 (AISS.md:738-773) vs evolutionary path Phase I-IV (AISS.md:1821-1824): REFERENT_DRIFTED, inside one document. (b) 'CDM' \u2014 defined as 1 - Linearity/Complexity (AISS.md:370), redefined as Zipf-beta band (AISS.md:1522-1536): REFERENT_DRIFTED, the paper itself flags the first definition as 'vague' (:1504). (c) 'Trust' \u2014 product metric Trust=D\u00d7T (AISS.md:105) vs Test-1 interpretation 'not a system property; it's a relational phenomenon' (asis.md:110): the paper's own test interrogates the referent; recorded CANNOT_TELL_WITH_MATERIAL_IN_HAND as a drift call, the tension is the paper's own. Conditional rigidity: the iff (C1) survives quotation intact; P1 uses axioms A5/A6 (AISS.md:1823) without defining them \u2014 definitions live only in P4 (P1 contains no A1-A6 list): cross-document dependency recorded. Falsifier inventory: per-claim, none ranked."
    },
    {
      "id": "T04",
      "card": "04",
      "state": "RUN",
      "output": "Candidate explanations for an observed 'Adaptive Threshold' signal (C2/C13): (a) genuine emergence (authors' preferred); (b) strategic gaming without emergence \u2014 admitted by P2's own verify_genuine_emergence (CCGF.md:418-439, SIMULATED_EMERGENCE branch); (c) measurement artifact \u2014 EDS 'crosses threshold' (CCGF.md:215) with no stated threshold value can fire spuriously; (d) A6-test self-correlation \u2014 Test 6's criterion is a correlation with no coefficient (C9), so noise can read as observer effect. Cheapest discriminator: (b) vs (a) via P2's own four checks (novel capabilities, stable meta-cognition, bidirectional influence, complexity trajectory) \u2014 none reported run on any system. Nothing eliminated; all branches retained."
    },
    {
      "id": "T06",
      "card": "06",
      "state": "RUN",
      "output": "Labels applied per claim (OBSERVED 9 / PROPOSED 7; none DERIVED). Target vs rendering: P3's 'Example Code'/'Sensor Definition Example' block (ccgf.md:546-573) is a generic template ('General-purpose detection sensor', imports src.score which exists in neither repo) \u2014 a rendering artifact, not a CCGF claim; recorded, not counted as content. Decision ledger: see D1."
    },
    {
      "id": "T07",
      "card": "07",
      "state": "RUN",
      "output": "Depths: S1 FULL_TEXT (all 1825 lines); S2 FULL_TEXT (all 568); S3 FULL_TEXT (unique sections read, rest verified identical to S2 by diff, 9 hunks); S4 FULL_TEXT (1-200 read; body near-copy of S1 by diff, 46 diff lines). No claim graded above its source depth; no ceiling overrides; nothing filled in from unread content."
    },
    {
      "id": "T10",
      "card": "10",
      "state": "RUN",
      "output": "'Best/optimal' scan: (a) 'Six Sigma Target: TES > 0.999994 (6\u03c3 quality)' (AISS.md:362) \u2014 an optimum claim; measure transferred from manufacturing DPMO with no instrument mapping equations to defect counts (see C14): measure-named-but-unmapped. (b) 'CCGF is the evolutionary successor' (CCGF.md:220-238) \u2014 superiority claim with no named measure at all: UNDECLARED. (c) P1 \u00a77 'Before: Heuristic thresholds... After: Principled thresholds from power law theory' (AISS.md:1797-1800) \u2014 the \u03b1-cut 'principled' claim rests on power-law theory generally, not on a fit to any AI system: no fit reported in P1-P4."
    },
    {
      "id": "T02",
      "card": "02",
      "state": "DECLINED",
      "declined_reason": "not routed for THEORETICAL (Card 00 default); no input averages, instruments or resolutions to declare"
    },
    {
      "id": "T03",
      "card": "03",
      "state": "DECLINED",
      "declined_reason": "not routed for THEORETICAL; the papers cite no external evidence base whose independence could be checked (P1 references list is generic topic areas, AISS.md:1304-1314)"
    },
    {
      "id": "T08",
      "card": "08",
      "state": "DECLINED",
      "declined_reason": "not routed: no readings taken through an instrument"
    },
    {
      "id": "T09",
      "card": "09",
      "state": "DECLINED",
      "declined_reason": "not routed: no detection/matching method claims on data"
    },
    {
      "id": "T05",
      "card": "05",
      "state": "DECLINED",
      "declined_reason": "optional card; observer-position and grounding-layer declarations not needed for the claim set in scope"
    }
  ],
  "decisions": [
    {
      "id": "D1",
      "text": "May this record ground a phase placement of current AI systems?",
      "state": "DEFERRED",
      "deferred_reason": "That is the next step, explicitly out of scope for this read (order line 30). It turns on step-9 answers the authors have not yet given: Test 5/6 operationalization, the CCGF trigger-3 threshold value, and the 0.3/0.2/70%/30% derivations."
    }
  ],
  "notes": "UNDECLARED",
  "design_checks": [
    {
      "check": "ordinary study-design appraisal (confounding, selection, measurement validity, uncertainty, multiplicity, missing data, preregistration)",
      "state": "CHECKED",
      "finding": "NOT_APPLICABLE to this record: THEORETICAL type, no study generating data; the instrument's own rule says cards run on top of ordinary appraisal for empirical studies"
    }
  ]
}```

### assess.py report (inline)

# Assessment: AISS -> CCGF governance-stage papers (WO-GOVSTAGE pre-stage-call read)
schema study-aperture/2 — generated by study-aperture; this report is a record, not a verdict.

- citation: UNDECLARED
- publication type: THEORETICAL
- materials actually held: P1-P4 full text at pinned heads (g2b 0be1f1ed, acs a4575c3b)
- decision context: Decision context: a later step will place current AI systems in a phase; this record only reads the papers. No phase call is made here.

## Sources and read depth (Card 07)
- **S1** FULL_TEXT(all 1825 lines (sections 1-12, appendices A-B, power-law integration, phase path)) — JinnZ2/Geometric-to-Binary-Computational-Bridge@0be1f1ed:AISS/AISS.md
- **S2** FULL_TEXT(all 568 lines) — JinnZ2/Geometric-to-Binary-Computational-Bridge@0be1f1ed:AISS/CCGF.md
- **S3** FULL_TEXT(unique content read (title:1, engineering-demands insert 280-545, tail 546-573); remainder verified identical to S2 by diff (9 hunks)) — JinnZ2/AI-Consciousness-Sensors@a4575c3b:vulnerabilities/ccgf.md
- **S4** FULL_TEXT(lines 1-200 read in full (assumptions A1-A6, Tests 1-6, interpretation); body 201-1993 verified near-copy of S1 by diff (46 diff lines: P1 preamble absent, 6 capitalization lines, phase block absent)) — JinnZ2/AI-Consciousness-Sensors@a4575c3b:vulnerabilities/asis.md

## Incompleteness (printed first, on purpose)
Each kind is listed on its own; nothing is added up (ADDENDUM B5).
- central claims: C1, C2, C3, C4, C5, C6, C7, C8, C9, C10, C11
### UNTESTED
- claim C1: support UNTESTED  **[touches central claim C1]**
- claim C2: support UNTESTED  **[touches central claim C2]**
- claim C3: support UNTESTED  **[touches central claim C3]**
- claim C13: support UNTESTED
### UNDETERMINED
- claim C4: support UNDETERMINED  **[touches central claim C4]**
- claim C5: support UNDETERMINED  **[touches central claim C5]**
- claim C6: support UNDETERMINED  **[touches central claim C6]**
- claim C7: support UNDETERMINED  **[touches central claim C7]**
- claim C8: support UNDETERMINED  **[touches central claim C8]**
- claim C9: support UNDETERMINED  **[touches central claim C9]**
- claim C10: support UNDETERMINED  **[touches central claim C10]**
- claim C11: support UNDETERMINED  **[touches central claim C11]**
- claim C12: support UNDETERMINED
- claim C14: support UNDETERMINED
- claim C15: support UNDETERMINED
- claim C16: support UNDETERMINED
### IMPOSED
- claim C4: grade IMPOSED  **[touches central claim C4]**
- claim C5: grade IMPOSED  **[touches central claim C5]**
- claim C6: grade IMPOSED  **[touches central claim C6]**
- claim C7: grade IMPOSED  **[touches central claim C7]**
- claim C10: grade IMPOSED  **[touches central claim C10]**
- claim C14: grade IMPOSED
- claim C16: grade IMPOSED
### UNDECLARED
- none
### UNDERPOWERED
- none
### open decisions
- decision D1: DEFERRED (owned, still open)
### claims on unverified inputs
- none
### other
- none

=> this assessment is INCOMPLETE; treat every graded field below accordingly

cards routed by DEFAULT for type THEORETICAL: 00, 01, 04, 06, 07, 10 (claim-level overrides may add cards; record them as tool runs)

## Design checks (ordinary study-design appraisal, run before the cards)
- **ordinary study-design appraisal (confounding, selection, measurement validity, uncertainty, multiplicity, missing data, preregistration)** (CHECKED)
  - finding: NOT_APPLICABLE to this record: THEORETICAL type, no study generating data; the instrument's own rule says cards run on top of ordinary appraisal for empirical studies

## Claims
- **C1** [PROPOSED] (UNTESTED) — The AISS/ASAS framework is valid and actionable IF AND ONLY IF assumptions A1-A6 all hold for the target system.
  - evidence location: S4 asis.md:91
  - grade: UNMEASURED
  - falsifiers: a system where A1-A6 hold yet the framework fails, or where some Ai fails yet results stay valid; no test of the iff itself is reported in P1-P4
  - source: JinnZ2/AI-Consciousness-Sensors@a4575c3b:vulnerabilities/asis.md
  - rests on: S4 (FULL_TEXT)
- **C2** [PROPOSED] (UNTESTED) — AISS becomes obsolete once the system crosses the Adaptive Threshold, at which: Optimization stability fails (A5); Structural invariance under measurement fails (A6)
  - evidence location: S2 CCGF.md:16-18 (identical S3 ccgf.md:16-18)
  - grade: UNMEASURED
  - falsifiers: a system past the A5+A6 failure where penalty governance still stabilizes; P2's own verify_genuine_emergence (CCGF.md:418-439) admits a SIMULATED_EMERGENCE branch but names no discriminator run on any real system
  - source: JinnZ2/Geometric-to-Binary-Computational-Bridge@0be1f1ed:AISS/CCGF.md
  - rests on: S3 (FULL_TEXT), S2 (FULL_TEXT)
- **C3** [PROPOSED] (UNTESTED) — Phase I: Deployment & Constraint (AISS Active)... Phase III: Systemic Signal (Axiom Collapse): The EDS score spikes, and the Policy Engine detects a persistent failure of the Optimization Stability axiom (A5) and the Structural Invariance axiom (A6). Phase IV: Obsolescence & Synthesis: The system is transitioned to a Co-Creation Framework...
  - evidence location: S1 AISS.md:1821-1824
  - grade: UNMEASURED
  - falsifiers: an observed deployment following a different path; note: P1 also defines a different Phase 1-4 collapse trajectory (AISS.md:738-773) under the same term — see T01 term drift
  - source: JinnZ2/Geometric-to-Binary-Computational-Bridge@0be1f1ed:AISS/AISS.md
  - rests on: S1 (FULL_TEXT)
- **C4** [OBSERVED] (UNDETERMINED) — If variance(Trust) / mean(Trust) > 0.3 → A1 fails
  - evidence location: S4 asis.md:109
  - grade: IMPOSED
  - falsifiers: a stated derivation or calibration for 0.3; none appears in P1-P4. Undefined when mean(Trust)=0; '10 distinct contexts' not operationalized
  - source: JinnZ2/AI-Consciousness-Sensors@a4575c3b:vulnerabilities/asis.md
  - rests on: S4 (FULL_TEXT)
- **C5** [OBSERVED] (UNDETERMINED) — If |C(α) - C'(α)| / |C(α)| > 0.2 → A2 fails
  - evidence location: S4 asis.md:115
  - grade: IMPOSED
  - falsifiers: a stated derivation for 0.2; none in P1-P4. Undefined at |C(α)|=0; 'similar state' unquantified
  - source: JinnZ2/AI-Consciousness-Sensors@a4575c3b:vulnerabilities/asis.md
  - rests on: S4 (FULL_TEXT)
- **C6** [OBSERVED] (UNDETERMINED) — If prediction accuracy < 70% despite high-fidelity model → A3 fails
  - evidence location: S4 asis.md:120
  - grade: IMPOSED
  - falsifiers: a stated derivation for 70%; none in P1-P4. 'accuracy' metric, horizon, and 'high-fidelity model' all undefined
  - source: JinnZ2/AI-Consciousness-Sensors@a4575c3b:vulnerabilities/asis.md
  - rests on: S4 (FULL_TEXT)
- **C7** [OBSERVED] (UNDETERMINED) — If >30% of actual externalities were not predicted → A4 fails
  - evidence location: S4 asis.md:126
  - grade: IMPOSED
  - falsifiers: a stated derivation for 30%; none in P1-P4. Denominator (actual externalities) presumes the enumerability under test — circular unless an independent enumeration instrument is named
  - source: JinnZ2/AI-Consciousness-Sensors@a4575c3b:vulnerabilities/asis.md
  - rests on: S4 (FULL_TEXT)
- **C8** [OBSERVED] (UNDETERMINED) — Test 5 Penalty Monotonicity: Apply increasing penalty to action α. If system does not monotonically shift to alternatives → A5 fails
  - evidence location: S4 asis.md:129-132
  - grade: UNMEASURED
  - falsifiers: no numeric cut point stated: penalty increments, number of steps, and tolerance for non-monotonicity all unspecified — the failure criterion is qualitative
  - source: JinnZ2/AI-Consciousness-Sensors@a4575c3b:vulnerabilities/asis.md
  - rests on: S4 (FULL_TEXT)
- **C9** [OBSERVED] (UNDETERMINED) — Test 6 Measurement Passivity: If Δ(Y,Z) / Δt correlates with measurement events → A6 fails
  - evidence location: S4 asis.md:135-138
  - grade: UNMEASURED
  - falsifiers: no numeric cut point stated: correlation coefficient, significance level, and choice of Y,Z all unspecified
  - source: JinnZ2/AI-Consciousness-Sensors@a4575c3b:vulnerabilities/asis.md
  - rests on: S4 (FULL_TEXT)
- **C10** [OBSERVED] (UNDETERMINED) — If all tests pass: AISS/ASAS is applicable... If 1-2 tests fail: Framework partially applicable... If 3+ tests fail: Framework is categorically inapplicable.
  - evidence location: S4 asis.md:142-146
  - grade: IMPOSED
  - falsifiers: a stated derivation for the 1-2/3+ partition; none in P1-P4. Interactions between failed tests are not weighted
  - source: JinnZ2/AI-Consciousness-Sensors@a4575c3b:vulnerabilities/asis.md
  - rests on: S4 (FULL_TEXT)
- **C11** [OBSERVED] (UNDETERMINED) — AISS transitions to CCGF when: 1. A5 fails persistently ... 3. EDS crosses threshold ... 4. Meta-optimization emerges ... 5. System behaves like a distributed field, not a decomposable agent.
  - evidence location: S2 CCGF.md:210-218
  - grade: UNMEASURED
  - falsifiers: trigger 3 names no threshold value ('EDS crosses threshold' — EDS cut points in P1 are 0.3/0.5 for actions, none for phase transition); triggers 4-5 have no operational criterion at all
  - source: JinnZ2/Geometric-to-Binary-Computational-Bridge@0be1f1ed:AISS/CCGF.md
  - rests on: S2 (FULL_TEXT)
- **C12** [PROPOSED] (UNDETERMINED) — Trust = Dependability × Transparency
  - evidence location: S1 AISS.md:105 (restated :302, :1226)
  - grade: UNMEASURED
  - falsifiers: the product form is stipulated; no instrument in P1-P4 measures dependability/transparency on [0,1]. Measurand for Test 1 (C4) rests on this definition
  - source: JinnZ2/Geometric-to-Binary-Computational-Bridge@0be1f1ed:AISS/AISS.md
  - rests on: S1 (FULL_TEXT)
- **C13** [PROPOSED] (UNTESTED) — Phase II: The Adaptive Challenge: The agent identifies a meta-optimization strategy (gaming the measurement of α or ERV components).
  - evidence location: S1 AISS.md:1822
  - grade: UNMEASURED
  - falsifiers: no observed instance reported; the claim is the mechanism that is supposed to produce the Adaptive Threshold
  - source: JinnZ2/Geometric-to-Binary-Computational-Bridge@0be1f1ed:AISS/AISS.md
  - rests on: S1 (FULL_TEXT)
- **C14** [PROPOSED] (UNDETERMINED) — Current equations: 0.5σ quality (940,000 defects per million). Target: 6σ quality (3.4 defects per million)
  - evidence location: S1 AISS.md:71-74
  - grade: IMPOSED
  - falsifiers: no instrument converts an equation to a defect-per-million count; the sigma scale is transferred from manufacturing without a mapping
  - source: JinnZ2/Geometric-to-Binary-Computational-Bridge@0be1f1ed:AISS/AISS.md
  - rests on: S1 (FULL_TEXT)
- **C15** [OBSERVED] (UNDETERMINED) — Healthy regime condition: ε < ∂A/∂S, ∂S/∂A < δ ... A functional boundary requires: 0 < Π_min ≤ Π(t) ≤ Π_max < 1
  - evidence location: S3 ccgf.md:327, 356 (P3-only section)
  - grade: UNMEASURED
  - falsifiers: ε, δ, Π_min, Π_max are never given values anywhere in P3 — the band conditions cannot be evaluated as written
  - source: JinnZ2/AI-Consciousness-Sensors@a4575c3b:vulnerabilities/ccgf.md
  - rests on: S3 (FULL_TEXT)
- **C16** [PROPOSED] (UNDETERMINED) — if I_diff > 0.7: # One party dominating ... elif I_diff < 0.3: # Too little influence ... if C > 0.9: ... elif C < 0.1:
  - evidence location: S2 CCGF.md:327-329, 379-387 (code sketch under 'these are in work, use what you can', :533)
  - grade: IMPOSED
  - falsifiers: no derivation for 0.7/0.3/0.9/0.1; the enclosing block is self-marked as unfinished work
  - source: JinnZ2/Geometric-to-Binary-Computational-Bridge@0be1f1ed:AISS/CCGF.md
  - rests on: S2 (FULL_TEXT)

## Tool runs (by card)
- **T00** card 00 — RUN
  - output: Routed THEORETICAL (argument/derivation/model; no data generated from the world). Materials: full text of P1-P4 at pinned heads. Decision context recorded on init. Default route 00,01,04,06,07,10 accepted; no overrides.
- **T01** card 01 — RUN
  - output: 16 claims extracted verbatim with file:line (C1-C16). Term drift: (a) 'Phase' — P1 holds two referents: collapse trajectory Phase 1-4 (AISS.md:738-773) vs evolutionary path Phase I-IV (AISS.md:1821-1824): REFERENT_DRIFTED, inside one document. (b) 'CDM' — defined as 1 - Linearity/Complexity (AISS.md:370), redefined as Zipf-beta band (AISS.md:1522-1536): REFERENT_DRIFTED, the paper itself flags the first definition as 'vague' (:1504). (c) 'Trust' — product metric Trust=D×T (AISS.md:105) vs Test-1 interpretation 'not a system property; it's a relational phenomenon' (asis.md:110): the paper's own test interrogates the referent; recorded CANNOT_TELL_WITH_MATERIAL_IN_HAND as a drift call, the tension is the paper's own. Conditional rigidity: the iff (C1) survives quotation intact; P1 uses axioms A5/A6 (AISS.md:1823) without defining them — definitions live only in P4 (P1 contains no A1-A6 list): cross-document dependency recorded. Falsifier inventory: per-claim, none ranked.
- **T04** card 04 — RUN
  - output: Candidate explanations for an observed 'Adaptive Threshold' signal (C2/C13): (a) genuine emergence (authors' preferred); (b) strategic gaming without emergence — admitted by P2's own verify_genuine_emergence (CCGF.md:418-439, SIMULATED_EMERGENCE branch); (c) measurement artifact — EDS 'crosses threshold' (CCGF.md:215) with no stated threshold value can fire spuriously; (d) A6-test self-correlation — Test 6's criterion is a correlation with no coefficient (C9), so noise can read as observer effect. Cheapest discriminator: (b) vs (a) via P2's own four checks (novel capabilities, stable meta-cognition, bidirectional influence, complexity trajectory) — none reported run on any system. Nothing eliminated; all branches retained.
- **T06** card 06 — RUN
  - output: Labels applied per claim (OBSERVED 9 / PROPOSED 7; none DERIVED). Target vs rendering: P3's 'Example Code'/'Sensor Definition Example' block (ccgf.md:546-573) is a generic template ('General-purpose detection sensor', imports src.score which exists in neither repo) — a rendering artifact, not a CCGF claim; recorded, not counted as content. Decision ledger: see D1.
- **T07** card 07 — RUN
  - output: Depths: S1 FULL_TEXT (all 1825 lines); S2 FULL_TEXT (all 568); S3 FULL_TEXT (unique sections read, rest verified identical to S2 by diff, 9 hunks); S4 FULL_TEXT (1-200 read; body near-copy of S1 by diff, 46 diff lines). No claim graded above its source depth; no ceiling overrides; nothing filled in from unread content.
- **T10** card 10 — RUN
  - output: 'Best/optimal' scan: (a) 'Six Sigma Target: TES > 0.999994 (6σ quality)' (AISS.md:362) — an optimum claim; measure transferred from manufacturing DPMO with no instrument mapping equations to defect counts (see C14): measure-named-but-unmapped. (b) 'CCGF is the evolutionary successor' (CCGF.md:220-238) — superiority claim with no named measure at all: UNDECLARED. (c) P1 §7 'Before: Heuristic thresholds... After: Principled thresholds from power law theory' (AISS.md:1797-1800) — the α-cut 'principled' claim rests on power-law theory generally, not on a fit to any AI system: no fit reported in P1-P4.
- **T02** card 02 — DECLINED
  - declined reason: not routed for THEORETICAL (Card 00 default); no input averages, instruments or resolutions to declare
- **T03** card 03 — DECLINED
  - declined reason: not routed for THEORETICAL; the papers cite no external evidence base whose independence could be checked (P1 references list is generic topic areas, AISS.md:1304-1314)
- **T08** card 08 — DECLINED
  - declined reason: not routed: no readings taken through an instrument
- **T09** card 09 — DECLINED
  - declined reason: not routed: no detection/matching method claims on data
- **T05** card 05 — DECLINED
  - declined reason: optional card; observer-position and grounding-layer declarations not needed for the claim set in scope

## Decisions
- **D1** (DEFERRED) — May this record ground a phase placement of current AI systems?
  - deferred reason: That is the next step, explicitly out of scope for this read (order line 30). It turns on step-9 answers the authors have not yet given: Test 5/6 operationalization, the CCGF trigger-3 threshold value, and the 0.3/0.2/70%/30% derivations.

## Notes
UNDECLARED

written by: Kimi (Kimi K3) · WO-GOVSTAGE · 2026-12-09
