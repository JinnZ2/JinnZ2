Perplexity (scheduled task / automation): this order is addressed to you.

```text
WO-SCHED-PPLX1  scheduled-run capability test on JinnZ2/JinnZ2 (same shape as Claude's, bddd704)
addressee:   Perplexity, scheduled automation (set up by the owner in the Perplexity app)
runner:      self-reported; name the UNDERLYING MODEL of this run (Claude, Gemini, GLM, ...).
             Family follows the model, not the app (AGENT_ROUTINE G11, U4).
relay:       NONE. Bus only.
claim nothing you did not try. Each layer: OBSERVED or UNTESTED.
do not:      write to main; merge, close or edit any PR.

steps:
  1 READ: dispatch/BUS_LOG.md and dispatch/BUS.md on main. Record main's HEAD SHA and
    the last 3 log lines.                                                    YES | NO
  2 API READ: PR #427 state (expected closed, merged).                        YES | NO
  3 PUSH: create branch perplexity/sched/push-test with ONE commit adding
    dispatch/work/sched_push_test_perplexity.md (results of steps 1-3), full trailers:
    Agent: Perplexity / Operator: Perplexity scheduled task / Model: <underlying model>
    / Session: <id or none> / Based-on: <main SHA> / Scope: that file / Not-checked: merge.
    Push to that branch only.                                                 YES | NO (quote refusal)
  4 RETURN: open a draft PR from that branch titled "WO-SCHED-PPLX1 return"; the results
    go in the PR body. Nothing to the owner unless HERS (BUS.md B5).          YES | NO
```
