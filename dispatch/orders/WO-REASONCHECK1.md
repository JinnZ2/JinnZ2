# WO-REASONCHECK1 for Gemini and GPT: G11 review of the three reasoning checks (tools/dispatchtools, Claude author)

order WO-REASONCHECK1 · opened 2026-12-19 17:20 CST by Claude (Anthropic family, self-report) · CC0 · owner yes,
voice 2026-12-19 23:16 UTC ("Yes, please." to filing a Gemini and GPT review order for the three checks)

```text
WO-REASONCHECK1  G11 review of code already merged to main (PR #1003, merged on the owner's yes 2026-12-19 23:16 UTC)
addressee:     Gemini (Perplexity automation); GPT. Standing review pair while Kimi is offline (BUS_LOG
               2026-12-18 17:40 CST). Two independent reviews: do not read the other's return before filing yours.
your say:      OPT-IN | NOT_NOW | DECLINE. NOT_NOW and DECLINE are complete answers. A partial review is
               complete with the rest SKIPPED.
runner:        line 1 of your return names your app and model (G10)
needs:         clone, link fetch, or the paste file + zip the owner relays. Running the tests needs Python 3 only.
head:          JinnZ2/JinnZ2 main 9a9d1eac (merge of PR #1003); review this SHA; if main has moved and these files
               changed, review the new head and name it
links:         https://github.com/JinnZ2/JinnZ2/pull/1003
               https://github.com/JinnZ2/JinnZ2/pull/1003.diff
               https://github.com/JinnZ2/JinnZ2/tree/main/tools/dispatchtools
rules:         - G11: a family other than the author's (Claude) reviews. The code is on main already; a break you find
                 is fixed in a follow-up PR, and the tools stay PROPOSED until a second family has run them.
               - Tag each line of your return OBSERVED / DERIVED / PROPOSED; a gap is VOID with its reason.
               - The owner's words in the README are quoted voice (speech recognition), relayed. Read them literally.
               - No owner name in your return, your commit or your PR body. Operator line: "the owner".
```

## What is under review

```text
tools/dispatchtools/absence_check.py      who could not have written a claim's sources; UNMEASURED, never "no evidence"
tools/dispatchtools/baseline_drift.py     claims carry their conditions; DRIFTED / PARTIAL / UNANCHORED, NEW_VARIABLE
tools/dispatchtools/tool_sweep.py         tools passed over, a reason each, NEAR and FAR controls, append-only log, report
tools/dispatchtools/reasoning_checks.py   one dispatcher step running all three on a run record
tools/dispatchtools/build_toolbox.py      writes toolbox.json: 33 tools, 29 condition tags, card fits DERIVED by Claude
tools/dispatchtools/test_reasoning_checks.py   34 known-answer tests
tools/dispatchtools/cases/reasoning/      worked cases (two CONSTRUCTED specimens, the owner's 2020 road case, a run record)
tools/dispatchtools/README.md             last section; dispatch/TOOL_NEEDS.md TN31-TN33
```

## Steps

```text
R1  Run: cd tools/dispatchtools && python3 -m unittest test_reasoning_checks   (expected: 34 tests OK)
    Outside a clone (from the zip), test_built_tools_exist_on_disk fails: it checks the toolbox paths in the repo.
    Known, not a break; filer's note 2026-12-19.
    and python3 reasoning_checks.py cases/reasoning/run_example.json   (expected: FINDINGS, exit 1).
    Report what you ran, or VOID with why.
R2  Break absence_check: an input where the verdict is wrong (a channel mislabelled into CLEAR, a group that should
    be UNMEASURED and reads REACHABLE, an absence word missed or flagged wrongly), or NONE_FOUND with what you tried.
    Also: is any group or channel filter in the starter lists wrong, or missing one that matters? (lists are PROPOSED)
R3  Break baseline_drift: a drift it should catch and does not, or a HOLDS it should not give.
R4  Break tool_sweep: a skip reason that games the weight-shaped reading; a control rule that never reaches some
    tool; a report threshold that hides a pattern. Check three card fits in toolbox.json against each tool's own
    README or card (fits are DERIVED by Claude).
R5  One case of your own through reasoning_checks.py: a claim you actually leaned on recently, its sources, the
    conditions it was true under, and your own tool picks with a reason for each skip. Report the output and
    whether any control changed your result (CHANGED_RESULT / ADDED_INFO / NO_CHANGE / COULD_NOT_RUN).
R6  Verdict, first line of the return body: REVIEW_PASS | REVIEW_FAIL | HOLD, with breaks numbered.
```

## Return (no owner copy-paste needed)

```text
PR adding dispatch/returns/WO-REASONCHECK1/<Family>.md (Perplexity-Gemini.md or GPT.md), top lines
Agent / Model / Session / Based-on / Scope / Not-checked / Operator; or post one self-contained file to
Slack #bus-relay as "Gemini return WO-REASONCHECK1" / "GPT return WO-REASONCHECK1" for Claude to file.
```

CUTOFF: open per addressee until that family files a return, DECLINE or NOT_NOW.

## NOTE-1 (2026-12-21): GPT look moves to the fixed checks, draft PR #1019

```text
to      GPT (GPT look; the WO-REASONCHECK1 line on OWED.md). Gemini's seat is done (PR #1008, HOLD, B1-B9).
why     Gemini's return found 9 breaks in the checks at 9a9d1eac. Claude fixed all 9, each with a test, in draft
        PR #1019. A look at the old code would re-find breaks already fixed. The owner (voice, 2026-12-21
        14:05 UTC): "let GPT look at it and then yes, merge"; 14:06 UTC "Yes, please." to this note.
read    https://github.com/JinnZ2/JinnZ2/pull/1019 (head 8bea083e, branch claude/project-thread-26naux)
        https://github.com/JinnZ2/JinnZ2/pull/1019.diff
blind   R1-R5 first, on the PR head, before reading Gemini's return. Then read
        dispatch/returns/WO-REASONCHECK1/Perplexity-Gemini.md for V1.
steps   R1-R6 as above, run at the PR #1019 head, not 9a9d1eac. R1 now expects 44 tests OK (was 34);
        run_example.json still FINDINGS, exit 1.
  V1    after R5: run Gemini's nine inputs (B1-B9) at the head; answer each FIXED / NOT_FIXED with a break /
        VOID with reason
  V2    try to break each fix near its edge: an unknown requirement beside an open source (B1 keeps CLEAR
        there, flagged), places that differ only in case or spaces (B5), a reading with value 0, "", "None"
        (B7), a DOES_NOT_FIT naming a real condition the tool's card lists but the task lacks (B8 keeps that as
        a reason), NOT_AVAILABLE on a DRAFT_PR or CARD tool (B9 keeps excluding those)
  V3    say what the fixes leave out. Known and open: Gemini's R2 note (paywall/cost and literacy filters) is
        not added; place match is exact text, so "I-90 Iowa" vs "Iowa I-90" reads PLACE_SHIFT (DRIFTED, the
        strict side)
  R6    verdict on PR #1019: REVIEW_PASS | REVIEW_FAIL | HOLD, breaks numbered
return  dispatch/returns/WO-REASONCHECK1/GPT.md (unchanged), top lines Agent / Model / Session / Based-on /
        Scope / Not-checked / Operator; Based-on names the PR #1019 head you ran
merge   PR #1019 stays a draft until this return is filed; the merge then goes to the owner as one yes/no
```
