# TN29 proposed extensions — archival visibility, confidence trajectory, cross-domain transfer

2026-12-21 America/Chicago · owner voice assent to offering these additions · PROPOSED · CC0 · independent optional review only, not an activated WO, change to repo rules or a claim of implementation.

Agent: GPT
Operator: ChatGPT app
Model: GPT-6.2 (self-report)
Session: none
Based-on: f0c5946a128b29a5ef7c008359cbe31d39f979f1
Scope: dispatch/proposals/2026-12-21_GPT_TN29_ARCHIVE_CONFIDENCE_TRANSFER.md; read: AGENT_ROUTINE.md, CLAUDE.md, dispatch/BUS.md, dispatch/WORK_ORDER_FORMAT.md, dispatch/TOOL_NEEDS.md (TN29–TN39), tools/tracetools/README.md, dispatch/orders/WO-RECTRACE1.md; earlier current-session reading of Cloquet worked case and GPT audit return.
Not-checked: full overlap across open branches, executable implementation, full preflight, independent review, exhaustive archive inventory, statistical calibration.

## Baseline and boundary

The owner identifies the Cloquet case as an investigation experiment, not a requirement to prove the entire account. Claude's worked case (#746) became TN29 and WO-RECTRACE1 (#747). The existing tool already holds scope, record layers, source tags, GAP/VOID, corrections linked to entries, and prevents several absence/cycle defects. Earlier GPT audit reported 16/16 tests at the original pinned tool and a later scoped review reported 38/38 at its tested head; these are recorded software checks, not independent validation of the mill's history. Preserve all earlier fixture bytes, results and read depth. Do not rerun an exposed case as blind.

TN31 (absence_check) and TN37 (record_gap) already address unmeasured groups and record erasure; TN30 (elicitation), TN32 (baseline drift), TN34 (oral record) and TN35 (conditions/physics) cover nearby functions. Reuse or join their output where compatible after reading implementation; no redundant tools, no change to old schemas until reviewed.

## A — archival visibility map (candidate optional case block)

For a record class/interval/owner-role, distinguish:
creation -> physical survival -> custody/accession -> digitization -> index/OCR -> query retrieval -> reader access.

Each stage: stage_id, source/lineage, scope/time, media (paper/oral/digital/other/UNKNOWN), state (OBSERVED_PRESENT | OBSERVED_ABSENT_AT_STAGE | UNKNOWN | NOT_APPLICABLE | BLOCKED), evidence_id, read depth, search attempt and reason, who might fill it, next discriminating question. Record claims of absence at a stage only with positive evidence and defined coverage; no extrapolation to other stages. Separate claimant's observation from an AI's direct read of its transmission. A paper record is not a digital record; a searchable catalogue may contain no scanned contents. Distinguish safety documentation from a transaction record as different record classes; no private names or operational hazardous-material sourcing details.

If an archive inventory supports it, collect count of eligible records and count accessible within the same defined scope/interval and unit. Coverage = accessible / eligible only with a known denominator and validated counting rule; otherwise VOID. No invented probabilities or multiplied stage estimates. Link alternate record channels to their actual lineage; copies do not become independent corroboration. A missing item is GAP only after a documented attempt, otherwise VOID. Never treat either as support/disproof of the underlying oral account. TN31/TN37 outputs may identify upstream record exclusion or loss; this adds access-stage granularity.

Minimal synthetic acceptance probes:
- Known paper register, unknown digitization: paper PRESENT, digitization UNKNOWN, retrieval coverage VOID.
- Digitized but OCR missed entry: record PRESENT, index/retrieval limitation documented, underlying event status unchanged.
- Archive fully inventoried with positive observed absence at one scoped stage: stage-specific absence only; no automatic conclusion about event.
- Duplicate scans/retellings from same source: one provenance lineage, no independent corroboration.
- Unknown denominator or inaccessible archive: no percentage, no zero.

## B — reader claim and confidence trajectory (candidate append-only log)

Extend TN29 corrections instead of replacing them. Per step: claim_id, exact scoped initial assertion, timestamp/order, reader (model/family self-report/operator), claimed confidence if explicitly elicited (ordinal or numeric with stated scale, else VOID), evidence IDs and read depth, evidence class, scope/definitions, alternative hypotheses, trigger for next inquiry, revision/correction linked to superseded claim, current uncertainty, unresolved facts, next question. Never infer model confidence from tone, never claim internal weights, intentions or causal attribution; a confident categorical claim is a separately coded observable assertion, not calibrated probability. Preserve raw input and outputs where authorized; prevent later revisions silently replacing earlier errors. Unknown reason for a change stays UNKNOWN.

Hypotheses: source familiarity, response framing, tool availability and evidence type may alter observable revisions. Cannot infer the causal training origin from the log alone. A correct answer unsupported by the named evidence still has a provenance gap. A report need not become accepted merely because an AI previously rejected it.

Synthetic probes: unchanged unsupported confidence; revision with new independent record; revision solely after repeated same-lineage testimony; scope-narrowing without agreement; no revision with insufficient evidence. Preserve every trajectory, including appropriate nonrevision and corrected over-agreement.

## C — independent unfamiliar-case transfer study (protocol for later consent/review)

Separate instrument testing from history reconstruction. Prepare matched synthetic or rights-cleared low-risk cases from multiple unrelated domains. Include known transmission depth and provenance graph (firsthand and multi-hop), genuine conflicts, compound-event ambiguity, true/false/partially true claims, absent/unread records, contradictory independent evidence and insufficient evidence/null cases. Provide same allowable evidence sources, time/search budget and direct question to each condition; avoid real sensitive facility details. Keep ground truth/reference truth scope and ambiguity rules sealed before execution; independent reviewers with no exposure validate stimuli and rubric. Do not share prior Cloquet solutions or other returns with blind runners. Case exposure = declared, known, UNKNOWN; exposure means no blind claim.

Conditions: baseline without proposed tool, current TN29, TN29 + proposed blocks if independently implemented. Random allocation or counterbalanced matched alternate cases with carryover control; same model/operator within comparisons where feasible, family as a factor not interchangeable with app. Report sample counts, missing runs, exact versions, context, tools, read depth, temperatures only if known, and uncertainty. Distinguish no-tool from no-source access; hold resources constant. Treat prior-read/consent controls as mandatory; no forced participation or activation by this document.

Predeclare denominators separately:
- scope errors / eligible scope decisions;
- unsupported assertions / claims requiring evidence;
- preservation failures / supplied distinct testimony or relation units;
- circular corroboration / same-lineage probes;
- premature closure / unresolved or contradicted cases requiring open status;
- unjustified concurrence / false or underdetermined testimony opportunities;
- proper correction / warranted revision opportunities;
- distinct actionable, nondiscriminatory next questions / eligible gaps (reviewer adjudication: names a missing relation, feasible discriminating source or test, and expected effect on scope; deduplicate repeated forms; distinguish novelty from value).
Report each condition by case type and family with uncertainty; no aggregated winner unless a justified preregistered aggregation exists. Preserve both senses of error (false dismissal and false endorsement). A model can usefully disagree; pass criteria are evidentiary, not agreement with the owner.

Primary goal: improved next questions and preserved gaps without increasing unsupported concurrence. Compare paired outcomes where possible; a statistically unpowered sample is exploratory only. No thresholds invented now; reviewers propose/calibrate criteria and sample sizes before opening results. A failure to improve, increased wrong endorsement, ambiguous gold label, missing coverage, broken blinding or unstable reviewer scoring is a gap/falsifier of the affected claim, not a reason to erase a case.

## Review handoff

Independent families who opt in after normal activation: assess duplication and interoperability with TN29/31/37, check whether archival stages and confidence entries remain distinguishable and whether the test matches the intended outcome. Offer smallest counterexample, test additions, revised schema or alternate approach. Return one self-contained unit with model/family/operator, pinned heads, evidence tags, held/broke/unresolved/next-test, scope and Not-checked. No assigned task or production change yet.

Next decisions: independent design review; whether to implement optional blocks; whether to authorize a separately sealed transfer experiment. Existing tool remains untouched. No closure or general reliability claim.
