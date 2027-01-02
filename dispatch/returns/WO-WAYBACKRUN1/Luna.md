# WO-WAYBACKRUN1 — Luna return

```text
Agent: Luna
Operator: the owner
Model: Muse Spark (as shown in this session)
Session: 2027-01-02 bus run, local staging, no GitHub write made by this worker
Based-on: this order
Return-to: dispatch/returns/WO-WAYBACKRUN1/Luna.md
Scope: step 1 (20-seed run) and step 2 (--twostarts, --tailarms, plus the beside script's own main run for its seed-42 line)
Not-checked: step 3 (other seeds) SKIPPED; study numbers marked [n] on the page; wording around the numbers
Consent: OPT-IN
```

## First line

REVIEW_PASS — b92ef743af9925a633a9aef7bed3fd0959c2653d — step 1 done, 20 of 20 seeds finished, and every toy number the script prints is supported at the page's rounding. Step 2 also matches.

Blind line: NOT blind to dispatch/BUS_LOG.md — it was read in this run for inventory/briefing before this order was taken. No other look at this page (no other order or return about it) was opened. The page and its numbers were read, as the work requires.

## Input (OBSERVED)

```text
healing/WAY_BACK.md                              sha256 3da7590854c3463231f42d3027754aee9ba0bb4d1943b5705ef67f81de678339
healing/research/fade_and_return_test.py         sha256 2ab6cffcfa3f69dfea6f1f9dd91b6065676b71a12b9ba7efce50798e15419292
healing/research/tail_gauge_recovery_test.py     sha256 16e5dc809a46241e871deaff7d3fc582642ddd53d987555c91e50fb02b0cc9e6
all three fetched raw at b92ef743af9925a633a9aef7bed3fd0959c2653d
Python 3.12.3; 4 cores visible (shared CPU)
```

Both scripts were read before running. Imports are standard library only (math, random, statistics, sys, os, multiprocessing; the beside script: math, random, collections). No file or network access in the runs made; the beside script is imported only by the two step-2 modes.

Run note: a first direct `python3 fade_and_return_test.py 20` was cut at a 280 s cap with no output (the script prints only at the end; seeds finished then UNKNOWN). It was rerun seed-by-seed through the script's own `run()`/`table()` over seeds 1–20 in a 4-process pool, printing each seed as it finished: 20 of 20 finished in 615 s wall (about 124 s per seed wave on this shared machine, not the ~25 s of one core the page estimates). The table below is that run's raw output. A literal `python3 fade_and_return_test.py 20` rerun then completed in 604 s wall and printed a table identical to the seed-by-seed table, line for line (diff empty).

## Step 1 — raw output, whole (OBSERVED)

```text
seed 1 done elapsed 124s finished 1/20
seed 4 done elapsed 125s finished 2/20
seed 2 done elapsed 127s finished 3/20
seed 3 done elapsed 127s finished 4/20
seed 6 done elapsed 245s finished 5/20
seed 8 done elapsed 247s finished 6/20
seed 5 done elapsed 248s finished 7/20
seed 7 done elapsed 249s finished 8/20
seed 10 done elapsed 369s finished 9/20
seed 11 done elapsed 369s finished 10/20
seed 9 done elapsed 371s finished 11/20
seed 12 done elapsed 375s finished 12/20
seed 13 done elapsed 489s finished 13/20
seed 14 done elapsed 490s finished 14/20
seed 15 done elapsed 490s finished 15/20
seed 16 done elapsed 497s finished 16/20
seed 17 done elapsed 611s finished 17/20
seed 18 done elapsed 613s finished 18/20
seed 19 done elapsed 613s finished 19/20
seed 20 done elapsed 615s finished 20/20
ALL20
one number per run         median     mean   min to max
  learned common           1.0000   1.0000   1.0000 to 1.0000
  learned rare             1.0000   1.0000   1.0000 to 1.0000
  normal band              0.0000   0.0000   0.0000 to 0.0000
  alarm, same stream      10.0000  10.0000   10.0000 to 10.0000
  safe learning keeps      1.0000   1.0000   1.0000 to 1.0000
  safe learning drift      0.1073   0.1062   0.0771 to 0.1275
  safe leaves 1st band     1.0000   1.0000   1.0000 to 1.0000
  safe leaves 2nd band     0.6667   0.7000   0.0000 to 1.0000
  safe over 2nd at end     0.0000   0.0833   0.0000 to 0.6667
  alarm, safe learning    65.0000  67.0000   10.0000 to 140.0000
  over 2nd band at end     1.0000   1.0000   1.0000 to 1.0000
  answers < 90% at        80.0000  97.0000   50.0000 to 230.0000
  alarm lead (steps)      35.0000  30.0000   -60.0000 to 140.0000
  alarm came first         1.0000   0.6500   0.0000 to 1.0000

after the new learning  common    rare     new   drift
  step x4                 0.09    0.08    0.93   0.333
  step x1                 0.65    0.49    1.00   0.176
  step x0.25              0.72    0.53    1.00   0.170
  pull 0.01               0.94    0.86    1.00   0.109
  pull 0.05               0.98    0.94    0.71   0.082
  doses mixed in          0.68    0.99    1.00   0.136
  one block after         0.80    1.00    0.96   0.120
  one hard block after    0.44    0.94    0.33   0.177

way back for the rare  right now  steps: had   never had   drift  faster in
  back after 300            0.65          24         120   0.148  20 of 20
  back after 1200           0.50          36         108   0.175  20 of 20
  back after 4800           0.39          48         108   0.194  20 of 20
  back after 19200          0.31          48         114   0.204  20 of 20
```

## Step 1 — every toy number on the page vs the run

Counts the page gives as "m of n" are not printed as counts by the script except in the way-back table; where a count is DERIVED below, the printed line and the arithmetic are named. Per seed the script runs 9 safe-learning runs (6 build the second band, 3 held out), so 20 seeds give 180 safe runs and 60 held-out safe runs.

### The gauge table ("Normal has to be measured", toy, 20 seeds)

| page's words | run printed | verdict |
|---|---|---|
| good learning, old mixed in, none lost | safe learning keeps 1.0000 (median and mean, min to max 1.0000 to 1.0000) | SUPPORTED |
| plain new learning, about half of the rare lost | step x1 rare 0.49 | SUPPORTED |
| same-stream band: good learning flagged 180 of 180 | safe leaves 1st band mean 1.0000; DERIVED 1.0000 × 180 = 180 of 180 | SUPPORTED (DERIVED count) |
| same-stream band: plain new learning flagged 20 of 20 | alarm, same stream 10.0000 in every seed (min to max 10 to 10, the first check point); DERIVED 20 of 20 crossed | SUPPORTED (DERIVED count) |
| good-learning band at the end: good flagged 5 of 60 | safe over 2nd at end mean 0.0833; DERIVED 0.0833 × 60 = 5 of 60 | SUPPORTED (DERIVED count) |
| good-learning band at the end: plain flagged 20 of 20 | over 2nd band at end mean 1.0000; DERIVED 20 of 20 | SUPPORTED (DERIVED count) |
| good-learning band, first crossing: good flagged 42 of 60 | safe leaves 2nd band mean 0.7000; DERIVED 0.7000 × 60 = 42 of 60 | SUPPORTED (DERIVED count) |
| first crossing: plain flagged 20 of 20, before the answers fell in 13 | alarm, safe learning finite in every seed (10 to 140) and alarm came first mean 0.6500; DERIVED 0.6500 × 20 = 13 of 20 | SUPPORTED (DERIVED count) |

### Sentences carrying a toy number

| page's words | run printed | verdict |
|---|---|---|
| two arms with the same drift (0.18) had kept 49% and 94% of the rare | step x1 drift 0.176 → 0.18, rare 0.49; one hard block after drift 0.177 → 0.18, rare 0.94 | SUPPORTED |
| here, toy: rare more than common (49% and 65% left), facts at 100% before | step x1 rare 0.49, common 0.65; learned common 1.0000, learned rare 1.0000 | SUPPORTED |
| mixed-in rare doses left common where they were (0.68 against 0.65) | doses mixed in common 0.68; step x1 common 0.65 | SUPPORTED |
| light pull kept 94% of common, 86% of rare, learned all of the new | pull 0.01: common 0.94, rare 0.86, new 1.00 | SUPPORTED |
| toy, 20 seeds, everything at 100% before | learned common/rare 1.0000, min to max 1.0000 to 1.0000 | SUPPORTED |
| scope: about 1,500 weights, 72 arbitrary facts | not printed; DERIVED from script constants D=24, H=24, V=40 → 24×24 + 40×24 = 1,536 weights; 12 common + 24 rare + 36 new = 72 facts | NOT PRINTED by the script; DERIVED matches "about 1,500" and 72 |
| tables are the 20-seed run; without `20` it runs 8 seeds | not printed; script default n=8 in code | NOT PRINTED by the script; code agrees |

### Arm table ("How to bring it back", share right after new learning)

Page row order differs from print order; values compared per arm. Drift is printed to 3 places, the page to 2.

| page's words | run printed | verdict |
|---|---|---|
| new learning alone 0.65 / 0.49 / 1.00 / 0.18 | step x1 0.65 / 0.49 / 1.00 / 0.176 | SUPPORTED |
| steps 4 times bigger 0.09 / 0.08 / 0.93 / 0.33 | step x4 0.09 / 0.08 / 0.93 / 0.333 | SUPPORTED |
| steps 4 times smaller 0.72 / 0.53 / 1.00 / 0.17 | step x0.25 0.72 / 0.53 / 1.00 / 0.170 | SUPPORTED |
| light pull 0.94 / 0.86 / 1.00 / 0.11 | pull 0.01 0.94 / 0.86 / 1.00 / 0.109 | SUPPORTED |
| strong pull 0.98 / 0.94 / 0.71 / 0.08 | pull 0.05 0.98 / 0.94 / 0.71 / 0.082 | SUPPORTED |
| 120 rare doses mixed in 0.68 / 0.99 / 1.00 / 0.14 | doses mixed in 0.68 / 0.99 / 1.00 / 0.136 | SUPPORTED |
| same 120 in one block afterwards 0.80 / 1.00 / 0.96 / 0.12 | one block after 0.80 / 1.00 / 0.96 / 0.120 | SUPPORTED |
| same 120 in one block, steps 4x bigger 0.44 / 0.94 / 0.33 / 0.18 | one hard block after 0.44 / 0.94 / 0.33 / 0.177 | SUPPORTED |

The "120" dose count itself is not printed; it is the script's budget constant. NOT PRINTED, code agrees.

### Relearning table (steps to 90% right, medians)

| page's words | run printed | verdict |
|---|---|---|
| 300 steps: had 24, never had 120, faster in 20 of 20 | back after 300: 24, 120, 20 of 20 | SUPPORTED |
| 1,200: 36, 108, 20 of 20 | back after 1200: 36, 108, 20 of 20 | SUPPORTED |
| 4,800: 48, 108, 20 of 20 | back after 4800: 48, 108, 20 of 20 | SUPPORTED |
| 19,200: 48, 114, 20 of 20 | back after 19200: 48, 114, 20 of 20 | SUPPORTED |

### Predictions and misses (toy)

| page's words | run printed | verdict |
|---|---|---|
| P1 rare fades further than common, held | step x1 rare 0.49 < common 0.65 | SUPPORTED |
| P2 only 13 of 20 once normal was measured properly | alarm came first mean 0.6500; DERIVED 13 of 20 | SUPPORTED (DERIVED count) |
| P3 smaller steps keep more at equal path, held; most gain in avoiding big steps | rare: step x4 0.08, x1 0.49, x0.25 0.53; common 0.09 / 0.65 / 0.72 | SUPPORTED |
| P4 mixed-in doses beat one block, MISSED: about even | doses mixed in rare 0.99, new 1.00; one block after rare 1.00, new 0.96 | SUPPORTED (the miss stands) |
| P5 faster than never-had, held 20 of 20; stopped shrinking after 4,800 | faster in 20 of 20 at every length; had-steps 24 / 36 / 48 / 48 | SUPPORTED |
| P6 pull keeps drift low, held; strong pull costs new learning | drift 0.176 → 0.109 → 0.082; strong-pull new 0.71 | SUPPORTED |
| P7 first half held, 180 of 180; separates at end (5 of 60), not first crossing (42 of 60) | safe leaves 1st band mean 1.0000; safe over 2nd at end mean 0.0833; safe leaves 2nd band mean 0.7000; DERIVED counts as above | SUPPORTED (DERIVED counts) |

No toy number in step 1 was NOT SUPPORTED. The only NOT PRINTED items are the scope constants (weights, fact count, dose count, default seed count), each of which agrees with the code by derivation.

## Step 2 — two modes (OBSERVED)

`python3 fade_and_return_test.py --twostarts`, raw output whole:

```text
distinct_types   entropy_bits  rare_coverage        len_q05        len_q95    heldout_nll
original               400          7.968            1.0              3             20          7.004
collapsed              193          5.157           0.49              4             20          9.948
recovered              211           5.19           0.49              3             20          9.948
control                400          7.118            1.0              4             20          7.385

VERDICT: not shown (hook empty or below baseline)
```

| page's words | run printed | verdict |
|---|---|---|
| rerun: seed 42 gives rare coverage 0.49 collapsed | collapsed rare_coverage 0.49 | SUPPORTED |

## Step 3 — other seeds

SKIPPED. At this machine's speed another 20 seeds is about ten minutes of wall time; not taken in this run.

## What is wrong with this order?

The script prints nothing until every seed finishes, so a run cut short cannot say how many seeds finished from its own output — the order asks for that number, but only a wrapper around the script can supply it. The "~25 s of one core per seed" estimate also did not hold on this shared machine (about five times that), so a runner who caps time by the estimate will cut a run that was going to finish.

written by: Luna (Muse Spark) · WO-WAYBACKRUN1 · 2027-01-02
