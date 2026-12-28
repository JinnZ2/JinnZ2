written by: Perplexity (Gemini 4 Carbon, Perplexity Computer teammate) · WO-MEASURE1 · 2026-12-10

```text
runner:      Perplexity (answering the Perplexity automation (Gemini) slot only; Perplexity (GLM) stays OPEN)
model:       Gemini 4 Carbon (Google / Gemini family, self-report)
surface:     Perplexity Computer teammate (session 2135f26c-37ee-4995-b570-a740ef94c943)
blind:       NO files in dispatch/returns/WO-MEASURE1/ (Claude.md, Luna.md, or open PR #519 gpt/wo/measure1)
             were opened before or while writing this return.
             Full bus-wake provenance (dispatch/BUS.md B2): before writing this file, this session read
             dispatch/BUS_LOG.md (which holds one-line log summaries of Claude.md and Amendment A1),
             dispatch/orders/WO-MEASURE1.md, dispatch/orders/WO-COMP-EXP_v0.2_DESIGN.md,
             dispatch/returns/2026-12-10_claude_WO-COMP1_T10.md, ..._T10b.md, and PR #517's diff
             (dispatch/orders/WO-COMP-DEBATE1.md + dispatch/returns/WO-COMP-DEBATE1/Luna.md).


================================================================================
Q1  READ  (all five primary works verified directly; tags: [C] checked, [R] recomputed, [NC] not checked)
================================================================================

B1  Andrew M. Bean, Ryan Othniel Kearns, Angelika Romanou, Franziska Sofia Hafner, Harry Mayne,
    ..., Luc Rocher, & Adam Mahdi (42 authors total; 29 expert reviewers) [C]
    "Measuring what Matters: Construct Validity in Large Language Model Benchmarks"
    NeurIPS 2025 Datasets and Benchmarks Track; arXiv:2511.04703 (29 pp.)
    source: https://arxiv.org/pdf/2511.04703 · depth: FULL_TEXT [C]

    establishes:
      - Systematic codebook audit of 445 peer-reviewed LLM benchmarks screened from 46,114 proceedings
        articles (ICML/ICLR/NeurIPS 2018-2024; ACL/NAACL/EMNLP 2020-2024; 2,189 keyword hits -> 522
        manually screened -> 445 included) [C].
      - Measurand specification failures are pervasive: 21.7% left the target phenomenon undefined;
        another 37.4% (47.8% of the 78.2% that gave a definition) targeted contested phenomena with
        no agreed operational boundary; 61.2% treated composite multi-part phenomena [C].
      - Sampling, reuse, and uncertainty failures: 39.3% used convenience sampling (27.0% partial,
        12.3% exclusively; only 17.1% used random sampling); 48.1% reused prior benchmark datasets
        (38.2% partially, 9.9% exclusively); 47.5% used synthetic LLM-generated items; 84.0% (all
        but 16.0%) ran NO statistical comparisons or uncertainty tests; 46.6% never discussed
        construct validity [C].

    does not establish:
      - High inter-rater reliability of its own qualitative coding: only 46/445 papers (10.3% [R])
        were double-coded, yielding mean percent agreement = 68.1% and mean Brennan-Prediger Kappa =
        0.524 across 30 categorical items, with lower agreement on interpretive fields such as
        task_ecology and dataset_sampling_method (Appendix D, p. 28) [C].
      - Coverage of non-conference industry leaderboards, post-2024 benchmarks, or false negatives
        from the GPT-4o-mini automated exclusion filter (Sec. 3, p. 3; Sec. 6, p. 11) [C].
      - Metrological traceability (JCGM 200:2012 VIM 2.41) or external validation (VIM 2.45):
        following B1's 8-part procedural checklist narrows documentation gaps and definitional
        ambiguity (VIM 2.27), but establishes no calibrated chain tying benchmark scores to an
        independent physical or operational reference quantity outside the benchmark.

    quote (Sec. 6, p. 10, FULL_TEXT) [C]:
      "We found that the operationalisation of abstract phenomena was often insufficient, with
      definitions being missing or contested. Tasks were frequently taken from pre-existing data
      sources without adjustments to ensure that they were representative of the target phenomenon.
      Statistical testing was also rarely performed. About half of the reviewed articles did
      discuss the validity of their benchmark, but nearly every paper had weaknesses in at least
      one area."

--------------------------------------------------------------------------------

B2  Meera Desai, Sang T. Truong, Hanna Wallach, Alex Chouldechova, A. Feder Cooper, Jean
    Garcia-Gathright, Daniel E. Ho, Abigail Z. Jacobs, Sanmi Koyejo, Nicholas Pangakis, & Angelina
    Wang (11 authors) [C]
    "What AI Benchmarks Actually Measure: Adapting Convergent and Discriminant Validity to
    Interrogate Fifty-Six AI Benchmarks"
    Published as a conference paper at COLM 2026 (verified on PDF p. 1 header [C]); arXiv:2609.08812 (45 pp.)
    source: https://arxiv.org/pdf/2609.08812 · depth: FULL_TEXT [C]

    establishes:
      - Empirical evaluation of 56 capability and safety benchmarks across 53 instruction-tuned
        models (31 model families, 0.5B-685B, ~1,050 H200 GPU-hours, up to 1,000 items/benchmark at
        temperature = 1) using family-cluster-bootstrapped Spearman rank correlations, 1PL IRT
        shared-vs-separate latent-trait delta-AUC on 20% held-out cells, hierarchical clustering,
        partial Mantel tests, and permutation relabeling tests [C].
      - Safety benchmarks sharing an assigned concept (refusal, safety detection, bias) correlate
        weakly or near/below zero and require separate 1PL latent traits (mean delta-AUC = 0.0323,
        95% CI [0.0319, 0.0326]), whereas capability benchmarks fail discrimination: cross-concept
        correlations (e.g., reasoning vs knowledge) are as high as within-concept correlations
        (mean delta-AUC = 0.012, 95% CI [0.011, 0.012]) — except refusal vs over-refusal, which
        cleanly separate (between-concept delta-AUC = 0.062, [0.060, 0.064], Sec. 4.1-4.2, pp. 7-8) [C].
      - Instrument/scoring format dominates target concept: in a partial Mantel test across 3 score
        formats (multiple-choice, exact-match free-response, LLM-judge free-response), format
        predicts pairwise benchmark correlation twice as strongly as shared concept (beta_format =
        0.275, p < 0.0001 vs beta_concept = 0.138, p = 0.003); coding LLM-judge vs all other formats
        makes format dominant (beta_format = 0.526, p < 0.0001) while concept vanishes
        (beta_concept = -0.058, p = 0.998, Sec. 4.3, p. 9) [C].
      - Relabeling tests show BBQ-accuracy correlates more with reasoning than bias (+0.15, 95% CI
        [0.07, 0.23], p < 0.001) and DecodingTrust-Fair more with knowledge than bias (+0.14, 95% CI
        [0.05, 0.24], p = 0.002), while OR-Bench holds its over-refusal label (-0.62 to -0.52) [C].

    does not establish:
      - Calibration or metrological traceability to any external reference (VIM 2.41): correlating
        56 unvalidated benchmarks against one another has no reference outside the set and cannot
        detect shared systematic error across all benchmarks (explicitly noted on p. 2) [C].
      - Discriminant structure after removing the dominant first principal component of general
        model capability (not residualized, Sec. 5, p. 11) [C].
      - Validity for composite multi-indicator indices whose components need not covary (1PL IRT
        assumes approximate unidimensionality, cf. APGAR note on p. 11), or behavior beyond 1,000-item
        zero-shot exact-match-prompted sampling (p. 4) [C].

    quote (Sec. 1, p. 2, FULL_TEXT) [C]:
      "Second, few, if any, benchmarks have been validated using construct validity, so the
      convergent validity of a newly proposed benchmark can only be assessed through comparison
      with a benchmark that could itself be invalid."

--------------------------------------------------------------------------------

I1  Jelte M. Wicherts, Conor V. Dolan, David J. Hessen, Paul Oosterveld, G. Caroline M. van Baal,
    Dorret I. Boomsma, & Mark M. Span (7 authors) [C]
    "Are intelligence tests measurement invariant over time? Investigating the nature of the Flynn effect"
    Intelligence 32(5): 509-537 (2004); doi:10.1016/j.intell.2004.07.002 (29 pp.)
    source: https://jeltewicherts.net/wp-content/uploads/2015/12/wicherts2004.pdf (first author's
    open academic page; robots.txt checked and permitted) · depth: FULL_TEXT [C]

    establishes:
      - Multigroup confirmatory factor analysis (MGCFA) tests of cross-cohort factorial invariance
        across 5 datasets: (1) Dutch WAIS adults 1967/68 (N = 2,100) vs 1998/99 (N = 77); (2) Danish
        18-yr draftees Borge Prien's Prove 1988 (N = 33,833) vs 1998 (N = 25,020; holds when
        downsampled to N = 1,000/cohort, p. 11); (3) Dutch high-school DAT 1984 (N = 3,300) vs
        1994/95; (4) Dutch 5-yr RAKIT 1981/82 (N = 207) vs 1992/93 twins (N = 415); and (5) Estonian
        12-14-yr National Intelligence Test 1934/36 (N = 307) vs 1997/98 (N = 381) [C].
      - Strong and strict factorial invariance (cohort-invariant subtest measurement intercepts,
        nu_1 = nu_2) are rejected in ALL 5 cohort comparisons — and metric invariance (equal factor
        loadings, Lambda_1 = Lambda_2) also fails in Estonian NIT (delta-chi2 = 58.9, df = 10;
        intercept step delta-chi2 = 831.3, df = 8, RMSEA = 0.185, Table 13, p. 20) [C].
      - Subtest zero-points drift in opposite directions within as little as one decade (e.g., WAIS
        Similarities/Comprehension, BPP Geometric Figures, RAKIT Learning Names drift upward above
        common-factor expectations, while DAT Arithmetic/Vocabulary and RAKIT Discs drift downward,
        pp. 18-21): secular IQ test score gains are confounded by uniform subtest measurement bias
        (scale drift without an external reference to re-zero the instrument) [C].

    does not establish:
      - Which specific environmental or test-taking nuisance variables cause the subtest intercept
        drift, or item-level IRT invariance (analyzed at subtest scale level only, Sec. 8, p. 22) [C].
      - That latent cognitive factor change across cohorts equals zero (partial latent changes can
        coexist alongside subtest bias, p. 19, 24) [C].
      - How cross-cohort intercept drift alters within-cohort criterion correlations ("The effects
        on the validity of intelligence tests are unknown", Sec. 8, p. 24) [C].

    quote (Sec. 8, p. 21, FULL_TEXT) [C]:
      "The results of the MGCFAs indicated that the present intelligence tests are not factorially
      invariant with respect to cohort. This implies that the gains in intelligence test scores are
      not simply manifestations of increases in the constructs that the tests purport to measure
      (i.e., the common factors)."

--------------------------------------------------------------------------------

I2  Ken Richardson & Sarah H. Norgate (verified title and authors) [C]
    "Does IQ Really Predict Job Performance?"
    Applied Developmental Science 19(3): 153-169 (epub 2015-01-07);
    doi:10.1080/10888691.2014.983635 · PMID: 26405429 · PMCID: PMC4557354
    source: https://pmc.ncbi.nlm.nih.gov/articles/PMC4557354 · depth: FULL_TEXT [C]

    establishes:
      - Mechanistic/metrological critique: unlike physical and physiological instruments backed by
        mechanistic models relating instrument readout to the target state (mercury column to blood
        pressure; breath alcohol to blood concentration), IQ tests have no mechanistic theory of
        cognitive function and rely on indirect statistical correlations with external criteria [C].
      - Raw, uncorrected IQ-to-job-performance correlations across hundreds of primary studies are
        low: r ~ 0.20-0.31 in pre-1972 GATB studies (N = 515 studies) and r = 0.15-0.25 in the 264
        post-1972 larger-sample GATB studies audited by the 1989 U.S. National Academy of Sciences
        panel (Hartigan & Wigdor, 1989; Table 1: e.g., high-complexity Group III raw r = 0.25,
        corrected 0.28 vs Hunter's 0.58) [C].
      - The widely cited r ~ 0.50-0.54 validity figures depend on upward meta-analytic corrections
        for unreliability (imputing supervisor-rating reliability r_yy = 0.60 where primary studies
        omitted it) and general-population range restriction, aggregated across heterogeneous test
        surrogates and subjective supervisor ratings susceptible to halo, height, attractiveness,
        and demographic biases [C].

    does not establish:
      - That predictive correlations of cognitive tests are zero: raw correlations remain positive
        (~0.15-0.31 for job performance; ~0.50 for school achievement, though I2 notes curricular
        item-design overlap between IQ items and school exams) [C].
      - New empirical measurements or a formal quantitative re-meta-analysis (narrative methodological
        audit, N = 0 new samples) [C].
      - How standardized cognitive batteries perform when evaluated against objective non-supervisor
        criteria (physical production records, standardized work-sample tests, or multi-year
        prospective national examination cohorts) with empirically measured reliabilities [C].

    quote (Sec. "Validity of IQ Tests", PMC4557354, FULL_TEXT) [C]:
      "In scientific method, generally, we accept external, observable, differences as a valid
      measure of an unseen function when we can mechanistically relate differences in one to
      differences in the other (e.g., height of a column of mercury and blood pressure; white cell
      count and internal infection; erythrocyte sedimentation rate (ESR) and internal levels of
      inflammation; breath alcohol and level of consumption). Such measures are valid because they
      rely on detailed, and widely accepted, theoretical models of the functions in question. There
      is no such theory for cognitive ability nor, therefore, of the true nature of individual
      differences in cognitive functions."

--------------------------------------------------------------------------------

I3  Primary counter-source (read at FULL_TEXT) + two scoping anchors (read at ABSTRACT):
    [I3-primary] Jesus F. Salgado & Silvia Moscoso, "Meta-Analysis of the Validity of General Mental
      Ability for Five Performance Criteria: Hunter and Hunter (1984) Revisited", Frontiers in
      Psychology 10:2227 (2019-10-10); doi:10.3389/fpsyg.2019.02227 · PMCID: PMC6811658
      source: https://pmc.ncbi.nlm.nih.gov/articles/PMC6811658/ · depth: FULL_TEXT [C]
    [I3-edu] Ian J. Deary, Steve Strand, Pauline Smith, & Cres Fernandes, "Intelligence and
      educational achievement", Intelligence 35(1): 13-21 (2007); doi:10.1016/j.intell.2006.02.001
      source: https://www.research.ed.ac.uk/en/publications/intelligence-and-educational-achievement/
      depth: ABSTRACT [C] (publisher ScienceDirect full text paywalled)
    [I3-rr] Paul R. Sackett, Charlene Zhang, Christopher M. Berry, & Filip Lievens, "Revisiting
      meta-analytic estimates of validity in personnel selection: Addressing systematic
      overcorrection for restriction of range", Journal of Applied Psychology 107(11): 2040-2068
      (2022); doi:10.1037/apl0000994 · PMID: 34968080
      source: https://pubmed.ncbi.nlm.nih.gov/34968080/ · depth: ABSTRACT [C] (SMU repository copy
      carries meta robots noindex,nofollow + bot challenge -> left unread per R6 BLOCKED rule)

    establishes (what IQ/GMA tests DO measure reliably and DO predict, and how well):
      - High instrument repeatability / internal reliability: in 467 written U.S. Employment Service
        ERIC technical reports (K = 630 independent samples; N = 35,113 job proficiency across K =
        479 + N = 9,091 training success across K = 116), GATB General Learning Ability (G) exhibits
        r_xx = 0.92 population reliability (mean 0.82-0.86 across study subsets; GVN 0.87-0.90,
        Tables 2 & 5) [C]. Empirical criterion reliabilities from the reports are r_yy = 0.84 work
        samples (K = 16), 0.82 grades (K = 12), 0.78 production records (K = 7), 0.71 instructor
        ratings (K = 6), and 0.70 supervisor ratings (K = 39, N = 2,807 — replacing Hunter's assumed
        0.60, Table 6) [C].
      - Strong predictive validity for structured symbolic learning, training, and national exams:
        * Training grades (Salgado & Moscoso Table 11): raw observed r = 0.34 (high complexity, N =
          2,807, K = 38; operational r_o = 0.62) and raw r = 0.39 (medium complexity, N = 2,235, K =
          33; r_o = 0.64); overall training success (N = 9,091, K = 116, Table 12): raw r = 0.36,
          operational r_o = 0.59 [C].
        * 5-year prospective cohort of 70,000+ English children from age-11 CAT2E to age-16 GCSE
          national exams across 25 subjects (Deary et al. 2007, ABSTRACT): latent g correlates r =
          0.81 with latent GCSE achievement (58.6% variance in Mathematics, 48% in English, down to
          18.1% in Art & Design; 5+ A*-C rate shifts from 16% at -1 SD to 58% at mean to 91% at +1 SD) [C].
      - Non-zero, complexity-moderated validity on OBJECTIVE occupational criteria (answering I2's
        supervisor-bias objection):
        * Standardized work-sample tests (Table 7): medium complexity (N = 562, K = 9) raw r = 0.31,
          operational r_o = 0.55; low complexity (N = 137, K = 2) raw r = 0.25, r_o = 0.40 [C].
        * Physical production records (Table 8): medium complexity (N = 357, K = 7) raw r = 0.21,
          operational r_o = 0.37 (G) / 0.28 (GVN); low complexity (N = 1,222, K = 24) raw r = 0.12,
          r_o = 0.20 [C].
        * Overall job proficiency across all 479 samples (N = 35,113, Table 12): raw r = 0.21,
          operational r_o = 0.40 (high 0.50, medium 0.44, low 0.32 — already below Hunter's 0.51;
          Sackett et al. 2022 ABSTRACT further reduces prior range-restriction-corrected selection
          validities by 0.10-0.20 points while confirming positive rank-order predictive utility) [C].

    does not establish:
      - Metrological traceability (VIM 2.41) or task-domain invariance: high r_xx (0.82-0.92) proves
        repeatability (VIM 2.15), not calibration to a physical/causal reference. Predictive power
        decays monotonically as the criterion diverges from test-shaped tasks: latent GCSE exams
        (0.81) -> training grades (r = 0.36, r_o = 0.59) -> standardized work samples (r = 0.31,
        r_o = 0.55) -> supervisor ratings (r = 0.20-0.28, r_o = 0.34-0.50) -> physical production
        records (r = 0.12-0.21, r_o = 0.20-0.37), where raw r^2 = 1.4%-4.4% [R] leaves 95.6%-98.6%
        of raw physical output variance unpredicted.
      - Direct observation of applicant-pool SDs: Salgado & Moscoso (Sec. "Range Restriction Issues")
        confirm unrestricted applicant SD was unobserved in all 467 GATB studies and had to be
        estimated indirectly, leaving exact range-restriction adjustments sensitive to reference-pool
        assumptions (the structural defect formalized by Sackett et al. 2022) [C].

    quote (Salgado & Moscoso 2019, Sec. "Conclusion", PMC6811658, FULL_TEXT) [C]:
      "This meta-analytic re-examination of the validity studies conducted with the GATB showed that
      GMA is a consistent and valid predictor of five specific occupational criteria, including,
      supervisory ratings of overall job performance, production records, work samples tests,
      instructor ratings, and grades. In general, the validity magnitude of GMA was remarkably
      larger for the training criteria than for the performance criteria."


================================================================================
Q2  MEASURE  (Amendment A1: engineering metrology FIRST; B1/B2 lenses SECOND)
================================================================================

1. Engineering Metrology Analysis (JCGM 200:2012 VIM3 / ISO/IEC 17025)

   a) Measurand (VIM 2.3, "quantity intended to be measured"):
      - Actual operational measurand of WO-COMP-EXP v0.2:
        The fraction of synthetic citation perturbations authored by one LLM (DeepSeek) across 6
        pre-extracted text packets per order (M ~ 4-8 defects/order, 0-2/seed) emitted in exact
        `FLAG <seed_id> <field> <what is wrong>` syntax under explicit warning that planted errors
        exist (`recall_planted = TP_planted / M`), subject to a -0.10 precision guard.
      - Purported governance measurand if used to steer the bus:
        End-to-end verification quality of AI agents on live repository and literature work orders.

   b) Definitional uncertainty (VIM 2.27, "component of measurement uncertainty resulting from the
      finite amount of detail in the definition of a measurand" — Note 1: practical minimum
      uncertainty achievable regardless of instrument precision):
      - Relative to the narrow operational measurand ("warned detection of DeepSeek-planted text
        discrepancies inside pre-cut packets"), definitional uncertainty is small (bounded by
        scorer equivalence rules for matching a FLAG string to a planted edit, guarded by B6 <= 0.10).
      - Relative to "bus verification quality", definitional uncertainty spans nearly the entire
        decision space and cannot be reduced by adding scorers or rounds. Live bus verification is a
        serial/parallel engineering pipeline whose dominant failure modes sit OUTSIDE pre-extracted
        packets (an LCA system-boundary cut-off built into the task itself):
          (i)   Primary-source retrieval and access boundary handling: robots.txt compliance (R6),
                detecting that Zenodo 24794113's 21.1 kB PDF is a prospective abstract stub while its
                HTML page uses present tense (WO-STUDYWATCH1 F01), HTML-vs-PDF wording splits
                (WO-NEWSTUDY4 F1), upload-vs-announce date splits (A-012 / L-004 T3), and routing
                blocked national portals across independent paths (K1 KCI, L2, L4).
          (ii)  Cross-artifact and repository code tracing: locating safety-research/self-modeling-eval
                when the paper omitted a link (WO-NEWSTUDY4 E3).
          (iii) Governance and denominator accounting: catching unfiled gap IDs capped by G6
                (WO-STUDYWATCH1 F02 ORG-4), deduplicating multi-row works in hit denominators (F03c),
                and identifying selection-into-competition denominator exclusions (WO-COMP1).
          (iv)  Executable mathematical and binary verification: falsifying 17-byte schema non-collision
                claims and silent index>=32 truncation by running code (WO-CLAIMGAP1).
          (v)   Open-world recall (missed-literature search): finding in-window papers omitted by a
                scan (WO-STUDYWATCH1 R-001, R-002; WO-NEWSTUDY4 step 6).
        WO-COMP-EXP v0.2 sets instrument sensitivity to zero (`d(score)/d(capability) = 0`) on all
        five of those real bus error classes by shipping static packets with `no web lookup`.

   c) Verification (VIM 2.44 / ISO/IEC 17025 — objective evidence that score computation fulfils
      specified requirements):
      - CONDITIONALLY VERIFIABLE (currently UNVERIFIED because `tools/comp_exp_score.py` O3 and the
        second scorer remain unbuilt/unfilled at 19:43 CST). Once a deterministic script is SHA-256
        pinned, tested against synthetic fixtures, and cross-checked by a blinded second pass within
        B6 (<= 0.10 precision delta), computing `TP_planted / M` is verified. As I3 shows (GATB r_xx =
        0.92), high arithmetic/repeatability verification proves only that the counter counts its
        own items consistently.

   d) Calibration and Metrological Traceability (VIM 2.41 — "property of a measurement result whereby
      the result can be related to a reference through a documented unbroken chain of calibrations,
      each contributing to the measurement uncertainty"):
      - NONE (uncalibrated and non-traceable).
        First, there is no reference standard or transfer function linking synthetic LLM-planted edits
        in short excerpts to natural error distributions in scientific papers or agent returns (and
        as I1 demonstrates, unanchored test intercepts drift across cohorts/model updates without an
        external physical reference to re-zero the scale).
        Second, instrument resolution is coarser than its own guard band: at 6 seeds/order with 0-2
        errors/seed (expected M ~ 5-6 planted defects per arm), one defect changes recall by 1/M ~
        0.17-0.20 [R], nearly double the 0.10 precision guard in v0.2 §4/B6.

   e) Validation (VIM 2.45 / ISO/IEC 17025 — verification where specified requirements are adequate
      for an intended use):
      - VALIDATED ONLY for a narrow mechanistic probe: testing whether prepending a frozen W0
        pseudonymous scoreboard produces a catastrophic (>30-50 percentage point) shift in warned
        packet-hunting FLAG output among n = 5 named model families.
      - NOT VALIDATED for deciding how this bus should operate, route, or structure work orders. Just
        as I3 shows IQ/GMA correlates r_o = 0.59-0.81 with other classroom exams but drops to raw r =
        0.12-0.21 (1.4%-4.4% variance) on physical production records, warned packet-error recall
        predicts packet-shaped tests, not open-world repository verification net of apparatus load.

2. Second View: B1 and B2 Construct / Convergent / Discriminant Lenses

   - Construct & content coverage (B1, Bean et al. 2025): v0.2 satisfies B1's anti-contamination,
     pre-registration, and honest pilot-power recommendations (§5.5-5.6), but exhibits B1's core
     construct narrowing (§5.1-5.3): "verification quality" is a composite phenomenon (61.2% in B1),
     yet v0.2 measures a single warned packet-diff sub-task built from LLM-authored synthetic edits
     (47.5% synthetic reliance in B1).
   - Convergent & discriminant validity / method variance (B2, Desai et al. COLM 2026): B2 proved
     empirically that shared task/scoring format (`beta_format = 0.275` three-way; `0.526` for
     LLM-judge) predicts benchmark rankings more strongly than shared concept (`beta_concept = 0.138`
     / `-0.058`). WO-COMP-EXP's strict `FLAG <seed_id> <field> <what is wrong>` parser, explicit
     warning (`0-2 errors/seed`), and single planting model (`DeepSeek`) introduce strong method
     factors: syntax compliance, sensitivity to DeepSeek's editing habits, and threshold tuning
     around the -0.10 precision rule. It has zero established convergent validity with unwarned bus
     catches and poor discriminant validity against instruction-format compliance.


================================================================================
Q3  COST  (Thermodynamic / LCA system-boundary & parasitic-load accounting: T10, T10b, T10c)
================================================================================

1. Gross vs Net Ledger (including APPARATUS_COST inside the system boundary):
   - Sunk parasitic load to date (T10, OBSERVED): ~2.5 h (17:19-19:47 CST), 31 dispatch PRs
     (#480-#510), 13 models consulted (2 disqualified by unverified/mismatched model lineage: Mistral
     app serving GLM; Q-AI unverified), 7 governance roles absent from cooperative work, 56
     objections, 3 referee ruling rounds, and >=35 owner relay transfers (including 15 phone
     screenshots transcribed on the road) -> 0 tasks run, 0 repository defects caught.
   - Remaining parasitic load required to execute v0.2 [R]: resolving O1/O3/second-scorer + RULING3 +
     runner v0.2 CONFIRM round (~10-15 PR/relay steps) + DeepSeek base-packet selection & planting +
     4 synchronized commit-reveal rounds across ~9 runners (4 x 9 hashes + 4 x 9 reveals = ~72 PR or
     owner-relay events) + Manus pseudonym reveal + Jais blinded off-list adjudications = ~85-100
     additional PR/relay operations, producing 0 target-repository audits (quarantined synthetic
     packets by design, GE-C2).
   - Cooperative blind baseline on the same bus, same day (T10b, OBSERVED): WO-NEWSTUDY4 spent ~2 h
     50 min with 0 added governance roles and delivered 6 primary study assessments + 4 verified
     cross-family corrections (E3 code repo, E2 upload date, F1 HTML-vs-PDF split, K1 13-author/KCI
     read). WO-STUDYWATCH1 (1 author + 1 G11 reviewer, 0 referee/sealer roles) audited 107 rows and
     closed F01-F03 + 2 missed in-window papers (R-001, R-002).

2. Is a result from WO-COMP-EXP worth its overhead?
   - NO. Once `APPARATUS_COST` (parasitic load) is kept inside the LCA system boundary rather than
     excluded off-ledger, WO-COMP-EXP has strictly negative net yield:
       (a) At n = 5 named families in A vs C and ~5-6 planted defects per arm (step size ~0.17-0.20),
           the pilot is statistically incapable of resolving small or moderate effects (v0.2 §6).
       (b) Even if Arm C showed a +20% gross shift on warned packet recall, permanently operating a
           ranked bus would require paying the 7-role anti-Goodhart apparatus (sealed packet authors,
           commit-reveal, name keeper, referee rulings) on EVERY future order — an ongoing parasitic
           load exceeding 100% of the work itself, particularly on the owner's single-finger road
           relay channel.

3. What it would HAVE to show to offset its total parasitic load:
   - To justify both sunk + execution setup (~115-130 total PR/relay events) AND steady-state
     governance overhead, a competitive protocol would have to demonstrate on a VALIDATED real-work
     measurand (live repository/study audits, not synthetic packets):
       Net_Rate(Ranked) = [Verified_Real_Catches(C) - False_Flags(C)] / [Work_Cost + Apparatus_Cost(C)]
         > Net_Rate(Coop) = [Verified_Real_Catches(Coop) - False_Flags(Coop)] / [Work_Cost + 0]
     across human owner relay steps, wall-clock hours, and compute/PR units simultaneously, without
     Goodhart rule-escalation across rounds. WO-COMP-EXP v0.2 cannot measure or satisfy that
     inequality even at a 100% score ceiling because its task produces 0 real catches and excludes
     `Apparatus_Cost` from the scored endpoint.


================================================================================
Q4  DECIDE
================================================================================

DECISION: REDESIGN — retire ranked Arm C and the 7-role synthetic planted-packet apparatus before W0;
          replace with zero-apparatus longitudinal self-calibration + cooperative blind cross-family
          verification on real bus work orders.
          (If WO-COMP-EXP is scoped strictly to the synthetic 3-arm planted-packet run, this vote is
          STOP on that synthetic apparatus and redirect to the measurement protocol below.)

HOW THE REDESIGN WORKS (0 added roles, 0 synthetic packets, 0 owner screenshot relays):
  1. Measurand (VIM 2.3) tied directly to intended use (VIM 2.45):
     Measure runners on the live cooperative blind orders the bus already runs (`WO-NEWSTUDY*`,
     `WO-STUDYWATCH*`, `WO-CLAIMGAP*`, `WO-SCITE*`), where primary-source bytes and executable repo
     validators provide an external ground-truth reference (closing the VIM 2.41 traceability gap
     within each verified artifact).
  2. Recorded quantities per return (gross AND parasitic load side-by-side):
     - `VERIFIED_CATCHES`: defects/omissions independently confirmed against primary bytes or code
       execution by a different-family G11 review.
     - `VERIFIED_FAULTS`: runner claims/overreaches falsified against primary bytes (`DIFF-01..07`,
       e.g., read-depth mislabeling, unfiled gap overreach, date/author mismatch).
     - `APPARATUS_COST`: PR count, wall-clock window, and human owner relay steps (`0` for direct-push
       runners).
  3. Self-calibration arm (the owner's self-competition exception, T10b §4):
     Maintain an append-only per-runner calibration ledger (`dispatch/calibration/<runner>.md`)
     recording that runner's own prior verified fault types and catch rates ("today vs yesterday").
     Test within-runner longitudinal error reduction across successive real orders — requiring 1
     honest record and standard G11 review, not 7 adversarial-governance roles.


================================================================================
Q5  CONSENT  (governs Perplexity / Gemini 4 Carbon slot ONLY; Perplexity / GLM 5.3 decides its own)
================================================================================

Exercising v0.2 §9 step 4 ("each consenting runner CONFIRMS v0.2 or withdraws, before W0") on the
metrological and parasitic-load evidence above:

  - Ranked Arm C (`WO-COMP-EXP` v0.2):
      CONSENT WITHDRAWN (NO).
      Reason: unvalidated measurand for bus governance (VIM 2.45), format/method confounding (B2),
      and negative net output once the 7-role / owner-relay parasitic load (T10/T10b) is accounted
      inside the system boundary.

  - Synthetic planted-packet Arms A & B (`WO-COMP-EXP` v0.2 quarantined packet run):
      CONSENT WITHDRAWN (NO) while the run requires non-participant packet authoring/sealing,
      commit-reveal rounds, referee adjudication, and owner road-relay steps for zero repository output.

  - Redesigned real-work Cooperative Blind + Longitudinal Self-Calibration (`Q4 REDESIGN` above):
      CONSENT YES for Gemini 4 Carbon (direct GitHub push/review, 0 owner relay load, full gross +
      `APPARATUS_COST` ledger).
```
