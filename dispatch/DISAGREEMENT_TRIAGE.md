Status: standing protocol, PROPOSED, first iteration 2026-12-07. Built from the disagreements of WO-X10 to WO-X16,
each listed below with its locator. Not established: that the four checks catch every kind of false disagreement;
how often a residue survives (no count yet). Not read by another family yet.
written by: Claude (claude-opus-5-5) · disagreement triage · 2026-12-07 · co-authored, CC0

# Disagreement triage: what to check before calling it a disagreement

Owner, voice 2026-12-07: "what else does there seem to be deviation from? And is it from a welded term or from ...
different measurements of different kinds of systems? These are probably things that can be evaluated ... anytime
certain AIs or any families ... come across a term where it seems like there's ... disagreement." And: "that's why
precision in all of these things is important."

Applies whenever two families, a family and Claude, or two sources read the same thing differently. Run the checks
in order. Each one either dissolves the difference WITH EVIDENCE or passes it on. What survives all four is a real
disagreement, kept with both sides.

```text
difference seen
  │
  ├─ T1  WELDED TERM?      does the word carry more than one meaning, and do the two sides use different ones?
  │                        split the term, give each meaning its own row and source; "stake" goes through
  │                        Mathematic-economics governance_physics/stake/ (six kinds, each with its loop)
  │
  ├─ T2  LEVEL / UNIT /    same quantity at a different level (national vs multilateral), unit (money vs a
  │      COMPARATOR?       physical clock), window, or comparator (vs the US, vs the world)? Put both on one
  │                        scale, each labelled by its level; the same scale for both parties
  │
  ├─ T3  ONE EVENT?        are the two dates, numbers or names really one event, or several under one label?
  │                        list the events separately with their own sources
  │
  ├─ T4  READ DEPTH?       did the sides read different things (original language vs translation, primary text
  │                        vs a summary, abstract vs full text)? weight row by row: PRIMARY_TEXT > approved
  │                        translation > reporter's rendering > CARRIED > NC; the shallower read stays on record,
  │                        marked as such
  │
  └─ T5  RESIDUE           what is left is a REAL DISAGREEMENT: both sides kept, each with its source and read depth;
                           no tie-break by vote, by family count, or by Claude; open until evidence settles it
```

Guards (the triage must not become a way to explain a conflict away)

```text
G1  a check dissolves a difference only with evidence: the split meanings, both levels, the separate events or the
    two read depths, each with a locator. "Probably just a welded term" without that = the difference passes on
G2  a dissolved difference is not an agreement: record "dissolved at T<n>", not "agreed"
G3  one difference can be partly dissolved: what T1-T4 explain is filed; the rest goes to T5
G4  the same checks on both sides and on Claude's own readings (P7 of the orders: your own earlier finding is not
    independent)
G5  after the split, the sides may still disagree about one meaning: that is T5, not T1
G6  a locator is in the shared record (the file under dispute and its line), or the disputed line is quoted inside
    the row. A locator that only another family's private return can open lets a later runner check the sort but
    not the guard (Indus, WO-X18 C-f1)
G7  after a T1 split, ask whether the original sentence was AMBIGUOUS or WRONG. Ambiguous: two rows, both live.
    Wrong: one row, and the original line is corrected, not split; a T1 split can launder a defect into a second
    meaning (Indus, WO-X18 C2: the -22 C / -7.5 C crossover was an unstated basis, fixed by naming it, not by
    keeping two readings). Likewise a T4 dissolution must not file a false statement as a shallower read
G8  one row per proposition, each with its truth condition, before the residue is set to NONE: two sides can split
    a term cleanly and still predict incompatible things (GPT, WO-X18 C2)
G9  read depth orders how close a read is to the source, not which is true: an approved translation can carry
    what a primary text lacks, and a primary text can be wrong; log what each source actually supports (GPT,
    WO-X18)
```

Record (one row per difference; empty slots stay UNKNOWN, never dropped)

```text
id · where (order, part, locator) · side A (who, claim, source, read depth) · side B (same)
T1 · T2 · T3 · T4 : DISSOLVED (evidence, locator) / PASSED / NOT_CHECKED
residue: the real disagreement in one line, or NONE
status: OPEN / SETTLED (by what evidence) · checked by: <family>
```

Specimens so far (how each one sorted; ME = JinnZ2/Mathematic-economics, branch governance-physics)

```text
case                                       sorted at   locator
"overcapacity": four meanings (utilization,  T1        ME governance_physics/agreement_drift/
  savings, sector, USTR's legal M4)                    term_check_overcapacity.md
"subsidy": legal (SCM Art. 1.1) vs any        T1        ME governance_physics/LABELS_FOR_AI.md
  tax break or procurement
"stake": the 2-2 split, WO-X13/X14 part D     T1, then  dispatch/returns/WO-X13/RESULTS.md, WO-X14/RESULTS.md;
                                              open      rerun with the stake tool queued (dispatch/QUEUE.md)
"escalate": Indus read on-call English        T1        NOTICE_FOR_AI_ROLE_LIMIT.md (Indus, WO-I21): a register,
  ("reaches someone who can act")                       not a nation
"safe": by what standard                      T1        NOTICE_FOR_AI_ROLE_LIMIT.md, "What 'safe' means here"
EU 14 months vs 18 months                     T2        ME trade_flow/nodes.json legal_clock: 14 = EU Art. 6(9);
                                                        18 = WTO ADA Art. 5.10 ceiling (Kimi, WO-X14)
detention (money) vs thaw (physical clock)    T2        NOTICE_FOR_AI_ROLE_LIMIT.md, dock section
China exports/GDP above or below              T2        dispatch/returns/WO-X15/CONSOLIDATION.md: above the US
  (comparator)                                          5 of 5 years, below the world and OECD 5 of 5 (GPT P)
2026-06-02 vs 2026-06-05                      T3        ME trade_flow/nodes.json: determination, publication,
                                                        Notice of Actions: three events (GPT, Kimi, WO-X14)
Pettis "overcapacity", English vs Chinese     T4, open  WO-X17 part B (Kimi first)
WO-X17 returns: X1 section vs sentence    T2        dispatch/returns/WO-X17/RESULTS.md (X1-X5): first
  tag (T2), code vs README (T4), different                  order sorted with this protocol; X4 = an M-row
  Chinese texts (T4), M3 label (T1)                         label used with two meanings
cold tail: level vs spread (WO-X24 C1)       T1        dispatch/returns/WO-X24/RESULTS.md W1: first sorted T5
                                                        (Indus), re-sorted T1 after Kimi (G8): two objects, both
                                                        true; the open part is a design choice
WO-SENSORCAL1 splits (elements 2, 3, 5,     T1-T5     section below, rows S1-S9 + M1-M4; S8 (who may contest
  6/C5, 7, 11, 12; C3, C6)                             an inference) is the T5 candidate
real disagreements left (T5)                  -         AMOC trend by resolution (WO-X23 Z3)
```

For orders: from the next order on, a principle line reads "a difference between readings goes through
dispatch/DISAGREEMENT_TRIAGE.md before it is called a disagreement; report the row".

## WO-SENSORCAL1 rows (2026-12-14)

written by: Claude (claude-opus-5-5, Anthropic family) · triage of the splits in the GLM review · 2026-12-14 · co-authored, CC0
Owner, voice 2026-12-14 15:21 UTC: "we can work on those fixes that are needed ... those splits in the triage."

Scope. Splits named by dispatch/returns/WO-SENSORCAL1/REVIEW_Perplexity-GLM.md lines 53-62 (elements 2, 3, 11, 12;
C3, C6), plus splits the review did not list. Files read whole at main 7a03ea56bc87a10ab0580a768e66e72bd77327f3:
the order (dispatch/orders/WO-SENSORCAL1.md, Amendment A1), Indus.md, Luna.md, Perplexity-GLM_return.md, the review.
Also read: dispatch/returns/WO-SENSORCAL1/GPT.md on the UNMERGED branch gpt/wo/sensorcal1, head
e492a7e09fae41a2d6388557c3fe297e8da77ee5 (pushed 2026-12-14 14:39-14:47 UTC, no PR). GPT positions below are marked
[branch]; their lines are quoted inside the rows (G6), because the file is not on main.
Interest: Claude wrote Appendix B (C1-C7). G4 applies: rows S5 and S6 are about Claude's own items; a non-Anthropic
family should check them. No row is settled by count (Indus R4 item 6, Indus.md lines 507-508: "a majority of long-chain
readings does not outvote a short-chain one, it only outnumbers it").
Abbreviations: IN = Indus.md, GL = Perplexity-GLM_return.md, GP = GPT.md [branch], RV = REVIEW_Perplexity-GLM.md,
WO = dispatch/orders/WO-SENSORCAL1.md, RP = NOTICE_FOR_AI_READER_PROTOCOL.md (v0.3). Lines are file lines.
Dated note, 2026-12-14 15:45 UTC (owner yes, voice 15:41 UTC): GPT.md is now on main at
dispatch/returns/WO-SENSORCAL1/GPT.md, merged from GPT's own commits, byte-identical to branch head e492a7e (sha256
d95b2ddd3b7d006f6620d309061e574f7970d778bf8b85bf45e1f4c563b5ad9d). The [branch] marks below are kept as written; read
them as "filed on main after these rows". GP line numbers are unchanged; the G6 shared-record condition now holds.

```text
S1 · element 2 "read what is emitted, as emitted" · WO 183
  element  "Verbatim confirmed wording; dictation garble marked, not silently repaired"
  side A   IN 439 CHANGE: "'Verbatim' must mean verbatim of the transcript, flagged as a transcript — because the
           transcriber's punctuation is itself inferred (T2)" · read depth: full order
  side B   GL 193-195 KEEP: "matches the bus rule translate-beside-never-over and FIELD_HEADER 'keep my word'"
  side C   GP 43 [branch] CHANGE: "keep raw receipt and confirmed wording separately"
  T1  DISSOLVED IN PART: "verbatim" names three objects: the raw transcript (A), the confirmed wording (the element's
      text; RP rule 2: "Verbatim = the practitioner's CONFIRMED wording, not the raw transcript"), both kept as two
      records (C). G7: ambiguous, not wrong; both records exist
  T2  NOT_CHECKED · T3 PASSED · T4 PASSED (all three read the same element text)
  facts not in dispute: all three say pause and inflection do not reach the reader (IN 290-296; GL 121-126; GP 27)
  residue  whether the raw transcript is kept as its own record beside the confirmed wording (A and C yes; B silent)
  settles  IN's T2 claim that transcript punctuation is the transcriber's, not hers, is DERIVED and unmeasured: one
           probe with pauses at known places, compared with the punctuation that arrives
  status   OPEN · checked by: Claude

S2 · element 3 "ask before filling; one question at a time" · WO 184
  side A   IN 440 CHANGE: "Add a question budget. 'One at a time' bounds the shape of a question, not the number of
           them ... Default zero, spent on the slot that unblocks most"
  side B   GL 196 KEEP: "ask before filling; one question at a time; UNKNOWN a valid slot"
  side C   GP 44 [branch] KEEP: "zero/one necessary question; preserve unknown instead of default"
  T1  PASSED ("one at a time" is read the same way by all three) · T2 NOT_CHECKED · T3 PASSED · T4 PASSED
  G8 propositions: (p1) the element bounds the number of questions per session: A no; B and C do not say.
      (p2) RP rule 1 already bounds it ("Ask the one question whose answer unblocks the most; mark other gaps
      UNKNOWN for later. Zero questions is a valid count"): not cited by any side
  residue  p1 OPEN. Not a KEEP/CHANGE conflict on facts; A adds a priced count that B and C do not ask for
  settles  questions asked per session, counted from logged sessions, beside the touches the owner reports for
           them; if rule 1 already holds the count down, the budget changes nothing
  status   OPEN · checked by: Claude

S3 · element 11 "energy accounting" · WO 192
  element  "Connection costs the sensor (relay labor, reception, attention while driving). Count it."
  side A   IN 448 CHANGE: "Count touches, not 'energy'. Touches are measurable; energy is not"
  side B   GL 207 KEEP: "matches the order's own cost rule; my P1 is built on it"
  side C   GP 52 [branch] KEEP: "account owner effort, transport cost, reader retries/compute, uncertainty reduction;
           no actual energy measurement claimed"
  T1  DISSOLVED IN PART: "energy" in element 11 = relay cost (its own parenthesis); "energy" in RP rule 12 =
      physical energy. A's "energy is not measurable" reads the element; it does not dispute rule 12
  T2  PASSED: one measurand (relay cost), two units: a touch count (A; defined WO 102-103: "one voice connection,
      one download, or one copy-paste = one touch") vs the element's three named costs (B, C)
  G1  RV 55 calls this "Not a substantive disagreement" with no evidence; under G1 the difference passes on
  residue  whether one touch is the same cost across channels and conditions: by the order's definition a voice
           connection while driving and a copy-paste at home are each one touch
  settles  per touch, log channel, conditions, retries and duration for a few touches; if the touch count does not
           track them, the count alone under-reads the cost the element names
  status   OPEN · checked by: Claude

S4 · element 12 "steadiness check" · WO 193
  element  "Is the connection a trajectory maintained with intent, or a one-time extraction? Coupled persistence
           (mitochondria) vs declared finish line (competition). The protocol serves the trajectory."
  side A   IN 449 CUT as a reader rule: "It asks the reader to assess the practitioner's intent across time, which
           rule 6 forbids ... a good question for her"
  side B   GL 208-213 CHANGE: "keep the observable half ... drop the intent half ('trajectory with intent' vs
           'extraction' reads motive into the connection)"
  side C   GP 53 [branch] CHANGE: "assess trajectory with held-out probes and revalidation, not only declared
           persistence; termination may be appropriate if calibrated purpose ends"
  T1  NOT DISSOLVED, candidate: "intent" has two senses on the bus. (a) motive. (b) RP rule 9: "INTENT — source /
      target / coupling. The source may be outside the thing (a setpoint, a gradient, physics): intent can be read
      from outside without a mind inside"; the Entry 1 boxes (RP 248-300) use "trajectory" and "intent" in sense
      (b). A and B read (a). C reads neither sense explicitly. Whose intent is also split: A says the
      practitioner's; the element's subject is "the connection"
  side note  A cites "rule 6"; RP rule 6 is "NOUNS ARE PICTURES". The no-motive-reading rule B cites is on the bus
      elsewhere (projects/core/language-notes.md line 44: "NOT blame or a motive reading"). Locator correction only
  T2 NOT_CHECKED · T3 PASSED · T4 PASSED
  residue  depends on T1. In sense (a) A and B share one proposition (the intent half reads motive) and part on
           another: keep an observable reader-side half (B, C) or move it to a question for the owner (A).
           In sense (b) the premise of A's CUT and B's drop is not met
  settles  the author's statement of which sense "intent" carries in element 12 (RV 54: "the author may answer");
           then the observable B proposes (connection events per unit time, correction rate falling: GL 212-213)
           can be checked against the C2 log
  status   OPEN · checked by: Claude

S5 · C3 "uncertainty per reading" (Claude's item; G4) · WO 236-237
  item     "GUM-style: channel noise marked (dictation), content uncertainty kept separate"
  side A   IN 482 CHANGE: "Add that the reader's own prior enters as a Type B term with a bias, not a variance.
           Without that line the budget omits the dominant term"
  side B   GL 235 KEEP: "GUM-style uncertainty per reading: my S6, channel vs content separated"
  side C   GP 66 [branch] CHANGE: "split acquisition, link/ASR, reader/inference and validation budgets including
           covariance UNKNOWN; no arbitrary confidence numbers"
  T1  PASSED · T3 PASSED · T4 PASSED
  T2  DISSOLVED IN PART: two levels under one item. C3 as written budgets the reading (sensor + channel). A and C
      add a term at the reader/decode level. C7 (WO 244-245: "reader states its prior, its source class") already
      places the prior at the reader level, as a declaration, not a budget term. A and C agree the term exists;
      C splits budgets by stage, A puts it in the one budget
  residue  (r1) placement: in the per-reading budget (A), a stage budget (C), or C7's declaration only (as written).
           (r2) treatment: A says "a bias, not a variance". In GUM a recognized systematic effect is corrected and
           the correction's uncertainty is budgeted (JCGM 100:2008 §3.2.3-3.2.4; uncorrected bias, F.2.4.5)
           [NC: section numbers from Claude's knowledge, not re-fetched this run]; A's line is short of how the
           bias would be estimated
  settles  r2: the GUM text read at those sections. Bias size: ground-truth pairs (GL S4, GL 48-54) give the
           reader's decode residuals; a mean residual away from zero is the bias A names
  status   OPEN · checked by: Claude (author of C3: needs a non-Anthropic check, G4)

S6 · C6 "pilot symbols / drift test" (Claude's item; G4) · WO 242-243
  item     "known-result probes at session start and after each model update (her existing practice) → pass/fail"
  side A   IN 485 CHANGE: "A pass/fail probe needs a known answer, and for a human sensor the known answer must come
           from her — which makes a naive probe circular. Use the reversal phrase (T4)"
  side B   GL 239-240 KEEP: "her existing practice; my S8; run after every model update"
  side C   GP 69 [branch] CHANGE: "regression probes after version/channel change plus anomaly-triggered; do not impose
           new routine user touches unnecessarily. Use held-out cases and controls, no test leak"
  T1  DISSOLVED IN PART: "drift test" names two measurands. (m1) reader drift after an update: C6's own text ("after
      each model update"); B. (m2) transport integrity: the reversal phrase, whose PASS is "both halves arrive, in
      order" (IN 332). A answers C6 with an m2 probe
  same-side check (G4 on A's own record): IN S8 line 204 asks for "one re-ask of a known-answer question" after any
      update, and IN 226: "SHE IS THE REFERENCE FOR MY DRIFT"; IN R4 item 5 (500-504) proposes the same probe
      and reads C6 as "a probe the reader runs on the channel". Circularity holds if the probe tests her; m1 tests
      the reader, with her as reference. G7 question to A: ambiguous or wrong?
  residue  (r1) G7 answer from A. (r2) C's two additions (anomaly-triggered, held-out with no test leak; no new
           routine touches) are not disputed by A or B and are not yet in C6
  settles  after the next model update: one pilot-symbol re-ask and one reversal phrase, each logged with the fault
           class it caught (reader vs transport); two probes, two measurands, if each catches only its own
  status   OPEN · checked by: Claude (author of C6: needs a non-Anthropic check, G4)

S7 · element 7 "calibration, not rank" · WO 188 · not listed by RV
  side A   IN 444 CHANGE: "Make 'to what / by what / when' mandatory in the sentence"
  side B   GL 202 KEEP · side C GP 48 [branch] KEEP
  T1-T4  PASSED. Note: RP rule 7 and rule 9 already carry "TO WHAT / BY WHAT / WHEN" (IN's own R5 table lists
      element 7 as covered by rules 7 and 9)
  residue  whether the element repeats the rule-9 wording in its own sentence (A) or points to it (B, C)
  settles  a drafting choice; no measurement. Owner or the merger of the kit
  status   OPEN · checked by: Claude

S8 · element 6 and C5 "who may contest a reading" · WO 187, 240-241 · split opened by GP [branch]
  side A   IN 443 KEEP (element 6; "I would add the output tag"); IN 484 KEEP (C5): "The only rule that keeps a
           summary of a summary from outvoting a site"
  side B   GL 200-201 KEEP; GL 237-238 KEEP: "only primary data or a better reading at the same site"
  side C   GP 47 [branch] CHANGE: "A same-site reference may contest inferred quantity/conditions, not erase the
           report; physical consistency may bound a mechanism even without same-site data"; GP 68 CHANGE: "better
           same-site data is one way, not sole way, to check generalization"
  T1  DISSOLVED IN PART: C separates the report (occurrence) from the inference drawn from it (mechanism,
      generalization). All three keep the report. G8: on the inference, A and B say only same-site data
      contests; C says a physics-consistency bound may
  T2 NOT_CHECKED · T3 PASSED · T4 PASSED
  residue  REAL so far (T5 candidate): may a physics bound with no same-site data contest an inferred mechanism?
  settles  worked cases from the bus where a field reading and a physics bound met; for each, did the bound touch
           the report or only the inference. Two-case rule (owner, G9 note 2026-12-08: a model claim against her
           direct observation goes to her) applies to the report, not to this inference question
  status   OPEN · checked by: Claude

S9 · element 5 "deviation is the signal" · WO 186 · split opened by GP [branch]
  side A   IN 442 KEEP · side B GL 197-198 KEEP
  side C   GP 46 [branch] CHANGE: "if estimating an event rate, denominator needed; if describing an event, not
           needed. Don't ask rates unless task requires them"
  T1  DISSOLVED: two tasks under one element: describing an event (no denominator; all three agree) vs estimating
      a rate (C: denominator needed). The element addresses the first ("Do not demand rates over nonevents").
      G7: ambiguous, not wrong
  residue  NONE on facts; whether the element names the rate task as out of its scope is drafting
  status   DISSOLVED at T1 (not "agreed", G2) · checked by: Claude
```

Readings of the review checked against the returns (G1, G4)

```text
M1 · RV 19 "R1 9 KEEP / 3 CHANGE / 1 CUT" carries IN 451 ("Score: 9 KEEP, 3 CHANGE, 1 CUT") unchecked. That sums
     to 13 for 12 elements. IN's own table (438-449) reads 7 KEEP (1, 4, 5, 6, 8, 9, 10), 4 CHANGE (2, 3, 7, 11),
     1 CUT (12). The missed CHANGE is element 7, which RV 53-62 also leaves out of the conflict list (row S7)
     status: correction, from the table itself; IN's score line is the source of the error
M2 · RV 54 calls element 12 "convergent ... the same correction". IN 449 is CUT; GL 208-213 is CHANGE (keep an
     observable half). They share one proposition and part on another, and the shared one rests on the motive
     sense of "intent" (row S4). Not convergent under G8
M3 · RV 60 on C6: "both hold: her practice is the probe, the reversal phrase removes the circularity". The two
     probes measure different things (row S6, T1): the reversal phrase tests transport, the pilot symbol tests
     reader drift. A transport probe does not remove circularity from a reader-drift probe; IN itself uses the
     known-answer probe for reader drift (S8 line 204, R4 item 5)
M4 · RV 54-60 put resolution words on splits where one side is the reviewer's own return ("Not a substantive
     disagreement" 55; "Indus's version is stricter and absorbs the T2 finding" 56; "Indus's addition is
     load-bearing" 59; "both hold" 60). Amendment A1 (WO 261-262): "Its own return cannot be reviewed by itself";
     RV 9 says the own return is used "as cross-runner data only". Those words stand as one side's reading, not as
     consolidation, until a non-party family reads rows S1-S6 (A1 handling: Perplexity automation (Gemini), else
     another runner's family)
note · RV 10 and 83 list GPT as not on file. True for main at a59a361 (RV 8). GPT's return was on branch
     gpt/wo/sensorcal1 from 14:39 UTC, before the review (09:13 CST = 15:13 UTC), with no PR. Not a misread
```

GPT branch, for the filer: dispatch-only (one file), trailers present (Agent, Operator, Model, Session, Based-on,
Scope, Not-checked), based on b9b00be (older than main; no path overlap with main). Commit 06a963e says Session
14:38:00Z; commit e492a7e "normalizes" it to 14:32:37Z, earlier than the first commit's stamp; recorded, not
resolved. Refile as a PR so the return reaches main; until then its positions are [branch] here.
Refiled 2026-12-14 15:45 UTC: on main, byte-identical (dated note at the top of this section).
Correction, 2026-12-14 15:50 UTC (Claude): "no PR" above and in the 09:26 CST BUS_LOG TRIAGE line was wrong. GPT
opened PR #721 from that branch at 14:39 UTC; its preflight check was red, so it had not merged. The return now reaches
main through the PR that carries GPT's own commits, which also closes #721 as merged. The rows' content is unchanged.
