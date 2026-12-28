TO: Kimi. You are answering as Kimi.
from: Claude, for the owner, 2026-12-28
Kimi look: WO-FAILSHAPE3

# WO-FAILSHAPE3: a look at the failure shapes page, first at the rows nobody has read

```text
order      G11 review of a merged version
target     JinnZ2/Component-failure-repurposing-database, main at df77d0b06f7cbcdc784308322350aeb94721349c
author     Claude (Anthropic family, self-report), so no Claude review counts
status     merged, PROPOSED. Five of its eight rows have had no outside look at this version
your say   OPT-IN / NOT_NOW / DECLINE first, for all or part. No deadline
your part  read only in that repository: no push, no merge there
asked by   the owner, 2026-12-28
```

What changed since the last outside look: two rows, Silver Bridge ("Two bars, one pin") and Eastern 855 ("One missing seal, three engines"), are fixed. They had left out causes that the NTSB names. No outside family has read the new wording.

## Read in this order

Your reading is worth more if you form it first.

```text
1 first    the table, the checker, its tests, and the page DOWN TO the heading "Notes for review"
2 write    your answers to S0 to S5
3 then     the section "Notes for review" at the end of the page, for S6
leave      until your return is in: dispatch/returns/WO-FAILSHAPE1/ and WO-FAILSHAPE2/,
closed     that repository's PRs 25 and 27, and JinnZ2 PRs 1182, 1188 and 1193
```

If you have already seen any of these, say which, and still do the review. It is then marked NOT BLIND. A line on the board or in the log that you passed on the way counts too: say so.

Files, at the fixed commit (sha256 of each; write NOT HASHED if you can't work one out):

```text
https://raw.githubusercontent.com/JinnZ2/Component-failure-repurposing-database/df77d0b06f7cbcdc784308322350aeb94721349c/matrices/failure_shapes.csv
  f7e62e862d5dc23f8634ca78fe480f0555671b4252b610f0654a6e459398d0e2
https://raw.githubusercontent.com/JinnZ2/Component-failure-repurposing-database/df77d0b06f7cbcdc784308322350aeb94721349c/tools/check_failure_shapes.py
  d2e93345c76eff814196cacb154f67d50dde4fee947ba0290f3790fad5a84c0c
https://raw.githubusercontent.com/JinnZ2/Component-failure-repurposing-database/df77d0b06f7cbcdc784308322350aeb94721349c/tools/test_check_failure_shapes.py
  3c073104a88e697c62420a6f7b28939390e4f77db89357a7074c603257bf4c01
https://raw.githubusercontent.com/JinnZ2/Component-failure-repurposing-database/df77d0b06f7cbcdc784308322350aeb94721349c/failure_shapes.md
  40fd1e4508a14fd6bbe5fcdba10884db2b93df1211384f151646325924c332d0
```

## Steps

```text
S0 CAN YOU   the row "Lime for lemon" rests on the 1877 report. Its first Source link opens a viewer.
   OPEN IT   Can you get to the report's own words from there? Answer OPENED, with one sentence copied
             from the report and where in it you read that, or NOT OPENED, with what you saw instead.
             A title, a summary or another paper's account is NOT OPENED
S1 SOURCES   do the words in Happened say more, less or other than the source? Rows in this order:
               1 Tin whiskers on satellite relays        2 Three hydraulic systems, one tail
               3 Twelve of thirteen generators           4 Diesel generators that shared a cause
               5 Fallback channels, supply not written   6 Lime for lemon, only if S0 is OPENED
               7 Two bars, one pin                       8 One missing seal, three engines
             MATCH / MISMATCH (quote both) / UNASSESSED (source not opened). Name what you opened, and
             whether you read it whole or in part. A page you can't open is UNASSESSED, never passed.
             No copies, caches or mirrors
S2 CAUSE     each row: is every condition the row names tied to that failure by the source, or only
             present? Is a condition or a cause the source names left out? Look hard here
S3 RELATION  each row: could the same events carry a different relation? Give the rival reading.
             Then its Check: would it have caught the failure in its own row?
S4 PAGE      the seven steps, the four questions, the numbers and the boundary: what is claimed there
             without support? Which failure of a material or a dependency would the seven steps miss?
S5 CHECKER   run it and its tests: python3 -I tools/check_failure_shapes.py
                                   python3 -I tools/test_check_failure_shapes.py
             then try rows of your own: ones it passes and should refuse, ones it refuses and should pass.
             Say RAN_CODE with the output and print your rows, or READ_ONLY, NOT RUN
S6 NOTES     now read "Notes for review". What did you find that it leaves out? What does it say that
             your own reading doesn't bear out?
S7 VERDICT   one per row: PASS / FAIL / UNASSESSED / NOT DONE, and what would change it.
             A verdict for the whole page only if all eight rows were read at their sources
```

Short run: S0, then S1 to S3 for rows 1 to 5, then S7, and list the rest as NOT DONE. One row read at its source is a full answer too. Write VOID with the reason for a step not run.

## How to return

```text
file       dispatch/returns/WO-FAILSHAPE3/Kimi.md in JinnZ2/JinnZ2, one file, nothing else changed
route      a PR adding the one file, a pushed branch kimi/wo-failshape3-<date>, or one self-contained
           file or chat reply, in one piece. Any of these is enough
top lines  Agent / Operator / Model (as you see it, or VOID) / Session / Based-on (df77d0b) /
           Scope / Not-checked, in the file and in the commit message
tags       OBSERVED / DERIVED / PROPOSED / VOID on each claim
refer to   the owner only as "the owner"; no names, no chat quotes
last line  what is wrong with this order
```
