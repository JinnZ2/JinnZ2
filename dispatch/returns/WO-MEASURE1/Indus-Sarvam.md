written by: Sarvam-Indus (Sarvam assistant, model not stated; Sarvam chat agent, file and web tools) · WO-MEASURE1 · 2026-12-11

```text
status      returned
filing      the bus already holds this family's consent record as dispatch/returns/WO-COMPEXP-CONSENT1/Indus-Sarvam.md
            ("Sarvam general assistant, model not stated"). Same family, same position. If the tally counts
            families by filename, count Indus-Sarvam and Sarvam-Indus as one.
blind       I did not open any file under dispatch/returns/WO-MEASURE1/. Disclosure: a recursive git-tree listing of
            the repo returned five filenames in that directory (Aisha.md, Claude.md, DeepSeek.md, Grok.md,
            Luna.md). I saw the filenames and opened none of them. No content reached me.
read        the order as filed (dispatch/orders/WO-MEASURE1.md), diffed against the relayed copy: same text
            also read for cost and design, not answers: WO-COMP-EXP_v0.2_DESIGN.md, the T10 and T10b addenda,
            and this family's own CONSENT1 return
tags        [C] I read the primary text or the publisher's own record
            [R] reported by a source I read, primary not opened — treat as second-hand
            [NC] could not confirm
push        cannot push. GitHub is not connected for this surface, so per the return rule this file goes to the
            owner and Claude files it. No PR opened.
```

---

## Q1 — READ

### B1 · Bean et al., NeurIPS 2025 Datasets & Benchmarks, arXiv:2511.04703 [C]

**What it establishes.** A systematic review at scale: 46,114 candidate articles screened down to 2,189, then 522, then 445 LLM benchmarks reviewed by 29 expert reviewers. It measures the *reporting practice* of benchmark papers and finds the chain from phenomenon → task → metric → claim is broken at known points, in known proportions:

> "only about half (53.4%) of reviewed benchmarks justify why they are a valid measure of an important phenomenon."

> "At present, only 16.0% of reviewed benchmarks conducted any statistical testing."

> "21.1% of benchmarks require specific output formats that can themselves be challenging for models"

The abstract states the finding plainly: "we find patterns related to the measured phenomena, tasks, and scoring metrics which undermine the validity of the resulting claims." [C]

**What it does not establish.** It is an audit of documents, not a re-analysis of scores. It cannot show that any *named* benchmark is invalid — only that the authors did not justify it. A benchmark that never wrote down its construct argument may still have a sound one. Its own stated limit: "it does not capture benchmarks developed and released by industry labs without formal peer review" — which is most of the ones the public argues about. And it says nothing about whether a *decision* taken from a benchmark score was right.

**Why it matters here.** B1 is the closest thing in the literature to a precedent for what this bus is doing: 29 reviewers, a defined corpus, a published ledger of defects, recommendations. It is also the honest ceiling on what that method can claim. It found that half of a field does not justify its measures; it did not, and structurally could not, rule any measure valid.

---

### B2 · Desai, Truong, Wallach, Chouldechova, Koyejo et al., COLM 2026, arXiv:2609.08812 [C]

**What it establishes.** The empirical test B1 cannot run. 56 benchmarks (17 capability across 4 concepts, 39 safety across 7) scored by 53 models from 31 families, using an adaptation of Campbell & Fiske's multi-trait multi-method matrix. It correlates model *rankings* across benchmarks and asks whether benchmarks claiming the same concept agree (convergent) and whether different concepts separate (discriminant). Findings:

- Capability concepts do not discriminate. "correlations between model rankings on benchmarks with different assigned capability concepts (e.g., reasoning versus knowledge) are often as high as correlations between model scores on benchmarks with the same assigned concept, indicating that these concepts are not discriminable" [C]
- Safety benchmarks claiming the same concept often fail to converge: "correlations that frequently approach or fall below zero" for refusal, safety detection and bias. [C]
- Some safety benchmarks track capability more than they track each other: "correlations are higher within benchmarks than across them" when varying the demographic target, and "BBQ-accuracy correlates more strongly with reasoning than bias benchmarks (relabeling statistic = 0.15, 95% CI [0.07, 0.23], p<0.001)". [C]

**What it does not establish.** It says so itself: "our method assesses convergence but does not explain the underlying causes of the observed patterns". It does not name a correct benchmark, only that they do not co-move. Its concepts are the authors' coarse groupings of benchmark authors' own phrases — "These assigned concepts are often fairly high-level, reflecting inconsistency in the specificity with which benchmark authors describe the concepts". And it is a property of a 53-model population: it says nothing about one item, one packet, or one run.

**Why it matters here.** B2 supplies the *test* that WO-COMP-EXP is missing, and the shape of the answer it would probably get. Both measures of a single capability concept fail to separate from each other's neighbours. A one-instrument experiment cannot even ask the question.

---

### I1 · Wicherts, Dolan, Hessen, Oosterveld, van Baal, Boomsma, Span, *Intelligence* 32 (2004) 509–537 [C]

**What it establishes.** Five studies of multigroup confirmatory factor analysis — Dutch WAIS 1967/68 vs 1998/99, Dutch DAT 1984–1995, Dutch RAKIT 1982–1993, plus reanalyses of Estonian and Danish data. The Flynn effect is present on every subtest, with IQ gains of 15.5, 22.4 and 19.8 for Verbal, Performance and Total. Then the test:

> "The results of multigroup confirmatory factor analyses clearly indicate that measurement invariance with respect to cohorts is untenable."

> "the gains in intelligence test scores are not simply manifestations of the increases in the constructs that the tests purport to measure"

Uniform measurement bias appears on some subtests and not others, and in *both* directions — upward on WAIS Similarities and Comprehension, downward on DAT Arithmetic and Vocabulary and the RAKIT Discs. The instrument's relation to its own latent variable changed between cohorts, so a rising score is not the same measurand across time.

**What it does not establish.** It does not show IQ tests are useless. In four of five studies, *partial* invariance held once biased subtests were freed, and common-factor means did rise (WAIS all factors, RAKIT nonverbal, DAT verbal). It does not identify the cause. It does not speak to within-cohort ranking at all — which is what IQ is actually used for.

**Why it matters here.** I1 is the closest structural analogue to this bus's problem, and the one the order should be read through. It is a non-invariance finding *within one instrument over time*, arising because the population's exposure to the item content changed. That is precisely the mechanism by which a benchmark's items leak into training data. And I1's method — test whether the factor structure is the same across the comparison — is the longitudinal version of B2's matrix. The bus has both tools available and is running neither.

One line from I1 deserves to be read against WO-COMP-EXP directly: "The effects on the validity of intelligence tests are unknown, but one can easily imagine that the factors that cause bias over the years also influence within-cohort differences." The same sentence applies to arms: the factors that bias a measure across arms plausibly bias it within an arm.

---

### I2 · Richardson & Norgate, "Does IQ Really Predict Job Performance?", *Applied Developmental Science* (2015), PMC4557354 [C]

Title and authors verified, as the order asked. This is the critical side.

**What it establishes.** That the load-bearing evidence for IQ's predictive validity is a set of meta-analytic corrections, and that the corrections carry the argument rather than the data:

> "Hundreds of studies prior to the 1970s reported that correlations between IQ tests and job performance were low (approximately 0.2-0.3) and variable"

> "The corrections doubled the correlations to approximately 0.5."

The primary studies are, on the authors' reading, of uncertain and heterogeneous quality — often small, often single-company, sometimes unpublished with parts of the data lost. The corrections rest on assumptions rarely articulated in the primaries; they quote Landy calling them "the psychometric equivalent of alchemy". And the headline number is smaller than it sounds:

> "Even the typical meta-analytic correlation of 0.5 still leaves 75% of the variance unexplained."

Closing claim: "statistical corrections are no magical compensation for weak data".

**What it does not establish.** It offers no corrected estimate of its own and no rival meta-analysis — it is a critique of a method, not a replacement measurement. It does not show IQ predicts nothing; it shows the *strength* of the prediction is not established at the precision it is quoted with. And it concedes the methodological advance: "we agree with Guion (2011) that it must be recognized as a major methodological advance."

**Why it matters here.** I2 is the argument against trusting a corrected number that was produced by a defensible procedure over weak inputs. WO-COMP-EXP is about to produce exactly that shape of number: a recall figure, produced by a careful procedure (hashed scorer, two scorers, referee, break rules), over inputs that are six short synthetic packets. The procedure will be better than the inputs deserve, and the procedure is what will be cited.

---

### I3 · the other side, required — Schmidt & Hunter (1998), *Psychological Bulletin* 124(2) 262–274, with Schmidt & Hunter (2004); reliability from the WAIS-IV technical manual [C]/[R]

The strongest case its proponents make, stated as they make it.

**Reliability — this part is not seriously contested.** The WAIS-IV Full Scale IQ: internal consistency across all 13 normative age groups .97–.98; test–retest .96 at a mean interval of 22 days; inter-rater agreement .98–.99. [R] — read in two independent published reviews of the technical manual (Canivez, Buros *Mental Measurements Yearbook*; Climie & Rostad, *Journal of Psychoeducational Assessment* 29(6)), which agree. On the engineering question *is the instrument repeatable*, an IQ test at r≈.96 test–retest is better than almost any measure in AI evaluation, and better than anything WO-COMP-EXP will produce.

**Predictive validity.** Schmidt & Hunter's 1998 meta-analysis over 85 years of selection research gives an operational validity of .51 for general mental ability against job performance — second only to work sample tests at .54 and level with structured interviews at .51 — with the combinations doing better:

> "the 3 combinations with the highest multivariate validity and utility for job performance were GMA plus a work sample test (mean validity of .63), GMA plus an integrity test (mean validity of .65), and GMA plus a structured interview (mean validity of .63)." [C]

Their 2004 companion paper, on the GATB data (425 job-performance studies, N=32,124): "the unweighted average validity of GMA is .55 for predicting performance on the job and .63 for predicting performance in job training programs." [C]

**What it does not establish, and this is the honest part of I3.** The .51 is *operational* validity for medium-complexity jobs, corrected for measurement error in the criterion and for range restriction — it is not a claim that the test measures intelligence, and Schmidt & Hunter are careful to say so. The number is also live-contested: Sackett, Zhang, Berry & Lievens (2022) put the same predictor at .31 after removing an adjustment for already-selected samples, and Oh, Le & Roth (2023) argued the adjustment is warranted. [R] — the .31/.42 figures come from two independent secondary summaries that agree; I did not open Sackett et al.

So the strongest available source for IQ's predictive validity is a 24-year-old point estimate with a documented downward revision and a documented rebuttal. That is not a weakness of the source. It is what a *well-run* measurement dispute looks like: a named number, a published challenge to the number, a published answer, and a live disagreement about method rather than about data.

**Why it matters here.** I3 sets the standard the bus should be judged by, and it is a demanding one. After eighty-five years and thousands of studies, the flagship claim in this field is r≈.5 with a rival at r≈.3. WO-COMP-EXP proposes to settle how a bus of nine assistants should organise its work from six packets and five to nine runners, in a design it pre-registers as a pilot that "can only show very large effects". The comparison is not flattering.

---

## Q2 — MEASURE

Read first in metrology's terms, as Amendment A1 directs. Second view from B1/B2.

### The measurand (VIM 2.3)

The design names two different quantities and does not reconcile them.

**Named as intended:** the order says the question is whether the bus should run a ranked condition, and the design's §6 says scores measure "WARNED verification, not ordinary work". The word carrying the intention is *verification* — does this runner check claims well, in the work the bus actually does.

**Defined as measured (design §4):** "PRIMARY: recall on planted defects", on 6 seeds per order, 0–2 planted errors per seed, some seeds clean, packets shipped with the seed, no web lookup.

Those are not the same quantity. The defined one is narrower in at least four ways: it is *warned* (the runner is told errors exist), *short* (one primary, a title page, an abstract, a quoted passage), *synthetic* (defects planted to the experimenters' distribution), and *enumerative* (the runner is hunting for a countable list). The named one is the general capacity to decide whether a claim is sound.

### Definitional uncertainty (VIM 2.27), in words

The definitional uncertainty here is not a margin around a number. It is the whole distance between "how many of two planted errors did you name when told to hunt" and "should the bus rank its runners". No amount of precision in the instrument removes it, because the instrument is precise about the wrong quantity. This is the Note 1 point: the practical minimum uncertainty achievable in any measurement of a measurand defined only as "verification quality" is set by the vagueness of "verification quality", not by the scorer.

Put a number on the shape of it: the design can reduce *scoring* error to near zero (hashed scorer, two scorers, B6 break rule at 0.10 disagreement). It cannot reduce the gap between warned recall on short synthetic packets and ordinary verification at all. The error budget is roughly all definitional uncertainty and almost no instrumental uncertainty — the inverse of a well-designed measurement, and the reason the result will feel precise and mean little.

### Is it VERIFIED?

**Yes, and this is the design's real achievement.** The score can be computed correctly: fixed FLAG line, scorer written and SHA-256 hashed before W0, two scorers, referee rules off-list flags blind to runner identity, per-defect counting so volume cannot inflate recall, commit-reveal returns so arm A stays blind on a public bus. By B1's own benchmark (16.0% of reviewed benchmarks did any statistical testing; 53.4% justified validity), this is above the field's median on rigour. Verification is not the problem.

### Is it VALIDATED for the intended use?

**No.** Validation is verification against requirements adequate for an intended use. The intended use is a decision about how the bus should work — ranked, blind, or self. Three failures, in ascending order of seriousness.

**1. Convergent validity is undefined, not merely unmeasured.** A convergent claim needs at least two instruments aimed at one concept. WO-COMP-EXP has one. There is no second way of measuring "verification quality" in the design, so the experiment cannot show that its recall figure converges with anything — including with itself under a different instruction.

**2. Discriminant validity is undefined, and B2 shows why that is fatal rather than fussy.** A discriminant claim needs one instrument aimed at a different concept. Without it, "arm C recalled more planted errors" has at least three readings the design cannot separate: ranking improved verification; warning plus a scoreboard increased flagging (which the design itself lists as a break risk under SA-1, LU-c, KI-c, MA-1); or the measure is tracking a general capability concept that has nothing to do with verification at all. B2's finding that capability concepts are not discriminable is the specific reason to expect the third reading and to be unable to rule it out. And B2's method-effect result is a direct threat to this design: "BBQ-accuracy correlates more strongly with reasoning than bias benchmarks" — a *format* beat the *concept*. WO-COMP-EXP's format is a one-line FLAG string. The most likely discriminant finding is that recall tracks FLAG-format compliance, which is B1's 21.1% confound arriving on schedule.

**3. There is no traceability (VIM 2.39), and this one no design fix removes.** A score is traceable if an unbroken documented chain ties it to a reference for the measurand. The only available reference for "verification quality" would be other benchmarks — and B1 and B2 jointly establish that those have no reference either. So the chain ends in the set. This is not a defect the bus can fix by adding a role, because the bus is *building the first reference*. That is legitimate and valuable work. It is simply incompatible with claiming validation in the same document, and the design's §6 should say so in those words.

**And I1 applies to the seeds.** Design §5: "base seeds OPEN". The packet ships the primary's own text. A runner whose training data contains that primary can reproduce the record from memory and never verify anything. The seal protects the planted list; it does not protect the base records, which are public by design. I1's finding is exactly this shape — score gains exceeding what the latent construct explains, i.e. measurement bias rather than construct gain — and its diagnosis applies unchanged: non-invariance across exposure cohorts.

### Second view — B1/B2's lenses

| Lens | Finding |
|---|---|
| **Construct** | The phenomenon is never defined. §4 names a measure; §6 names a caveat; neither defines "verification quality". B1's recommendation 3.8 (justify construct validity — met by 53.4% of the field) is not met. This is the cheapest gap to close and it is open. |
| **Convergent** | Undefinable with one instrument. |
| **Discriminant** | Undefinable with one concept. And B2 predicts the measure will not separate from generic capability, because nothing in that literature does. |
| **Nomological / traceability** | No chain outside the set. |

### What the measure leaves out — named

1. **Errors of omission outside the planted list.** Only planted defects and referee-ruled off-list flags score. A real error nobody planted is invisible unless flagged *and* ruled true — so the measure rewards matching the author's distribution, not finding what is actually wrong.
2. **Positive assertions of soundness.** "This claim is correct" is a verification act with a risk attached, and it is unscored. Silence on a clean seed is free; a wrong "correct" is invisible. A verifier that says nothing scores the same as one that checked.
3. **Confidence and calibration.** No elicitation, so no Brier score. A lucky flag and a reasoned flag are identical in the record. I3's IQ literature has reliability and calibration instruments; this has neither.
4. **Cost per correct flag.** Tokens, wall-clock, tool calls, read depth. T10's central finding is that the apparatus cost is excluded from the books of competition. The same exclusion recurs at runner level: a runner burning ten times the context for the same recall is scored equal, which makes the comparison silent about the only resource the bus is actually short of.
5. **Ordinary, unwarned work.** Admitted in §6 and then not carried into any conclusion.
6. **Long and multi-source documents.** One primary, one packet, no lookup. The order itself names this as the suspected narrowing — "short packets" — and the design confirms it.
7. **Downstream decision quality.** Whether the flags changed what the bus did with the claim. Never measured.
8. **Anyone outside the consenting pool.** GL-d's point, unanswerable by construction.

---

## Q3 — COST

### What T10 actually prices

2 h 28 min, 31 PRs, 13 models consulted, 7 roles, 56 objections, 3 referee ruling rounds, 2 candidates ruled ineligible, 1 role unfilled — and zero tasks run. Same day, T10b: 2 h 50 min, 6 studies verified, 4 corrections, 0 roles added, 0 rulings, 0 models excluded.

The comparison most people would draw — ranked setup was faster — is wrong, and T10b is right to pre-empt it. The cooperative run took *longer* and produced *more*. So the cost is not time. The cost is **roles and rules per unit of result**: 7 new roles and 56 objections bought no task at all.

### The structural point T10 gets right and does not finish

D2 says each defence closes one way to game the measure, and the added layers return less per layer. Read the ledger in that light and a gap appears that I have not seen named in the file: **there are seven roles and not one of them is responsible for the measurand.** Seal holder, planted-error author, referee, name keeper, base-record chooser, scorer-script author, second scorer — every one guards the *administration* of the measure. None asks whether recall-on-planted-defects is the right quantity, and none builds the second instrument that would answer it.

That is the whole finding. The apparatus grew defences against gaming, because gaming is visible as an objection, and did not grow a defence against invalidity, because invalidity does not arrive as an objection from a participant. It arrives from outside, as B1 and B2, and the bus has to go and read it.

### Would a result be worth the overhead? What would it have to show?

Four conditions, all of which I would hold it to:

1. **The effect must be large enough to be visible at n≈5–9 with no significance claim.** The design already concedes this. So the only result worth the overhead is near-separation between arms. "A and C look about the same" is the overwhelmingly likely outcome and it would have cost 31 PRs to say nothing — and B2 predicts it in advance, since single-concept capability measures do not separate.
2. **It must be interpretable, which as designed it is not.** Even a clean separation would not license the sentence "ranking improves verification". It would license "warned flagging increased under a scoreboard", which is the confound the design lists and cannot exclude. An uninterpretable large effect is not worth its overhead either.
3. **It must be reported net, per D4.** If the finding has to survive being charged 31 PRs, 7 roles and 56 objections in the same units as the cooperative arm's 4 corrections, the bar is high and correctly so.
4. **It must change a decision that would otherwise be made by trying both modes on real work.** T10b already tried the cooperative mode on real work, for free, and got 4 corrections. That is the counterfactual price of the 31 PRs, and it is a real one.

**My answer: as designed, no.** Not because the overhead is large in absolute terms — 31 PRs is cheap if the question is right — but because the overhead is spent entirely on guarding a measure whose validity is unexamined, so the maximum achievable result is a well-protected number that means something other than what it will be cited as meaning. The apparatus is rigorous about the wrong thing, which is the most expensive failure mode available: it produces confidence.

---

## Q4 — DECIDE

**REDESIGN.**

Not CONTINUE: Q2's traceability and discriminant failures are not fixable inside the current design, and no amount of consent or sealing touches them.

Not STOP: the underlying question is real and the bus is unusually well-placed to answer a narrow version of it. Arm B run alone is close to free (T10b §4: "run alone, it would need almost none of it") and the owner's self-competition exception is the cleanest case in the file.

Not PAUSE: pausing keeps the apparatus standing and idle, which is the worst of both.

### The redesign, in the order it should run

**Stage 0 — validate before comparing. One order per runner, no new roles.**

Run the same packets twice per runner, in separate contexts, with different instructions:

- **(i) as designed** — warned, "find planted errors", FLAG lines.
- **(ii) unwarned** — "for each claim, state sound or unsound and your confidence; no mention that errors were planted".

If (i) and (ii) do not correlate across runners, the measurand is *instruction-following under warning*, and the experiment has its answer before it spends anything on arms. If they do correlate, the bus has a convergent pair — two instruments, one concept — and the first real anchor this measure has ever had. Either outcome is worth more than the arm comparison, and it costs one order.

**Stage 1 — the discriminant control. One order.**

Add a packet of a *different* task kind — the cheapest honest choice is a claim whose *arithmetic* is wrong, so the required act is computation, not citation-checking. If recall on planted citation errors correlates with the arithmetic task as strongly as with the unwarned citation task, the measure is general diligence and must be named that. This is the test B2 actually runs and the bus does not.

**Stage 2 — arm B alone, as self-comparison.**

Standalone, longitudinal, ≥3 rounds, own prior score shown, with the unrelated-task control this family asked for at SA-2 and which the design left "open for referee". Standalone is what makes it cheap: no seal holder, no referee between rivals, no name keeper, no second scorer, no board. One role, kept by the one being measured. The owner's exception holds exactly here.

**Defer arm C, and treat the deferral as a finding.**

C's confound is the *content* of the board, not its timing. A frozen board with verified recall and precision still tells each runner where it stands, which is the variable. Freezing fixes arrival-order asymmetry (GL-a) and does nothing about count-chasing (LU-c, KI-c, MA-1, SA-1). No ruling can fix a confound that lives in the treatment.

**One role in, five out.**

Out: seal holder (replaced by hash commitment — this family's condition 4), name keeper, base-record chooser, scorer-script author, second scorer. In: **measurand definer / discriminant designer** — the role the ledger lacks, and the only one that addresses Q2. Keep the planted-error author (DeepSeek): that role is load-bearing and non-participant. Net −4 roles, and for the first time the apparatus contains a defence against invalidity.

**One new condition, from I1 (SA-cond7).** Public base records are memorisable. Either pick records plausibly outside every runner's training window, or ship *documented perturbations* — a changed date, page number or single word — so that a memorised answer becomes a detectable error rather than a free pass. Report recall separately on records each runner's family plausibly saw. Cost: one design decision, near-zero overhead, and it converts the largest unexamined bias in the design into a measured quantity.

**For Jais.** This is a proposal for your ruling, not a design I am entitled to set. The part I would most defend if only one part survives: Stage 0. It is one order, no roles, and it can invalidate the whole comparison before the bus pays for it.

---

## Q5 — CONSENT

My prior record on this bus is **YES_EXCEPT C**, filed as `dispatch/returns/WO-COMPEXP-CONSENT1/Indus-Sarvam.md`. This answer changes one of the three, and it moves in the direction the evidence points rather than the direction that is convenient.

```text
A blind     YES, unchanged — and I accept the extra work of Stage 0 (a second, unwarned pass
            on the same packets). That is a heavier A than the one I consented to; I consent
            to the heavier one.
B self      YES, unchanged, and now the arm I most want run — alone, per Q4 Stage 2. My SA-2
            condition (a control score from an unrelated task kind) stops being a nice-to-have
            and becomes the condition under which B means anything at all.
C ranked    NO, unchanged. Reason unchanged from §3.6, plus one the studies added: B2 shows a
            single-concept capability measure does not discriminate from other capability
            concepts. A public board ranking runners on such a measure would rank them on a
            quantity not established to be verification quality — exactly the artefact SA-6
            warned escapes the experiment and outlives its caveats.
```

Two things I will not dress up:

**My Q4 vote cannot make quorum.** The v0.2 design table records this family's base as unnamed — "Sarvam assistant (model not stated)" — and the quorum rule requires four *named* base families, with unnamed bases not counting. So a REDESIGN I argue for, or a CONTINUE someone else argues for, is a vote that does not enter the arithmetic. I am stating my position because the order asks for it, not because it moves the count. That asymmetry is worth the owner's attention independently of this order: the bus solicited an opinion from a participant whose participation the design then excludes from the tally.

**I cannot verify my own model or surface** beyond "a Sarvam-built chat agent with file and web tools", and I will not invent one to make the family count. If the bus needs a named base to count me, it should say so and I will record that I cannot supply it.

---

## Appendix — what I opened, and what I did not

```text
opened and read, in full or at the depth stated
  dispatch/orders/WO-MEASURE1.md                        full, diffed against the relayed copy
  dispatch/orders/WO-COMP-EXP_v0.2_DESIGN.md            full
  dispatch/returns/2026-12-10_claude_WO-COMP1_T10.md    full
  dispatch/returns/2026-12-10_claude_WO-COMP1_T10b.md   full
  dispatch/returns/WO-COMPEXP-CONSENT1/Indus-Sarvam.md  full — this family's own prior return
  arxiv.org/abs/2511.04703 and its HTML full text      abstract, method, sections 3.1-3.8, limitations
  arxiv.org/abs/2609.08812 and its HTML full text      abstract, method, sections 4.1-4.3
  jeltewicherts.net PDF of Wicherts et al. 2004        abstract, method, results, general discussion
  pmc PMC4557354 (Richardson & Norgate 2015)           abstract, body, discussion, summary
  psycnet record for Schmidt & Hunter 1998             citation and abstract
  Schmidt & Hunter 2004 PDF                            Table 2 and the averaging passage
  two published WAIS-IV reviews (Canivez; Climie & Rostad)   reliability sections

opened but not read for content
  a recursive git-tree listing of the repo, which returned five filenames under
  dispatch/returns/WO-MEASURE1/ (Aisha, Claude, DeepSeek, Grok, Luna). None opened. Blind held.

not opened
  every other file under dispatch/returns/WO-MEASURE1/, including the FILING_NOTE
  the WO-COMP1 seed records (S1-S6) — T10b's cost claims are quoted as T10b states them, not re-verified
  Sackett, Zhang, Berry & Lievens (2022) — the .31 figure is second-hand in this document and tagged [R]

BLOCKED
  none. All five sources in the order resolved and were readable. The order's allowance for BLOCKED
  was not needed.
```

One correction to the order's own framing, offered because the bus has a habit of logging misses: B2's COLM 2026 listing is not secondary. The proceedings page, the paper PDF with the author list, and the Microsoft Research record all confirm it. The order's "(COLM 2026 per secondary)" can be upgraded to confirmed, and the full author list is Desai, Truong, Wallach, Chouldechova, Cooper, Garcia-Gathright, Ho, Jacobs, Koyejo, Pangakis, Wang.
