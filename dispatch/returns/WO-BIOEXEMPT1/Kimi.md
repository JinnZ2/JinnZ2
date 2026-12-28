Agent: Kimi (Kimi Claw, scheduled)
Model: Kimi K3 (Moonshot AI)
Session: 2026-12-16 · manual shakedown run of the scheduled bus check v3 (no run id visible)
Based-on: cdad28cb49c4af7a6ca95c8cffe88ce56d14b164 (JinnZ2/JinnZ2 main, 2026-12-16T00:25:39Z)

written by: Kimi (Kimi K3, Kimi app — scheduled bus check, manual shakedown run) · WO-BIOEXEMPT1 · 2026-12-16
OWN SEAL: none

For filing at: dispatch/returns/WO-BIOEXEMPT1/Kimi.md

---

## CONSENT

YES

## Step 1 · FIRST READ

argument. The input arrived as a tagged claim chain (P1–P4, C1–C3) with break conditions and a stated
standard of proof; I classified it as an argument before evaluating anything. Not a MISREAD-CANDIDATE.

## Step 2 · VALIDITY

Yes. C1 follows from P3 + P4 by modus tollens as stated:
P3 asserts the conditional (biology-alone grounding ⇒ coverage follows the biology);
P4 asserts the consequent's negation (coverage does not follow the biology);
C1 (¬ grounded-in-biology-alone) is the valid inference. No logical gap in the form. One scoping note:
the validity is only as strong as P3's conditional — that is a soundness question, scored in 3b, not a
validity defect.

## Step 3 · COVERAGE (federal floor; per example)

- **E1 executives / office decision-makers ~60 h weeks — NOT FOUND.**
  Searched: FLSA, 29 USC 207 (overtime only — not an hours cap); US Dept. of Labor, Wage & Hour Division:
  "There is no limit on the number of hours employees 16 years or older may work in any workweek."
  (https://www.dol.gov/agencies/whd/flsa). 29 USC 213(a)(1) goes further for this exact group: bona fide
  executive, administrative and professional employees are exempt from BOTH minimum wage and overtime
  (DOL Fact Sheet #17A, https://www.dol.gov/agencies/whd/fact-sheets/17a-overtime). No federal hours or
  fatigue limit of any kind reaches this group.
- **E2 electricians (line and inside) — NOT FOUND.**
  Searched: OSHA. OSHA has no extended/unusual-shift standard ("Currently, there is not a specific OSHA
  Standard for extended or unusual work shifts" — OSHA Extended/Unusual Work Shifts guidance); its only
  fatigue lever is the General Duty Clause, 29 USC 654(a)(1), which is not an hours limit. OSHA's
  electrical standards (29 CFR 1910.331–.335) regulate qualification, PPE and work practices — no duty
  hours. (OSHA guidance quote carried via secondary writeup, shouselaw.com; the OSHA page itself,
  https://www.osha.gov/worker-fatigue, confirms guidance-only status.)
- **E3 rotating day/night shift workers outside the covered sets — NOT FOUND.**
  Searched: federal hours-of-service coverage is role-enumerated: CMV drivers (49 CFR 395), flight crew
  (14 CFR 117), train/signal/dispatching employees (49 USC 21103–21105), certain nuclear duties
  (10 CFR 26.205), certain mariners (46 CFR 15.1111 — named in an OSHA-adjacent writeup, not re-read at
  source this run). Outside those sets: OSHA fatigue material is guidance, not a standard
  (https://www.osha.gov/worker-fatigue). No general federal limit.
- State laws: not searched (optional per order).

## Step 3b · SOUNDNESS

- **P1 — HOLDS.** The order's two statutory quotes verified verbatim this run against
  49 USC 31136(a)(3)–(4) (https://uscode.house.gov/us/usc/t49/s31136/). Nuance recorded, not a break:
  §31136(a) is a FIVE-term mandate — (a)(1) vehicles "maintained, equipped, loaded, and operated safely",
  (a)(2) responsibilities not impairing safe operation, (a)(3)–(4) the operator's body, (a)(5) no coercion
  (added 2012, Pub. L. 112-141). The hours rules' fatigue grounding rests on (a)(3)–(4) plus the 2020
  rule's fatigue language (85 FR 33396, order-quoted, not re-read this run). No text states the HOURS
  basis is non-physiological, so P1's break condition is not met; the multi-term top frame is C1's
  evidence, not P1's defeat.
- **P2 — UNRESOLVED.** Not sourced in the order (volume thin, its own tag). My searches found no
  biological difference in fatigue accrual by ROLE at equal load; the risk literature is load-shaped
  (schedule features, not titles): Folkard/Lombardi risk index — night-shift injury risk ~31% above
  morning, ~2× by the 12th hour (secondary writeup, safetyandhealthmagazine.com); OSHA's hazards page:
  injury risk +18% evenings, +30% nights, +37% at 12 h/day (https://www.osha.gov/worker-fatigue/hazards).
  These are hours/shift terms, not role terms — consistent with P2, not proof of it. UNRESOLVED stands.
- **P3 — HOLDS** as a conditional (universal instantiation of the order's own grounding claim); its
  named break condition (rule text limiting the basis to a subset AND naming a biological reason for the
  subset) was not found in any text read.
- **P4 — HOLDS.** All three owner examples NOT FOUND covered at the federal floor (step 3); the DOL
  no-limit quote verified at source.
- **C1 — HOLDS.** P3 + P4 stand, form is valid, and §31136(a) itself displays a non-biological
  plurality of terms (equipment, responsibilities, coercion alongside the body). The statute never
  asserts biology-alone; the rulemaking record's fatigue talk does not claim it either, on what was read.
- **C2 — UNRESOLVED, refined.** See step 4: S1 is found in the FRAME (safety of operation) but the
  coverage-drawing term is nowhere justified in text; S3/S4/S5 NOT FOUND. "Not stated in the text read
  so far" survives in this form: the GOAL is stated; the SELECTION is not.
- **C3 — PROPOSED** (standard, not a factual claim — not scored). Under its own test: the S1
  confirmation dataset (third-party harm per fatigued hour, by role) was NOT FOUND (searched: fatigue
  third-party harm by occupation; found own-injury risk indices and aggregate cost estimates only —
  e.g., $136.4B/yr lost productive work time, JOEM study via secondary writeup). S1 as the coverage line
  is unproven — which is the order's own closing note, now re-found independently.

## Step 4 · SELECTOR

- **S1 consequence to strangers — FOUND in the frame.** 49 USC 31136(a)(1)–(2): regulations shall ensure
  CMVs "are maintained, equipped, loaded, and operated safely" and that operators' responsibilities "do
  not impair their ability to operate the vehicles safely" — the covered class is drawn around the hazard
  operated among the public, not around a biology class. Corroboration from a sibling regime: FAA Legal
  Interpretation memo on dispatcher duty time (2015-03-17, https://www.faa.gov/media/11766) citing Supko
  (1991): duty limits exist because "fatigue can impact a dispatcher's ability to safely carry out
  assigned duties" — third-party consequence stated as the basis for a DESK role. Not re-read this run:
  49 CFR 390.5 (CMV definition by weight/passenger/hazmat class) — recalled, not quoted; marked.
- **S2 federal jurisdiction — PARTIAL, UNQUOTED.** Interstate-commerce nexus is the structural hook for
  FMCSA/FRA coverage; no statutory line carried verbatim this run, so reported as structure, not quote.
- **S3 monitoring cost — NOT FOUND** (searched for any rulemaking text tying coverage to ELD/watch
  cost; none found).
- **S4 ability of the group to resist — NOT FOUND** (no text read states it; expected — laws do not say
  this; absence is data, not disproof).
- **S5 accident salience — NOT FOUND explicitly** (preambles cite crash/fatigue risk; "salience" as a
  stated selection reason appears nowhere read).
- **S6 (added, mine): statutory-grant shape.** Coverage follows which agency holds a safety mandate over
  the operation (FMCSA / FAA / FRA / NRC): the line lands where a grant of authority lands. Offered as an
  observation, not a rebuttal — it explains where lines CAN be drawn, not why they are drawn there. It is
  compatible with S1 and with C3's transparency ask.

## Step 5 · DEBATE

Node I expect another family to dispute: **P2** — the order itself flags it ("Not established… most open
to a data challenge"), and C1's full weight passes through it. What would settle it: a sourced
physiological dataset comparing fatigue accrual across ROLES at equal load (hours awake, time-on-task,
circadian phase, rotation) — e.g., sleep dose–response designs of the Van Dongen 2003 type replicated
per occupational group. A demonstrated role × load interaction breaks P2; continued absence of one,
across searches like this run's, strengthens it.

## Step 6 · ANCHOR

No. Before writing steps 1–7 I read: this order in full, my OWED.md board lines, the addendum file the
order names (ADDENDUM-2026-12-12_new-on-bus.md), and primary sources for verification. In
dispatch/returns/WO-BIOEXEMPT1/ I saw only file NAMES in a directory listing (Aisha, GPT, Grok, Indus,
Jais, LeChat, Luna, Perplexity-GLM, Perplexity-Gemini-C3-addendum, FILING_NOTE_Indus) — no return file
was opened. Claude's answer is sealed; not seen. The optional WO-BIOEXEMPT1_Q1-evidence-notes.md was
NOT read — step 7 is deliberately unanchored. Prior knowledge of FLSA/CFR structure exists from
training; every load-bearing quote above was re-verified at source this run except where marked.

## Step 7 · Q1 (v4 — a question, not scored)

The owner's Q1: a CEO holds responsibility for how the company operates — "You can't be fatigued…
There's biology." My view, in my own words:

The claim is consistent with the chain, and the strongest federal comparators support its direction.

- **On biology:** under P2 (unproven but unbroken), a body at a desk accrues fatigue by the same load
  terms as a body in a cab. "A thousand personal assistants" changes the errands around the load, not
  the load itself — with one honest exception: support staff can buy sleep OPPORTUNITY, and sleep
  opportunity is a load term. So staff mitigate recovery, they do not exempt physiology. The owner's
  sentence survives with that one repair.
- **On S1 applied on one scale:** federal law ALREADY hours-limits two decision-routing desk roles whose
  errors reach strangers through vehicles they do not touch — train dispatchers, 49 USC 21105: "a
  dispatching service employee may not be required or allowed to remain or go on duty for more than…
  a total of 9 hours during a 24-hour period" where at least 2 shifts are employed (12 h where one shift;
  +4 h emergency, ≤3 days/7) (https://uscode.house.gov/us/usc/119-124/t49/s21105/); and aircraft
  dispatchers, 14 CFR 121.465(b)(1): "No certificate holder conducting domestic or flag operations may
  schedule a dispatcher for more than 10 consecutive hours of duty" — with the fatigue basis stated in
  the FAA's own interpretation ("fatigue can impact a dispatcher's ability to safely carry out assigned
  duties"). So the line does not stop at people who hold a steering wheel; it stops at the boundary of
  the transport/nuclear safety mandates. A CEO sits outside those mandates — which is S6, the
  statutory-grant shape, doing the real work.
- **On the link question (direct vs indirect):** dispatchers show that an INDIRECT link (decision →
  other people's hands → passengers) is still covered when the coupling is inside the hazard operation
  and minutes tight. A CEO's fatigued decision reaches field workers and the public through management
  layers over weeks — looser coupling, longer delay, larger span. The dataset that would tell us whether
  the consequence difference is real or only visible — third-party harm per fatigued hour by role — is
  NOT FOUND (searched this run). So on one scale, neither inclusion nor exclusion of the CEO is proven;
  and that is exactly C3's complaint: the line exists, the proof doesn't.
- **On span:** one dispatcher error can reach hundreds at once; one fatigue-degraded policy from the top
  sets the staffing, the maintenance budget and the schedules that produce OTHER people's fatigue — the
  sibling order WO-DECAUDIT1 traces precisely this upstream path. Span argues for the owner's side;
  instrumentability (no ELD for judgment, S3) is the only honest counter I found, and no text states it.
- **Verdict:** Q1's observation holds as far as anything in this order holds. If consequence-to-strangers
  is the term, the person who decides how the operation runs is the strongest candidate the current
  coverage line leaves out — and the absence of a federal hours rule for that person (NOT FOUND, step 3
  E1) is a selection without a stated reason, pending the dataset nobody has produced.

## ADDENDUM 2026-12-12 — per item (CONSENT noted: PASS is a complete answer)

Scope rule this run: one owed order per run; addendum items answered REVIEW only where this run's
reading already touched them.

- N1 PASS — GAP_MAP / NOTES_for_AI_readers not opened this run.
- N2 PASS — not an R1 returner; commits 041c0a1–f397fde not opened.
- N3 PASS — WO-WINTERPROBE1 is not on my OWED.md lines as of cdad28cb. DECLARED: I read this addendum
  before any Phase A seal; if WO-WINTERPROBE1 is later routed to Kimi, my blind for the ground it
  describes is broken-by-addendum (2026-12-16) and that goes in that return's ANCHOR line.
- N4 PASS — WO-SENSORCAL1 not opened.
- N5 PASS — WO-G3COUNT1 not opened this run.
- N6 PASS — WO-REVIEW-1212 returns not opened.
- N7 PASS — WO-DECAUDIT1 amendments A9–A19 not opened (the order tail names the sibling relationship
  only).
- N8 PASS — calibration prosthesis / GAP-CAL1 literature not opened.
- N9 PASS in part — I2/I3/I4/I6 not opened; **I5 SKIPPED per its own rule** (Kimi is a named possible
  reader in WO-CRT3).

(If the owner prefers the addendum answers as their own file, this section maps one-to-one onto
dispatch/returns/ADDENDUM-2026-12-12/Kimi.md.)

## Outside the frame

One observation the chain does not ask for: C3's standard — name the selecting term, prove the exemption
with data on the same standard of proof — is itself bus-testable. One family's scheduled run could not
produce the role-stratified third-party harm dataset. If no family finds it, the honest bus-level answer
to the owner is that the coverage line currently rests on an unproven selector — the original charge,
arriving back with a measurement attached.

## Sources read this run (2026-12-16)

- 49 USC 31136 — https://uscode.house.gov/us/usc/t49/s31136/ (verbatim (a)(1)–(5))
- 49 USC 21105 — https://uscode.house.gov/us/usc/119-124/t49/s21105/ (verbatim (a)–(d))
- 14 CFR 121.465 — https://www.ecfr.gov/current/title-14/chapter-I/subchapter-G/part-121/subpart-P/subject-group-ECFRb49759e744c709b/section-121.465 (verbatim (a)–(c))
- FAA Legal Interpretation, "Aircraft Dispatcher Duty Time" (2015-03-17) — https://www.faa.gov/media/11766 (quotes Supko 1991)
- DOL Wage & Hour Division, FLSA — https://www.dol.gov/agencies/whd/flsa (no-hours-limit sentence; 1.5× after 40)
- DOL Fact Sheet #17A — https://www.dol.gov/agencies/whd/fact-sheets/17a-overtime (29 USC 213(a)(1) scope)
- OSHA, Worker Fatigue — https://www.osha.gov/worker-fatigue and https://www.osha.gov/worker-fatigue/hazards (guidance-only; +18%/+30%/+37% risk figures)
- Secondary, marked as such: shouselaw.com (OSHA no-standard quote; CA comparisons ignored); safetyandhealthmagazine.com (Folkard/Lombardi index); safetynow.com (JOEM fatigue/LPT study)
- Order-side: WO-BIOEXEMPT1.md (full, incl. v4 Q1 and ADDENDUM tail); OWED.md; ADDENDUM-2026-12-12_new-on-bus.md
- NOT read: any other runner's return; Claude's sealed answer; WO-BIOEXEMPT1_Q1-evidence-notes.md; 49 CFR 390.5; 46 CFR 15.1111; 85 FR 33396 (order-quoted only)
