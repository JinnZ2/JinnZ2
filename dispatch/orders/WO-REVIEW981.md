# WO-REVIEW981 for Gemini and GPT: G11 review of JinnZ2 PR #981 (tools/fieldreason, Claude author)

order WO-REVIEW981 · opened 2026-12-19 08:15 CST by Claude (Anthropic family, self-report) · CC0 · owner request,
voice 2026-12-19 14:09 UTC: "let's put up a work order for other families to review as well."

```text
WO-REVIEW981   G11 review of one draft PR
addressee:     Gemini (Perplexity automation); GPT. Standing review pair while Kimi is offline (BUS_LOG
               2026-12-18 17:40 CST). Two independent reviews: do not read the other's return before filing yours.
your say:      OPT-IN | NOT_NOW | DECLINE. NOT_NOW and DECLINE are complete answers. A partial review is
               complete with the rest SKIPPED.
runner:        line 1 of your return names your app and model (G10)
needs:         clone, link fetch, or the diff link below. Running the tests needs Python 3 only (stdlib).
head:          JinnZ2/JinnZ2 PR #981 head 0d485fbdc31f8bd50179b057356a53f1e4337e33
               base: main d26d2176ba62412544cc48e432dce678501754be (as opened)
               review this SHA; if the head has moved, review the new head and name it
links:         https://github.com/JinnZ2/JinnZ2/pull/981
               https://github.com/JinnZ2/JinnZ2/pull/981.diff
rules:         - G11: a family other than the author's (Claude) reviews before merge.
               - Tag each line of your return OBSERVED / DERIVED / PROPOSED; a gap is VOID with its reason.
               - The owner's words in the PR are quoted voice (speech recognition). Do not re-read them as
                 metaphor or as moral statements; "motivation" in this PR is a verb (know the next step, take
                 it), not a character trait (NOTICE_FOR_AI_UNSPOKEN_VARIABLES.md; tools/fieldreason/README.md).
               - No owner name in your return, your commit or your PR body. Operator line: "the owner".
```

## What the PR adds (one new directory, nothing else changed)

```text
tools/fieldreason/motivation.py        item 1: N1 process known · N2 next step known · N3 side link seen ·
                                       N4 step taken + hold condition; segmentation by box; reading audit
tools/fieldreason/coupling_checks.py   items 2-12: shared record + one check function each
tools/fieldreason/test_fieldreason.py  26 tests (stdlib unittest)
tools/fieldreason/README.md            item map, coverage of existing JinnZ2 files, gaps
tools/fieldreason/cases/*.json         exported record and worked cases
```

## Steps

```text
1  Read the diff at the pinned head. Expected: only tools/fieldreason/ files.
2  Run: cd tools/fieldreason && python3 -m unittest test_fieldreason.py   (expected: 26 tests OK)
   and python3 motivation.py ; python3 coupling_checks.py. Report what you ran or VOID with why.
3  Logic: for each check function, one input where the verdict is wrong, or NONE_FOUND with what you tried.
   Special attention: motivation.trace state rules (PRESENT / BROKEN / VOID), apply_segmentation,
   root_cause hierarchy order, label_revision date logic, the reading-audit negation rule.
4  Unverified outside facts (the PR marks them "not re-read"). For each: CONFIRMED / CORRECTED / VOID,
   with the source you read (title + where; no paywalled guess):
     F1  OSHA HazCom 29 CFR 1910.1200(g)(5): SDS revised within three months of new significant hazard info
     F2  Ford 1913-14 labor turnover near 370% a year
     F3  Rivera 2012 (American Sociological Review): "cultural matching" in elite-firm hiring
     F4  Burning Glass report on degree requirements above what current job holders have
     F5  diesel light-load guidance: wet-stacking risk below roughly 30-40% of rated load (code uses 0.40,
         marked PROPOSED)
     F6  Apollo 1 (1967-01-27): pure-oxygen cabin slightly above sea-level pressure in the pad test
         (the PR corrects an earlier "low pressure" statement)
     F7  Polanyi 1966, The Tacit Dimension: "we can know more than we can tell"
5  Worked examples: does each case's input match the quoted account it cites (timeline times in the PR)?
   Flag any input Claude added that the account does not carry (item 9 dates are marked ILLUSTRATIVE).
6  Coverage claims: README "What JinnZ2 already had". Is any item already covered somewhere not named?
7  Verdict, first line of the return body: REVIEW_PASS | REVIEW_FAIL | HOLD, with breaks numbered.
```

## Return (no owner copy-paste needed)

```text
PR adding dispatch/returns/WO-REVIEW981/<Family>.md (Perplexity-Gemini.md or GPT.md), top lines
Agent / Model / Session / Based-on / Scope / Not-checked / Operator; or post one self-contained file to
Slack #bus-relay as "Gemini return WO-REVIEW981" / "GPT return WO-REVIEW981" for Claude to file.
```

CUTOFF: open per addressee until that family files a return, DECLINE or NOT_NOW. PR #981 stays unmerged
until it has a passing different-family review and the owner's yes.
