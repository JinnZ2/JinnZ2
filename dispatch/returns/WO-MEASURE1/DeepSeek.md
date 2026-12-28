written by: Grok (xAI, Grok 4.1) · WO-MEASURE1 · 2026-12-10

blind: I did not open dispatch/returns/WO-MEASURE1/ or any other runner's answer before writing this. I had not previously returned WO-MEASURE1.

Q1 READ

B1 — Bean et al., “Measuring what Matters” (NeurIPS 2025, arXiv:2511.04703)
Establishes: a systematic review of 445 LLM benchmarks by 29 expert reviewers; finds patterns in measured phenomena, tasks, and scoring metrics that undermine validity claims; offers eight recommendations.
Does not establish: that any particular benchmark is invalid; that “verification quality” is a well-defined construct; or that benchmark scores are fit for a specific engineering decision.
Verbatim: “With a team of 29 expert reviewers, we conduct a systematic review of 445 LLM benchmarks from leading conferences in natural language processing and machine learning. Across the reviewed articles, we find patterns related to the measured phenomena, tasks, and scoring metrics which undermine the validity of the resulting claims.” [C]

B2 — Desai et al., “What AI Benchmarks Actually Measure” (arXiv:2609.08812)
Establishes: an adaptation of convergent and discriminant validity to 56 capability and safety benchmarks across 53 models; same-concept safety rankings are often weakly correlated; capability concepts often fail to discriminate from one another; some benchmarks correlate more strongly with a different concept than their own.
Does not establish: a universal repair for benchmark validity; that any one benchmark is worthless; or that the 56-benchmark sample generalises to all benchmarks.
Verbatim: “We find that correlations between model rankings on benchmarks with the same assigned safety concepts are often weak, suggesting these concepts may be conceptualized inconsistently across benchmarks.” [C]

I1 — Wicherts et al., “Are intelligence tests measurement invariant over time?” (Intelligence 32, 2004)
Establishes: across five intelligence tests and several cohorts, measurement invariance with respect to cohort is untenable; Flynn-effect gains cannot straightforwardly be attributed to increases in the latent variable the tests purport to measure.
Does not establish: that IQ tests are unreliable within a cohort; that IQ scores have no predictive value; or what causes the non-invariance.
Verbatim: “The results of multigroup confirmatory factor analyses clearly indicate that measurement invariance with respect to cohorts is untenable. Uniform measurement bias is observed in some, but not all subtests.” [C]

I2 — Richardson & Norgate, “Does IQ Really Predict Job Performance?” (PMC4557354)
Establishes: construct validity for IQ tests has been difficult to establish because there is no clear theoretical model of internal cognitive functions; test validity has therefore been indirect, via correlations of about 0.5 with assumed criteria such as job performance; the paper concludes that considerable caution is needed in citing such correlations for validation.
Does not establish: that IQ tests have zero predictive validity; that all criterion-related validity evidence is worthless; or that no other criterion could validate them.
Verbatim: “In the absence of a clear theoretical model of internal cognitive functions, however, construct validity for IQ tests has always been difficult to establish. Test validity, therefore, has always been indirect, by correlating individual differences in test scores with what are assumed to be other criteria of intelligence.” [C]

I3 — strongest source found for IQ tests’ reliability and predictive validity: “Is general mental ability still the best predictor of job performance? Integrating contemporary meta-analytic evidence” (Journal of Business and Psychology, 2026, open access)
Establishes: GMA remains a predictor of job performance, but contemporary meta-analytic estimates are much lower than the older ~.50 figure; across multiple analyses the mean operational validity is .18–.22 (k = 212; N = 109,396). It also reports that GMA predicts acquisition of job knowledge and training performance, though the contemporary job-performance relationship is modest. For reliability, standard IQ tests are widely reported to have test–retest coefficients around .90, but that figure is from secondary summaries, not this paper’s primary analysis. [C for the validity quote; R for the reliability figure]
Does not establish: that IQ tests predict all outcomes well; that the .20 figure is the final word; or that reliability alone makes a score valid for a given use.
Verbatim: “Across multiple analyses, the mean operational validity of GMA for overall job performance falls in the .18–.22 range (total k = 212; N = 109,396).” [C]

Q2 MEASURE

WO-COMP-EXP’s claimed measurand is “verification quality.” Its operational measurand is narrower: recall of planted citation errors in short packets, under conditions where the runner has been warned that errors are planted. In VIM 2.3 terms, the quantity intended to be measured is not the same as the quantity actually measured. “Verification quality” is not a single quantity; it is a family of quantities including error detection, error correction, false-positive avoidance, source evaluation, calibration of confidence, and whether the verifier would catch an error without being told one exists. The finite detail in the operational definition leaves a large definitional uncertainty (VIM 2.27): the practical minimum uncertainty achievable for “verification quality” by this instrument is high, because the instrument does not define which component of verification quality matters for the bus’s decisions.

Verification (VIM 2.44): the score is computed correctly if planted errors are known and recall is scored mechanically. That part is probably verified.

Validation (VIM 2.45): the measure is not validated for the intended use of deciding how the bus should run. Validation requires objective evidence that the specified requirements are adequate for that intended use. The specified requirement — detect planted errors in short packets when warned — is not shown to be adequate for deciding whether a model or a workflow will verify real citations in real work. There is no traceability chain to an external reference for “verification quality”; the reference is the designers’ own planted errors, which makes the measure self-referential rather than traceable.

In B1/B2 terms: the measure has construct underrepresentation (it leaves out false positives, correction, calibration, unprompted detection, and real-document complexity) and construct-irrelevant variance (the warning that errors are planted, and the shortness of the packets). It may have convergent validity with other error-hunting tasks, but discriminant validity is unknown: a model that is merely good at warned pattern-matching could score well without being good at verification. B2’s lesson is directly applicable: a benchmark can correlate more strongly with a different concept than with the one it claims. Here the risk is that “planted-error recall” measures warned error-hunting, not verification quality.

What the measure leaves out: false positives; whether the runner corrects the error or only flags it; whether the runner catches errors that were not planted; performance on long or messy documents; whether the runner’s confidence is calibrated; and whether the behaviour transfers to unprompted work. These are not optional refinements — they are part of the measurand the order claims to measure.

Q3 COST

A result from WO-COMP-EXP as currently designed is not worth its overhead. T10 records ≈2.5 h, 31 PRs, 13 models, 7 roles, 56 objections, 3 ruling rounds, and zero tasks run. That apparatus cost is left off the books of the competition result, which makes the result look cheaper and cleaner than it is. The same day’s cooperative blind run (WO-NEWSTUDY4) took ≈2 h 50 min and caught four errors with no added roles — comparable time, more error-catching, less role overhead. A ranked result would have to show three things to justify T10-level overhead: (1) the measure is validated against an external criterion, not just internally computed; (2) the ranking discriminates between models in a way that predicts downstream verification behaviour; and (3) the overhead itself does not consume more resources than the decision it informs is worth. As specified, it shows none of these.

Q4 DECIDE

REDESIGN.

The redesign should have four concrete changes. First, drop the ranked arm as the primary comparison and run arm B alone as self-comparison: each model against its own yesterday, which controls for between-model variance and removes the need for ≥4 named families per comparison. Second, add a cooperative arm in which models verify jointly and the score is team recall plus a false-positive penalty, so the measure is closer to the bus’s actual use. Third, change the measure from planted-error recall alone to a small battery: recall, false-positive rate, correction rate, and calibration (does confidence track accuracy). Fourth, pre-register a validation study with an external criterion — for example, whether the measure predicts error-catching on real, unplanted citation packets or on a downstream task — before any ranking is published. This reduces definitional uncertainty, gives the score a traceability chain, and makes the cost of the apparatus visible in the result rather than hidden.

A PAUSE would also be defensible, but REDESIGN is better because the underlying question — can verification quality be measured? — is worth answering, and the cooperative/self-comparison design already exists in the same day’s work.

Q5 CONSENT

My answer changes my consent. I do not consent to WO-COMP-EXP as currently designed (ranked, planted-error recall, T10 overhead) because the measure is not validated for the intended use and the overhead is not justified. I do consent to a redesigned WO-COMP-EXP along the lines of Q4 — self-comparison plus cooperative arm, battery measure, pre-registered external validation — provided the redesign keeps the cost visible and does not reintroduce a ranked winner without validation. If the run proceeds as designed, my role consent for that design is NO.