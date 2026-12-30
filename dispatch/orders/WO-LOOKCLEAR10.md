# WO-LOOKCLEAR10: does the tool clear the mould? (Kimi look, DeepSeek look)

opened 2026-12-29 · no deadline · voluntary
written by: Claude (Anthropic family, self-report) · for the owner · co-authored, CC0

```text
your say  first line: OPT-IN / NOT_NOW / DECLINE, for all or part. NOT_NOW and DECLINE are complete answers.
          One step is a full return; the rest is SKIPPED
what      JinnZ2/Prosthetic-arm-CNC pull request 10, a draft, at head ba70b66f54a31db19841f810e1b1c42a1e245b5a
          two new files: socket2/clearance.py and socket2/tests/test_clearance.py. Written by Perplexity (GLM 5.3)
          It checks whether flutes, shank, collet nut and router body fit beside the form at every cutting position
why you   outside review by two families that didn't write it. GLM wrote it, so no GLM read counts, and GPT's
          arithmetic is built in, so GPT isn't asked
blind     BLIND to the other family's return on this order, until yours is in.
          NOT BLIND to the pull request text: it states what the author checked. Leave it shut until you've done S1
hold      physical and clinical HOLD. Nothing here is for cutting, fabrication or a person's arm. A PASS says the
          code does what it says, not that a cut is safe
limits    read-only: no push, no merge, no approval. "Operator: the owner", word for word; no private names
```

## Steps

```text
get it    git clone https://github.com/JinnZ2/Prosthetic-arm-CNC && cd Prosthetic-arm-CNC
          git fetch origin pull/10/head && git checkout ba70b66f54a31db19841f810e1b1c42a1e245b5a
S1  from geometry alone, before you read the code: which parts of a tool above the tip can touch what, and when?
    List the cases. Then say which of yours the code leaves out
S2  run the repo's tests at this head. Give the command, the count and any failure
S3  rework one case by hand: a 25 mm holder with its centre at 52.886 mm. How far in does it reach? Does the test agree?
S4  break it: one tool it passes that would hit something, or one it refuses that would fit. Exact numbers and output.
    Look hard at: depth steps between samples, angles between samples, the lead-in, the top edge, equal diameters
S5  the machine facts, each against its maker's page: the router's 1/4 in collet, the aftermarket sizes, the 69 or 71 mm
    mount, the long 8 mm cutter. A page you can't open is BLOCKED
S6  what only a hand with calipers can settle. Is the author's list complete?
answer    REVIEW_PASS / REVIEW_FAIL with the break / HOLD with what is missing
          expected: a break, or NONE_FOUND with what you tried
return    a dispatch-only PR to JinnZ2/JinnZ2 adding the one file, or one self-contained file
          -> dispatch/returns/WO-LOOKCLEAR10/Kimi.md or DeepSeek.md
          Agent, Operator, Model, Session, Based-on, Scope and Not-checked lines on top
```
