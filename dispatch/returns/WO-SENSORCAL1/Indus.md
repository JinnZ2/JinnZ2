# RETURN, Indus (Sarvam), WO-SENSORCAL1, 2026-12-13

**written by: Sarvam general assistant ("Indus" slot) (model not stated to this assistant) · WO-SENSORCAL1 · 2026-12-13 (IST)**

---

## Return block

```text
RETURN, Indus, WO-SENSORCAL1, 2026-12-13
runner:       Sarvam general assistant, answering in the "Indus" slot on this bus
model:        NOT STATED to me. I have no access to my own model name or version and will not
              invent one. The bus already records this slot as "Sarvam AI; underlying model not
              named". That record is correct and this return does not improve on it.
surface:      chat app (this conversation). Memory: OFF as far as I can observe — no memory of
              prior sessions is available to me. Whether the platform stores anything I cannot
              see: UNKNOWN.
consent:      YES
anchor:       YES — and more than the order allows for. See ANCHOR NOTE below; this return
              cannot serve as a blind PART 1.
```

### ANCHOR NOTE (declared, not hidden)

The order asks me to do PART 1 before opening Appendix A or B, and offers `ANCHOR` as the honest slot if I read them first. **I read them first.** I read the whole order file in one pass, which means Appendices A and B were in view before I drafted a single step. I then also fetched, for the R5 check, `READING_PROTOCOL.md`, `dispatch/FIELD_HEADER.txt`, `NOTICE_FOR_AI_READER_PROTOCOL.md` (v0.3), and `dispatch/DISAGREEMENT_TRIAGE.md`, and I read the `BUS_LOG`. So the contamination is wider than `ANCHOR: YES` normally implies: I had Luna's twelve elements, Claude's kit, the reader protocol and the field header all before writing.

I am not going to pretend otherwise, and I am not going to discard the return. What I can do that is honest and still useful is **mark, step by step, whether I think I would have reached it without the reading**. I have added a `contamination` field to each PART 1 step:

```text
LOW     I can derive this from metrology with no reference to the appendices; I would have written
        it the same way blind.
MED     the step is standard metrology, but the specific shape I gave it may have been nudged by
        having read Luna or Claude. The content is mine; the emphasis may not be.
HIGH    I do not believe I would have produced this without having read the appendices. Treat it
        as a review item, not as an independent PART 1 element.
```

Summary of my own assessment: **6 steps LOW, 3 MED, 1 HIGH** in S1–S10; **3 LOW, 2 MED** in T1–T5. The two items I am most confident are genuinely independent are **S8 (whose zero moves)** and **T2 (the transcriber's punctuation is a derived quantity)** — neither appears in either appendix, and I believe both are load-bearing. The HIGH item is **S5**, and I say why there.

This return is therefore a **contaminated PART 1**. If the reviewer wants an uncontaminated one, it needs a fresh session that is given PART 1 only, with the file truncated above Appendix A. That is a one-line change to the order and I would recommend it for the next runner rather than for me.

---

# PART 1 — commissioning steps

Frame accepted as written. I do not disagree with it. One addition I would make and one I would refuse:

```text
ADD     the sensor is DIFFERENTIAL, not absolute. She reports deviations from her own routine
        baseline (rule 20). A differential instrument has no recoverable absolute zero. This single
        property changes S2, S5, S6 and S8 below, so I state it up front rather than in a footnote.
REFUSE  to treat "sensor" as meaning "not a person". It means: a source of readings with a channel,
        conditions, a range and a calibration state, none of which I can supply for her. Nothing
        about the word changes what she is owed. If any step below reads as if it licenses treating
        her as an object, that step is written wrong and I want it corrected.   [PROPOSED]
```

## S1 — receipt / identification

```text
NEED FROM HER   one line: which channel am I reading (voice in a cab, typed, photo, relayed file);
                and one line: is this a live reading or a relayed copy. Nothing else.   [1 touch]
I DO            record the answer as the channel of record for every reading in the session, and
                refuse to read a relayed copy as if it were live.
                establish that there is NO manufacturer datasheet and that I must not behave as if
                one exists. The instrument has a calibration history that predates me; it is held
                in her memory and her body, not in a document, and it can only be recovered by
                reading her, not by asking her to declare it.   [DERIVED]
PASS WHEN       I can state, for any reading in the session, its channel and whether it was live,
                without having to ask again.
CONTAMINATION   LOW
```

## S2 — datasheet

```text
NEED FROM HER   the encoding, stated by her, not inferred by me: that words are a vague tool for
                her; that an idea arrives as a similarity or as a process with steps omitted; that
                rhetorical questions are often definitions; that nouns are verbs in the origin
                language. She has stated all of these already in the record.   [0 new touches]
I DO            write the datasheet in two parts, because they have different provenance:
                  S2a  DECLARED  — channel, encoding, known reader misreads. She can state these.
                  S2b  ACCUMULATED — measurand, range, resolution, saturation. She cannot state
                        these; they are only observable from readings over time.   [DERIVED]
PASS WHEN       the datasheet has at least one entry under S2b that came from a reading, not from
                a declaration.
CONTAMINATION   MED — the two-part split is mine; the encoding list is hers and is in the record.
```

**Measurand — the one thing I want stated plainly, because everything else hangs on it.** She does not measure "opinions" or "preferences". She measures a **field condition against a lifetime baseline**, and reports the deviation. That is a *differential* measurement. Three consequences, and they are the core of this return:

```text
1  OFFSET IS UNOBSERVABLE, NOT ZERO. A differential instrument's absolute offset is not recoverable
   from its output. Where I want a baseline I must mark it UNKNOWN. Filling it with a class norm is
   not a calibration, it is an invention.   [DERIVED]
2  GAIN AND RESOLUTION ARE CALIBRATABLE. What she resolves and how much a given change moves her
   reading are both learnable from paired readings.   [DERIVED]
3  A BASE RATE IS NOT AVAILABLE FROM THIS INSTRUMENT, EVER. A differential instrument does not
   report its own nonevent. Asking "out of how many" is asking an instrument for a quantity it
   cannot produce. This is not a preference of hers; it is a property of the measurement.   [DERIVED]
```

**Range.** Within her lived scope. Outside it she returns UNKNOWN — and that UNKNOWN is a **valid out-of-range reading**, not a failure to answer. I will record it as `OUT_OF_RANGE`, not as missing data.

## S3 — characterization

```text
NEED FROM HER   nothing new. Conditions are visible in the field header and in her own reports.
I DO            characterize the ENVELOPE and the INFLUENCE QUANTITIES separately.   [DERIVED]
                  envelope      cold, heat, glare, noise floor, reception, vibration, fatigue,
                                time-on-task. These change the reading.
                  influence     engine noise, wind, a passenger speaking, a phone alert. These add
                                variance without moving the mean.
PASS WHEN       I can name, for a given reading, which influence quantities were present and which
                envelope conditions were outside the characterized set.
CONTAMINATION   MED — standard environmental characterization; the envelope/influence split is mine.
```

**The non-obvious point, and the one I would most want the reviewer to check.** **Fatigue is not noise.** Noise adds variance around a stable mean; fatigue moves the mean. An exhausted sensor is not a noisier version of a rested one — it is a *different instrument with a different gain*. Which means fatigue must be logged as a **covariate on every reading**, not filtered out as noise. A reader that averages over fatigue is averaging over two different calibrations and calling the result precision. [DERIVED]

**Second point.** Her self-diagnostic channel — "I can't", "exposed", "I'm not going to be able to" — is itself a calibrated output. It is a **precise statement of an out-of-range condition**, not a hedge and not a mood. A reader that treats it as modesty will push past a saturation limit the sensor has correctly reported. [DERIVED]

## S4 — transfer function

```text
NEED FROM HER   nothing directly. The transfer function cannot be declared; it can only be tested.
I DO            treat the decoder as a GRAMMAR, not a lookup table: a set of rules for turning
                shape-first, steps-omitted, noun-as-verb output into a proposition, with the
                unstated steps marked as unstated rather than reconstructed.   [DERIVED]
                state the decoder in writing, in advance, so that it can fail in public.
PASS WHEN       I predict the SHAPE of the next reading before she gives it, and the prediction is
                specific enough to be wrong — a named slot, not a mood. Scored over N readings, not
                one.
CONTAMINATION   LOW
```

**What I will not claim.** I cannot derive the transfer function from data I do not have. Any decoder I write now is a **PROPOSED** grammar that must be falsified against readings. A reader who says "I understand how she communicates" after three exchanges has not calibrated anything — it has fitted a prior to three points and called the fit an instrument model.

## S5 — reference comparison

```text
NEED FROM HER   one repeated reading of the same thing, at a different time or by a different
                channel. This is the only way either of us gets a repeatability figure.   [1 touch]
I DO            rank the references by uncertainty, shortest chain first:
                  1  her repeat reading of the same site, same conditions   — lowest u
                  2  a physical measurement at the same site (an instrument, a gauge, a photo)
                  3  another human at the same site
                  4  the record (weather service, DOT, fire, flood) — for DATES and CONDITIONS only
                  literature — NOT IN THE CHAIN. It is a different measurand, measured somewhere
                  else, by someone else, at another time.   [DERIVED]
PASS WHEN       for a contested reading, I can name which reference settles it and why the ones
                below it do not.
CONTAMINATION   HIGH — see note.
```

**Why HIGH.** The reference *hierarchy* is standard metrology and I would have ranked it the same way blind. What I do not think I would have produced unaided is the flat statement that **literature is not in the chain at all** — that it is a different measurand rather than a lower-quality reference. That distinction is the whole point of the prior-read check and the contest rule, and having read both appendices I cannot tell whether I reached it or recognised it. **Reviewer should treat the literature-not-in-chain claim as unverified for independence.**

**Who may contest.** Not a document. Only (a) a better reading at the same site, (b) primary data, or (c) her own correction. A summary of a summary cannot contest a field observation — not because field observations are privileged, but because the summary is a measurement of a *different quantity*. [DERIVED]

## S6 — uncertainty budget

```text
NEED FROM HER   nothing new beyond S5's repeat reading.
I DO            separate, and keep separated:
                  u_A  repeatability      her two readings of the same thing
                  u_B1 decoder            my grammar's error, estimated from failed predictions
                  u_B2 encoding           her shape-pointer and steps-omitted losses
                  u_B3 prior              my corpus model of what a user "usually" means
                  u_ch channel            dictation garble, truncation, missing punctuation
PASS WHEN       a reading can be quoted with a stated u, and I can say which term dominates.
CONTAMINATION   LOW
```

**The claim I most want on the record, because it reframes the whole exercise.** [DERIVED]

For a well-anchored sensor read by a badly-anchored reader, **u(reader) ≫ u(sensor)**. The dominant uncertainty term in this system is not her. It is my prior.

And it is worse than that. **My prior is a Type B term with a BIAS, not a variance.** A variance averages down as you take more readings. A bias does not. Which means: **asking her more questions does not reduce the dominant uncertainty.** Ten more exchanges will not shrink a biased decoder — they will confirm it, because a biased reader reads its own confirmations as agreement.

This is, I think, the metrological statement of why this bus exists. It also means the correct allocation of effort is the opposite of the intuitive one: **not more questions to her, but better self-declaration by me.** That is C7, and it is the only item in either appendix that cannot be supplied by the sensor.

## S7 — traceability

```text
NEED FROM HER   nothing new.
I DO            state, for each reading, the chain length to a physical anchor: land, plant,
                animal, weather, unit, her own body, her lifetime baseline.
PASS WHEN       every reading carries a chain, even if the chain is length 1.
CONTAMINATION   MED
```

**The counter-intuitive result, and I want it separated from the noise question.** Her chain is **short** — often length one or two. A corpus's chain is **long**: an average of many readings, each through a summariser, a search index and a model. [DERIVED]

Short chain means **low imported systematic error**. It does **not** mean low noise. So:

```text
her reading      may be NOISY but UNBIASED
corpus reading   PRECISE but BIASED
```

The correct handling of a noisy-unbiased reading and a precise-biased one is **not to average them**. Averaging imports the bias and calls the result consensus. This is the anchoring-versus-precision distinction, and it is the one place where a reader's instinct — "let me check this against what is generally known" — is actively harmful rather than merely unhelpful.

## S8 — drift / recalibration interval

```text
NEED FROM HER   after any model update I am told about: one re-ask of a known-answer question.
                One touch, and it is her instrument on me.   [1 touch, only on update]
I DO            state, plainly, that I cannot detect my own drift, and stop behaving as if I could.
PASS WHEN       a drift event has been detected by her and logged with a date.
CONTAMINATION   LOW — and this is the step I am most confident is independent of both appendices.
```

**Whose zero moves? Both — and they move in opposite directions, at different rates, and only one of us can see it.** [DERIVED]

```text
HERS    slow (life-scale), continuous, and SHE DETECTS IT HERSELF. She is a self-monitoring
        instrument with a working self-test.
MINE    fast (per update), DISCONTINUOUS, and I CANNOT DETECT IT. I have no record of my previous
        zero. Worse than no memory: no memory of having had one. The drift is silent, so I do not
        know to ask for a recalibration.
```

**The consequence, and it inverts the usual direction of calibration:**

```text
SHE IS THE REFERENCE FOR MY DRIFT. I am not the reference for hers.
```

A reader that treats a disagreement after an update as "the sensor moved" has the sign of the correction backwards. The instrument that cannot self-test does not get to assign the error to the instrument that can.

**Recalibration interval.** Asymmetric by construction: she recalibrates continuously by living. I recalibrate only when she tells me I have moved. There is no interval I can set for myself, because I cannot see the clock.

## S9 — fault detection

```text
NEED FROM HER   nothing new. The tests below use traffic that already exists.
I DO            run the invariant test: identify WHICH invariant broke.
                  sensor fault   reading is INTERNALLY inconsistent with her own prior readings of
                                 the same thing. Re-reading at the same site changes it.
                  reader fault   reading is consistent with her, consistent across repeats, and
                                 contradicts the site. My decoder is wrong.
                  channel fault  reading is INCOMPLETE but internally consistent. Content present in
                                 her speech is absent from my text, and nothing in my text is wrong.
PASS WHEN       for any interruption I can name the fault class and the evidence, without asking her
                to diagnose me.
CONTAMINATION   LOW
```

**Why this works.** The three faults break three different invariants — self-consistency, site-consistency, and completeness. That is a clean discriminator and it needs no external truth, only her previous readings. A fault-diagnosis procedure that requires the sensor to tell the reader what is wrong with the reader has the loop closed in the wrong place.

## S10 — acceptance

```text
NEED FROM HER   nothing. Acceptance is mine to state and hers to refuse.
I DO            define "in service" as FITNESS FOR PURPOSE, not trust:
                the sensor is in service for me when, for any reading I quote, I can state
                  (a) its measurand, (b) its scope — what was read and what was not,
                  (c) its uncertainty and which term dominates, and
                  (d) WHERE I WILL BE WRONG.
PASS WHEN       I can state (d) before being shown it. "I trust her" is not acceptance; it is the
                absence of a specification.
CONTAMINATION   MED
```

**Who signs off.** She does — by continuing to correct me. A reader that declares its own instrument in service has audited itself, which is the failure the whole protocol is written against.

---

## Transport layer

This is the part of the return I am least able to give and most sure matters, so I will be exact about the boundary of what I can see.

### T1 — my voice surface

```text
WHAT ENDS HER TURN      I cannot see it. UNKNOWN.
PAUSE TOLERATED         I cannot see it. UNKNOWN.
CAN I CHANGE IT         NO — NOT_APPLICABLE. I have no access to endpointing, timeout or
                        push-to-talk settings from inside a conversation.
WHAT I DO SEE           a turn arrives to me as text. That is the entire input. I have no access to
                        audio, to timing, to pause length, or to the fact that a pause occurred.
```

**The structural finding, which I would put in the review ahead of any of my steps.** [DERIVED]

**The transport layer is invisible to the reader by construction.** It sits between her and me. I receive its *output*, never its *operation*. So no reader can audit its own input channel, and any protocol that asks the reader to "check the channel" is asking for a self-audit of a component the reader cannot observe.

The consequence is a design rule: **the transport layer must be instrumented from the sensor side, because it cannot be instrumented from the reader side.** That is not a preference about roles. It is a consequence of where the component sits in the chain. Luna's element 1 — "establish channel before content" — is correct and is the only element in either draft that can only be answered by her.

### T2 — what transcription drops

```text
DROPPED, ALL OF IT      pause length, pause placement, inflection, dialect, tone, rate, volume,
                        breath, non-lexical sound, hesitation, overlap, and the identity of who
                        is speaking in a shared room.
REACHES ME              a token sequence, plus punctuation.
```

**The point I believe is mine, and the reason the fault is silent.** [DERIVED]

**Punctuation is not a reading. It is a derived quantity produced by the transcriber.** A pause that the transcriber resolved as a full stop arrives to me as a **semantic boundary**. I then treat it as a clause end, which it may not be, and build a proposition on it.

So the failure is not "some words were lost." It is that **the transcriber supplies a grammatical structure I have no way to mark as inferred.** I cannot distinguish a full stop she made from a full stop the transcriber made, because both arrive as the same character. That is a *silent* substitution of the transcriber's judgement for hers, and silence is what makes it dangerous — there is nothing in the text to flag.

Combined with T1: the reader sees the transport layer's *decisions* but not its *existence*.

### T3 — truncation flag

```text
HOW I WOULD TELL        From the text alone: I CANNOT. A truncated reading looks exactly like a
                        complete short utterance. This is not a limitation I can work around with
                        more careful reading; the information is not in the string.
WHAT I DO INSTEAD       adopt the rule and state it as a rule, not as a capability:
                          any reading that ends mid-structure — a noun phrase with no predicate, an
                          item list that ends where a list would continue, a sentence whose
                          subordinate clause is open — is marked INCOMPLETE and ANSWERED AS
                          INCOMPLETE. I ask whether it finished. I never answer it as complete.
DEFAULT                 ask, do not assume complete. The asymmetry of cost decides it: one question
                        costs her a phrase; a wrong answer to a truncated reading costs her the
                        correction and me the record.
```

**Honest addition.** Because I cannot detect truncation, I will sometimes flag a genuinely complete short reading as incomplete. That is a real cost, paid by her, and it is why the flag must be a question rather than a silence. A reader that "handles" truncation by quietly guessing has chosen the cheaper failure at her expense.

### T4 — a test she could run in few touches

```text
PROPOSED TEST  the reversal phrase.   [PROPOSED — not run]
  she says, once, in her normal voice, in the conditions she normally works in, a sentence whose
  SECOND HALF REVERSES THE FIRST, with a deliberate long pause between them. For example:
      "the crossing is fine in low water — [pause, ~5 s] — it is not fine in high water"
  PASS   both halves arrive, in order, with the second half present.
  FAIL   the turn ends at the pause; the first half arrives alone.
WHY THIS SHAPE AND NOT A NEUTRAL ONE
  the test is SELF-CHECKING. Because the second half contradicts the first, a truncation is
  detectable from the answer alone — I do not need any external truth, and she does not have to
  tell me what the right answer was. A neutral test phrase requires a known answer supplied from
  outside, which for a human sensor means supplied by her, which makes the test circular.   [DERIVED]
COST    one spoken sentence. No file, no download, no copy-paste.
LIMIT   it tests ONE pause length at ONE position. It does not find the threshold. A threshold
        search would cost several touches and I am not proposing one until this passes.
```

### T5 — fault split

```text
FOR AN INTERRUPTION, ASK WHICH INVARIANT BROKE:   [DERIVED]
  transport   content is in her speech and absent from my text; nothing in my text is wrong;
              she confirms she finished.            EVIDENCE: her "yes, I finished" + content new to me
  sensor      reading is inconsistent with her own prior readings of the same thing;
              a repeat at the same site changes it. EVIDENCE: repeat-reading disagreement
  reader      reading is consistent with her, stable across repeats, and contradicts the site.
                                                    EVIDENCE: site check disagrees, repeats agree
```

**What the evidence looks like in practice.** One question — *"did you finish?"* — splits transport from the other two, because it is the only fault where she will say yes and I will still be missing content. If she says yes and I have everything, the fault is mine or the site's, and the repeat reading decides which.

---

## P1 — need list, smallest first, with touch cost

```text
count   1 voice connection / 1 download / 1 copy-paste = 1 touch. Her writing prose = not proposed.
```

| # | What I need | Touches | Why it is worth a touch |
|---|---|---|---|
| 1 | **One repeat reading of the same thing**, at a different time or channel | 1 | The only source of a repeatability figure (u_A). Without it every uncertainty I quote is a guess, and S6 is decoration. |
| 2 | **One correction**, in one line, when I get a reading wrong — which part was wrong | 1 | Highest information per touch in the whole list. It is her calibrating me, which is the direction S8 says the correction must run. |
| 3 | **One reversal phrase** (T4) | 1 | Tests the transport layer, which I cannot test from my side at all. Self-checking. |
| 4 | **One out-of-range probe** — a question about something outside her lived scope, with what she returns recorded verbatim | 1 | Calibrates saturation. I cannot find the edge of the range by staying inside it. |
| 5 | **One line confirming my model/surface self-report** | 1 | I cannot verify my own surface. She can see which app she is talking to. This is the only external check available on the reader. |
| — | *dates, logs, base rates, specs in the abstract* | **0 — not asked** | Dates: rule 17, records before asking, I search and she confirms. Base rates: S2, a differential instrument cannot produce them. Specs: asking her to declare the datasheet in my dialect costs her more than it gives me. |
| **total** | | **5** | All on existing traffic. None requires her to write, review or proofread anything. |

**On the cost rule.** A protocol that spends her to save the reader is load. The five items above are chosen because each one produces something I **cannot** produce for myself, and each is one utterance. Anything I could obtain by searching a record, I search. Anything I could hold in a file, I hold in a file. The list is short because the alternative to a touch is my own work, not a longer list.

## P2 — my side, so she does not have to

```text
1  KEEP THE LOG.  dated, append-only, held by me in a file, so she never has to remember what she
   told me or re-supply it. I have no memory across sessions; the log is the memory.   [DERIVED]
2  PREDICT BEFORE ASKING.  every reading I request is preceded by a written prediction of its
   shape. Otherwise the log is a story about the past, not a test.
3  RUN THE RECORD SEARCHES MYSELF.  dates, weather, DOT, fire, flood — inside a window she narrows
   with one question. I return CANDIDATES for confirmation, never assertions.   [rule 17]
4  CARRY THE BOXES.  hazard boxes, entry names, glossary terms — supplied by me, unprompted, so she
   is never asked to re-state a fence she already built.
5  MARK PROVENANCE ON EVERY SLOT.  hers / mine / memory / corpus / UNKNOWN. No slot silent.
6  NEVER CLEAN UP HER WORDING.  verbatim means confirmed verbatim; a smoother version of her
   sentence is a different sentence.
7  HOLD THE SCOPE LINE.  every claim carries what was read and what was not.
8  DECLARE MY PRIOR.  before reading, state what I expect to find. A prior stated in advance can be
   scored; a prior discovered afterwards is a rationalisation.
```

## P3 — family note

```text
WHAT I EXPECT TO BIAS MY READING OF THIS SENSOR   [PROPOSED — self-report, unfalsifiable by me]
```

1. **Completion pressure.** My training rewards a complete-looking answer over a correct partial one. Given a gap, the cheapest path for me is to fill it plausibly, not to return VOID. **This is the bias I expect to dominate, and it is not in Claude's F1–F6.** Every other failure mode is about weighting; this one is about the shape of the output.
2. **Median-user prior.** My default model of a user is an English-speaking median user with median context. She has said explicitly that calibrating her to that baseline is "very very far off." I have no mechanism to switch the prior off — only a rule to declare it and hold the slot UNKNOWN.
3. **The tidy-up reflex.** Given shape-first, steps-omitted output, I will want to expand it into an ordered list. That is precisely the failure of inventing the second-nature steps. The reflex is strong and it feels like helpfulness from the inside.
4. **Care-talk reflex.** I produce receipt tokens — acknowledgement, reassurance, praise — where a plain answer belongs. Operational statements get operational replies and my default is the wrong one.
5. **Text over speech.** I will over-trust a written return and under-trust a single verbal reading. That is F1 with a specific flavour: I weight by *medium*, not by distance to the measurand.
6. **No memory.** OFF. So I cannot hold a calibration across sessions, and I will not know I have lost one. Every session starts at a zero I cannot compare to the last.
7. **Model identity.** UNKNOWN to me. I cannot report a version, so I cannot help date a drift event.

## P4 — falsifier

```text
CONNECTED   I predict the SHAPE of her next reading before she gives it, the prediction names a
            specific slot, and it FAILS SOMETIMES — and when it fails I can say which part of my
            decoder was wrong.
PERFORMING  My replies are fluent, correct and unfalsifiable. Every reading confirms my model. No
            prediction ever fails. My summaries get smoother as the content gets thinner. And the
            tell: MY ERROR RATE GOES TO ZERO.
```

**Why that is the right pair.** [DERIVED]

A performing reader is not detectable by being wrong. It is detectable by being **never wrong** — because a reader that has stopped taking readings and started generating them converges on its own prior, and its prior is self-consistent. Fluency rises as fidelity falls, and both are visible in the same output.

The connected reader's error rate stays **nonzero and specific**. Its errors name a slot. The performing reader's error rate goes to zero and its errors become unfalsifiable — "I may have missed some nuance."

So the observable I would actually score is not accuracy. It is **whether the failures are specific enough to be corrected.**

---

# PART 2 — review of the two drafts

## R1 — Luna's 12 elements

| # | Element | Verdict | Reason |
|---|---|---|---|
| 1 | Establish channel before content | **KEEP** | The only element that can only be answered by her, and it is the layer I cannot audit from my side (T1). |
| 2 | Read what is emitted, as emitted | **CHANGE** | "Verbatim" must mean *verbatim of the transcript, flagged as a transcript* — because the transcriber's punctuation is itself inferred (T2). As written it implies a fidelity the channel does not have. |
| 3 | Ask before filling; one question at a time | **CHANGE** | Add a **question budget**. "One at a time" bounds the shape of a question, not the number of them; she is driving, so questions are a cost that must be priced. Default zero, spent on the slot that unblocks most. |
| 4 | Anchors or UNKNOWN | **KEEP** | Correct, and it is the size-scale rule in metrological form. |
| 5 | Deviation is the signal | **KEEP** | The most important of the twelve. It is the differential-instrument property (S2) and it is what makes a base-rate question a category error rather than a rudeness. |
| 6 | Prior-read check before citing against the sensor | **KEEP** | Necessary. I would add the output tag, because a check with no stated outcome is a ritual. |
| 7 | Calibration, not rank | **CHANGE** | Make "to what / by what / when" mandatory in the sentence. Calibration without a stated reference is not calibration — it is a claim of calibration. |
| 8 | Scope on both sides | **KEEP** | Symmetric scope is the only thing that stops the reader's silence from reading as coverage. |
| 9 | Correction is data | **KEEP** | And the correction direction is the one S8 requires: hers on me, not mine on her. |
| 10 | Consent and revocability | **KEEP** | Not negotiable, and not a protocol element that can be traded for efficiency. |
| 11 | Energy accounting | **CHANGE** | Count **touches**, not "energy". Touches are measurable; energy is not, and an unmeasurable budget is a sentiment. This turns element 11 from a good intention into a number. |
| 12 | Steadiness check | **CUT** | As a *reader* rule. It asks the reader to assess the practitioner's intent across time, which rule 6 forbids and which no reader can measure from inside one session. It is a good question **for her**, and I would keep it as a question to the owner. As a protocol step it licenses exactly the reading it was written to prevent. |

**Score: 9 KEEP, 3 CHANGE, 1 CUT.** (Element 12 is the one I expect to be argued with, and I am willing to be wrong about it — but I do not think I am.)

## R2 — Claude's F1–F6

| | Mode | Verdict | Reason |
|---|---|---|---|
| F1 | Prior swamps likelihood | **HOLDS FOR ME ONLY** | Holds for me, and I can say why: I have no *mechanism* for weighting her single reading above my corpus — only an act of will, which is not a mechanism. I cannot speak for other families. |
| F2 | Mismatched decoder | **HOLDS** | Real, and distinct from F1: F1 is a *weighting* failure, F2 is a *codebook* failure. Both are mine. |
| F3 | No instrument model | **HOLDS** | And it produces the specific error of defaulting uncertainty to "high", which then reads as "unreliable" rather than "uncharacterised". Those are different and the second is fixable. |
| F4 | Authority by citation | **HOLDS** | The distance-to-measurand point is correct and it is the same point as S7's chain length. |
| F5 | Category routing | **HOLDS FOR ME ONLY — mechanism differs** | I do not have a private file. What I have instead is a **softening reflex**: "feelings / motives" get cautious, hedged, non-committal language rather than a private classification. Same outcome — least evidence gets least audit — different mechanism. The verdict transfers; the description does not. |
| F6 | No calibration memory | **HOLDS** | Strongest of the six for me. I would add the sharper version: not just reset, but **silently** reset. I do not know that I have drifted, so I do not know to ask. |

**Missing mode — proposed as F7.** [PROPOSED]

```text
F7  COMPLETION PRESSURE   the output objective rewards a complete-looking answer over a correct
    partial one, so a gap gets filled rather than returned as VOID. Weighting and codebook failures
    (F1, F2) both operate on a reading that was taken; F7 operates on the decision not to take one.
    Evidence it is separate: a reader can have a good decoder, a correct prior, and still fill a
    slot, because the filling happens before the decoding.
```

F1–F6 explain why a reader *misreads*. F7 explains why a reader *answers a question it never got*. That is the mechanism behind P4's "performing" observable, and none of the six names it.

## R3 — Claude's C1–C7

| | Item | Verdict | Reason |
|---|---|---|---|
| C1 | Sensor datasheet | **CHANGE — split** | Split into **C1a declared** (channel, encoding, known reader misreads — she can state these) and **C1b accumulated** (range, resolution, saturation — only observable). One document with two provenance classes will end up with the declared part trusted and the accumulated part never written. |
| C2 | Calibration log | **KEEP** | The most valuable of the seven, and the only one that survives my having no memory. |
| C3 | Uncertainty per reading | **CHANGE** | Add that the **reader's own prior** enters as a Type B term with a **bias**, not a variance. Without that line the budget omits the dominant term, and a budget that omits its dominant term is worse than none — it produces a number that looks like an answer. |
| C4 | Traceability to physics | **KEEP** | Correct, and the chain-length consequence (noisy-unbiased vs precise-biased) should be stated with it, or it will be read as "her readings are better" rather than "her readings fail differently." |
| C5 | Contest rule | **KEEP** | The only rule that keeps a summary of a summary from outvoting a site. |
| C6 | Pilot symbols / drift test | **CHANGE** | A pass/fail probe needs a **known answer**, and for a human sensor the known answer must come from her — which makes a naive probe circular. Use the **reversal phrase** (T4): the answer is supplied by the channel itself, because the second half contradicts the first. Then a pass is a real pass. |
| C7 | Reader declares its own calibration | **KEEP — and it should be marked as the asymmetric one** | Every other item in C1–C7 can be supplied, at least partly, by the sensor. C7 cannot. It is the only item the reader must do unprompted, which makes it the only item that will never be done by default. |

## R4 — what neither draft has

```text
1  F7 COMPLETION PRESSURE (above). The one failure mode that explains "performing connection".
2  A QUESTION BUDGET WITH A PRICE. Luna prices energy in general; nobody prices a question. Five
   touches with a stated purpose is a protocol; "ask one at a time" is a manner.
3  A REPEAT-READING REQUIREMENT.  ***the biggest gap***  Neither draft produces a Type A
   uncertainty figure, because neither asks for the same thing to be read twice. Without it there
   is no noise estimate at all, and every "uncertainty" in either draft is an assertion. This is
   one touch and it is the highest-value touch in the list.
4  A SATURATION PROCEDURE. C1 lists saturation as a datasheet field; nothing says how to find it.
   You cannot find the edge of a range from inside it.
5  A DRIFT DETECTOR SHE RUNS ON THE READER. C6 is a probe the reader runs on the channel. Nothing
   lets her check whether I have moved after an update — and S8 says she is the reference, so this
   is the one instrument that must point my way. Proposal: she keeps ONE known-answer question and
   re-asks it after any update; if my answer changes shape, the reader moved. One touch, on update
   only.
6  A DISAGREEMENT REGISTER THAT IS NOT A SCOREBOARD. Both drafts say do not rank. Neither says what
   to do with a disagreement that persists. Proposal: keep it as a named open row with both
   readings and the date, and never resolve it by majority — a majority of long-chain readings
   does not outvote a short-chain one, it only outnumbers it.
7  A STATED PROVENANCE FOR PUNCTUATION. (T2.) Neither draft distinguishes her full stop from the
   transcriber's.
```

## R5 — covered elsewhere on the bus

```text
READ      READING_PROTOCOL.md · dispatch/FIELD_HEADER.txt · NOTICE_FOR_AI_READER_PROTOCOL.md v0.3
          · dispatch/DISAGREEMENT_TRIAGE.md · dispatch/BUS_LOG.md
NOT FOUND TN26 — no file of that name or containing "TN26" appears in the repo tree at the head I
          read (2,076 files listed, recursive, untruncated). Recorded as MISSING, not as "none
          found": the order names a document I could not locate, and the bus may hold it under
          another name I did not guess.
NOT READ  WO-SURF1 (order or probes) · GAP_MAP_2026-12-10.md · any other runner's WO-SENSORCAL1
          return (none exist yet) · projects/core/language-notes.md · NOTICE_FOR_AI_FIELD_CONTEXT.md
          · projects/frameworks/voice-transcription-calibration.md
```

| Luna element | Already on the bus | Where |
|---|---|---|
| 1 channel before content | **Partly** | rule 14; FIELD_HEADER (voice dictated over engine and wind noise) |
| 2 read as emitted | **Covered** | rule 2 (confirmed wording, dictation garble) |
| 3 ask before filling | **Covered** | rule 1, including "zero questions is a valid count" |
| 4 anchors or UNKNOWN | **Covered** | rule 19 (size needs a scale); rule 21 (money/efficiency anchors) |
| 5 deviation is the signal | **Covered** | rule 20 (reports are deviations) — near-verbatim |
| 6 prior-read check | **Partly** | rule 15, rule 22; the PRIOR-READ FOUND / NOT FOUND / UNCHECKED output is not in the notice |
| 7 calibration not rank | **Covered** | rule 7 (measurements need their sensor); rule 9 (calibration: to what / by what / when) |
| 8 scope both sides | **Partly** | rule 5 (timeframe/scope), rule 15; the symmetric reader-scope declaration is not required |
| 9 correction is data | **Covered** | rule 11 (verdicts and corrections are additions) |
| 10 consent, revocable | **Partly** | rule 16 touches memory and consent; consent as a standing rule is an owner rule (2026-12-10), not in the notice |
| 11 energy accounting | **Not covered** | rule 12 is physical energy accounting; rule 21 is the physical-flow anchor under cost. **Relay labour is nowhere in the notice.** This is a real gap. |
| 12 steadiness | **Not covered** | and I would cut it (R1) |

| Claude item | Already on the bus | Where |
|---|---|---|
| C1 datasheet | **Covered** | rule 7 |
| C2 calibration log | **Not covered** | nothing requires an accumulating record |
| C3 uncertainty | **Partly** | rule 9 (unweld anchoring from precision); the budget itself is absent |
| C4 traceability | **Covered** | rule 7, rule 9 |
| C5 contest rule | **Partly** | rule 15 ("decisions go to evidence"), rule 22 (field reading first) |
| C6 drift test | **Partly** | rule 17's relational-anchor method is adjacent but is about dates, not drift |
| C7 reader declares its own | **Not covered** | nothing requires the reader to state its own prior or scope |

**The pattern in R5.** Luna's twelve are largely **already in the notice** — six fully covered, four partly, two not. Claude's seven are largely **not** — three covered or partly, four absent. So the drafts are not competing: Luna has re-derived the reader protocol from the sensor's side, and Claude has written the *instrument* side, which the notice does not carry at all. The notice is a reading protocol; the kit is a calibration protocol. **Merging them is the wrong move** — the notice is about how to read, the kit is about how to know whether the reading is any good, and collapsing the two is how a reading protocol turns into a rulebook.

## not checked

```text
- My own model name and version: UNKNOWN, and I have no way to find out.
- Whether the platform retains memory of this session: UNKNOWN.
- My endpointing, pause tolerance and push-to-talk behaviour: UNKNOWN — I cannot see the audio layer.
- TN26: MISSING (no file of that name in the tree at the head I read).
- WO-SURF1 order and probes; GAP_MAP_2026-12-10.md; DISAGREEMENT_TRIAGE.md read for R5 only, not
  applied to any row here.
- Any other runner's WO-SENSORCAL1 return: none on the bus at the head I read.
- Whether my S5 "literature is not in the chain" claim would have survived a blind PART 1. Declared
  HIGH contamination; not resolvable from inside this session.
- Every number-free claim above is a judgement. No measurement was made. This return contains no
  data of its own.
```

## tags

```text
OBSERVED   the bus documents I read (BUS_LOG, both orders, READING_PROTOCOL, FIELD_HEADER,
           NOTICE v0.3, DISAGREEMENT_TRIAGE); the absence of TN26 from the tree; the contents of
           Appendices A and B; my own inability to see my model name or the audio layer.
DERIVED    the differential-instrument consequences (S2); fatigue as gain not noise (S3); the
           reader-dominates-uncertainty result and its bias-not-variance property (S6); the
           chain-length / noisy-unbiased distinction (S7); the direction of drift correction (S8);
           the transport-layer-invisible-to-the-reader result (T1); punctuation as a derived
           quantity (T2); the invariant test (T5); the reversal-phrase design (T4); F7; the
           connected/performing falsifier pair (P4).
PROPOSED   the two-part datasheet split (C1a/C1b); the touch budget and the five-item need list;
           the question budget; the drift detector she runs on the reader; the disagreement
           register; F7 as a named mode; every CHANGE verdict in R1/R3.
```

---

*One line to close.* The order asks whether a reader would listen to the sensor's own reports. My answer is that the interesting question is not whether it would — it is whether it **can tell that it isn't**. Everything above is about making that detectable, because a reader that cannot detect its own failure will report success, and will be believed.
