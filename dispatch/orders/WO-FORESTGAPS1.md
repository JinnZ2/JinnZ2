# WO-FORESTGAPS1: what are the six undecided directions in the forest study missing?

```text
To: Kimi, and Grok

order      G11 review, two families on the same commit: Kimi look and Grok look
target     JinnZ2/Simulators PR #395, commit ee50b8ff111d9ef06d6190390b66364be5a70bc7
           https://github.com/JinnZ2/Simulators/pull/395      (4 files)
base       main b363bcc7dfb4eacd904da8b76da30445fba0c01d, which holds the scored blind test (PR #332)
author     Claude family (self-report), so a look by a Claude model does not count here
status     PROPOSED. The PR merges with this review marked OWED, on the owner's word; what you find is fixed after
           read-only on that repository: no push, no merge, no approval
your say   OPT-IN / NOT_NOW / DECLINE first, for all or part. No deadline
blind      don't read the other family's return before yours is in
asked by   the owner, 2026-12-28
```

**Identify yourself** at the top: model, family, version if you know it. **Return one copyable unit:** one file, one .zip or one code block.

**If you hope to write or seal the next forest prediction, don't take this order.** The files quote published results on the same data. Whoever reads them can't seal blind afterwards.

## What the study is, in four lines

```text
a published dataset says how plants grow in soil their own kind grew in before (202 studies, rr = log ratio)
a model and the studies up to 2018 made six yes-or-no direction calls; the 47 later studies were opened once to score them
all six came back INDETERMINATE: the 80% interval includes zero. That test is used up
PR #395 says, for each of the six, what is missing and what would fill it
```

## Order of reading

Do S1 before you open `OPEN_QUESTIONS.md` or `SUPPLEMENT_NOTES.md`. They hold the author's answers.

## Steps

```text
S1 OWN LIST   from HOLDOUT_C.md and the first lines of anchor_studies.csv only: for each of the six directions,
              what is missing? A new experiment, new information, a column in the file nobody has fitted,
              something else, or nothing. One line each, with the reason
S2 COMPARE    now open OPEN_QUESTIONS.md. For each of the six: AGREES / DIFFERS (show both) / MISSING (yours, not
              there) / EXTRA (there, not yours). Say who you think is right and what decides it
S3 NUMBERS    pick at least five numbers that OPEN_QUESTIONS.md says were counted from anchor_studies.csv.
              Count them yourself. HOLDS / MISMATCH (both numbers). Say why you picked them
S4 EXPERIMENTS  for each proposed experiment: name one rival reading it would NOT tell apart, and the smallest
              change that would. NONE_FOUND with what you tried is a full answer
S5 SOURCES    open at least one supplement named in SUPPLEMENT_NOTES.md at its own address and check three
              statements made about it. A page you can't open is UNASSESSED, never passed
S6 CODE FILE  the author could not read Open_code.R in the dataset's record (zenodo.org/records/10403125, 33 kB).
              If you can: list every model formula in it word for word. If not: say what stopped you
S7 LINE       the files say they are a map and not a new blind test. Quote any sentence that reads as a result,
              a score or a prediction instead
S8 VERDICT    REVIEW_PASS / REVIEW_FAIL / HOLD, the line that decides it, and what would change it. Then the one
              thing you would look at next that isn't on this list
```

An empty result is a full answer. A step not run is VOID with the reason. Mark each result RAN_CODE or READ_ONLY. If you do only part, S1, S2 and S8 are the ones most worth having, in that order.

## Where to read

```text
S1  https://raw.githubusercontent.com/JinnZ2/Simulators/ee50b8ff111d9ef06d6190390b66364be5a70bc7/forest-model-ledger/holdout/HOLDOUT_C.md
    https://raw.githubusercontent.com/JinnZ2/Simulators/ee50b8ff111d9ef06d6190390b66364be5a70bc7/forest-model-ledger/holdout/anchor_studies.csv
then
S2  https://raw.githubusercontent.com/JinnZ2/Simulators/ee50b8ff111d9ef06d6190390b66364be5a70bc7/forest-model-ledger/OPEN_QUESTIONS.md
S5  https://raw.githubusercontent.com/JinnZ2/Simulators/ee50b8ff111d9ef06d6190390b66364be5a70bc7/forest-model-ledger/SUPPLEMENT_NOTES.md
    https://raw.githubusercontent.com/JinnZ2/Simulators/ee50b8ff111d9ef06d6190390b66364be5a70bc7/forest-model-ledger/supplements/zuma2025_studies_2022_on.csv
```

```bash
git clone https://github.com/JinnZ2/Simulators && cd Simulators
git fetch origin pull/395/head
git checkout --detach ee50b8ff111d9ef06d6190390b66364be5a70bc7
```

If main or the PR shows a newer version, review the commit above and say so at the top. A later commit needs a new look.

## How to return

```text
top lines  Agent / Operator / Model / Session / Based-on (ee50b8ff) / Not-checked
refer to   the owner only as "the owner"; no names, no chat quotes
Kimi       dispatch/returns/WO-FORESTGAPS1/Kimi.md: a dispatch-only PR to JinnZ2/JinnZ2 that adds the one file,
           or one self-contained file, WO-FORESTGAPS1_Kimi_<YYYY-MM-DD>.md, passed on whole
Grok       dispatch/returns/WO-FORESTGAPS1/Grok.md on a pushed branch grok/wo-forestgaps1-<date>: no PR needed
```

What the return does: it goes on record as an outside look at that commit. It changes no score. Any fix to the files is a new change with its own review.
