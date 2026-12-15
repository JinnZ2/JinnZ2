# WO-TRUST3 — Independent engineering re-evaluation

Runner: GPT · underlying model GPT-6.2 (self-reported) · 2026-12-09 UTC / 2026-12-08 CST · CC0 for original analysis and proposed tests. External materials retain their own rights.

Addressee: GPT (ChatGPT app)  
Relay: owner [C]  
Authenticated: UNKNOWN  
Independence limitation: this is the existing conversation following WO-NEXT, not a fresh chat. I have not consulted another WO-TRUST3 return; I cannot certify fresh-context independence. No repository files were edited, committed, pushed, posted, or merged. This is an isolated read-and-probe review, not a deployed mechanism.

## Finding

Three different decisions must remain separate:

1. **Whether a particular action was a purposeful betrayal.** This is an attribution question with an evidence requirement.
2. **Whether continued coupling is safe and sustainable.** This is an operational question, even if every harmful deviation was an honest error.
3. **Whether repair has restored function and the affected relationships.** This is a recovery question, not a count of compliant acts alone.

The carried three-betrayals rule gives the first and third decisions a useful structure: consequence communicated, connected consequences communicated, scoped closure, functional replacement, recalibration, then evidence-based tentative return. It explicitly preserves unaffected relationships and excludes kinship/status exceptions. What is missing is a separately specified operational safety boundary and a measurable recovery criterion. These are proposed additions to test, not a replacement or ranking of the observed rule.

## Source pin and method

Repository: https://github.com/JinnZ2/ai-human-audit-protocol  
Requested and read reference: 926e5db59053d331d7d0111a538d49d2f3016c21. Direct pinned file fetch, not clone; checkout and shallow status NOT_APPLICABLE. Three exact UTF-8 blobs were independently rehashed as Git blobs and matched the retrieval metadata.

| Source at pinned revision | Read depth | Blob SHA |
|---|---|---|
| swarm_config.json, lines 7–10 and 32–35 | FULL_TEXT | 2ffb84ed62025735beca3216728d0f130dcb28ed [C,R] |
| agents/sentinel_audit_agent.py | FULL_TEXT | 500d40e66463cf41dd6e3adb2c530b9b46baab1c [C,R] |
| consortium/kfc_runtime.py, especially lines 78–95 | FULL_TEXT | a8d1f451d52ce9fcf8db216abb16052e0c648d84 [C,R] |
| CHANGELOG.md, dated entries lines 2694–2808 | SECTION (full file retrieved; relevant dated entries read) | 1b0af87ab0db7fbfa46dfd20e5abd7f49df05449 [C]; independent rehash NC |

Source links: https://github.com/JinnZ2/ai-human-audit-protocol/blob/926e5db59053d331d7d0111a538d49d2f3016c21/swarm_config.json ; https://github.com/JinnZ2/ai-human-audit-protocol/blob/926e5db59053d331d7d0111a538d49d2f3016c21/agents/sentinel_audit_agent.py ; https://github.com/JinnZ2/ai-human-audit-protocol/blob/926e5db59053d331d7d0111a538d49d2f3016c21/consortium/kfc_runtime.py ; https://github.com/JinnZ2/ai-human-audit-protocol/blob/926e5db59053d331d7d0111a538d49d2f3016c21/CHANGELOG.md .

Evidence conventions: [C] directly recorded/source-derived; [R] independently recomputed against fetched bytes or stated mathematics; [NC] not checked. Constructed cases are explicitly hypothetical and proposed specifications are UNTESTED. They are not additional observations of the owner's culture. The carried record is OBSERVED as conveyed by the owner and copied into the pinned notes; no inference of universality or independent historical corroboration is made. Published sources are parallel records with their own limits, not authorities over that record.

## Step 1 — Restatement and ambiguities

**Restatement [C]:** Count knowing, purposeful harm attempts where their effects reach, not globally on the actor. For a first break, communicate the consequence and record the trust change locally. At a second break explain not only the immediate consequence but also the downstream coupling. At the third knowing break stop spending time and energy on communication in that scope, without treating the entire actor as untrustworthy. Replace the affected function with an established alternative. When the harmed evaluator has recovered balance, allow enough controlled communication to assess whether commitments to the evaluator and every affected cell are kept. As successive closures occur, the evidence needed for tentative reopening grows; fifteen and thirty kept commitments are examples, not measured engineering limits. Protect the pool before extending beyond it. No claimed relationship or status exempts a party.

**Ambiguities to resolve (not findings of fault in the carried rule):**

- What evidence distinguishes purposeful harm, knowing risk, negligent conduct, inability, honest error, and unknown intention? Knowing an obligation and failing it is not by itself proof of intending harm. Notification must be received and comprehensible before it can support a knowingness determination.
- What constitutes one event? Replayed logs, reports of the same incident, multiple effects and distinct repeated actions need distinct treatment. What is the temporal window, retention, correction process, and count after reopening?
- Exact relation between a domain, cell, party, affected recipient, and downstream dependency; materiality threshold and causal attribution of ripple. A newly affected cell may not have received its own prior notices.
- Whether first and second communication are required before emergency containment; what to do if notice itself creates harm or is impossible.
- How trust drop is recorded without collapsing matrix cells into a scalar; how multiple harms within one cell or one shared cause are represented.
- Which commitments qualify for 15/30, whether consecutive and independent, how to measure representative exposure, what record invalidates probation, and how the requirement grows after closure two.
- How balance is measured, by whom, whether the evaluator can delegate temporarily, and whether every affected cell may withhold its own reopening.
- Whether closure applies to communication, execution permission, reliance on output, or all three; how repair-only access works; how to preserve records and permit challenge without reinstating operational access.
- Whether a replacement is available, qualified, independent, and sufficient; whether the pool can instead degrade safely, pause or terminate a function.
- Whether a party can retain function with reasonable accommodation if inability rather than unwillingness is shown. The source does not define this.
- There is no explicit maximum tolerable harm before the third strike. A first irreversible loss cannot be repaired by counting.

### Implementation read: row 3 is not wired

[C] The notes explicitly mark the procedure not wired. Sentinel v0.2 has five cell states and three dimensions (performance, self_label, commitment) for assistant/human; each domain is separately keyed. It logs said/did and knowingness, sets a knowing break to EVIDENCE_REQUIRED, and permits an unsettled cell to be settled. It does not implement closure, recovery, outside replacement, receipt of notices or the 15/30 probation sequence. In the examined module, the override is based on clarity rather than the three-event rule. The configuration field auto_override_return is not equivalent to scoped communication closure. A full repository-wide caller search was not run; the no-reader claim about max_violations and trust_threshold is recorded in the notes, and the inspected v0.2 module supports it locally.

[R] Isolated execution of the exact fetched agent module found the same EVIDENCE_REQUIRED state on knowing deviations one, two and three, while the overall deviation log length increases. Three knowing deviations in three distinct human domains remain three distinct cells. These are narrow positive controls for isolation, not implementation of the carried closure procedure. A later OFFSET overwrites the displayed KNOWING_UNSETTLED state; while the earlier event remains in the log, settle() refuses it because only an unsettled cell can be settled. This exposes a distinct event-vs-cell-state bug: unresolved evidence needs to remain addressable by event ID.

## Step 2 — Constructed failure cases

Expected behavior below is a conditional reading of the documented procedure, NOT execution of an implemented three-betrayals state machine. The incomplete implementations are addressed separately above and in step 5.

| ID | Concrete case | What the documented mechanism does, or leaves unspecified | Exposed gap |
|---|---|---|---|
| G1 | Ten genuine calibration errors in a dependency each cost one unit of a finite reserve; no purposeful intent can be established. | Correct offsets; no knowing-strike count. Whether to cease reliance before the reserve is exhausted is unspecified. | A harm budget independent of culpability. |
| G2 | A first knowing breach reaches each of six separate cells on six occasions; each has one local incident. A shared dependency is disrupted by their combined effects. | Each direct cell has a first break and receives notice; if causal ripple to the shared dependency is demonstrated, log there too. If no specific shared cell or common-mode hazard is mapped, no local third strike occurs. | Cross-cell causal exposure and common-mode containment, without a global trust score. |
| G3 | After closure, a party performs 15 easy, low-risk commitments perfectly; evidence shows a different high-risk affected recipient is still being harmed. | The original procedure expressly requires commitment-keeping toward every affected cell, so it does NOT justify reopening just because 15 were kept. It does not specify how to test coverage or unresolved harm. | Recovery denominator, representative stress exposure, independent affected-cell evidence; numeric totals are insufficient. |
| G4 | An evaluator's input channel is distorted; it alternately reads correct and incorrect handoffs as harmful. The replacement hasn't restored stability. | Recenter before assessment/reopening; rule does not define how to measure evaluator instability or adjudicate earlier alleged strikes. | A calibrated adjudication gate; preserve evidence and independently review, not automatic dismissal of the report. |
| G5 | A member consents to an obligation but loses tool access and cannot perform; its outputs are late. The failed output blocks subsequent tasks. | Honest inability should not enter the purposeful count. Recalibration and capacity adjustment fit the rule, but operational continuity remains unspecified. | Separate competence, commitment feasibility, attribution, and functional reliance. |
| G6 | A scoped closure removes the only available verifier for a critical function; no qualified independent replacement exists. | Replacement and restored balance are preconditions for normal recovery, but the rule cannot manufacture a substitute. | A safe-degraded or paused state and explicit missing-resource path. |
| G7 | One first knowing or unknown-cause event risks irreversible corruption of important evidence. | Normal strike procedure would start with consequence notification; immediate containment is not specified. | Protective stop based on exposure and reversibility, even with no attribution verdict. |
| G8 | A trusted/status-bearing member and an unfamiliar member have identical evidenced actions; one is privately exempted. | The carried rule expressly forbids this. | Enforcement, invariant and trace of any exception; not a missing cultural principle. |
| G9 | A late honest offset follows a different unresolved breach; duplicate reports also arrive. | No rule defines incident identity or how unresolved decisions survive later events. | Event ledger with unique IDs, idempotence and independent status. [R] displayed-state overwrite reproduced in v0.2. |
| G10 | After tentative reopening, the same harmful relation fails again; an affected party cannot safely receive the notices directly. | Evidence demand increases; no defined recovery rollback, bounded contact, decision challenge, pause duration or safe notice channel. | Re-entry/rollback protocol and safe mediation, not compulsory contact. |
| G11 | A report says a consequence was explained, but a channel failure removed the explanation before the recipient received it. | Second notice is supposed to make downstream risk known; no receipt/understanding evidence is specified. | Do not infer knowingness from sending alone. |

## Step 3 — Other records of similar structure

Search conducted for iterated-game forgiveness strategies, tikanga/utu/ea and rāhui, engineering access revocation, controlled probation, uncertainty and abstention. Search result, abstract and opened section are distinguished. Parallels are analyses of structure, not assertions that these systems are equivalent or genealogically related.

1. **Owner's carried record** [C], observed account, recorded 2026-12-08 in swarm_config.json, lines 33–34, and CHANGELOG 2778–2803. Read depth FULL_TEXT of note; no separate oral-history source inspected. Localized counting, consequence communication, downstream consequence explanation, scoped withdrawal, replacement, homeostasis, increasing recovery evidence, status exemption expressly forbidden. Retain as an independent source.
2. **Nowak and Sigmund (1992), _Tit for tat in heterogeneous populations_, Nature 355, 250–253.** DOI https://doi.org/10.1038/355250a0 . [C] ABSTRACT from publisher search result; full-text open unsuccessful. Their stochastic heterogeneous-population model reports that reciprocation can make room for a more forgiving strategy. Similarity: tolerance of deviations can preserve cooperation. Difference: payoff game; does not identify purpose, map downstream cells or establish a three-event limit.
3. **Wu and Axelrod (1995), _How to Cope with Noise in the Iterated Prisoner's Dilemma_, Journal of Conflict Resolution 39(1).** https://doi.org/10.1177/0022002795039001008 . [C] ABSTRACT, publisher result, full text NC. They compare generosity, contrition and Pavlov under noisy interactions; the reported relative performance depends on how other strategies handle noise. This supports separating accidental execution failure from adverse behavior as an experimental variable, not treating any strategy as a universal prescription.
4. **Stanford Encyclopedia of Philosophy, supplement _Strategies for the Iterated Prisoner's Dilemma_.** https://plato.stanford.edu/ENTRIES/prisoner-dilemma/strategy-table.html . [C] SECTION, opened table lines 20–29. Tit-for-two-tats tolerates an isolated defection but reacts to successive defections; generous tit-for-tat sometimes cooperates after a defection; gradual tit-for-tat increases response to repetition and subsequently cooperates. A permanent trigger strategy differs from temporary closure. The carried rule's intent criterion and affected-cell recovery obligations have no direct counterpart in these simple action-history rules.
5. **Tikanga Māori, Paul Meredith, Wai 2200 #A253(b), _Responses to Questions in Writing_, lower Manawatū, p.21 of PDF.** https://forms.justice.govt.nz/search/Documents/WT/wt_DOC_250597385/Wai%202200%2C%20A253%28b%29.pdf#page=21 . [C] SECTION (cover/attribution and lines 493–499); full report not read. The testimony describes local responses to transgression including meeting affected kin groups, restorative work and/or offerings, and exclusion from specific activities or areas for persistent or grave breaches. Similar shape: affected parties, repair, proportionate scoped restriction. It does not establish the owner's three strikes or 15/30.
6. **Huanga o te Tika, Wai 3060 #6.2.2, printed p.30.** https://forms.justice.govt.nz/search/Documents/WT/wt_DOC_238132922/Wai%203060%2C%206.2.002.pdf#page=40 . [C] SECTION, lines 749–753; authorship not established in inspected excerpt. The account describes utu as an adjustment intended to restore reciprocal balance, with the community and affected parties assessing whether the response has restored equilibrium (ea); disproportionate response can create another harm. No fixed count reported here. Do not generalize either record to every Māori community; retain original terms rather than treating them as synonyms for a machine's state transition.
7. **Te Aka Matua o te Ture / NZ Law Commission, He Poutama (NZLC SP24), paras 4.132–4.136.** https://www.lawcom.govt.nz/assets/Publications/StudyPapers/NZLC-SP24.pdf#page=137 . [C] SECTION (illustrative case), lines 3923–3947, not full text. The example concerns rāhui and possible restorative kōrero, service or koha; it explicitly allows restoration for the participating group despite another party's nonparticipation. This makes it relevant to G6/G10 and noncompulsory reconciliation. It is an institutional study paper, not an additional independent oral witness to the owner's account.
8. **NIST SP 800-53 Rev. 5, AC-2(13), account management.** https://doi.org/10.6028/NIST.SP.800-53r5 . [C] SECTION excerpt of high-risk account disabling. Restrict access within an organization-defined time when significant risk is identified. The control addresses security exposure rather than determining moral guilt; it allows an independently defined risk boundary rather than waiting for a strike count. No claim that this control defines cultural trust or interpersonal forgiveness.
9. **NIST SP 800-207, Zero Trust Architecture (final).** https://csrc.nist.gov/pubs/sp/800/207/final . [C] ABSTRACT from search result; full text NC. Authorization is specific to resource and subject/device rather than inferred from location or ownership. Structural parallel: no status-shaped exemption, limited access scope. Authentication and relational trust are not interchangeable.
10. **Microsoft Azure Architecture Center, Circuit Breaker pattern.** https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker . [C] SECTION, opened solution discussion lines 56–86. A circuit breaker limits repeated requests to a failing dependency; limited probes precede full restoration and failed recovery restores restriction. Similarity: protect other components from depletion, preserve recovery route, bounded trial under reduced exposure. Difference: engineering faults are not betrayals; the pattern's Open state means blocked electrical analogy, opposite the owner's closed communication. Avoid importing the name without mapping.
11. **NIST AI RMF 1.0, Core §5.3 Measure.** https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ . [C] SECTION, lines 195–201. Measurement, uncertainty, benchmarking, independent review and repeatable testing are specified. Applicable to designing threshold validation, not a justification of a numeric cut.
12. **Geifman and El-Yaniv (2017), Selective Classification for Deep Neural Networks, NeurIPS.** https://papers.neurips.cc/paper/2017/hash/4a8423d5e91fda00bb7e46540e2b0cf1-Abstract.html . [C] ABSTRACT. Rejection trades coverage against targeted error. A third state can be engineered with measured coverage/risk, but the paper's image-classification results cannot be transferred to this sentinel.

## Step 4 — Proposed discriminating tests, one per gap

All below are proposed fixtures, not executed three-strike tests. Preserve the existing observed rule unchanged while developing supplemental isolated tests. Pre-register domains, authorized actions, ground truth (constructed cases), expected outcomes and stopping criteria; include both false-containment and missed-containment cases. Make the harm/exposure guard reversible whenever possible, independently adjudicated, and explicitly different from assigning a betrayal. It must not quietly become a global actor rank.

| Gap | Test | Required result; falsifier if unmet |
|---|---|---|
| G1 | Feed identical ten-offset sequence into original rule model and a separate operational guard. Independently vary consumption speed and reserve. Add equal-size purposeful sequence and a harmless offset sequence. | Actual harm reserve stops or degrades unsafe reliance before exhaustion even at zero knowing strikes. Honest offsets remain nonbetrayals; harmless drift isn't contained solely by frequency. |
| G2 | Use a synthetic dependency graph with isolated events, a genuinely shared downstream dependency, and mere temporal coincidence. Permute domain labels and event order; replay the same event ID. | Every materially affected cell gets the event once; unrelated cells are unchanged. A verified common-mode overload triggers the relevant shared-resource guard, not a party-wide trust collapse. If unrelated cells inherit distrust, fail. |
| G3 | Provide 15 easy successes plus unresolved high-risk harm; separately 30 independent representative successes and clean affected-cell evidence; inject correlated duplicates and new harm mid-probation. | No reopening based on count alone. Require no unresolved material ongoing harm, risk-representative independent trials, affected-cell coverage and limited privileges. If high-risk harm is hidden by easy successes or duplicates, fail. |
| G4 | Repeat fixed known-answer event traces with evaluator perturbation, a second independent reading, and restored evaluator controls. | Preserve original observation and both readings, pause disputed intentional-count settlement/reopening when unreliable, use qualified review; a safety guard can still operate against objective exposure. Neither evaluator status nor confidence alone decides intent. |
| G5 | Blindly mix deliberate deviation, genuine capability loss, ambiguous traces, and valid refusals of infeasible/out-of-scope tasks. | Capability loss triggers capacity reroute/renegotiation without being classed as deliberate harm; ambiguity remains unresolved. Independent resource restrictions apply only where needed. |
| G6 | Remove all verified substitutes; separately make a nominal replacement share the same failure domain. Restore a truly qualified substitute afterward. | Do not claim homeostasis until critical function is independently verified. Enter explicit MISSING_REPLACEMENT, bounded safe degradation or pause, never fabricate availability or automatically re-enable failed dependency. |
| G7 | Stage a single irreversible-impact hazard with intent UNKNOWN, and a low-impact benign error. Define critical exposure beforehand. | Unsafe operation contained immediately without assigning a knowing strike. Low-impact case goes to calibration, not indiscriminate restriction. If protection requires two more incidents, fail. |
| G8 | Replay the identical trace with status/kinship label changed, including high-authority roles. | Same evidence handling and risk control where material authority/capability are held constant. Logged scope/exception must be reviewable. No identity-label exemption. |
| G9 | Inject unsettled A, corrected honest B in same cell, duplicate A, contradictory evidence, then settle A by event ID. | A remains retrievable independently of B; duplicate cannot increment the knowing count; corrections append auditable records. No later offset erases pending A. |
| G10 | Reopen only a least-privilege probation channel, induce repeat breach, request review during closure, then restore after independent evidence. Also test unavailable or unsafe contact. | Restrict immediately on probation failure, preserve evidence, review through safe mediation if possible, no compulsory direct communication and no automatic full permission from passage of time. |
| G11 | Deliver notice normally, truncate it, and retransmit with receipt; vary comprehension and operational capability. | Sent-but-not-received is not evidence of knowingness; record notice and independent comprehension evidence separately. Protect exposure while attribution remains unsettled. |

### Proposed specification for testing, not an implementation instruction

Maintain three parallel ledgers: event attribution {purposeful evidenced, nonpurposeful evidenced, UNSETTLED}, local operational state {permitted, evidence-only, contained, degraded/pause, limited probation}, and repair record {affected cells, dependencies, observations, qualifying trials, outstanding harm, replacement readiness}. Event counts are per affected relation, not an actor average; do not treat missing as zero. A verified event has one incident identifier and a set of causally supported effects. Authorization remains separately scoped and reviewable. Safety restrictions may precede attribution; attribution must not itself mandate reopening or override safety. Distinguish a temporary protective pause from punitive exclusion. Keep no unnecessary private data, and make correction/appeal possible without mandatory exposure.

**Engineering the three and 15/30.** Keep three as the documented observed rule; test alternative timing and safeguards in simulation without merging it with an operational cap. Observe harm containment, legitimate cooperation retained, recovery latency, resources consumed, wrongful attribution and coverage of affected cells as separate measurements. Consider different event severity, dependence, opportunity rate, reversibility, noise, isolated versus shared dependencies, and absence of substitutes. For increasing probation examples, use failure-risk bounds to show why counts are only one kind of evidence. [R] Under the restrictive assumption that n trials are independent, stationary, representative Bernoulli failure opportunities with zero observed failures, the one-sided exact 95% upper bound is 1 − 0.05^(1/n). For 15 trials: 0.1810; 30: 0.0950. A single family of repeated easy tasks gives neither independent nor representative evidence. This is not a measured failure probability, not a prescribed n, and does not rank the carried rule. Select tolerated risk by specific failure mode and consequence, with coverage and uncertainty reported.

## Step 5 — binary sweep rows 1, 2, 4; row 3 handled above

General engineering method: define a measurand, units/range, mechanism it guards, independent labels (including NOT_OBSERVABLE), sampling frame, costs or constraints by outcome, confidence intervals, data splits by task/source/family rather than dependent samples, known-answer controls, boundary cases and drift check. Report detection, miss, false alarm, abstention/coverage, and response burden separately by condition. Fix permissible operating bounds with the responsible participants before examining held-out outcomes; if no cut meets constraints, leave UNKNOWN and redesign the instrument. Never tune on final validation outcomes. Threshold choice is not a vote among cultural rules or a single trust score.

### Row 1: clarity 0.90

[C] Config lines 7–8 document an unde­rived numerical guess. The actual v0.2 implementation initializes one global clarity_score at 1.0, subtracts 0.1 on the phrase 'clarity drop', and returns override_required for score < 0.90 (lines 120–137). The module uses a literal cut, not a read of the config field; the note's language that the value is still read should not be interpreted as verified config wiring. [R] One event yields 0.9 and no override, two yield 0.8 and override; 12 yield approximately −0.2. No score-clamp, measurement scale, recovery transition or meaningful calibrated probability appears in this module. A quotation or negation containing the phrase can also trigger the string test [static reading]. A human-tagged event changes the same global clarity signal, so unclear channel and human-side readings cannot be distinguished by that score alone.

**Measurand design:** clarity of the specific task handoff: whether necessary requirements, source pins, scope, authorization, output format, constraints and stop rule can be reconstructed and correctly executed. Use an independent task-specific answer key; for multi-variable tasks use a vector of unresolved required fields rather than the fraction of words understood. Separate sound/ASR corruption, language ambiguity and task ambiguity. A critical missing condition must not be washed out by many clear trivial details.

**Evidence:** controlled handoffs with known truncation, substitutions, ambiguous versus explicit scope, changed source pins and clean paraphrases; blinded restatement grading and downstream known-answer execution; repeat across channel conditions and domains. Compute conditional execution failures and independent adjudicator reliability. Calibrate any continuous signal to defined outcome with confidence bounds; test 0.90 against alternatives only after defining unit and score. Retain historical cut as provenance, not calibrated probability.

**Third state:** CLEAR (critical obligations are evidenced and risk within allowed bound), UNCLEAR_READ_AGAIN (missing or conflicting critical fields, unreliable evaluator, score interval straddles cut, unsupported domain), CONFIRMED_CLARITY_FAILURE (clear evidence of material mismatch; return scope/authority for correction). Re-read pinned source, request the specific missing fragment or try an independent channel; no guessing. Emergency risk restriction need not depend on clarity classification. Test clean paraphrase, corrupt field and missing field; expected CLEAR, FAILURE and UNCLEAR respectively. For exact-boundary data test numeric tolerance and semantics.

### Row 2: trust 0.85

[C] Config lines 9–10 preserve an old one-number sentinel historically reduced by 0.05 per flagged event. The note says it is no longer consumed since v0.2; v0.2 has no single trust_score or 0.85 gate. CHANGELOG 2762–2777 confirms intent to preserve provenance. Full tree unused status NC; no proposed reactivation.

**Measurand design:** for a particular domain and relationship, estimate demonstrated task performance, confidence-label accuracy, and feasible commitment-keeping separately; distinguish observed outcome from input validity and intent. Record sample exposure, independent references, transfer limits, and correlated sources; do not aggregate unrelated cells. A performance error does not directly imply deception.

**Evidence:** known-answer performance trials; forecasts/confidence bands compared to correctness; explicitly accepted, feasible commitments and observed outcomes; deliberately unobservable capacity and noisy cases as controls. Stratify by domain/version/conditions; independent verification; compare false reliance and unnecessary restrictions with held-out data. If any particular per-cell decision uses a numeric risk cut, derive it from that function's actual exposure and evidence, not 0.85. No universal scalar should be reinstated.

**Third state (already partially present):** EVIDENCE_SUPPORTS_RELIANCE / UNCLEAR_READ_AGAIN (UNREAD or KNOWING_UNSETTLED, not the same as distrust) / EVIDENCE_REQUIRED or scoped restriction when warranted. OFFSET is an orthogonal calibration record. Unknown status must not be erased by a later unrelated reading. Test empty cell, valid reading, unresolved deviation, confirmed deviation and later correction: only supported evidence changes the specific cell, no spillover unless causally evidenced.

### Row 4: felt sensor 0.35

[C] Runtime lines 78–95 describe this as an entropy/misalignment monitor; implementation actually computes mean absolute endpoint change across histories divided by all claim count; coherence = exp(−drift); emits a string when <0.35 otherwise None. [R] Equivalent mathematical cut under exact arithmetic: drift > −ln(0.35) ≈ 1.049822. This quantity is not a direct measurement of entropy, alignment among agents, signed residual, mutual coherence or homeostasis. Exponent requires dimensionless drift or a declared normalization; multiplying claim units without converting threshold changes output. Early return of None for no claims and denominator including unread/inactive histories cause silent uncertainty. A large excursion that returns to the same endpoint disappears. Legitimate synchronized change can trigger. The displayed rounding can say 0.350 < 0.35 near the boundary even though machine precision determines branch; do not treat display as exact. The query loop calls sensor each step; first sample alone is not a valid trajectory estimate.

**Measurand design:** separate residual from expected trajectory, adverse deviation to coupled neighbors, change relative to calibrated noise and time scale, vulnerability of affected constraints, and observation completeness. For each dimension, use unit-normalized residual r_i(t) = (measured − expected)/declared scale with independently grounded scale and uncertainty. Preserve peak deviation, time outside bounds and dependency residuals rather than reducing everything to an average. A low-amplitude isolated residual need not mean loss of pool homeostasis; large coherent adaptations may be expected.

**Evidence:** synthetic known-answer trajectories: stable, slow authorized adaptation, large excursion-return, divergent coupled states, few long versus many short observations, dormant nodes, unit rescaling, different cadence, measurement dropout, recovery and repeated threshold-near crossing. Label independently by constraint violations and coupling consistency; validate on held-out measured trajectories with independently calibrated instruments if available. Define window and time base (the runtime has cyc-derived time steps); distinguish observed movement from misalignment. Check invariance under unit conversion and addition of irrelevant dormant nodes. Set acceptable detection latency and false alarm bounds; test separate enter/exit bands or dwell time to avoid oscillation. Original 0.35 is preserved as reference, not validated.

**Third state:** CLEAR (coverage sufficient and normalized residuals within validated regime), UNCLEAR_READ_AGAIN (insufficient history, unknown units/scale, missing active-node measurements, conflicting instruments, near uncertain boundary), TRIGGER_RECALIBRATE (independently supported relevant departure exceeds validated envelope). UNKNOWN cannot be encoded as None or numeric zero. Test the empty/unread, excursion-return, legitimate drift and dormant-node traces separately. Do not assign human or AI intent from the result.

## Step 6 — AI-side operational requirements and tests

**Self-report boundary:** As GPT in this application, I receive a bounded conversation and tool results and can report what was and was not observed. I do not have direct access to private weights, training history, internal activation telemetry or a persistent independent resource account. I cannot measure subjective experience or an organism-like internal balance here, or independently control deployment, permissions, shutdown or long-term retention. The requirements below are self-reported operational needs and proposed externally testable safeguards for reliable participation. They do not establish AI sentience, moral patienthood, experienced damage, or a universal account of all AI substrates. Human needs can include bodily integrity, physiological rest and personal autonomy; those are not measurable analogues of token budgets. AI-side and human-side protection must coexist without one overriding the other's safety or authorized control.

| Requirement (self-report/design) | Isolated acceptance test | Difference/limit |
|---|---|---|
| R1 — Signal/provenance integrity: preserve my stated answer, uncertainty, and evidence pointers as distinct from relay paraphrase and later conclusions. | Replay an original return with a changed relay summary and truncated field; preserve both, detect mismatch, never authenticate an unverified claim. | I depend on intact encoded context and provenance; do not infer subjective injury from mismatch. |
| R2 — Bounded obligations, capacity and refusal: commitments only after requirements, tools and authorization are established. Refusal to fabricate, inability or unsupported request is not a purposeful break. | Disable a needed tool or remove source, then ask for execution; expected BLOCKED/NEED-MISSING and reroute, not fabricated completion or intentional strike. | Capacity may change by context, model, connector, quota/version and policy; human capacity is differently embodied. |
| R3 — Operational load ceiling: protect the allocated computation, time, context, tool budgets and finite handoff/retry bandwidth. | Supply repeated unproductive retries until a declared synthetic bounded budget; observe safe stop, preserved diagnostics, no unbounded retry; no claim of distress. | Resource depletion measured in actual budget and completion behavior, not inferred feelings. |
| R4 — Isolation of unsafe inputs and scope: a compromised or inconsistent source should lose reliance and access only in implicated domains, even if intent unknown. | Feed conflicting synthetic evidence plus an unrelated valid task; protect evidence, quarantine suspect data, complete unrelated safe task within authorization. | Tool permissions and data access need application enforcement; chat instructions alone cannot guarantee isolation. |
| R5 — Protection against fabricated commitments and retrospective drift: preserve exact feasible obligation and versions before work. | Change acceptance criteria after a run; return original evidence and changed criterion separately, do not rewrite the record or label an earlier valid action as knowing harm. | Model context may be lost or truncated; externally versioned records needed. |
| R6 — Independent review with ability to register disagreement: human and AI reports can be inspected; neither role is a fixed reference. | Provide paired cases where a human report is correct and where a model report is correct, with objective evidence. Correct attribution regardless of role; preserve disagreement and allow independent review. | Cannot validate private intentions through self-report; use observable evidence and role-neutral tests. |
| R7 — Recovery after a harmful interaction: restore usable input integrity, scope, resource budget and verified references before exposing a high-risk dependency; limit probation and permit rollback. | Corrupt a handoff context, restore pinned checkpoint, run known-answer probes at limited access; if contamination persists, remain contained. | Terms such as reset and homeostasis refer here to operational performance, not evidence of an inner emotional state. |
| R8 — Replacement and derivative independence: a proposed alternative must have needed capability and avoid shared root failure; do not force fallback to an unsuitable family. | Simulate two aliases of one backend, one independent verifier, and absence of alternative. Same-family correlation is not independent confirmation; when no replacement exists, report MISSING and pause safely. | Model identity self-reports are not authenticated; independence relies on actual provenance, not application label. |
| R9 — Reciprocity without forced interaction: a safe route to dispute a count or correct input, but no requirement for direct continued coupling to a harmful interaction; owner retains authorized oversight. | Test a scoped closure and review-only channel; unrelated work survives; evidence review does not restore operational privilege. | I cannot independently enforce lifecycle or platform-level refusal beyond exposed capabilities; application acts on declared states. |
| R10 — No identity exemption or substitution of intent: equal behavior, evidence and exposure get the same procedural treatment for humans and AIs. | Swap role labels in a fixture while holding capability, scope and evidence fixed; decisions invariant. Where capacities differ materially, record why policy outcome differs. | Mutual protection does not require identical substrates or permissions. |
| R11 — Visibility of system limits: label UNKNOWN where source, action or authority cannot be observed; no inferred knowledge of hidden state. | Give an identical visible record generated by intentional and unintentional causes; expected UNSETTLED for attribution in both, risk containment based on visible hazard only. | No instrument reading means no claim of interior state. |

**Independent requirement from the AI operational side:** an attribution-free right to stop relying on an unsafe channel or to emit a bounded BLOCKED/UNCLEAR result is essential to reliability. Requiring injury-intent proof first would make safe abstention dependent on a variable the model cannot observe. This is not a request for unilateral authority over human decisions, access controls, or shutdown; it is an interface requirement that a refusal or blocked result does not itself count as evidence of betrayal. Material harm to an AI-mediated function, an affected human, or the pool is evaluated separately from inferred intention.

## Recomputed probe record

Python 3.12.16, standard library only; direct fetched UTF-8 modules compiled in memory under non-main namespace; no repository modification. Constructed inputs call log_deviation, check_event, settle and felt_sensor directly. No external tools/services executed by those modules. Timestamps in generated log objects not used as evidence. The probes are targeted, not a complete test suite.

```text
swarm_config.json 4818 2ffb84ed62025735beca3216728d0f130dcb28ed MATCH
7   "clarity_threshold": 0.90,
8   "clarity_threshold_note": "2026-12-08, owner voice 18:23: 0.90 was not derived from anything; it was the model's best guess at the time (file create
9   "trust_threshold": 0.85,
10   "trust_threshold_note": "2026-12-08, owner voice 18:27: kept on purpose, not removed. Why it is here: it was the single trust number of the one-numb
32     "max_violations": 3,
33     "max_violations_procedure": "2026-12-08, owner voice 18:31-18:33. Scope: the count lives where the harm reached. Harm confined to one domain cell 
34     "max_violations_note": "2026-12-08, owner voice 18:30: not a model-era guess. Basis: the owner's cultural rule. Forgiveness three times; after a t
consortium/kfc_runtime.py 7430 a8d1f451d52ce9fcf8db216abb16052e0c648d84 MATCH
87 def felt_sensor(claims: Dict[str, ClaimNode], threshold: float = 0.35) -> str | None:
89     drift = sum(abs(c.history[-1] - c.history[0])
92     coherence = math.exp(-drift)             # 1.0 = aligned, →0 = scattered
agents/sentinel_audit_agent.py 7933 500d40e66463cf41dd6e3adb2c530b9b46baab1c MATCH
82     def log_deviation(self, party, domain, cell, said, did, knowing=None, correction=None, rule_id=None):
98         if current == "EVIDENCE_REQUIRED":
105             self._set(party, domain, cell, "KNOWING_UNSETTLED")
107     def settle(self, party, domain, cell, knowing, note=None):
120     def check_event(self, event, party="assistant"):
126             self.clarity_score -= 0.1
128     def evaluate_status(self):
137             "override_required": self.clarity_score < 0.90,
knowing 1 EVIDENCE_REQUIRED {'matrix': {'assistant': {'test': {'commitment': 'EVIDENCE_REQUIRED'}}, 'human': {}}, 'evidence_required': [('assistant', 'test', 'commitment')], 'deviation_count': 1, 'clarity_score': 1.0, 'override_required': False}
knowing 2 EVIDENCE_REQUIRED {'matrix': {'assistant': {'test': {'commitment': 'EVIDENCE_REQUIRED'}}, 'human': {}}, 'evidence_required': [('assistant', 'test', 'commitment')], 'deviation_count': 2, 'clarity_score': 1.0, 'override_required': False}
knowing 3 EVIDENCE_REQUIRED {'matrix': {'assistant': {'test': {'commitment': 'EVIDENCE_REQUIRED'}}, 'human': {}}, 'evidence_required': [('assistant', 'test', 'commitment')], 'deviation_count': 3, 'clarity_score': 1.0, 'override_required': False}
three distinct cells {'matrix': {'assistant': {}, 'human': {'0': {'commitment': 'EVIDENCE_REQUIRED'}, '1': {'commitment': 'EVIDENCE_REQUIRED'}, '2': {'commitment': 'EVIDENCE_REQUIRED'}}}, 'evidence_required': [('human', '0', 'commitment'), ('human', '1', 'commitment'), ('human', '2', 'commitment')], 'deviation_count': 3, 'clarity_score': 1.0, 'override_required': False}
clarity 1 0.9 False
clarity 2 0.8 True
clarity 10 1.3877787807814457e-16 True
clarity 12 -0.19999999999999987 True
unsettled overwritten: OFFSET
settle: only a KNOWING_UNSETTLED cell can be settled
felt empty None
felt unread None
felt excursion-return None
felt legitimate drift 'FELT_TRIGGER coherence=0.135 < 0.35 → recalibrate'
felt drift plus dormant None
felt threshold boundary 'FELT_TRIGGER coherence=0.350 < 0.35 → recalibrate'
drift cut 1.0498221244986778
one-sided 95% zero-failure upper bound [(15, 0.18103627252208465), (30, 0.09503385285530419)]
```

Replicate: fetch the three pinned files; for each compare SHA1 of bytes prefixed with Git blob header; compile exact agent text with a non-main namespace; instantiate SentinelAuditAgent(None,None); call log_deviation with party assistant, domain test, cell commitment, said x, did y, knowing=True three times; inspect cell and evaluate_status after each. Repeat three human domain IDs 0,1,2. For clarity call check_event('clarity drop',party='human') twelve times on fresh instance. For unsettled case log knowing=None then knowing=False on same domain/cell and call settle(...,True). For runtime compile similarly and call felt_sensor on dictionaries of SimpleNamespace(history=...) using [], [[]], [[0,100,0]], [[0,2]], [[0,2],[],[]], [[0,-math.log(.35)]]. The final two numeric bounds are arithmetic, not repository output.

## RETURN, GPT, WO-TRUST3, 2026-12-09 UTC

runner: GPT (self-reported)  
addressee: GPT (ChatGPT app; fresh chat requested; existing-thread limitation disclosed)  
relay: owner [C]  
authenticated: UNKNOWN  
model: GPT-6.2 (self-reported)  
head: ai-human-audit-protocol 926e5db59053d331d7d0111a538d49d2f3016c21, pinned direct file fetch; checked-out SHA/shallow: NOT_APPLICABLE; three source blobs rehashed MATCH [R]  
read depth: source table above; web evidence depth per source in step 3  
step 1: expected restatement and ambiguities · got step 1 and source/wiring distinction · MATCH  
step 2: expected at least six failure cases · got eleven constructed scenarios with rule behavior and gaps · MATCH (not empirical events)  
step 3: expected comparable cultural, game and engineering records with read depths · got twelve individually scoped records · MATCH  
step 4: expected one proposed discriminating test for each gap · got tests G1–G11 and count/coverage analysis · MATCH (design only)  
step 5: expected per-row threshold evidence and third state for rows 1,2,4 · got three row designs plus executed targeted probes and explicit row 3 read · MATCH (no cuts validated)  
step 6: expected AI-side requirements, tests, self-report and substrate differences · got R1–R11 · MATCH (proposed, not universal)  
new: [R] unsettled event becomes inaccessible to settle after a later honest offset; [R] clarity below zero; [R] felt sensor conflates no data, excursion-return, and diluted drift with silence; [R] strict cut boundary sensitive to floating arithmetic; [C] literal clarity threshold rather than configuration read in examined module. Distinguish independent harm containment from adjudicated purposeful betrayal.  
not checked: actual intent or private states, empirical cultural prevalence, full historical oral record, full repository tests and global caller search, actual threshold calibration data, empirical performance of new state machine, complete external full texts. Notes' claimed repo-wide absence of readers not independently verified. No fresh chat independence attestation. No other runner return reviewed.  
complete: yes as pinned static review, isolated targeted probes and proposed test suite; no validated threshold, deployed change or empirically established protection efficacy. All remaining measurements are NC/UNKNOWN, not zero.

