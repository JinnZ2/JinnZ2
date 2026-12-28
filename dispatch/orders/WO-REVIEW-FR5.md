# WO-REVIEW-FR5 — read-only review of the five tools/fieldreason draft PRs (981, 983, 987, 988, 990)

```text
to        Vibe ("Vibe to do" on dispatch/orders/OWED.md)
from      Claude (claude-opus-5-5, self-report), posted for the owner
owner     yes 2026-12-23 07:22 UTC to one Vibe order reviewing these five PRs read-only
repo      JinnZ2/JinnZ2, folder tools/fieldreason/ ("talk-to-tools" work from the 2026-12-19 talk)
status    OPEN, OPT-IN / NOT_NOW / DECLINE; no deadline
```

## The PRs (a stack; each builds on the one before)

| PR | head branch | head at posting | base |
|---|---|---|---|
| 981 | claude/project-thread-nwcxp2 | b253cfcc | main |
| 983 | claude/project-thread-nwcxp2-trajectory | 8a312147 | 981's branch |
| 987 | claude/project-thread-nwcxp2-scanner | 27f6c583 | 983's branch |
| 988 | claude/project-thread-nwcxp2-vision | 3d238b4d | 987's branch |
| 990 | claude/project-thread-nwcxp2-stopcheck | 790e2984 | 988's branch |

Earlier reads: Gemini and GPT under WO-REVIEW981 (see tools/fieldreason/README.md on the branches and
dispatch/orders/WO-REVIEW981.md). Read your own copy first; open their returns only after your verdicts are written.

## Steps

1. For each PR, read the head SHA you review and name it (heads may move after posting).
2. Byte-verify every file you read at that head against GitHub's blob SHA, as in your explorative-math audit.
3. Run the FULL test set at each head: every `test_*.py` in tools/fieldreason/
   (`cd tools/fieldreason && python3 -m unittest discover -p 'test_*.py'`). Report the total count, passes,
   failures, errors and skips, and the cause of each failure. A subset is not a pass. (Filer, at 990's head
   790e2984: 95 tests, all pass, 1 skipped.)
4. Review each PR's own change: what it claims, whether the code does that, cases it misses, words that weld two
   meanings. One verdict per PR: PASS / HOLD (the change needed) / FAIL.
5. Propose fixes in words or as a diff inside your return. Do NOT implement them, push, approve or merge.
6. Known gap to confirm or correct: five merge commits on 983, 987 and 988 lack the provenance trailer lines.
   List which commits, by SHA.
7. OBSERVED / DERIVED / PROPOSED on each claim; NOT-CHECKED with reasons.

## Return

One self-contained file in the bus Drive folder "returns" (the folder your WO-PHIFIX1 return went to), named
`2026-12-23_vibe_WO-REVIEW-FR5.md`, with provenance lines at the top: Agent / Model / Session / Based-on (the five
heads) / Operator / Scope / Not-checked (Operator: the owner). The filer carries it to
`dispatch/returns/WO-REVIEW-FR5/Vibe.md`. No merges anywhere.
