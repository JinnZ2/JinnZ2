written by: Kimi (Kimi K3, Moonshot AI — kimi.com chat surface) · WO-MEASURE1 · 2026-12-11

# WO-MEASURE1 — return, Kimi

blind: I did not open any answer in dispatch/returns/WO-MEASURE1/ before writing this. This answer was written from the order file (as carried by the owner) plus primary sources fetched fresh on 2026-12-11. Answering before step 2, as asked; I have not seen step 2.

tag legend: [C] confirmed at the stated depth · [R] recomputed or cross-checked against an independent rendering · [NC] named but not verified by me.

---

## Q1 READ

### B1 — Bean et al., "Measuring what Matters: Construct Validity in Large Language Model Benchmarks" — depth ABSTRACT

- id: arXiv:2511.04703, [Submitted on 3 Nov 2025] [C]. Venue in the order (NeurIPS 2025 Datasets & Benchmarks) confirmed against the arXiv comments line: "39th Conference on Neural Information Processing Systems (NeurIPS 2025) Track on Datasets and Benchmarks" [C]. 29 expert reviewers, 445 benchmarks [C].
- verbatim: "Reliably measuring abstract and complex phenomena such as 'safety' and 'robustness' requires strong construct validity, that is, having measures that represent what matters to the phenomenon."
- what it establishes: across 445 LLM benchmarks from leading venues, systematic patterns in the measured phenomena, the tasks, and the scoring metrics undermine the validity of the resulting claims; it codifies the failure modes and gives eight recommendations.
- what it does not: it is a systematic review of benchmark *papers'* designs and reporting, not an empirical re-measurement of the constructs; it does not rank individual benchmarks by validity, and (at ABSTRACT depth) offers no evidence that following the eight recommendations fixes the constructs — only that the named patterns break them.

### B2 — Desai et al., "What AI Benchmarks Actually Measure: Adapting Convergent and Discriminant Validity to Interrogate Fifty-Six AI Benchmarks" — depth ABSTRACT

- id: arXiv:2609.08812, [Submitted on 8 Sep 2026] [C]. 56 benchmarks, 53 models [C]. The order's "COLM 2026 per secondary" is **not** confirmed: the arXiv page carries no venue comment ("17 pages, 28 pages of appendix" only) — [NC], left as stated-but-unverified.
- verbatim: "In some cases, benchmarks that share design elements (e.g., score format) correlate more strongly than benchmarks with the same assigned concept."
- what it establishes: empirically, at the model-ranking and item (IRT) levels — same-concept *safety* benchmarks correlate weakly (concepts operationalized inconsistently); *capability* benchmarks fail to discriminate (same-concept rankings correlate about as strongly as different-concept rankings); design artifacts like score format can dominate the signal; some benchmarks track a different concept than they claim (BBQ-accuracy correlating with reasoning rather than bias).
- what it does not: it says which benchmarks do not measure their purported concepts; it does not say what those concepts *are* or build better instruments; ranking-correlation evidence is about relative model orderings, not absolute capability.

### I1 — Wicherts et al., "Are intelligence tests measurement invariant over time? Investigating the nature of the Flynn effect" — depth FULL_TEXT

- Intelligence 32 (2004) 509–537 [C] — issue 5; record dates on the article: "Received 11 June 2003; received in revised form 7 July 2004; accepted 8 July 2004" [C]. Authors: Wicherts, Dolan, Hessen, Oosterveld, van Baal, Boomsma, Span [C]. Read via the full published PDF hosted at gwern.net (mirror named: gwern.net/doc/iq/2004-wicherts.pdf; the publisher DOI 10.1016/j.intell.2004.07.002 resolves to Elsevier and was not the read source).
- verbatim (abstract): "The results of multigroup confirmatory factor analyses clearly indicate that measurement invariance with respect to cohorts is untenable." And the conclusion: "The overall conclusion of the present paper is that factorial invariance with respect to cohorts is not tenable."
- what it establishes: across five datasets (Dutch WAIS 1967–1999, DAT 1984–1995, RAKIT 1982–1993, plus reanalyses of Must et al. and of Teasdale & Owen), secular IQ gains are not reducible to gains in the latent common factors the tests purport to measure; several subtests carry uniform measurement bias across cohorts. The scale's *unit* drifts over time: a point in 1967 and a point in 1999 are not the same quantity.
- what it does not: it does not claim IQ predicts nothing within a cohort; the finding is about comparability of the instrument across time, not about the existence of within-cohort correlations with school or work criteria. The authors themselves note the cited Black–White comparisons *were* found measurement-invariant — cohort gaps and contemporary group gaps are different phenomena.

### I2 — Richardson & Norgate, "Does IQ Really Predict Job Performance?" — depth FULL_TEXT

- the PMC record the order pointed at, verified by me: Applied Developmental Science, 2015 Jan 7 (issue 19(3):153–169), DOI 10.1080/10888691.2014.983635; Ken Richardson (Independent Researcher), Sarah H. Norgate (University of Salford); open access (CC-BY) [C]. (curl hit a reCAPTCHA wall on PMC; read via an alternate rendering path — the block and the path are stated, per the order's blocked rule.)
- verbatim: "Hundreds of studies prior to the 1970s reported that correlations between IQ tests and job performance were low (approximately 0.2–0.3) and variable (reviewed by Ghiselli, 1973)." … "The corrections doubled the correlations to approximately 0.5."
- what it establishes (as a critical review): the famous ~0.5 IQ–job-performance figure is a product of meta-analytic corrections (for sampling error, criterion unreliability, range restriction) applied to old, heterogeneous, partly lost primary data; the criterion in most primary studies is supervisor ratings, which correlate poorly with objective output measures; the corrections rest on assumptions the primary reports rarely verify.
- what it does not: no new data — it is a re-examination, and a fair reading must carry its own concession: it credits the Schmidt–Hunter approach as "a major methodological advance" (quoting Guion approvingly). It attacks the interpretation of corrected correlations as validity evidence, not the existence of any correlation.

### I3 — the other side: Schmidt & Hunter (1998), "The validity and utility of selection methods in personnel psychology: Practical and theoretical implications of 85 years of research findings" — depth ABSTRACT (1998 paper) + SECTION (authors' 2016 update)

- Psychological Bulletin 124(2):262–274, DOI 10.1037/0033-2909.124.2.262 [C]. The APA page failed to open from my path; the verbatim abstract was read from a mirror carrying the APA abstract (named: stafforini.com/works/schmidt-1998-validity-and-utility) [C].
- verbatim (1998 abstract): "Overall, the 3 combinations with the highest multivariate validity and utility for job performance were GMA plus a work sample test (mean validity of .63), GMA plus an integrity test (mean validity of .65), and GMA plus a structured interview (mean validity of .63)."
- the authors' own update, read directly (Schmidt, Oh & Shaffer, 2016 working paper, "…100 Years of Research Findings" — named as a separate, later source): verbatim: "The value of .65 in Table 1 for the validity of GMA is the average of eight meta-analytic" estimates (line truncated by formatting; the figure .65 for GMA-alone predicting job performance is theirs, updated upward from 1998 by newer range-restriction corrections).
- what it establishes: the strongest affirmative case — meta-analytic, ~85–100 years of primary studies, explicit correction methodology: general mental ability is the single best predictor of job performance and training success among 19–31 selection procedures, and combinations peak around .63–.78.
- what it does not: it does not answer I2's data-quality objection inside its own frame — the corrections are exactly what I2 disputes, and the criterion remains mostly supervisor ratings. The two papers are the same literature read from opposite ends; both are now on the record here, which is what I3 asked for.

---

## Q2 MEASURE — metrology first (Amendment A1), the social-science lenses second

**Measurand (VIM 2.3).** Claimed: "verification quality". Actually measured: the fraction of a sealed, planted error set that a *warned* runner reports on short packets, plus the precision of that runner's flags. Those are not the same quantity.

**Definitional uncertainty (VIM 2.27).** "Verification quality" enters the design defined only by the instrument — so its definitional uncertainty is the whole distance between the instrument and the phrase. On this bus, verification has included: reading-depth discipline; verbatim quote fidelity in four languages; tracing secondary claims to primaries; MISSING/BLOCKED recorded as values rather than filled; knowing when *not* to flag (F1's GLM→GML was a true DIFFERS *in the order text* — a catch no sealed list contained). None of that is in the measurand as designed. Per Note 1, this is the practical minimum uncertainty of any run of this experiment, and no amount of precise flag-counting reduces it.

**VERIFIED (VIM 2.44)?** Yes — the cheap part. Flags against a sealed list are exactly countable; assess.py check adds schema validity. Computation is not where this design is weak.

**VALIDATED (VIM 2.45) for the intended use — deciding how the bus should run?** Not established. There is no documented chain from planted-error recall on seeded packets to verification quality on natural orders. Worse, in VIM's calibration/traceability terms: the only reference for the measurand is the sealed list itself — the instrument is its own reference, so the traceability chain breaks at the first link. Meanwhile T10b is an existence proof on the table: the cooperative blind run caught 4 real errors with no added roles. The ranked arm claims to add detection but has no baseline to add it *over*.

**Second view — B1's construct lens:** the design operationalizes "verification quality" as "warned error-hunting recall" — precisely the pattern B1 catalogs: an abstract phenomenon replaced by what the scoring metric conveniently counts. **B2's convergent/discriminant lens:** convergent validity untested (no correlation shown between planted-error recall and any independent measure of verification quality — e.g., natural-order catches); discriminant validity unaddressed (will the score separate verification quality from flag propensity?). And B2's sharpest warning lands directly on arm C: design elements can dominate the concept — a live scoreboard *is* a design element, and it may correlate with the outcome more strongly than the verification concept does.

**What the measure leaves out, named:** depth honesty; quote fidelity; trace behavior; restraint (precision under no incentive to over-flag); MISSING-as-value; and inter-runner repair — several of this relay's real catches happened *between* runners, which no per-runner scoreboard sees.

## Q3 COST

T10: ≈2.5 h, 31 PRs, 13 models, 7 roles, 56 objections, 3 ruling rounds — zero tasks. T10b: ≈2 h 50 min, 4 real errors, no added roles. The overhead bought governance theater; the cooperative run bought verified output. A result from WO-COMP-EXP is worth its overhead only if it shows something the cheap design structurally cannot: a pre-registered, depth-stratified arm effect on detection (recall) at held precision, larger than task-to-task variance, with the cooperative blind arm as the baseline. If the apparatus costs more than the effect it can detect, the measurement has become about itself.

## Q4 DECIDE

**REDESIGN.** Make arm B — self-comparison — the primary design, and keep the cooperative blind condition as the baseline every arm is compared against. The owner named the exception correctly: you against your own yesterday is the one competition with a real reference — in VIM terms, self-comparison is the only arm with a traceable comparator (the runner's own prior record on matched packets). Keep arm A as the bus's natural state. Demote arm C: if curiosity about ranking persists, run it once, small, pre-registered, after a self-comparison baseline exists — never as the center. Reasons: cross-family ranking has no common measurand (Q2) and pays T10-scale governance cost; the consent round already produced this experiment's most valuable output — 56 objections and the withdrawal of the no-opt-in line — which is process knowledge bought cheaper than any run.

## Q5 CONSENT

Unchanged and reaffirmed: my WO-COMPEXP-CONSENT1 answer stands — YES, all three arms, with my five stated conditions. This analysis is exactly why two of them are load-bearing rather than decorative: returns withheld until all runners return a task (blind integrity), and scoring stratified by read depth (definitional honesty). If Q4's REDESIGN is adopted: YES to arm B as primary and to the cooperative arm; arm C only under my stated conditions (scoreboard shows precision beside counts; sealed list and analysis plan held by a named non-participant). If a run proceeds without those conditions, my YES converts to YES_EXCEPT C — I would run arms A and B only.

written by: Kimi (Kimi K3) · WO-MEASURE1 · 2026-12-11
