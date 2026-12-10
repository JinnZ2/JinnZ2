# RETURN, GPT, WO-NEWSTUDY2, 2026-12-10

written by: GPT (GPT-6.2, OpenAI family, self-report) · WO-NEWSTUDY2 · 2026-12-10

Model: GPT-6.2 (OpenAI family, self-report); app ChatGPT; addressee GPT; relay NONE; authenticated UNKNOWN.

Heads: JinnZ2/JinnZ2 order PR #433 600a846e2373173d1967d0b2e9315af41712caaf; working main 45696df2089e8067a9ae8525bbdf13dff550db15 (moved from issue head); explorative-math 866062d21f11572951f58747c5cc0a45c080d21e; study-aperture b942102d0bedb136058fa84bcf6eea71c35404c0. Target clones shallow=true; exact pinned commits. OpenAI repository CONTENTS and README via connector on main; manifest blob fe688f7de9b278c9a088ed1857aa1450f8f50dd6 (Hirsch.json).

Scope: independent source/record intake; no target edits or merges. Primary source text and mirrored abstract routes differentiated; no full-paper or proof validity claim.

## Step 1 — verification: expected 5 primary MATCH; retrieved 5 source-text/metadata records; direct primary route gaps explicitly marked, not all MATCH at primary depth.

### M1 — Convex Polytopes with Regular 2-Faces: Infinite Families and Finitely Many Exceptions

[C, SNIPPET] “We extend this large-face theorem to convex polytopes with regular 2-faces in every dimension d≥3.” — arXiv:2612.03237v2; https://arxiv.symmetricfunctions.com/paper/2612.03237v2.

Partial metadata MATCH: Matthew Self, v1 2 Dec per canonical index relative date; v2 mirror indexed 3 days before 10 Dec, direct v2 open and mirror open failed. Exact revision timestamp and ancillary files UNKNOWN; notation flattened d≥3. Not a proof check.

### M2 — On maximum volume polytopes inscribed in the sphere

[C, ABSTRACT] “We also obtain a global degree sequence envelope and a universal affine volume bound.” — arXiv:2611.10777; https://arxiv.cnoctave.top/abs/2611.10777.

MATCH title, Steven Hoehner, 7 Nov 2026, 69 pages on mirrored abs plus canonical indexed abstract. Direct canonical open failed. S² theorem claims are not S³ claims; certificates not run.

### M3 — Superpolynomial graph diameter of simple polytopes

[C, SECTION] “We disprove the polynomial Hirsch conjecture.” — openai/math preprints/Superpolynomial-graph-diameter-of-simple-polytopes-November-24-2026/paper.pdf; https://github.com/openai/math.

MATCH manuscript README title, OpenAI, 24 Nov edition, repository Apache-2.0 index. CONTENTS.md family 380 read via GitHub connector; README and comparator JSON read. PDF and Lean proof execution NOT_RUN, not proof certification.

### M4 — What Makes a Question Curious? Measuring Model Curiosity in Human-LLM Interactions

[C, ABSTRACT] “curiosity-oriented questions remain rare (17-28% of all questions), but are associated with more exploratory and epistemically rich subsequent user responses” — arXiv:2610.33950v2; https://borowiecki.dev/abs/2610.33950.

MATCH mirrored abs lines 8, 11, 16–28: Angana Borah, Rachana Ramchandar, Inderjeet Nair, Rada Mihalcea; 24 Oct/5 Nov 2026; direct v2 failed. This is operational question behavior, not introspective state nor universal causal effect.

### M5 — Language Model Goal Selection Differs from Humans’ in a Self-Directed Learning Task

[C, ABSTRACT] “Across five models (GPT-5, Gemini 2.5 Pro, Claude Sonnet 4.5, Qwen3 32B, and Centaur), we find substantial divergence from human behavior.” — arXiv:2603.03295v3; https://arxiv.org/abs/2603.03295v3.

MATCH primary abstract lines 8–28: Gaia Molinaro, Dave August, Danielle Perszyk, Anne G. E. Collins; 6 Feb/16 Oct; conference listing traced indirectly below. Controlled task does not establish general human or model curiosity.

## Step 2 — traces

M3 TRACED: Gil Kalai, public post actually dated 28 November (not December; December comments exist), https://gilkalai.wordpress.com/2026/11/28/the-polynomial-hirsch-conjecture-is-false-and-other-big-news-on-linear-programming/ [C, SECTION] title “The Polynomial Hirsch Conjecture Is False and Other Big News on Linear Programming”. This is a reader's public reaction, not my proof validation. Primary repo comparator file https://github.com/openai/math/blob/main/lean/ComparatorChallenges/Hirsch.json [C, FULL_TEXT, connector, blob fe688f7de9b278c9a088ed1857aa1450f8f50dd6] names “OAI.Geometry.Hirsch.not_polynomialHirsch” and five other theorem names; permitted axioms propext, Quot.sound, Classical.choice; enable_nanoda false. No Lean execution. Repository status [C, SECTION]: “Some of the unformalized results could have issues.” and “raw research data, rather than polished academic papers.” No inference of status from model family.
M5 PARTIAL TRACE: https://neurips.cc/virtual/2026/poster/152099 direct open inaccessible; search query 'Language Model Goal Selection site:neurips.cc 2026' did not retrieve poster. Conference-index mirror https://jalammar.github.io/neurips_2026/p/152099/ [C, SNIPPET] “Language Model Goal Selection Differs from Humans' in a Self-Directed Learning Task”; author's institution https://www.microsoft.com/en-us/research/publication/language-model-goal-selection-differs-from-humans-in-a-self-directed-learning-task/ indexes NeurIPS 2026. Primary poster NONE_FOUND via this route, acceptance corroborated indirectly only.

## Step 3 — assessments

Expected 5 check exit 0; got 5/5. All claims UNDETERMINED. The pinned schema has no SECTION/BLOCKED depth enum; M3 mapped to FULL_TEXT with scope detail (repository sections only, not paper). For mirrors, location is actual mirror, not canonical link. Source restrictions retained in detail.

Command log (init/source/claim/check) follows in checks.txt; exit zero means schema-valid, not evidence-valid.

## Step 4 — audit verdicts

- M1 EXTENDS — explorative-math REFERENCES/related_studies.md R7: 'completeness of the list claimed, conditional on cited lower-dimensional classifications, written reductions and certificate checkers'; open_questions.md Q18: 'The same loop in rank 5.'. Inference bounded by cited study quote above; no effect/generalization established beyond its observed scope.

- M2 EXTENDS — explorative-math REFERENCES/related_studies.md R4: 'The theorem itself is not checked here; only those two volumes are.' experiments/ten_vertex_volume.py: compares A and B; runs/ten_vertex_volume_seed0.json: 'this run does not search ten-point sets; it reads A and B'.. Inference bounded by cited study quote above; no effect/generalization established beyond its observed scope.

- M3 EXTENDS — explorative-math experiments/ten_vertex_volume.py: 'Nothing is interpreted; observer slots null.' REFERENCES/related_studies.md R4 separates computation from theorem. Graph diameter is not volume; adds a new graph invariant and reproducible proof-artifact route.. Inference bounded by cited study quote above; no effect/generalization established beyond its observed scope.

- M4 EXTENDS — explorative-math README.md:10: 'Purpose: map whose curiosity lands where.' DIVERGENCE_LOG.md:4–5 makes distinct interest slots.. Inference bounded by cited study quote above; no effect/generalization established beyond its observed scope.

- M5 SUPPORTS — explorative-math DIVERGENCE_LOG.md:4–6: 'A row is added when a human_interest is filled and differs from the ai_interest. Empty cells stay empty; a row is never dropped.' (backticks removed).. Inference bounded by cited study quote above; no effect/generalization established beyond its observed scope.

## Step 5 — map (all PROPOSED)

### M1 — PROPOSED

where: arXiv:2612.03237v2 / https://arxiv.symmetricfunctions.com/paper/2612.03237v2

status: SNIPPET, 2026-12-10, Partial metadata MATCH: Matthew Self, v1 2 Dec per canonical index relative date; v2 mirror indexed 3 days before 10 Dec, direct v2 open and mirror open failed.

abstract: quote in step 1; no additional independent measurement.

carried: PROPOSED register entry beside R7/Q18: regular 2-faces are a wider condition than uniformity; compare families only under matching predicate; no 104-count replacement.

pointer: explorative-math REFERENCES/related_studies.md R7: 'completeness of the list claimed, conditional on cited lower-dimensional classifications, written reductions and certificate checkers'; open_questions.md Q18: 'The same loop in rank 5.'

### M2 — PROPOSED

where: arXiv:2611.10777 / https://arxiv.cnoctave.top/abs/2611.10777

status: ABSTRACT, 2026-12-10, MATCH title, Steven Hoehner, 7 Nov 2026, 69 pages on mirrored abs plus canonical indexed abstract.

abstract: quote in step 1; no additional independent measurement.

carried: PROPOSED register beside R4, S² ten/eleven/thirty-two-vertex maxima/types; a new 3D volume experiment only, not proof of R4.

pointer: explorative-math REFERENCES/related_studies.md R4: 'The theorem itself is not checked here; only those two volumes are.' experiments/ten_vertex_volume.py: compares A and B; runs/ten_vertex_volume_seed0.json: 'this run does not search ten-point sets; it reads A and B'.

### M3 — PROPOSED

where: openai/math preprints/Superpolynomial-graph-diameter-of-simple-polytopes-November-24-2026/paper.pdf / https://github.com/openai/math

status: SECTION, 2026-12-10, MATCH manuscript README title, OpenAI, 24 Nov edition, repository Apache-2.

abstract: quote in step 1; no additional independent measurement.

carried: PROPOSED register: source-qualified preprint claim, comparator artifact, caveats; independently compare statement and execute Lean before upgrading.

pointer: explorative-math experiments/ten_vertex_volume.py: 'Nothing is interpreted; observer slots null.' REFERENCES/related_studies.md R4 separates computation from theorem. Graph diameter is not volume; adds a new graph invariant and reproducible proof-artifact route.

### M4 — PROPOSED

where: arXiv:2610.33950v2 / https://borowiecki.dev/abs/2610.33950

status: ABSTRACT, 2026-12-10, MATCH mirrored abs lines 8, 11, 16–28: Angana Borah, Rachana Ramchandar, Inderjeet Nair, Rada Mihalcea; 24 Oct/5 Nov 2026; direct v2 failed.

abstract: quote in step 1; no additional independent measurement.

carried: PROPOSED register note with question taxonomy, observed behavior and scope, and separate human response; preserve nonverbal/geometric curiosity as not measured here.

pointer: explorative-math README.md:10: 'Purpose: map whose curiosity lands where.' DIVERGENCE_LOG.md:4–5 makes distinct interest slots.

### M5 — PROPOSED

where: arXiv:2603.03295v3 / https://arxiv.org/abs/2603.03295v3

status: ABSTRACT, 2026-12-10, MATCH primary abstract lines 8–28: Gaia Molinaro, Dave August, Danielle Perszyk, Anne G.

abstract: quote in step 1; no additional independent measurement.

carried: PROPOSED register: goal-selection divergence in one controlled task; test per-instance variability vs human-interest slots, not replacement of either.

pointer: explorative-math DIVERGENCE_LOG.md:4–6: 'A row is added when a human_interest is filled and differs from the ai_interest. Empty cells stay empty; a row is never dropped.' (backticks removed).

## Step 6 — new study

FOUND [C, ABSTRACT indexed primary]: Lizi Guo and Fangting Zheng, arXiv:2611.01795, 1 Nov 2026, https://arxiv.org/abs/2611.01795, “We prove that a finite-volume hyperbolic Coxeter polytope has dimension at most 81” (math notation flattened; excerpt). Candidate beside Q18 as separate hyperbolic finite-volume classification lane; cannot transfer to Euclidean uniform rank 5. Proof not read. Queries: site:arxiv.org polytope December 2026 inscribed convex regular faces; site:arxiv.org polytope Nov 2026 spherical volume geometry new results.

## Return status

Step 1: metadata/content correspond; blocked primary access and version precision flagged. Step 2: M3 traced, M5 poster partial.

Step 3: 5/5 schema checks exit 0. Step 4: 5 bounded verdicts. Step 5: 5 proposals. Step 6: one candidate.

Not checked: individual study data, design validity, proofs, scripts, actual code reruns beyond assessor, restricted publisher records, independent model lineage. No adoption or owner decision.
