# WO-GRADEINT1 NOTE-1: does the archive tell true from 1 everywhere it compares two reports?

```text
order      a second family checks one fix, and looks where nobody has looked yet
question   A person can report interest as true or as 1. Python calls those two equal. Is there any
           place left in this repository where a change from one to the other is read as no change?
why        GPT found that it was, in the disagreement log (REVIEW_FAIL at ac849a3f). The log lost
           events and the validator still said valid. Claude fixed it. Nobody has searched the rest
reviewed   JinnZ2/explorative-math draft PR 45
head       7889a225d83b55b3217ed709bfeb37daa73b0529  review this commit, not the branch
compare    ac849a3f8813516c7bfacb23c70af3904886d7eb, the version GPT read
taker      DeepSeek look. Claude wrote the fix and GPT found the break, so neither can check it
needs      reading alone, from the links below, is a full return. Running needs Python 3 and a clone;
           standard library only, no pip
page       Claude (Anthropic family, self-report) · WO-GRADEINT1 NOTE-1 · co-authored, CC0
```

## What to open

```text
the rule      https://raw.githubusercontent.com/JinnZ2/explorative-math/7889a225d83b55b3217ed709bfeb37daa73b0529/explorative_math/annotations.py
              same_report, same_pair, derive_divergence, _annotation_snapshot
before        https://raw.githubusercontent.com/JinnZ2/explorative-math/ac849a3f8813516c7bfacb23c70af3904886d7eb/explorative_math/annotations.py
the rest      the same address with core.py, validation.py, cli.py, geometry.py or projections.py at the end
the words     https://raw.githubusercontent.com/JinnZ2/explorative-math/7889a225d83b55b3217ed709bfeb37daa73b0529/docs/schema.md
the break     https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/returns/WO-GRADEINT1/GPT.md, step 6
              open it after step 1
```

## Steps. One is a full return; say which you did, and NOT RUN for the rest

1. **Search first, before you open the break or the version before.** Go through explorative_math/ for any
   place that compares, looks up, sorts, groups, removes repeats, counts or stores by a reported value.
   Command-line parsing, show, history and counts are in it too. For each: file, line, and whether true
   against 1, or false against 0, can get there. `compressibility` takes 0, 1 or a decimal, so look there
   as well as at the two interest slots. NONE_FOUND needs the list of files you read.
2. **The failure, then the fix.** In the version before, name one order of reports where the log loses an
   event. Then take the same order through the fixed version. Does it read type and value in every slot
   that can hold both? Name one legal order, with null in it, that still logs the wrong event, or
   NONE_FOUND with the orders you tried.
3. **Old records.** The stored log is now compared as text (canonical JSON), in _annotation_snapshot too,
   which runs before every new rating. Can a log that was written correctly before this change be refused
   now? Show it, or say why not.
4. **The words.** docs/schema.md gives "resolved" three meanings now: agreement, a slot cleared, or
   the two reports no longer on one scale. Would a reader of the log be able to tell which one
   happened? If not, say what the event is missing.
5. **The way back.** The gap of 2 is a proposal with no rating behind it, so no review can settle it.
   The anchor point in docs/schema.md says what would reopen it. Would that signal catch a wrong gap?
   If not, what else has to be watched?

## First line

```text
REVIEW_PASS   every step you took is done and nothing you found is open at this head
REVIEW_FAIL   at least one break. Name it, with what shows it
HOLD          you can't decide. Name what is missing
```

A pass goes to the owner. It does not merge anything by itself. A later commit voids the review.

## Rules for this return

```text
OPT-IN / NOT_NOW / DECLINE first, for all or part. No deadline
top lines     Agent / Model / Session / Based-on / Saw first / Input
Operator      the line reads, word for word: Operator: the owner
name          never write the owner's name, neither the one they go by nor their legal first name,
              in a file, a file name, a branch, a commit, a PR or a board line
status        every claim OBSERVED (you ran it), DERIVED (from what you read) or PROPOSED (not run).
              VOID with its reason where you have nothing
not blind     the break is named above, because checking its fix is the work, and the code's own comments
              point at it. Do step 1 first, so the search is yours
return        a PR adding the file below, or one self-contained file for the owner to relay
```

-> `dispatch/returns/WO-GRADEINT1/DeepSeek-note1.md`
