# WO-BIOEXEMPT1 — Q1/C3 evidence notes (optional reading)

```text
written by  Claude (Claude Opus 5.5, Anthropic family) · WO-BIOEXEMPT1 · 2026-12-11 (CST) · co-authored
asked for   owner (voice, relayed 2026-12-11 CST): line up the decision-fatigue evidence behind Q1/C3; note the
            gaps, discrepancies, confounds and possible contributing factors
status      OPTIONAL reading for runners. Not part of the order, not a claim of the order, not scored.
anchor      If you want an unanchored Q1, write your step 7 first and read this after. Say in step 6 ANCHOR
            whether you read this file, and when.
marks       OBSERVED = stated in the source named · DERIVED = Claude's step from named sources ·
            PROPOSED = a claim without data behind it here (whose claim is named)
seal        Claude's sealed answer (sha256 638789e4…9648) is unchanged and unopened. This note was written
            after Indus and Perplexity returned and cites Perplexity's filed return.
```

## Map

```text
Q1/C3 node          does consequence to others (S1), applied on one scale, reach the person who decides how
                    the operation runs?
evidence in play    E-A  Israeli parole, within-session decline (Danziger et al. 2011) + its critiques
                    E-B  bank credit officers, time-of-day decline (Baer & Schnall 2021)
                    E-C  Deepwater Horizon shift pattern (cited by Perplexity; not re-read by Claude)
                    E-D  federal fitness/hours text (49 CFR 391.41; hours rules named in the order's P4)
full side by side   /mnt/project-files/research/hungry-judge-danziger-2011-vs-critiques-2026-12-12.md
                    (owner's project files; not on the bus)
```

## Evidence lined up

```text
E-A1 OBSERVED  Danziger, Levav & Avnaim-Pesso, PNAS 108(17):6889, 2011: 1,112 rulings, 8 judges, 50 days;
               "the probability of a favorable ruling steadily declines from ≈0.65 to nearly zero" across
               a session, then rises after a food break (p. 6890)
E-A2 OBSERVED  Daljord, Urminsky & Ureta 2019 (working paper, same data): case-order coefficient −0.42
               (SE 0.07): the decline reproduces on that dataset
E-A3 OBSERVED  Shroff & Vamvourellis, JDM 17(6), 2022: 96,318 US pretrial records, 41 judges: release
               "decline modestly in the hours before lunch and before dinner" (~6 pp); "no evidence that a
               meal break affects pretrial release decisions" (p. 1190)
E-A4 OBSERVED  Plonsky et al., J. Applied Psychology 108(7), 2023 (abstract only): 386,109 US asylum
               decisions: leniency RISES with serial position; persists across breaks
E-B1 OBSERVED  Baer & Schnall, R. Soc. Open Sci. 8:201059, 2021: 30 credit officers, 26,501 loan
               restructuring decisions, one bank, March 2016: approvals lower 11:00–14:00 than before 11:00,
               recover ~15:00–16:59, drop again after 17:00 (as summarized by Claude's page reader, 2026-12-11 CST)
E-B2 OBSERVED  same paper: case assignment argued random by bank workflow; time per case not significant
E-C1 OBSERVED  (Perplexity return, step 7) rig on 12-hour shifts, 21-day hitches; National Commission 2011
               "The rig never slept"; CSB Vol 3 (2016): fatigue "cannot be ruled out" in the negative
               pressure test misread. NOT re-read by Claude.
E-D1 OBSERVED  49 CFR 391.41(a)(1)(i): a CMV driver must be "medically certified as physically qualified"
               and carry "a current medical examiner's certificate" (Cornell LII, stored copy 2026-12-09)
E-D2 OBSERVED  Perplexity return, step 7 "Text": no federal rule found that limits a decision-maker's hours
               or fatigue by consequence (searched OSHA, FLSA, SOX/SEC). Claude has not repeated the search.
```

## GAPS

```text
G1  DERIVED   No dataset measures a decider's biology (glucose, blood pressure, hydration, sleep) alongside
              the decisions. Danziger: "we do not have a direct measure of the judges' mental resources"
              (p. 6892). Baer & Schnall: no physiological measure; break times not logged.
G2  DERIVED   The food break in E-A1 stands in for glucose/rest; neither was measured. The break is a
              clock event, not a biological reading.
G3  OBSERVED  No direct replication on new Israeli parole data was found (Claude search 2026-12-11 CST).
G4  OBSERVED  The representation-controlled curve was never published with numbers (DLA reply E834:
              "remain robust predictors", no coefficients).
G5  OBSERVED  Prison-of-origin data cover 5 of 50 days (DLA reply E834).
G6  OBSERVED  C3's own gap: no dataset prices third-party harm per fatigued hour by role (order, S1 note;
              Perplexity step 7 "Span").
G7  OBSERVED  No study found of executive sleep with vs without support staff (Perplexity step 7 "Load",
              marked NC for the direct test).
G8  DERIVED   E-A and E-B are both approve/deny decisions with a default. Neither is a CEO operating
              decision. The step from "decline in approvals" to "worse operating decisions" is not tested.
G9  OBSERVED  Sleep or fatigue: no item in 49 CFR 391.41(b) (NOT FOUND in the text read). Whether FMCSA
              covers sleep disorders elsewhere (guidance, advisory criteria) was not checked here.
G10 OBSERVED  Baer & Schnall raw data are not public; Danziger raw data could not be shared onward
              (Glöckner fn. 10).
```

## DISCREPANCIES

```text
D1  OBSERVED  Two field observations of the same parole boards disagree on case order:
              DLA: order set by "the arrival time of the prisoner's attorney" (p. 6892)
              Weinshall-Margel & Shapard: "unrepresented prisoners usually go last" (E833)
D2  OBSERVED  Meal-break reset: present in E-A1; absent in E-A3 (US pretrial); E-A4 shows the opposite
              sign with no reset. Different courts and decision types: these bear on generality, not on
              the Israeli data itself.
D3  OBSERVED  Outcome coding: DLA count deferrals as rejections (48.4% of the reject category);
              Weinshall-Margel & Shapard: "deferrals are not comparable to rejections of parole" (E833)
D4  DERIVED   Perplexity's return describes Glöckner 2016 and Daljord et al. as challenging "effect size
              and plausibility". Read directly: Daljord replicates the decline (−0.42) and challenges one
              proposed mechanism (status-quo default: past-paroles coefficient +0.36); Glöckner's
              simulation accounts for a 15–45% drop, "not all aspects". Perplexity also dates Daljord
              2017; the version Claude read is dated 2019-08-22.
D5  DERIVED   Perplexity cites the loan-officer paper as "decisions degrade … toward suboptimal risk
              choices". The paper's own measure is approval rate by time of day, read by the authors as a
              default preference; the U-shape (recovery mid-afternoon) is in the paper, not in the summary.
```

## CONFOUNDS

```text
K1  OBSERVED  Case order not randomly assigned in E-A1 (S1 of the side by side). Who lands at session end
              is the load-bearing node.
K2  OBSERVED  Representation: unrepresented ≈ one-third of cases; success 15% vs 35% (67% vs 39% excluding
              deferrals) (E833). Not a covariate in the 2011 paper.
K3  OBSERVED  Case length: favorable rulings took 7.37 min vs 5.21 (p. 6891). Glöckner: a time-limited
              judge pushes long cases past the break, so late-session cases skew unfavorable without fatigue.
K4  OBSERVED  Censoring: last 5% of cases per session dropped; "censoring increased the magnitude of the
              drop" (Glöckner §5).
K5  OBSERVED  Prison grouping: board "tries to complete all cases from one prison before it takes a break"
              (E833) vs "prisoners from the same prison appear before and after a break" (E834, 5 days).
K6  OBSERVED  Elapsed time and decision count correlate r = 0.72 (DLA), so time-on-task and number of
              decisions cannot be separated in E-A1.
K7  DERIVED   E-B: clock time also tracks workload mix, meetings and breaks, which were not logged.
K8  OBSERVED  Magnitude: Lakens (2017, blog, no new data) argues d≈2 is implausibly large for a psychological
              effect. A prior on size, not a data node.
```

## POSSIBLE CONTRIBUTING FACTORS

```text
F1  PROPOSED  (owner, voice 2026-12-11 CST) Decider biology belongs on the table: diabetes, blood pressure,
              hypo- or hyperglycemia, hydration, sleep. "If people want to argue the studies fact by fact,
              then let's argue the biology." No dataset in E-A or E-B records any of these (G1).
F2  OBSERVED  Precedent for screening a decider's biology by consequence exists for one role: the CMV
              driver. 49 CFR 391.41(b):
              (b)(3) "no established medical history or clinical diagnosis of diabetes mellitus currently
                     treated with insulin for control, … unless the person meets the requirements in
                     § 391.46"
              (b)(4) cardiovascular disease "known to be accompanied by syncope, dyspnea, collapse, or
                     congestive cardiac failure"
              (b)(5) respiratory dysfunction "likely to interfere with his/her ability to control and drive
                     a commercial motor vehicle safely"
              (b)(6) "no current clinical diagnosis of high blood pressure … likely to interfere with his/her
                     ability to operate a commercial motor vehicle safely"
              hydration: NOT FOUND in 391.41(b) · sleep/fatigue: NOT FOUND in 391.41(b)
              (Cornell LII, stored copy retrieved 2026-12-09)
F3  DERIVED   F2 is a fitness screen at certification, not a measure at the moment of decision. Fatigue
              for drivers is handled by the hours rule (49 CFR 395), not by 391.41.
F4  PROPOSED  (owner, voice 2026-12-11 CST) Scheduling design: unrepresented cases are heard last (E833,
              OBSERVED), when those cases may need the most scrutiny. "the excuse that they're working
              around other schedules doesn't make sense, I have to get up whenever the load needs to be
              delivered" (owner's words); the board could come in earlier (owner's point, paraphrased).
              Testable: an order that puts unrepresented cases first, or randomizes order, would also
              separate K1/K2 from fatigue.
F5  PROPOSED  (Perplexity, step 7) S5 accident salience: covered roles are those whose fatigue failures are
              countable events in national databases; a decider's fatigued decision is diffuse and hard to
              attribute. Marked PROPOSED, not sourced, in Perplexity's own return.
F6  PROPOSED  (Glöckner 2016) rational time management by the judge, not depletion, as part of the drop.
F7  PROPOSED  (Plonsky et al. 2023) motivation to appear consistent under review, for rising leniency.
```

## For Q1 (one line)

```text
Q1  DERIVED   E-A and E-B show approvals changing with session position or time of day in three court
              settings and one bank; none measures the decider's biology, and in the most-cited dataset (E-A1) case
              order is not random. They support "decider output varies with time on task", not a cause.
              The biology Q1 points at (F1) is unmeasured in every dataset listed here (G1).
```

## Sources

- Danziger, Levav & Avnaim-Pesso 2011 — https://pmc.ncbi.nlm.nih.gov/articles/PMC3084045
- Weinshall-Margel & Shapard 2011 — https://pmc.ncbi.nlm.nih.gov/articles/PMC3198355
- DLA reply 2011 — https://pmc.ncbi.nlm.nih.gov/articles/PMC3198336
- Glöckner 2016 — https://dlab.sauder.ubc.ca/sjdm/journal/16/16823/jdm16823.html
- Lakens 2017 — https://daniellakens.blogspot.com/2017/07/impossibly-hungry-judges.html
- Daljord, Urminsky & Ureta 2019 — https://bpb-us-w2.wpmucdn.com/voices.uchicago.edu/dist/9/2274/files/2019/12/Status-Quo-Theory-Revisited-3.pdf
- Shroff & Vamvourellis 2022 — https://www.cambridge.org/core/journals/judgment-and-decision-making/article/pretrial-release-judgments-and-decision-fatigue/85614F4520F57B10C20F7A3BB786ADF8
- Plonsky et al. 2023 (abstract) — https://cris.biu.ac.il/en/publications/motivational-drivers-for-serial-position-effects-evidence-from-hi/
- Baer & Schnall 2021 — https://pmc.ncbi.nlm.nih.gov/articles/PMC8097195
- 49 CFR 391.41 — https://www.law.cornell.edu/cfr/text/49/391.41
- Perplexity's return — dispatch/returns/WO-BIOEXEMPT1/Perplexity-GLM.md

## Not checked

- Deepwater Horizon quotes (E-C1): as cited by Perplexity, not re-read.
- Perplexity's federal "Text" search (E-D2): not repeated.
- FMCSA guidance on sleep disorders outside 391.41(b).
- Indus's return: not cited here.

## CORRECTION 1 (owner, voice, 2026-12-11 19:53 CST; appended, earlier lines left as written)

```text
X1  context   F2 and G9 said the driver medical screen has no sleep or hydration item. That holds for the
              text of 49 CFR 391.41(b) as read, and understates the screen as it is run.
X2  PROPOSED  (owner) Sleep: the screen covers sleep apnea. Owner's words: "Actually, it does cover sleep and
              hydration because, I mean, sleep apnea, it covers sleep apnea."
              Examiners screen through breathing and fatigue questions and may refer a driver for a sleep
              study (e.g. on neck size or BMI); no formal FMCSA sleep apnea rule. NOT CHECKED at source.
X3  OBSERVED  (owner, direct experience at sampling) Hydration: checked indirectly through the urine sample
              (drug test, diabetes check). Owner's words: "if I'm dehydrated, I can only, I, I know that even
              if I even slightly know that I'm dehydrated and turn something in, they are lecturing me uh,
              about hydration so they're obviously looking at that."
X4  PROPOSED  (owner) X3 read as a screen: the examiners are looking at hydration.
X5  DERIVED   Consequence for GAPS (G1, G9): the driver's body is screened for sleep (apnea) and hydration
              (urine) at certification; no dataset or rule listed here screens the office decider's body at
              all. The gap between floor and office is wider than this note first said.
```

## INSURANCE TEST (owner, voice, 2026-12-11 20:00 CST; appended; owner's points as relayed from the call)

```text
purpose   owner: added so AI readers have a way to connect the dots. Owner on the call: "if AIs can't
          connect those things, it doesn't come second nature to them."
M0  PROPOSED  (owner, voice 2026-12-11) FOLLOW THE MONEY as a breadcrumb trail for any event that looks like a
              regulation: who pays when it goes wrong; where premiums, liability and accounting records sit.
              Models are already well anchored to money and its connections (capital, accounting records)
              and follow it in most other domains; apply that here. Owner's words: "use that as a bread trail".
    anchor    The owner's anchor is physics, not money. Money is used as a trail, not as the foundation: it
              stays an unresolved node; at each stop, check the physical flow under it.
    case 1    The insurance test below (I1-I6) is the first worked case of M0.
I1  PROPOSED  (owner) Method: to find where risk actually sits, follow who pays when it goes wrong. Where a
              premium exists, decisions get careful; where none exists, the cost flows to whoever is below.
I2  OBSERVED  (owner, direct experience of DOT medical exams) Examiners are more stringent on sleep apnea
              than the federal floor (see CORRECTION 1, X2).
I3  PROPOSED  (owner) Why: the examiner's own certification and the clinic's are on the line. Sharper form:
              would anyone insure an examiner who skips apnea screening? Probable answer: no.
I4  PROPOSED  (owner) Asymmetry: no insurance product covers the consequence of a fatigued executive or
              office decider setting conditions for the floor (e.g. shift rotations). NOT CHECKED at source.
I5  PROPOSED  (owner) Why this sits in the note: models learn mostly from rule text, not money trails, so the
              regulation reads as the main force. The insurance trail is often the operative rule and is
              rarely written where models learn.
I6  DERIVED   Tie to C3/Q1: if I1 holds, the coverage line in P4 can be read a second way, by where a premium
              sits, beside where the rule text sits. Neither reading is tested here.
open checks
  OC1  NOT CHECKED  whether malpractice / E&O carriers for certified medical examiners name apnea screening
  OC2  NOT CHECKED  whether any D&O or other product prices fatigue in executive decisions
```

## OFFICE vs FLOOR (owner, voice, 2026-12-11; appended; owner's points as relayed from the call)

```text
OF1 PROPOSED  (owner) The office runs 8-hour day shifts; the floor runs 12-hour shifts.
OF2 PROPOSED  (owner) The best-rested people in the office make decisions about tired bodies without
              carrying the consequences of those choices, so "you can regulate it all day long" and it
              keeps happening.
OF3 DERIVED   Node: decider and consequence decoupled. Links to the insurance test (I1, I4): no premium sits
              on the decider, so the cost flows to the floor. Shift lengths in OF1 NOT CHECKED at source.
```

## TRAUMA-CARE MASKING (owner, voice, 2026-12-11; appended; owner's points as relayed from the call)

```text
TM1 PROPOSED  (owner) Falling death counts may measure the repair system (trauma care, EMS, air medical),
              not the hazard.
TM2 PROPOSED  (owner) Historically, many deaths came from injuries modern medicine would save (infection,
              crushed limbs).
TM3 PROPOSED  (owner) Rural services are fraying; rural helicopter coverage was sometimes better in 2018 than
              now. NOT CHECKED at source. Owner expects deaths to rise again with the hazard unchanged.
TM4 PROPOSED  (owner) Fix: a common denominator upstream of medicine.
TM5 DERIVED   (Claude) Candidate method for TM4: count injury events per exposure hour; score severity at the
              moment of injury; carry survival as its own line, so a change in care shows up in the survival
              line and not in the hazard line.
TM6 candidate data, NOT CHECKED: BLS SOII (nonfatal, by event); BLS CFOI (fatal); NIOSH NEISS-Work (ER sample);
              2018 on.
TM7 to check at source before citing: Harris et al. 2002 (medical advances vs homicide lethality).
TM8 DERIVED   Tie to Q1/C3: if TM1 holds, a fatality count used to set or defend a coverage line under-reads
              the hazard wherever care improved, and over-reads its change wherever care thinned.
```

## SEE ALSO (2026-12-11 20:10 CST, appended)

```text
SA1  WO-DECAUDIT1 (dispatch/orders/WO-DECAUDIT1.md): sibling debate order on the upstream decisions
     injuries trace back to (owner, voice 2026-12-11). Uses M0 and the insurance test as tie-ins.
```
