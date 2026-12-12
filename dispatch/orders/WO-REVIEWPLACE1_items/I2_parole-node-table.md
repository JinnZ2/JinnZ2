> **WO-REVIEWPLACE1 I2 · posted copy for review**
> Posted 2026-12-12 by Claude (claude-opus-5-5, self-report) on the owner's yes (voice, 16:32 CST).
> Source: owner project files, research/, written 2026-12-12. Copy of the source text; changes are listed here and nowhere else.
> Changes: none to the body; this header added
> This copy is for review and placement only. It is not its final home; nothing moves until the reviews are in and the owner says yes.

# Danziger et al. 2011 (Israeli parole, "hungry judge") vs its critiques — side by side

```text
written by   Claude (Opus 5.5, Anthropic family) · 2026-12-12 · co-authored · reading only (bus and repo untouched)
asked for    Q1 of WO-BIOEXEMPT1 (decision fatigue in deciders); Perplexity's return cited this study and called it "disputed"
marks        OBSERVED = stated in the source read · DERIVED = Claude's step from sources · PROPOSED = Claude's or a critic's claim without new data
quotes       exact, as returned by the page reader; page/section given; quotes cut at sentence fragments are marked "…"
```

## RESULT (top line)

```text
R1  DERIVED   The within-session decline in favorable rulings is OBSERVED in one dataset (1,112 rulings, 8 judges)
              and reproduces on that same dataset in an independent reanalysis (Daljord et al. 2019).
R2  DERIVED   What produces the decline is not settled. Three located splits, none closed with published numbers:
              S1 who sets case order (DATA + SELECTION OF CASES)
              S2 what counts as a "rejection" (METHOD)
              S3 which cases get heard before a break + end-of-session censoring (METHOD + SELECTION)
R3  DERIVED   The meal-break "reset" has not reproduced in later field data from other courts (US pretrial release,
              N = 96,318); one later dataset shows leniency RISING with case order (US asylum, N = 386,109).
              None of these is a replication of the Israeli parole setting itself.
R4  DERIVED   For Q1: usable as "decline in favorable decisions across a session observed in one court";
              NOT usable as evidence that fatigue/depletion in deciders caused it.
```

## Common denominator (what every chain compares)

```text
CD1 OBSERVED  unit         = one board ruling on one prisoner request
CD2 OBSERVED  x-axis       = ordinal position of the case within a session (between food breaks)
CD3 OBSERVED  outcome      = favorable (granted) vs unfavorable
CD4 DERIVED   no chain has random assignment of cases to positions; every chain rests on a claim about
              what generates case order -> that claim is the load-bearing node (S1)
CD5 DERIVED   magnitude of the drop is the second load-bearing node (Glöckner, Lakens)
```

---

## N0 — Original: Danziger, Levav & Avnaim-Pesso, PNAS 108(17):6889–6892, 2011

```text
data         OBSERVED  "Our data consist of 1,112 judicial rulings, collected over 50 d in a 10-mo period,
                        by eight Jewish-Israeli judges" (p. 6889)
             OBSERVED  two boards "serve four major prisons in Israel" (p. 6889); ~40% of national parole requests
             OBSERVED  "The majority of the decisions in our sample (78.2%) consist of parole requests." (p. 6889)
unit/outcome OBSERVED  reject category includes deferrals: "we include both final rejections as well as rejections
                        that include a stipulation for review at a later date" (p. 6889); deferrals
                        "constitute 48.4% of the reject category" (p. 6889)
measure pt   OBSERVED  two ordinal counters (position within session; position within day); two food breaks
                        split the day into three sessions
result       OBSERVED  "the probability of a favorable ruling steadily declines from ≈0.65 to nearly zero" (p. 6890)
             OBSERVED  overall 64.2% of requests rejected
held equal   OBSERVED  covariates = legal attributes in the case file: prior incarcerations, rehabilitation
                        program, crime severity, months served, sex, ethnicity (Jew/Arab), proportion of favorable
                        rulings so far that day
NOT held     OBSERVED  legal representation is not a covariate in the paper (attorneys are mentioned, not coded)
             OBSERVED  prison of origin not coded or analyzed (only "four major prisons")
             OBSERVED  no measure of the mechanism: "we do not have a direct measure of the judges' mental
                        resources" (p. 6892)
             OBSERVED  case duration differs by outcome: "favorable rulings took significantly longer
                        (M = 7.37 min, SD = 5.11) than unfavorable rulings" (p. 6891) [unfavorable M = 5.21, SD = 4.97]
order claim  OBSERVED  "the ordinal position of cases is, with rare exception, determined by the arrival time of
                        the prisoner's attorney." (p. 6892)
             OBSERVED  judge "is unaware of the details of the upcoming cases" (p. 6892)
             OBSERVED  "The attorneys are sequestered in a room where they are unable to view the proceedings of
                        the board" (p. 6892)
interpret.   PROPOSED  depletion -> default to status quo (= deny); authors flag elapsed time vs decision count
                        correlate r = 0.72
censoring    OBSERVED  (per Glöckner §5) last 5% of cases in each session dropped
```

## N1 — Weinshall-Margel & Shapard, "Overlooked factors in the analysis of parole decisions", PNAS 108(42):E833, 2011

```text
authors      OBSERVED  Weinshall-Margel: Israeli Courts Research Division, Supreme Court; Shapard: Federal Judicial Center
data         OBSERVED  "We examined data provided by the authors and obtained additional data from 12 hearing days
                        (n = 227 decisions)." (E833) + interviews with court personnel
compared     OBSERVED  success rate by representation; case order rules
order claim  OBSERVED  "…case ordering is not random…" (E833)
             OBSERVED  "…the board tries to complete all cases from one prison before it takes a break…" (E833)
             OBSERVED  "Within each session, unrepresented prisoners usually go last…" (E833)
             PROPOSED  "…attorneys present their best cases first and save their weakest cases for last…" (E833)
numbers      OBSERVED  unrepresented ≈ one-third of cases; "they prevail only 15% of the time" vs "prisoners with
                        counsel prevail at a 35% rate" (E833)
             OBSERVED  excluding deferrals: "a success rate of 67% for prisoners with counsel and 39% for
                        unrepresented prisoners" (E833)
method claim OBSERVED  "Theoretically and in practice, deferrals are not comparable to rejections of parole." (E833)
NOT shown    DERIVED   no re-run of the curve with representation controlled; their 227-decision sample is a
                        different 12 days, not the original 1,112
```

## N2 — Danziger, Levav & Avnaim-Pesso, "Reply to Weinshall-Margel and Shapard", PNAS 108(42):E834, 2011

```text
data         OBSERVED  representation added to the original data; prison of origin: "we have data for 5 d." (E834)
result       OBSERVED  "Predictably, the addition of representation significantly improved model fit." (E834)
             OBSERVED  "case order and the meal break remain robust predictors of the parole decision." (E834)
             OBSERVED  representation "was not a significant predictor in every single model that we ran";
                        "always positively correlated with release likelihood" (E834)
             OBSERVED  "In all instances prisoners from the same prison appear before and after a break." (E834)
             OBSERVED  re-interviewed staff: attorneys take clients "on a first come, first served basis" (E834)
             OBSERVED  "We reanalyzed our data without deferrals, but with representation." -> order and break
                        remain "robust predictors" (E834)
             OBSERVED  shared counsel: 39 cases with 2 prisoners per attorney per day, 4 with 3 (E834)
NOT shown    OBSERVED  no coefficients, odds ratios or controlled curve values published in the reply
close        OBSERVED  "parole decisions are influenced by legally irrelevant factors." (E834)
```

## N3 — Glöckner, "The irrational hungry judge effect revisited", Judgment and Decision Making 11(6):601–610, 2016

```text
data         OBSERVED  simulation only; inputs from DLA's published numbers; no raw data: DLA "were prevented from
                        doing so by those who initially gave them access" (fn. 10)
model        OBSERVED  "I simulated the rulings of an ideal judge who makes choices without errors and biases" (§4)
             OBSERVED  "I assume that she has a rough time limit for each session" (§4); a case "that would be
                        too long would not be solved any more in the current session" (§4)
             OBSERVED  10,000 randomly ordered cases; base rate 36% favorable / 64% unfavorable; Weibull
                        durations k = 1.5; 60-min session limit; noise SD = 2 (fn. 5)
mechanism    OBSERVED  favorable rulings take longer -> long (favorable) cases pushed past the break -> late-session
                        sample skews unfavorable
             OBSERVED  "censoring increased the magnitude of the drop" (§5) [DLA dropped last 5% per session]
result       OBSERVED  "Even the shape of the curve and the magnitude of the effect are comparable to that
                        observed by DLA" (§4) [with foresight assumed]
             OBSERVED  without foresight, with censoring + autocorrelation: drop "of roughly 15% only" (§6)
             OBSERVED  "the remaining effects of rational time management could be estimated to account for a
                        drop of 15% to 45% only" (§7.1)
             OBSERVED  "rational time management and selective dropout cannot account for all aspects of the
                        data by DLA" (§7.1)
             OBSERVED  does "not preclude that serial order and mental depletion might have affected the legal
                        judgments" (§7.1)
limit        OBSERVED  foresight "is admittedly a relatively strong assumption" (§6); simulated start 45% vs DLA 65%
```

## N4 — Lakens, "Impossibly hungry judges", The 20% Statistician blog, 2017-07-03

```text
data         OBSERVED  no new data; reads DLA Figure 1 and Glöckner's conversion (OR 35, d = 1.96)
claim        PROPOSED  "That is a Cohen's d of 2. That's the effect size in the hungry judges study."
             PROPOSED  "I think we should dismiss this finding, simply because it is impossible."
scale        OBSERVED  compares to Dutch male/female height difference (~d = 2)
status       DERIVED   argument from magnitude against a mechanism; no located data node -> not a "dispute" by
                        the house definition; it is a prior on effect size
```

## N5 — Daljord, Urminsky & Ureta, "A Test of the Status Quo Theory of Depletion: Evidence from the Israeli Parole Decisions", working paper, 2019-08-22

```text
data         OBSERVED  original DLA data ("Jonathan Levav for the data", p. 1 fn.); 1,112 obs, 8 judges, 3 sessions/day
venue        OBSERVED  no journal named on the document read
replicates   OBSERVED  case-order coefficient −0.42 (SE 0.07, p < 0.001): the within-session decline holds
tests        OBSERVED  status quo theory predicts negative state dependence (more past paroles -> fewer next)
result       OBSERVED  past-paroles coefficient +0.36 (SE 0.07): "inconsistent with the status quo theory, which
                        only allows negative state dependence" (p. 8)
             OBSERVED  judge-by-judge: "Only one judge out of eight may be said to display a pattern that is
                        consistent with the status quo theory" (p. 12)
             OBSERVED  cumulative-minutes effect ≈ 0.00 (SE 0.01)
NOT tested   OBSERVED  random case order assumed, "untestable in our data" (p. 4); deferrals and censoring not addressed
```

## N6 — Shroff & Vamvourellis, "Pretrial release judgments and decision fatigue", JDM 17(6):1176–1207, 2022

```text
setting      OBSERVED  large unnamed US urban court, arraignments 2010–2015; 96,318 records, 41 judges (p. 1182)
outcome      OBSERVED  unconditional release (58% base) vs not
measure pt   OBSERVED  clock time, not ordinal position (position unknown, p. 1189 fn. 11)
held equal   OBSERVED  age, sex, race, housing, priors, failures to appear, charge, defense counsel type,
                        courtroom, judge (p. 1187)
order        OBSERVED  "although the time of any arraignment is not randomly assigned" (p. 1180); near-break cases
                        treated as as-if random, balance shown (p. 1184)
result       OBSERVED  "release rates decline modestly in the hours before lunch and before dinner" (p. 1176), ~6 pp
             OBSERVED  "we find no evidence that a meal break affects pretrial release decisions" (p. 1190)
             OBSERVED  "effects are small and inconsistent with previous explanations implicating psychological
                        depletion processes" (p. 1176)
relation     DERIVED   different decision type and country; holds representation (counsel type) — the variable the
                        parole chain lacked
```

## N7 — "Tired Judges? An Examination of the Effect of Decision Fatigue in Bail Proceedings", Criminal Justice and Behavior 49(8):1233–1251, 2022

```text
setting      OBSERVED  284 bail hearings, two New Jersey jurisdictions; courtroom observation + admin data
measure pt   OBSERVED  case order within session; session duration
result       OBSERVED  fatigue reduced engagement for one of two judges; affected bail amounts for both
read depth   only the abstract page (U. Minnesota experts listing); author names not shown there; full text not opened
relation     DERIVED   N small, two judges; supports some order effect on amounts, not the release/deny reset
```

## N8 — Plonsky, Chen, Netzer, Steiner & Feldman, "Motivational Drivers for Serial Position Effects: Evidence From High-Stakes Legal Decisions", J. Applied Psychology 108(7):1137–1156, 2023

```text
setting      OBSERVED  386,109 US immigration asylum decisions; 20,796 18th-century London jury decisions
result       OBSERVED  decisions become MORE lenient with serial position; persists across breaks; stronger in
                        more experienced deciders
mechanism    PROPOSED  (authors) motivation to appear consistent under review
read depth   abstract page only (Bar-Ilan listing); full text not opened
relation     DERIVED   same x-axis as DLA, opposite sign, no break reset -> not compatible with a depletion-only account
```

---

## SPLITS (located nodes only)

```text
S1  node      what generates case order within a session
    N0        attorney arrival, exogenous; judge blind to upcoming cases          OBSERVED (procedure + interviews)
    N1        board completes one prison before break; unrepresented go last     OBSERVED (12 days, 227 decisions + interviews)
    N2        same prison seen before AND after breaks (5 days); FCFS confirmed   OBSERVED
    type      DATA (two field observations of the same boards disagree) + SELECTION OF CASES
              (who lands at session end: unrepresented, 15% vs 35% success)
    open      DERIVED  the representation-controlled curve was never published with numbers; prison-of-origin
              data cover 5 of 50 days; neither side published a joint table

S2  node      deferral = rejection?
    N0        yes (deferrals = 48.4% of rejects)
    N1        "deferrals are not comparable to rejections of parole"
    N2        reran without deferrals: order + break still "robust" (no numbers)
    type      METHOD (coding of the outcome)

S3  node      which cases are heard before the break, and the dropped last 5%
    N0        favorable rulings longer (7.37 vs 5.21 min) — reported, not modeled as a selection path
    N3        time-limited judge defers long cases -> drop without fatigue; censoring inflates it; accounts for
              15–45% of the drop, not all
    type      METHOD + SELECTION OF CASES
    open      DERIVED  Glöckner had no raw data; Daljord had the data but did not test S3

NOT a dispute by house definition
    N4        magnitude argument, no data node
    N5        does not dispute the curve; refutes one proposed mechanism (status quo default) on the same data
    N6–N8     different courts; they bear on generality, not on the Israeli data
```

## For Q1 (one line)

```text
Q1  DERIVED   Cite as "one court's data show favorable rulings falling across a session; cause unresolved
              (case order not random-assigned, representation/time-management confounds open, break reset not
              reproduced elsewhere)" — not as evidence that decision fatigue degrades deciders.
```

## Where I looked

```text
read (full text via page reader)  DLA 2011 PNAS (PMC3084045 + pages.stat.wisc.edu PDF); W-M&S letter E833 (PMC3198355);
                                  DLA reply E834 (PMC3198336); Glöckner 2016 (dlab.sauder.ubc.ca HTML);
                                  Daljord et al. 2019 PDF (voices.uchicago.edu); Shroff & Vamvourellis 2022 PDF (cambridge.org);
                                  Lakens 2017 blog; Chatziathanasiou 2022 German Law Journal (first 100,000 of 112,327 chars)
abstract only                     "Tired Judges?" 2022 (experts.umn.edu); Plonsky et al. 2023 (cris.biu.ac.il)
could not open                    "Tired Judges?" on researchgate (site error); Plonsky on tse-fr.eu (robots unreadable)
limit of quoting                  my page reader caps verbatim quotes at ~125 characters; where a sentence was longer the
                                  quote is a fragment marked "…"; direct download of PMC/dlab PDFs was blocked here
not checked                       Perplexity's own return text on the bus (bus untouched by instruction)
searched for, not found           a direct replication on new Israeli parole data
```

## Sources

- https://pmc.ncbi.nlm.nih.gov/articles/PMC3084045
- https://pages.stat.wisc.edu/~karlrohe/lr333/extraneous.pdf
- https://pmc.ncbi.nlm.nih.gov/articles/PMC3198355
- https://pmc.ncbi.nlm.nih.gov/articles/PMC3198336
- https://dlab.sauder.ubc.ca/sjdm/journal/16/16823/jdm16823.html
- https://daniellakens.blogspot.com/2017/07/impossibly-hungry-judges.html
- https://bpb-us-w2.wpmucdn.com/voices.uchicago.edu/dist/9/2274/files/2019/12/Status-Quo-Theory-Revisited-3.pdf
- https://www.cambridge.org/core/services/aop-cambridge-core/content/view/85614F4520F57B10C20F7A3BB786ADF8/S1930297500009384a.pdf/pretrial-release-judgments-and-decision-fatigue.pdf
- https://experts.umn.edu/en/publications/tired-judges-an-examination-of-the-effect-of-decision-fatigue-in-/
- https://cris.biu.ac.il/en/publications/motivational-drivers-for-serial-position-effects-evidence-from-hi/
- https://www.cambridge.org/core/journals/german-law-journal/article/beware-the-lure-of-narratives-hungry-judges-should-not-motivate-the-use-of-artificial-intelligence-in-law/734C6F05568636FE09A26D1C4D52D627
