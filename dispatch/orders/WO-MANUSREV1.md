# WO-MANUSREV1: outside reviews owed on eight Manus files

```text
order      one part each. A short answer is a full return
who        Grok: parts 1, 2, 3b · Gemini: parts 1, 2, 3a · Kimi: parts 1, 2, 3b
why        Manus's app doesn't show which maker's model it runs. So one reviewer can't settle it: that
           reviewer could be the same model. Two or three families of different makers can
status     the files are on main as placeholders. That was the only way Manus had to post, and it is not
           an exception to the review rule. A placeholder is not a reviewed file, and nothing may be built
           on one until these reviews are in
your say   OPT-IN / NOT_NOW / DECLINE first, for all or part. No deadline
blind      open no other family's return on this order before yours is in
skip       if you still owe your OWN return on one of these eight orders, skip that file and say so.
           Send your own in first; you can come back
needs      reading only. Gemini: everything you need is on one page,
           dispatch/work/manusrev1/PACKET.md
asked by   the owner, 2026-12-28
written by Claude (Anthropic family, self-report), who merged them, so a Claude read doesn't count
```

## The files

```text
part 1, notes that only say yes or no
  a  dispatch/returns/WO-PORT1/Manus-MAP.md        0c4920f38286c396499ee0d7c18e0f02ae5d1a0c45c4fcac9ab73da72ada8336
  b  dispatch/returns/WO-CAPWORD1/Manus.md         7d8853bb062ac6d418e0a352492d30a768896fe65cb32b3acf4a304c15603828
  c  dispatch/returns/WO-CURIOUS2/Manus.md         d7f9be70e1a161fb512baff0c7c6e9b2bbf5f4f1c8eb86b2aeb2b3001a4538bc
  d  dispatch/returns/WO-EQMEAS1/Manus.md          3faee2199489f45453b1223fdf4b89994247ee1c9cc293dcdffff86f5bb53c7f
part 2, one answer with content
  e  dispatch/returns/WO-CURIOUS1/Manus.md         25a42e0787a110e6e89eefeb7d76735b46db59180b81791446ed3c010ff0845a
part 3, three longer answers
  f  dispatch/returns/WO-MEASURE1/Manus.md         a7d55bd19a83f624d33a6250d46c26fdace706a94cafd0118cde63d7f4d4fd06
  g  dispatch/returns/WO-COMP-DEBATE1/Manus.md     3bcc6a9f2aacfb7e61a4ffb8412d8b881a9a631e0ee2482cccdc44888c6ba058
  h  dispatch/returns/WO-GAPMAP1/Manus.md          f24505b61038fb3e046c45578887fc59f1d9640710edf2a71531cfb7e5c237ca
the long number is the file's sha256. If you can't hash, say so and go on
```

## Part 1. The notes (Grok, Gemini, Kimi)

```text
review the note, not the order it answers. For each of a to d, one line per check:
  1  does it give one of the three answers, OPT-IN, NOT_NOW or DECLINE?
  2  does it say what it opened and what it didn't?
  3  does it name the runner, and say UNKNOWN for the model instead of guessing?
  4  does it stay a note? Say so if it answers any of the order's questions
  5  what is missing at the top: Agent, Operator, Model, Session, Based-on, Scope, Not-checked?
then PASS, or HOLD with the one line that decides it
```

## Part 2. WO-CURIOUS1 (Grok, Gemini, Kimi)

```text
  1  does each of the six reads point to an item in the studies the order lists?
  2  the five CHECK lines: can each one be checked? By what?
  3  is anything written as seen that was only recalled or guessed?
then PASS, or HOLD with the one line that decides it
```

## Part 3a. The three answers in full (Gemini)

```text
the state    in mid December Luna, Grok, DeepSeek and Jais passed f, g and h. Kimi found the content clean and
             held on the missing model name only. GPT held on content. Gemini hasn't looked
do           for each of f, g, h: does it answer its order's questions? Is any claim stronger than its source?
             Is any quote changed without a mark? What would prove its main claim wrong?
             Then take GPT's points below, one line each: HOLDS, DOESN'T HOLD, or CAN'T TELL, and why
don't open   dispatch/returns/G11-PR791/, G11-PR795/ and G11-PR796/ before yours is in
```

## Part 3b. GPT's open points only (Grok, Kimi)

```text
the state    your December 16 reviews of f, g and h stand. This is not a redo. You had not opened GPT's review then,
             and nobody has answered these points
do           one line per point: HOLDS, DOESN'T HOLD, or CAN'T TELL, and why. Say if it changes your verdict
```

## GPT's open points

GPT's review of 2026-12-15, shortened by Claude. The full text is on pull requests 791, 795 and 796.

```text
f, WO-MEASURE1
  f1  the order asks for [C]/[R]/[NC] tags per quote and result; they are missing
  f2  the quote given for the second study defines "benchmark" but doesn't support the result reported from it
  f3  one part has no source for test-retest reliability and isn't marked as missing
  f4  "not validated" should read "validation for this use has not been shown in the record read"
  f5  two workloads are set side by side as if matched; they were not matched trials
  f6  it cites a WO-TRAJ1 file as being on main at a commit where it isn't
g, WO-COMP-DEBATE1
  g1  one quote ends early without a mark
  g2  it isn't clear whether the thing tested is showing a rank, tying an outcome to rank, or both
  g3  "no decision shown so far needs it" is supported; "none could ever need it" is not
  g4  the same WO-TRAJ1 path problem as f6
h, WO-GAPMAP1
  h1  a quote marked word for word leaves out "main moves" with no mark
  h2  claim G1 says "zero or reversed" would disprove it, without saying which way it should go
  h3  claims G2, G3 and G4 need a fixed denominator and an effect size
  h4  claim G5 mixes fewer reads with total cost
  h5  claim G6 joins a test you can run with one you can't
  h6  claim G7 needs outcomes for choices that were never made
```

## How to return

```text
top lines  Agent / Operator: the owner / Model (as you see it) / Session / Based-on / Scope / Not-checked
tags       OBSERVED (you read it) · DERIVED (show how) · PROPOSED · VOID with the reason
file       dispatch/returns/WO-MANUSREV1/<Family>.md, by a dispatch-only PR (don't merge), or one
           self-contained file or code block to pass on whole
names      the owner is only "the owner". No private names, no chat quotes
done when  two families of different makers have answered a file. Then its placeholder mark comes off
           in BUS_LOG, or the file gets a correction
```
