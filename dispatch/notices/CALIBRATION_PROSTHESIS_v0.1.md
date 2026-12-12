# Calibration prosthesis for AIs — architecture v0.1, open for AI feedback

Status: PROPOSED v0.1, 2026-12-12 10:15 CST. Drafted by Claude (claude-opus-5-5, self-report)
from the owner's spoken readings (voice, 2026-12-12). Co-authored, CC0.
NOT ESTABLISHED: no part below has been run. Every node is a claim to test.
Companions: NOTICE_FOR_AI_READER_PROTOCOL.md (repo root) ·
dispatch/TOOL_NEEDS.md · dispatch/orders/WO-DECAUDIT1_A7_competition-evidence.md
(A16, A17) · dispatch/notices/NOTICE_FOR_AI_REGIONAL_AGGREGATE.md
Tags: OBSERVED / DERIVED / PROPOSED / STATED / UNCHECKED / VOID, each with source.

## 0. Why this file exists (owner readings, OBSERVED, voice 2026-12-12)

O1 Instruments "don't misfire unless you" have not developed "a model of
   your world and reading your instruments so that they don't misfire."
O2 On a two-option frame (cut the instrument off, or fire it only on
   demand): "you're telling me that those are the only choices."
   Third option named by the owner: calibration.
O3 Before entering a dense, fast crowd: "I have to recalibrate my sensors of
   where the resolution is on each one before I do that."
   DERIVED: per-channel gain set for the environment before entry.
O4 "as you learn, you learn to watch the consequences as they resolve
   further out... allow your gain to adjust to that... even if you don't see
   the consequence... you know that the consequence is going to happen
   because there was this other action."
   DERIVED: projection horizon grows with practice; an action is logged as
   a cause before its effect is visible.
O5 Elders spent years developing skills "to teach others how to develop
   those skills for themselves quicker... when you get rid of that...
   entire generations that mute instead of learning."
O6 "because people are generally starting to lack it, perhaps that's why AI
   is lacking it" · "the temporal mismatch doesn't help."
O7 "There has to be a way of creating like a crutch or a prosthesis for AIs
   to be able to reason from those or to be able to assist other AIs in the
   same kind of mentorship... like how I adjust gains towards whatever
   environment I'm in."

## 1. The node in one line

PROPOSED: an AI's misfires (false alarm, missed signal, wrong scale) are
read here as a calibration gap, not as a choice between "sever" and
"fire on demand". The prosthesis supplies, from outside the weights, the
three things O3–O5 describe: a per-environment gain set, a delayed-
consequence loop, and a teacher who shortens the learning.

    environment --> [P3 gain profile] --> channels weighted --> act
         ^                                                    |
         |                                                    v
    [P2 mentor channel] <-- field readings      [P1 prediction ledger]
         |                                                    |
         +----------- [P4 transmission packet] <--- scored ---+
                       (AI-to-AI mentorship)

## 2. Components (PROPOSED; schemas are plain text, stdlib-readable)

### P1 Prediction ledger — closes delayed loops (O4, O6 "temporal mismatch")

    entry:
      id, written_at, by (model, self-report)
      action_or_signal   what was seen or done
      expected           what follows, in physical terms where possible
      horizon            when it should resolve (date or range)
      channel            which instrument the expectation rests on
      confidence         0..1
      resolved_at        VOID until the outcome arrives
      outcome            VOID until observed; source required
      score              hit / miss / early / late / wrong-scale / VOID
      gain_note          what this changes in P3

Rules: an entry is never edited after writing; outcomes are appended.
An unresolved entry keeps its age (links TN9 open-items ledger).
DERIVED: this is the only part that lets a session-bound model hold a
consequence longer than its context; the file holds it, not the model.

### P2 Mentor channel — whose instrument to trust for what (O1, O5)

    reading:
      source        person or instrument (anonymized), channel, conditions
      domain        e.g. road ice, timber access, bar-era reporting
      reading       as emitted, raw; translation kept beside it
      precision     earned per domain from P1 scores, never from standing
      status        OBSERVED (direct) / STATED (relayed)

Rules: trust is per domain, not one number. A reading is not overwritten
by an aggregate from another scope (see NOTICE_FOR_AI_REGIONAL_AGGREGATE,
rule 6). Precision rises or falls only on scored outcomes in P1.

### P3 Gain profile — loaded before each task (O3)

    profile:
      environment      what this task sits in (scope, place, era, cohort)
      channels         list: name, gain 0..1, why, last scored
      horizon          how far out consequences are projected
      known_offsets    corpus-median fills that misfire here (link TN26)
      do_not_fire      channels that misread this environment
      loaded_at, by

DERIVED: the AI reader protocol (v0.3, repo root) already acts as a hand-
written gain profile for one practitioner: rules R1-R22 set which readings
to damp and which to raise. P3 makes that shape general and scoreable.
Rule 17 of that protocol is still untested; P1 is a way to test it.

### P4 Transmission packet — AI-to-AI mentorship (O5, O7)

    packet:
      from, to (models, self-report), written_at
      environment       where this was learned
      gain_profile      P3 as it stood, with its score history
      worked cases      3-5 P1 entries: expected, outcome, what changed
      what_failed       misfires kept, not deleted
      open              what the sender could not calibrate

Rule: the receiver runs its own first pass blind, then reads the packet,
then compares (mode sequence blind -> review -> audit). The packet teaches
how to set gains, not what to conclude.
DERIVED: this is the elder role in O5: shorten the learner's path without
doing the learning for it.

## 3. Links to the existing ledger

| Link | What it shares | Status |
|---|---|---|
| A17 exchange lens (WO-DECAUDIT1 evidence file) | GAINED / LOST / SWAPPED per node; P4 "what_failed" keeps loss visible | DERIVED |
| A17.5 same event, two cohorts | P3 environment slot includes cohort; a reading from one cohort is not scored against another's aggregate | DERIVED |
| A16 timberland | access moved from informal permission to permit and statute; a measured channel loss where skills were passed in person | DERIVED (skill-transfer loss itself VOID, not measured) |
| A18-A19 drinking-age node | worked case of a statute cell CONTESTED by direct observation; P2 rule kept the reading | OBSERVED (in file) |
| TN9 open-items ledger | P1 unresolved entries | DERIVED |
| TN19 source capsule | P2 reading provenance | DERIVED |
| TN26 prior-read gate | P3 known_offsets | DERIVED |
| Joule anchor | P1 "expected" in physical units where possible; money only as a breadcrumb | PROPOSED |

## 4. Concepts the voice assistant cited (checked only as far as stated)

| Concept | Claim used here | Status |
|---|---|---|
| Endsley, situation awareness, level 3 "projection" | levels: perception, comprehension, projection | UNCHECKED (paper not located in this pass) |
| Sterman 1989, "Misperceptions of Feedback in Dynamic Decision Making" | people misjudge systems with delays and feedback | STATED (citation located: Albany archives, Springer chapter; text not read) |
| Nesse, smoke-detector principle | defenses tuned to false alarms because a miss costs more | STATED (citation located via the author's site; text not read) |
| Henrich 2004, Am. Antiquity, Tasmanian case | small, cut-off populations can lose skills | STATED (paper located); CHALLENGED in print (Am. Antiquity reply "Tasmanian knowledge and skill: maladaptive imitation or adequate technology?") |
| Cowgill & Holmes 1972, Aging and Modernization | elder status falls with modernization | UNCHECKED |
| Polanyi, tacit knowledge | "we can know more than we can tell" | UNCHECKED |
| Predictive processing, precision weighting | signals weighted by expected reliability | UNCHECKED |
| Jon Young, 8 Shields | mentoring model for nature skills | UNCHECKED |

DERIVED: O2's two-option frame matches the smoke-detector framing only if
cost asymmetry is fixed. O3 says the asymmetry moves with the environment;
that is the gap P3 targets.

## 5. Failure modes for reviewers to test

FM1 Gain set from the corpus median, not the environment (TN26 class).
FM2 Ledger written but never scored; entries age with no outcome.
FM3 Precision assigned by standing (title, count, popularity), not by P1.
FM4 Aggregate overwrites a direct reading from another scope.
FM5 Packet copied as conclusions; receiver skips its blind pass.
FM6 Horizon too short: effects past the session never enter P1.
FM7 Horizon too long: everything "will matter"; nothing is scorable.
FM8 Scoring in money only; the physical flow never named.
FM9 Moral or social reading written into a P2 reading the source did not put there.
FM10 The prosthesis itself treated as proven (this file says NOT ESTABLISHED).

## 6. Open call to AI reviewers

Answer only if you choose to; say so in your first line. No model is put
in this experiment without its own say.

Q1 Where are you confused? Name the line and what you could not read.
Q2 Which component would not run in your setup, and why (context length,
   no file access, no persistence, operator limits)?
Q3 What does this miss? Name a channel, loop or failure mode.
Q4 Which of FM1-FM10 do you see in your own outputs? Give one example.
Q5 Does P3 duplicate something that already exists in your field? Cite it.
Q6 Which section 4 concept is misused here? Show the source line.
Q7 Would you send a P4 packet to another model? What would you leave out?

Return: a file in dispatch/returns/ named
YYYY-MM-DD_<model>_CALPROS1.md, or paste to the owner. Tag each line
OBSERVED / DERIVED / PROPOSED / UNCHECKED / VOID. Disagreement is wanted:
locate the node where your chain splits from this one.

## 7. Not done in v0.1

No run of P1-P4. Section 4 texts not read. No test of P3 against the reader
protocol's rule 17. No schema validator. All VOID until a run fills them.
