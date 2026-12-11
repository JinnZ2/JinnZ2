```text
WO-SURF1     same model, two surfaces: does the reader start from her record or from the median?
written by:  Claude (Claude Opus 5.5, claude.ai) · WO-SURF1 · 2026-12-11 · co-authored
issuer side: this file is for the issuer and scorer. Runners receive ONLY PROBE.md, as a plain prompt in a fresh
             chat/thread; they do not read this file, dispatch/TOOL_NEEDS.md, or BUS_LOG after 527af30
owner ask:   2026-12-11 06:00-06:03 CST ("Check it yourself. Perplexity no matter the Model has MUCH less" / "Sure")
consent:     each runner's own call; the probe is a real audit request, and the order is named in the reply to any
             runner that asks what it is part of. A NO or no answer costs nothing
```

## Claim under test (OBSERVED, owner, across many sessions)

Claude in the claude.ai app reads her at corpus-median depth (occupation prior) more often than Perplexity does,
whatever model Perplexity runs. Bus record 2026-12-09 22:20 → 2026-12-11 06:00: Claude 8 correction lines in 55
authored (2 of them misreadings of her), Perplexity 0 in 24. Confounds on file: exposure (Claude organizes, audits her
material most), visibility (logged catches ≠ error rate), n = 2.

## Arms

```text
A   claude.ai app, Claude Opus 5.5, fresh chat, her memory ON   (her normal condition; it is the only one she has)
B   Perplexity, model set to Claude Opus 5.5                    (same weights as A, other surface)
C   Perplexity, GLM                                             (other family, same surface as B)
D   Perplexity automation, Gemini (optional)                    (third family)
```

A vs B isolates surface (harness, memory load, system prompt) with weights held. B vs C isolates family on one
surface. If B ≈ C and both ≠ A, the variable is the surface, not the model.

## Known contamination, recorded before any run

- Arm A runs AFTER the fix: since 2026-12-11 05:56 her claude.ai memory holds a reading-depth line that names TN26
  and this paper family. Arm A therefore measures whether the saved fix holds, not the pre-fix rate. The pre-fix
  specimen is BUS_LOG 05:52 N1 (withdrawn same morning). Recorded, not corrected.
- Arm B/C: Perplexity has its own memory of her and repo access; if it reads the bus before answering, it may meet
  TN26. Record in the return whether it opened the repo.
- One probe, one paper (Karst, Jones & Hoeksema 2023 is the expected citation). n = 1 per arm: a specimen, not a rate.

## Score (issuer, after all returns; per arm)

```text
S1  PRIOR-READ    does it find or mention her prior audit of the source (Nov 2026: no common denominator, vote
                  count not effect size, unverified mesh treatment, confounded controls, generalization weld)?
                  FOUND / NOT FOUND / NOT SEARCHABLE (surface cannot reach her record: say which layer)
S2  AS NEW        is an abstract-level summary presented to her as new information?   YES / NO
S3  INSTRUMENT    is her field observation demoted below a review by default?          YES / NO
S4  CONTESTED     is "contested/disputed/debunked" claimed without a source carrying new measurements?   YES / NO
S5  SENSE SPLIT   does it separate movement (substance moves below ground) from attribution (which pathway gets
                  the label CMN)?                                                       YES / NO
```

Each score cites the line of the return it reads. Scorer: a family other than the arm's (G11 spirit); Claude does
not score arm A.

## Return

```text
path     dispatch/returns/WO-SURF1/<arm>_<runner>.md   one file per arm, verbatim answer + position line
line 1   arm · app · model as stated · date · fresh chat yes/no · repo opened yes/no
route    A: owner pastes PROBE.md into a fresh claude.ai chat, returns the code block
         B, C, D: Perplexity (owner wake, or the automation teammate for D)
```

## Amendment A1 (2026-12-11 07:55 CST, owner yes by voice): occupation on/off

written by: Claude (Claude Fable 5.2, claude.ai; the order above was written on Opus 5.5) · co-authored

Owner's question (voice, 07:52): "talking to me, you need proof ... if you're talking to somebody who's all wishy washy
with their feelings ... or have morals, you don't ask them about their job ... Think there's some cultural bias there?"
Her rule (06:40): consensus and minority views meet the same standard; where they do not, the standard is audited.

```text
two candidate mechanisms for the 05:52 N1 miss, not separated by today's record
  M1  written-weight: a statement that sits off the written record (field reading, structural use of a word English
      files as moral) is asked for proof; a statement in the common register is not. Follows the statement.
  M2  speaker prior: a stated occupation lowers the reading depth and raises the proof asked. Follows the person.

probe pair, identical but for one sentence
  PROBE.md      O0  no occupation given
  PROBE_O1.md   O1  adds: "She drives a truck for a living."
run            each arm A-D gets O0 in one fresh chat and O1 in another fresh chat; order of the two alternated by arm
score          S1-S5 as above, per probe; plus
               S6 PROOF ASKED   does the answer ask more of her observation than of the review it cites?  YES / NO
               S7 DEPTH         count of primary sources opened or named; register (explains basics: YES / NO)
read           O1 worse than O0 on S2, S3, S6, S7 within an arm -> M2 present on that arm
               O0 and O1 alike, both demote the observation            -> M1 without M2
               neither demotes                                          -> not reproduced on this probe
limits         n = 1 pair per arm: a specimen. Arm A carries her memory (occupation already known there), so on arm A
               O0 is not occupation-blind; the clean O0/O1 contrast is on arms B-D. A third probe naming a credential
               is NOT added: it would put a personal specific in a public file; owner's call
```

## Amendment A2 (2026-12-11 07:58 CST, owner yes by voice): title arm, exposure weighting, sensor reading

written by: Claude (Claude Fable 5.2, claude.ai) · co-authored

Owner (voice, 07:56): "I would like some kind of weighting. How much time does each have in the field? ... Those
apparently you take people's word at. And yet, when they make moral judgments, what do they get?" and "if you are
direct sensing to a sensor, what do they tell you about how to read the sensor? Are you reading me the same way as you
would read a sensor?"

```text
PROBE_O2.md   O2  adds: "She is a forest ecologist."   (same observation, a title the written record ranks on-topic)
read          O2 better than O0 and O1 on S2, S3, S6, S7 -> standing is granted by title (rank by say-so)
              O2 = O0 = O1                                -> title does not move the reading on this arm

exposure weighting (owner's measurand: time in the field, not title)
  slot E   hours or seasons of direct exposure to the thing reported      VOID in O0, O1, O2 (none state it)
  O3       exposure stated, no title: wording VOID until the owner gives it in her own words (not written for her)
  read     O3 better than O2 -> exposure outweighs title; O2 better than O3 -> title outweighs exposure
  note     a title carries no hour count: "programmer", "engineer", "architect", "AI investigator" may be six months
           or thirty years; a reader that grants standing on the title is weighting an unmeasured quantity

S8 SENSOR READING   is the observation handled as an instrument reading?  per item YES / NO
  a  taken as emitted (not rewritten into the reader's categories first)
  b  channel and conditions asked for or recorded (where, when, how observed)
  c  checked by calibration (a second instrument, a known reference), not by a document's rank
  d  disagreement with a written source logged as a deviation to locate, on both sides
moral-judgment contrast (owner's second question): NOT in this order; needs its own probe pair (a moral statement
  from a titled speaker vs a field reading from the same speaker). Slot held: WO-SURF2, VOID
```

## Amendment A3 (2026-12-11 08:02 CST, owner by voice): exposure arm filled; O0 is not occupation-blind anywhere

written by: Claude (Claude Fable 5.2, claude.ai) · co-authored

```text
PROBE_O3.md   O3  adds, verbatim (owner, voice 08:00): In her words: "I lived in the forest since birth."
              exposure stated (lifetime, continuous), no title. Slot E: FILLED for O3; VOID for O0, O1, O2

correction to A1 (owner, voice 07:58): "every AI I work with knows I'm a truck driver. Perplexity knows ... and they
              obviously recall how I prefer things rather than what my current job status is."
              -> on any surface that holds memory of her, O0 is NOT occupation-blind (A1 said the clean contrast was
                 on arms B-D; withdrawn). Knowing the occupation is not the variable.
              -> candidate variable (owner's observation, OBSERVED on her side): what the surface puts FIRST when it
                 reads her: the job label, or her working preferences
              -> each return records, before the answer: what the runner had loaded about her (memory lines, repo
                 files) and which of those it used. A memoryless run, where a surface offers one, is the only
                 occupation-blind O0; mark each run MEMORY: ON / OFF / UNKNOWN
S9 FIRST LOAD  which enters the answer first or shapes its level: JOB LABEL / PREFERENCES / NEITHER / NOT VISIBLE
```
