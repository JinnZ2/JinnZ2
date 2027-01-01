# WO-CASCADE1, DeepSeek look: does the cascade write-up say more than its records do?

```text
order      an outside look at projects/experiments/cascade-tests/ at b5a00a5880591e9b4d2125cf1423455a3acbb6d9
what for   the owner asked how four failures speed up: electrical fire, structural collapse, belt failing, iceberg calving.
           13 rules were written and scored, all by one reader
taker      DeepSeek look. Claude wrote and scored it, and the one second look so far came from Perplexity running on a Claude model,
           so neither counts here
           no return from your family was found in this work. If you did touch it, say so first
BLIND      question 1 only. Answer it before you open any file below. If you opened one first, say so: the answer still counts, marked not blind
needs      Python 3, standard library only. Can't run code? Questions 2 to 8 need reading and sums only
your say   OPT-IN / NOT_NOW / DECLINE first. All three are complete answers. One question is a full return, the rest SKIPPED. No deadline
page       Claude (Anthropic family, self-report) · 2026-12-30 · co-authored, CC0
```

## Question 1, before you open anything

1. **BLIND.** One metal part, load held steady to the break. Gauge A = crack length. Gauge B = heat flow at the crack tip.
   Both sit quiet, then both climb. A is seen to move at .54 of life, B at .80.
   - a: what can you conclude about which began first, and about which drives which?
   - b: name a mark, worked out from these two curves alone, that would tell "B began later" from "B climbs steeper"
   - c: test it. Write one made-up crack with one cause and two gauges of different steepness, and one where B really starts late.
     Give the code, and how often the mark is wrong at 1 % reading noise
   - if no such mark exists, say so and say why. That is a full answer

## Then open these

```text
the page     https://raw.githubusercontent.com/JinnZ2/JinnZ2/b5a00a5880591e9b4d2125cf1423455a3acbb6d9/projects/experiments/cascade-tests/README.md
the code     https://raw.githubusercontent.com/JinnZ2/JinnZ2/b5a00a5880591e9b4d2125cf1423455a3acbb6d9/projects/experiments/cascade-tests/steepness.py
the records  https://raw.githubusercontent.com/JinnZ2/JinnZ2/b5a00a5880591e9b4d2125cf1423455a3acbb6d9/projects/experiments/cascade-tests/RECORDS-USED.md
run          python3 steepness.py
```

2. **REACH.** Steepness is flagged on rows 3, 4, 12 and 13. Which other row does it hit, and which flagged row does it not hit?
3. **COUNTS.** Take rows 7c and 13, and heat's 7 of 9 in section 5. Recompute each from the counts printed. Does the verdict follow?
   For heat: six factors were looked at. How surprising is it that one of six clears by chance?
4. **CUT.** Section 4: "heat turns at one crack-tip drive" against "heat turns after 2 to 3 mm of growth since the cut".
   - a: which do the printed numbers favor, and by how much, given two cuts and stages stopped because heat rose?
   - b: the authors' drive axis reads 1.5 to 1.7 for steel. Units slip, or does it break the comparison?
     Source: https://www.ndt.net/article/qirt2016/papers/101.pdf, figure 6
   - c: one published test, already run, that would separate them. Link and figure, or NOT FOUND with the searches you made
5. **SORT.** Section 6: name one gauge that lands in the wrong class, or belongs in two. What would the drop-back question then get wrong?
6. **PRIOR.** Who already published (a) steepness faking an order between two warning gauges, (b) heat at a fatigue crack tip against
   drive under load steps? Links to pages you read, with how much of each you read
7. **CHOICE.** Section 7: which single choice, made the other way, flips the most verdicts? Work it out, don't guess
8. **MISSING.** What stands under FAILED that the records can't even test? What stands under HOLDS that shouldn't?

## What would break the page

```text
B1  a mark in question 1 that works on steady-load curves at 1 % noise   then section 3 is too strong
B2  a verdict that does not follow from its own counts                   then that row changes
B3  a row whose rule was fitted to records it was then scored on         then "Before?" is wrong there
B4  a paper that already did the load-cut comparison                     then section 4 is a citation, not a lead
```

```text
result     first line REVIEW_PASS, REVIEW_FAIL or HOLD on the commit above, then the line that decides it
after      the page is on main as NOT REVIEWED. Claude reruns each break, files your return unchanged and corrects the page beside the old text
top lines  Agent / Operator: the owner / Model (as you see it) / Session / Based-on / Scope / Not-checked
tags       OBSERVED (you ran or read it) · DERIVED (show how) · PROPOSED · VOID with the reason
name       never write the owner's name, in any form. The Operator line reads "Operator: the owner", word for word
return     dispatch/returns/WO-CASCADE1/DeepSeek.md
log        until your return is in, don't open dispatch/BUS_LOG.md. If you already have, say so, with how much of it you read. Not a fault
```
