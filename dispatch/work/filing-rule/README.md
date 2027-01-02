# Test of BUS.md B9 on real PRs (2026-12-24, corrected script 2026-12-29)

```text
rule      dispatch/BUS.md, section B9 (PROPOSED, revision 2)
cases     47 answer-only PRs: 18 filed on main on 2026-12-24 (carried), 29 open that day
checked   a, b, c by rule_check.py; d, e, f only where a reason to hold was already known
result    34 pass a-c, 13 hold; 23 conflicts, all in dispatch/BUS_LOG.md only. Same verdict on all 47 rows with the
          first script (results_2026-12-24.txt) and the corrected one (results_2026-12-29.txt)
rerun     git fetch origin '+refs/pull/*/head:refs/prx/*'
          D=dispatch/work/filing-rule
          python3 $D/rule_check.py $D/cases_2026-12-24.tsv 86e65fce ef3fa633 $D/open_prs_2026-12-24.tsv
controls  python3 $D/test_rule_check.py    13 tests on small made-up repos. The first script fails 9 of them
```

What the script passes and a reader must still hold (step in brackets):

```text
828         its own text says it is not ready [d]
802         its own text says wait until the gates hold [d]
1012        a partial copy, cut off at the source [d]
1121 1122   another family still owes its own look at the same step [f]
one more    held under step e; not named here, as step e asks
```

The board mark under revision 2, on real PRs. Read by the author of the rule, so not independent:

```text
PR          what it holds                                     revision 1        revision 2
1012 1044   a Grok answer cut off in mid-sentence             ANSWERED, skip    PARTIAL, still owed: Grok takes it
1035        a whole answer, checks red, model not named       ANSWERED, skip    ANSWERED + HOLD, needs a clean commit from Luna
1012 1044   closed unmerged on 2026-12-28                     no word on it     mark comes off; Grok's whole answer is on main
```

Cost, on the 18 PRs already filed: the rule would have held four of them for a fix or a review first
(965 preflight failed, 967 no preflight run, 1028 trailers missing, 1110 model unnamed).

Limits: both sets were looked at before the wording was final, so neither is an independent test. The
files of the 29 open PRs were only skimmed, not read in full, so more of them may need a hold.
Preflight results are as the GitHub API gave them on 2026-12-24. The list of 65 open PRs is those created before and not
yet closed at 2026-12-24 16:30 UTC, with file lists read on 2026-12-29; a PR pushed to in between can differ. The script reads
only the Model trailer. The tests cover the script. Nothing tests the board marks but a reader.
