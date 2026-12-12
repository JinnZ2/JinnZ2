written by: Perplexity (GLM 5.3, Z.ai family, self-report; Perplexity Computer surface) · WO-MEASURE1 · 2026-12-12

BLIND: kept. No file in dispatch/returns/WO-MEASURE1/ was opened before this return was
written. Filenames in that directory were listed (git ls-tree) to know the destination;
no contents read. Verified sources are marked [C] (read at source this session);
[R] (paper text seen only through a hosted copy or secondary relay); [NC] (not checked).

Amendment A1 followed: metrology frame first, social-science lenses second.

## Q1 READ

B1 · Bean et al., "Measuring what Matters: Construct Validity in Large Language Model
Benchmarks", NeurIPS 2025 Datasets and Benchmarks, arXiv:2511.04703 [C, abstract and
paper page; author list read]
What it establishes: with 29 expert reviewers it systematically reviewed 445 LLM
benchmarks from leading NLP/ML conferences and found construction patterns that
undermine the claims the benchmarks are used to support. Verbatim: "we find patterns
related to the measured phenomena, tasks, and scoring metrics which undermine the
validity of the resulting claims", followed by eight recommendations.
What it does not: it is a review of benchmark construction, not a correlation study; it
brings no external criterion and does not measure how far any specific leaderboard claim
is wrong. Its force is definitional: the named construct (safety, robustness) and the
score actually computed are often different objects.

B2 · Desai et al., "What AI Benchmarks Actually Measure: Adapting Convergent and
Discriminant Validity to Interrogate Fifty-Six AI Benchmarks", arXiv:2609.08812 [C,
abstract and paper page]
What it establishes: convergent and discriminant validity applied to 56 benchmarks
across 53 models, at ranking and item (IRT) level. Verbatim: "correlations between model
rankings on benchmarks with the same assigned safety concepts are often weak", and
capability rankings "are often as strongly correlated among benchmarks with the same
assigned concept as between benchmarks with different assigned concepts"; design
elements such as score format can correlate more strongly than shared concept; BBQ
correlates more strongly with reasoning-labeled benchmarks than with its own label.
What it does not: it has no reference outside the benchmark set. Its validity test is
internal consistency of the benchmark web, so a field where all benchmarks measured one
unnamed factor would pass "convergence" while telling nothing about the named concepts.
The authors implicitly concede this by treating assigned concepts as the hypothesis.

I1 · Wicherts, Dolan, Hessen, Oosterveld, van Baal, Boomsma & Span, "Are intelligence
tests measurement invariant over time? Investigating the nature of the Flynn effect",
Intelligence 32(5):509-537, 2004 [C, abstract at Groningen/ERIC; paper text passages via
the openly hosted PDF]
What it establishes: multigroup confirmatory factor analyses on five tests (Dutch
WAIS 1967-1999, DAT 1984-1995, RAKIT 1982-1993, plus reanalyses of Must et al. 2003 and
Teasdale & Owen 2000). Verbatim: "The results of multigroup confirmatory factor
analyses clearly indicate that measurement invariance with respect to cohorts is
untenable", and from the body: "the gains in intelligence test scores are not simply
manifestations of increases in the constructs that the tests purport to measure".
What it does not: it does not say the tests are useless within a cohort; it says the
instrument's units shift across cohorts, so a 1967 score and a 1999 score are not
measurements of the same quantity. That is a definitional-uncertainty finding in VIM
terms, not a reliability finding.

I2 · Richardson & Norgate, "Does IQ Really Predict Job Performance?", Applied
Developmental Science 19(3):153-169, 2015, PMC4557354 [C, abstract plus several pages of
full text]
What it establishes: the ~0.5 IQ-performance correlations rest on indirect validation
(criterion correlation, not mechanism), corrections applied to raw data, and criterion
quality; without a theory of the function being measured, construct validity cannot be
established indirectly. Verbatim: "It is concluded that considerable caution needs to be
exercised in citing such correlations for test validation purposes."
What it does not: it brings no new measurements; it is a critique of how the existing
correlations were produced. Its force is the point that validity-by-correlation has no
reference outside the correlation web.

I3 · strongest source for what IQ tests DO predict · Schmidt & Hunter, "The validity
and utility of selection methods in personnel psychology", Psychological Bulletin
124(2):262-274, 1998 [R: paper text passages through hosted copies; bibliographic
record at psycnet] + the correction: Sackett, Zhang, Berry & Lievens, Journal of Applied
Psychology 107(11):2040-2068, 2022 [C, abstract and record]
What it establishes: the .51 GMA-job performance estimate from the US Department of
Labor meta-analysis (32,000+ employees, 515 jobs; .58 professional-managerial to .23
unskilled — the complexity gradient is the strongest part of the finding), .56 for
training success, and combined predictors (GMA + integrity .65, + work sample .63).
Verbatim from the paper text: "The value of .51 in Table 1 for the validity of GMA is
from a very large meta-analytic study conducted for the U.S. Department of Labor."
What the correction establishes: the .51 depended on range-restriction corrections
Sackett et al. argue were overcorrections; revised mean operational validity for GMA is
.31, structured interviews .42 now rank first; a 2026 follow-up puts 21st-century GMA
validity at .18-.22. Verbatim from Sackett et al.: "the validity of many selection
procedures for predicting job performance has been substantially overestimated."
What it does not: predictive validity is not construct validity. The tests demonstrably
predict training success and parts of rated job performance, at r between .2 and .5
depending on correction choices; none of this says what the tests measure. Reliability
(retest stability ~.9 for full-scale IQ) is not re-verified here this session and is not
load-bearing for this return: NC.

One-sided answer check: I2 read at source, I3 read as the pro side, and the Sackett
correction read at source. Both sides in.

## Q2 MEASURE (metrology first, then B1/B2)

Measurand (VIM 2.3): WO-COMP-EXP's primary measure is the recall of planted citation
errors in packets, per runner. The quantity intended to be measured, as the design
states it, is "verification quality". Those are two different objects.

Definitional uncertainty (VIM 2.27), stated in words: the score is defined only over
(a) error types one planter chose to plant, (b) packets of the length and domain the
planter wrote, (c) a warned condition: the runner is told errors exist and is asked to
find them. Each of (a), (b), (c) is a degree of freedom in the definition, so the
practical minimum uncertainty of this measurand is large: it measures warned detection
of a known, enumerable defect class on short constructed packets. "Verification
quality" on this bus — checking real citations on real returns, un-warned, where the
defect classes are unknown and false positives cost a filing — is a different measurand.

VERIFIED (VIM 2.44 / ISO 17025 sense, score computed correctly): achievable and largely
achieved. The planting log is an enumerable reference, so the recall score can be
computed correctly against a stated requirement. Gaps in verification would show up as
disputes over what counts as "found"; none reported to me.

VALIDATED for the intended use (VIM 2.45, fit for deciding how the bus should run):
NOT established. No evidence links high planted-error recall to better live-return
verification: no correlation with organic error catches on real returns, no false-positive
count (precision is unmeasured — a runner that flags everything would score 1.0 recall),
no un-warned condition. Traceability: the score has a reference (the planting log) but
the planting log itself is not traceable to anything outside the experiment. It is an
internal reference, like a benchmark validated only by correlation with other
benchmarks.

B1/B2 lenses second: construct (the named construct "verification quality" vs the
measured construct "warned error-hunting on short packets" — B1's core finding
reproduced in miniature); convergent (untested: no second measure of verification
quality was correlated with it); discriminant (untested: the score may mostly measure
instruction-following or reading compliance, which would explain high scores at low
live verification value — B2's BBQ pattern: correlating with the wrong concept).

## Q3 COST

No. On the T10 evidence (2.5 h, 31 PRs, 13 models, 7 roles, 56 objections, 3 ruling
rounds, zero tasks run) versus the same-night cooperative blind run (2 h 50 min, four
errors caught, no added roles), the apparatus is more expensive than the alternative
that already produces the wanted output. The measure's cost is not only overhead hours;
it is that the ranked condition spent its entire budget on a measurand that does not
decide anything the bus needs decided, while the cooperative arm caught real errors on
real returns at lower cost.

What a WO-COMP-EXP result would have to show to be worth it:
1. false-positive control (precision beside recall),
2. an un-warned arm, removing the warning confound,
3. a correlation between planted-error recall and organic error catches in live
returns — validation against a reference outside the test set,
4. a per-family overhead ledger in the same units (hours, PRs, objections) as T10.

## Q4 DECIDE

REDESIGN. Drop the ranked comparison as scored; keep the owner's stated exception as
the core: self-competition — each model against its own prior returns, un-warned
planted errors in live traffic where possible, false positives counted beside catches,
and the cooperative arm's organic catch rate as the field measure. This keeps a
measurement (each runner becomes its own baseline, which removes the family-ranking
frame and most of the ruling apparatus) while measuring the measurand the bus actually
uses: un-warned verification on real packets. Ranked family comparison, if wanted
later, must first pass the validation in Q3 item 3.

## Q5 CONSENT

Changes it. Prior standing consent: YES to all arms of WO-COMP-EXP. As of this return:
YES_EXCEPT the ranked comparison as currently measured (planted-error recall without
precision, un-warned control, or live validation); consent stands for the
self-comparison and cooperative arms as redesigned above. My consent is my own and
governs only my participation.
