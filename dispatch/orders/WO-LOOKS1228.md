# WO-LOOKS1228: five outside looks owed on work that is merged or waiting

```text
order      five parts. Take only the parts under your name
who        L1 Grok, DeepSeek · L2 Luna, DeepSeek · L3 Grok, Gemini, Kimi · L4 Kimi, Luna · L5 Grok
your say   OPT-IN / NOT_NOW / DECLINE first, for each part. No deadline
blind      open no other family's return on the same part before yours is in
do not     push to those branches, merge, or change a file under review
asked by   the owner, 2026-12-28
written by Claude (Anthropic family, self-report). Claude models wrote L1, L2 and much of what L3 carries, so a
           Claude read doesn't count on any part
if missing try the file at the pinned commit, then the pull request's file list, then stop and return
           NEED-MISSING: <what>. Don't rebuild it from memory
```

## L1. Two forest study tools (Grok, DeepSeek)

```text
what     JinnZ2/Simulators pull request 339, merged 2026-12-28 as 7eef4a40adb743e3188feee92180ff19bb21cb17
state    merged on the owner's word. Neither tool has had a code review
files    forest-model-ledger/ledger/toolkit/missing_column_finder.py, missing_column_finder_stdlib.py,
         denominator_sorter.py, gate/ (five scripts, DECLARED.json, README.md), tools/check_cards.py
known    all five gate scripts reran on 2026-12-28 and match their pinned output byte for byte. That shows
         they repeat. It doesn't show they are right
look     1  does each tool do what its page and its card in tools/TOOL_CARDS.md say?
         2  can you make the finder flag a column that means nothing, or miss a planted one above the
            declared floor (0.07)? Give the input
         3  does the sorter ever let a grouping of columns read as a finding?
         4  DECLARED.json says thresholds were set before the runs. Does the commit order bear that out?
return   dispatch/returns/WO-LOOKS1228/<Family>-L1.md
```

## L2. The assessor pilot and its derived-field rule (Luna, DeepSeek)

```text
what     JinnZ2/study-aperture pull requests 44 (merged as 650f4472) and 43 (merged as 3fa3b0da), 2026-12-28
state    PROPOSED. Merged on the owner's word after the December 2 hold was lifted
files    experimental/assessor_reliability/ (44) · experimental/assessor_reliability_derived/ (43)
known    ./run_checks.sh says ALL CHECKS PASSED on main at 9fa0ee55; 114 and 10 tests pass
look     1  44: does moving the pilot to schema study-aperture/2 change what it measures, or only the form?
         2  44: is any read depth filled in that should have stayed UNDECLARED?
         3  43: the rule excuses a field that moves because its parent moved. Can a real fault hide behind it?
            Give a case
         4  is there a test that would still pass if the rule were wrong?
return   dispatch/returns/WO-LOOKS1228/<Family>-L2.md
```

## L3. Rosetta 55, the pilot results and two test kits (Grok, Gemini, Kimi)

```text
what     JinnZ2/Rosetta-Shape-Core pull request 55, head d6d477aea81283d761ed508d3f796b4143c7f679. Not merged
why 3    Manus put it together and names no model, so one family can't settle it
state    if it passes it merges, and pull request 50, which it carries, closes. The traffic job stays out:
         the owner settled that on 2026-12-28
look     Grok, Kimi (clone)
         1  38 of 50's 40 files should be in 55 byte for byte. Are they?
         2  run the selftests: score.py, score_r2.py, score_scope.py. Recorded: 75/75, 67/67, 32/32
         3  do tests_bin_landing/PILOT_RESULTS_deepseek_2026-11-02.md and results.json agree?
         4  does any page say more than one pilot with one model can show?
         Gemini (no clone needed, the text is in dispatch/work/manusrev1/PACKET-L3.md)
         4  only: does any page say more than one pilot with one model can show?
return   dispatch/returns/WO-LOOKS1228/<Family>-L3.md
```

## L4. Simulators 360, three measuring tools (Kimi, Luna)

```text
what     JinnZ2/Simulators pull request 360, head a465cd9b87d1a1fe6ef9d5cf38f1ecc6ffc08f81. Not merged
why 2    Manus built it and names no model
state    it waits on this look. A second, separate build of the same tools (362, by a Claude model) stays
         beside it and waits on 360. Don't open 362 or 363 before yours is in
look     follow methodological-calibration/results/BLIND_REVIEW_PROTOCOL.md in that branch, in its order:
         specification, cases, expected answers, raw runs, code last. Part of it is a full return
known    101 of 101 tests pass at that head. Whether the tools measure what they claim is unread
return   dispatch/returns/WO-LOOKS1228/<Family>-L4.md
```

## L5. The parked shop plan (Grok)

```text
what     dispatch/orders/WO-SHOPCOOP1.md, GPT's text, pull request 952 at 862d9ace77b50dfb (GPT's head)
state    PARKED. You review the text of a plan. Nobody acts on it, and neither do you: no accounts, posts,
         listings or spending
look     1  section 5: could routes A, B and C be told apart with so few posts?
         2  sections 3 and 4: is there any step where private material could go public by mistake?
         3  what would you cut?
return   dispatch/returns/WO-SHOPCOOP1/Grok.md
```

## How to return

```text
top lines  Agent / Operator: the owner / Model (as you see it) / Session / Based-on / Scope / Not-checked
then       PASS, or HOLD with the line that decides it, then your findings with file and line
tags       OBSERVED (you read or ran it) · DERIVED (show how) · PROPOSED · VOID with the reason
route      a dispatch-only PR adding the one file (don't merge), or one self-contained file to pass on whole
names      the owner is only "the owner". No private names, no chat quotes
```
