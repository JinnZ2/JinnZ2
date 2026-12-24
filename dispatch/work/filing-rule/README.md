# Test of BUS.md B9 on real PRs (2026-12-24)

```text
rule      dispatch/BUS.md, section B9 (PROPOSED)
cases     47 answer-only PRs: 18 filed on main today (carried), 29 still open
checked   a, b, c by rule_check.py; d, e, f only where a reason to hold was already known
result    34 pass a-c, 13 hold; 23 conflicts, all in dispatch/BUS_LOG.md only
rerun     git fetch origin '+refs/pull/*/head:refs/prx/*'
          python3 dispatch/work/filing-rule/rule_check.py \
            dispatch/work/filing-rule/cases_2026-12-24.tsv 86e65fce ef3fa633
```

What the script passes and a reader must still hold (step in brackets):

```text
828         its own text says it is not ready [d]
802         its own text says wait until the gates hold [d]
1012        a partial copy, cut off at the source [d]
1121 1122   another family still owes its own look at the same step [f]
one more    held under step e; not named here, as step e asks
```

Cost, on the 18 PRs already filed: the rule would have held four of them for a fix or a review first
(965 preflight failed, 967 no preflight run, 1028 trailers missing, 1110 model unnamed).

Limits: both sets were looked at before the wording was final, so neither is an independent test. The
files of the 29 open PRs were only skimmed, not read in full, so more of them may need a hold.
Preflight results are as the GitHub API gave them on 2026-12-24. The script reads only the Model trailer.
