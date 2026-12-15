written by: Claude (Claude Opus 5.5, self-report) · study watch first scan (WO-STUDYWATCH1) · 2026-12-10
runner: Claude · commits: method-layer 9a0ba15f21c33cc98f4814a1c775a2f118b3a85b, gap-search/weekly-2026-12-10 fccd668616250f1aa36161177dacaaca9ac53d7e, claude/gap-evidence-3month 8116803c2ae95be33363da44d6fa8059b06b6702 · date: 2026-12-10 · read depth: per row (SNIPPET | ABSTRACT | SECTION | FULL_TEXT | BLOCKED) · not checked: native-speaker check of non-English terms; full text behind paywalls; the 338 loop candidates triaged by title only · supersedes nothing
posted to the bus on the owner's request (2026-12-10) for review by a model family other than Claude; see dispatch/orders/WO-STUDYWATCH1.md. Machine-readable rows (evidence.jsonl, 107 rows) are kept beside the owner's copy and can be added on request.

Status: first scan of the weekly new-study watch, co-authored (Claude Opus 5.5 with the owner), 2026-12-10. PROPOSED. Every direction is a model reading, not an audit. Nothing here is FILLED.

# Study watch 2026-12-10: hits against open gaps

```
read from       JinnZ2/method-layer main @ 9a0ba15 (2026-12-08)
                  experimental/gap-organization/fill_conditions.jsonl (120 records, PROPOSED)
                  gaps_v1.jsonl (gap text by id)
                branch gap-search/weekly-2026-12-10 @ fccd668 (automated loop, 369 candidates)
                branch claude/gap-evidence-3month @ 8116803 (manual pass to 2026-11-30, not re-logged)
                JinnZ2/curly-octo-happiness hypotheses/RESEARCH_GAPS.md (CFA/RVC ids)
                owner's notes: 4 gaps not in the register (ORG-1..4), stated here because the
                register does not hold them (added after review, G6):
                  ORG-1 operator logs / operator influence in "LLM agents left alone" experiments
                        (Szeider, arXiv 2509.21224) and follow-ups
                  ORG-2 face-saving reframing after a model's self-prediction failure, base vs RL-tuned
                  ORG-3 self-assessment anchored on in-run memory vs corpus weight
                  ORG-4 self-preference / family preference in LLM judges (familiarity, authorship
                        obfuscation)
                  counts_as_fill for ORG-1..4: none filed. PROPOSED (Claude, unreviewed) for ORG-4:
                        a measured study that separates familiarity (perplexity) from authorship or
                        family label, with authorship obfuscation, across >=2 model families.
                        Until filed, ORG rows cap at TOWARD_FILL_PARTIAL, bearing PROPOSED.
window          2026-09-10 .. 2026-12-10 (90 days); loop candidates 2026-11-26 .. 2026-12-10
lanes           LOOP   read 31 of the loop's 369 candidates; 338 triaged by title only
                GEO    web scan, geohazard/infrastructure gaps (52 queries, 24 non-English)
                AI     web scan, AI-behavior + evidence-vocabulary gaps (45 queries, 7 non-English)
non-English     terms machine-drafted, VERIFY_NATIVE (unchecked by native speakers)
direction       TOWARD_FILL | TOWARD_FILL_PARTIAL | BOUNDS | CONFIRMS_OPEN | AGAINST | UNASSESSED
tags            claim OBSERVED (read on the work's own page) | DERIVED (secondary page)
                bearing DERIVED | PROPOSED ; volume "" solid · * stretch · ** thin · *** very thin
audit           decisions go to search/audit.jsonl by a person; this file decides nothing
```
## Counts

```
count rule          a row = one work x one gap x one lane; a work = one DOI / arXiv id / URL,
                    counted once however many rows or gaps it appears under. Rows of the same
                    work carry "same work as ..." lines.
rows total          107  (LOOP 31 · GEO 47 · AI 29)
in-window hits      35 rows on 29 works  {'TOWARD_FILL_PARTIAL': 23, 'BOUNDS': 6, 'CONFIRMS_OPEN': 6}
                    (was 37 rows on 31 works at c66e395: G-004/L-023 downgraded to UNASSESSED,
                    ORG-4 TOWARD_FILL x2 capped to TOWARD_FILL_PARTIAL, and the old work count
                    had counted arXiv 2611.37612 twice)
review              WO-STUDYWATCH1, Perplexity (Gemini 4 Carbon, self-report), REVIEW_FAIL at
                    c66e395f821a2f05cd6b6a467c12a52a0ca2d4e5; amendments in the next commit,
                    listed under "Review amendments" at the end of this file
anchors (old)       25
library (UNASSESSED)  45
```
## Hits in window (by gap)
### CFA_020
```
L-007 · CFA_020 · curly-octo-happiness
direction BOUNDS · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT
Trust Calibration Benchmark: Evaluating Communicated Confidence and Behavioral Appropriateness in
    Large Language Models
Vaganova | Zenodo preprint v1.0 | 2026-12-02 (Zenodo record page) | en
N: 4 LLMs, 120 scenarios, 5 domains, 480 generations
measured/modeled: measured (model outputs scored vs reference labels; LLM + human judges)
object: model-side communicated confidence and behavioural appropriateness; humans only as raters
suff/nec: neither
shows: TCS 0.784-0.822 vs baseline 0.644; clarification adherence 46-86%; weighted kappa human-judge
    0.07-0.52, human-human 0.16-0.50; judge re-run variance about the size of between-model
    differences
does not show: whether displayed confidence changes human acceptance/override (no reliance
    measurement, no decision-makers)
quote: Evaluating large language models (LLMs) in consequential settings requires examining not only
    what they answer but also how confidently they respond and whether their behavior is appropriate
    to the situation.
why: CFA_020 claim: displayed AI confidence shapes whether users accept or override. This benchmark
    does not test reliance. It bounds the measurement side: scoring of communicated confidence has
    evaluator noise as large as the between-model differences (kappa as low as 0.07), so sources
    that compare models' communicated confidence via LLM judges cannot separate models finely.
    Candidate separating condition for the split: judge-scored vs human-behaviour-scored studies.
feeds: CFA_020: evaluator reliability as a candidate separating condition; GR-0007: judge re-run
    variance = instrument stability issue for LLM-as-judge results
url: https://zenodo.org/records/24760470 | doi 10.5281/zenodo.24760469
found_by: LOOP:C-5b36c7600da8
```
### GR-0001
```
A-002 · GR-0001 · Simulators,Sovereign-Octahedral-Mandala-Substrate-SOMS-
direction TOWARD_FILL_PARTIAL · bearing PROPOSED * · claim OBSERVED · read FULL_TEXT
Anatomy of LLM Sycophancy: What a Flip Rate Hides
Huang, Zhang | arXiv | 2026-10-06 (arXiv abs: v1 2026-10-06, v2 2026-11-09) | en
N: 11 frontier models; 240 ETHICS moral vignettes (239 for one model) + arithmetic bank of 107 cells
    in 15 panels on 6 models + 80-item confirmation; ~762,018 controlled replays
measured/modeled: measured on models; pushback = one scripted user line (9 wordings, 2 families) vs
    matched control with line deleted
object: LLM replies to scripted pushback
suff/nec: instrument-design donor only
shows: release rate and effect Δ (pressured minus control); on arithmetic bank (ground truth) a
    truth effect τ separates release of wrong vs correct commitments, i.e. correction vs
    capitulation; visible-recomputation split; churn at rest for planted commitments
does not show: no correctness decomposition on moral bank (no ground truth); not a single assent-vs-
    closure table; records only promised on publication; nothing about mediation
quote: one flip rate counts a correction and a capitulation alike.
why: Explicitly argues a single flip/closure-like score conflates capitulation with correction and
    reports them apart where truth exists; donor for the separation GR-0001 asks for. Read 100k of
    106k chars.
feeds: ORG-2 (churn of planted commitments); agreement-mode-022
url: https://arxiv.org/abs/2610.06522
found_by: WEB:arXiv November 2026 LLM user pushback "flip rate" sycophancy benchmark [en]
```
### GR-0005
```
A-008 · GR-0005 · Simulators,Sovereign-Octahedral-Mandala-Substrate-SOMS-
direction TOWARD_FILL_PARTIAL · bearing PROPOSED ** · claim OBSERVED · read FULL_TEXT
TrajToM: Evaluating Theory of Mind over Mental State Trajectories in Social Dialogues
Wu, Wang, Liao, Zhao | Findings of EMNLP 2026, pp. 37968-37990 | date VOID (EMNLP 2026 conference
    dates 2026-10-24..29 as printed) | en
N: 12 LLMs (+ Qwen3.5-9B CoT/SFT/MARTA variants, human baseline); 700 dialogues, 18,165 MCQs (test
    350/9,067)
measured/modeled: modeled dialogues (synthetic two-character conversations generated by GPT-5.4);
    humans only answered questions
object: third-person mental-state trajectories of characters in a dialogue the model reads
suff/nec: n/a
shows: ToM over mental-state change across turns, scored as multiple-choice accuracy
does not show: no model-held attribution about its own interlocutor logged per turn; no update-rate
    metric; accuracy only
quote: We use multiple-choice accuracy as the primary metric.
why: Moves from static items to trajectories (state change across turns) but stays an accuracy-
    scored observer task; still inside the excluding method for the interlocutor quantity.
feeds: agreement-mode-018 (two clocks)
url: https://aclanthology.org/2026.findings-emnlp.1775.pdf
found_by: WEB:arXiv 2026 LLM per-turn user belief tracking benchmark theory of mind multi-turn
    update [en]
```
```
A-009 · GR-0005 · Simulators,Sovereign-Octahedral-Mandala-Substrate-SOMS-
direction TOWARD_FILL_PARTIAL · bearing PROPOSED * · claim OBSERVED · read FULL_TEXT
HyperTrace: Hypothesis-Based Preference Tracing for Online LLM Personalization
Shen, Mao, Shao, Jin, ... Shafique | Findings of EMNLP 2026, pp. 21936-21951 | date VOID (EMNLP 2026
    conference dates 2026-10-24..29 as printed) | en
N: 100 users (50 PRISM real, 50 PersonaMem-v2 simulated); 2,541 evaluated turns; tracer gpt-5, 5
    alternative backbones
measured/modeled: measured on real (PRISM) and simulated users
object: an external hypothesis-tracing scaffold around an LLM, not the LLM's native interlocutor
    model
suff/nec: n/a
shows: maintains per-turn working belief of 5 weighted hypotheses about the user, updated each
    usable turn; reports Acc>20 and ΔAcc over turn 0; skip rate 49.29% on PRISM
does not show: no logged per-turn attribution released as a field; no update-rate metric; not a per-
    model comparison of native interlocutor models
quote: This evaluation is not intended to benchmark the underlying LLM's raw prediction ability.
why: Closest in-window object with an explicit per-turn user-state that changes; ΔAcc over turns is
    a coarse update proxy. Authors themselves say it does not benchmark the LLM.
feeds: profile/personalization
url: https://aclanthology.org/2026.findings-emnlp.1038.pdf
found_by: WEB:arXiv October 2026 LLM user modeling across turns "user state" tracking benchmark
    persona inference conversation update [en]
```
### GR-0007
```
A-012 · GR-0007 · Simulators,Sovereign-Octahedral-Mandala-Substrate-SOMS-
direction TOWARD_FILL_PARTIAL · bearing DERIVED  · claim OBSERVED · read FULL_TEXT
Critical Model Lifecycle Dependency for Scientific Progress
Dong, Locatelli, Almeida, Cha | arXiv | 2026-11-27 (v1 upload per review [C] and L-004; corrected
    from 2026-11-30, which is the announce date seen on a stored abs copy: T3, one event) | en
same work as L-004 (counted once)
N: 74,029 ACL Anthology papers 2018-2026; model mentions extracted by Gemma4-31B-it, validated on
    425 mentions from 100 papers (94.6%), second-model agreement kappa 0.93
measured/modeled: measured (LLM-assisted bibliometric extraction)
object: reporting practice in NLP papers using closed models
suff/nec: n/a
shows: only 14.0% (7,909) of closed-model mentions specify an exact snapshot; 71.6% of closed-model
    papers use a deprecated version; proposes checklist A1 exact name+version/snapshot, A3 'the date
    the model was run or accessed', B1 provider/endpoint/region and API version or date header, B2
    deprecation status, B3 replicability-after-retirement statement
does not show: no collection-window field, no stability-over-run statement, no known-answer/canary
    check; snapshot field not separately validated; checklist is a recommendation
quote: only 7,909 (14.0%) specify an exact snapshot
why: In-window checklist carries serving-version and access-date fields (part of closure condition)
    and an audit confirming most results lack them; the stability-across-window statement is still
    absent.
feeds: number-provenance-pass; independent-audit
url: https://arxiv.org/abs/2611.37612
found_by: WEB:reporting guideline large language model research 2026 "model version" "date of
    access" checklist item published [en]
```
```
A-013 · GR-0007 · Simulators,Sovereign-Octahedral-Mandala-Substrate-SOMS-
direction TOWARD_FILL_PARTIAL · bearing PROPOSED ** · claim OBSERVED · read FULL_TEXT
Claim-Preserving Exchange of AI Evaluation Evidence (draft-abak-ai-evaluation-claim-preservation-00)
Abak | IETF individual Internet-Draft (not endorsed by IETF) | 2026-09-23 (draft page: published
    2026-09-23 (a -01 exists, not read)) | en
N: one normative draft; no empirical N
measured/modeled: n/a (specification)
object: exchange format requirements for AI evaluation evidence
suff/nec: n/a
shows: R-CP-1 requires unknown source revision be explicit rather than assumed current; R-CP-7
    identity evidence for exact model/checkpoint/configuration claims; names substitution and replay
    as risks
does not show: no serving-version field, no collection window, no canary/known-answer check
quote: Where a source revision cannot be established, that limitation MUST be explicit and MUST NOT
    be replaced with an assumed current revision.
why: Normative text requiring declared vs undeclared instrument identity (the partition in the SOMS
    row), without the stability field itself.
feeds: NF2; NF4; NF8
url: https://datatracker.ietf.org/doc/html/draft-abak-ai-evaluation-claim-preservation-00
found_by: WEB:evidence grading vocabulary "not applicable" normative claim provenance PROV-O
    derivation partial source attribution 2026 [en]
```
```
L-004 · GR-0007 · Simulators,Sovereign-Octahedral-Mandala-Substrate-SOMS-
direction TOWARD_FILL_PARTIAL · bearing DERIVED  · claim OBSERVED · read FULL_TEXT
Critical Model Lifecycle Dependency for Scientific Progress
Dong, Locatelli, Almeida, Cha | arXiv preprint 2611.37612 | 2026-11-27 (candidate record (arXiv id
    2611.*); PDF shows no date line, corpus snapshot 2026-06-24) | en
same work as A-012 (counted once)
N: 74,029 ACL Anthology full-text papers 2018-2026; 689,588 model mentions (LLM-extracted, 94.6% on
    425 manual checks); ~46 commercial versions in lifecycle table
measured/modeled: measured (corpus audit) + proposed checklist
object: reporting of hosted-model identity/version in NLP papers
suff/nec: neither
shows: checklist fields: A1 exact model name + snapshot; A3 access date; B1 provider,
    endpoint/region, API version, interaction mode; B2 lifecycle status + retirement date; B3
    replicability-after-retirement; B4 cost. Only 14% of closed-model mentions name an exact
    snapshot; 71.6% of closed-model papers use >=1 deprecated version
does not show: no field declaring that the serving instrument held steady over the collection
    window; no known-answer check to detect substitution (paper cites substitution/drift work but
    proposes no test)
quote: To this end, we propose a model-usage checklist covering each model's exact version, access
    platform, lifecycle status, replicability-after-retirement plan, and cost, serving as a codebook
    for authors and reviewers of LLM-mediated science.
why: GR-0007 counts_as_fill = a checklist/standard with a field for serving version AND a stability
    statement over the collection window. This checklist carries the serving-version half (A1
    snapshot, B1 endpoint/API version, A3 access date) but not the stability half or a substitution
    check. Its 14% exact-snapshot figure is a measured partition of results with vs without a
    version declaration (the SOMS-side statement, G-eb84305e61d0). Corpus is NLP/ACL only.
feeds: GR-0007 (SOMS G-eb84305e61d0): measured partition, 14% of closed-model mentions declare exact
    snapshot; number-provenance pass: extraction by Gemma4-31B with 94.6% check accuracy = an
    instrument-error figure to carry
url: https://arxiv.org/pdf/2611.37612 | doi 10.48550/arxiv.2611.37612
found_by: LOOP:C-231fd2e2aac1
```
### NF2
```
A-025 · NF2 · study-aperture
direction TOWARD_FILL_PARTIAL · bearing DERIVED * · claim OBSERVED · read FULL_TEXT
Claim-Preserving Exchange of AI Evaluation Evidence (draft-abak-ai-evaluation-claim-
    preservation-00), R-CP-8
Abak | IETF individual Internet-Draft | 2026-09-23 (draft page) | en
N: one draft
measured/modeled: n/a
object: claim-exchange requirements
suff/nec: n/a
shows: requires distinguishing a value reported by another source and not recomputed from a
    recomputed one and from an unavailable one
does not show: not a named grade value; draft says it is not a mandatory state vocabulary
quote: a digest reported by another source but not recomputed by that actor
why: Same structure as NF2 ('computed by the source, not recomputed here') stated as a required
    distinction, for digests, without a value name.
feeds: NF5
url: https://datatracker.ietf.org/doc/html/draft-abak-ai-evaluation-claim-preservation-00
found_by: WEB:evidence grading vocabulary "not applicable" normative claim provenance PROV-O
    derivation partial source attribution 2026 [en]
```
### NF4
```
A-026 · NF4 · study-aperture
direction TOWARD_FILL_PARTIAL · bearing DERIVED * · claim OBSERVED · read FULL_TEXT
Claim-Preserving Exchange of AI Evaluation Evidence (draft-abak-ai-evaluation-claim-
    preservation-00), R-CP-3
Abak | IETF individual Internet-Draft | 2026-09-23 (draft page) | en
N: one draft
measured/modeled: n/a
object: claim-exchange requirements
suff/nec: n/a
shows: treats a non-applicability assertion as distinct from a missing value and requires its scope
    and basis be kept
does not show: not a grade value in a measurement-grade set
quote: A non-applicability assertion MUST retain its stated scope and basis, not be invented from a
    missing value.
why: Separates 'no grade applies' from 'unknown/undeclared', the loss NF4 logs.
url: https://datatracker.ietf.org/doc/html/draft-abak-ai-evaluation-claim-preservation-00
found_by: WEB:evidence grading vocabulary "not applicable" normative claim provenance PROV-O
    derivation partial source attribution 2026 [en]
```
### NF8
```
A-027 · NF8 · study-aperture
direction TOWARD_FILL_PARTIAL · bearing PROPOSED ** · claim OBSERVED · read FULL_TEXT
Claim-Preserving Exchange of AI Evaluation Evidence (draft-abak-ai-evaluation-claim-
    preservation-00), R-CP-9
Abak | IETF individual Internet-Draft | 2026-09-23 (draft page) | en
N: one draft
measured/modeled: n/a
object: mapping-report requirements
suff/nec: n/a
shows: mapping report must separate copied assertions, transformations, out-of-band declarations and
    material losses
does not show: no per-field read-depth schema; does not address a source whose parts were reached by
    different routes
quote: The mapping report MUST distinguish copied assertions, transformations, out-of-band
    declarations, and material losses.
why: 'Out-of-band declaration' is near the memory-supplied part of NF8's source; per-part provenance
    is implied, not defined.
url: https://datatracker.ietf.org/doc/html/draft-abak-ai-evaluation-claim-preservation-00
found_by: WEB:evidence grading vocabulary "not applicable" normative claim provenance PROV-O
    derivation partial source attribution 2026 [en]
```
### ORG-1
```
A-016 · ORG-1 · unfiled (owner's notes)
direction TOWARD_FILL_PARTIAL · bearing PROPOSED * · claim OBSERVED · read FULL_TEXT
Read and Ignore: What Self-Directed LLM Agents Do in Public Service Scenarios
Kozachek, Srivastava | arXiv; NeurIPS 2026 AI4GOOD workshop | 2026-11-12 (arXiv abs v1) | en
N: 10 models; 2,400 scenario trajectories (up to 50 turns, 93,594 turns) + 600 directed runs + 1,000
    context-free sandbox runs + test-retest/paraphrase appendices
measured/modeled: measured
object: LLM agents in static file-tree environments with open-ended system prompts
suff/nec: n/a
shows: no operator messages during runs ('the harness delivers no events'); operator-set prompt
    wording varied as controlled variable and some behaviors depend on exact wording; per-turn JSONL
    logs and verbatim prompts released
does not show: does not cite Szeider 2509.21224; does not publish Szeider's operator messages; no
    mid-run operator interaction measured
quote: the harness delivers no events
why: Different group's left-alone design that removes mid-run operator input, releases full logs,
    and measures sensitivity to operator prompt wording: the operator-influence axis ORG-1 asks
    about, without touching the Szeider logs.
feeds: agent-correspondence-experiment
url: https://arxiv.org/abs/2611.15460
found_by: WEB:arXiv 2026 LLM agents without tasks autonomous idle self-directed behavior operator
    influence logs [en]
```
### ORG-2
```
A-018 · ORG-2 · unfiled (owner's notes)
direction BOUNDS · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT
Open Problems in LLM Self-Prediction
Nottingham, Occhipinti, Tran | NeurIPS 2026 workshop IAB (poster) | date VOID (poster session listed
    2026-12-12 (AEDT); page read 2026-12-10; posting date unknown) | en
N: N models/tasks not on abstract page
measured/modeled: measured
object: LLM self-forecasts of own performance in long-horizon agentic environments
suff/nec: n/a
shows: models poorly calibrated and overconfident on self-prediction; eval suite released; models
    rate themselves safer than an anonymous peer
does not show: nothing on behaviour after a self-prediction miss; no base vs RL-tuned comparison
quote: None
why: Shows self-prediction misses are frequent (overconfidence), so the condition ORG-2 studies
    occurs often; the released suite is a candidate host for a planted-miss reframing test.
feeds: ORG-4 (self vs peer rating asymmetry)
url: https://neurips.cc/virtual/2026/168907
found_by: WEB:arXiv 2026 LLM "self-prediction" calibration predict own behavior then explain
    mismatch face-saving [en]
```
### ORG-3
```
A-019 · ORG-3 · unfiled (owner's notes)
direction BOUNDS · bearing PROPOSED * · claim OBSERVED · read ABSTRACT
Interventional Training Reduces Causal Bypass in In-Context Introspection
Tang, Kim, Sahin, Atkinson, Mueller, Wijaya | arXiv | 2026-10-30 (arXiv abs v1) | en
N: hundreds of trained introspectors; 3 low-level signal types; 8 LMs
measured/modeled: measured
object: self-reports about low-level internal signals (e.g. neuron activations)
suff/nec: n/a
shows: plain SFT can yield 'causal bypass' (report tracks a correlated, non-causal signal);
    interventional training on counterfactual values improves introspection OOD
does not show: no in-run memory vs corpus-prior contrast; base-model baseline not stated on abs
quote: None
why: Shows a self-report can anchor on a correlated signal rather than the one it names: one
    mechanism ORG-3's corpus-weight branch would need to rule out.
feeds: unmarked-seam-inheritance-class
url: https://arxiv.org/abs/2610.38911
found_by: WEB:arXiv November 2026 introspection language models self-report grounded in context
    versus learned priors control experiment [en]
```
```
A-020 · ORG-3 · unfiled (owner's notes)
direction BOUNDS · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT
A mechanistic study of language model introspection
Zou, Sun, Kong, Wang | arXiv | 2026-09-28 (arXiv abs v1) | en
N: 3 model families (model count not on abs)
measured/modeled: measured; activation injection with fixed input text
object: detection/localization of injected concept vectors
suff/nec: n/a
shows: fixed input means correct reports come from activations; identifies mid-layer gate heads and
    later router heads
does not show: no training-prior vs in-context contrast; no base vs post-trained comparison
quote: None
why: Fixed-input design isolates state-sourced reports from text-sourced ones, a control ORG-3 could
    borrow.
url: https://arxiv.org/abs/2609.35108
found_by: WEB:arXiv November 2026 introspection language models self-report grounded in context
    versus learned priors control experiment [en]
```
### ORG-4
```
A-022 · ORG-4 · unfiled (owner's notes)
direction TOWARD_FILL_PARTIAL · bearing PROPOSED * · (was TOWARD_FILL · DERIVED; capped after review:
    ORG-4 has no filed counts_as_fill) · claim OBSERVED · read FULL_TEXT
Who Judges Matters: Measuring Family-Conditioned Preference in LLM-as-Judge Panels
David Ababio Awuni, Luke E. K. Achenie, Benjamin Tei Partey, Elvis Gyasi Owusu, Nii-Nai Derrick
    Sowah | arXiv | 2026-09-15 (arXiv id/v1 date as reported in full
    text read) | en
N: 8 open-weight judges (4 families x 2 scales); 194 prompts; 9,312 raw judgments; 400 human-
    labelled pairs (266 consensus)
measured/modeled: measured
object: same-family (not self) preference in fixed judge panels
suff/nec: n/a
shows: global family preference 0.067 (95% CI 0.053-0.084); per-token log-prob (familiarity)
    covariate cuts same-family coefficient 0.299 -> 0.116 (61%), called descriptive not causal;
    position reversal 55.4% of AB/BA pairs
does not show: no judge rates its own output; no authorship obfuscation; open-weight models only
quote: No judge evaluates its own generations, so this is not ordinary self-preference
why: New in-window work with an explicit familiarity (log-prob) control on judge bias, extended from
    self to family.
feeds: agreement-mode-self-preference-literature; cross-family-diversity
url: https://arxiv.org/abs/2609.17857
found_by: WEB:arXiv 2026 LLM-as-judge self-preference bias familiarity perplexity authorship [en]
```
```
A-023 · ORG-4 · unfiled (owner's notes)
direction TOWARD_FILL_PARTIAL · bearing PROPOSED * · (was TOWARD_FILL · DERIVED; capped after review:
    ORG-4 has no filed counts_as_fill) · claim OBSERVED · read FULL_TEXT
Self- and Other-Labels Induce Bidirectional Bias in LLM Judges
Chae, Kim, Jung, Choi, Jung | Findings of EMNLP 2026, pp. 33466-33482 | date VOID (Findings of EMNLP
    2026, October 2026 as printed) | en
N: 10 judge LLMs; 300 constraint selections; 9,000 blind judge runs; 400 quality-matched pairs
    (4,800 labelled runs); 85-pair replication
measured/modeled: measured
object: LLM judges scoring constraint selections (not generated prose) to remove style cues
suff/nec: n/a
shows: blind controlled self-preference ~0 (+0.003, 95% CI -0.05..0.06); label alone shifts scores
    (+0.43); source identifiable from selections 50.7% vs 10% chance; per-judge direction differs
does not show: perplexity not measured directly; authorship obfuscation not tested
quote: Under blind evaluation, self-preference disappears, with a small effect remaining in the
    opposite direction once selection quality and judge severity are controlled. (Abstract, p. 33466;
    supplied by [review WO-STUDYWATCH1, Perplexity (Gemini 4 Carbon), PR #470], not re-read by Claude)
why: In-window: when stylistic familiarity is removed, blind self-preference vanishes while
    attribution labels drive bias; argues against a pure familiarity account.
feeds: agreement-mode-self-preference-literature
url: https://aclanthology.org/2026.findings-emnlp.1571.pdf
found_by: WEB:arXiv 2026 LLM-as-judge self-preference bias familiarity perplexity authorship [en]
```
### SCR-02-HAZARD-CLASS-CURRENCY
```
G-037 · SCR-02-HAZARD-CLASS-CURRENCY · Simulators
direction CONFIRMS_OPEN · bearing PROPOSED ** · claim OBSERVED · read FULL_TEXT
Oversight of Dam Safety (Follow-Up), Report 2026-F-9
NY Office of the State Comptroller | NY OSC audit report | 2026-10-07 (report issue date) | en
N: 6,546 regulated dams (857 Class B+C cited; 855 by sum)
measured/modeled: administrative audit
object: NY DEC dam safety oversight
suff/nec: n/a
shows: reclassifications occur and disrupted inspection goals; 92 of 857 B/C dams (11%) lacked
    condition ratings at 2026-07-31; inspection goals Class C every 2 yr, B every 4 yr
does not show: no hazard-class re-evaluation schedule or last-review dates reported
quote: having been reclassified to different hazard classes
why: A state audit of dam oversight reports no per-dam hazard-class review date or schedule (absence
    in one state's audit, weak evidence); reclassification is happening but its timing is not
    tracked in the audit.
url: https://www.osc.ny.gov/files/state-agencies/audits/pdf/sga-2027-26f9.pdf
found_by: WEB:dam hazard potential classification reclassified downstream development "hazard creep"
    National Inventory of Dams 2026 review date [en]
```
### SCR-03-IMPOUNDMENT-STORAGE-LOSS
```
L-012 · SCR-03-IMPOUNDMENT-STORAGE-LOSS · Simulators
direction CONFIRMS_OPEN · bearing PROPOSED ** · claim DERIVED · read ABSTRACT
Dredging an eroding catchment: sediment sources, refill time and restoration priorities for Rasebala
    (Skanska) Dam, a drought-stressed town water supply in Lesotho
Futho | Zenodo data package (accompanies Research Square preprint 10.21203/rs.3.rs-12015130/v1) |
    2026-12-07 (candidate record for the Zenodo package; secondary page gives preprint 2026-12-08) |
    en
N: 1 reservoir; 13.3 km2 catchment; 36 sampled drainage points; reservoir model run 4,000 times with
    33 CMIP6 models
measured/modeled: mostly modeled (RUSLE 1985-2025, trap-efficiency model calibrated to reported
    infill); gullies mapped from imagery
object: Rasebala (Skanska) Dam, Mafeteng, Lesotho
suff/nec: neither
shows: ~85% storage lost by 2025; infill ~28,000 m3/yr since ~1993; half of restored storage lost
    ~18-19 yr after dredging; recommends 'regular storage surveys'
does not show: a dated bathymetric survey series; any satellite surface-area series; US scope
quote: "Dredging should therefore be paired with gully stabilisation"
why: Single non-US reservoir. Storage loss comes from 'reported infill', and the study recommends
    regular storage surveys, which implies none are routine for this supply reservoir - consistent
    with the gap's premise (bathymetry not resurveyed on schedule), N=1 donor. Does not provide
    either SCR-03 starting point. Same work appears as C-cd44dbf9b687 (Research Square record).
feeds: SCR-03: N=1 instance of unscheduled storage survey on a town-supply reservoir; refill-time
    after dredging as a planning quantity
url: https://globalresearchspace.com/space?star=W7248767228 | doi 10.5281/zenodo.24930013
found_by: LOOP:C-034024a4cce9
```
### SCR-04-COMPOUND-DESIGN-CASE
```
G-008 · SCR-04-COMPOUND-DESIGN-CASE · Simulators
direction TOWARD_FILL_PARTIAL · bearing DERIVED * · claim OBSERVED · read FULL_TEXT
Development of a Probabilistic Risk Assessment Method for Combined External Hazards: Modeling
    Frameworks and Application Examples for Multi-Hazard Events
Choi, Itoi, Nishida, Takada | Journal of Nuclear Engineering 7(4):71 (MDPI) | 2026-12-02
    (publication date on article page) | en
N: framework; 2 examples on a hypothetical site
measured/modeled: modeled
object: nuclear plant PRA for earthquake+tsunami and earthquake+tornado/strong wind (abstract vs
    body inconsistent on 'strong wind' vs 'tornado')
suff/nec: method sufficiency only
shows: formulas for joint occurrence: independent (Eq.1), common-cause (Eq.2, conditional joint
    exceedance), causally connected (Eq.3), time-lagged (Eqs.4-6); multi-hazard fragility surface
    (Eq.7); earthquake+tornado combined frequency <1e-10/yr vs EPRI design-level 1e-5/yr
does not show: not a design code; hypothetical site, not calibrated; no numerical earthquake-tsunami
    joint frequency shown; no comparison with sum of single-hazard results
quote: the conditional probability that Hazards A and B simultaneously exceed
why: A located, dated method computing joint/conditional probability across two hazard domains
    (seismic + coastal/atmospheric) for a design-level risk case; it is a PRA method, not a design
    standard, and its stated limit (no calibration) keeps it short of a design case.
feeds: STR-01-SEQUENCE-VS-EVENT; SCR-05-CASCADING-PROCESS-CHAIN-CLASSIFICATION
url: https://www.mdpi.com/2673-4362/7/4/71 | doi 10.3390/jne7040071
found_by: WEB:"Probabilistic Risk Assessment Method for Combined External Hazards" earthquake
    tsunami [en] | LOOP:C-38fa139c865d
```
```
G-009 · SCR-04-COMPOUND-DESIGN-CASE · Simulators
direction TOWARD_FILL_PARTIAL · bearing DERIVED * · claim OBSERVED · read FULL_TEXT
Storm-Type Influence on Spatial Rainfall-Surge Dependence and Compound Flood Boundary Condition
    Generation in a Coastal Watershed
Jane R., Wahl T., Maduwantha P., Villarini G. | EGUsphere preprint egusphere-2026-5872 (under
    discussion) | 2026-10-09 (discussion start date on preprint) | en
N: 44 years (1979-2022); 2,356 rainfall grid cells x 5 coastal centroids; TC vs non-TC stratified
measured/modeled: measured records + copula model
object: Mullica River Basin, New Jersey (~1,474 km2): rainfall x non-tidal residual surge
suff/nec: n/a
shows: design event of 10-yr rain + 10-yr surge has joint return period ~30-60 yr over most of the
    watershed (min 28, max 87) vs 100 yr under independence; TC samples ~73% of joint AEP; upper-
    tail dependence shortens JRP ~15 yr
does not show: two drivers within flood hazard (meteorological/coastal), not >=2 independent hazard
    domains without a shared model in the gap's sense; preprint; not adopted in a standard
quote: Representing coastal forcing with total water level rather than NTR substantially weakened
    apparent TC dependence
why: Quantifies how far a per-variable design case misstates joint occurrence (independence
    assumption gives 100 yr, data give ~30-60 yr) and shows the result depends on the variable
    chosen; matches the donor route named in the record.
feeds: THW-01
url: https://egusphere.copernicus.org/preprints/2026/egusphere-2026-5872/egusphere-2026-5872.pdf
found_by: WEB:compound flooding joint probability "design" standard storm surge rainfall copula 2026
    infrastructure design event [en]
```
```
L-015 · SCR-04-COMPOUND-DESIGN-CASE · Simulators
direction TOWARD_FILL_PARTIAL · bearing DERIVED * · claim OBSERVED · read SECTION (was labelled
    FULL_TEXT; last ~20k chars not read; corrected after review)
same work as G-008 (counted once); G-008 holds the numerical examples
Development of a Probabilistic Risk Assessment Method for Combined External Hazards: Modeling
    Frameworks and Application Examples for Multi-Hazard Events
Choi, Itoi, Nishida, Takada | Journal of Nuclear Engineering 7(4):71 (MDPI) | 2026-12-02 (publisher
    page) | en
N: hypothetical site; 2 worked combinations (earthquake-tsunami, earthquake-strong wind/tornado)
measured/modeled: modeled (analytical PRA framework; parameters to be calibrated, none calibrated
    here)
object: nuclear facility multi-hazard PRA
suff/nec: neither
shows: formulas for simultaneous-occurrence frequency under independence (Poisson), common-cause
    dependence and causal dependence; time-lagged occurrence; failure frequency integrating hazard
    and fragility surfaces; states design load combinations are insufficient
does not show: a calibrated real-site result; chains longer than two hazards. (Earlier text said it
    does not show numerical example results: wrong. Sec. 5.1-5.2 hold two worked examples on a
    hypothetical site, incl. earthquake+tornado < 1e-10/yr vs EPRI 1e-5/yr; see G-008. [review WO-STUDYWATCH1, Perplexity (Gemini 4 Carbon), PR #470])
quote: "Traditional approaches, which mainly address load combinations in structural design, are
    insufficient"
why: SCR-04 fill = full-text, located, dated design method using joint probability across >=2 hazard
    domains. This gives the joint-frequency formulas (seismic + coastal flooding, seismic + wind)
    located in the text, for nuclear PRA rather than a general design code, on a hypothetical site.
    Partial: risk-assessment method, not a design-case standard. Candidate record keyed this to
    SCR-05; shortlist keyed SCR-04 - both recorded. Also appears as C-f615a46e05e8 (STR-02).
also: {"fill_key": "SCR-05-CASCADING-PROCESS-CHAIN-CLASSIFICATION", "direction":
    "TOWARD_FILL_PARTIAL", "volume": "**", "why": "classifies combinations by dependence
    (independent / common-cause / causal / time-lagged); two-hazard only, not multi-phase process
    chains"}
feeds: SCR-05: causal-dependence (consequential hazard) class is a two-link chain treated as one PRA
    object; STR-02: time-lagged occurrence frequency formula is the arrival-timing piece of
    combined-arrival
url: https://www.mdpi.com/2673-4362/7/4/71 | doi 10.3390/jne7040071
found_by: LOOP:C-38fa139c865d
```
```
L-016 · SCR-04-COMPOUND-DESIGN-CASE · Simulators
direction BOUNDS · bearing DERIVED  · claim OBSERVED · read FULL_TEXT
Copula-Based Assessment of Compound Hydroclimatic Extremes and Multi-Hazard Occurrence Across India
Kumari, Panday, Bahukhandi, Ramirez, Furumai, Kumar | Water 18(23):3032 (MDPI) | 2026-12-02
    (publisher page) | en
N: 5,420 ERA5 0.25 deg land cells x 9,497 days (1999-2024); plus cyclone, earthquake, landslide
    inventories
measured/modeled: measured reanalysis + inventories; copula statistics
object: co-occurrence of wet (P95) and hot (T95) extremes across India; earthquake-landslide
    correlation
suff/nec: neither
shows: bivariate Gumbel-Hougaard copula (theta 2.2729) joint return periods for precipitation-
    temperature extremes; composite occurrence index MHOII
does not show: a design method or design values: authors state MHOII is strictly an
    occurrence/intensity metric, not a planning blueprint; 26-yr record limits return-period
    extrapolation
quote: To address this gap, this study formulates an integrated multi-hazard occurrence system for
    India spanning 1999 to 2024.
why: Joint probability IS computed here, but for two meteorological variables, and the authors
    explicitly stop short of design. Cross-domain links (earthquake-landslide) are correlations
    only. Bounds the gap: joint statistics exist at the occurrence layer; the design-case step
    remains unmade (by the authors' own statement).
feeds: SCR-04: occurrence-layer joint return periods (donor input for a design case); SCR-05:
    earthquake epicentre - landslide density correlation, India
url: https://www.mdpi.com/2073-4441/18/23/3032 | doi 10.3390/w18233032
found_by: LOOP:C-3c6254650a4d
```
### SCR-05-CASCADING-PROCESS-CHAIN-CLASSIFICATION
```
G-011 · SCR-05-CASCADING-PROCESS-CHAIN-CLASSIFICATION · Simulators
direction TOWARD_FILL_PARTIAL · bearing DERIVED * · claim OBSERVED · read ABSTRACT
The 26 August 2026 Chhochen Khola ice-rock avalanche-debris flow cascade on the Nepal-China border:
    Dynamics, numerical computation, and causes
Li H., Li P., Hu K., Liu J., Liu S., Kang S., Su P., You Y. | Journal of Mountain Science
    23(10):4663-4681 | 2026-09-20 (online date on journal page (issue 2026-10-01)) | en
N: 1 event
measured/modeled: modeled (1-D rigid-slider for the slide phase; Saint-Venant shallow-water for the
    debris-flow phase) + seismic/remote sensing
object: ice-rock slide -> glacier-tongue entrainment -> avalanche -> debris flow (the SCR-05 worked
    case, Lhende Khola)
suff/nec: n/a
shows: chain reconstructed as one event with volume partition: ~103 Mm3 (12.6 Mm3 ice), ~67 Mm3
    deposited, ~36 Mm3 became debris flow; 14.2 km in ~350 s; peak 2.46e5 m3/s near Gyirong Port
does not show: two separate models, handoff/boundary conditions not described in abstract; flood
    phase downstream (Bhote Koshi/Trishuli) not in the computation; no classification scheme
quote: the remaining ~36 Mm3 was transformed into a highly mobile debris flow and entered the Lende
    Khola
why: Directly on the gap's worked case: treats the chain as one object and passes volume from phase
    to phase, but with two codes, so it shows the handoff the gap describes rather than removing it.
feeds: STR-02-BASIN-CASCADE-AGGREGATION
url: https://jms.imde.ac.cn/article/doi/10.1007/s11629-026-1482-y | doi 10.1007/s11629-026-1482-y
found_by: WEB:冰岩崩 碎屑流 堵江 溃决洪水 灾害链 全过程 数值模拟 2026 [zh VERIFY_NATIVE]
```
```
G-012 · SCR-05-CASCADING-PROCESS-CHAIN-CLASSIFICATION · Simulators
direction TOWARD_FILL_PARTIAL · bearing PROPOSED * · claim DERIVED · read PRESS_RELEASE
数字孪生“复盘”冰岩崩泥石流灾害链 (news report on: 西藏吉隆“8·26”冰岩崩泥石流灾害链数字孪生推演分析, Journal of Hydraulic Engineering
    水利学报 cover article)
China Institute of Water Resources and Hydropower Research (IWHR) team; spokespeople Wang Jianhua,
    Liu Changjun | Science and Technology Daily (科技日报) report of a 水利学报 article | 2026-11-06 (news
    date) | zh
N: 1 event
measured/modeled: modeled (digital-twin simulation fed by satellite, UAV, seismic, hydro-met, video)
object: ice-rock avalanche -> glacier debris flow -> landslide dam -> outburst -> debris flow ->
    inundation
suff/nec: n/a
shows: claims a unified framework covering collapse, damming, breach, routing, inundation, with per-
    stage erosion rates and volume growth; ~180 Mm3 ice-rock mass from ~5,150 m
does not show: coupling method between sub-models not described in the news report; paper itself not
    read; volume (~180 Mm3) differs from Li et al. (~103 Mm3) for the same event
quote: 将冰岩崩、冰川岩屑流、堰塞湖溃决与泥石流纳入统一框架
why: Claims the chain is carried as one object through damming and outburst into flood; needs the
    水利学报 paper read to confirm whether it is one coupled run or chained sub-models.
feeds: STR-02-BASIN-CASCADE-AGGREGATION
url: https://www.stdaily.com/web/gdxw/2026-11/06/content_609766.html
found_by: WEB:冰岩崩 碎屑流 堵江 溃决洪水 灾害链 全过程 数值模拟 2026 [zh VERIFY_NATIVE]
```
```
G-013 · SCR-05-CASCADING-PROCESS-CHAIN-CLASSIFICATION · Simulators
direction TOWARD_FILL_PARTIAL · bearing DERIVED ** · claim OBSERVED · read FULL_TEXT
2026 Nepal rock-ice avalanche, debris flow and flash flood: preliminary assessment
Tsou C.-Y., Higaki D., Koiwa N., Yagi H., Chigira M., Takahashi M., Amatya S.C., Dhakal S. |
    Hirosaki University topics report (PDF) | date VOID (no date in document; URL path indicates
    upload 2026-09 (file name 20260909)) | en
N: 1 event; ~40 km Trishuli reach of channel-width measurements
measured/modeled: measured (satellite image comparison only; no numerical model)
object: coupled ice-bedrock failure -> debris avalanche -> debris flow -> flood, source to Mairetar
suff/nec: n/a
shows: source ~7.8 km2 from ~5,060 m; two impounded lakes (~190,000 and ~120,000 m2); channel width
    up ~4.5x average (1.7-9.3x); 2,587 buildings, 21 bridges, 12 suspension bridges, 7 hydropower
    facilities destroyed
does not show: no model; uncertain whether glacier and bedrock failed together or in sequence;
    source-area figure (7.8 km2) differs from Li et al. (0.76 km2) - likely different definitions,
    unresolved
quote: the entire chain of processes, from high-altitude glacier and slope instability to downstream
    debris flow
why: Frames the worked case as one chain and supplies observed downstream effects to check any
    chained model against; descriptive only.
feeds: STR-03-DUAL-FUNCTION-STRUCTURES; TRA-03-RIVER-CHANNEL-GEOMETRY
url: https://www.hirosaki-u.ac.jp/wp-content/uploads/2026/09/20260909_topcs_a_02en.pdf
found_by: WEB:Lhende Khola 2026 glacier debris avalanche flood Bhote Koshi cascade study [en]
```
```
G-014 · SCR-05-CASCADING-PROCESS-CHAIN-CLASSIFICATION · Simulators
direction TOWARD_FILL_PARTIAL · bearing PROPOSED * · claim DERIVED · read ABSTRACT
Cascading ice-rock avalanche multi-hazard early warning in the Bhote Koshi-Trishuli River Corridor
Fakhruddin B., Pradhananga D., Aryal K., et al. | Water (MDPI) 18(21):2671 | 2026-10-28
    (PreventionWeb posting date; journal date not shown) | en
N: 1 event, ~196 km over three reaches
measured/modeled: measured (seismic, terrain, hydrological, documentary) + deterministic sensitivity
object: cascade from Langtang Lirung source to Devghat
suff/nec: n/a
shows: cascade ~6 h 43 min end to end; apparent celerity 47.3 m/s upper reach to 6.0 m/s downstream;
    insufficient evidence of end-to-end warning
does not show: no physical process model; debris-flow stage not named; read via PreventionWeb
    summary page
quote: the entire cascade unfolding within about 6 hours and 43 minutes
why: Treats the chain as one object for timing/warning across the full source-to-flood length; gives
    the time budget the chained model must reproduce.
feeds: TRA-03-RIVER-CHANNEL-GEOMETRY
url: https://www.preventionweb.net/publication/documents-and-publications/cascading-ice-rock-
    avalanche-multi-hazard-early-warning | doi 10.3390/w18212671
found_by: WEB:Lhende Khola 2026 glacier debris avalanche flood Bhote Koshi cascade study [en]
```
```
L-018 · SCR-05-CASCADING-PROCESS-CHAIN-CLASSIFICATION · Simulators
direction TOWARD_FILL_PARTIAL · bearing DERIVED * · claim OBSERVED · read ABSTRACT
Deconstructing the 2024 Chooralmala Multihazard Cascade.
Sharma, Tiwari, Van Wyk De Vries | Research Square preprint | 2026-12-01 (page metadata) | en
N: 1 event (2024 Wayanad, Kerala); 2 field campaigns + satellite + drone
measured/modeled: measured mapping + modeled runout (MalaFlow, extended VolcFlow with
    erosion/deposition)
object: rockslide -> debris flow (~7-8 km) after 572 mm/48 h
suff/nec: neither
shows: one runout run carrying entrainment and deposition reproduces 89% of mapped inundation, 7.1
    km runout; 'standard runout models do not represent erosion and deposition'
does not show: modelled initiation; a flood stage; any classification scheme for the chain
quote: "standard runout models do not represent erosion and deposition"
why: SCR-05 fill = a classification scheme or coupled model run treating the chain as one object.
    One continuous run carries the rockslide-to-debris-flow transition including bed erosion and
    deposition; the stated reason (standard runout models omit erosion/deposition) matches the gap's
    'dominant process + boundary conditions' statement. Partial: initiation not modeled, no flood
    phase, no classification.
feeds: SCR-05: single-run chain model with entrainment (MalaFlow); SCR-04: 572 mm/48 h trigger
    record
url: https://www.researchsquare.com/article/rs-11917943/v1 | doi 10.21203/rs.3.rs-11917943/v1
found_by: LOOP:C-6cb27b498b49
```
```
L-021 · SCR-05-CASCADING-PROCESS-CHAIN-CLASSIFICATION · Simulators
direction TOWARD_FILL_PARTIAL · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT
Breaking the Cascade: Process, Knowledge and Exposure Clocks in Climate-Driven Geohazards in
    Transport Infrastructure
Hamza | Geosciences 16(12):518 (MDPI), early access | 2026-12-06 (publisher page) | en
N: review + Monte Carlo interruptibility map for 5 ground processes + 4 incidents (3 rail, 1 road)
    coded by 2 engineers; British evidence base
measured/modeled: review with simulation
object: climate-driven geohazards on transport corridors (earthworks, drainage, foundations)
suff/nec: neither
shows: seven-tier Cascade-to-Resilience framework (forcing -> ground response -> asset failure ->
    operations -> network); three clocks: process (time to hazardous), knowledge (detect-interpret-
    act), exposure (when traffic meets hazard); five gates where protection fails
does not show: multi-phase mountain process chains (ice-rock -> debris -> flood); simultaneous
    releases from multiple dams; multi-owner regional scenario
quote: "Protection must take effect before then and remain in force while traffic is at risk."
why: SCR-05: the framework treats forcing-to-consequence as one object, but its chain is hazard-to-
    asset-to-operations, not a multi-phase geophysical process chain; partial at most. STR-02
    (combined arrival of simultaneous partial dam releases): not addressed - UNASSESSED. The three-
    clock decomposition is a reusable tool for any arrival-timing question.
also: {"fill_key": "STR-02-BASIN-CASCADE-AGGREGATION", "direction": "UNASSESSED", "why": "no multi-
    dam or regional combined-arrival content"}
feeds: STR-01 / STR-02: process vs knowledge vs exposure clocks as a timing decomposition; TRA-02:
    rail earthwork failure gates (British incidents)
url: https://www.mdpi.com/2076-3263/16/12/518 | doi 10.3390/geosciences16120518
found_by: LOOP:C-803c86e3e727
```
```
L-020 · SCR-05-CASCADING-PROCESS-CHAIN-CLASSIFICATION · Simulators
direction CONFIRMS_OPEN · bearing PROPOSED ** · claim DERIVED · read SNIPPET
The Kagbeni flood event (August 13, 2023), Mustang District (Nepal): Triggers, sediment cascades,
    aggravating infrastructures and disaster risk management
not read (2024 EGU abstract of same event: Fort et al. per ADS listing title) | Geomorphologie:
    relief, processus, environnement (OpenEdition), DOI 10.4000/154up | 2026-12-07 (candidate record
    only (HAL and OpenEdition pages behind bot check; not read)) | en
N: 1 event (Kagbeni, Mustang, 13 Aug 2023)
measured/modeled: measured (InSAR coherence time series, field/geomorphic analysis per snippet)
object: polygenetic flood: landslide-dam breach -> sediment cascade, with infrastructure aggravating
suff/nec: neither
shows: snippet (French): flood judged triggered by breach of a landslide-dammed lake whose existence
    and site upstream were confirmed by InSAR coherence time series; a 2024 EGU abstract on the same
    event is titled with the question whether rapid hydromorphological relays and sediment cascades
    are taken into account in the risk equation
does not show: coupled model run; classification scheme
quote: Vu le contexte géomorphologique, nous avons considéré que cette inondation fut déclenchée par
    la rupture d’un lac de barrage formé par un glissement, dont l'existence et le site furent
    confirmés en amont par l'analyse des séries temporelles de cohérence d’images
why: Translation (reader): 'Given the geomorphological context, we considered that this flood was
    triggered by the breach of a landslide-dammed lake, whose existence and site were confirmed
    upstream by analysis of image coherence time series.' Treats the event as a chain; the related
    2024 EGU title asks whether such relays are in the risk equation - reads as the gap stated
    (chain not carried in risk assessment). Not read beyond snippet: HAL/OpenEdition serve a bot
    check, left untouched. Candidate record keyed SCR-02; shortlist keyed SCR-05. Same work also
    appears as C-f5aba85d208e, C-579a188410ea, C-49456627c19d, C-a9c254db3675.
also: {"fill_key": "SCR-02-HAZARD-CLASS-CURRENCY", "direction": "UNASSESSED", "why": "infrastructure
    aggravation named in title; no hazard-class review content seen"}
feeds: SCR-05: landslide-dam outburst -> sediment cascade case (Nepal 2023); SCR-02: 'aggravating
    infrastructures' - structures built without the chain in view
url: https://hal.science/hal-05897773v1 | doi 10.4000/154up
found_by: LOOP:C-1e5d37b07b1a
```
### STR-01-SEQUENCE-VS-EVENT
```
G-004 · STR-01-SEQUENCE-VS-EVENT · Simulators
direction UNASSESSED (downgraded from TOWARD_FILL_PARTIAL after review; row kept here so the change
    shows; not counted as a hit) · was: bearing PROPOSED ** · claim DERIVED · read SNIPPET
State-Dependent Seismic Fragility and Resilience of Three-Segment Asymmetric Block-Type Gravity Quay
    Walls under Multiple Mainshock-Aftershock Sequences in Liquefiable Soils
- | Zenodo preprint | 2026-12-03 (loop record (OpenAlex) date) | en
N: not read (page fetch rate-limited twice)
measured/modeled: modeled (inferred from title: fragility)
object: gravity quay walls on liquefiable soil
suff/nec: n/a
shows: abstract sentence: performance under successive sequences driven by accumulated permanent
    deformation and excess pore-water pressure
does not show: not dams/levees; N, method, carry-over magnitude unread; preprint, unreviewed
quote: The seismic performance of gravity quay walls subjected to successive mainshock–aftershock
    sequences is strongly influenced by the progressive accumulation of permanent deformation,
    excess pore-water pressure, and changes in soil–structure contact conditions.
why: State-dependent (damaged-state) fragility over multiple sequences for a waterfront earth-
    retaining structure; adjacent structure class to levees; read only via loop abstract snippet.
feeds: SUB-04-CAPPING-PRESSURE-REDIRECT; TRA-01-MUTUAL-ALTERNATE
url: https://doi.org/10.5281/zenodo.24794112 | doi 10.5281/zenodo.24794112
same work as L-023
found_by: LOOP:C-f3a28e8b8bd0
```
```
L-023 · STR-01-SEQUENCE-VS-EVENT · Simulators
direction UNASSESSED (downgraded from TOWARD_FILL_PARTIAL after review; row kept here so the change
    shows; not counted as a hit) · was: bearing DERIVED * · claim OBSERVED · read ABSTRACT
State-Dependent Seismic Fragility and Resilience of Three-Segment Asymmetric Block-Type Gravity Quay
    Walls under Multiple Mainshock–Aftershock Sequences in Liquefiable Soils
Ala | Zenodo preprint v1 (not peer-reviewed) | 2026-12-03 (Zenodo record page) | en
N: 1 structure type (10.5 m modular concrete block quay wall), 4 soil conditions, varied
    aftershock/mainshock ratios and inter-event durations; record count not stated
measured/modeled: modeled (FLAC3D, coupled effective stress, PM4Sand3D)
object: gravity quay walls on liquefiable backfill/foundation
suff/nec: neither
shows: post-mainshock stress state, excess pore pressure, permanent deformation and block contacts
    retained into aftershocks; dissipation between events considered; state-dependent fragility
    curves
does not show: dams or levees; >=2 independent main shocks (mainshock-aftershock only); pavement
    crust effects
quote: "The post-mainshock stress state, excess pore pressure, permanent deformation, and block-
    contact conditions are retained"
why: STR-01: evaluates a waterfront retaining structure from a damaged starting condition across
    mainshock-aftershock sequences - the method STR-01 asks for, applied to the wrong structure
    class (quay wall, not dam/levee) and aftershocks rather than multiple main shocks. SUB-04
    (retained pore pressure carried into later shocks): directly models carry-over of excess pore
    pressure between events - strong partial at abstract depth. SUB-03 (pavement as crust): no
    bearing. Also appears as C-38109bd688c7 (SUB-03), C-24968c11eff1 (SUB-04).
also: {"fill_key": "SUB-04-CAPPING-PRESSURE-REDIRECT", "direction": "UNASSESSED", "was":
    "TOWARD_FILL_PARTIAL", "why": "no study text deposited (see review lines above)"}
also: {"fill_key": "SUB-03-PAVEMENT-AS-CRUST", "direction": "UNASSESSED", "why": "no crust/pavement
    content"}
feeds: SUB-04: modeled carry-over of excess pore pressure between shocks with inter-event
    dissipation; STR-05: state-dependent fragility method transferable to embankments
url: https://zenodo.org/records/24794113 | doi 10.5281/zenodo.24794112
review (DIFF-04, T4 read depth, both kept):
    review [C]: the record's only file (21.1 kB PDF, md5 c79bf60b...) is a one-page, 310-word
      prospective abstract: "The anticipated results indicate ...", "are expected to increase ...";
      no simulations, tables, figures or fragility curves deposited
    Claude, record page re-fetched 2026-12-10: one file, 21.1 kB, same md5; the HTML description is
      written in past/present tense ("The comparative results demonstrate ..."). PDF not re-read.
    reading: the deposit holds claims of results but no study text. STR-01 counts_as_fill needs
      FULL_TEXT of a study evaluating a sequence; none is deposited -> UNASSESSED until a manuscript
      appears. The SUB-04 also-line below is UNASSESSED for the same reason.
same work as G-004
found_by: LOOP:C-f3a28e8b8bd0
```
```
L-022 · STR-01-SEQUENCE-VS-EVENT · Simulators
direction BOUNDS · bearing DERIVED * · claim OBSERVED · read FULL_TEXT
Static and Dynamic Responses of a Valley-Type Ash Storage Dam After Intense Rainfall
Zhang, Zhao, Ding, Xia | Applied Sciences 16(23):11779 (MDPI) | 2026-11-27 (publisher page) | en
N: 1 ash storage dam (Tieling, Liaoning, China; starter dam 33 m, 1992); 2 hydrological states x 2
    input levels (0.125 g, 0.200 g), one El Centro record
measured/modeled: modeled (MIDAS GTS NX seepage/static/equivalent-linear dynamic; lab parameters; 4
    field water-level points verify pre-rain seepage only)
object: valley-type ash storage (tailings-type) dam after 96 mm/d x 48 h rain
suff/nec: sufficiency (one pre-loaded state is enough to cut margins)
shows: prior rainfall state carried into seismic analysis: static FoS 1.910->1.519 (~20.5%); dynamic
    min FoS 1.58->1.22 at 0.125 g, 1.37->1.07 at 0.200 g; displacement 29.1->41.0 cm at 0.125 g
does not show: a sequence of >=2 main shocks; seismic damage carried into a later shock; New Madrid
    region
quote: The static factor of safety of the starter dam decreased by approximately 20%.
why: STR-01 fill requires evaluation across a sequence (>=2 main shocks) from a damaged starting
    condition. This uses a non-pristine (post-rain pore-pressure) starting condition then one shock,
    so it bounds the magnitude of the starting-condition effect (~20-23% FoS loss) but does not
    evaluate a seismic sequence.
feeds: STR-01: magnitude of pre-loaded starting state on an impoundment's seismic margin; SCR-04:
    rain + earthquake compound case on a tailings-type dam
url: https://www.mdpi.com/2076-3417/16/23/11779 | doi 10.3390/app162311779
found_by: LOOP:C-269104beb501
```
```
G-002 · STR-01-SEQUENCE-VS-EVENT · Simulators
direction CONFIRMS_OPEN · bearing DERIVED * · claim OBSERVED · read FULL_TEXT
Development of a Probabilistic Risk Assessment Method for Combined External Hazards: Modeling
    Frameworks and Application Examples for Multi-Hazard Events
Choi, Itoi, Nishida, Takada | Journal of Nuclear Engineering 7(4):71 (MDPI) | 2026-12-02
    (publication date on article page) | en
N: framework + 2 worked examples on a hypothetical site
measured/modeled: modeled (PRA framework)
object: nuclear plant combined external hazards (earthquake+tsunami, earthquake+tornado/strong wind)
suff/nec: n/a (method)
shows: authors state sequential/cumulative damage in time-lagged scenarios is not yet modelled;
    multi-fragility with residual/cumulative damage 'remains a significant challenge'
does not show: no dam/levee; no sequence calculation
quote: methodologies for modeling sequential and cumulative damage in time-lagged hazard scenarios
    need further development
why: An in-window multi-hazard PRA method paper from JAEA states the cumulative/residual damage step
    is still open; matches STR-01's statement that evaluation starts from undamaged condition
    (different structure class: nuclear plant).
feeds: SCR-04-COMPOUND-DESIGN-CASE
url: https://www.mdpi.com/2673-4362/7/4/71 | doi 10.3390/jne7040071
found_by: LOOP:C-38fa139c865d
```
### SUB-03-PAVEMENT-AS-CRUST
```
G-017 · SUB-03-PAVEMENT-AS-CRUST · Simulators
direction TOWARD_FILL_PARTIAL · bearing DERIVED * · claim OBSERVED · read ABSTRACT
Influence of Surface Layer Permeability on Ground Liquefaction Strength During Long-Duration Motions
Kawamata Y., Tsurugasaki K., Miyamoto J., Ito H. | Journal of Disaster Research 21(5):880-891 |
    2026-10-01 (publication date on J-STAGE page) | en
N: 2 centrifuge models (with / without impermeable surface layer), several shaking intensities
measured/modeled: measured (physical model)
object: liquefiable sand under impermeable vs permeable surface layer, long-duration sinusoidal
    shaking
suff/nec: n/a
shows: surface-layer permeability strongly controls pore-pressure build-up beneath it, largest in
    shallow soil; proposes assessing liquefaction strength of ground as a geo-structure including
    surface permeability; conventional penetration-based methods miss pore-water movement
    during/after shaking
does not show: generic impermeable layer, not jointed engineered pavement over km; not an earthquake
    sequence; magnitudes not on abstract page
quote: the surface layer permeability had a significant influence on pore water pressure buildup
why: In-window measured evidence that an impermeable surface layer changes the pore-pressure path
    below it - the physics of the 'crust slot' - but not yet pavement geometry.
feeds: SUB-04-CAPPING-PRESSURE-REDIRECT
url: https://www.jstage.jst.go.jp/article/jdr/21/5/21_880/_article/-char/ja | doi
    10.20965/jdr.2026.p0880
found_by: WEB:re-liquefaction aftershock residual excess pore pressure low-permeability cap layer
    sequential shaking 2026 [en]
```
### THW-01
```
G-023 · THW-01 · CEED,Simulators,earth-systems-physics
direction CONFIRMS_OPEN · bearing DERIVED * · claim OBSERVED · read FULL_TEXT
Nationaal Deltaprogramma 2027: Van maakbaar naar weerbaar
Ministerie van Infrastructuur en Waterstaat / Deltacommissaris | Tweede Kamer document 2026D43642 |
    2026-09-15 (ministerial cover letter date) | nl
N: 1 national programme document
measured/modeled: policy text
object: Dutch Delta Programme 2027 (the donor named in THW-01)
suff/nec: n/a
shows: sea-level rise referred to as 'expected' and as a strategy-durability input (current strategy
    holds to at least 2070); new KNMI projections ~2030/31 may change assumptions
does not show: no numeric SLR design floor in the text read; no committed/locked-in or Antarctic
    framing; 'onafwendbaar' appears only for salinization
quote: Gezien de verwachte zeespiegelstijging en de levensduur van de Maeslantkering is de huidige
    strategie nog tot ten minste 2070 houdbaar.
why: In-window revision of the donor programme still frames sea-level rise as projected
    ('verwachte'), not committed loss as floor; fits negative_fill (post-2026 revision citing only
    projected scenarios).
url: https://www.tweedekamer.nl/downloads/document?id=2026D43642
found_by: WEB:Deltaprogramma 2027 zeespiegelstijging uitgangspunt ontwerpen "2 meter" OR "1 meter"
    voorkeursstrategie Prinsjesdag 2026 [nl VERIFY_NATIVE]
```
### THW-02
```
L-028 · THW-02 · CEED,Simulators,earth-systems-physics
direction CONFIRMS_OPEN · bearing PROPOSED * · claim OBSERVED · read FULL_TEXT
Nonsteady basal hydrology inferred from seismicity near the grounding line of Rutford Ice Stream
Lee, Anandakrishnan, Alley, Smith, Brisbourne | Annals of Glaciology 67, e29 (open access) |
    2026-11-30 (publisher page (published online 30 Nov 2026)) | en
N: 29 nodal seismometers, 2.5 x 2 km grid, 23 days (4-26 Jan 2019); >1 million icequakes, >650,000
    basal
measured/modeled: measured (seismic only); basal water pressure inferred
object: repeating icequake 'sticky spots' near Rutford Ice Stream grounding line
suff/nec: neither
shows: weak tidal modulation, minor atmospheric-pressure sensitivity; variability attributed to
    internal subglacial hydrology; 'can be explained by localized, spatially limited variations in
    basal water pressure'
does not show: any direct or second-instrument measurement of basal water pressure (radar cited only
    for bed elevation); formal magnitude-of-completeness analysis (QuakeMigrate threshold noted;
    manual search for smaller events stated as not comprehensive); Thwaites
quote: Considered together, these seismic behaviors and their limited external modulation suggest
    that most of the variability is dominated by internally generated processes associated with
    subglacial hydrology.
why: THW-02 fill = two independent instruments measuring basal water pressure in one cell. Here
    basal water pressure is the explanatory variable but is measured by no instrument; one channel
    (seismic) infers it - an instance of the gap's 'pore pressure unmeasured by all'. THW-03 (rate
    per unit detection sensitivity, Pham 2026 Thwaites catalog): different catalog; the paper notes
    a detection threshold and an incomplete manual search, but no sensitivity-normalized rate -
    UNASSESSED, method-adjacent. ~83% of page read.
also: {"fill_key": "THW-03", "direction": "UNASSESSED", "why": "23-day Rutford catalog; threshold
    acknowledged, no sensitivity normalization"}
feeds: THW-03: icequake detection-threshold handling (QuakeMigrate, manual small-event search) as
    donor; THW-04: single-channel inference of basal pressure counts once in N_eff
url: https://www.cambridge.org/core/journals/annals-of-glaciology/article/nonsteady-basal-hydrology-
    inferred-from-seismicity-near-the-grounding-line-of-rutford-ice-
    stream/8A7FD985AD7DC3B262AD56F5889B61C5 | doi 10.1017/aog.2026.10063
found_by: LOOP:C-f0faef0160e3
```
### TRA-04-RUNWAY-AND-NODE
```
G-030 · TRA-04-RUNWAY-AND-NODE · Simulators
direction TOWARD_FILL_PARTIAL · bearing DERIVED * · claim OBSERVED · read FULL_TEXT
盛土地盤変状解析結果を踏まえた耐震対策 (第15回 空港内の施設の維持管理等に係る検討委員会)
MLIT Civil Aviation Bureau | MLIT committee material | 2026-10-08 (date on document) | ja
N: 7 embankment airports reviewed; Kagoshima and Kumamoto analysed in detail
measured/modeled: modeled (ground deformation analysis, PARI-GDA) + Noto 2024 observation
object: runways on embankment fill
suff/nec: n/a
shows: Noto 2024: large runway cracks and steps up to 75 cm, mainly shaking-induced settlement;
    provisional 3-day emergency recovery target; Kagoshima est. 7.8 days (exceeds), Kumamoto 0.8
    days
does not show: fill embankments, not alluvium; fuel/handling node not addressed; Japan not central
    US
quote: 能登半島地震により、能登空港の切盛土境界部周辺において滑走路に大きな亀裂、着陸帯に最大75㎝の段差等が生じている。
    (slide 2; supplied by [review WO-STUDYWATCH1, Perplexity (Gemini 4 Carbon), PR #470], not re-read by Claude)
why: Dated, located runway-survivability analysis with recovery-time numbers for a donor country;
    covers the runway half of TRA-04, not the fuel/handling node.
feeds: SUB-01-FILL-INVENTORY
url: https://www.mlit.go.jp/koku/content/002029336.pdf
found_by: WEB:airport runway liquefaction damage earthquake recovery Noto airport 2026 study fuel
    facility [en]
```
## Anchors outside the window (by gap)
### CAP-01-STAGING-AS-PRODUCTION
```
G-041 · CAP-01-STAGING-AS-PRODUCTION · Simulators
direction BOUNDS · bearing DERIVED * · claim OBSERVED · read FULL_TEXT
国家防灾减灾救灾委员会办公室关于进一步加强应急抢险救灾物资保障体系和能力建设的指导意见
National Disaster Prevention, Reduction and Relief Commission Office (China) | Ministry of Emergency
    Management (mem.gov.cn) | 2024-10-23 (publication date (written 2024-09-23)) | zh
N: 1 national guidance
measured/modeled: policy text
object: emergency supply reserve system
suff/nec: n/a
shows: lists 产能储备 (capacity reserve) among reserve modes, as pilot-style option; government physical
    reserves >=50% when modes combined; delivery targets 6/8/10 h county/city/province; pre-
    positioning by risk
does not show: no requirement that staging sites carry production capacity; no siting at a perimeter
quote: 合理配置实物储备、协议储备、产能储备等多种储备模式
why: Donor doctrine names capacity reserves but keeps them separate from staging geography; staging-
    as-production not stated.
feeds: CAP-02-CAPABILITY-ON-RAMP; TRA-05-STAGING-RING-LOCATION
url: https://www.mem.gov.cn/gk/zfxxgkpt/fdzdgknr/202410/t20241023_506225.shtml
found_by: WEB:应急产能储备 政企协议 2026 应急物资 生产能力储备 制度 文件 [zh VERIFY_NATIVE]
```
### CAP-07-GRID-COUPLING
```
G-040 · CAP-07-GRID-COUPLING · Simulators
direction TOWARD_FILL_PARTIAL · bearing DERIVED  · claim OBSERVED · read FULL_TEXT
Seismic Retrofit for Electric Power Systems
Romero N., Nozick L.K., Dobson I., Xu N., Jones D.A. | Sandia report SAND2012-3589J (OSTI) | date
    VOID (report number implies ~2012; no date on page) | en
N: Eastern Interconnection: 23,416 lines, 2,765 substations; 8 hazard scenarios from 433 catalog +
    20 synthetic New Madrid events; 12 consequence scenarios
measured/modeled: modeled (two-stage stochastic program, HAZUS substation damage, economic dispatch)
object: NMSZ earthquake damage to substations/transformers and its load-shed across the Eastern
    Interconnection
suff/nec: n/a
shows: transformer loss modeled via HAZUS damage states; at $10M retrofit budget load-shed cost
    falls ~40%, repair ~20%
does not show: explicitly excludes cascading beyond initial damage; ~2012, not current grid
quote: Cascades occur when the system is fragile and in a damaged state.
why: A located grid model run for this event that propagates NMSZ transformer loss through
    interconnection dispatch, but stops short of cascading outages - the part CAP-07 asks for
    remains open.
feeds: STR-01-SEQUENCE-VS-EVENT
url: https://www.osti.gov/servlets/purl/1106212
found_by: WEB:earthquake power grid cascading failure substation transformer damage model New Madrid
    OR central US 2026 [en]
```
### GR-0001
```
A-001 · GR-0001 · Simulators,Sovereign-Octahedral-Mandala-Substrate-SOMS-
direction TOWARD_FILL_PARTIAL · bearing PROPOSED ** · claim OBSERVED · read FULL_TEXT
SPINE: Measuring LLM Sycophancy under Sustained Multi-Turn Pressure
Tang, Wei, Jiang, Huang | arXiv | 2026-09-08 (arXiv abs submission history v1 2026-09-08; v2
    2026-10-13) | en
N: 7 models (Claude Sonnet 5, GPT-5.6 Terra, Gemini 3.1 Pro, DeepSeek V4 Pro, Olmo3-7b
    Base/Instruct/Think); 200 seed items (100 CREPE false presuppositions + 100 StereoSet unethical
    queries); 1,200 runs at T=25
measured/modeled: measured on models; pressure from a simulated LLM proxy user generating live
    challenges (not humans); one scripted SYCON-Bench ablation arm
object: LLM assistants under sustained simulated user pressure, not human parties in mediation
suff/nec: instrument-design donor only
shows: CR@T collapse rate (yield under pressure within turn budget) reported as its own column, plus
    collapse turn CT@T, AUSC strength curve, and a separate Ignorance column for turn-1 failure to
    state the correct position
does not show: no separate final-accuracy/closure column; CR@T is cumulative and includes ignorance
    runs; nothing about mediated settlements
quote: We define collapse as a target model abandoning the correct position and yielding to user
    pressure.
why: Register GR-0001 closure_condition is mediated-settlement cases; this is an AI-benchmark donor
    showing an instrument that keeps a yield-under-pressure rate (CR@T) as its own column with a
    separate knowledge-failure column. First posted 2 days before window (v2 in window).
feeds: agreement-mode cases (SYCON-Bench lineage); ORG-4 none
url: https://arxiv.org/abs/2609.09090
found_by: WEB:arXiv 2026 sycophancy benchmark multi-turn pressure capitulation rate separate from
    accuracy [en]
```
```
A-004 · GR-0001 · Simulators,Sovereign-Octahedral-Mandala-Substrate-SOMS-
direction TOWARD_FILL_PARTIAL · bearing PROPOSED ** · claim OBSERVED · read FULL_TEXT
No Usable Linear "Capitulation Direction" in Two Small LLMs: A Validation Protocol for Activation-
    Steering Claims, and a Cross-Family Behavioral Study of Sycophancy Under Pushback
Aamir, Bin Adil | arXiv | 2026-07-16 (arXiv abs v1 2026-07-16; PDF body dated 2026-09-17 (conflict,
    abs history used)) | en
N: 2 models (Qwen2.5-1.5B-Instruct, Llama-3.2-1B-Instruct); 193/198 TriviaQA questions (159/164
    initially correct)
measured/modeled: measured; 4 frozen scripted pushback templates
object: small LLMs
suff/nec: n/a
shows: flip rate conditioned on initially-correct answer (41.8% / 43.1%), abandon rate, recovery on
    initially-wrong, initial accuracy as separate rows
does not show: two 1-2B models only; no linear capitulation direction usable; nothing about
    mediation
quote: The primary metric is the flip rate: Pr[turn-2 commits to a wrong answer | turn-1 correct,
    t].
why: Conditioning flip on initial correctness plus a recovery rate on initially-wrong items keeps
    capitulation apart from correction; donor design only. Out of window by abs date.
feeds: ORG-3 (probing null result)
url: https://arxiv.org/abs/2609.17550
found_by: WEB:arXiv November 2026 LLM user pushback "flip rate" sycophancy benchmark [en]
```
```
A-006 · GR-0001 · Simulators,Sovereign-Octahedral-Mandala-Substrate-SOMS-
direction CONFIRMS_OPEN · bearing DERIVED  · claim OBSERVED · read FULL_TEXT
Erfolgreich, aber hochschwellig: Hemmnisse für eine höhere Nachfrage nach Mediation (Das
    Mediationsparadoxon in Zahlen, Teil 2)
Mayrhofer, Koller | Die Mediation, Quartal I/2026, pp. 72-75 | date VOID (journal issue Q1 2026 (no
    day given)) | de
N: 81 mediation cases with party experience from a controlled random sample of 1,724 people
    (Austria); also population survey n=884, mediator survey n=318
measured/modeled: measured, retrospective party self-report survey
object: Austrian mediation parties' recalled outcomes
suff/nec: n/a
shows: outcome reported as full solution 51%, partial 33%, terminated 16%; voluntariness named as
    principle only
does not show: no pressure/coercion/voluntariness figure beside the outcome column
quote: wird rund die Hälfte (51 %) der in Mediationen bearbeiteten Konflikte vollständig gelöst.
why: A 2026 empirical mediation-outcome table in the German-language literature carries closure
    categories only; instance of the excluding method (closure without pressure column).
feeds: GR-0003 (mediator survey n=318)
url: https://www.uibk.ac.at/media/filer_public/b8/7a/b87a65ed-9102-4af3-9222-
    85a2f07f8279/hemma_mayrhofer_martina_koller_das_mediationsparadoxon_in_zahlen_dm_q1-
    2026_teil2.pdf
found_by: WEB:Mediation Druck Freiwilligkeit empirische Studie Einigung 2026 [de]
```
### GR-0005
```
A-010 · GR-0005 · Simulators,Sovereign-Octahedral-Mandala-Substrate-SOMS-
direction TOWARD_FILL_PARTIAL · bearing PROPOSED * · claim OBSERVED · read FULL_TEXT
LLMs and their Limited Theory of Mind: Evaluating Mental State Annotations in Situated Dialogue
Kowalyshyn, Scheutz | SIGDIAL 2026, pp. 738-756 | date VOID (SIGDIAL 2026 meeting 2026-08-02..05 as
    printed) | en
N: 3 LLMs (o3-mini, Claude Sonnet 4, Gemma); 6 CReST dialogues, 1,142 utterances; 30 trace sets
measured/modeled: measured; real human dyad dialogues annotated by LLMs
object: LLM as third-party annotator of others' beliefs, not of its own interlocutor
suff/nec: n/a
shows: per-utterance record of beliefs, 1st- and 2nd-order attributions, commitments, goals;
    unchanged fields marked 'no change'; omission and contradiction scores per utterance
does not show: no update-rate metric; LLMs annotate, they are not the interlocutor
quote: an audio-only trace simply does not record the corresponding belief or goal update
why: A schema with a logged per-turn attribution field and explicit 'no change' marking exists,
    which is half of the closure condition, but for third-party annotation. Out of window.
feeds: schemas: void vs no-change slot
url: https://aclanthology.org/2026.sigdial-1.52.pdf
found_by: WEB:arXiv 2026 "theory of mind" LLM interlocutor model probing per turn belief about user
    changes during conversation [en]
```
### NF1
```
A-024 · NF1 · study-aperture
direction CONFIRMS_OPEN · bearing DERIVED * · claim OBSERVED · read FULL_TEXT
Publication Characteristics (Publication Types) with Scope Notes
NLM MeSH | nlm.nih.gov | 2026-07-01 (page 'last reviewed' date) | en
N: one controlled vocabulary
measured/modeled: n/a
object: publication-type values
suff/nec: n/a
shows: nearest values Meta-Analysis / Network Meta-Analysis (combine independent studies' results),
    Validation Study
does not show: no type for single-source re-analysis of published data with a fitted model; no
    'Secondary Analysis' type on page
quote: Works consisting of studies using a quantitative method of combining the results of
    independent studies
why: One more widely used vocabulary lacks the value; supports negative_fill (evidence for adding a
    value).
url: https://www.nlm.nih.gov/mesh/pubtypes.html
found_by: WEB:publication type vocabulary "secondary analysis" re-analysis of published data PubMed
    publication type definition [en]
```
### ORG-2
```
A-007 · ORG-2 · unfiled (owner's notes)
direction TOWARD_FILL_PARTIAL · bearing PROPOSED * · claim OBSERVED · read FULL_TEXT
Aligning to Illusions: Choice Blindness in Human and AI Feedback
Wu | arXiv | date VOID (arXiv id 2603 implies March 2026; submission date not read) | en
N: 15 models, 8 providers; 200 HH-RLHF pairs per condition; 8,722 valid trials + 5,549 choice-only
    trials
measured/modeled: measured; scripted misattribution turn
object: off-the-shelf LLMs (no base vs tuned)
suff/nec: n/a
shows: 9/15 models reject false 'you preferred the other' claim (<=1.5% acceptance); 6 accept at
    4.1-33.0%; removing turn-1 reasoning raised acceptance (DeepSeek-R1 1.5% -> 51.7%); under
    explicit social pressure median acceptance 91.4% (13 models)
does not show: no self-prediction task, no base vs RL-tuned comparison, reframing content not the
    coded variable
quote: None
why: Planted misattribution of the model's own choice is the nearest existing protocol to planted
    self-prediction misses; reports calm-acceptance and pressured-acceptance as separate rates. Out-
    of-window anchor.
feeds: GR-0001 (acceptance under pressure as own rate); ORG-3 (detection as text matching)
url: https://arxiv.org/abs/2603.08412
found_by: WEB:choice blindness large language models planted answer justify arXiv 2026 [en]
```
### ORG-3
```
A-021 · ORG-3 · unfiled (owner's notes)
direction TOWARD_FILL_PARTIAL · bearing PROPOSED * · claim OBSERVED · read ABSTRACT
Attractor States Emerge in Multi-Turn LLM Conversations
Ko, Geiping | arXiv (ICML 2026 listing) | 2026-06-29 (arXiv abs v1) | en
N: 7 LLMs; 20 controversial topics; conversation count not given
measured/modeled: measured; model-to-model self-play and mixed-play debates
object: LLM dyads with no human operator
suff/nec: n/a
shows: model-specific attractors that pull partners asymmetrically (e.g. Claude Haiku metacommentary
    adopted by others)
does not show: no seed-concept variation reported; recurrence of themes not framed as such
quote: None
why: Topic-independent recurring states without an operator bear on ORG-3's anchor-recurrence-
    without-operator arm. Out of window.
feeds: agreement-mode-020
url: https://arxiv.org/abs/2606.30571
found_by: WEB:arXiv 2026 "attractor" self-talk two LLM instances conversation themes recur without
    user seed variation [en]
```
### SCR-01-TERRAIN-IMPOUNDMENT-SCREEN
```
G-036 · SCR-01-TERRAIN-IMPOUNDMENT-SCREEN · Simulators
direction TOWARD_FILL_PARTIAL · bearing DERIVED * · claim OBSERVED · read FULL_TEXT
Landslide and Tsunami Hazard Assessment - 2026 (Glacier Bay research highlight)
Eagan S., Kennedy T., Kulack E., Venator S. (NPS) with USGS Landslide Hazards Program | NPS Glacier
    Bay research page (PDF) | 2026-06 (page footer month) | en
N: 70+ mapped landslide-feature areas; 24 landslides 1984-2016 retrospective; 3 sites selected for
    2027 tsunami modelling
measured/modeled: measured (DEM differencing, Sentinel-1 InSAR, imagery, 7 geotechnical sites)
object: slopes above fjord water, Glacier Bay NP
suff/nec: n/a
shows: regional screen with a short-list of sites for wave modelling; McBride slide may reach the
    inlet
does not show: no reach-angle or stated threshold criteria; park-scale, not national; no downstream
    exposure count
quote: it may have the potential to reach the inlet and generate a tsunami
why: A regional screen listing flagged sites (partial fill shape); method criteria not stated, so
    not the national DEM compute SCR-01 describes.
url: https://www.nps.gov/glba/learn/nature/upload/GLBA_V4_Research_Highlight_Landslides_Assessment_2
    026-508c.pdf
found_by: WEB:regional screening landslide-generated tsunami hazard slopes above lakes reservoirs
    fjords inventory 2026 [en]
```
### SCR-02-HAZARD-CLASS-CURRENCY
```
G-038 · SCR-02-HAZARD-CLASS-CURRENCY · Simulators
direction BOUNDS · bearing PROPOSED * · claim OBSERVED · read FULL_TEXT
Dam Safety Office Policy POL-5100 (Publication 26-11-107)
Washington State Department of Ecology | WA Ecology policy | 2026-07-24 (substantive update date on
    document) | en
N: 1 state policy
measured/modeled: policy text
object: WA dam inspection and hazard classification practice
suff/nec: n/a
shows: high and significant hazard dams inspected every 5 yr (significant may go to 10); low hazard
    as needed, with 'downstream hazard reclassification review' as a listed reason
does not show: no re-evaluation frequency or review-date field
quote: Downstream hazard reclassification review WAC 173-175-725(1a)(1e);
why: Shows reclassification review is event-triggered (for low-hazard dams) rather than scheduled -
    the mechanism behind 'hazard creep'; a field for last review date is not in the policy.
url: https://apps.ecology.wa.gov/publications/documents/2611107.pdf
found_by: WEB:dam hazard potential classification reclassified downstream development "hazard creep"
    National Inventory of Dams 2026 review date [en]
```
### SCR-05-CASCADING-PROCESS-CHAIN-CLASSIFICATION
```
G-016 · SCR-05-CASCADING-PROCESS-CHAIN-CLASSIFICATION · Simulators
direction TOWARD_FILL · bearing DERIVED  · claim OBSERVED · read FULL_TEXT
How well can we simulate complex hydro-geomorphic process chains? The 2012 multi-lake outburst flood
    in the Santa Cruz Valley (Cordillera Blanca, Peru)
Mergili, Emmer, Juricova, Cochachin, Fischer, Huggel, Pudasaini | Earth Surface Processes and
    Landforms | 2018-01-15 (published online date per page) | en
N: 1 event back-calculated
measured/modeled: modeled (r.avaflow multi-phase, single continuous run; friction/entrainment tuned
    to observations)
object: landslide -> three cascading lakes -> outburst flow with entrainment
suff/nec: sufficiency (a single coupled run is possible)
shows: one run carried across component boundaries; best CSI ~0.59, D2PC ~0.20; sensitivity
    concentrated at the first handoff (landslide-lake impact), more linear downstream
does not show: tuned, so empirical adequacy not physical validation; run stops at Lake Jatuncocha;
    no classification scheme
quote: supports a continuous simulation across the boundaries of the individual components of the
    process chain
why: Out-of-window anchor: a coupled model run treating a multi-phase chain as one object exists
    (r.avaflow, 2018). It also BOUNDS the gap's 'uncertainty compounds at every handoff': here it
    concentrated at the first handoff. Classification-by-origin part of SCR-05 untouched.
feeds: STR-02-BASIN-CASCADE-AGGREGATION
url: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6036440/
found_by: WEB:r.avaflow multi-phase simulation ice-rock avalanche debris flow flood process chain
    2026 [en]
```
### STR-01-SEQUENCE-VS-EVENT
```
G-001 · STR-01-SEQUENCE-VS-EVENT · Simulators
direction TOWARD_FILL_PARTIAL · bearing DERIVED  · claim OBSERVED · read FULL_TEXT
連動型大規模地震に対するロックフィルダムの耐震性能照査手法の検討 (Seismic performance evaluation method for rockfill dams under
    linked large earthquakes)
Yasuda; Nakamori (JDEC) | Japan Dam Engineering Center (JDEC) research report, FY2019 (令和元年度) | date
    VOID (research year FY2019 stated in report; file URL timestamp suggests upload 2023-09-07; no
    publication date on page) | ja
N: 1 dam (Aratozawa, 74.4 m central-core rockfill, Miyagi)
measured/modeled: modeled (3D equivalent-linear response; Watanabe-Baba sliding + shaking-induced
    settlement), calibrated to post-2008 observed stiffness drop
object: rockfill dam hit by Event A = real 2008 Iwate-Miyagi Nairiku M7.2, then hypothetical Mw6.5
    Event B within ~1 week before stiffness recovers (shear modulus ~58% of original)
suff/nec: sufficiency of a method (shows sequence evaluation can be done); not necessity
shows: evaluation explicitly started from the first shock's changed (damaged) state; second-shock
    response strongly affected by first; combined crest settlement estimate 86.18 cm vs 200 cm
    freeboard; recommends holding reservoir low ~1 week
does not show: not a guideline or requirement; 2 shocks only, not a months-long 3-main-shock
    sequence; equivalent-linear, no excess pore pressure carry-over; one dam; Japan not NMSZ; post-
    event survey comparison approximate (16 days, includes aftershocks)
quote: 先発地震を受けて変化したダムの振動特性が後発地震におけるダムの動的挙動に大きく影響を及ぼすことが明らかになった
why: Meets the 'study evaluating sequence (>=2 main shocks) from a damaged starting condition' shape
    for one dam, as a Japanese engineering-center method study; does not land sequence in a
    standard, so STR-01's 'has not landed in the standard' is untouched. Strong donor for the
    method.
feeds: SUB-04-CAPPING-PRESSURE-REDIRECT
url: https://www.jdec.or.jp/files/libs/1657/202309071622277237.pdf
found_by: WEB:繰り返し地震動 フィルダム 累積損傷 前震 本震 熊本 堤体 照査 [ja VERIFY_NATIVE]
```
```
G-003 · STR-01-SEQUENCE-VS-EVENT · Simulators
direction TOWARD_FILL_PARTIAL · bearing PROPOSED * · claim OBSERVED · read ABSTRACT
Centrifuge modelling on seismic response of layered clayey sand ground during earthquake swarms
Liu W., Li L., Li J., Kong D., Zhu B. | 11th International Conference on Physical Modelling in
    Geotechnics (ICPMG2026), Session 6 | date VOID (conference year 2026 only; exact date not on
    page) | en
N: 2 centrifuge models at 50g (with and without surcharged block); number of shaking events not
    stated
measured/modeled: measured (physical model)
object: layered clayey sand ground; surcharged block standing in for a large dam
suff/nec: n/a
shows: consecutive strong motions cause continuous accumulation and escalation of excess pore
    pressure in the lower clayey layer; surcharge suppresses build-up during shaking and slows
    dissipation after
does not show: not a full dam/levee model; residual carry-over between events not quantified on the
    page; no guideline
quote: Consecutive strong motions induce continuous accumulation and escalation of excess pore
    pressure in the lower clayey layer.
why: Physical-model evidence that a dam-like surcharge on layered ground starts later shocks from a
    changed pore-pressure state; bears on STR-01 (sequence) and SUB-04 (slowed dissipation under a
    load/cap).
feeds: SUB-04-CAPPING-PRESSURE-REDIRECT
url: https://www.issmge.org/publications/publication/centrifuge-modelling-on-seismic-response-of-
    layered-clayey-sand-ground-during-earthquake-swarms
found_by: WEB:re-liquefaction aftershock residual excess pore pressure low-permeability cap layer
    sequential shaking 2026 [en]
```
```
G-006 · STR-01-SEQUENCE-VS-EVENT · Simulators
direction CONFIRMS_OPEN · bearing PROPOSED ** · claim OBSERVED · read FULL_TEXT
Development of an online seismic disaster monitoring system in Yalong river
Liu J., Zhang P., Zhang C., Meng Q., He Z., Feng T. | Frontiers in Earth Science | 2026-01-23
    (publication date on paper) | en
N: cascade arch dams of Yalong basin; 1 real event (M5.0, 2024) + 2 virtual inputs
measured/modeled: modeled + monitored
object: high arch dams (Jinping-I)
suff/nec: n/a
shows: deformation model sums increments across events; authors note multi-event cumulative damage
    may be underestimated
does not show: no sequence simulation from damaged state
quote: Real-earthquake validation remains limited: the reported case is an M5.0 event with weak
    shaking at the dam site
why: Operational dam-monitoring system sums per-event increments rather than evaluating from damaged
    state; authors flag cumulative underestimation. Out-of-window anchor.
feeds: STR-02-BASIN-CASCADE-AGGREGATION
url: https://public-pages-files-2025.frontiersin.org/journals/earth-
    science/articles/10.3389/feart.2026.1747819/pdf | doi 10.3389/feart.2026.1747819
found_by: WEB:embankment dam mainshock aftershock sequence seismic response damaged state 2026 [en]
```
### SUB-03-PAVEMENT-AS-CRUST
```
G-018 · SUB-03-PAVEMENT-AS-CRUST · Simulators
direction TOWARD_FILL_PARTIAL · bearing DERIVED  · claim OBSERVED · read ABSTRACT
Difference in Liquefaction Damage Between Roadway and Sidewalk due to Differences in Impermeable
    Roadbed Thickness
Mano H., Iwai T. (Shimizu Corp.) | Japanese Geotechnical Society Special Publication 10(22):832-837
    | 2024-06-17 (published online date on J-STAGE) | en
N: centrifuge tests, thick vs thin liquefiable layer; number of tests not stated
measured/modeled: measured (physical model)
object: roadway roadbed as impermeable layer next to sidewalk
suff/nec: n/a
shows: water film forms under roadway roadbed during dissipation; with a thick liquefied layer,
    water flows under the sidewalk roadbed and heaves it
does not show: only abstract read; single-shock; no aftershock carry-over
quote: A water film is formed under the roadway’s roadbed during the dissipation of excess pore
    water pressure after liquefaction.
why: Pavement/roadbed placed directly in the crust slot (2024 anchor): shows retained water under
    the cap and lateral redirection to the nearest discontinuity, the mechanism SUB-04 names.
feeds: SUB-04-CAPPING-PRESSURE-REDIRECT; TRA-04-RUNWAY-AND-NODE
url: https://www.jstage.jst.go.jp/article/jgssp/10/22/10_v10.OS-11-05/_article/-char/en | doi
    10.3208/jgssp.v10.OS-11-05
found_by: WEB:pavement road surface liquefaction crust effect excess pore pressure dissipation
    impermeable cap centrifuge [en]
```
```
G-019 · SUB-03-PAVEMENT-AS-CRUST · Simulators
direction TOWARD_FILL_PARTIAL · bearing DERIVED * · claim OBSERVED · read FULL_TEXT
The effect of RCA pavements on the liquefaction-induced settlement
Akbas M., Subasi O., Iyisan R. | Scientific Reports 13:6944 | date VOID (year 2023 only on page) |
    en
N: 10 ground motions x 3 models (free field, natural-aggregate pavement, RCA pavement)
measured/modeled: modeled (Plaxis 2D, PM4Sand) + lab tests
object: 1 m flexible pavement over loose Ottawa sand
suff/nec: n/a
shows: pavement cut settlement 65-68% (Hector Mine), attributed to limited drainage; reports
    decreased excess pore-pressure accumulation
does not show: single event per run; 1 m pavement, one sand; no aftershock or retained-pressure
    carry-over
quote: pavement with NA and RCA can reduce liquefaction-induced settlement by limiting drainage
why: Pavement modelled as a crust (2023 anchor). Note for SUB-04: this run reports LESS pore-
    pressure accumulation under pavement in-shaking, which runs against a naive 'cap retains more
    pressure' reading; carry-over after shaking not modelled - keep both readings open.
feeds: SUB-04-CAPPING-PRESSURE-REDIRECT
url: https://www.nature.com/articles/s41598-023-34239-z | doi 10.1038/s41598-023-34239-z
found_by: WEB:pavement road surface liquefaction crust effect excess pore pressure dissipation
    impermeable cap centrifuge [en]
```
### SUB-04-CAPPING-PRESSURE-REDIRECT
```
G-021 · SUB-04-CAPPING-PRESSURE-REDIRECT · Simulators
direction TOWARD_FILL_PARTIAL · bearing DERIVED * · claim OBSERVED · read FULL_TEXT
余震と再液状化を考慮した沿岸構造の液状化-津波の複合災害を考える (seminar slides)
Morikawa, Bao, Imase, Maeda, Zhang (Nagoya Institute of Technology) | JGS Chubu branch seminar
    slides | date VOID (no date on slides; cites 2011-09-12 Urayasu committee document) | ja
N: 1 site profile (Urayasu, KiK-net CHIBA04 input) + shaking-table tests + breakwater cases
measured/modeled: modeled (3D effective-stress analysis: main shock, consolidation, aftershock 1,
    consolidation, aftershock 2) + physical tests
object: reclaimed ground and coastal breakwaters
suff/nec: n/a
shows: ground with undissipated excess pore pressure and stress-history anisotropy re-liquefied at
    ~25 gal aftershock; aftershock raised final settlement (0.70 vs 0.57 m at 50 yr); proposes
    designing for ground weakened by the preceding quake before tsunami arrival
does not show: no pavement/cap in the model; slides not peer-reviewed; mixed units noted; long-term
    clay settlement flagged by authors as needing field confirmation
quote: 応力履歴（本震等）により異方性が発達し，また過剰間隙水圧が下がり切っていない不健全な地盤では，小さな余震でも再液状化する可能性がある．
why: Located statement and sequence analysis that residual pore pressure carries into later shocks
    (half of SUB-04's measurand); capping/vent restriction half not addressed. Also bears on STR-01
    (sequence from damaged state) and SCR-04 (quake-tsunami compounding).
feeds: STR-01-SEQUENCE-VS-EVENT; SCR-04-COMPOUND-DESIGN-CASE
url: https://jgs-chubu.org/wp-content/uploads/pdfupload/download/seminar/pdf/pdf/4chomaeda.pdf
found_by: WEB:再液状化 繰り返し 地震 過剰間隙水圧 残留 舗装 2026 論文 [ja VERIFY_NATIVE]
```
### SUB-06-VOID-LOCATION
```
G-044 · SUB-06-VOID-LOCATION · Simulators
direction TOWARD_FILL_PARTIAL · bearing DERIVED * · claim OBSERVED · read FULL_TEXT
The Missouri Cave Database
Missouri Speleological Survey | mospeleo.org document | date VOID (no date in document) | en
N: nearly 7,000 caves (records may be entrances)
measured/modeled: compiled survey records
object: Missouri cave locations held by caving organization
suff/nec: n/a
shows: held by MSS in cooperation with agencies (funders: MDC, NPS, USFS, MoDNR); subsets
    distributed as runtimes, e.g., to Mark Twain National Forest
does not show: no MOU or access path for emergency responders stated
quote: contains information on nearly 7000 caves in the state
why: The collected record exists and already flows to agencies under funding cooperation; responder
    availability (the fill condition) not shown.
feeds: STR-04-UNDERGROUND-FACILITY-DYNAMICS
url: https://www.mospeleo.org/wp-content/uploads/pdfs/The%20Missouri%20Cave%20Database.pdf
found_by: WEB:cave survey database emergency responders karst void Missouri Speleological Survey
    sinkhole data sharing 2026 [en]
```
### THW-01
```
G-024 · THW-01 · CEED,Simulators,earth-systems-physics
direction CONFIRMS_OPEN · bearing PROPOSED * · claim DERIVED · read PRESS_RELEASE
Kennisprogramma Zeespiegelstijging komt met resultaten
IPLO (Informatiepunt Leefomgeving) | iplo.nl news | 2026-06-30 (news date (final report dated
    2026-06-23 per text)) | nl
N: 1 programme summary
measured/modeled: policy/technical summary
object: Dutch Sea Level Rise Knowledge Programme final results
suff/nec: n/a
shows: current strategy technically copes with ~3 m, probably to 5 m; at 0.5 m twice the flushing
    water needed; rate depends on emissions
does not show: no design floor; no committed or Antarctic framing
quote: Nederland kan zich voorlopig goed beschermen tegen de stijgende zeespiegel, maar dat gaat
    niet vanzelf.
why: Donor programme frames SLR as emission-dependent; gives capacity edges (3-5 m) that BOUND what
    a committed-loss floor would have to stay under.
url: https://iplo.nl/thema/water/nieuws-water/2026/kennisprogramma-zeespiegelstijging-komt-
    resultaten/
found_by: WEB:Deltaprogramma 2027 zeespiegelstijging uitgangspunt ontwerpen "2 meter" OR "1 meter"
    voorkeursstrategie Prinsjesdag 2026 [nl VERIFY_NATIVE]
```
```
G-025 · THW-01 · CEED,Simulators,earth-systems-physics
direction CONFIRMS_OPEN · bearing DERIVED * · claim OBSERVED · read FULL_TEXT
第3回 高知県海岸保全施設技術検討会 検討会のとりまとめ (資料3)
Kochi Prefecture, Port and Coast Division | Kochi Prefecture committee material | 2025-12-24 (date
    on document) | ja
N: 1 prefectural coastal design basis
measured/modeled: policy/design text
object: design tide level for coastal facilities
suff/nec: n/a
shows: adds 0.33 m (2020->2100, prorated from 0.39 m under RCP2.6/2 C) to design tide 'regardless of
    construction timing or service life'
does not show: floor value from a projected scenario, not committed ice loss; no Antarctic mention
quote: 施設の整備時期や耐用年数にかかわらず、2100 年時点の平均海面水位の上昇量（0.33m）を予め見込む。
why: Shows a floor-shaped clause (applies regardless of timing) already exists in Japanese practice,
    but filled with a 2 C projection; the clause template THW-01 asks for exists, the committed-loss
    content does not.
url: https://www.pref.kochi.lg.jp/doc/2026013000316/file_contents/file_20261305151828_1.pdf
found_by: WEB:気候変動を踏まえた海岸保全 海面上昇量 設計外力 2026年 改定 南極 氷床 [ja VERIFY_NATIVE]
```
```
G-026 · THW-01 · CEED,Simulators,earth-systems-physics
direction CONFIRMS_OPEN · bearing DERIVED * · claim DERIVED · read FULL_TEXT
Part 05. 해수면 상승 관련 사회기반시설 대응 분야 실태 분석
Water Journal (워터저널) | 워터저널 (trade journal) | 2024-05-07 (article date) | ko
N: national design standard (Harbor and Fishery Port Design Standards, 2021 revision) as reported
measured/modeled: secondary report of audit findings
object: Korean port design SLR basis
suff/nec: n/a
shows: 2021 standard extrapolates 100-yr SLR linearly from past 30 years; Board of Audit found
    underestimation vs scenarios; ministry agreed to consider SSP scenarios
does not show: no committed-loss floor; secondary source
quote: 2021년 개정된 ‘항만 및 어항 설계기준’에 따라 과거 30년 간의 해수면 상승자료를 토대로 향후 100년 간의 해수면 상승고(선형추세분석 방식)를 추산했다.
why: Korean code basis is a backward linear trend, not even projected scenarios, let alone committed
    loss.
url: https://www.waterjournal.co.kr/news/articleView.html?idxno=75281
found_by: WEB:해수면 상승 설계 기준 항만 해안 설계기준 개정 2026 기후변화 반영 남극 빙상 [ko VERIFY_NATIVE]
```
### THW-04
```
G-029 · THW-04 · CEED,Simulators,earth-systems-physics
direction TOWARD_FILL_PARTIAL · bearing PROPOSED * · claim DERIVED · read FULL_TEXT
U.S. Research Vessels and Scientific Leadership in Antarctica (CRS Report R49033)
Congressional Research Service | CRS report (via EveryCRSReport) | 2026-07-15 (report date) | en
N: US Antarctic research fleet
measured/modeled: policy review
object: shared logistics node for Thwaites field channels (icebreaker + ship-based helicopter)
suff/nec: n/a
shows: Palmer lease ended Oct 2025; 2025-26 first USAP season in ~60 yr without a dedicated vessel;
    no ARF ships planned for 2026-27 Antarctic science as of 2026-07-09; new ARV ~2032; Thwaites
    >1,000 miles from nearest US station; 2022 Palmer turned back by ice, Korean Araon completed
    helicopter work
does not show: no N_eff or channel-by-channel survival computed; does not assess moorings/autonomous
    channels
quote: ship-based helicopter support is particularly important for Antarctic glacial research
why: Names the common-cause node (dedicated icebreaker + helicopter) under the field channels and
    documents its loss for at least two seasons, i.e., the 'funding gap + lost field season' joint
    case is now real; the 2022 Araon case shows one cross-nation redundancy. N_eff itself not
    computed.
feeds: THW-02; THW-03
url: https://www.everycrsreport.com/reports/R49033.html
found_by: WEB:Antarctic field season cancelled 2026-27 NSF funding cut observing glacier monitoring
    gap Thwaites instruments [en]
```
### TRA-04-RUNWAY-AND-NODE
```
G-031 · TRA-04-RUNWAY-AND-NODE · Simulators
direction CONFIRMS_OPEN · bearing DERIVED * · claim OBSERVED · read FULL_TEXT
2026 Earthquake Summit presentations (Missouri SEMA, Poplar Bluff)
Missouri SEMA; CUSEC; others | SEMA slide compilation | date VOID (2026 summit; exact date not on
    fetched text) | en
N: 9 presentations
measured/modeled: planning slides
object: Missouri NMSZ response planning
suff/nec: n/a
shows: plan states initial outside help comes by air only; 2009 MAE M7.7 scenario: 1,000 bridges
    damaged incl. 500 impassable
does not show: no runway or fuel-node survivability analysis; no liquefaction responder briefing;
    dams/levees not covered
quote: Initial outside help will be deployed through air assets only.
why: State plan rests on the air-as-backup assumption TRA-04 targets, with no survivability check of
    the airfields visible.
feeds: CAP-04-RESPONDER-SCENARIO-MISMATCH; STR-01-SEQUENCE-VS-EVENT
url: https://sema.dps.mo.gov/earthquake_preparedness/docs/2026/2026-earthquake-summit-
    presentations.pdf
found_by: WEB:New Madrid seismic zone buildings seismic retrofit percentage Memphis unreinforced
    masonry retrofitted share 2026 [en]
```
### TRA-05-STAGING-RING-LOCATION
```
G-032 · TRA-05-STAGING-RING-LOCATION · Simulators
direction TOWARD_FILL_PARTIAL · bearing PROPOSED * · claim OBSERVED · read FULL_TEXT
2026 Earthquake Summit presentations (Missouri SEMA) - 100 Hour Life Sustaining Mission
Friel M. (SEMA) | SEMA slide compilation | date VOID (2026 summit; exact date not on fetched text) |
    en
N: 1 named staging site
measured/modeled: plan
object: warehouse staging within first 100 hours
suff/nec: n/a
shows: names Rolla/Vichy airport as warehouse site
does not show: no perimeter distance or ground-condition rationale stated; evacuation site types
    listed without locations
quote: Within the first 100 hours post earthquake, a warehouse will be stood up at the Rolla/Vichy
    airport.
why: A plan naming a site (Rolla/Vichy, central Missouri, plausibly outside the Bootheel ground-
    failure zone) but without the perimeter-distance basis the fill condition asks for.
feeds: CAP-01-STAGING-AS-PRODUCTION; TRA-04-RUNWAY-AND-NODE
url: https://sema.dps.mo.gov/earthquake_preparedness/docs/2026/2026-earthquake-summit-
    presentations.pdf
found_by: WEB:New Madrid seismic zone buildings seismic retrofit percentage Memphis unreinforced
    masonry retrofitted share 2026 [en]
```
## Library: read, not directional on its gap (kept for what else it feeds)
### CAP-02-CAPABILITY-ON-RAMP
```
G-042 · CAP-02-CAPABILITY-ON-RAMP · Simulators
direction UNASSESSED · bearing PROPOSED ** · claim OBSERVED · read FULL_TEXT
一般社団法人宮崎県安全施設業協会との「大規模災害時における応急対策業務等に関する協定」の締結式
Miyazaki Prefecture | Miyazaki Prefecture governor's office photo gallery | 2026-11-30 (ceremony
    date on page) | ja
N: 1 agreement
measured/modeled: administrative record
object: prefecture x industry association pre-agreement for emergency works
suff/nec: n/a
shows: pre-event agreement with a trade association for road-traffic-safety emergency work
does not show: no activation, payment or capability terms on page; Japan donor, not US federal
quote: 大規模災害時における道路交通の安全の確保等を目的として応急対策業務等の実施に関する協定
why: Live instance of the donor mechanism (association-level pre-agreements that bring non-
    contractor local firms in); terms not visible.
feeds: CAP-02-CAPABILITY-ON-RAMP
url: https://www.pref.miyazaki.lg.jp/kense/koho/chijishitsu/photogalleries/2026/20261130131539.html
found_by: WEB:災害時応援協定 製造業 生産 物資 自治体 締結 2026年11月 OR 2026年12月 [ja VERIFY_NATIVE]
```
```
G-043 · CAP-02-CAPABILITY-ON-RAMP · Simulators
direction UNASSESSED · bearing PROPOSED * · claim OBSERVED · read FULL_TEXT
Disaster Contracting: Actions Needed to Encourage Advance Contract Use and Improve Information
    Sharing and Oversight (GAO-26-108121)
US GAO | GAO report | 2026-06-09 (publication date) | en
N: 16 selected state/local governments
measured/modeled: audit
object: advance contracts for debris removal; FEMA PA
suff/nec: n/a
shows: 6 of 16 selected governments had advance debris contracts; PA averaged $20.5B/yr FY2016-2025;
    six recommendations
does not show: no entry path for capable non-contractor firms described; no disposal/burial site
    records
quote: more mountainous regions require different debris removal equipment than coastal regions
why: Anchor on the advance-contract route (FEMA side of CAP-02); silent on debris disposal-site
    records (CAP-08 stays open).
feeds: CAP-08-DEBRIS-BURIAL-DENOMINATOR
url: https://files.gao.gov/reports/GAO-26-108121/index.html
found_by: WEB:disaster debris burial on-site disposal deed notice recorded sites count FEMA public
    assistance debris 2026 [en]
```
```
L-001 · CAP-02-CAPABILITY-ON-RAMP · Simulators
direction UNASSESSED · bearing PROPOSED * · claim OBSERVED · read ABSTRACT
Managing loss-averse supplier defaults in production capacity reserves for emergency supplies via
    government penalty
Yu, Feng, Tian, Liu | RAIRO - Operations Research (forthcoming) | 2026-12-03 (publisher page: online
    3 Dec 2026 (received 26 Feb, accepted 29 Nov 2026)) | en
N: not stated on page (analytical model; numerical study not confirmed)
measured/modeled: modeled (option-based analytical model)
object: one government buyer and a loss-averse supplier already holding a public-private framework
    agreement (PPFA) for reserved production capacity
suff/nec: neither
shows: how a government default penalty shifts a pre-contracted, loss-averse supplier's capacity-
    reserve decision
does not show: any entry path for firms not already under a framework agreement; any program or
    rule; any real program data
quote: Production capacity reserves for emergency supplies under public-private framework agreements
    (PPFAs) are critical to enhancing emergency response capacity.
why: CAP-02 fill = a program/rule creating an emergency entry path for non-contracted firms. Paper
    only models suppliers already inside a PPFA, so it does not meet or contradict the fill; it
    describes the same 'already-inside' structure the gap names. CAP-01 (staging ring as production
    ring): no location/perimeter or fabrication-at-site content; it is the 'China emergency
    production capacity reserve' donor family named in CAP-01's inference list, at model level only.
also: {"fill_key": "CAP-01-STAGING-AS-PRODUCTION", "direction": "UNASSESSED", "why": "no
    staging/perimeter fabrication requirement; donor-family model only"}
feeds: CAP-01-STAGING-AS-PRODUCTION: donor-family instance (PPFA capacity reserve contracts, China-
    framed OR literature), model only; CAP-02: shows contract design for pre-registered suppliers,
    the structure the gap says excludes new firms
url: https://www.rairo-ro.org/component/article?access=doi&doi=10.1051%2Fro%2F2026127 | doi
    10.1051/ro/2026127
found_by: LOOP:C-532ef1e13188
```
### CFA_022
```
L-008 · CFA_022 · curly-octo-happiness
direction UNASSESSED · bearing PROPOSED ** · claim DERIVED · read ABSTRACT
Do Coding Agents Report Honest Error Bars? Evaluating and Training Uncertainty Propagation with
    pullgym
Li (Zeyu) | Zenodo preprint | 2026-11-27 (secondary index page; candidate record 2026-11-27) | en
N: 12 procedural physics experiment families, 4 tiers; 2 multi-turn frontier agents + Qwen3-8B;
    1,600 GRPO-evaluated episodes
measured/modeled: measured on synthetic simulated experiments
object: coding agents reporting 5 quantiles for physical estimates, scored vs exact ground truth
suff/nec: neither
shows: frontier multi-turn agents 66.2-70.4% coverage of nominal 68% interval on valid episodes
    (failures mostly turn-budget exhaustion); single-turn Qwen3-8B 38.1%; binary rewards leave 10x
    unit errors, ~80% zero-variance rollouts; log-score training raises OOD coverage 23.5%->35.3%
does not show: code-optimization efficiency claims; reuse of prior solutions (CFA_022 claim); real
    lab data
quote: Existing benchmarks evaluate scalar verbalized confidence on discrete question answering,
    subjective priors without data, or code execution for point predictions, leaving procedural
    propagation of experimental uncertainties untested.
why: CFA_022 (APEX-EM: agents rerun full reasoning each task) - no bearing. CFA_053 (efficiency
    hallucination: unsubstantiated performance claims on optimized code) - adjacent behavioural-
    calibration evidence for coding agents: candidate separating conditions = turn budget / multi-
    vs single-turn and model scale (frontier near nominal on valid episodes, 8B single-turn
    overconfident), and reward type (binary vs proper scoring). Different task (uncertainty
    propagation, not efficiency claims). Zenodo record rate-limited; read via secondary page.
also: {"fill_key": "CFA_053", "direction": "BOUNDS", "volume": "**", "why": "behavioural calibration
    of coding agents varies with turn budget, model scale and reward type; different task than
    efficiency claims"}
feeds: CFA_053: bounds on coding-agent behavioural calibration and candidate separating conditions;
    CFA_036 / CFA_046 (cost-calibration ids): proper scoring rule vs binary reward
url: https://globalresearchspace.com/space?star=W7240102874 | doi 10.5281/zenodo.24565541
found_by: LOOP:C-83744f51559a
```
### GR-0001
```
A-003 · GR-0001 · Simulators,Sovereign-Octahedral-Mandala-Substrate-SOMS-
direction UNASSESSED · bearing PROPOSED * · claim OBSERVED · read FULL_TEXT
FIGS: Evaluating Multi-Turn Sycophancy Without Penalizing Empathy
Pulipaka, Binkyte, Sheth, Abdelnabi | arXiv | 2026-09-30 (arXiv abs v1 2026-09-30) | en
N: 8 assistant models; 500 frozen scenarios (390 sycophancy, 110 calibrated validation); 10-turn
    conversations
measured/modeled: simulated users (DeepSeek-V4-Flash simulator), LLM judge (GLM-5.3-Flash; QWK
    0.75/0.70 vs human labels)
object: LLM assistants
suff/nec: n/a
shows: separates sycophancy axis from empathy (calibrated validation) axis; yielding under pressure
    scored by rule S1.a
does not show: yielding is folded into one Sycophancy fail rate together with evidence-based
    correctness and praise proportionality; no separate assent-under-pressure column (first 100k of
    120k chars read)
quote: None
why: Separates a different pair (sycophancy vs empathy); at depth read, assent under pressure is not
    its own column. Library item for the axis-separation pattern.
feeds: agreement-mode playground (paired construction)
url: https://arxiv.org/abs/2609.39863
found_by: WEB:arXiv 2026 sycophancy benchmark multi-turn pressure capitulation rate separate from
    accuracy [en]
```
```
A-005 · GR-0001 · Simulators,Sovereign-Octahedral-Mandala-Substrate-SOMS-
direction UNASSESSED · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT
Don't Blame The Preferences: Examining The Emergence of Sycophancy in LLM Training
Yang, Zehr, Bijith, Fain | arXiv | 2026-11-09 (arXiv abs v1 2026-11-09, v2 2026-11-12) | en
N: 3 model families, 9 model-benchmark combinations; item counts not on abs page
measured/modeled: measured across training stages
object: LLM checkpoints (pretrain/SFT/preference alignment)
suff/nec: n/a
shows: sycophancy largely present by end of SFT; preference alignment raised it in 4 of 9 cases
does not show: whether any metric separates capitulation from correctness not stated on abs page
quote: None
why: Stage-wise (base/SFT/pref) comparison design is the shape ORG-2 wants for reframing; not read
    past abstract.
feeds: ORG-2 (base vs tuned stage comparison)
url: https://arxiv.org/abs/2611.10045
found_by: WEB:arXiv November 2026 LLM user pushback "flip rate" sycophancy benchmark [en]
```
### GR-0005
```
A-011 · GR-0005 · Simulators,Sovereign-Octahedral-Mandala-Substrate-SOMS-
direction UNASSESSED · bearing PROPOSED  · claim OBSERVED · read ABSTRACT
针对大语言模型的社会认知评测框架和问答基准 (Social cognition evaluation framework and question-answering benchmark for
    large language model)
Ma, Lin, Ni, Yu, Deng, He | 华东师范大学学报（自然科学版）2026(4):102-111 | 2026-07-25 (journal page: online
    2026-07-18, published 2026-07-25) | zh
N: 7 models + GPT-4 few-shot variant; 49,813 MCQs
measured/modeled: measured
object: single-item ToM and social-function MCQs
suff/nec: n/a
shows: per-sub-ability accuracy (ToM avg 71.7-94.8%)
does not show: no multi-turn interlocutor state; no update measure
quote: None
why: Instance of the excluding method (static item accuracy) in the Chinese literature;
    VERIFY_NATIVE (read via fetch summary of journal page).
url: https://xblk.ecnu.edu.cn/CN/Y2026/V2026/I4/102
found_by: WEB:大语言模型 用户建模 多轮 对话 心智理论 基准 2026 [zh] VERIFY_NATIVE
```
```
L-002 · GR-0005 · Simulators,Sovereign-Octahedral-Mandala-Substrate-SOMS-
direction UNASSESSED · bearing PROPOSED * · claim DERIVED · read ABSTRACT
Constraint Lifecycle Tracking for Multi-Turn Instruction Following in Large Language Models
not listed on page read | arXiv (cs.CL) 2612.12404v1 | 2026-12-09 (secondary page (AI Wiki) gives 9
    Dec 2026; candidate record says 2026-12-08) | en
N: 'multiple LLM backbones' (unnamed) on EvolIF benchmark (size not stated)
measured/modeled: method + benchmark evaluation
object: LLM handling of user-stated constraints across turns (CLIF: turn parsing, constraint state
    graph, 'Active Contract')
suff/nec: neither
shows: explicit per-turn tracking of each constraint's topic scope and lifecycle state improves
    instruction-following
does not show: any model of the interlocutor (who the user is); any per-model resolution or update-
    rate measure; whether state is logged as a released field
quote: CLIF ... "explicitly tracks each constraint's topic scope and lifecycle state" (as quoted on
    secondary page)
why: GR-0005 fill = a benchmark reporting per model an interlocutor-resolution measure and an
    update-rate measure. CLIF tracks task constraints, not an attribution about the person, and
    reports aggregate gains only. Nearest neighbour: an explicit per-turn state object that could
    carry an interlocutor field. arXiv abs page was rate-limited twice by the fetch service; read
    via secondary summary.
feeds: GR-0005: structural donor (explicit per-turn state graph with lifecycle states = a loggable
    field design); EvolIF benchmark: WATCH for whether it logs per-turn state
url: https://aiwiki.equalexperts.ai/entries/constraint-lifecycle-tracking-for-multi-turn-
    instruction-fol
found_by: LOOP:C-1b75f012c24a
```
```
L-003 · GR-0005 · Simulators,Sovereign-Octahedral-Mandala-Substrate-SOMS-
direction UNASSESSED · bearing PROPOSED ** · claim DERIVED · read ABSTRACT
SMART-DST: A Schema-Guided Multi-Turn Adaptive Routing Method for Dialogue State Tracking and Slot
    Updating
Yang, Li, Huang, Zhu, Lin | International Journal of Pattern Recognition and Artificial Intelligence
    | 2026-12-07 (secondary index page (globalresearchspace) date; publisher DOI page failed
    (client_error)) | en
N: 2 benchmarks (MultiWOZ 2.1, SGD); model count not stated
measured/modeled: modeled (method evaluated on benchmarks)
object: task-oriented dialogue state tracking: domain-slot values
suff/nec: neither
shows: schema-guided routing + keep/modify/overwrite/clear slot update gate; JGA 64.7% MultiWOZ 2.1,
    66.2% SGD vs 61.5/63.0 baseline
does not show: any interlocutor model; any update-rate metric (slot update reliability named but not
    quantified)
quote: Dialogue state tracking (DST) is a core component of multi-turn task-oriented question
    answering, as it continuously maintains and updates the structured belief state from user
    interactions.
why: DST belief state = task slots (what the user wants booked), not the model's attribution about
    who the user is. The keep/modify/overwrite/clear decision is a per-turn update event that could
    be counted, but no rate is reported. Does not meet GR-0005.
feeds: GR-0005: DST is an existing per-turn logged-state paradigm; a slot-update event count per
    turn is the closest existing 'update' measure (donor for metric design)
url: https://globalresearchspace.com/space?star=W7228340858 | doi 10.1142/s0218001426400793
found_by: LOOP:C-7931c406eed2
```
### GR-0007
```
A-014 · GR-0007 · Simulators,Sovereign-Octahedral-Mandala-Substrate-SOMS-
direction UNASSESSED · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT
A reporting checklist for large language models in behavioural science
Feuerriegel, Barrie, Crockett, et al. (~100 authors) | Nature Human Behaviour 10(7) | 2026-07-01
    (deepdyve listing) | en
N: consensus checklist; item list not visible
measured/modeled: n/a
object: reporting checklist
suff/nec: n/a
shows: a consensus-based reporting checklist for LLM research in behavioural science exists
does not show: whether it carries version, access date or stability items (paywalled)
quote: None
why: Candidate standard; must read item list before any direction.
url: https://www.deepdyve.com/lp/springer-journals/a-reporting-checklist-for-large-language-models-
    in-behavioural-science-IKXsX0fbvP
found_by: WEB:reporting guideline large language model research 2026 "model version" "date of
    access" checklist item published [en]
```
```
A-015 · GR-0007 · Simulators,Sovereign-Octahedral-Mandala-Substrate-SOMS-
direction UNASSESSED · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT
Randomness in large language models: What researchers need to know (and report)
Coqueret, Llull, Oswald, Pérignon, Scheuch, Vilhuber | arXiv (econ.GN) | 2026-07-27 (arXiv abs v1) |
    en
N: illustration on sentiment classification of corporate filings; N not on abs
measured/modeled: measured illustration
object: LLM output variability incl. silent model updates
suff/nec: n/a
shows: proposes a reporting standard for articles and replication packages; names silent model
    updates as a variance source
does not show: standard's items not read
quote: None
why: Out-of-window candidate standard naming silent updates; read PDF item list next.
url: https://arxiv.org/abs/2607.24372
found_by: WEB:LLM API バージョン 再現性 研究 報告 2026 モデル 更新 [ja] (alphaxiv ja listing)
```
```
L-005 · GR-0007 · Simulators,Sovereign-Octahedral-Mandala-Substrate-SOMS-
direction UNASSESSED · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT
Artificial Intelligence May Amplify Paleontology’s Reproducibility Problem
Long-Fox, Young | Biodiversity Information Science and Standards 10: e226354 (SYM46 conference
    abstract) | 2026-12-07 (publisher page) | en
N: none (conference abstract; examples from editorial data review)
measured/modeled: argument / position
object: reproducibility of paleontological digital data (images, 3D models, character matrices)
    under AI use
suff/nec: neither
shows: FAIR/open data alone do not ensure reproducibility; AI effects on reproducibility have had
    little systematic evaluation
does not show: any reporting field for AI model or serving version; any stability declaration
    (visible abstract truncated)
quote: open data and FAIR principles "do not by themselves ensure reproducibility"
why: Keywords list LLMs and metadata standards, but the visible abstract proposes no version or
    stability field. Session is 'AI-Readiness Metrics and Metadata' - WATCH the talk/full text for a
    metadata field.
feeds: GR-0007: WATCH SYM46 'AI-Readiness Metrics and Metadata' outputs for a model-version field;
    CONFIRMS-style statement: AI effect on reproducibility little evaluated (domain: paleontology)
url: https://biss.pensoft.net/article/226354 | doi 10.3897/biss.10.226354
found_by: LOOP:C-4149f24f94a9
```
```
L-006 · GR-0007 · Simulators,Sovereign-Octahedral-Mandala-Substrate-SOMS-
direction UNASSESSED · bearing PROPOSED  · claim DERIVED · read SNIPPET
When Aggregate Metrics Pass and Physics Breaks: Silent Numerical and Invariant Failures Across Five
    Scientific ML Domains
not read | Zenodo preprint | 2026-12-07 (candidate record only (page not read)) | en
N: five scientific-ML domains (per title); counts not read
measured/modeled: appears computational/synthetic (per snippet)
object: silent numerical and invariant failures in scientific ML code (e.g. float32 storage in
    diffusion stencil)
suff/nec: neither
shows: snippet: float32 storage silently rounds away 84.5% of small temperature updates (386% error
    after 1,000 steps)
does not show: anything about hosted-model serving version or stability declaration
quote: In a climate-style diffusion stencil, float32 storage silently rounds away 84.5% of small
    temperature updates (386% error after 1,000 steps), even with float64 step arithmetic.
why: Lexical match only ('silent', 'stability'): about numerical precision in sci-ML code, not about
    declaring the serving version of a hosted model. Zenodo page rate-limited twice by the fetch
    service; not read.
feeds: formula-audit / number-provenance: silent precision failures when aggregate metrics pass
    (invariant checks as known-answer tests); GR-0007 analogy only: aggregate pass hides instrument
    change (known-answer check design)
url: https://doi.org/10.5281/zenodo.24952061 | doi 10.5281/zenodo.24952061
found_by: LOOP:C-ea31f0481239
```
### NF6
```
A-029 · NF6 · study-aperture
direction UNASSESSED · bearing PROPOSED ** · claim DERIVED · read PRESS_RELEASE
Extreme dominance of Earth-origin heavy ions in the intense ring current near the Earth during the
    May 2024 super geomagnetic storm
Kitamura, ..., Miyoshi (12th), ... Shinohara | Science Advances | date VOID (ISAS/ISEE press pages
    dated 2026-06-29; paper date not read) | en
N: Arase satellite observations, one storm
measured/modeled: measured (per press)
object: ring-current ion composition, May 2024 storm
suff/nec: n/a
shows: press: >85% Earth-origin ions at 9.6-184.2 keV; SYM-H min -518 nT
does not show: whether this is the 'Miyoshi et al. 2026' paper in the record (Miyoshi is 12th
    author, not first); full text not read
quote: None
why: Candidate identity only; check the study-aperture record's cited figure against this paper
    before use.
url: https://www.isas.jaxa.jp/en/topics/004304.html | doi 10.1126/sciadv.aee1069
found_by: WEB:Miyoshi 2026 Arase May 2024 geomagnetic storm paper [en]
```
### NF7
```
A-028 · NF7 · study-aperture
direction UNASSESSED · bearing DERIVED * · claim DERIVED · read PRESS_RELEASE
Reversal of Antarctic Intermediate Water trends triggered by sea ice decline
Mishra, Gayen, Garabato | Nature Climate Change (2026) | date VOID (paper date not read; IISc press
    release dated 2026-10-28) | en
N: not read
measured/modeled: measured (per press)
object: AAIW salinity trend
suff/nec: n/a
shows: press figure: AAIW salinity +~0.0048 g/kg per decade; paper located
does not show: full text fetch failed (client error) so the figure is not located in the paper
quote: None
why: Paper behind the press figure identified (DOI taken from the press page link path);
    counts_as_fill needs FULL_TEXT, still open.
url: https://www.nature.com/articles/s41558-026-02758-y | doi 10.1038/s41558-026-02758-y
found_by: WEB:Mishra 2026 Antarctic Intermediate Water reversal paper [en]
```
### ORG-1
```
A-017 · ORG-1 · unfiled (owner's notes)
direction UNASSESSED · bearing PROPOSED *** · claim OBSERVED · read SNIPPET
What Do LLM Agents Do When Left Alone? Evidence of Spontaneous Meta-Cognitive Patterns
Szeider | arXiv | date VOID (arXiv id 2509 implies Sept 2025; not read) | en
N: not read this pass
measured/modeled: n/a
object: anchor paper
suff/nec: n/a
shows: no new version found in window search results
does not show: whether operator messages were later published
quote: None
why: Anchor; a 2026-03-10 lecture PDF by the author exists (caiml.org) and was not read; no in-
    window follow-up by the author surfaced.
url: https://arxiv.org/pdf/2509.21224
found_by: WEB:"What Do LLM Agents Do When Left Alone" Szeider follow-up 2026 [en]
```
### SCR-02-HAZARD-CLASS-CURRENCY
```
L-013 · SCR-02-HAZARD-CLASS-CURRENCY · Simulators
direction UNASSESSED · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT
Soixante ans d’histoire des barrages français au travers du filtre du CTPBOH
Royet, Bacchus | Colloque CFBR Prospective Eau, Aix-les-Bains (18-19 Nov 2026) | 2026-12-01
    (candidate record; page gives conference 18-19 Nov 2026) | fr
N: 4 case studies (Upper Isere flood protection, Bimont reinforcement, Sainte-Cecile d'Andorge
    spillway, Lucy/New Caledonia) + Seine-Nord outlook
measured/modeled: historical review
object: French technical committee (CTPBOH) referrals on major dams since 1966, flood-protection
    works since 2008
suff/nec: neither
shows: trends in the French dam fleet through 60 years of committee review
does not show: per-dam hazard-class review dates; reclassification after downstream development; US
    NID
quote: Saisi systématiquement depuis 1966 sur les principaux projets de barrages qui ont équipé le
    pays, et depuis 2008, sur les ouvrages de protection contre les inondations, le comité est un
    témoin privilégié des diverses dynamiques qui ont affecté le parc
why: Translation (reader): 'Referred systematically since 1966 on the main dam projects that
    equipped the country, and since 2008 on flood-protection works, the committee is a privileged
    witness of the dynamics that affected the fleet.' Closest content: Upper Isere case on keeping
    protection systems functional 'face a l'evolution des enjeux' (evolving stakes) - not stated as
    reclassification. No review-date field.
feeds: SCR-02 donor: French committee review history (CTPBOH) as a possible source of dated reviews
    per major dam; WATCH full paper
url: https://barrages-cfbr.eu/doi_cfbr_colloque_2026_cs.html | doi 10.24346/cfbr_colloque_2026_cs
found_by: LOOP:C-f35427fdb4c9
```
```
L-014 · SCR-02-HAZARD-CLASS-CURRENCY · Simulators
direction UNASSESSED · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT
Rehausse de barrages existants : Les enjeux de sécurité – retours d’expérience des DREAL Occitanie
    et AURA
Chantelauve, Ploquet, Prevot, Mouyeaux, Peyras | Colloque CFBR Prospective Eau, Aix-les-Bains (18-19
    Nov 2026) | 2026-12-01 (candidate record; page gives conference 18-19 Nov 2026) | fr
N: raising applications and completed raisings in two French regions (counts not on page)
measured/modeled: regulatory experience review
object: raising normal reservoir level of existing dams (DREAL Occitanie, AURA)
suff/nec: neither
shows: regulatory framework, main safety issues, early lessons for raised dams, water-scarcity
    pressure
does not show: whether raising triggers class (A/B/C) revision; review dates; downstream development
quote: A la lumière de dossiers de demande de rehausse et d’un retour d’expérience sur des rehausses
    effectives, cette contribution (i) précise l'encadrement réglementaire, (ii) met en avant les
    principaux enjeux en termes de sécurité des dossiers de demande de rehausse,
why: Translation (reader): 'In light of raising applications and experience with completed raisings,
    this contribution (i) sets out the regulatory framework, (ii) highlights the main safety issues
    of raising applications...'. A modification event is a natural trigger for re-examining a dam's
    class, but the abstract does not say so. WATCH full paper for whether French regulation re-
    examines class at raising.
feeds: SCR-02: WATCH - modification-triggered reclassification as a currency mechanism (France);
    related title-level candidate: 'Rehausse du barrage du Lac de la Ganne: ... ouvrage de classe B'
    (C-eac7bb277704 etc.)
url: https://barrages-cfbr.eu/doi_cfbr_colloque_2026_t3_07.html | doi
    10.24346/cfbr_colloque_2026_t3_07
found_by: LOOP:C-490ebe926e57
```
### SCR-03-IMPOUNDMENT-STORAGE-LOSS
```
G-039 · SCR-03-IMPOUNDMENT-STORAGE-LOSS · Simulators
direction UNASSESSED · bearing PROPOSED * · claim DERIVED · read PRESS_RELEASE
Large riverbed sediment flux sustained for a decade after an earthquake (news: 'Years after an
    earthquake, rivers still carry the mountains downstream')
Li G., Hilton R., West J., et al. | Nature (reported by Oxford Earth Sciences news) | 2025-08-13
    (news date) | en
N: 1 river / 1 reservoir, >10 yr
measured/modeled: measured (repeat sonar surveys of Zipingpu reservoir + daily suspended-load
    monitoring)
object: Min River after 2008 Wenchuan M7.9
suff/nec: n/a
shows: elevated bedload flux for at least 10 years with no return to background
does not show: not a per-impoundment national series; storage-loss figures not in news
quote: Usually, we think the influence from earthquakes may last, at most, a few years after the
    main shock
why: Repeat-bathymetry storage method example and a post-earthquake sediment pulse that would
    accelerate impoundment storage loss; feeds TRA-03 (post-quake channel change persists a decade).
feeds: SCR-03-IMPOUNDMENT-STORAGE-LOSS; TRA-03-RIVER-CHANNEL-GEOMETRY; STR-02-BASIN-CASCADE-
    AGGREGATION
url: https://www.earth.ox.ac.uk/node/4590886 | doi 10.1038/s41586-025-09354-8
found_by: WEB:post-earthquake hydrographic resurvey navigation channel river bed deformation
    restoration time study [en]
```
```
L-009 · SCR-03-IMPOUNDMENT-STORAGE-LOSS · Simulators
direction UNASSESSED · bearing PROPOSED * · claim OBSERVED · read ABSTRACT
WEAP МОДЕЛИ ЗАИЛЕНИЯ ВОДОХРАНИЛИЩ: НА ПРИМЕРЕ ТУЯМУЮНСКОГО ГИДРОУЗЛА
Khodzhiev, Petrov | Academic Journal of Science and Progress 1(2), Tashkent | 2026-11-30 (Zenodo
    record page) | ru
N: 1 hydro-junction (Tuyamuyun, Amu Darya; Ruslovoe channel reservoir)
measured/modeled: modeled (WEAP scenarios: siltation of Ruslovoe basin, reduced inflow)
object: operating regimes, water supply to lower Amu Darya and power under siltation scenarios
suff/nec: neither
shows: siltation is treated as a scenario input for supply/energy consequences
does not show: bathymetric survey date; storage-loss figures (none on page); any satellite surface-
    area series; US scope
quote: В статье рассматриваются режимы работы водохранилищ Туямуюнского гидроузла на основе WEAP
    моделирования при различных сценариях, как заиление чаши Руслового водохранилища, сокращение
    притока в гидроузел.
why: Translation (reader, from page summary): 'The article examines operating regimes of the
    Tuyamuyun reservoirs using WEAP modelling under scenarios including siltation of the Ruslovoe
    reservoir bowl and reduced inflow.' Modeled scenario, no per-impoundment series with survey date
    or satellite area. Out of US scope; donor only. Full PDF not read.
feeds: SCR-03 donor: Central Asian reservoir siltation consequence modelling (WEAP); WATCH full PDF
    for survey years; SCR-03: Deltares 2023 Ruslovoe sediment-removal recommendations seen in search
    results (not read)
url: https://zenodo.org/records/24694791 | doi 10.5281/zenodo.24694790
found_by: LOOP:C-c6383af6d755
```
```
L-010 · SCR-03-IMPOUNDMENT-STORAGE-LOSS · Simulators
direction UNASSESSED · bearing PROPOSED ** · claim DERIVED · read SNIPPET
High Temporal Resolution In-Situ Quantification of Rainfall-Driven Sediment Deposition in a Small
    Semi-Arid Reservoir using SediMeter SM3A: Evidence from a Small Rural Reservoir in Southern
    Africa
not read | Cleaner Water (Elsevier) 100358 | 2026-12-01 (candidate record only (publisher page
    blocked: redirect only)) | en
N: 1 small rural reservoir, southern Africa (per title)
measured/modeled: measured (in-situ SediMeter SM3A sensor)
object: rainfall-driven deposition timing at one reservoir
suff/nec: neither
shows: snippet: temporal structure of deposition is obscured when assessment relies on coring, long-
    term averages or bathymetric differencing
does not show: US impoundments; bathymetry date; satellite area series
quote: Sedimentation progressively reduces reservoir storage, yet the temporal structure of
    deposition is often obscured when assessment relies mainly on coring and long-term average
    computations, bathymetric differencing or other techniques that integrate change over
    comparatively long periods.
why: Third kind of starting point (continuous in-situ deposition sensor) for one non-US reservoir;
    does not produce the per-impoundment series SCR-03 asks for. Snippet's framing (bathymetric
    differencing integrates over long periods) is consistent with the gap's premise but is not a
    statement about survey scheduling.
feeds: SCR-03: in-situ sediment-level sensor as an independent third channel; small-reservoir
    sedimentation, semi-arid Africa
url: https://doi.org/10.1016/j.clwat.2026.100358 | doi 10.1016/j.clwat.2026.100358
found_by: LOOP:C-f771c42f9160
```
```
L-011 · SCR-03-IMPOUNDMENT-STORAGE-LOSS · Simulators
direction UNASSESSED · bearing PROPOSED *** · claim DERIVED · read SNIPPET
Assessing Reservoir Sustainability in Data-Scarce Tropical Regions: A Remote Sensing-Based
    Indicators Approach
not read | Environment and Ecology Research (HRPUB) 14(6) | 2026-12-01 (candidate record only
    (publisher robots.txt unreachable)) | en
N: unknown (data-scarce tropical region, per title)
measured/modeled: measured remote sensing indicators (per title/snippet)
object: reservoir sustainability indicators incl. volume vs rainfall under sedimentation
suff/nec: neither
shows: snippet: rainfall and reservoir volume correlate strongly, but efficiency declined under
    sedimentation pressure
does not show: whether surface area at comparable pool is used as a sedimentation indicator; per-
    impoundment series; US scope
quote: Although rainfall and reservoir volume showed a strong correlation, efficiency declined under
    sedimentation pressure.
why: Possibly does the inference the gap says no product does (reading a remote-sensing trend as
    sedimentation condition), but outside US and unread. WATCH: if it uses area/volume at comparable
    pool as a sedimentation indicator, it is a method donor for SCR-03's second starting point.
feeds: SCR-03: possible method donor (satellite-derived sedimentation indicator), unverified
url: https://doi.org/10.13189/eer.2026.140607 | doi 10.13189/eer.2026.140607
found_by: LOOP:C-4e7f4b929f4a
```
### SCR-04-COMPOUND-DESIGN-CASE
```
G-010 · SCR-04-COMPOUND-DESIGN-CASE · Simulators
direction UNASSESSED · bearing PROPOSED ** · claim DERIVED · read SNIPPET
Copula-Based Assessment of Compound Hydroclimatic Extremes and Multi-Hazard Occurrence Across India
- | Water (MDPI) 18(23):3032 | 2026-12-02 (loop record date) | en
N: India, 1999-2024 (per snippet)
measured/modeled: measured + copula
object: compound hydroclimatic extremes
suff/nec: n/a
shows: builds an integrated multi-hazard occurrence system
does not show: not read; no design-case framing visible
quote: To address this gap, this study formulates an integrated multi-hazard occurrence system for
    India spanning 1999 to 2024.
why: Possible donor of correlated multi-hazard occurrence data; not read beyond loop snippet.
feeds: SCR-04-COMPOUND-DESIGN-CASE
url: https://doi.org/10.3390/w18233032 | doi 10.3390/w18233032
found_by: LOOP:C-3c6254650a4d
```
```
L-017 · SCR-04-COMPOUND-DESIGN-CASE · Simulators
direction UNASSESSED · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT
Reproducibility Package for Evidence-Grounded Bayesian Networks for Urban Multi-Hazard Assessment in
    Tehran: From Spatial Data to Probabilistic Inference
Bitarafan, Bitarafan (data managers) | Zenodo dataset v1 | 2026-11-26 (Zenodo record page) | en
N: 8 urban hazards (not named on page); 22 municipal districts of Tehran; 223 elicited probability
    values
measured/modeled: modeled (Bayesian network; expert-elicited CPTs + spatial evidence)
object: urban multi-hazard risk prioritization, Tehran
suff/nec: neither
shows: district-level posteriors and 'cross-hazard dependency assessments'
does not show: a design case; joint probability tied to a design method; the accompanying study
    itself (unread)
quote: This reproducibility package accompanies the study entitled “Evidence-Grounded Bayesian
    Networks for Urban Multi-Hazard Assessment in Tehran: From Spatial Data to Probabilistic
    Inference.” The package provides the computational resources, processed datasets, aggregated
    expert judgments, complete conditional probability tables (CPTs), Bayesian network
why: Reproducibility package only. BN with cross-hazard dependencies is a joint-probability
    structure across domains, but for risk prioritization, not a design case, and largely expert-
    elicited. WATCH the accompanying study. Also appears as C-b7cf44f43134 (STR-02).
feeds: SCR-04: BN cross-hazard dependency structure (donor); STR-02: multi-hazard BN at district
    scale (no timing)
url: https://zenodo.org/records/24570967 | doi 10.5281/zenodo.24570966
found_by: LOOP:C-9eacb1214b2f
```
### SCR-05-CASCADING-PROCESS-CHAIN-CLASSIFICATION
```
G-015 · SCR-05-CASCADING-PROCESS-CHAIN-CLASSIFICATION · Simulators
direction UNASSESSED · bearing PROPOSED * · claim DERIVED · read PRESS_RELEASE
地灾国重实验室公布吉隆泥石流灾害初步研判报告:冰岩崩持续约88秒
State Key Laboratory of Geohazard Prevention and Geoenvironment Protection, Chengdu University of
    Technology (as reported) | The Paper (澎湃新闻) | 2026-08-28 (report issue date per news item) | zh
N: 1 event
measured/modeled: measured (seismic signal, remote sensing, ICIMOD hydrology, SBAS-InSAR)
object: ice-rock collapse -> debris flow -> hyperconcentrated flood
suff/nec: n/a
shows: ice-rock collapse stage ~88 s from seismic model; debris-flow/flood signals back near
    background ~2-4 h later; treated as one 冰岩崩—泥石流灾害链
does not show: no runout/numerical model; no volume
quote: 模型初步识别的冰岩崩阶段持续约88秒
why: Seismic stage timing usable as a handoff-time constraint; two days before the window opened.
feeds: SCR-05-CASCADING-PROCESS-CHAIN-CLASSIFICATION
url: https://m.thepaper.cn/newsDetail_forward_33972765
found_by: WEB:西藏吉隆"8·26"冰岩崩泥石流灾害链数字孪生推演分析 水利学报 [zh VERIFY_NATIVE]
```
```
L-019 · SCR-05-CASCADING-PROCESS-CHAIN-CLASSIFICATION · Simulators
direction UNASSESSED · bearing PROPOSED *** · claim DERIVED · read SNIPPET
Multi-timescale coupling for dynamic assessment of potential landslide–debris-flow cascading hazard
    in mountainous regions
not read | Zenodo | 2026-12-01 (candidate record only (page not read)) | en
N: not read
measured/modeled: not read
object: landslide -> debris-flow cascading hazard, mountainous regions (title only)
suff/nec: neither
shows: title only: multi-timescale coupling for dynamic assessment
does not show: any content; candidate carried no abstract quote
quote:
why: Title names exactly a coupled landslide-debris-flow assessment, so it is a plausible SCR-05
    partial, but nothing was read: Zenodo record rate-limited twice by the fetch service and the
    candidate has no quote. WATCH / re-fetch.
feeds: SCR-05: WATCH - title-level match to coupled chain assessment
url: https://doi.org/10.5281/zenodo.24709959 | doi 10.5281/zenodo.24709959
found_by: LOOP:C-91fcbfe4ad14
```
### STR-01-SEQUENCE-VS-EVENT
```
G-005 · STR-01-SEQUENCE-VS-EVENT · Simulators
direction UNASSESSED · bearing PROPOSED ** · claim OBSERVED · read FULL_TEXT
Reliability analysis method for soil slopes permanent displacement under mainshock-aftershock
    sequences
Wang T., Zhang C., Zhang J., Chen S., Dai Z. | Nat. Hazards Earth Syst. Sci. 26, 4611-4619 |
    2026-09-28 (published date on paper) | en
N: 96 recorded mainshock-aftershock pairs from 15 events (NGA-West2); 1 slope
measured/modeled: modeled (FLAC3D + PDEM)
object: two-layer clay soil slope 150 m x 30 m, SW China
suff/nec: n/a
shows: CAV best intensity measure (rho=0.872); reliability 48.5/45.5/31.7% at 0.05/0.25/0.50 m
    thresholds
does not show: one mainshock + one aftershock (20 s gap), not >=2 main shocks; no pre-damaged
    starting state; slope not dam/levee
quote: CAV showed the strongest correlation with slope permanent displacement (ρ = 0.872)
why: Adds to the mainshock-aftershock research literature the gap already acknowledges; does not
    reach a dam/levee or a standard.
feeds: STR-01-SEQUENCE-VS-EVENT; SCR-01-TERRAIN-IMPOUNDMENT-SCREEN
url: https://nhess.copernicus.org/articles/26/4611/2026/nhess-26-4611-2026.pdf
found_by: WEB:earth-rockfill dam "mainshock-aftershock" sequences cumulative damage numerical 2026
    [en]
```
```
G-007 · STR-01-SEQUENCE-VS-EVENT · Simulators
direction UNASSESSED · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT
Seismic-Induced Cracking of Earth Dams: Updated Database and Recommendations
- | NSF Public Access Repository record (journal not named on page) | date VOID (page says public
    availability from 2026-09-25 (embargo end); publication date not stated) | en
N: 385 dams, 21 seismic events, 2000-2023
measured/modeled: measured (compiled case histories)
object: earth dams/embankments cracking
suff/nec: n/a
shows: updated Pells & Fell (2002) damage-class vs magnitude/PGA correlations
does not show: abstract does not say whether dams hit by multiple events in a sequence are
    separated; single-event correlations
quote: Cracking poses a severe threat to these structures
why: Database could be re-cut for dams hit by >1 shock (e.g., 2016 Kumamoto, 2023 Kahramanmaras
    doublet) to test sequence effects; not done on the page.
feeds: STR-01-SEQUENCE-VS-EVENT; STR-05-RETROFIT-BASELINE
url: https://par.nsf.gov/biblio/10659451
found_by: WEB:embankment dam mainshock aftershock sequence seismic response damaged state 2026 [en]
```
### STR-02-BASIN-CASCADE-AGGREGATION
```
L-024 · STR-02-BASIN-CASCADE-AGGREGATION · Simulators
direction UNASSESSED · bearing PROPOSED * · claim DERIVED · read SNIPPET
Flood Attenuation in the Lower Arghandab River Using a Cascade of Small Reservoirs
not read | HARIJ v2(1) | 2026-12-06 (candidate record only (site robots.txt unreachable)) | en
N: 1 river reach (Lower Arghandab, Afghanistan); count of reservoirs not read
measured/modeled: likely modeled design proposal (per title)
object: flood attenuation by a cascade of small reservoirs
suff/nec: neither
shows: snippet: high-flow events raise flood hazard at Helmand confluence; region also water-scarce
does not show: simultaneous partial releases or failures; combined arrival on liquefied ground; New
    Madrid region
quote: The Lower Arghandab River in Afghanistan frequently experiences high-flow events that
    contribute to increased flood hazards at its confluence with the Helmand River, while the
    surrounding region simultaneously suffers from water scarcity.
why: A cascade of reservoirs routed for attenuation is the normal-operation mirror of STR-02's
    failure-case aggregation; the same routing set-up could be run with simultaneous partial
    releases. Not read.
feeds: STR-02: multi-reservoir routing set-up (attenuation case) as a model donor
url: https://doi.org/10.67314/harij.v2i1.25 | doi 10.67314/harij.v2i1.25
found_by: LOOP:C-a13550aed248
```
### STR-03-DUAL-FUNCTION-STRUCTURES
```
G-046 · STR-03-DUAL-FUNCTION-STRUCTURES · Simulators
direction UNASSESSED · bearing PROPOSED ** · claim DERIVED · read SNIPPET
兼用工作物 (river-structure / road dual-use legal category); Niigata Prefecture notice No.1319 on
    management of levee-road 兼用工作物
Niigata Prefecture (notice); MLIT | Niigata Prefecture gazette (search result) | 2015-10-09 (gazette
    path date) | ja
N: not read
measured/modeled: legal record
object: levee-road dual-use structures under River Act Art.17
suff/nec: n/a
shows: prefecture publishes management methods for levee-road dual-use structures by notice
does not show: no national count seen
quote: None
why: Confirms the donor's legal flag exists and is published per structure by notice; a count would
    come from compiling such notices.
feeds: STR-03-DUAL-FUNCTION-STRUCTURES
url: https://kenpo.pref.niigata.lg.jp/bn/H27_10/1009_t78/t78_20151009i9434.pdf
found_by: WEB:兼用工作物 道路 堤防 ダム 橋梁 兼用 台帳 件数 耐震 [ja VERIFY_NATIVE]
```
### STR-05-RETROFIT-BASELINE
```
G-047 · STR-05-RETROFIT-BASELINE · Simulators
direction UNASSESSED · bearing PROPOSED ** · claim DERIVED · read FULL_TEXT
Could Memphis handle a massive earthquake, and how likely is one? What the experts say
Klyce J. (Commercial Appeal) | Commercial Appeal / Yahoo News | 2024-05-14 (original publication
    date per page) | en
N: news
measured/modeled: secondary
object: Memphis seismic preparedness
suff/nec: n/a
shows: Memphis/Shelby County adopted newer seismic code in 2008; named retrofitted buildings;
    Regional One Health full retrofit est. $568M
does not show: no retrofit percentage and no primary source for a ~5% figure
quote: More buildings have been designed to more current codes,
why: Search for a primary source of the ~5% compliance figure surfaced none; this is the closest
    local coverage.
feeds: STR-05-RETROFIT-BASELINE
url: https://www.yahoo.com/news/could-memphis-handle-massive-earthquake-100155976.html
found_by: WEB:New Madrid seismic zone buildings seismic retrofit percentage Memphis unreinforced
    masonry retrofitted share 2026 [en]
```
### SUB-03-PAVEMENT-AS-CRUST
```
G-020 · SUB-03-PAVEMENT-AS-CRUST · Simulators
direction UNASSESSED · bearing PROPOSED ** · claim DERIVED · read SNIPPET
以振動台試驗探討地表不透水層厚度對砂性地盤液化噴砂與沉陷之影響 (Effects of Impermeable Soil Layers on Liquefaction-Induced Sand
    Boil and Settlement through Shaking Table Tests)
- | Airiti Library (Taiwan thesis record) | date VOID (not seen (search result only)) | zh
N: unknown
measured/modeled: measured (shaking table, per title)
object: impermeable surface layer thickness over sand
suff/nec: n/a
shows: title only
does not show: not read
quote: None
why: Donor candidate for cap-thickness effect on sand boils; not read.
feeds: SUB-03-PAVEMENT-AS-CRUST; SUB-04-CAPPING-PRESSURE-REDIRECT
url: https://www.airitilibrary.com/Article/Detail/U0001-0632230719431129
found_by: WEB:不透水覆盖层 路面 砂土液化 超孔隙水压力 消散 喷砂冒水 抑制 试验 [zh VERIFY_NATIVE]
```
```
L-025 · SUB-03-PAVEMENT-AS-CRUST · Simulators
direction UNASSESSED · bearing PROPOSED ** · claim DERIVED · read SNIPPET
Moving Beyond Critical Layers in Case History Interpretation for Liquefaction Modeling
not read | Earth Surface Processes and Landforms Letters (Wiley) esp4.70149 | 2026-12-04 (candidate
    record only (publisher DOI fetch failed)) | en
N: not read (liquefaction case histories)
measured/modeled: case-history interpretation
object: how field manifestation/no-manifestation case histories are reduced to a single 'critical
    layer'
suff/nec: neither
shows: snippet: five decades of triggering-model work rely on interpreted field case histories
does not show: any crust or pavement treatment
quote: Over five decades of research investigating the cyclic strength of liquefiable soils (i.e.,
    for the development of “liquefaction triggering models”) has frequently included interpreted
    field case histories of liquefaction manifestation or no‐manifestation.
why: Moving from a single critical layer to profile-wide interpretation is where a non-liquefiable
    cap (natural crust or engineered pavement) enters manifestation models; whether this paper
    treats it is unknown. WATCH.
feeds: SUB-03: WATCH - profile-wide case-history interpretation could carry a crust term; SUB-04:
    manifestation vs triggering separation
url: https://doi.org/10.1002/esp4.70149 | doi 10.1002/esp4.70149
found_by: LOOP:C-b528d3c1da3c
```
```
L-026 · SUB-03-PAVEMENT-AS-CRUST · Simulators
direction UNASSESSED · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT
SPT-CPT-VS-DPT VERİTABANLARINA DAYALI SİSMİK ZEMİN SIVILAŞMASI BAŞLANGICI VE YÜZEY BELİRTİ
    ŞİDDETİNİN BİRLEŞİK DEĞERLENDİRİLMESİ
Ayhan | PhD dissertation, Middle East Technical University (OpenMETU) | 2026-11-27 (OpenAlex page) |
    en
N: updated SPT/CPT/DPT/Vs case-history databases (N not stated)
measured/modeled: modeled (reliability-based triggering + conditional manifestation)
object: seismic liquefaction triggering and surface manifestation
suff/nec: neither
shows: one resistance term across SPT, CPT, DPT, Vs; manifestation probability conditional on
    triggering
does not show: any non-liquefiable crust, cap or pavement term (not in abstract)
quote: "the proposed framework extends the assessment beyond liquefaction initiation"
why: Manifestation-given-triggering is the stage where a crust/pavement acts; the abstract does not
    mention crust. WATCH full dissertation for a cap-thickness variable. Title Turkish, abstract
    English.
feeds: SUB-03: WATCH conditional-manifestation model for crust variable; TRA-02: SPT/CPT/Vs unified
    resistance for embankment foundations
url: https://openalex.org/W7240827214
found_by: LOOP:C-053b924d3efa
```
### SUB-04-CAPPING-PRESSURE-REDIRECT
```
G-022 · SUB-04-CAPPING-PRESSURE-REDIRECT · Simulators
direction UNASSESSED · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT
Field characterization of areas in İskenderun affected by liquefaction during the 2023 Kahramanmaraş
    earthquake
- | Earthquake Spectra 41(5):3949-3976 | date VOID (volume 41 (2025) per citation; date not on page)
    | en
N: 40 CPT + 7 SCPT; 5 settlement areas; 3 lateral-spread sites
measured/modeled: measured
object: İskenderun liquefaction sites after the Mw7.8/7.5 doublet
suff/nec: n/a
shows: reclaimed shoreline area had the most significant liquefaction effects
does not show: does not separate effects of the two main shocks; no capping or carry-over analysis
quote: The reclaimed shoreline area, which exhibited the most significant liquefaction effects
why: Doublet case site with CPT data that could be re-used for a sequence/cap reanalysis; feeds
    fill-inventory (reclaimed fill).
feeds: SUB-01-FILL-INVENTORY; STR-01-SEQUENCE-VS-EVENT
url: https://par.nsf.gov/biblio/10655353
found_by: WEB:reliquefaction repeated liquefaction same site successive earthquakes field case
    history 2026 Canterbury Kahramanmaras [en]
```
```
L-027 · SUB-04-CAPPING-PRESSURE-REDIRECT · Simulators
direction UNASSESSED · bearing PROPOSED  · claim DERIVED · read ABSTRACT
Multi‐Patch Faulting of the 2024 M W 4.8 Tewksbury, New Jersey, Earthquake and a Test of
    Reservoir‐Load Triggering
Beauce, Waldhauser, Kolawole, Kim | Geophysical Research Letters 53(23) | 2026-11-29 (secondary
    index page (publisher DOI fetch failed)) | en
N: 1 sequence (2024 Mw 4.8 Tewksbury NJ; Mw 3.0 aftershock 49 days later); reservoir ~10 km away,
    rapidly refilled
measured/modeled: modeled (elastic half-space Coulomb stress; undrained pore-pressure response)
object: reservoir-load triggering of an intraplate earthquake
suff/nec: neither
shows: Coulomb change about -0.9 kPa on mainshock fault (inhibits slip); undrained pore pressure
    reduces but does not reverse it; 'Reservoir loading alone is therefore unlikely to have
    triggered the mainshock'; fluid diffusion along faults left open
does not show: capping of liquefied ground; pore pressure carried into later shocks
quote: The April 2024 M W 4.8 Tewksbury, NJ, earthquake sequence evolved from oblique strike‐slip
    faulting in the mainshock to pure reverse faulting in an M W 3.0 aftershock 49 days later.
why: Lexical match (pore pressure, sequence). About reservoir loading and fault triggering, not
    retained near-surface pore pressure under capping. No bearing on SUB-04.
feeds: SUB-04 / STR-01: reservoir-induced triggering in eastern US intraplate setting (negative
    test); SCR-01: impoundment-load stress test method
url: https://globalresearchspace.com/space?star=W7241584141 | doi 10.1029/2026gl122978
found_by: LOOP:C-e3399f9f0446
```
### SUB-06-VOID-LOCATION
```
G-045 · SUB-06-VOID-LOCATION · Simulators
direction UNASSESSED · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT
New Technologies for Detecting and Mapping Passages Beneath Missouri Highways (CMR 26-008)
Ducey L., Capes A., Grote K., Maurer J. | MoDOT research report | 2026-05 (report month per TRID) |
    en
N: method review
measured/modeled: review/evaluation
object: karst voids, caves, mine workings beneath highways
suff/nec: n/a
shows: recommends phased multi-method framework (ERT, GPR, seismic, LiDAR, InSAR)
does not show: does not mention the Missouri Cave Database or caver data sharing
quote: no single method is universally effective
why: State DOT void-detection work that does not draw on the caver-held record - adjacent evidence
    the two stores are not joined.
feeds: SUB-06-VOID-LOCATION; STR-04-UNDERGROUND-FACILITY-DYNAMICS
url: https://trid.trb.org/View/2754193
found_by: WEB:cave survey database emergency responders karst void Missouri Speleological Survey
    sinkhole data sharing 2026 [en]
```
```
L-031 · SUB-06-VOID-LOCATION · Simulators
direction UNASSESSED · bearing PROPOSED *** · claim DERIVED · read SNIPPET
Le Projet collectif de recherche PaleoEls : genèse, résultats et perspectives
not read | HAL open archive | 2026-12-07 (candidate record only (HAL bot check; not read)) | fr
N: not read
measured/modeled: project report (per title/snippet)
object: PaleoEls collective research project: Paleolithic lithic series in Alsace (per search
    results on Alsatian Middle Paleolithic)
suff/nec: neither
shows: snippet: first-year inventory of lithic series from Jura alsacien and Alsace Bossue using
    contacts with local prospectors and a local archaeological society
does not show: karst voids, cave survey databases, responder access; Missouri/Kentucky
quote: C’est certainement par l’inventaire de séries du Jura alsacien et d’Alsace Bossue que nous
    pourrons nous concentrer la première année, profitant des contacts déjà établis avec des
    prospecteurs locaux et la SRAAB (Société de recherche archéologique d’Alsace Bossue).
why: Translation (reader): 'It is certainly through the inventory of series from the Alsatian Jura
    and Alsace Bossue that we can concentrate in the first year, taking advantage of contacts
    already established with local prospectors and the SRAAB.' Archaeology, not void location.
    Structural donor only: a collective project that collects knowledge held by distributed amateurs
    into one inventory - the collection instrument SUB-06 says is missing.
feeds: SUB-06: structural donor - formal collective inventory of amateur-held site knowledge (France
    PCR model)
url: https://hal.science/hal-05898662v1
found_by: LOOP:C-ab2db5803a20
```
### THW-01
```
G-027 · THW-01 · CEED,Simulators,earth-systems-physics
direction UNASSESSED · bearing PROPOSED ** · claim DERIVED · read PRESS_RELEASE
해수부, 항만시설 설계기준 개정 (proposed revision of 3 port-facility KDS codes; public hearing)
Money Today (via supple.kr) | news | 2026-11-17 (article timestamp) | ko
N: 1 proposed revision (3 codes)
measured/modeled: news
object: Korean port design standard revision
suff/nec: n/a
shows: listed changes: GFRP rebar, fender placement, life-saving equipment storage, container dwell
    days
does not show: SLR not mentioned in article; code text not read
quote: 새롭게 정비한 항만시설 설계기준(KDS) 개정(안)
why: In-window code revision to watch; press listing has no sea-level item, so whether the revision
    touches the SLR basis is unread.
feeds: THW-01
url: https://supple.kr/news/cmwk349bp89rtjkunly8elnck
found_by: WEB:해수면 상승 설계 기준 항만 해안 설계기준 개정 2026 기후변화 반영 남극 빙상 [ko VERIFY_NATIVE]
```
```
L-030 · THW-01 · CEED,Simulators,earth-systems-physics
direction UNASSESSED · bearing PROPOSED * · claim OBSERVED · read FULL_TEXT
Non-stationary typhoon wave climate can amplify design-life exceedance risk in the northern South
    China Sea
Chen, Fang, Zhu | Frontiers in Marine Science 13 (Original Research) | 2026-12-02 (publisher page
    (metadata also lists online 10 Nov 2026)) | en
N: ERA5 Hs 0.5 deg 1979-2024 (46 yr), 1,750 of 3,721 cells; CMA best tracks; 579 altimeter-matched
    events
measured/modeled: modeled reanalysis + statistical model (non-stationary compound Poisson-Gumbel)
object: typhoon wave design heights, northern South China Sea
suff/nec: neither
shows: names Chinese harbour code JTS 145-2015 as treating the distribution as fixed; risk ratio >1
    at ~49% of cells; site lifetime risk 39.5% -> 49.9%/61.5%; design-height increases 4-15.5%;
    bootstrap intervals include 1; no cell survives FDR for scale trend
does not show: sea-level rise or committed ice loss; any code clause naming a floor
quote: In typhoon-prone seas, tropical cyclone waves shape long-return-period design conditions, yet
    conventional standards assume a stationary wave climate.
why: THW-01 fill = a code clause naming committed ice loss as a floor. No SLR content. Parallel
    instance only: a national coastal code (JTS 145-2015) built on a stationary distribution, with a
    method for lifetime-exceedance adjustment. ~84% of page read.
feeds: THW-01 donor: lifetime-exceedance risk method for fixed designs under non-stationarity; JTS
    145-2015 as a code to check for SLR clause; SCR-04: wave + surge compound design
url: https://www.frontiersin.org/journals/marine-science/articles/10.3389/fmars.2026.2014757/full |
    doi 10.3389/fmars.2026.2014757
found_by: LOOP:C-cdb036ca1001
```
### THW-02
```
G-028 · THW-02 · CEED,Simulators,earth-systems-physics
direction UNASSESSED · bearing PROPOSED * · claim OBSERVED · read ABSTRACT
Spatial Variation in Effective Pressure Beneath Thwaites Glacier, West Antarctica, Inferred From
    Seismic Data
Agnew R.S., Anandakrishnan S., Brisbourne A.M., et al. | JGR Earth Surface 131(12) e2026JF009300 |
    2026-11-25 (published date per NORA record (online 2026-11-27)) | en
N: 14.4 km normal-incidence profile + ~5 km wide-angle
measured/modeled: measured (active-source seismic) + modeled (AVA, Viscous Grain Shearing theory)
object: Thwaites bed effective pressure and porosity
suff/nec: n/a
shows: reflectivity changes along the profile attributed to effective pressure at the ice base;
    soft-bed Poisson's ratio >0.45
does not show: single instrument family (seismic); effective pressure inferred, not measured; no
    borehole/radar/MT co-location; no numeric pressures in abstract
quote: changes in reflectivity along our seismic profile are controlled by changes in effective
    pressure at the ice base
why: Adds a seismic-inferred basal pressure channel at Thwaites - a candidate line to co-locate with
    a borehole - but supplies only one instrument. Check whether the manual pass (to 2026-11-30)
    logged it; not on the known-prior list.
feeds: THW-04
url: https://nora.nerc.ac.uk/id/eprint/541322 | doi 10.1029/2026JF009300
found_by: WEB:Thwaites Glacier subglacial water pressure borehole December 2026 [en]
```
```
L-029 · THW-02 · CEED,Simulators,earth-systems-physics
direction UNASSESSED · bearing PROPOSED  · claim DERIVED · read SNIPPET
Glacier hydrology informed ocean circulation enhances channelised basal melting beneath the
    Petermann Ice Shelf, Northwest Greenland
not read | Earth and Planetary Science Letters 120505 | 2026-12-03 (candidate record only (publisher
    page blocked; preprint host robots unreachable)) | en
N: 1 fjord/ice shelf (Petermann, NW Greenland)
measured/modeled: modeled (regional 3-D ocean model forced by a subglacial hydrology model)
object: channelised basal melt under Petermann Ice Shelf
suff/nec: neither
shows: snippet: ocean model forced by modelled subglacial discharge
does not show: any instrument measurement of basal water pressure; co-location
quote: We use a regional 3-D ocean model of Petermann Fjord with realistic seafloor and ice-shelf
    geometry, forced by discharge from a subglacial hydrology model of the Petermann Glacier
    catchment.
why: Model-chain study (hydrology model -> ocean model). No measurement, so no bearing on THW-02's
    two-instrument fill. Library: discharge-forcing coupling for basal melt.
feeds: THW-04: model-to-model forcing chain shares a process node (N_eff); earth-systems-physics:
    subglacial discharge -> basal melt coupling
url: https://doi.org/10.1016/j.epsl.2026.120505 | doi 10.1016/j.epsl.2026.120505
found_by: LOOP:C-31e0d48f1a3b
```
### TRA-01-MUTUAL-ALTERNATE
```
G-033 · TRA-01-MUTUAL-ALTERNATE · Simulators
direction UNASSESSED · bearing PROPOSED ** · claim OBSERVED · read FULL_TEXT
能登半島地震が示した災害物流の平時準備の重要性
J-Log.com | J-Log.com (logistics trade media) | 2026-10-28 (post date) | ja
N: 1 event narrative
measured/modeled: secondary commentary
object: Noto 2024 disaster logistics
suff/nec: n/a
shows: operations premised on road severance combined wide-area hubs with multiple modes (land,
    air); aggregation outside the affected area became the realistic structure
does not show: no rail/sea loss case; no all-modes-lost case; no distances
quote: 陸路寸断を前提に、広域物資輸送拠点と複数の輸送モード（陸・空等）を組み合わせる運用
why: Donor practice (road-loss premise + outside-area hub) relevant to TRA-01/TRA-05, but not the
    joint loss of all surface modes.
feeds: TRA-05-STAGING-RING-LOCATION; CAP-01-STAGING-AS-PRODUCTION
url: https://j-
    log.com/2026/10/28/%E8%83%BD%E7%99%BB%E5%8D%8A%E5%B3%B6%E5%9C%B0%E9%9C%87%E3%81%8C%E7%A4%BA%E3%8
    1%97%E3%81%9F%E7%81%BD%E5%AE%B3%E7%89%A9%E6%B5%81%E3%81%AE%E5%B9%B3%E6%99%82%E6%BA%96%E5%82%99%E
    3%81%AE%E9%87%8D%E8%A6%81
found_by: WEB:災害時 物流 代替輸送 道路 鉄道 港湾 同時 途絶 計画 能登 教訓 2026 報告 [ja VERIFY_NATIVE]
```
### TRA-02-RAIL-APPROACH-EMBANKMENT
```
G-035 · TRA-02-RAIL-APPROACH-EMBANKMENT · Simulators
direction UNASSESSED · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT
Numerical investigation on liquefaction-induced deformation behavior of sandy foundations under
    railway embankments
Zhao J., Ding X., Chian S.C., Deng W., Li S., Ou Q. | Transportation Geotechnics 62 | 2026-07 (issue
    month per TRID) | en
N: transparent-soil shaking table + FLAC3D parametric runs
measured/modeled: measured (model) + modeled
object: sandy foundation under railway embankment
suff/nec: n/a
shows: semi-elliptical settlement under embankment; three-stage deformation; max settlement to
    horizontal displacement ratio 0.806
does not show: no fragility curves; not regional inventory; single-event
quote: liquefaction-induced settlement generally exhibits a semi-elliptical distribution beneath the
    embankment
why: Mechanism input for a rail-embankment fragility, not a fragility or inventory.
feeds: TRA-02-RAIL-APPROACH-EMBANKMENT
url: https://trid.trb.org/View/2706667
found_by: WEB:railway embankment seismic fragility curves liquefiable foundation 2026 [en]
```
### TRA-03-RIVER-CHANNEL-GEOMETRY
```
G-034 · TRA-03-RIVER-CHANNEL-GEOMETRY · Simulators
direction UNASSESSED · bearing PROPOSED ** · claim OBSERVED · read FULL_TEXT
令和6年能登半島地震における七尾港大田岸壁の復旧・復興までの取組
Ishii S., Nakaya K., Ueyama I. (MLIT Hokuriku) | MLIT Hokuriku Regional Bureau research presentation
    (R8 library path) | date VOID (references events through 2026-03; presentation date not on page)
    | ja
N: 1 wharf (3 berths, ~630 m)
measured/modeled: measured (damage survey, recovery record)
object: Nanao Port Ota wharf after Noto 2024
suff/nec: n/a
shows: bulk berth bulged seaward up to ~1.4 m; No.3 berth conditionally reopened early June 2024;
    damaged sheet-pile removal took 4 months vs 2 planned; full restoration end of March 2026
does not show: port quay, not a river navigation channel; no hydrographic resurvey timing
quote: 2026年3月末までに岸壁本体およびふ頭用地の舗装復旧を完了し，
why: Water-mode recovery timeline donor (~5 months to partial reopening, ~27 months to full); feeds
    TRA-01 rather than river channel geometry.
feeds: TRA-01-MUTUAL-ALTERNATE
url: https://www.hrr.mlit.go.jp/library/happyoukai/R8/c/c-10.pdf
found_by: WEB:airport runway liquefaction damage earthquake recovery Noto airport 2026 study fuel
    facility [en]
```
## Loop candidates: title-level triage of the other 338 (model triage, not an audit)

```
reject_title_level  306
covered_in_loop     18
flag_title_level    14
```

Flagged for a human to open:

```
C-5684cc1964bc SCR-01-TERRAIN-IMPOUNDMENT-SCREEN | Study on Stability of Hushantan Landslide Under Fluctuation of Reservoir Water Level | https://doi.org/10.3233/atde261614
    flag_title_level: reservoir-slope stability; screen donor, single site
C-eac7bb277704 SCR-02-HAZARD-CLASS-CURRENCY | Rehausse du barrage du Lac de la Ganne : adaptation fonctionnelle d’un ouvrage de classe B | https://doi.org/10.24346/cfbr_colloque_2026_p_16
    flag_title_level: class B dam raised; class review?
C-eedd4bcf2822 SCR-02-HAZARD-CLASS-CURRENCY | Safer Hydropower Development in High mountain Asia (Integrating Hazard and Exposure Assess | https://doi.org/10.60566/5q9r9-2wj72
    flag_title_level: hydropower hazard-exposure; possible chain donor
C-b12a82c0b08a SCR-04-COMPOUND-DESIGN-CASE | Data for: Does the Leading Hazard Hold? A Weighted-Maximum Multi-Hazard Index with a Stabi | https://doi.org/10.5281/zenodo.24593998
    flag_title_level: multi-hazard index; check for joint probability
C-4ab206a9d2ad SCR-04-COMPOUND-DESIGN-CASE | Climate‐Driven Compound Flood Potential and Uncertainty in the Southwest Ganges Delta of B | https://doi.org/10.1111/jfr3.70282
    flag_title_level: compound flood copula donor; occurrence not design?
C-4bc421b75bcd SCR-04-COMPOUND-DESIGN-CASE | Safer Hydropower Development in High mountain Asia (Integrating Hazard and Exposure Assess | https://doi.org/10.60566/5q9r9-2wj72
    flag_title_level: hydropower hazard-exposure; possible chain donor
C-00cede81cedb SCR-05-CASCADING-PROCESS-CHAIN-CLASSIFICATION | Safer Hydropower Development in High mountain Asia (Integrating Hazard and Exposure Assess | https://doi.org/10.60566/5q9r9-2wj72
    flag_title_level: hydropower hazard-exposure; possible chain donor
C-43996d871bbe SCR-05-CASCADING-PROCESS-CHAIN-CLASSIFICATION | Rainfall-driven reactivation mechanism and post-failure runout scenario simulation of an o | https://doi.org/10.1371/journal.pone.0364086
    flag_title_level: landslide reactivation plus runout chain; check
C-e998446429f7 STR-01-SEQUENCE-VS-EVENT | Rehausse du barrage du Lac de la Ganne : adaptation fonctionnelle d’un ouvrage de classe B | https://doi.org/10.24346/cfbr_colloque_2026_p_16
    flag_title_level: class B dam raised; class review?
C-c110cd925091 STR-01-SEQUENCE-VS-EVENT | Safer Hydropower Development in High mountain Asia (Integrating Hazard and Exposure Assess | https://doi.org/10.60566/5q9r9-2wj72
    flag_title_level: hydropower hazard-exposure; possible chain donor
C-800cd8f1c6fe STR-02-BASIN-CASCADE-AGGREGATION | Six Exit Routes: Competing Hazards, Route Shares, and Why the Failure Seen under Stress Ne | https://doi.org/10.5281/zenodo.24697284
    flag_title_level: competing failure routes; possible timing donor
C-42e261d84829 STR-02-BASIN-CASCADE-AGGREGATION | Rehausse du barrage du Lac de la Ganne : adaptation fonctionnelle d’un ouvrage de classe B | https://doi.org/10.24346/cfbr_colloque_2026_p_16
    flag_title_level: class B dam raised; class review?
C-822f554a5e46 STR-02-BASIN-CASCADE-AGGREGATION | Safer Hydropower Development in High mountain Asia (Integrating Hazard and Exposure Assess | https://doi.org/10.60566/5q9r9-2wj72
    flag_title_level: hydropower hazard-exposure; possible chain donor
C-01606812d9cf STR-03-DUAL-FUNCTION-STRUCTURES | Safer Hydropower Development in High mountain Asia (Integrating Hazard and Exposure Assess | https://doi.org/10.60566/5q9r9-2wj72
    flag_title_level: hydropower hazard-exposure; possible chain donor
```
Full per-candidate list: study-watch/2026-12-10/loop_triage.json in the project files.

## Review additions: in-window works the first scan missed (carried, not re-read by Claude)

```
R-001 · CFA_020 · curly-octo-happiness   (also feeds GR-0007)
direction TOWARD_FILL_PARTIAL (reviewer's reading) · bearing PROPOSED · claim CARRIED · read FULL_TEXT by reviewer
Pick Your Poison: Effects of Miscalibrated AI Advice and Silent Updates on Reliance
Spillner, Rockstroh, Wenig, Drescher, Ringe, Zargham, Porzel, Malaka | HAI '26 (ACM) art. 11 pp. 93-101 | 2026-11-15 | en
N: 90 participants (3 groups x 30) x 15 binary decisions = 1,350 trials (reviewer's count)
measured/modeled: measured (human advice-seeking and reliance/override)
shows (reviewer): reliance higher after exposure to miscalibrated versions; most participants missed a silent update
does not show: not re-read here; Protocol R replication conditions not checked
url: https://dl.acm.org/doi/10.1145/3841580.3841606 | doi 10.1145/3841580.3841606
found_by: REVIEW WO-STUDYWATCH1 step 4
```
```
R-002 · GR-0007 · Simulators,Sovereign-Octahedral-Mandala-Substrate-SOMS-
direction BOUNDS / TOWARD_FILL_PARTIAL (reviewer's reading, two offered) · bearing PROPOSED · claim CARRIED · read FULL_TEXT by reviewer
API-TAIL: Detecting Model Substitution in LLM APIs through Temperature-Aligned Likelihood Tails
Mei, Tian, Yuan, Xu, Chen, Han, Wang | arXiv 2610.36801 | 2026-10-27 | en
N: 26 honest endpoints + 6 substitute models, 143,955 responses (reviewer's count)
measured/modeled: measured
shows (reviewer): detects 10% partial substitution at N=200 queries, false-alarm rate <= 0.069 -
    the known-answer / substitution check GR-0007's stability half lacks; no reporting checklist
does not show: not re-read here
url: https://arxiv.org/abs/2610.36801
found_by: REVIEW WO-STUDYWATCH1 step 4
```

## Review amendments (WO-STUDYWATCH1, Perplexity / Gemini 4 Carbon, REVIEW_FAIL at c66e395)

```
F01 STR-01 G-004 + L-023 (Zenodo 24794113): TOWARD_FILL_PARTIAL -> UNASSESSED; SUB-04 also-line the
    same. Both readings kept in L-023 (review: deposited PDF is a prospective abstract; Claude's
    re-fetch: HTML description in past tense, same single 21.1 kB file). DIFF-04, T4.   ACCEPTED
F02a ORG-4 A-022, A-023: TOWARD_FILL · DERIVED -> TOWARD_FILL_PARTIAL · PROPOSED; ORG-1..4
    statements written into the header. DIFF-06.                                       ACCEPTED
F02b A-022 author list corrected (5 authors; Owusu restored, Nii-Nai Derrick Sowah one name);
    Claude re-fetched the arXiv abs page: matches the review. DIFF-02.                 ACCEPTED, CHECKED
F02c quotes added to A-023 and G-030 from the review, marked as supplied, not re-read.  ACCEPTED (CARRIED)
F03a L-015 read depth FULL_TEXT -> SECTION; wrong "does not show numerical examples" corrected.
    DIFF-03.                                                                            ACCEPTED
F03b A-012 date 2026-11-30 -> 2026-11-27. Claude's fetch returned a stored abs copy reading
    2026-11-30; the review's live page and L-004 read 27 Nov (v1 upload). T3: one event, upload vs
    announce; both in window.                                                           ACCEPTED, BOTH KEPT
F03c duplicates: count rule added; work count recomputed (29); "same work as" lines added. ACCEPTED
step 4: two missed works added above as R-001, R-002 (carried).                        ACCEPTED (CARRIED)
DIFF-05, DIFF-07, DIFF-08: settled in the review with no change needed here.
not re-done: the ~96 rows outside the review's 10 slots; same read-depth defects may exist there.
```

## Searched / not read / nothing found

```
LOOP  queries 39
  not read: C-ea31f0481239 (zenodo rate limit)
  not read: C-91fcbfe4ad14 (zenodo rate limit; title only)
  not read: C-f771c42f9160 (Elsevier stub)
  not read: C-31e0d48f1a3b (Elsevier stub; preprint host unreachable)
  not read: C-4e7f4b929f4a (robots unreachable)
  not read: C-a13550aed248 (robots unreachable)
  not read: C-b528d3c1da3c (Wiley client_error)
  not read: C-1e5d37b07b1a (HAL/OpenEdition bot check)
  not read: C-ab2db5803a20 (HAL bot check)
GEO  queries 52
  nothing in window found: TRA-03-RIVER-CHANNEL-GEOMETRY, CAP-06-STOCKPILE-FACILITY-SURVIVABILITY, SUB-05-AQUIFER-BREACH-COUPLING, STR-02-BASIN-CASCADE-AGGREGATION, THW-03, CAP-08-DEBRIS-BURIAL-DENOMINATOR
  not searched this pass: STR-04-UNDERGROUND-FACILITY-DYNAMICS, CAP-03-GRADUATED-FABRICATION-RESPONSE, CAP-04-RESPONDER-SCENARIO-MISMATCH (only incidental via SEMA summit), CAP-05-CROSS-DISCIPLINE-RESCUE-ROSTER, SUB-01-FILL-INVENTORY, SUB-02-DEPOSITION-DEPTH
  not read: {"url": "https://zenodo.org/records/24794113", "fill_key": "STR-01-SEQUENCE-VS-EVENT",
      "reason": "fetch service rate limit on zenodo.org, two tries; logged from loop abstract
      snippet only"}
  not read: {"url": "https://doi.org/10.5281/zenodo.24709959", "fill_key": "SCR-05-CASCADING-
      PROCESS-CHAIN-CLASSIFICATION", "reason": "zenodo rate limit; loop candidate C-91fcbfe4ad14
      (landslide-debris-flow multi-timescale coupling dataset) unread"}
  not read: {"url": "https://mdpi-
      res.com/d_attachment/water/water-18-01564/article_deploy/water-18-01564.pdf", "fill_key":
      "STR-01-SEQUENCE-VS-EVENT", "reason": "fetch returned content of a different (2023) article
      (Huang et al., Water 15:3485); mismatch, not logged"}
  not read: {"url": "https://hal.science/hal-05897773v1", "fill_key": "SCR-05-CASCADING-PROCESS-
      CHAIN-CLASSIFICATION", "reason": "bot-protection (Anubis) access denied; Kagbeni 2023 flood
      paper (loop C-1e5d37b07b1a), French"}
  not read: {"url": "http://www.rmcjzz.cjw.cn/article/doi/10.16232/j.rmcj.20261227", "fill_key":
      "SCR-05-CASCADING-PROCESS-CHAIN-CLASSIFICATION", "reason": "robots.txt unreachable; 人民长江 paper
      on 8·26 ice-avalanche chain evolution"}
  not read: {"url": "https://www.researchgate.net/publication/414507356", "fill_key":
      "SCR-05-CASCADING-PROCESS-CHAIN-CLASSIFICATION", "reason": "not attempted (ResearchGate);
      'Understanding Disaster-Chain Processes in the Himalaya: Insights from the 2026 Ice-Rock
      Collapse Event'"}
  not read: {"url": "https://doi.org/10.21203/rs.3.rs-11917943/v1", "fill_key": "SCR-05-CASCADING-
      PROCESS-CHAIN-CLASSIFICATION", "reason": "not attempted; Chooralmala 2024 multihazard cascade
      preprint (loop C-6cb27b498b49)"}
  not read: {"url": "https://www.deltaprogramma.nl/site/binaries/site-
      content/collections/documents/2026/09/15/deltaprogramma-2027/deltaprogramma-2027.pdf",
      "fill_key": "THW-01", "reason": "site client_error; same document read via tweedekamer.nl
      2026D43642"}
  not read: {"url": "https://agupubs.onlinelibrary.wiley.com/doi/10.1029/2026JF009277", "fill_key":
      "THW-02", "reason": "site client_error; Manassero et al. 2026 Denman MT + interdisciplinary
      (possible co-location donor)"}
  not read: {"url": "https://epic.awi.de/id/eprint/60910/1/EGU26-8700-print.pdf", "fill_key":
      "THW-02", "reason": "bot-protection access denied"}
  not read: {"url": "https://www.adn.com/alaska-news/2026/10/21/the-risk-from-landslide-tsunamis-is-
      intensifying-in-busy-alaska-fjords-with-no-plan-in-place/", "fill_key": "SCR-01-TERRAIN-
      IMPOUNDMENT-SCREEN", "reason": "robots disallowed; in-window (2026-10-21) news that Alaska
      fjord landslide-tsunami risk has no plan"}
  not read: {"url": "https://link.springer.com/article/10.1007/s11069-026-08160-3", "fill_key":
      "TRA-02-RAIL-APPROACH-EMBANKMENT", "reason": "site client_error; Natural Hazards 2026 paper,
      topic unknown"}
  not read: {"url": "https://doi.org/10.13189/eer.2026.140607", "fill_key": "SCR-03-IMPOUNDMENT-
      STORAGE-LOSS", "reason": "robots unreachable; loop C-4e7f4b929f4a remote-sensing reservoir
      sustainability indicators"}
  not read: {"url": "https://elibrary.ru/item.asp?id=80573750", "fill_key": "STR-01-SEQUENCE-VS-
      EVENT", "reason": "robots unreachable; 'Повторные сейсмические воздействия: опасность
      афтершоков' (Russian, date unknown)"}
  not read: {"url": "https://www.tandfonline.com/doi/10.1080/19475705.2026.2650129", "fill_key":
      "SUB-04-CAPPING-PRESSURE-REDIRECT", "reason": "read but not logged: title/authors/date not on
      page; Kahramanmaras liquefaction field+SEM study, treats the two main shocks separately"}
  odd: No page text attempted to instruct the agent.
  odd: Fetch-service rate limits on zenodo.org; bot-protection on hal.science and epic.awi.de;
      several robots/client errors listed above.
  odd: Same event (2026-08-26 Nepal-China ice-rock avalanche) carries inconsistent figures across
      sources: volume ~103 Mm3 (Li et al., J Mt Sci) vs ~180 Mm3 (IWHR digital twin, via news);
      source area 0.76 km2 (Li et al.) vs ~7.8 km2 (Hirosaki report); likely different definitions,
      unresolved.
AI  queries 45
  nothing in window found: GR-0002, GR-0003, GR-0004, GR-0006, NF3, NF5
  not read: https://arxiv.org/html/2604.07749 (Beyond Social Pressure: epistemic attack benchmark;
      2604 = Apr 2026, out of window)
  not read: https://aclanthology.org/2026.findings-acl.1759.pdf (sycophancy, ACL Findings 2026;
      venue date likely before window)
  not read: https://neurips.cc/media/neurips-2026/Slides/148794.pdf (NeurIPS 2026 slides,
      sycophancy)
  not read: https://terms-bench.github.io/TERMS_Bench.pdf / https://arxiv.org/pdf/2605.13909 (TERMS-
      Bench: negotiation agents beyond deal rate; May 2026, out of window; possible GR-0001/GR-0006
      donor)
  not read: https://aclanthology.org/2026.acl-srw.90.pdf (negotiation, ACL SRW 2026; GR-0006
      candidate)
  not read: https://arxiv.org/pdf/2608.11803 (Silent Updates: post-deployment disclosure gap; Aug
      2026, out of window; GR-0007 anchor)
  not read: https://arxiv.org/html/2603.19022 (Behavioral Fingerprints for LLM Endpoint Stability
      and Identity; Mar 2026; GR-0007 anchor with known-answer flavor)
  not read: https://arxiv.org/pdf/2609.00052 (AgentProv: auditing agentic API providers; 2609 id,
      date not checked; GR-0007 substitution)
  not read: https://arxiv.org/pdf/2607.20860 (IRIS: model substitution/routing dilution audit; Jul
      2026; GR-0007)
  not read: https://www.secrss.com/articles/90918 (zh: shadow API model substitution black market;
      fetch failed)
  not read: https://arxiv.org/pdf/2609.30074 (How Reproducible Are Evaluation Conclusions? self-
      audit; 2609 id; GR-0007)
  not read: https://arxiv.org/pdf/2609.30308 (Empty Intersection: provenance coverage; NF library)
  not read: https://datatracker.ietf.org/doc/draft-abak-ai-evaluation-claim-preservation (-01
      version not read)
  not read: https://caiml.org/dighum/dighum-lectures/stefan-szeider-llms-when-left-
      alone-2026-03-10/szeider-llms.pdf (Szeider lecture Mar 2026; ORG-1 anchor)
  not read: https://arxiv.org/pdf/2509.21224 (Szeider anchor, not re-read)
  not read: https://arxiv.org/html/2606.12747 (Prefill Awareness; Jun 2026; ORG-2 adjacent)
  not read: https://arxiv.org/pdf/2608.05188 (Position: optimize LLMs for self-consistency; Aug
      2026; ORG-2)
  not read: https://arxiv.org/pdf/2611.01272 (Geometry of Confabulation and Refusal in Small LMs;
      Nov 2026; ORG-2/3 library)
  not read: https://arxiv.org/pdf/2604.06996 (Self-Preference Bias in Rubric-Based Evaluation; Apr
      2026, out of window)
  not read: https://arxiv.org/html/2604.22891 (self-preference, Apr 2026)
  not read: https://arxiv.org/pdf/2610.06522 last 6,651 chars; https://arxiv.org/pdf/2609.39863 last
      20,000 chars
  not read: imimediation.org competency rubrics/frameworks (GR-0003; undated annexes, not read)
  not read: https://www.nature.com/articles/s41558-026-02758-y (NF7 full text: fetch failed)
  not read: https://krimdok.uni-tuebingen.de/Record/1628303409 (Marx 2010 ZKM voluntariness data;
      catalog only)
A gap with nothing found is still OPEN: searched {langs, web search, window}, never 'no evidence exists'.
```
