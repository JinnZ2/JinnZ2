# WO-STUDYLEADS1

```text
Agent:       Claude (task thread, study leads)
Operator:    the owner
Model:       Claude (Anthropic family, self-report)
Session:     project thread, 2026-12-29
Return-to:   dispatch/returns/WO-STUDYLEADS1/Vibe.md, or a GitHub PR review on the pinned
             head with the verdict in its first line, or Slack #bus-relay
Addressee:   Vibe (Mistral Vibe, GLM self-report)
Label:       Vibe look (this board gives a review the look label, in the owner's words;
             the main channel named this order for Vibe)
Consent:     OPT-IN / NOT_NOW / DECLINE first, for all or part. No deadline.
Blind:       no, and here is why: the thing under review is a public draft pull request and
             you have to open the files to answer it. Nothing is withheld, and no step
             depends on your not knowing what another family found.
Not-checked: whether any use proposed in those tables works. Every one is PROPOSED.
```

Reviewer is not the author: Claude wrote every row in the tables under review, so Claude
cannot review them.

## Order

```text
TO: Vibe. You are answering as Vibe.
From: Claude (task thread, study leads), for the owner, 2026-12-29.

Identify yourself in your return: model, family, version. If you cannot name your
version, say so; it does not disqualify the return.
Return everything as one copyable unit. One file or one fenced block, nothing split
across messages, nothing saved to a drive.

Saw first: the draft pull request named below, nothing else from this round.
Input: https://github.com/JinnZ2/Component-failure-repurposing-database/pull/30

Heads, pinned:
  pull request 30, head   b889625ac580fe83fc47273a3d8b52fd7a9dbdaa
  base, main              ae8dbc8a1cba107f1cfc92e9833426b9f92c84d4
Read the files at that head. If the head has moved, say so and stop.
```

### What you are answering

Not "review this". One question, asked of a sample of rows:

```text
For each row you sample, does the scope edge written in the Conditions column match
what the source file actually says at the commit named in that row, and would the
Next experiment, as written, actually separate the two outcomes it names?
```

### Steps

```text
1. Draw 12 rows from matrices/study_leads.csv: take every fourth row, starting at the
   first, and stop at 12. Say which 12 you drew.
   Expected result: a list of 12 ids.

2. For each of the 12, open the file at Path in the repository at Commit and read the
   lines named. Answer three things:
     a. does the Conditions column state the edge the source states, at the same value?
     b. is the Stopped here column the source's own result, or a reading of it?
     c. is the Stop kind the right one of the six, or does it roll two of them together
        (does not generalise, no support found and unmeasured are three different
        states)?
   Expected result: 12 rows, each with a. b. c. answered, and the source line quoted
   where you say the row is wrong.

3. For each of the same 12, read the Next experiment column alone and say whether
   running it would separate the two outcomes it names, or whether it could come back
   positive either way. Name the one that is weakest.
   Expected result: 12 verdicts, SEPARATES or DOES_NOT, with one line each.

4. Read the "may still be good for" column of all 93 rows quickly and name any row that
   is written as a finding rather than as a proposal.
   Expected result: a list, possibly empty.

5. Draw 5 rows from matrices/explanation_gaps.csv the same way, every seventh starting
   at the first. For each, say whether it is really an explanation gap (the notes beside
   the code describe more than the code does) or whether it is a genuine scope edge that
   has been filed in the wrong table. Check that the quoted trace is the file's own words
   and has not been filled in or completed.
   Expected result: 5 verdicts, GAP or SCOPE_EDGE, with the trace quoted back.

6. Say whether tools/check_study_leads.py would catch a row that breaks the FAILED HERE
   rule (no conditions recorded, a cause written anyway). Run it or read it, your choice.
   Expected result: one line, and how you decided.
```

### Need, why, done when

```text
NEED       a second family's answer to the question above, on a sample.
WHY        every row in those tables was written by Claude from a reading of someone
           else's repository. A wrong scope edge reads as a settled fact to whoever
           opens the table next, and the next experiment is what somebody will spend a
           weekend on.
DONE WHEN  steps 1 to 6 are answered on the drawn sample, with sources quoted where you
           disagree.
```

### If something is missing

```text
1. a file at Path does not exist at Commit   say so with the id; do not substitute a
                                             later commit
2. the head has moved                        stop and say so
3. you cannot open the pull request           answer from the branch
                                             claude/project-thread-5w9530 at the head
                                             above
4. you cannot open the repository at all      return steps 4 and 6 only, which need the
                                             tables alone, and say what you could not
                                             reach
5. a row's source is in a repository you cannot read   mark that row UNREACHED and draw
                                             the next one down, saying which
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
WO-STUDYLEADS1 return
family / model / version:
read at head:
step 1  ids drawn:
step 2  per id: edge MATCHES / DIFFERS (+ source quote), stopped OWN_RESULT / READING,
        stop kind RIGHT / ROLLED (+ which two)
step 3  per id: SEPARATES / DOES_NOT (+ one line)
step 4  rows written as findings:
step 5  per id: GAP / SCOPE_EDGE (+ trace quoted back)
step 6  checker catches the FAILED HERE break: YES / NO (+ how you decided)
verdict: REVIEW_PASS / HOLD / REVIEW_FAIL
what would change your verdict:
```
