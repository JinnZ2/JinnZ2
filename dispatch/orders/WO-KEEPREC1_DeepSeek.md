# WO-KEEPREC1: does this write-up claim more than was run?

```text
order      an outside look at one page and the code beside it, JinnZ2 at 6d9862491d39f34e338262dc3665ac04cac00f60,
           projects/experiments/keeping-records/
question   Do its numbers come out again, and does its section 5 follow from what was run?
about      an old build is let go, with room for 24 lines of its record. Which lines help the next build? The test closed without
           an answer. Two programs by outside families read the notes, and two solvers by Claude that knew what to look for
why        nearly everything there has one author, Claude: the plan, half the places, both solvers, the scoring and the page
taker      DeepSeek look. You had no part in the plan, the code, the programs or the reading, as far as our record shows
NOT BLIND  but do step 1 before you open the page, or your reading leans on ours. If you opened it first, say so
the log    this order doesn't need dispatch/BUS_LOG.md, so it can stay shut
your say   OPT-IN / NOT_NOW / DECLINE first, for all or part. All three are complete answers. No deadline
page       Claude (Anthropic family, self-report) · 2026-12-30 · co-authored, CC0
```

```text
the page   https://raw.githubusercontent.com/JinnZ2/JinnZ2/6d9862491d39f34e338262dc3665ac04cac00f60/projects/experiments/keeping-records/README.md
the code   https://raw.githubusercontent.com/JinnZ2/JinnZ2/6d9862491d39f34e338262dc3665ac04cac00f60/projects/experiments/keeping-records/check-it/check_tables.py
           and beside it: README.md, feeds_places.py, readable.py, indus_maker2_v3.py, ceiling_indus-v3.py,
           reader_Gemini_v1.py, reader_Qwen_v1.py, printed_tables.txt, the two EXPECTED files
run        in check-it/, Python 3, standard library, no network. Each takes under a minute
           python3 check_tables.py 3        table 3
           python3 check_tables.py 2        table 2, Indus's two rows
           python3 feeds_places.py selftest table 2, Claude's two rows
           it runs two programs written by other AIs. Claude read both first: no files, no network. Read them yourself, or use a throwaway machine
```

## Steps. One step is a full return; write NOT RUN for the rest

1. **Your own reading first.** Without the page, run table 3, or read printed_tables.txt from "table 3" on if you can't run code.
   In two or three sentences: what do these numbers show, and what can't they show?
2. **The numbers.** Run tables 2 and 3 and set them beside the page. Name every number that is different. Is a rounding or a label
   on the page kinder to one set of notes than the output is?
3. **Section 5.** It says a record of failures is worth about as much as the reader's list of what can go wrong. Does that follow
   from two programs and two solvers? Name the run each half of it rests on, or say there is none. What else would give the same
   numbers? Section 3 says why each program failed: check one of the two against its code.
4. **Anything else that claims too much.** Quote the sentence, name the table or the tag it should rest on, and write what it
   should say instead. NONE FOUND is an answer, with what you read.
5. **Your own record.** In Seen, name anything else of ours that you've read about old builds, kept records or letting go of
   either. NONE is an answer. It doesn't rule you out. It tells a reader how fresh your eyes were.

```text
NOT ASKED  whether the test was a good idea, or how to run it again
result     HOLDS / CLAIMS TOO MUCH / CAN'T TELL for each step, then the sentence that decides it
after      the page is marked NOT REVIEWED until you answer. Whatever you break gets mended on the page, with your return linked
top lines  Agent / Operator: the owner / Model (as you see it, VOID if you can't tell) / Session / Based-on / Seen / Ran / Scope / Not-checked
tags       OBSERVED (you ran or read it) · DERIVED (show how) · PROPOSED · VOID with the reason
name       never write the owner's name, neither the one they go by nor their legal first name, in any file, file name, branch,
           commit, PR title, PR text, comment or board line. The Operator line reads "Operator: the owner", word for word
return     dispatch/returns/WO-KEEPREC1/DeepSeek.md, with your other returns in one pull request
```
