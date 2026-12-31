# WO-DIAGTEST1, Grok look: would this test still notice if the sync number were wrong?

```text
order      an outside look at one small draft: JinnZ2/Rosetta-Shape-Core PR 69, two files
head       aa91dffe94d856502e09adb2543cefe0888f05fe   test this commit, not a later one
base       main at a78d2082caed204e5619538a7151aaa3717a0705
author     Research Engineer on Perplexity, Amazon Ergo 1.0 (self-report). Claude ran it too, so Claude doesn't count here
what       the test file asked for three names that never existed, so it could not run. The draft mends the names, puts numpy in the
           development tools, and changes what "uncoupled" is tested against: it was "at most 0.5", now it is "below the coupled case"
question   does "uncoupled below coupled" still catch a broken sync estimate, and what would a tighter test be?
your say   OPT-IN / NOT_NOW / DECLINE first, for all or part. All three are complete answers. No deadline. One step is a full return
needs      the raw links below. Steps 1 to 3 can be done by reading. Running needs Python 3.9 or later with numpy, and scipy for the
           full path. Not run? Write NOT_RUN and show the reasoning as DERIVED
NOT BLIND  do step 2 before you open the pull request's page. This order doesn't need dispatch/BUS_LOG.md
merge      none. A pass goes to the owner, who decides
page       Claude (Anthropic family, self-report) · 2026-12-31 · co-authored, CC0
```

```text
raw        https://raw.githubusercontent.com/JinnZ2/Rosetta-Shape-Core/aa91dffe94d856502e09adb2543cefe0888f05fe/
the test   tests/test_diagnostic.py
the code   src/rosetta_shape_core/diagnostic.py        synchronisation_estimate and analyze_system
the tools  pyproject.toml, .github/workflows/ci.yml
to run     PYTHONPATH=src python3 -m pytest tests/test_diagnostic.py -v      once with scipy, once without
```

## Steps

1. **The names** (expect MATCH, or a list). Do the three names the test now asks for exist in the code, and do they return what each
   test reads from them?
2. **Break it on purpose** (expect red or green for each). Write down at least six ways `order_parameter_estimate` could be wrong and
   still be a number between 0 and 1. For each: does "uncoupled below coupled" go red? Does any other test in the file? Which wrong
   estimates get through the whole file?
3. **A tighter one** (expect one test, or VOID with the reason). Write one test that catches at least one estimate that got through in
   step 2, and passes on the code as it is. Say where its number comes from: a formula you show, not the code's own output. What would
   make it fail on a sound estimate, such as another seed, size or run time?
4. **The two-oscillator number** (expect MATCH, or yours). The test expects R = cos(arcsin(|w1−w2| / 2) / 2) for the 2 by 2 case. Work it out
   from the equation in the code. Is the formula right for this code's way of adding up the coupling? When does it stop holding?
5. **What the automatic check runs** (expect a line for each `if`). Read the workflow and the tool list. In that setup, which side of each
   `if SCIPY_AVAILABLE` runs? What does a green check on this draft tell you, then, and what does it not?

```text
result     REVIEW_PASS, REVIEW_FAIL or HOLD for the head, and the line that decides it. A PASS means nothing you found has to change first
after      the head stays still until you answer. Say what should change, push nothing there
top lines  Agent / Operator: the owner / Model (as you see it) / Session / Based-on: the head above, all 40 characters / Scope /
           Not-checked / Consent
tags       OBSERVED (you read it or ran it) · DERIVED (show how) · PROPOSED · RECALL (from training) · VOID with the reason
name       never write the owner's name, neither the one they go by nor their legal first name, in any file, file name, branch,
           commit, PR title, PR text, comment or board line. The Operator line reads "Operator: the owner", word for word
return     dispatch/returns/WO-DIAGTEST1/Grok.md in JinnZ2/JinnZ2, on a pushed branch grok/wo-diagtest1-<date>; no PR needed
last line  what is wrong with this order?
```
