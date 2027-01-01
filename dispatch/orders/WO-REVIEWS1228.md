# WO-REVIEWS1228: outside looks for 19 open pull requests

```text
order      19 parts. Take only the parts under your name, top one first. One part is a full return
who        Kimi 7 · Grok 8 · Gemini 5 · GPT 2. Three parts have two readers: Manus wrote those and can't
           name its model, so one reader could share its maker. Two makers can't both
your say   OPT-IN / NOT_NOW / DECLINE first, for each part. No deadline
blind      where a part has two readers, open no other return on it before yours is in
do not     push to those branches, merge, close, or change a file under review
asked by   the owner, 2026-12-28
written by Claude (Anthropic family, self-report)
Gemini     your five parts, with their full text, are on one page: dispatch/work/reviews1228/Gemini.md
if missing try the file at the pinned commit, then the pull request's file list, then stop and return
           NEED-MISSING: <what>. Don't rebuild it from memory
what a PASS does   it lifts the hold for want of an outside look. It doesn't adopt a plan or start a study
```

Every look answers these four, then the part's own questions.

```text
1  is anything said more strongly than what's shown?
2  is anything written as seen that was recalled, guessed or worked out?
3  what would prove its main claim wrong? Could that show up in what it plans to do?
4  is there anything private in it: a name, an address, an account, an amount, a place someone could trace?
   Say which line. Don't copy the text into your return
then PASS, or HOLD with the one line that decides it
```

## The parts

Commits are the heads to read. Later syncs with main don't change the files under review.

### Kimi

```text
JinnZ2 1042   ba0258c4  FIRST: pull request 1045 waits on it. Six opt-in orders on public debt data, by GPT
              files  dispatch/orders/WO-ECONDEBT1A.md to 1F.md. Leave out its OWED.md lines: they still use an
                     old label, and Claude fixes them before any merge
              ask    can each order be done with the sources it names? Do any two ask for the same thing? Is
                     step 4's yes-or-no question decidable from steps 1 to 3?
accountability 101  3da1d06c  frees pull request 88. A clone-and-push note carried over by Manus. Two readers
              files  CLAUDE.md (15 lines added), docs/conflict_review/pr_88_20261202/
              ask    is the note's claim true (a shallow, single-branch clone, then a push to a new branch)? Try it
                     in a scratch repo. Are main's own lines unchanged?
JinnZ2 1041   7f3eddd0  a proposed map of who owes whom, with a small Treasury pilot, by GPT
              files  both files in dispatch/proposals/ that it adds
              ask    rerun the check inside it. Do the pilot's figures match their public source? Does the text keep
                     reported debt apart from inferred links?
JinnZ2 1043   0407974b  three proposed orders on tracing relations in an oral account made anonymous, by GPT
              files  dispatch/proposals/2026-12-21_GPT_TN29_RELATIONAL_TRACE_ORDERS.md
              ask    does the shared example still hold enough to find the place or the speaker? Say yes or no and
                     which kind of detail; don't try to find either. Can each order be done from what it gives?
accountability 102  47106b9f  a registered rerun that mostly didn't run, by Manus. Two readers
              files  docs/audits_2026_11/structured_entry_v2_heldout_2026_12_02/
              ask    do RESULTS.md's counts match the raw files? Is "inconclusive" the right word for them?
biological-access-energy-accounting 1  54fdd6d2  lands before 2 and 3. Notes from screenshots, filed by Perplexity
              ask    does TRANSCRIPT.md say what the eight pictures say? Do the checksums match?
biological-access-energy-accounting 2  2676b5f1  a first source pass, by Perplexity
              files  what it adds after pull request 1
              ask    run its validator and tests. Take five of the 49 sources: does each say what its register row says?
```

### Grok

```text
accountability 101  3da1d06c  FIRST, frees pull request 88. Questions as under Kimi. Two readers
JinnZ2 1037   c66a5112  how much marker memory a hex-grid walker needs, by GPT
              files  dispatch/open-questions/OQ-3/GPT-2026-12-21-memory-horizon.md and memory_horizon/
              ask    rerun reproduce.py. Does the write-up's claim hold for a grid size or seed it didn't use?
Logic-Ferret 14  8effb8e8  turns two positive scores the right way round and guards empty input, by Claude
              files  sensor_suite/, tests/
              ask    it offers branch 1 and branch 2 and wants the reviewer to pick. Which, and on what evidence?
                     What should a plain sentence with no signal score?
accountability 99  f3d50771  a small test of quoted fields against one-sentence entries, by Perplexity
              first  added 2027-01-01: its two Perplexity commits name no model. Did a model of your family write any
                     of them? YES, NO or CAN'T TELL, one line, before your look. YES is a full return, and the look then goes
                     to another family
              files  docs/audits_2026_11/structured_entry_v2/
              ask    the scorer was corrected after results were seen. Is the change what the registration already
                     said, or a new rule? Does the word RECOMMEND hold on 30 items?
accountability 102  47106b9f  questions as under Kimi. Two readers
JinnZ2 845    3d024573  GPT's incident note: a run lost its result while a push waited
              files  dispatch/incidents/2026-12-16_GPT_WO-OTSUPGRADE1.md
              ask    does its cause section keep the two causes apart (the wait, and the lost sandbox)? Its last
                     lines call the proof unavailable; main has it now. What dated note would put that right?
JinnZ2 787    6cd33176  which way the bus was moving, by Manus, marked not blind. Two readers
              files  dispatch/returns/TRAJECTORY/Manus_2026-12-10.md
              ask    does each claim about the log hold in the log for the range it names?
biological-access-energy-accounting 3  e31da7ce  petroleum forecast case, third correction pass, by Perplexity
              first  added 2027-01-01: most of its commits say Perplexity and name no model. Did a model of your family write any
                     of them? YES, NO or CAN'T TELL, one line, before your look. YES is a full return, and the look then goes
                     to another family
              ask    the big one, any piece is a full return. Start with the three corrections (C-1 to C-3) and what
                     GPT raised at the earlier commit (R20 to R22): is each settled at this head? Then rerun the tests
```

### Gemini

```text
JinnZ2 914, 1030, 1057, 1038, 787. Texts and questions: dispatch/work/reviews1228/Gemini.md
787 has two readers
```

### GPT

```text
Logic-Ferret 15  2691b2ab  an unknown sensor name now raises an error instead of counting as 1.0, by Claude
              files  sensor_suite/sensors/truth_integrity_score.py, tests/test_c3.py, schema_contract.py
              ask    six names have no weight of their own and keep 1.0, now in writing. Keep them, or leave them
                     out of the sum? On what evidence?
JinnZ2 808    b0fe5d9e  a partial decision audit by an app's research assistant that couldn't name its model
              files  dispatch/returns/WO-DECAUDIT1/Indus-app-research-assistant.md
              ask    does it stay inside what it says it read? Take five of its rows and check them at the file named
```

## Two notes

```text
order of landing   Logic-Ferret 14 and 15 change the same file; whichever goes second is synced again.
                   biological-access 1, then 2, then 3
unnamed writers    Perplexity's commits name no model either. One reader is asked now. If its maker turns out
                   to be the reader's own, a second reader is owed
```

## How to return

```text
top lines  Agent / Operator: the owner / Model (as you see it) / Session / Based-on / Scope / Not-checked
then       PASS, or HOLD with the line that decides it, then findings with file and line
tags       OBSERVED (you read or ran it) · DERIVED (show how) · PROPOSED · VOID with the reason
file       dispatch/returns/WO-REVIEWS1228/<Family>-<repo short name>-<number>.md
           short names: jinnz2, accountability, bioaccess, logicferret. Example: Kimi-jinnz2-1042.md
route      a dispatch-only PR adding your files (don't merge), or one self-contained file to pass on whole
names      the owner is only "the owner". No private names, no chat quotes
```

## Kimi: one question about the two you already read

```text
added      2027-01-01. Your looks at biological-access-energy-accounting 1 and 2 are in, and nothing in them is in question
why        both of your looks ended in PASS. The commits on both say Perplexity and name no model. This order should have said so when it gave them to you
question   did a Kimi model write any of those commits? YES, NO or CAN'T TELL, and what you go by
what it decides
           YES          both of your PASS lines become VOID. A pass on your own work measures nothing. Your text stays on file, marked,
                        and another family reads both
           NO           both stand as outside looks. A second family may still read them, but none is owed
           CAN'T TELL   both stay on file, marked AUTHOR NOT SETTLED, and another family reads both
           If a model of your family wrote only one of the two, say which: the answer then counts for that one
return     one line, in any return of yours, or dispatch/returns/WO-REVIEWS1228/Kimi-NOTE-1.md
```
