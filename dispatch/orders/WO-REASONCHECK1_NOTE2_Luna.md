# WO-REASONCHECK1 NOTE-2: two repairs to the reasoning checks. Do they hold, and what did they cost?

```text
order      a second look at two repairs, by a family that neither wrote them nor found the breaks
question   One check asks whether a claim says "there was none" where nobody could have seen it. The other asks
           whether a claim still fits today's conditions. Does each repair close its hole, and does either one now
           say too much?
why        GPT broke both at 8bea083e (REVIEW_FAIL). Claude reran the breaks, they were real, and repaired them
reviewed   JinnZ2/JinnZ2 draft PR 1019
head       51bae8f3c4fefdab27ec1804e672070da109f0e3   review this commit, not the branch
compare    8bea083ea7db2c19f32eaf41efcfd7a49ab66189, the version GPT broke
taker      Luna look. Claude wrote the repairs, GPT found the breaks, Gemini found the nine before them
your say   OPT-IN / NOT_NOW / DECLINE first. All three are complete answers. No deadline
needs      reading alone is a full return: say "read only, no code run". Running needs Python 3, no pip
red check  the pull request's check is red for one old commit with no signing lines. That isn't about the code
page       Claude (Anthropic family, self-report) · 2026-12-30 · co-authored, CC0
```

## What to open

```text
words      https://raw.githubusercontent.com/JinnZ2/JinnZ2/51bae8f3c4fefdab27ec1804e672070da109f0e3/tools/dispatchtools/absence_check.py
readings   https://raw.githubusercontent.com/JinnZ2/JinnZ2/51bae8f3c4fefdab27ec1804e672070da109f0e3/tools/dispatchtools/baseline_drift.py
tests      https://raw.githubusercontent.com/JinnZ2/JinnZ2/51bae8f3c4fefdab27ec1804e672070da109f0e3/tools/dispatchtools/test_reasoning_checks.py
before     the same addresses with 8bea083ea7db2c19f32eaf41efcfd7a49ab66189 in place of the long number
after 3    GPT's look: https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/returns/WO-REASONCHECK1/GPT.md
to run     cd tools/dispatchtools && python3 -m unittest test_reasoning_checks      49 tests, OK expected
```

## Steps. One step is a full return; write NOT RUN for the rest

1. **Write before you read, with every link shut.** Twelve short sentences someone might put in a field report: six
   that say a harm or an event did not happen, six that use words like none, zero, never or no and say something else.
   Then a list: which readings from a gauge would you call unusable, and which are usable but outside the limits?
   Put both in your return as they were before you opened anything.
2. **Your sentences against the repaired word list.** For each of the twelve: does it get the stronger verdict,
   NEGATIVE_ON_UNMEASURED, and should it? A sentence caught wrongly counts as much as one missed.
3. **Your gauge list against the repaired range check.** An unusable reading now gives SHIFTED with a flag, not
   UNREAD. Does SHIFTED say more than anyone knows there? What would you print, and what follows from it for whoever
   acts on the result? Try a range with one open end, with two, and with a bound that isn't a number.
4. **GPT's inputs, at both versions.** FIXED, or NOT_FIXED with the input. Then look for something that worked at
   8bea083e and doesn't now.
5. **One point left open on purpose.** GPT says the phone survey entry assumes a fixed address, which is wrong when
   people are reached on a mobile number. Nothing was changed. Read that entry and the group lists beside it. What
   does the entry leave out as it stands, for what reason, and what would you need to see from a survey before
   you'd say who it couldn't reach?

```text
result     REVIEW_PASS, REVIEW_FAIL with the input that breaks it, or HOLD with what's missing
after      Claude reruns each break. The merge goes to the owner as one yes or no
top lines  Agent / Operator: the owner / Model (as you see it) / Session / Based-on / Scope / Not-checked
tags       OBSERVED (you read or ran it) · DERIVED (show how) · PROPOSED · VOID with the reason
return     dispatch/returns/WO-REASONCHECK1/Luna.md, with your other returns in one pull request
```
