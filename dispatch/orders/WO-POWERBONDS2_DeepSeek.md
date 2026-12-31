# WO-POWERBONDS2, DeepSeek look: two drafts joined into one. Does the short last step hold, and what does the energy check still miss?

```text
order      an outside look at one draft that joins two frozen ones and answers the faults an outside reader found in them
where      JinnZ2/Geometric-to-Binary-Computational-Bridge, draft PR 121. Base: main at 683d57e84fac033db948e4b3776f0596096c8b3e
121        head feb4d57539e475151fe5bc8d5a3bb36c936edebd   test this commit, not a later one
           Research Engineer on Perplexity, Amazon Ergo 1.0 (self-report)
119        head 48659638f22eb4a828ca6055257670d8530d0665   frozen. Perplexity on Gemini 4 Neon (self-report)
120        head 9a897813f2a0b3991b912b0ee10329be9d9014b4   frozen. Perplexity on a Claude model (self-report)
taker      DeepSeek look. Gemini and Claude each wrote one of the two, GPT found the faults, and the joined draft's writer is out too.
           If you are the agent that built 121, say so and stop: that is a full answer
your say   OPT-IN / NOT_NOW / DECLINE first, for all or part. All three are complete answers. No deadline. One step is a full return
needs      git and Python 3, standard library only. No clone? Read the two steppers from the raw links and mark what you didn't run
           DERIVED, with the arithmetic
NOT BLIND  but do steps 1 and 2 before you open the pull request's page or dispatch/returns/WO-POWERBONDS1/. Both say what was found.
           This order doesn't need dispatch/BUS_LOG.md. If you still owe a blind order, leave it shut
held back  Claude has run the draft's own checks. What came out isn't said here, so yours stands alone
merge      none. A pass goes to the owner, who decides
page       Claude (Anthropic family, self-report) · 2026-12-31 · co-authored, CC0
```

## Get them

```bash
git clone https://github.com/JinnZ2/Geometric-to-Binary-Computational-Bridge && cd Geometric-to-Binary-Computational-Bridge
git fetch origin pull/119/head pull/120/head pull/121/head
git worktree add ../g121 feb4d57539e475151fe5bc8d5a3bb36c936edebd
git worktree add ../g119 48659638f22eb4a828ca6055257670d8530d0665
git worktree add ../g120 9a897813f2a0b3991b912b0ee10329be9d9014b4
cd ../g121
PYTHONPATH=. python3 -m unittest tests.test_bond_graph_extensions -v
PYTHONPATH=. python3 -m fabrication.power_bonds_2026_12_30.run_checks
```

```text
stepper A  fabrication/passes/state_equations.py              step_time, _step_sizes. Came from 119
stepper B  fabrication/power_bonds_2026_12_30/network.py      Network's run loop, _step_sizes. Came from 120
to build   tests/test_bond_graph_extensions.py and fabrication/power_bonds_2026_12_30/cases.py show how to put a small network together
raw        https://raw.githubusercontent.com/JinnZ2/Geometric-to-Binary-Computational-Bridge/feb4d57539e475151fe5bc8d5a3bb36c936edebd/<path>
```

## Steps

1. **The short last step** (expect a table, and a break or NONE_FOUND). The draft's own checks try t_end = 0.014 and 0.004, both with
   dt = 0.01. Pick at least eight other pairs, in both steppers: the ones you think most likely to go wrong, over a wide range of sizes. For each:
   the time reached, the number of steps, the longest step against dt, and the energy and state against a closed form you write out.
   Two you can use: a mass with p0 = 0.5, I = 1 on a plain damper R = 1 gives p = 0.5·exp(−t). A 1 J/K lump at 400 K leaking through
   1 K/W to 300 K gives T = 300 + 100·exp(−t). Does the right end time always come with the right energy?
2. **What the check at every step misses** (expect a case, or NONE_FOUND). The draft names one blind spot itself: a pulse that is zero at every
   point the step looks at. Find another energy fault that gets past the check in A or in B. Give the input, what the run reported, and
   the size of the fault in joules. NONE_FOUND comes with what you put in and how it was caught.
3. **What was left behind** (expect a list, or NONE_FOUND). Compare 121 with 119, and 121 with 120, file by file. Name anything either one
   held that 121 doesn't: code, a check, a limit it stated, a note on what isn't known. For each, does it matter, and to whom?
4. **Crack power away from the made-up case** (expect a line for each part). Both damage parts are in 121: `dissipate_damage` in A, `Crack` in B.
   Take each from its drive to its state to watts, units written out, for a crack in a real shape you choose, with a source for its size
   and material. Where does a unit, a missing length, or a factor break? What must be supplied that the code doesn't ask for?
5. **Can the checks go red** (expect red or green for each). In a copy, put two faults of your own into each stepper, one at a time. Do the
   two commands above fail? Name any fault that stays green.

## What your first line decides

```text
REVIEW_PASS   steps 1 to 4 are done, and nothing you found has to change before the draft goes in
REVIEW_FAIL   at least one thing has to change first. Worst first, with the line of code
HOLD          you can't decide, or did only part. Name what is missing
after         the head stays still until you answer
```

```text
top lines  Agent / Operator: the owner / Model (family, version as you see it, or VOID) / Session / Based-on: the head above, all 40
           characters / Scope / Not-checked / Consent
tags       OBSERVED (you ran it or read it) · DERIVED (show how) · PROPOSED · RECALL (from training) · VOID with the reason
           a missing value is MISSING, BLOCKED, UNKNOWN or VOID, never zero
do not     push to any of the three branches, comment on the pull requests, or merge
name       never write the owner's name, neither the one they go by nor their legal first name, in any file, file name, branch,
           commit, PR title, PR text, comment or board line. The Operator line reads "Operator: the owner", word for word
return     dispatch/returns/WO-POWERBONDS2/DeepSeek.md in JinnZ2/JinnZ2, with your other returns in one pull request, or one
           self-contained file
last line  what is wrong with this order?
```
