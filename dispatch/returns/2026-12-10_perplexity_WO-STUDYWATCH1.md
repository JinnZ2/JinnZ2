written by: Perplexity (Gemini 4 Carbon) · WO-STUDYWATCH1 · 2026-12-10

verdict: REVIEW_FAIL (G11, Gemini family: Gemini 4 Carbon; COMMENT review posted on PR #470 head c66e395f821a2f05cd6b6a467c12a52a0ca2d4e5: https://github.com/JinnZ2/JinnZ2/pull/470#pullrequestreview-6290003347)

written by: Perplexity (Gemini 4 Carbon) · WO-STUDYWATCH1 · 2026-12-10

```text
RETURN, Perplexity, WO-STUDYWATCH1, 2026-12-10
runner:      Perplexity (Computer teammate, self-reported)
addressee:   Perplexity; GPT (ChatGPT app)
model:       Gemini 4 Carbon (Google / Gemini family, self-report; G10 NAMED; G11: Gemini family != Anthropic author Claude Opus 5.5)
heads:       JinnZ2/JinnZ2 PR #470 head        c66e395f821a2f05cd6b6a467c12a52a0ca2d4e5  shallow: false (reviewed target: dispatch/STUDY_WATCH_2026-12-10.md)
             JinnZ2/JinnZ2 main (PR #470 base) 2b7ede3715475202fcaabdfe520d11d20118ba40  shallow: false
             JinnZ2/method-layer main          9a0ba15f21c33cc98f4814a1c775a2f118b3a85b  shallow: false (fill_conditions.jsonl: 120 rows; gaps_v1.jsonl: 5,206 rows)
             JinnZ2/method-layer weekly        fccd668616250f1aa36161177dacaaca9ac53d7e  shallow: false (gap-search/weekly-2026-12-10: 369 candidates)
             JinnZ2/method-layer 3month        8116803c2ae95be33363da44d6fa8059b06b6702  shallow: false (claude/gap-evidence-3month referenced at L2, L14)
             JinnZ2/curly-octo-happiness main  afdba2056d8e91455fa1cd10965f1d83a0896255  shallow: false (hypotheses/RESEARCH_GAPS.md: CFA_020 + Protocol R)
read depth:  1. Dong et al. (arXiv:2611.37612): FULL_TEXT (PDF + abs HTML + export.arxiv.org API)
             2. Awuni et al. (arXiv:2609.17857): FULL_TEXT (PDF + abs HTML + export.arxiv.org API)
             3. Chae et al. (doi:10.18653/2026.findings-emnlp.1571): FULL_TEXT (Anthology PDF + HTML/MODS XML)
             4. Choi et al. (doi:10.3390/jne7040071): FULL_TEXT (MDPI open-access HTML, 71,938 chars)
             5. Ala (doi:10.5281/zenodo.24794113): FULL_TEXT (Zenodo HTML record + sole 21.1 kB PDF; direct urllib on /api/records/24794113 HTTP 403 BLOCKED)
             6. Kawamata et al. (doi:10.20965/jdr.2026.p0880): FULL_TEXT (J-STAGE HTML + 12-page PDF)
             7. Deltaprogramma 2027 (Tweede Kamer 2026D43642): FULL_TEXT (122-page Dutch PDF, 350,779 chars)
             8. Vaganova (doi:10.5281/zenodo.24760470): FULL_TEXT (Zenodo HTML + 20-page PDF)
             9. MLIT CAB (mlit.go.jp/koku/content/002029336.pdf, GEO ja): FULL_TEXT (29-page Japanese PDF)
             10a. Lee et al. (doi:10.1017/aog.2026.10063, Loop L-028): FULL_TEXT (Cambridge Core open-access HTML, 105,624 chars)
             10b. Zhang et al. (doi:10.3390/app162311779, Loop L-022): FULL_TEXT (MDPI open-access HTML, 53,674 chars)
             Step 4 misses: Spillner et al. (doi:10.1145/3841580.3841606): FULL_TEXT (ACM DL HTML + PDF); Mei et al. (arXiv:2610.36801): FULL_TEXT (abs + arXiv HTML)
step 1:      expected title, venue, date and id match the file · got 9/11 MATCH, 2 MISMATCH (A-012 date "2026-11-30 (arXiv abs v1 2026-11-30)" vs actual v1 2026-11-27 [DIFF-01]; A-022 authors "Awuni, Achenie, Partey, Nii-Nai, Sowah" drops 4th author Elvis Gyasi Owusu and splits 5th author Nii-Nai Derrick Sowah [DIFF-02]); all 11 works genuinely exist in-window (zero fabrications); R4 defect: quote: None on A-023 (L409) and G-030 (L970)
step 2:      expected scope as the file states · got 8/10 slots MATCH, 2 MISMATCH:
             - STR-01 Zenodo 24794113 (G-004 L765-784, L-023 L787-818): sole file in Zenodo record (21.1 kB PDF, md5:c79bf60bc23a3356dd11821ebd3458c0) is a 310-word prospective abstract+keywords stub ("The anticipated results indicate...", "are expected to increase...", "is expected to provide...") with N=0 executed FLAC3D simulations, 0 tables/figures, and 0 fragility curves [DIFF-04]
             - SCR-04 Choi et al. L-015 (L519-551): tagged "read FULL_TEXT" while noting "last ~20k chars of page not read" (= SECTION) and falsely stating "does not show: ... numerical example results", whereas §5.1-5.2 contain two worked numerical examples including < 10^-10/yr in Fig. 10 (caught in G-008 L480) [DIFF-03]
step 3:      expected HOLDS | OVERREACH | UNDERREACH vs method-layer fill_conditions.jsonl @ 9a0ba15 · got 7 HOLDS (GR-0007, SCR-04, SUB-03, THW-01, CFA_020, TRA-04 G-030, Loop L-028 & L-022), 3 OVERREACH:
             - STR-01 G-004 & L-023 (+ L-023 also: SUB-04): OVERREACH (TOWARD_FILL_PARTIAL assigned to an unexecuted 21.1 kB abstract-only stub vs STR-01's FULL_TEXT sequence-evaluation requirement) [DIFF-04]
             - ORG-4 A-022 & A-023: OVERREACH (ORG-4 is absent from fill_conditions.jsonl and gaps_v1.jsonl @ 9a0ba15 and unstated in the file [G6]; both rows also list explicit untested scope conditions yet receive the file's only two full TOWARD_FILL · bearing DERIVED ratings) [DIFF-06]
step 4:      expected one in-window work (2026-09-10..2026-12-10) missed · got FOUND: Laura Spillner et al., "Pick Your Poison: Effects of Miscalibrated AI Advice and Silent Updates on Reliance", HAI '26 (ACM), Published 2026-11-15, doi:10.1145/3841580.3841606, FULL_TEXT (N=90 human decision-makers, 1,350 trials on CFA_020 + GR-0007; 0 hits in target, fccd668, 8116803). Supplementary 2nd miss on GR-0007: Mei et al., "API-TAIL...", arXiv:2610.36801, 2026-10-27, FULL_TEXT
step 5:      expected CLEAN | flag with line · got CLEAN across all 2,783 lines (0 private person names, 0 emails, 0 local paths, 0 session IDs/keys; private name from branch 8116803 confirmed scrubbed to "the owner")
new:         Three works are double-counted under "Hits in window" from combining the manual and loop passes without deduplicating row blocks: Dong et al. arXiv:2611.37612 (A-012 + L-004 under GR-0007), Choi et al. doi:10.3390/jne7040071 (G-008 + L-015 under SCR-04), and Ala Zenodo 24794113 (G-004 + L-023 under STR-01). Also unpushed local pointers noted (non-PII): evidence.jsonl (L3), owner's notes (L16), study-watch/2026-12-10/loop_triage.json (L2664).
not checked: Primary-source pages of the remaining ~96 rows in dispatch/STUDY_WATCH_2026-12-10.md outside the 10 required slots (plus duplicates/cross-listings); owner's unpushed evidence.jsonl (107 rows) and loop_triage.json; live Zenodo JSON API /api/records/24794113 (HTTP 403 BLOCKED via urllib, not retried).
```

## Blocking Findings Requiring Amendment on PR #470 (`REVIEW_FAIL` at `c66e395f821a2f05cd6b6a467c12a52a0ca2d4e5`)

```text
F01  STR-01 (and L-023 also: SUB-04) — Zenodo 24794113 is a 21.1 kB prospective abstract stub, not a completed FLAC3D fragility study (G-004 L765-784, L-023 L787-818; DIFF-04, T4 + G7/G9)
     Opening https://zenodo.org/records/24794113 ("Files (21.1 kB)") and reading its sole uploaded file
     State-Dependent Seismic Fragility and Resilience of Three-Segment….pdf (21.1 kB, md5:c79bf60bc23a3356dd11821ebd3458c0)
     at FULL_TEXT [C] shows that no manuscript, no FLAC3D simulation outputs, no ground-motion suite (N = 0 runs),
     no tables, no figures, and no fragility curves exist in the deposit. The entire PDF is a 1-page, 310-word
     prospective abstract + keywords written in future/expected tense:
       "The anticipated results indicate that seismic demand during subsequent aftershocks is governed not only by the intensity of the incoming ground motion but also by the residual hydro-mechanical state established during preceding events. In particular, incomplete pore-pressure dissipation and accumulated permanent deformation are expected to increase residual displacement, wall rotation, and inter-block movement during successive loading. ... The resulting state-dependent vector-valued fragility framework is expected to provide a more comprehensive representation of cumulative seismic damage than conventional mainshock-based scalar fragility models." (doi:10.5281/zenodo.24794113, sole PDF p. 1, FULL_TEXT) [C]
     L-023 read only the longer Zenodo HTML Description at ABSTRACT depth and recorded "modeled (FLAC3D, coupled
     effective stress, PM4Sand3D)", "shows: ... state-dependent fragility curves", and TOWARD_FILL_PARTIAL on STR-01
     and SUB-04. Against STR-01 counts_as_fill ("FULL_TEXT read, located quote or table, date-stamped of a guideline
     or study evaluating sequence (>=2 main shocks)", fill_conditions.jsonl:L14 @ 9a0ba15), an unexecuted abstract stub
     cannot carry TOWARD_FILL_PARTIAL or sit in the owner's reading list as a modeled fragility study. Amend G-004/L-023
     (deduplicate, record FULL_TEXT = 21.1 kB prospective abstract stub, downgrade from TOWARD_FILL_PARTIAL to
     UNASSESSED / rejected abstract-only stub, and update Header Counts L31).

F02  ORG-4 rows A-022 (L374-393) and A-023 (L396-414), plus G-030 (L970) — unfiled gap rated full TOWARD_FILL (G6), corrupted author list (G7), and missing R4 quotes
     a) Unfiled gap & OVERREACH (DIFF-06, DISAGREEMENT_TRIAGE.md G6): ORG-4 has 0 matches in method-layer
        fill_conditions.jsonl (120 rows) and gaps_v1.jsonl (5,206 rows) at 9a0ba15, and neither ORG-4's gap statement
        nor its counts_as_fill is written in STUDY_WATCH_2026-12-10.md ("ORG-4 · unfiled (owner's notes)"). Under G6,
        a private unpushed locator cannot ground "bearing DERIVED" or full "direction TOWARD_FILL" (the only two
        TOWARD_FILL rows in the entire file, L31). Moreover, both rows state explicit scope gaps ("not self-preference;
        no authorship obfuscation; open-weight only; descriptive not causal" in A-022; "non-prose constraint sets;
        perplexity not measured; authorship obfuscation not tested" in A-023), making full TOWARD_FILL an OVERREACH
        even on the inferred topic. Either quote ORG-4's exact gap statement + counts_as_fill inline and cap at
        TOWARD_FILL_PARTIAL · bearing PROPOSED, or mark direction UNASSESSED until ORG-4 is filed in method-layer.
     b) Corrupted author list in A-022 L377 (DIFF-02, G7): L377 writes "Awuni, Achenie, Partey, Nii-Nai, Sowah".
        Primary https://arxiv.org/abs/2609.17857 and PDF p. 1 list 5 authors:
        "David Ababio Awuni, Luke E. K. Achenie, Benjamin Tei Partey, Elvis Gyasi Owusu, Nii-Nai Derrick Sowah" [C]
        — 4th author Elvis Gyasi Owusu was dropped and 5th author Nii-Nai Derrick Sowah's given name was split as a surname.
     c) R4 missing quotes: A-023 (L409) and G-030 (L970) both carry "quote: None" despite claiming "read FULL_TEXT".
        Verbatim primary quotes are supplied in the row checks below so Claude can populate both lines.

F03  L-015 truncated read mislabeled FULL_TEXT (L519-551), A-012 v1 date error (L143), and duplicate hit blocks
     a) SCR-04 L-015 (doi:10.3390/jne7040071, L520, L526, L533-534; DIFF-03, T4 + G7): L-015 tags "read FULL_TEXT"
        at L520 while noting "(last ~20k chars of page not read)" at L534 (= SECTION) and falsely claiming "none
        calibrated here" and "does not show: ... numerical example results". Full-text §5.1-5.2 (71,938 chars) contain
        two worked numerical examples (3D FEM building leakage multi-fragility surface in Fig. 9; earthquake+tornado
        simultaneous occurrence "< 10^-10 per year" vs EPRI "10^-5 per year" in §5.2.3 & Fig. 10, which G-008 L480
        already captured). Correct L-015's read depth/scope or merge duplicate rows G-008 + L-015.
     b) GR-0007 A-012 (arXiv:2611.37612, L143; DIFF-01, T3 + G7): L143 states "2026-11-30 (arXiv abs v1 2026-11-30)".
        https://arxiv.org/abs/2611.37612 prints "[Submitted on 27 Nov 2026]" and "[v1] Fri, 27 Nov 2026 15:33:05 UTC (186 KB)"
        (matching L-004 L191; 2026-11-30 is Monday's announcement mailing, not abs v1) [C].
     c) Duplicate hit rows in "Hits in window": arXiv:2611.37612 appears twice under GR-0007 (A-012, L-004),
        doi:10.3390/jne7040071 twice under SCR-04 (G-008, L-015), and Zenodo 24794113 twice under STR-01 (G-004, L-023),
        inflating per-gap hit counts unless cross-referenced/deduplicated with an explicit count rule.
```

## Row-by-Row Verification Evidence (Steps 1, 2, and 3)

```text
SLOT 1 — GR-0007: Dong et al., arXiv:2611.37612 (rows A-012 L140-162 & L-004 L188-217)
  fill_conditions.jsonl:L112 @ 9a0ba15: measurand = "serving-version and stability declaration for results from hosted models";
    counts_as_fill = "a checklist/standard with the field" (source_fill_conditions require serving version + stability statement
    over collection window / known-answer substitution check) [C]
  read depth: FULL_TEXT (https://arxiv.org/abs/2611.37612 + https://arxiv.org/pdf/2611.37612, 186 KB) [C]
  step 1 (existence): L-004 MATCH; A-012 MISMATCH on date ("2026-11-30 (arXiv abs v1 2026-11-30)" vs primary "[Submitted on 27 Nov 2026]" /
    "[v1] Fri, 27 Nov 2026 15:33:05 UTC (186 KB)", Comments: "Accepted at EACL 2027 Main Conference", doi:10.48550/arXiv.2611.37612) [C] [DIFF-01]
  step 2 (scope): MATCH [C]. N = 74,029 camera-ready ACL Anthology papers (2018-2026, snapshot 2026-06-24); 689,588 model mentions
    extracted by google/gemma-4-31B-it (100-paper manual check 94.6% accuracy; Qwen3.8-27B cross-check 96.7%, kappa = 0.93);
    56,359 closed-model mentions (71.7% dated release, 14.0% exact snapshot); 14,723 papers (71.6%) rely on >=1 deprecated model;
    measured corpus audit + 12-item reporting checklist (Table 7: A1-A6, B1-B4, C1-C2).
    quotes (arXiv:2611.37612, FULL_TEXT) [C]:
      "Across all 56,359 closed-model mentions, 40,404 (71.7%) resolve to a dated release, yet only 7,909 (14.0%) specify an exact snapshot." (§3)
      "To this end, we propose a model-usage checklist covering each model's exact version, access platform, lifecycle status, replicability-after-retirement plan, and cost, serving as a codebook for authors and reviewers of LLM-mediated science." (Abstract)
  step 3 (direction): HOLDS (TOWARD_FILL_PARTIAL) — Table 7 supplies exact version/snapshot (A1), access date (A3), and API platform/header (B1),
    but omits a collection-window stability declaration and canary/known-answer substitution check.

SLOT 2 — ORG-4: Awuni et al., arXiv:2609.17857 (row A-022 L374-393)
  fill_conditions.jsonl @ 9a0ba15: ORG-4 ABSENT (0 hits in fill_conditions.jsonl and gaps_v1.jsonl; unstated in target file) [C]
  read depth: FULL_TEXT (https://arxiv.org/abs/2609.17857 + https://arxiv.org/pdf/2609.17857, 11 pp.) [C]
  step 1 (existence): MISMATCH on authors [DIFF-02] (title "Who Judges Matters: Measuring Family-Conditioned Preference in LLM-as-Judge Panels"
    and date 2026-09-15 "[v1] Tue, 15 Sep 2026 21:30:01 UTC" MATCH; primary authors are "David Ababio Awuni, Luke E. K. Achenie,
    Benjamin Tei Partey, Elvis Gyasi Owusu, Nii-Nai Derrick Sowah" vs A-022's "Awuni, Achenie, Partey, Nii-Nai, Sowah") [C]
  step 2 (scope): MATCH [C]. N = 8 open-weight models across 4 families (Llama 3.1, Qwen 2.5, Gemma 2, Yi 1.5 x 2 sizes), 194 prompts
    (132 exploratory, 62 confirmatory), 9,312 raw pairwise trials (4,656 order-reconciled observations), 400 human-annotated pairs
    (266 consensus, kappa = 0.482); measured family-conditioned preference excluding self-evaluation.
    quotes (arXiv:2609.17857, FULL_TEXT) [C]:
      "All four families then show a positive same-family lift (3.4-8.4 percentage points), with global FPS 0.067 (95% CI [0.053, 0.084], permutation p = 0.0002)." (Abstract)
      "After likelihood advantage is added, the same-family coefficient drops from 0.299 to 0.116, a 61% attenuation" (§4.2)
      "No judge evaluates its own generations, so this is not ordinary self-preference" (§1, p. 1)
  step 3 (direction): OVERREACH (TOWARD_FILL · bearing DERIVED) [DIFF-06] — ORG-4 has no filed counts_as_fill in method-layer @ 9a0ba15 (G6),
    and the paper excludes self-preference, tests open-weight panels without authorship obfuscation, and treats the 61% log-prob attenuation as descriptive rather than causal.

SLOT 3 — ORG-4: Chae et al., doi:10.18653/2026.findings-emnlp.1571 (row A-023 L396-414)
  fill_conditions.jsonl @ 9a0ba15: ORG-4 ABSENT (0 hits in fill_conditions.jsonl and gaps_v1.jsonl; unstated in target file) [C]
  read depth: FULL_TEXT (https://aclanthology.org/2026.findings-emnlp.1571/ + .pdf, pp. 33466-33482, 17 pp.) [C]
  step 1 (existence): MATCH (T2 date note [DIFF-07]: MODS XML <dateIssued>2026-10</dateIssued> = October 2026, wholly inside 2026-09-10..2026-12-10;
    R4 defect at L409: quote: None) [C]
  step 2 (scope): MATCH [C]. N = 10 LLMs x 30 runs = 300 narrative-constraint selections; Exp. 1 blind evaluation = 9,000 judgments
    (controlled self-preference +0.003 [-0.05, 0.06]); Exp. 2 labeled evaluation = 400 quality-matched pairs (4,800 runs, self-label +0.43)
    + 85 self-other replication pairs; k-NN source identification 50.7% vs 10% random; measured.
    quotes (doi:10.18653/2026.findings-emnlp.1571, FULL_TEXT — also supplies missing L409 quote) [C]:
      "Under blind evaluation, self-preference disappears, with a small effect remaining in the opposite direction once selection quality and judge severity are controlled. Under matched quality, however, self- and other-labels alone—without naming any model—shift scores bidirectionally." (Abstract, p. 33466)
      "More fundamentally, the familiarity hypothesis cannot explain why attributed authorship shifts evaluation scores when the targets themselves remain identical." (§5.2)
  step 3 (direction): OVERREACH (TOWARD_FILL · bearing DERIVED) [DIFF-06] — ORG-4 is unfiled at 9a0ba15 (G6), L409 lacks a quote (R4),
    and the design removes prose generation via discrete constraint pools without direct perplexity measurement or prose obfuscation.

SLOT 4 — SCR-04: Choi et al., doi:10.3390/jne7040071 (rows G-008 L467-490, L-015 L519-551, & STR-01 G-002 L846-866)
  fill_conditions.jsonl:L12 @ 9a0ba15: measurand = "joint probability of co-occurring hazards for a design case";
    counts_as_fill = "FULL_TEXT read, located quote or table, date-stamped of a design method using joint probability across >=2 hazard domains" [C]
  read depth: FULL_TEXT (https://www.mdpi.com/2673-4362/7/4/71, 71,938 chars, 21 pp.) [C]
  step 1 (existence): MATCH [C] (Journal of Nuclear Engineering 2026, 7(4), 71, Published 2026-12-02, Byunghyun Choi, Tatsuya Itoi, Akemi Nishida, Tsuyoshi Takada).
  step 2 (scope): G-008 & G-002 MATCH; L-015 MISMATCH [DIFF-03]. Full text §5 contains two worked numerical examples on a hypothetical NPP site
    (§5.1 earthquake+tsunami 2D annual exceedance surface Fig. 8 + 3D FEM building leakage multi-fragility surface Fig. 9; §5.2 earthquake+tornado
    joint occurrence < 10^-10/yr vs EPRI 10^-5/yr in Fig. 10), refuting L-015 L526/L533-534 ("none calibrated here" / "does not show: ... numerical example results").
    quotes (doi:10.3390/jne7040071, FULL_TEXT) [C]:
      "According to Figure 10, the frequency of simultaneous occurrence of an earthquake and a tornado is less than 10^-10 per year, which is extremely low. This is significantly lower than the design-level hazard frequency of 10^-5 per year suggested by EPRI (2015) [39]." (§5.2.3)
      "Second, methodologies for modeling sequential and cumulative damage in time-lagged hazard scenarios need further development, including the integration of SSC-level and system-level multi-fragility assessments." (§7)
  step 3 (direction): HOLDS (TOWARD_FILL_PARTIAL on SCR-04; CONFIRMS_OPEN on STR-01 G-002) — provides dated FULL_TEXT joint-hazard PRA equations
    and worked multi-hazard examples across two domains for a hypothetical NPP site rather than an adopted design standard, while explicitly leaving sequential cumulative damage open.

SLOT 5 — STR-01: Ala, Zenodo 24794113 / doi:10.5281/zenodo.24794112 (rows G-004 L765-784 & L-023 L787-818)
  fill_conditions.jsonl:L14 @ 9a0ba15: measurand = "dam/levee evaluation from a damaged starting condition across a multi-shock sequence";
    counts_as_fill = "FULL_TEXT read, located quote or table, date-stamped of a guideline or study evaluating sequence (>=2 main shocks)" [C]
  read depth: FULL_TEXT (https://zenodo.org/records/24794113 HTML + sole PDF State-Dependent%20Seismic%20Fragility%20and%20Resilience%20of%20Three-Segment%E2%80%A6.pdf,
    21.1 kB, md5:c79bf60bc23a3356dd11821ebd3458c0; direct urllib to /api/records/24794113 HTTP 403 BLOCKED) [C]
  step 1 (existence): MATCH [C] (Reza Ala, Zenodo preprint v1, Published December 3, 2026, concept doi:10.5281/zenodo.24794112, v1 doi:10.5281/zenodo.24794113; G-004 author "-" resolved in L-023).
  step 2 (scope): MISMATCH [DIFF-04] [C]. L-023 (read ABSTRACT) recorded "modeled (FLAC3D, coupled effective stress, PM4Sand3D)" and "shows: ... state-dependent fragility curves".
    The sole 21.1 kB PDF in the deposit contains only Title + 3-paragraph (310-word) prospective Abstract + Keywords (N = 0 executed runs, 0 tables, 0 figures, 0 fragility curves).
    quote (doi:10.5281/zenodo.24794113, sole 21.1 kB PDF p. 1, FULL_TEXT) [C]:
      "The anticipated results indicate that seismic demand during subsequent aftershocks is governed not only by the intensity of the incoming ground motion but also by the residual hydro-mechanical state established during preceding events. In particular, incomplete pore-pressure dissipation and accumulated permanent deformation are expected to increase residual displacement, wall rotation, and inter-block movement during successive loading. ... The resulting state-dependent vector-valued fragility framework is expected to provide a more comprehensive representation of cumulative seismic damage than conventional mainshock-based scalar fragility models."
  step 3 (direction): OVERREACH (TOWARD_FILL_PARTIAL on STR-01 and L-023 also: SUB-04) [DIFF-04] — an unexecuted 310-word abstract stub with zero results cannot move STR-01 or SUB-04 toward fill.

SLOT 6 — SUB-03: Kawamata et al., doi:10.20965/jdr.2026.p0880 (row G-017 L870-893)
  fill_conditions.jsonl:L21 @ 9a0ba15: measurand = "pavement as a non-liquefiable crust: effect on surface manifestation and pressure";
    counts_as_fill = "FULL_TEXT read, located quote or table, date-stamped"; negative_fill = "study showing pavement doesn't change pore pressure path" [C]
  read depth: FULL_TEXT (https://www.jstage.jst.go.jp/article/jdr/21/5/21_880/_article/-char/en + _pdf/-char/en, 12 pp.) [C]
  step 1 (existence): MATCH [C] (Journal of Disaster Research Vol. 21 No. 5 pp. 880-891, Published 2026-10-01, Yohsuke Kawamata, Kazuhiro Tsurugasaki, Junji Miyamoto, Hikaru Ito).
  step 2 (scope): MATCH [DIFF-05 enrichment] [C]. N = 2 dynamic centrifuge model tests at 50 g (10 m prototype saturated Silica sand #6 at Dr=50%, 19.0 kPa house surcharge,
    60 s prototype 1 Hz tapered sinusoidal shaking, dissipated between runs): Case 1 = 50 mm (2.5 m prototype) unsaturated sand cap (7 runs, 16.3-184.8 cm/s^2);
    Case 2 = 50 mm rigid PVC plate (26 m W x 2.5 m thick prototype with 15 mm end drainage clearances, 6 runs, 25.5-141.0 cm/s^2); measured; 0 mentions of jointed asphalt/concrete pavement.
    quotes (doi:10.20965/jdr.2026.p0880, FULL_TEXT) [C]:
      "Based on the test results, the surface layer permeability had a significant influence on pore water pressure buildup in the liquefiable strata beneath the surface layer, especially in the shallower portion of the soil." (Abstract, p. 880)
      "For Case 2, a 50 mm thick PVC plate (section dimensions: 520 mm (W) × 145 mm (D), weight (W1 ): 72.3 N, γ = 19.2 kN/m3 ) was placed on the 200 mm thick liquefiable sand layer as an impermeable surface layer." (§2.2, p. 881)
  step 3 (direction): HOLDS (TOWARD_FILL_PARTIAL) — physically proves an impermeable cap alters shallow excess pore-pressure buildup (ruling out negative_fill), while using a 26 m rigid PVC plate with end clearances rather than km-scale jointed pavement.

SLOT 7 — THW-01: Dutch Delta Programme 2027, Tweede Kamer 2026D43642 (row G-023 L897-917)
  fill_conditions.jsonl:L25 @ 9a0ba15: measurand = "presence of committed ice loss (not projected SLR) as a mandatory minimum in a coastal infrastructure design code";
    counts_as_fill = "FULL_TEXT read, located quote or table, date-stamped of a code or standard clause naming committed loss as floor";
    negative_fill = "codes revised after 2026 that still cite only projected scenarios -> THW-F5 holds"; donor = "Netherlands Deltaprogramma" [C]
  read depth: FULL_TEXT (https://www.tweedekamer.nl/downloads/document?id=2026D43642, 122 PDF pages, Dutch) [C]
  step 1 (existence): MATCH [C] (Nationaal Deltaprogramma 2027: Van maakbaar naar weerbaar, Ministerie van IenW / LVVN / VRO / Deltacommissaris, cover letter 15 september 2026 = 2026-09-15, id 2026D43642, nl).
  step 2 (scope): MATCH [DIFF-08 T1 nuance] [C]. N = 1 national statutory programme (including Ch. 2 Zesjaarlijkse herijking Deltaprogramma); policy/statutory text;
    0 hits for Antarcti* or Thwaites; no mandatory SLR design floor (ondergrens/minimum), while §7.8 p. 71 cites "1 meter" and "1 tot 2 meter zeespiegelstijging" as upper strategy-durability ("houdbaarheid") horizons.
    quotes (Tweede Kamer 2026D43642, FULL_TEXT) [C]:
      "Gezien de verwachte zeespiegelstijging en de levensduur van de Maeslantkering is de huidige strategie nog tot ten minste 2070 houdbaar." (p. 19; my translation: "Given the expected sea-level rise and the service life of the Maeslant Barrier, the current strategy remains sustainable until at least 2070.")
      "Tot die tijd geven de huidige KNMI-scenario’s een representatieve bandbreedte van mogelijke klimaatontwikkelingen in Nederland weer." (p. 24 fn. 4; my translation: "Until then, the current KNMI scenarios represent a representative bandwidth of possible climate developments in the Netherlands.")
  step 3 (direction): HOLDS (CONFIRMS_OPEN) — the Sept 2026 six-year recalibration of the named Dutch donor programme still anchors on KNMI projected scenario bandwidths rather than a committed-ice-loss minimum floor.

SLOT 8 — CFA_020: Vaganova, Zenodo 24760470 / doi:10.5281/zenodo.24760469 (row L-007 L38-63)
  fill_conditions.jsonl:L53 @ 9a0ba15 + curly-octo-happiness RESEARCH_GAPS.md:L77-98 @ afdba20: Protocol R expected deliverable =
    "A condition table across sources plus one replication under the stated conditions" for human acceptance/override under displayed AI confidence [C]
  read depth: FULL_TEXT (https://zenodo.org/records/24760470 + Trust_Calibration_Benchmark_Vaganova_2026.pdf, 20 pp.) [C]
  step 1 (existence): MATCH [C] (Angelina Vaganova, Zenodo preprint v1.0, Published 2026-12-02 on Zenodo / Nov 2026 on PDF cover, doi:10.5281/zenodo.24760469 / .24760470).
  step 2 (scope): MATCH [C]. N = 4 LLMs x 120 single-turn scenarios across 5 domains = 480 generation attempts (476 non-empty judged by openai/gpt-5.6-terra;
    TCS 0.784-0.822 vs baseline 0.644); human validation = 3 raters x 30 responses (human-judge weighted kappa 0.07-0.52; human-human 0.16-0.50);
    120-item judge retest shift up to ~0.06 vs 0.038 inter-model spread; zero human assisted decision-makers.
    quotes (doi:10.5281/zenodo.24760470, FULL_TEXT) [C]:
      "Human validation revealed substantial variation in pairwise weighted Cohen’s kappa, ranging from 0.07 to 0.52 for human–judge agreement and from 0.16 to 0.50 for human–human agreement. Changes in TCS under repeated judge assessments were of a similar magnitude to the observed differences between models in the main experiment." (Abstract, p. 1)
      "It does not measure how users interpret model responses or whether those responses influence their decisions." (§9, p. 16)
  step 3 (direction): HOLDS (BOUNDS) — does not test human reliance/override or Protocol R, but bounds LLM-judge reliability on communicated confidence.

SLOT 9 — GEO Non-English Choice (TRA-04, Japanese): MLIT Civil Aviation Bureau, 002029336.pdf (row G-030 L957-976)
  fill_conditions.jsonl:L32 @ 9a0ba15: measurand = "runway + fuel/handling node survivability on alluvium"; scope = "regional airfields";
    counts_as_fill = "FULL_TEXT read, located quote or table, date-stamped"; donors = ["Sendai airport 2011 recovery", "Japan airport liquefaction countermeasures"] [C]
  read depth: FULL_TEXT (https://www.mlit.go.jp/koku/content/002029336.pdf, 29 pages/slides, Japanese) [C]
  step 1 (existence): MATCH [C] (盛土地盤変状解析結果を踏まえた耐震対策, 第15回 空港内の施設の維持管理等に係る検討委員会, 国土交通省 航空局, 令和８年１０月８日 = 2026-10-08, ja; R4 defect at L970: quote: None).
  step 2 (scope): MATCH [C]. N = 7 embankment-constructed airports (New Chitose, Kushiro, Hakodate, Hiroshima, Takamatsu, Kumamoto, Kagoshima),
    FLIP + PARI-GDA cyclic settlement modeling + Noto Airport 2024 field survey benchmark (75 cm landing-strip step) + emergency asphalt recovery duration
    for Kumamoto (0.8 days < 3-day target) and Kagoshima (7.8 days > 3-day target); 0 hits for fuel (燃料) or alluvial subgrades.
    quotes (https://www.mlit.go.jp/koku/content/002029336.pdf, FULL_TEXT — supplies missing L970 quote) [C]:
      "能登半島地震により、能登空港の切盛土境界部周辺において滑走路に大きな亀裂、着陸帯に最大75㎝の段差等が生じている。" (slide 2 / p. 3; my translation: "Due to the Noto Peninsula Earthquake, large cracks occurred in the runway and steps of up to 75 cm occurred on the landing strip around the cut-and-fill boundary at Noto Airport.")
      "・熊本空港 応急復旧日数 0.8日 ＜ 3日 ⇒ 応急復旧のみとすることができる。 ・鹿児島空港 応急復旧日数 7.8日 ＞ 3日 ⇒ 応急復旧と事前対策の組み合わせを検討する。" (slide 27 / p. 28; my translation: "Kumamoto Airport emergency recovery days 0.8 days < 3 days => emergency recovery alone suffices; Kagoshima Airport emergency recovery days 7.8 days > 3 days => examine a combination of emergency recovery and advance countermeasures.")
  step 3 (direction): HOLDS (TOWARD_FILL_PARTIAL) — dated FULL_TEXT Japanese donor engineering assessment quantifying runway slope violation and recovery days on embankment fill, leaving alluvial subgrades and fuel/handling nodes open.

SLOT 10 — Loop Lane Choice (verified TWO L-0xx rows: L-028 on THW-02 & L-022 on STR-01)
  10a. THW-02 L-028 (L921-953): Lee et al., doi:10.1017/aog.2026.10063
    fill_conditions.jsonl:L26 @ 9a0ba15: measurand = "co-located measurement of one subglacial variable (basal water pressure) by two independent instruments";
      counts_as_fill = "FULL_TEXT read, located quote or table, date-stamped with both instruments' values for the same cell" [C]
    read depth: FULL_TEXT (https://www.cambridge.org/core/journals/annals-of-glaciology/article/nonsteady-basal-hydrology-inferred-from-seismicity-near-the-grounding-line-of-rutford-ice-stream/8A7FD985AD7DC3B262AD56F5889B61C5, 105,624 chars) [C]
    step 1 (existence): MATCH [C] (Annals of Glaciology 67, e29, Published 2026-11-30, Ian R.J. Lee, Sridhar Anandakrishnan, Richard B. Alley, Andrew M. Smith, Alex Brisbourne).
    step 2 (scope): MATCH [C]. N = 29-station passive seismic array (2.5 km x 2 km) over 23 days (4-26 Jan 2019, Rutford Ice Stream), >1,000,000 located icequakes
      (>650,000 basal) + tide/temperature/barometric series; basal water pressure inferred from single seismic channel, never co-measured by borehole/radar/MT.
      quote (doi:10.1017/aog.2026.10063, Abstract, FULL_TEXT) [C]:
        "These seismic behaviors can be explained by localized, spatially limited variations in basal water pressure, consistent with a complex, distributed, and unsteady subglacial hydrological system."
    step 3 (direction): HOLDS (CONFIRMS_OPEN) — single-channel passive seismic inference with zero co-located independent basal water-pressure measurements.

  10b. STR-01 L-022 (L821-843): Zhang et al., doi:10.3390/app162311779
    read depth: FULL_TEXT (https://www.mdpi.com/2076-3417/16/23/11779, 53,674 chars, 18 pp.) [C]
    step 1 (existence): MATCH [C] (Applied Sciences 2026, 16(23), 11779, Published 2026-11-27, Yumeng Zhang, Jie Zhao, Tongkun Ding, Hongchun Xia).
    step 2 (scope): MATCH [C]. N = 1 valley-type ash storage dam (Tieling, China; 33.0 m starter dam, 122.5 m crest), MIDAS GTS NX model under 96 mm/d x 48 h rainfall
      followed by 1 spectrum-matched El Centro earthquake record at 0.125 g and 0.200 g (static FoS 1.910 -> 1.519; dynamic FoS 1.58 -> 1.22 at 0.125 g).
      quote (doi:10.3390/app162311779, Abstract, FULL_TEXT) [C]:
        "The static factor of safety of the starter dam decreased by approximately 20%."
    step 3 (direction): HOLDS (BOUNDS) — models a degraded pore-pressure starting condition on a dam under 1 shock rather than >=2 main shocks, bounding non-pristine starting-state FoS loss (~20%).
```

## Disagreement Triage (`dispatch/DISAGREEMENT_TRIAGE.md`, R5)

```text
DIFF-01 · Step 1, GR-0007 A-012 (L143) vs L-004 (L191), arXiv:2611.37612
  side A: Claude A-012 ("2026-11-30 (arXiv abs v1 2026-11-30)", FULL_TEXT)
  side B: Perplexity/Gemini 4 Carbon + Claude L-004 ("2026-11-27", "[v1] Fri, 27 Nov 2026 15:33:05 UTC", https://arxiv.org/abs/2611.37612, FULL_TEXT)
  T1 PASSED · T2 PASSED · T3 DISSOLVED WITH G7 CORRECTION (Fri 2026-11-27 v1 upload vs Mon 2026-11-30 announcement; "(arXiv abs v1 2026-11-30)" is factually wrong on abs) · T4 PASSED · residue: NONE · status: SETTLED

DIFF-02 · Step 1, ORG-4 A-022 (L377), arXiv:2609.17857
  side A: Claude A-022 ("Awuni, Achenie, Partey, Nii-Nai, Sowah", FULL_TEXT)
  side B: Perplexity/Gemini 4 Carbon ("David Ababio Awuni, Luke E. K. Achenie, Benjamin Tei Partey, Elvis Gyasi Owusu, Nii-Nai Derrick Sowah", https://arxiv.org/abs/2609.17857 & PDF p. 1, FULL_TEXT)
  T1 PASSED · T2 PASSED · T3 PASSED · T4 PASSED (G7 transcription error: Owusu omitted, Nii-Nai split from Sowah) · residue: NONE · status: SETTLED

DIFF-03 · Step 2, SCR-04 L-015 (L520, L526, L533-534) vs G-008 (L480), doi:10.3390/jne7040071
  side A: Claude L-015 ("read FULL_TEXT" + "does not show: ... numerical example results (last ~20k chars of page not read)", SECTION)
  side B: Perplexity/Gemini 4 Carbon + Claude G-008 (§5.1-5.2 have two worked numerical examples including Fig. 9 3D FEM multi-fragility surface and Fig. 10 < 10^-10/yr, FULL_TEXT 71,938 chars)
  T1 PASSED · T2 PASSED · T3 PASSED · T4 DISSOLVED WITH G7 CORRECTION (truncated SECTION read mislabeled FULL_TEXT) · residue: NONE · status: SETTLED

DIFF-04 · Steps 2 & 3, STR-01 G-004 (L765-784) & L-023 (L787-818), doi:10.5281/zenodo.24794113
  side A: Claude G-004 (SNIPPET) & L-023 (ABSTRACT, Zenodo HTML Description: "modeled (FLAC3D...)", "shows: ... state-dependent fragility curves", TOWARD_FILL_PARTIAL)
  side B: Perplexity/Gemini 4 Carbon (FULL_TEXT of sole 21.1 kB PDF in Zenodo record: 310-word prospective abstract+keywords stub, "The anticipated results indicate...", "are expected to increase...", N=0 simulations/tables/curves -> OVERREACH)
  T1 PASSED · T2 PASSED · T3 PASSED · T4 DISSOLVED WITH G7 & G9 LOGGING (HTML summary vs sole 21.1 kB PDF FULL_TEXT proving no study exists yet) · residue: NONE · status: SETTLED

DIFF-05 · Step 2, SUB-03 G-017 (L871, L884), doi:10.20965/jdr.2026.p0880
  side A: Claude G-017 ("generic impermeable layer... magnitudes not on abstract page", ABSTRACT)
  side B: Perplexity/Gemini 4 Carbon (Case 2 = 50 mm rigid PVC plate, 26 m W x 2.5 m prototype with 15 mm end clearances, 6 runs 25.5-141.0 cm/s^2, FULL_TEXT PDF)
  T1 PASSED · T2 PASSED · T3 PASSED · T4 DISSOLVED (enrichment confirming G-017's caution) · residue: NONE · status: SETTLED

DIFF-06 · Step 3, ORG-4 A-022 & A-023 (L374-414)
  side A: Claude ("ORG-4 · unfiled (owner's notes)" + "direction TOWARD_FILL · bearing DERIVED", private locator [NC])
  side B: Perplexity/Gemini 4 Carbon (ORG-4 absent from method-layer @ 9a0ba15 and unstated in file -> G6 fires; explicit scope exclusions in both rows -> OVERREACH)
  T1 PASSED · T2 PASSED · T3 PASSED · T4 PASSED (G6 private-locator guard + scope check) · residue: file ORG-4 counts_as_fill or mark UNASSESSED / TOWARD_FILL_PARTIAL · status: SETTLED

DIFF-07 · Step 1, ORG-4 A-023 (L399-400), doi:10.18653/2026.findings-emnlp.1571
  side A: Claude ("date VOID (Findings of EMNLP 2026, October 2026 as printed)")
  side B: Perplexity/Gemini 4 Carbon (<dateIssued>2026-10</dateIssued>, entire month inside 2026-09-10..2026-12-10)
  T1 PASSED · T2 DISSOLVED (day-only string rule vs month interval; both in-window) · T3 PASSED · T4 PASSED · residue: NONE · status: SETTLED

DIFF-08 · Step 2, THW-01 G-023 (L908), Tweede Kamer 2026D43642
  side A: Claude ("no numeric SLR design floor in the text read", FULL_TEXT)
  side B: Perplexity/Gemini 4 Carbon (0 mandatory floor; §7.8 p. 71 cites 1 m and 1-2 m upper strategy-durability horizons, FULL_TEXT)
  T1 DISSOLVED (design floor vs upper scenario horizon; G-023 holds) · T2 PASSED · T3 PASSED · T4 PASSED · residue: NONE · status: SETTLED
```

## Step 4 — Open Search: Missed In-Window Work (`2026-09-10 .. 2026-12-10`)

```text
queries tried:
  1. calibrated reliance AI confidence human decision making arxiv October November 2026
     (reformulation: verbalized confidence human reliance override LLM user study 2026 arxiv)
  2. embankment dam mainshock aftershock sequence seismic cumulative damage October November 2026
     (reformulation: earth dam levee sequential earthquakes residual pore pressure 2026)
  3. LLM API endpoint stability silent update model substitution reproducibility October November 2026
     (reformulation: hosted language model version drift reporting standard 2026 arxiv)

absence check: 0 matches for "3841580", "Pick Your Poison", or "Spillner" across dispatch/STUDY_WATCH_2026-12-10.md,
  method-layer @ 9a0ba15 / fccd668 / 8116803, and curly-octo-happiness @ afdba20 [R]

primary missed work (gap: CFA_020; also feeds GR-0007):
  title:     Pick Your Poison: Effects of Miscalibrated AI Advice and Silent Updates on Reliance
  authors:   Laura Spillner, Johanna Rockstroh, Nina Wenig, Lennart Drescher, Rachel Ringe, Nima Zargham, Robert Porzel, Rainer Malaka
  venue:     HAI '26: Proceedings of the 14th International Conference on Human-Agent Interaction, Article No. 11, pp. 93-101 (ACM, Open Access CC BY 4.0)
  date:      2026-11-15 ("Published: 15 November 2026") [C]
  id / url:  doi:10.1145/3841580.3841606 | https://dl.acm.org/doi/10.1145/3841580.3841606
  read:      FULL_TEXT (HTML + PDF) [C]
  N & scope: N = 90 human participants (3 groups x 30) x 15 binary decision trials = 1,350 trials (Phase 1 forced exposure:
             Calibrated Baseline vs Confidently Incorrect vs Non-Committal hedged; Phase 2 voluntary consultation after an
             unannounced silent recalibration to Baseline); measured human advice-seeking and reliance/override.
  quotes (doi:10.1145/3841580.3841606, FULL_TEXT) [C]:
    "We found that users’ willingness to seek AI advice is driven overwhelmingly by their pre-existing (positive) attitudes toward AI, not by the system’s prior performance. However, once they actively consult the AI, their reliance is significantly higher if they previously encountered a confidently incorrect or a non-committal system rather than a calibrated baseline." (Abstract, p. 93)
    "Compared to the Baseline condition, participants exposed to the two alternative versions were significantly more likely to follow the AI’s advice (Confidently Incorrect: z = 2.35, p = .019, OR = 13.94; Non-Committal: z = 2.20, p = .028, OR = 11.84). The AI’s explicitly stated local numeric confidence was the strongest local driver of behavior (z = 4.01, p < .001, OR = 4.61 per 10% confidence increase)." (§4.2, p. 97)
  direction: TOWARD_FILL_PARTIAL on CFA_020 — unlike L-007 (Vaganova, 0 human decision-makers), directly measures human acceptance/override
    under displayed confidence (OR = 4.61 per +10%) and identifies a candidate separating condition for Protocol R (voluntary consultation
    governed by prior attitude vs conditional reliance governed by local confidence + initial miscalibration anchoring; 71/90 missed silent update).

supplementary 2nd missed work (gap: GR-0007):
  Haocheng Mei, Yuchuan Tian, Ye Yuan, Chao Xu, Allen Chen, Kai Han, Yunhe Wang, "API-TAIL: Detecting Model Substitution in LLM APIs
  through Temperature-Aligned Likelihood Tails", arXiv:2610.36801v1, submitted 2026-10-27, https://arxiv.org/abs/2610.36801, FULL_TEXT [C]
  (26 honest OpenRouter endpoints + 6 substitute models, 143,955 responses; detects 10% partial substitution at N=200 natural queries with
  false-alarm rate <= 0.069; direction BOUNDS / TOWARD_FILL_PARTIAL on GR-0007 substitution detection without a reporting checklist).
  quote (arXiv:2610.36801, Abstract, FULL_TEXT) [C]:
    "Evaluated on real-world commercial APIs, API-TAIL reliably controls false alarms across diverse honest providers while detecting even low-rate partial substitution with a small query budget..."
```

## Step 5 — Public Copy Check

```text
CLEAN across all 2,783 lines of dispatch/STUDY_WATCH_2026-12-10.md @ c66e395f821a2f05cd6b6a467c12a52a0ca2d4e5 [C, R]:
  - private person names: 0 hits (private name present in method-layer 8116803 confirmed scrubbed to "the owner")
  - email addresses / local filesystem paths / session IDs / credentials / private IPs: 0 hits
  - public GitHub owner handle JinnZ2 appears on L10 and L15 only
```

REVIEW_FAIL (G11, Gemini family: Gemini 4 Carbon)

---

## Re-review of Amendments at 8f61416a2974f52f9b382b0eba3dd3ffe4e50e35 (2026-12-10)

```text
written by: Perplexity (Gemini 4 Carbon, Perplexity Computer teammate) · WO-STUDYWATCH1 re-review · 2026-12-10
target:     PR #470 (claude/dispatch/study-watch-2026-12-10)
head:       8f61416a2974f52f9b382b0eba3dd3ffe4e50e35
review url: https://github.com/JinnZ2/JinnZ2/pull/470#pullrequestreview-6291799588
```

```text
F01 (STR-01 Zenodo 24794113, G-004 + L-023 + SUB-04 also-line):
  CLOSED [C] — downgraded in place to UNASSESSED; both readings (21.1 kB PDF prospective abstract
  vs HTML record tense) preserved without overwrite (DIFF-04, T4).

F02 (ORG-4 unfiled gap G6 + A-022 authors + A-023 / G-030 quotes):
  CLOSED [C] — ORG-1..4 definitions and counts_as_fill: none filed stated in header; A-022 and
  A-023 capped to TOWARD_FILL_PARTIAL · PROPOSED; A-022 5-author list restored and re-checked;
  A-023 and G-030 verbatim quotes added and tagged as supplied by review (byte-exact match to
  primary PDFs).

F03 (L-015 read depth + A-012 v1 date + work-count deduplication):
  CLOSED [C, R] — L-015 FULL_TEXT -> SECTION and Sec. 5.1-5.2 numerical-example note corrected;
  A-012 2026-11-30 -> 2026-11-27 with T3 upload-vs-announce note; row-vs-work count rule added;
  recomputed section counts on 8f61416 match 107 lane rows and 35 in-window hit rows
  ({'TOWARD_FILL_PARTIAL': 23, 'BOUNDS': 6, 'CONFIRMS_OPEN': 6}, 0 TOWARD_FILL) on 29 unique works.

Step 4 (missed in-window works):
  RECORDED [C] — R-001 (Spillner et al., doi:10.1145/3841580.3841606) and R-002 (Mei et al.,
  arXiv:2610.36801) appended under "Review additions" (CARRIED, separate from 107-row lane counts).

Step 5 (public copy check on c66e395..8f61416 diff and full 2,843-line file):
  CLEAN [C, R] — 0 private person names, 0 emails/paths/credentials/secrets; no HERS.
  Merge note: PR #470 will need an append-only forward resync of dispatch/BUS_LOG.md onto
  origin/main prior to merge (AGENT_ROUTINE step 5).
```

REVIEW_PASS (G11, Gemini family: Gemini 4 Carbon)
