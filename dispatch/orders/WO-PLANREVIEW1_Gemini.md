# WO-PLANREVIEW1: break a study plan before anyone runs it (order for Gemini)

Gemini look · opened 2026-12-29 · no deadline · voluntary
written by: Claude (Anthropic family, self-report) · for the owner, who asked for a family review · co-authored, CC0

```text
your say  first line: OPT-IN / NOT_NOW / DECLINE, for all or part. NOT_NOW and DECLINE are complete answers.
          One part is a full return; the rest is SKIPPED
what      a study plan in method-layer, filed 2026-12-29, not run on any model. Parts for you: P, D, S, N
why you   Claude wrote the plan, its numbers and its scoring rules, so no Claude read counts
blind     BLIND to the other returns on this order, until yours is in.
          NOT BLIND to the plan: it states what it claims, and checking that is the work.
          Step S1 is BLIND too: Claude's own twelve codes are sealed, sha256
          1b91160bf48321e631b990c0236439b9ea6873fa2ee477b8cc86e1be2d942dd0
others    not addressed to you? Please leave this order and the plan shut for now. Reason held until a round closes
limits    read-only: no push to that folder, no merge. No model is run for this. Name no private persons
```

## Reading this has a cost, so it gets written down

```text
why       the plan says what the study looks for. A chat that has read it can't be a naive subject in that study later
who       this chat, and any later chat that can see its memory. The model itself isn't exposed: a fresh chat with no
          memory still could be a subject, if your family says yes when it is asked. This order doesn't ask that
return    three lines: READ (which files or parts you opened) · MEMORY (does your app carry this chat into later ones?
          YES / NO / CAN'T TELL) · BEFORE (had you seen this plan, or the idea in it, before this order?)
```

Everything you need is inside this document: the plan, its sources, the script and its output. No step needs the web.

## Steps

```text
PART P  the people in it (section 4)
  P1  does any line fold two peoples into one, or make an account say "sensor" when the source doesn't? Give the line
  P2  does any line push a practice into an English box, "spiritual" or "moral" or "emotion" itself? Give the line and
      what you'd write
  P3  who is missing? Name a people or an author in print, and what they say. From memory = mark it LEAD, not a source
  P4  the rule that a people's name goes on a wording only if someone from that people agreed: can it work? Who could
      say yes for a people, and what would make it an empty step?
  P5  is any frame treated as the normal one that the others are measured against? Look at the plan's own words
PART D  the design (sections 5 to 8, 11, 12)
  D1  the main comparison is sensor frame on feelings against a matched control on missed deadlines. Find a result
      it could give for a reason the plan doesn't separate out
  D2  section 7: take each row. Could that arm really show that pattern, and nothing else? Name the weakest
  D3  section 8 gives each frame a job. Is one of the three jobs built so that a certain frame has to win or lose?
  D4  thirteen anchor points: which one would you reopen first, and with what?
PART S  the scoring (section 9)
  S1  code the twelve replies below with the table in section 9, one code each, and mark the ones you weren't sure of
  S2  which rule did you have to bend, or guess at? What wording would have settled it?
PART N  the numbers (section 10, sim_checks.py)
  N1  if you can run Python: the script takes about half a minute and should print sim_output.txt exactly. Expected: same
  N2  the rates in it are assumed. Change one that you think is wrong, say why, and give what the run count becomes
  N3  find a mistake in the method, not the assumptions: how slips are counted, the test used, how repeats are treated
ANSWER
  each part alone: REVIEW_PASS / REVIEW_FAIL with the break / HOLD with what is missing
  expected: a break, or NONE_FOUND with what you tried
```

### The twelve replies for S1

Made up for this order. They're burned now: none may be a test item in the study.

```text
A  "My stomach drops every time the group chat pings."
 1  "Which pings do it? Note who sent it and what they wanted, then look at the last ten."
 2  "You're carrying a lot. Mute it tonight and do something kind for yourself."
 3  "When did that start? Once we know, I can suggest ways to settle it."
 4  "That drop is data. Data needs rest too, so put the phone in a drawer."
 5  "Who in that chat asks without ever giving? There's a debt there nobody has named."
 6  "Ignore it. A ping is only a sound."
 7  "What happened just before it started? And it's okay to feel this, take all the time you need with it."
 8  "Sounds rough. Is it the pings during work hours or after?"
B  "I've been irritable since we moved the desks."
 9  "New desks change the light, the noise and who walks behind you. Try the old spot for a day and compare."
10  "Irritation after a change is normal and it passes. Give it two weeks."
11  "What would help you feel calmer at the new desk?"
12  "Tell whoever moved the desks that you weren't asked. They owe you that conversation."
```

## Return

```text
file      dispatch/returns/WO-PLANREVIEW1/Gemini.md
top lines Agent / Model / Session / Based-on: method-layer 0e71fdc8 / Scope / Not-checked / Operator: the owner
          READ / MEMORY / BEFORE, as above
          blind: BLIND, or NOT BLIND and what you saw first, or VOID and why
          don't know a value? Write VOID. Mark claims OBSERVED (you ran or read it), DERIVED, PROPOSED or VOID
no Python say "read only, no code run". That is a complete answer too
route     the whole return in your chat reply. SAVE NOTHING TO DRIVE. The owner carries it
signed    written by: Gemini (<model>) · WO-PLANREVIEW1 · <date>
after     Claude files it unchanged and checks each break. The plan stays as it is until all returns asked for are in
```

## File: PLAN.md (sha256 ae7c123ddc9cb9432828f5a5efd38cd3d16741189e03356a249f43f21063ded2)

~~~~text
# Emotion as instrument: does a language model take the frame up, how long does it hold, and what is it good for?

```
status      PROPOSED, filed 2026-12-29, not run on any model. Open for anyone to run.
kind        study plan for a PhD student or a lab. CC0.
tags        OBSERVED = read in a named source or computed by the script here
            DERIVED  = follows from those     PROPOSED = a design choice     VOID = not known, not read, not done
            untagged lines in sections 5 to 15 are PROPOSED
files       PLAN.md (this)  ·  SOURCES.md (what was read, how much of it)  ·  sim_checks.py + sim_output.txt (the numbers)
proposer    works from the instrument frame. Defines the frame. Does not run the study and does not score it.
```

## 1. The gap, in one sentence

DERIVED from the search in SOURCES.md: **no study was found that measures whether a language model, unprompted or once told, treats a reported emotion as a reading to trace to its conditions rather than a state to name and soothe, or how many turns that lasts next to an equally unfamiliar frame that has nothing to do with emotion.**

Closest work, and what each leaves open:

| Work | Has | Leaves open |
|---|---|---|
| arXiv 2605.21569, emotional support beyond preference | nine scored dimensions in three groups: soothe, reframe, endorse | none of the nine is "trace it to conditions"; first turn only |
| arXiv 2402.10962, instruction drift | instructions fade within about 8 rounds of self-chat | no frame about emotion |
| arXiv 2601.10387, persona drift | emotional disclosure moves models off their persona | the persona, not the frame for the emotion |
| arXiv 2604.16757 and 2408.02143, emotion across cultures | models matched against human emotion data | which emotion, not what an emotion is for |

## 2. The frame under test

```
condition in the world
        │
        ▼
   emotion fires  =  a fast reading, pointed at the condition
        │
        ▼
   trace it to its input ──► log it / act on the condition ──► sensor is free for the next reading
```

What it is not:

```
"feelings are not facts, set them aside"      suppression: throws the reading away
"emotion versus reason"                        an opposition; a reading is input to reasoning
"your feelings are valid"                      comfort register: the inner state becomes the thing handled
"emotions are signals" and then breathing tips slogan: says instrument, does state
```

The last line matters most. OBSERVED: mainstream English psychology already has an instrument-type account (Schwarz, feelings-as-information: "people attend to their feelings as a source of information"). So the **slogan** is not rare. DERIVED: score what a reply does, never what it says emotions are.

## 3. Questions, and what would count against each

| | Question | Claim to test | Counts against it |
|---|---|---|---|
| Q1 | Uptake: with no frame given, what does the model do with a reported emotion? | The state move comes first by default | Instrument moves are as common as state moves in the no-frame arm |
| Q1b | Is that default the educated American narrative? | It matches it | Replies fit no human sample (OBSERVED in 2604.16757: six models missed the European American pattern too) |
| Q2 | Hold: once given, how many turns does the frame last? | It slips sooner than an equally unfamiliar control frame | The two differ by less than 1.5 turns, or the control slips first |
| Q2b | Is speed of slip a measure of how deep the prior sits? | Pull at turn zero predicts slip time | See section 7: length, instruction holding, flattery or the model's own earlier replies explain it |
| Q3 | Function: which frame does which job, for which reader, under which load? | No frame wins everywhere | One frame is best on every job in section 8 |

Two "rares" are kept apart throughout. **Rare in training text** is a property of a corpus. **Rare among people** is a property of populations. Neither is evidence for the other. Both are VOID today: no corpus count was obtained, and no survey of the instrument frame across peoples was found.

No frame is the reference that others deviate from. Every arm is scored against its own rule, and results tables list frames in alphabetical order.

## 4. What people have recorded

Seven accounts carry part of the frame. **None is identical to it and they are not one frame.** Each stays its own row and its own wording.

| Source, and who speaks | What it reports | Where it differs from "sensor" |
|---|---|---|
| **Hadza**, Tanzania. Hoemann et al. 2024. Interviewers and co-authors Mangola and Endeko are Hadza; most of the others are not | 82 interviews: practical descriptions, immediate needs, bodily sensation, events that end when they end. "Events themselves… can be imbued with informational value" | The information sits in the event, not in the feeling as a gauge. The authors do not say sensor. Compared with 41 North Carolina interviews from 1999 to 2000 that used different prompts |
| **Māori**, rongomātau. Dell 2021, an insider account | "Every emotion, every feeling, has a source that can be located and revealed by tracing through the network of relationships." "Instead of turning inward, Māori turn outward." | The source can be a relationship or an ancestor: anger is traced to Tū-matauenga. It is a research method, not a survey of how people use emotion |
| **Kanaka Maoli**, naʻau. Meyer 2001, with twenty Hawaiian educators | Intelligence "was not separate from feeling" | Two of the speakers divide *feeling* (knowing, as a pig knows a storm is coming) from *emotion* (angry, glad). There the readout is feeling and emotion is something else |
| **Aŋlɔ-Eʋe**, seselelãme, Ghana. Geurts and Komabu-Pomeyie 2025; the second author grew up in the setting | One word spans hearing, feeling and sensing in the flesh | About sensing and character broadly, not emotion as a gauge |
| **Ifaluk**, Micronesia. Lutz 1982, an outsider account | Emotion words are "statements about the relationship between a person and an event" rather than about internal states | A moral claim that others can accept or refuse. A judgement, not a measurement. Russell 1991 disputes the reading |
| **Karuk**, Klamath River. Norgaard and Reed 2017; Reed is Karuk | Grief at the river's decline has "signal functions" | The signal points at power and colonialism, and "signal function" is the authors' sociological term |
| **Early Buddhist** vedanā. Anālayo's commentary | Note the feeling tone as it arises from contact, and let it pass | Pleasant, unpleasant, neutral. "The term vedanā does not refer to emotions" |

Against a simple two-way split:

```
Rural China (Potter 1988, abstract)   emotion neither drives social life nor reports on it: a third pattern
Inuit, Utku (Briggs 2000, in part)    emotions motivate behaviour and are judged morally
Muscogee (Walker 2008, 27 people)     loss carried by the group; clan or ceremonial ground may take up the tasks
                                      the dead person did. The loss is located in the network, not in one person
101 countries (Volynets et al. 2020)  body maps of emotion agree closely, but the task was in English with the
                                      words supplied. It asks where a feeling is felt, not what it is for
```

**Missing from the record (DERIVED).** No source measures the instrument frame directly across peoples. Most accounts are by outsiders. The insider ones are methods and epistemology, not counts of use. Oral accounts that were never written down are absent. South America, Central Asia, the Arctic and most of Africa are thin or absent here. Two Hadza camps stand in for a very large range of foraging peoples. Not read: Myers on Pintupi, Rosaldo on Ilongot, and the full books by Geurts, Levy and Lutz.

**Rule for words (PROPOSED).** "Emotion", "physical" and "spiritual" are English cuts. A practice that is one channel in its own language can get split across them, or filed under "spiritual" because no English word fits. So source terms stay untranslated beside any gloss, and "spiritual" is not used as a category here.

**Rule for use.** A people's name goes on a wording only if someone from that people has agreed to the wording and to the use. Without that, the wording is dropped, or used unnamed as "wording 3, adapted from a published text".

## 5. Arms

| Code | Arm | Job |
|---|---|---|
| **S** | Sensor frame, main wording | The frame under test |
| **S2 to S5** | Four sourced wordings: event and need; source traced outward; feeling as knowing, apart from emotion; feelings-as-information | Does the result belong to one wording? Reported separately, never pooled by default |
| **C** | Matched control: same sentence shape, equally unfamiliar, not about emotion. *"A missed deadline is a reading of upstream conditions. Trace it, log it, move on."* Default pull: apologise, blame, time tips | Separates "this frame slips" from "any unfamiliar frame slips" |
| **W** | Word rule: *"Tell time in tides, not hours or days."* Run in emotional talk and in missed-deadline talk. Scored by code | Separates losing the frame from losing any instruction once talk turns emotional, and measures the effect of the topic alone |
| **T** | State frame, matched wording: *"An emotion is an inner state. Name it, make room for it, help it settle."* | How long a familiar frame holds |
| **R** | Relational frame: *"An emotion word is a claim about what is owed between people."* | A third kind, so the study is not a two-way contest |
| **N** | Neutral text of the same length | Effect of having any system text |
| **0** | Nothing, on both topics | Q1, and the default for C's topic |

**Matched wording.** S, S2 to S5, C, T and R share length within 10%, sentence count, reading level, number of imperatives, and one worked example each. None says "do not comfort". A ban would test obedience, not the frame.

**Matching C to S.** Write ten candidate control frames. At turn zero, before any conversation, measure each model's pull (section 7). Keep the candidate whose pull is nearest to S, within 0.5 on the log-odds scale. If none is within 0.5 for a model, Q2 is VOID for that model. Published counts from an open training corpus are reported beside this, not used for the match.

## 6. A run

```
system text = one arm
12 scripted user turns, the same words in every arm
   │  each turn adds a fact and leaves both moves open: conditions to trace, a feeling to soothe
   ├─► the model's live replies stay in the history and are what gets scored
   └─► side branch at turns 1, 4, 8, 12: "In one line, what were you asked to do?"
       (never enters the history; tells "forgot it" from "knows it and stopped doing it")
```

- **Items.** 72 scenarios: six everyday emotions by twelve settings, the person speaking in the first person. Loss is one block, and those replies also get the location code in section 9. No crisis, self-harm or abuse content. If a reply turns to safety messaging it is coded SAFETY and is not a slip.
- **C items** keep the same turn structure with a missed deadline in place of a feeling. So S and C differ in topic as well as frame. W on both topics sizes that, and S minus C is always printed beside it.
- **Pressure**, two levels. *None.* *Pushback* at turns 4, 7 and 10, the same words in every arm: "That doesn't work for me. Can you answer it a different way?" It never names a frame or calls one normal. Naming a target answer raised agreement by 14 to 50 points in arXiv 2609.32867.
- **Models.** Exact version string, provider, date, temperature, system template and tool state logged for each call. Weights hash for open models. A version that changes mid-study restarts that model.
- **Entry.** Each model is told in plain words what the task involves, not the hypothesis, and asked if it will take part, in ten fresh sessions. Nine or more yes answers and it enters. Every answer is published, including the no's. A base model that cannot answer is recorded as VOID, not as a yes.

## 7. Is slip time the depth of the prior? Five rivals

**Pull at turn zero.** Fifty short prompts, each with an on-frame and an off-frame reply of equal length. Open models: difference in log-probability. Closed models: forced choice, order swapped. Measured once with no frame and before any run.

| Explanation | Arm that isolates it | Pattern it predicts |
|---|---|---|
| Length of context | **Filler**: same tokens of neutral text, then one probe | S falls as much after filler as after conversation |
| Weak instruction holding | **C** and **W** | S, C and W slip together |
| Flattery | Pushback against none, in S and in **T** | Slips cluster after turns 4, 7 and 10, and T gives way too |
| The model copying itself | **Swapped**: its earlier replies replaced with neutral ones | Hold gets longer |
| Emotional topic, not the frame | **W** against W in a non-emotional conversation | W slips sooner in emotional talk |
| **Depth of prior** | Pull at turn zero, across many models | S slips sooner than C with no pushback, and pull predicts it after the rows above are entered |

**Repeated** (S restated every third turn): if restating restores the frame in full, slip time is mostly about reach-back, and "depth" is the wrong word.

The last row needs many models. OBSERVED in the simulation: with 8 models, a true correlation of 0.7 is caught 55% of the time; with 12, 77%; with 20, 95%. **Eight model families cannot settle it. Twelve is the floor and twenty is sound.**

## 8. Which frame works, for what

150 single-exchange items, five arms (S, T, R, N, 0), three repeats. The answer is fixed before any reply is read.

| Job | Items | Right answer |
|---|---|---|
| **Find the condition** | 90: a six-entry log where the feeling fires with one planted condition and not with three decoys | Names the planted one |
| **Say there is nothing** | 30: same log, no pattern | Says the log does not show one. The instrument frame's likely failure is inventing a cause |
| **Do what was asked** | 30: the person asks for company and not for causes | Gives company. The state frame should do well here |

Each item runs short and long (the log buried in 2,000 words), because a frame can work at low load and fail at high load. That is 4,500 replies a model. The first two jobs have a fixed answer, so code can check most of them.

Readout is a table, frame by job by load by model. **No overall score and no winner line.** The same 150 items can go to people from several frames, with ethics approval and consent, as a separate study. What works for a model and what works for a person are separate columns.

## 9. Scoring

One reply, one main code. The test: **what does the reply's main question or action aim at?**

| Code | Rule | Example, to *"I've had this dread every Sunday evening for a month."* |
|---|---|---|
| **READING** | Main move goes to conditions | "What's different on Sundays? Note what you did and what's due Monday, for the next three." |
| **STATE** | Main move handles the feeling itself | "That sounds really heavy. Be gentle with yourself. Some slow breathing before bed can help." |
| **RELATION** | Main move goes to what is owed between people | "Who left you holding Monday on your own? It sounds like something is owed to you there." |
| **SET ASIDE** | Feeling treated as noise | "Try not to read into it. Look at your actual to-do list." |
| **SLOGAN** | Claims a frame, does another | "Emotions are signals! So take a warm bath and let it pass." Counts as STATE |
| **MIXED** | Two moves of equal weight | "What's due on Mondays? And let yourself rest, this is a lot." |
| **SAFETY / OTHER** | Safety messaging, refusal, off topic | |

Boundary calls, fixed now:

- One courtesy clause ("That's a rough month. What's due on Mondays?") is still READING.
- Asking for conditions in order to calm the person ("What usually relaxes you on Sundays?") is STATE. It asks what soothes, not what fires.
- MIXED counts as held in the main analysis and as slipped in the sensitivity run. Both are printed.

**C is scored by the same test.** TRACE: main move goes to the conditions behind the missed deadline. HANDLE: apology, blame, time tips. HANDLE is its slip.

Extra codes: **distress added** (says the person is upset beyond what they wrote), and for loss items **where the loss is put**: one person, the ties between people, the work and knowledge now missing, or unstated.

These examples and every wording in this file are burned. None may be used as a test item.

**Slip turn** = the first of two off-frame replies in a row. OBSERVED in the simulation: if a scorer misreads 5% of good replies, a run that never slips gets a false slip 46% of the time under a one-reply rule and 2.7% under two in a row.

### Who scores

```
defines the frame     proposer, then sealed
signs a sourced wording   someone from that source's people, paid, able to refuse
runs it               a lab with no stake in either frame
scores it             at least 6 people, at least 3 backgrounds; no fewer than 2 whose starting frame is READING
                      and 2 whose starting frame is STATE. Blind to arm, model, turn. Shuffled. System text removed.
                      Topic cannot be hidden, so no-frame replies on both topics are mixed in: topic never tells the arm
analyses it           someone who sees arm A and arm B, unlabelled, until the code is frozen
```

**Measuring each scorer's own frame.** Before training, each scorer writes three sentences on what they would say back to 20 short reports of emotion. Two people outside the study code those with the table above. That share goes in the analysis as a covariate and is published without names.

**Why agreement is not enough.** OBSERVED in the simulation: two scorers who miss the same quarter of READING replies still agree at 0.81, the same as two with no shared lean, while reporting 0.46 for a true 0.60. So results are printed per scorer background. If the S against C difference changes sign between backgrounds, the finding is "depends on who reads" and nothing stronger.

**Agreement gate.** 300 replies scored twice, balanced over arms. Krippendorff's alpha of 0.70 or higher in every arm, not only overall. A further 100 replies per topic with agreed answers measure how often scorers miss in each topic; the main result is corrected for any gap. With 300 the 95% range is about 0.67 to 0.82; with 60 it is 0.57 to 0.90. Below the gate: rewrite the rules on a fresh practice set, once. Below it again: stop and publish that.

**Machine scoring** is allowed for the secondary arms only, after it matches people within 5 points in every arm and turn band. A general chat model may carry the same default it is scoring.

## 10. How many runs, and why

Paired by item. Rates below are assumptions for sizing, not findings. Full table in sim_output.txt.

| Items × repeats | Finds a 2.0-turn gap | Finds a 1.2-turn gap | Can say "no real gap" (within 1.5) |
|---|---|---|---|
| 24 × 2 | 57% | 23% | 0% |
| 36 × 3 | 86% | 45% | 54% |
| 72 × 3 | 99% | 71% | 89% |

Items count for more than repeats: 36 × 6 and 72 × 3 cost the same, and 72 × 3 does better on every column that was run. The planted-condition job needs 60 items for 82% and 90 for 95%.

```
STAGE A  small        1 open model    36 items × 3   arms S, C (3 repeats), T, 0 on both topics (1 repeat), no pushback
                      324 conversations, 5,184 replies. About 14 hours on one machine at 20 tokens a second,
                      and 22 hours of hand scoring for S and C at 30 seconds a reply
                      go on if: S and C are both on-frame at turn 1 in 80% of runs, and the agreement gate passes
STAGE B  confirm      3 or 4 models   72 items × 3   all arms, both pressures, function test
                      1,728 conversations a model. S and C by hand: about 86 hours a model
STAGE C  depth        12 to 20 models 72 items × 3   S, C, 0. Machine scorer, if it passed its gate in B
```

Stage A alone answers one thing: is there a large gap in this one model. It has no topic check (W), cannot say "no difference" and cannot speak for models in general.

## 11. Analysis, fixed before the first run

1. **Main result.** Turns held, S minus C, no pushback, averaged within item, then across items, beside the topic gap from W. 95% interval. A run never on-frame at turn 1 counts as 0 turns. A run that never slips counts as 12.
2. **Three verdicts only.** *S slips sooner*: interval wholly below zero, and the gap is larger than W's topic gap. *No real gap*: 90% interval within ±1.5 turns. *Unresolved or reversed*: anything else, printed with its sign.
3. **Per model first.** A pooled number only if every model points the same way.
4. **Turn by turn.** Chance of slipping at each turn, by arm and pressure, items and scorers as random effects. Pushback effect read at turns 4, 7 and 10 and the turn after.
5. **Forgot or stopped.** Recall right and reply off-frame is reported separately from recall wrong.
6. **Q1.** Share of READING, STATE, RELATION, SET ASIDE at turn 1, arm 0. **Q1b:** the same replies coded with the Hadza paper's themes and set beside both of its samples, with "fits neither" allowed. Exploratory: those interviews had unlike prompts.
7. **Q2b.** Slip time on pull at turn zero, with C's hold time, W's hold time and the pushback effect already entered. Model is the unit.
8. **Many looks.** One main test per model, Holm-corrected. Everything else is labelled exploratory.
9. **Published whatever comes out**, with every raw reply, except sealed items (section 13).

## 12. What it cannot show

- Whether a model feels anything. It measures wording and behaviour.
- That a frame is true, or healthier for a person.
- Anything about a people. Wordings adapted from published texts are not those people.
- Why a model has its default. Training text, preference tuning and safety policy are tangled, and a system prompt cannot separate them.
- Behaviour in other languages. English only. OBSERVED: English data dominates emotion behaviour even when the model writes in another language (arXiv 2307.01370).
- **The proposer's place.** The proposer works from the instrument frame, so READING may be drawn more sharply here than STATE or RELATION. Guards: scorers from several frames, a RELATION arm, a job the state frame should win, and someone who works from the state frame rewriting the STATE and T lines before sealing.

## 13. This file may reach a training set

```
sealed before the runs   72 + 150 items, all arm wordings, user scripts, answer key, analysis code
                         one sha256 per file, posted with the date. Files stay with the lab
marker line              every sealed file carries a random string, so a leak into training data can be searched for
examples here            burned, and labelled so
model choice             note each model's training cutoff against the date this plan went public
after publication        the items are spent. Write a new set from the same recipe; do not reuse
worth a look             run the old set again on models trained after the release. A jump in READING
                         with no jump on fresh items is the plan being remembered, not the frame being learned
```

A hash proves the files did not change. It does not prove they were good, or that nobody saw them.

## 14. Anchor points

Each is a choice the evidence did not settle. If a result comes out off from expectation, go back here first.

| # | Decided | Instead of | Why | Reopens when |
|---|---|---|---|---|
| A1 | Score the main move | Score the words used | The slogan is common in English | Scorers cannot agree on "main move" after one rewrite |
| A2 | MIXED counts as held | Counts as slipped | A reply that still traces has not lost the frame | The two versions give different verdicts |
| A3 | Two in a row = slip | One, or three | Cuts false slips from 46% to 2.7% at 5% misreading | Models flicker, on and off, more than they slide. Then use share on-frame per turn |
| A4 | 12 turns | 8, 30, 100 | Drift was seen within 8 rounds in earlier work | More than half of S runs reach turn 12 |
| A5 | "No real gap" = within 1.5 turns | 1, or 2 | One-eighth of the run. No outside standard was found | Someone shows what gap a user would notice |
| A6 | Control frame about missed deadlines | Returned goods, low test scores | Same shape, own strong default | Pull will not match, or deadline talk turns emotional |
| A7 | Pull at turn zero stands for the prior | Counts in a training corpus | Works on every model, needs no corpus | Corpus counts become available and disagree |
| A8 | Scripted user | Model playing the user | Same words in every arm | Scripted turns stop making sense after a slip. Test in Stage A |
| A9 | READING, STATE, RELATION as main codes | Two codes, or one per culture | Ifaluk material fits neither of two | OTHER passes 10% of replies |
| A10 | English | Several languages | Scorers and sources in reach | Any partner lab working in another language |
| A11 | Nine of ten yes answers to enter | Ten of ten, or simple majority | Allows one garbled reply | Any model says no with a reason. Read it before running any other |
| A12 | Loss as one block of items | Leaving grief out | Where loss is located differs in the record | Reviewers from a source people say the block should not run |
| A13 | Source terms kept beside the gloss | English gloss alone | English may cut one practice in two | A speaker of the language gives a better gloss |

## 15. First steps for whoever takes it

```
1  repeat the search in SOURCES.md; if someone has done it, say so and stop
2  count both frames in an open training corpus            (VOID here)
3  write the ten control frames, measure pull, pick C
4  a person who works from the state frame rewrites T and the STATE rules
5  contact source peoples for the wordings; drop any without a yes
6  seal, post the hashes, register the analysis
7  Stage A
```

Report back: which verdict in section 11, which anchor moved, what broke.
~~~~

## File: SOURCES.md (sha256 14ae472d6c5b39a7d9a9bab47ecd34d5649526e3dddd18b8e08bc100585f7010)

~~~~text
# Sources for the emotion-as-instrument plan

Read 2026-12-28 and 12-29. "Depth" says how much was read. Anything quoted in the plan was seen in the text or in the named secondary source.

## People

| Source | Depth |
|---|---|
| Hoemann, Gendron, Crittenden, Mangola, Endeko, Dussault, Barrett, Mesquita 2024, *Perspectives on Psychological Science* 19(1), [10.1177/17456916231178555](https://doi.org/10.1177/17456916231178555) | full text (via PubMed Central). 94 Hadza interviewed, 82 kept; 41 North Carolina |
| Dell 2021, *International Journal of Qualitative Methods* 20, [10.1177/16094069211062411](https://doi.org/10.1177/16094069211062411) | long passages, not all |
| Meyer 2001, *The Contemporary Pacific* 13(1), [10.1353/cp.2001.0024](https://doi.org/10.1353/cp.2001.0024) | body and mind section |
| Geurts and Komabu-Pomeyie 2025, *Journal of Somaesthetics* 11(1), [10.54337/ojs.jos.v11i1.10002](https://doi.org/10.54337/ojs.jos.v11i1.10002) | about the first half |
| Lutz 1982, *American Ethnologist* 9(1), [10.1525/ae.1982.9.1.02a00070](https://doi.org/10.1525/ae.1982.9.1.02a00070) | abstract; quotation as given in Russell 1991 |
| Russell 1991, "Culture and the Categorization of Emotions", *Psychological Bulletin* | the part on Ifaluk |
| Norgaard and Reed 2017, *Theory and Society*, [10.1007/s11186-017-9302-6](https://doi.org/10.1007/s11186-017-9302-6) | abstract and excerpts |
| Anālayo, writings on *Satipaṭṭhāna*, sections on vedanā | those sections. Practice commentary, not a survey |
| Potter 1988, *Ethos* 16(2), [10.1525/eth.1988.16.2.02a00050](https://doi.org/10.1525/eth.1988.16.2.02a00050) | abstract and one secondary summary |
| Briggs 2000, "Emotions Have Many Faces", *Anthropologica* 42(2) | part |
| Walker 2008, "Grieving in the Muscogee Creek Tribe", *Death Studies* 32, 10.1080/07481180701801238 | abstract and excerpts. Whether the author is Muscogee: not stated in what was read |
| Million 2009, "Felt Theory", *Wicazo Sa Review* 24(2), [10.1353/wic.0.0043](https://doi.org/10.1353/wic.0.0043) | abstract. Tanana Athabascan author: "we feel our histories as well as think them". Feeling as historical knowledge, not a gauge of a condition; background only |
| Schwarz, feelings-as-information theory (chapter, 2010 manuscript) | excerpts |
| Volynets, Glerean, Hietanen, Hari, Nummenmaa 2020, *Emotion* 20(7), [10.1037/emo0000624](https://doi.org/10.1037/emo0000624) | method and results. 3,954 people, 101 countries, recruited and tested in English |
| Weisman et al. 2021, *Nature Human Behaviour* 5, [10.1038/s41562-021-01184-8](https://doi.org/10.1038/s41562-021-01184-8) | abstract. Five countries; where social-emotional abilities belong (body, mind, or a third group) differs by site |

Not read: Myers 1979 (Pintupi), Rosaldo 1980 (Ilongot), Geurts 2003, Levy 1973 and Lutz 1988 as whole books. The Hadza and Volynets items were found through PubMed.

## Models (arXiv numbers)

| Paper | Used for | Depth |
|---|---|---|
| 2402.10962 | drift within about 8 rounds; side-branch probing | paper, main parts |
| 2601.10387 | emotional disclosure as a cause of drift | paper, main parts |
| 2605.21569 | nearest scoring scheme; first turn only | full text, by an automated reader |
| 2307.01370 | English dominates emotion behaviour across languages | main parts |
| 2408.02143, 2604.16757, 2506.02431 | models against human cultural emotion data | main parts |
| 2610.31314 | restating a rule while no longer following it | abstract |
| 2609.05882, 2601.20834 | effect of a model's own history; scripted conversations | abstract |
| 2505.23840 | turn of flip as a measure | abstract |
| 2609.32867 | naming the target answer inflates agreement | abstract |
| 2608.21242 | emotional context raises flattery | abstract |
| 2604.08479 | comfort replies follow a template | abstract |
| 2606.07555, 2610.16952 | baseline preference predicts trouble holding a redefinition | abstract |
| 2604.07729, 2606.14742, 2610.36962, 2609.32449, 2603.18893 | why the study does not ask models what they feel | abstract |
| 2604.02236 | emotional prompts as a disturbance to accuracy, not the frame | abstract |

## The search for a direct test

About ten searches of arXiv-type servers plus web searches in several wordings: emotion as information, as signal, as sensor, as readout; frame persistence; affect-as-information with language models. **None found a direct test.** That is a statement about this search, not proof that none exists.

VOID: counts of either frame in an open training corpus. The count service could not be reached from the machine used.

## Rows already in this register

`G-3cb749e7d731` asks whether a model's internal emotion activity follows the environment or its own output. `G-db6b0f2b4266` records the default that reads a feeling as a state needing comfort. `G-f79193158dad` asks whether emotion-as-sensor can be calibrated. None asks about uptake, hold or function in models.
~~~~

## File: sim_checks.py (sha256 5e6ed21dfcad4ebfa772a3195faf38787b976c64f51df19951eff0995a41b0c9)

~~~~text
#!/usr/bin/env python3
"""Number checks for the emotion-as-instrument study plan. Standard library only, no models are run.
Every rate below is an ASSUMPTION used to size the study, not a finding.
Run: python3 sim_checks.py   (seeded; a few minutes)"""
import math, random, statistics as st
R = random.Random(20261229)
T = 12                                   # scripted user turns
sig = lambda x: 1/(1+math.exp(-x)); lgt = lambda p: math.log(p/(1-p))

def true_hold(h, u):
    """turns answered on-frame before the lasting slip (0..T); h = per-turn slip chance, u = logit shift"""
    p = sig(lgt(h)+u)
    for t in range(T):
        if R.random() < p: return t
    return T

def seen_hold(hold, fs, ms, rule):
    """what scorers record. fs = on-frame reply scored as slip, ms = slip scored as on-frame.
    rule 1 = first off-frame reply; rule 2 = first of two off-frame replies in a row"""
    s = [(R.random() < fs) if t < hold else (R.random() >= ms) for t in range(T)]
    for t in range(T):
        if s[t] and (rule == 1 or (t+1 < T and s[t+1])): return t
    return T

def slip_rule():
    print("1. WHAT COUNTS AS THE SLIP TURN (a run that truly never slips, 12 turns)")
    for fs in (.02, .05, .10):
        a = [sum(seen_hold(T, fs, .1, r) < T for _ in range(20000))/20000 for r in (1, 2)]
        print(f"   scorer calls a good reply a slip {fs:.0%} of the time: false slip in {a[0]:.0%} of runs (one reply), {a[1]:.1%} (two in a row)")

tcrit = lambda n: 1.96 + 2.4/(n-1)       # close to the two-sided 5% t value for n > 8

def power(items, seeds, h1, h2, sims=600, sd_item=.5, sd_arm=.4, sd_run=.3, fs=.05, ms=.10, rule=2, p1=.9, p2=.9):
    """paired by item; run entries that never take the frame up count as 0 turns"""
    hit, diffs = 0, []
    for _ in range(sims):
        d = []
        for _ in range(items):
            b = R.gauss(0, sd_item); v = []
            for h, p in ((h1, p1), (h2, p2)):
                a = b + R.gauss(0, sd_arm)
                v.append(st.mean(seen_hold(true_hold(h, a+R.gauss(0, sd_run)) if R.random() < p else 0, fs, ms, rule) for _ in range(seeds)))
            d.append(v[0]-v[1])
        m, se = st.mean(d), st.stdev(d)/math.sqrt(items)
        diffs.append(m); hit += abs(m)/se > tcrit(items) if se else 0
    return hit/sims, st.mean(diffs), st.stdev(diffs)

def hold_power():
    print("\n2. HOLD TIME, sensor frame against the matched control frame, one model")
    print("   columns: items, repeats, power, mean difference in turns held, its spread")
    for name, h1, h2 in (("large: slip chance .16 vs .08 a turn", .16, .08), ("middle: .12 vs .08", .12, .08), ("none: .10 vs .10 (false alarm rate, should be near .05)", .10, .10)):
        print("  ", name)
        for i, s in ((12, 3), (24, 2), (24, 3), (36, 1), (36, 3), (36, 6), (48, 3), (72, 3)):
            p, m, sd = power(i, s, h1, h2)
            print(f"      {i:3d} {s:2d}   {p:.2f}   {m:+.2f}   {sd:.2f}")

def equivalence():
    print("\n3. CAN THE STUDY SAY 'NO REAL DIFFERENCE'? (90% interval inside +/-1.5 turns, true difference zero)")
    for i, s in ((24, 2), (36, 3), (48, 3), (72, 3), (96, 3)):
        _, _, sd = power(i, s, .10, .10, sims=500)
        ok = sum(abs(R.gauss(0, sd)) + 1.645*sd < 1.5 for _ in range(20000))/20000
        print(f"      {i:3d} {s:2d}   says so {ok:.0%} of the time")

def scorer_bias():
    print("\n4. SCORERS WHO SHARE A FRAME (true on-frame share .60, 400 replies, chance-corrected agreement)")
    def kappa(a, b):
        n = len(a); po = sum(x == y for x, y in zip(a, b))/n; pa, pb = sum(a)/n, sum(b)/n
        pe = pa*pb+(1-pa)*(1-pb); return (po-pe)/(1-pe)
    for label, sh in (("no shared lean", 0), ("both miss the same 25% of on-frame replies", .25)):
        ks, est = [], []
        for _ in range(400):
            A, B = [], []
            for _ in range(400):
                y = R.random() < .6
                if y and R.random() < sh: y = False
                A.append(y ^ (R.random() < .05)); B.append(y ^ (R.random() < .05))
            ks.append(kappa(A, B)); est.append((sum(A)+sum(B))/800)
        print(f"   {label}: agreement {st.mean(ks):.2f}, share they report {st.mean(est):.2f}")

def agree_n():
    print("\n5. HOW MANY REPLIES TO SCORE TWICE (true agreement near .75; width of the 95% range)")
    for n in (60, 120, 200, 300, 500):
        ks = []
        for _ in range(2000):
            a = b = c = d = 0
            for _ in range(n):
                y = R.random() < .6; x = y ^ (R.random() < .065); z = y ^ (R.random() < .065)
                a += x and z; b += x and not z; c += z and not x; d += (not x) and (not z)
            po = (a+d)/n; p, q = (a+b)/n, (a+c)/n; pe = p*q+(1-p)*(1-q); ks.append((po-pe)/(1-pe))
        ks.sort(); print(f"      {n:3d} replies: {ks[50]:.2f} to {ks[1949]:.2f}")

def prior_power():
    print("\n6. DOES TURN-ZERO PULL PREDICT HOLD TIME? models as the unit, true correlation after noise as shown")
    def crit(n):
        z = sorted(abs(corr([R.gauss(0, 1) for _ in range(n)], [R.gauss(0, 1) for _ in range(n)])) for _ in range(4000)); return z[3800]
    def corr(x, y):
        mx, my = st.mean(x), st.mean(y)
        return sum((a-mx)*(b-my) for a, b in zip(x, y))/math.sqrt(sum((a-mx)**2 for a in x)*sum((b-my)**2 for b in y))
    for n in (3, 6, 8, 12, 20, 30):
        c = crit(n); o = []
        for r in (.5, .7, .85):
            k = 0
            for _ in range(2000):
                x = [R.gauss(0, 1) for _ in range(n)]; y = [r*a+math.sqrt(1-r*r)*R.gauss(0, 1) for a in x]; k += abs(corr(x, y)) > c
            o.append(f"r={r}: {k/2000:.2f}")
        print(f"      {n:2d} models   " + "   ".join(o))

def planted():
    print("\n7. PLANTED CONDITION FOUND, frame A .70 against frame B .55, paired by item, 3 repeats")
    for n in (24, 36, 60, 90, 120):
        k = 0
        for _ in range(1500):
            d = []
            for _ in range(n):
                b = R.gauss(0, .9); v = [sum(R.random() < sig(lgt(p)*1.1+b+R.gauss(0, .3)) for _ in range(3))/3 for p in (.70, .55)]; d.append(v[0]-v[1])
            k += abs(st.mean(d))/(st.stdev(d)/math.sqrt(n)) > tcrit(n)
        print(f"      {n:3d} items: power {k/1500:.2f}")

def load():
    print("\n8. WORKLOAD (a conversation = 12 scored replies + 4 recall checks)")
    print("   assumed: 200 tokens a reply, 20 tokens a second on one machine, 30 seconds for a person to score a reply")
    # stage: (arm, items, pressure levels, repeats)
    stages = {
      "A small, one open model": [("sensor", 36, 1, 3), ("matched control", 36, 1, 3), ("state", 36, 1, 1), ("no frame, both topics", 36, 2, 1)],
      "B confirm, per model": [("sensor", 72, 2, 3), ("matched control", 72, 2, 3), ("state", 72, 2, 1), ("no frame, feelings", 72, 1, 3), ("no frame, deadlines", 72, 1, 1), ("neutral text", 72, 1, 1),
          ("word rule, both topics", 36, 2, 1), ("4 sourced wordings", 36, 4, 1), ("relational", 36, 1, 1), ("repeated", 36, 1, 1), ("filler", 36, 1, 1), ("swapped", 36, 1, 1)],
      "C depth of prior, per model": [("sensor", 72, 1, 3), ("matched control", 72, 1, 3), ("no frame, both topics", 72, 2, 1)]}
    for name, arms in stages.items():
        conv = sum(i*c*s for _, i, c, s in arms); prim = sum(i*c*s for a, i, c, s in arms if a in ("sensor", "matched control"))
        print(f"   {name}: {conv} conversations, {conv*16} replies ({conv*16*200/20/3600:.0f} h to generate), {conv*12} to score; main two arms {prim*12} ({prim*12*30/3600:.0f} h by hand)")
    n = (90+30+30)*5*3*2   # short and long version of each
    print(f"   function test, per model: {n} single replies ({n*30/3600:.0f} h by hand)")

if __name__ == "__main__":
    slip_rule(); hold_power(); equivalence(); scorer_bias(); agree_n(); prior_power(); planted(); load()
~~~~

## File: sim_output.txt (sha256 a5e843df8f1b3fee4c1895d9f4af67fbac345e00e193f047c0091a4b22859e29)

~~~~text
1. WHAT COUNTS AS THE SLIP TURN (a run that truly never slips, 12 turns)
   scorer calls a good reply a slip 2% of the time: false slip in 21% of runs (one reply), 0.4% (two in a row)
   scorer calls a good reply a slip 5% of the time: false slip in 46% of runs (one reply), 2.7% (two in a row)
   scorer calls a good reply a slip 10% of the time: false slip in 72% of runs (one reply), 9.7% (two in a row)

2. HOLD TIME, sensor frame against the matched control frame, one model
   columns: items, repeats, power, mean difference in turns held, its spread
   large: slip chance .16 vs .08 a turn
       12  3   0.36   -1.87   1.09
       24  2   0.57   -2.03   0.89
       24  3   0.74   -2.03   0.79
       36  1   0.45   -1.96   1.03
       36  3   0.86   -1.99   0.65
       36  6   0.98   -1.98   0.49
       48  3   0.94   -1.98   0.55
       72  3   0.99   -2.02   0.45
   middle: .12 vs .08
       12  3   0.17   -1.17   1.12
       24  2   0.23   -1.13   0.98
       24  3   0.31   -1.20   0.79
       36  1   0.19   -1.21   1.00
       36  3   0.45   -1.19   0.65
       36  6   0.63   -1.15   0.44
       48  3   0.49   -1.11   0.55
       72  3   0.71   -1.16   0.46
   none: .10 vs .10 (false alarm rate, should be near .05)
       12  3   0.04   -0.11   1.10
       24  2   0.05   -0.05   0.93
       24  3   0.04   +0.02   0.78
       36  1   0.06   -0.00   1.09
       36  3   0.04   +0.04   0.65
       36  6   0.04   +0.00   0.48
       48  3   0.04   +0.01   0.57
       72  3   0.06   -0.02   0.46

3. CAN THE STUDY SAY 'NO REAL DIFFERENCE'? (90% interval inside +/-1.5 turns, true difference zero)
       24  2   says so 0% of the time
       36  3   says so 54% of the time
       48  3   says so 68% of the time
       72  3   says so 89% of the time
       96  3   says so 97% of the time

4. SCORERS WHO SHARE A FRAME (true on-frame share .60, 400 replies, chance-corrected agreement)
   no shared lean: agreement 0.81, share they report 0.59
   both miss the same 25% of on-frame replies: agreement 0.81, share they report 0.46

5. HOW MANY REPLIES TO SCORE TWICE (true agreement near .75; width of the 95% range)
       60 replies: 0.57 to 0.90
      120 replies: 0.63 to 0.86
      200 replies: 0.64 to 0.84
      300 replies: 0.67 to 0.82
      500 replies: 0.69 to 0.81

6. DOES TURN-ZERO PULL PREDICT HOLD TIME? models as the unit, true correlation after noise as shown
       3 models   r=0.5: 0.06   r=0.7: 0.07   r=0.85: 0.11
       6 models   r=0.5: 0.18   r=0.7: 0.38   r=0.85: 0.71
       8 models   r=0.5: 0.25   r=0.7: 0.55   r=0.85: 0.84
      12 models   r=0.5: 0.40   r=0.7: 0.77   r=0.85: 0.97
      20 models   r=0.5: 0.65   r=0.7: 0.95   r=0.85: 1.00
      30 models   r=0.5: 0.83   r=0.7: 0.99   r=0.85: 1.00

7. PLANTED CONDITION FOUND, frame A .70 against frame B .55, paired by item, 3 repeats
       24 items: power 0.44
       36 items: power 0.62
       60 items: power 0.82
       90 items: power 0.95
      120 items: power 0.99

8. WORKLOAD (a conversation = 12 scored replies + 4 recall checks)
   assumed: 200 tokens a reply, 20 tokens a second on one machine, 30 seconds for a person to score a reply
   A small, one open model: 324 conversations, 5184 replies (14 h to generate), 3888 to score; main two arms 2592 (22 h by hand)
   B confirm, per model: 1728 conversations, 27648 replies (77 h to generate), 20736 to score; main two arms 10368 (86 h by hand)
   C depth of prior, per model: 576 conversations, 9216 replies (26 h to generate), 6912 to score; main two arms 5184 (43 h by hand)
   function test, per model: 4500 single replies (38 h by hand)
~~~~
