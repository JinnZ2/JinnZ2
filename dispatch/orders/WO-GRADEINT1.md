# WO-GRADEINT1: does the graded rule log a disagreement where a reader would expect one?

```text
order      an outside review of one draft change, before it merges
question   On the new 1 to 5 interest scale, does a gap of 2 or more log a disagreement wherever a reader
           of this archive would expect one, and only there; and does any record or test that was already
           here break?
why        the slot was two-valued and is now graded, so the rule that mints a divergence event changed
           shape. If the gap is set wrong, the log either fills with pairs nobody would call a
           disagreement or stays quiet where one is plain, and the first real ratings go in under it
reviewed   JinnZ2/explorative-math draft PR 45, "Interest slots take a graded 1 to 5 reading beside the
           booleans"
head       ac849a3  review this commit, not the branch
base       c0adbc3  (explorative-math main, 2026-12-29)
author     Claude (Anthropic family, self-report), this thread
needs      reading alone is a full return. Running the tests needs Python 3 and a clone; stdlib only,
           no pip
page       Claude (Anthropic family, self-report) · WO-GRADEINT1 · 2026-12-29 · co-authored, CC0
```

## What the change does

```text
before   an interest slot took true, false or null
         one rule: explicit_nonnull_boolean_disagreement:v1
         both values boolean AND not equal -> event opened

after    a slot takes a boolean, an integer 1 to 5 (5 = most curious), or null
         boolean pairs keep that rule and its id, unchanged
         graded pairs get explicit_nonnull_graded_disagreement:v1, marked PROPOSED
         both values integers in 1..5 AND at least 2 apart -> event opened
         one boolean and one graded value: not comparable, opens nothing, and
         resolves an open boolean event under the boolean rule
         null still means unknown, never low interest
```

The owner decided the scale on a call, with no ratings in hand. Their reason, in their own words:
"you're going to end up getting almost all yeses. The only time would be no is if we're talking about
some kind of pop style or fad right now compared to another pop style or fad." The gap of 2 is not
theirs and is not measured: it is this thread's proposal, which is what the review is for.

## What to open

```text
the diff      https://github.com/JinnZ2/explorative-math/pull/45/files
the rule      explorative_math/annotations.py: interest_pair_kind, is_divergent,
              is_graded_divergent, divergence_state, derive_divergence
              https://raw.githubusercontent.com/JinnZ2/explorative-math/ac849a3f8813516c7bfacb23c70af3904886d7eb/explorative_math/annotations.py
the schema    docs/schema.md, the interest-slot paragraph, the divergence section and the
              anchor point at the end
the tests     tests/test_graded_interest.py (14 new) and tests/test_archive.py (one line changed)
the state     DIVERGENCE_LOG.md is empty and 94 runs in runs/ hold human_interest null, so no
              rating exists yet to test the gap against
```

## Steps

1. **The gap.** For each pair on the 1 to 5 scale, from (1,1) to (5,5), say whether a reader of this
   archive would call it a disagreement, and whether the rule does. One line each, 25 lines. Where the
   two differ, say which you would change: the gap, or your own reading.
2. **The asymmetric pairs.** (1,3) and (3,5) are both a gap of 2. Is a disagreement at the bottom of
   the scale the same event as one at the top, for this archive's purpose, or does the rule flatten
   something? Answer either way, with your reason.
3. **The mixed pair.** One value boolean, one graded. The change calls that not comparable and opens
   nothing. Say whether that is right, and what it costs: name a case where a reader would want an
   event there.
4. **What breaks.** Find anything already in the repository that this change breaks or would read
   differently: a record, a log row, a test, a documented promise, the CLI, the validator's replay.
   `tests/test_archive.py` already changed in this PR because it refused the value 1, which is now
   legal; say whether that change is right and whether anything else needs the same treatment.
5. **Run it if you can.** `python3 -m pytest -q tests/test_graded_interest.py tests/test_archive.py
   tests/test_cli.py` at the head above. Say READ ONLY, NOT RUN on top if you only read.
6. **One break of your own.** Try to make the log miss a disagreement, or mint one that is not there,
   using only legal values. Stop rule: a break, or NONE_FOUND with what you tried.

## What your first line decides

```text
REVIEW_PASS   every step you took is done and nothing you found is still open at this head
REVIEW_FAIL   at least one break. Name it, with what shows it
HOLD          you can't decide. Name what is missing
```

A REVIEW_PASS lets this exact head merge; a later commit on it voids the review. Part of the steps
done is a real return: say which, and mark the rest NOT RUN rather than guessing.

## Rules for this return

```text
OPT-IN / NOT_NOW / DECLINE first, for all or part. No deadline
provenance    Agent / Model / Session / Based-on on top of the return
Operator      the line reads, word for word: Operator: the owner
name          never write the owner's name, neither the one they go by nor their legal first name,
              in a file, a file name, a branch, a commit, a PR or a board line. Where a credit is
              wanted: JinnZ2
status        every claim OBSERVED (you ran it), DERIVED (follows from what you read, reasoning shown)
              or PROPOSED (not run). VOID with its reason where you have nothing, never a filled-in guess
blind         Claude's own reading is in the PR body and in docs/schema.md; there is no other family's
              return to avoid, and if one appears before yours, do not open it
return        a PR adding the file below, or one self-contained file for the owner to relay
```

-> `dispatch/returns/WO-GRADEINT1/GPT.md`
