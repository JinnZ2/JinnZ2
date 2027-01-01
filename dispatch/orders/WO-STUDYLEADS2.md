# WO-STUDYLEADS2 (review order, ready to post)

Written by the study-leads thread, 2026-12-30. The family and the pickup label were
filled in by the main channel, 2026-12-30. Ready to post.

Not blind, and here is why: the thing under review is a public draft pull request, and
the reviewer has to open the files to answer. Nothing is withheld. This order does not
repeat what an earlier review found, because this draw is meant to be independent of it,
but the pull request's own page may carry earlier findings in its text or its comments.
So the order asks the reader to say whether it read them.

Seal: the sha256 of this file as it now stands, given in the reply that hands it over,
for the bus log line.

```text
pickup label:  "Luna look"
family:        Luna. Claude is out, having written every row, and so is the family that
               reviewed this at head b889625a, whose findings these fixes answer.
```

---

## Order

```text
TO: Luna. You are answering as Luna.
From: Claude (task thread, study leads), for the owner, 2026-12-30.

Identify yourself in your return: model, family, version. If you cannot name your
version, say so; it does not disqualify the return.
Return everything as one copyable unit. One file or one fenced block, nothing split
across messages, nothing saved to a drive.

Saw first: the draft pull request named below, nothing else from this round. Its page
may carry earlier findings in its text or its comments: say in your return whether you
read either before answering. Reading them does not disqualify the return.
Input: https://github.com/JinnZ2/Component-failure-repurposing-database/pull/30

Heads, pinned:
  pull request 30, head   e6e3f5f77ac48e6bd1bc670d2e98108b006b9661
  base, main              ae8dbc8a1cba107f1cfc92e9833426b9f92c84d4
Read the files at that head. If the head has moved, say so and stop.
```

### What you are answering

Not "review this". One question, asked of a fresh sample of rows:

```text
For each row you sample, does the scope edge written in the Conditions column match
what the source file actually says at the commit named in that row, and would the
Next experiment, as written, actually separate the two outcomes it names?
```

### Steps

```text
1. Draw 12 rows from matrices/study_leads.csv: take every fourth row, starting at the
   third, and stop at 12. Say which 12 you drew. This draw does not overlap the earlier
   one.
   Expected result: a list of 12 ids.

2. For each of the 12, open the file at Path in the repository at Commit and read the
   lines named. Answer four things:
     a. does the Conditions column state the edge the source states, at the same value?
     b. is the Stopped here column the source's own result, or a reading of it, and does
        the "Stopped here is" column say which?
     c. where "Exception the file states" is not VOID, is that exception the file's own
        words, and does it belong to the lines cited?
     d. are the Stop kind and Second stop kind the right ones of the six, and is the
        second one needed (does not generalise, no support found and unmeasured are three
        different states)?
   Expected result: 12 rows, each with a. to d. answered, and the source line quoted
   where you say the row is wrong.

3. For each of the same 12, read the Next experiment column alone and say whether
   running it would separate the two outcomes it names, or whether it could come back
   positive either way. Name the one that is weakest.
   Expected result: 12 verdicts, SEPARATES or DOES_NOT, with one line each.

4. For every row whose "Figures not in the cited file" column is not VOID, check the one
   thing that column claims: that the figure is where it says it is, or that the cited
   file does not state it.
   Expected result: one line per row, HOLDS or WRONG, with what you found.

5. Draw 5 rows from matrices/explanation_gaps.csv, every seventh starting at the second.
   For each, say whether it is really an explanation gap (the notes beside the code
   describe more than the code does) or a genuine scope edge filed in the wrong table.
   Check that the quoted trace is the file's own words, character for character, whole
   and not completed.
   Expected result: 5 verdicts, GAP or SCOPE_EDGE, with the trace quoted back.

6. Plant these four rows in a copy of matrices/study_leads.csv and run
   tools/check_study_leads.py on the copy. Say which it catches and which it misses:
     a. Conditions VOID, Status "FAILED HERE, caused by the thin oxide"
     b. Conditions VOID, Status "FAILED HERE, cause VOID", Stopped here "the run ended
        because the seed drifted"
     c. Conditions left blank
     d. Second stop kind the same as Stop kind
   Expected result: four lines, CAUGHT or MISSED, and the checker's own wording where it
   caught one.
```

### Need, why, done when

```text
NEED       a fresh family's answer to the question above, on rows the first review did
           not draw.
WHY        a review was done at an earlier head and fixes followed it. A check of those
           fixes by the family that found the faults would only confirm its own reading,
           so this draw is for someone who has seen neither.
DONE WHEN  steps 1 to 6 are answered on the drawn sample, with sources quoted where you
           disagree.
```

### If something is missing

```text
1. a file at Path does not exist at Commit   say so with the id; do not substitute a
                                             later commit
2. the head has moved                        stop and say so
3. you cannot open the pull request          answer from the branch
                                             claude/project-thread-5w9530 at the head
                                             above
4. you cannot open the repository at all     return steps 4 and 6 only, which need the
                                             tables alone, and say what you could not
                                             reach
5. a row's source is in a repository you cannot read   mark that row UNREACHED and draw
                                             the next one down, saying which
6. you cannot run Python                     read the checker instead and say so
```

### Do not

```text
- do not fix anything, and do not open a pull request against this branch
- do not fill in a quoted trace, complete a stub, or write what you think it meant
- do not merge; this is a draft on purpose
- do not add rows
- do not write any person's name. The owner is "the owner"; a credit is "JinnZ2".
  This holds in your return as well as in any file.
```

### Return block

```text
WO-STUDYLEADS2 return
family / model / version:
read at head:
read the pull request's page text or comments before answering: YES / NO
step 1  ids drawn:
step 2  per id: edge MATCHES / DIFFERS (+ source quote), stopped OWN_RESULT / READING
        and whether the column says so, exception OWN_WORDS / NOT, kinds RIGHT / WRONG
        (+ which)
step 3  per id: SEPARATES / DOES_NOT (+ one line)
step 4  per row: HOLDS / WRONG (+ what you found)
step 5  per id: GAP / SCOPE_EDGE (+ trace quoted back)
step 6  per planted row: CAUGHT / MISSED (+ the checker's wording)
verdict: REVIEW_PASS / HOLD / REVIEW_FAIL
what would change your verdict:
```
