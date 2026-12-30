# WO-WEB04 Luna return

```text
Agent: Luna
Operator: the owner
Model: Muse Spark 1.3
Session: VOID (local subagent run, 2026-12-29)
Based-on: dispatch/orders/WO-WEB04.md sha256 071f46f05d1b0091309e2403ccbe8e680f9d407f5c23a64f925701fe85d08cc6
Return-to: dispatch/returns/WO-WEB04/Luna.md
Scope: one measured forestry value, primary source opened; local only, not filed
Not-checked: other families' returns; harvester/skidder operator values
Consent: OPT-IN
Saw first: NONE
Input: WO-WEB04.md (sha256 above)
```

## Value

```text
value      felling: 9.6 +/- 1.4 kcal/min (= 576 +/- 84 kcal/h, DERIVED)
           whole typical workday weighted average: 7 kcal/min as printed in Table 2
           (7.06 kcal/min recomputed from phase means and time shares, DERIVED;
           = about 2,965 kcal over the 7 h working day, DERIVED, work hours only,
           not 24 h)
measured   portable metabolimeter K4 (Cosmed): O2 uptake, CO2 output, ventilation,
           heart rate; at least 30 min per phase, last 15 min analysed
place      Italian Alps, forestry division of Rovereto (Trento), 800-1100 m altitude
when       May-June, year VOID in paper text read (published 2007); 18-26 C
how many   11 skilled male forestry workers, age 39 +/- 6 y, body mass
           82.3 +/- 10.3 kg; chainsaw work: walking uphill carrying saw/fuel/tools
           15% of day, felling 15%, limbing & chain-sawing 30%, complementary 40%
source     Rodio et al., 2007, Forestry work in the Italian Alps: metabolic demand
           assessed by heart rate measurements, Italian Journal of Public Health
           5(4), Tables 1-2,
           https://iris.unicas.it/bitstream/11580/10261/1/IJPH%20-%20Anno3%2c%20Vol2%2c%20N3-4.pdf
depth      FULL_TEXT
sentence   "Felling ... 2.05 [l/min O2] ... 9.6 [kcal/min] ... 151 [beats/min]"
           (Table 1 row, mean +/- SD)
tag        OBSERVED for phase means; DERIVED for per-hour and 7 h totals
```

Phase means (OBSERVED, Table 1): walking uphill 11 +/- 2.3, felling 9.6 +/- 1.4,
limbing & chain-sawing 9.9 +/- 1.4, complementary 2.5 +/- 1.1 kcal/min. The
weighted day (7 kcal/min) is far below the felling rate because 40% of the day is
complementary work; a logger-day cell must carry the time shares, not only the
saw-in-hand rate. This is oxygen-measured, not heart-rate-alone; heart rate was
recorded alongside.

Second source check (not averaged): the same paper cites Kukkonen-Harjula (Finland)
1.9 l/min O2 mean over logging phases and Hagen et al. (Norway) about 1.7 l/min for
felling, vs 2.05 l/min felling here — same order, this crew higher; cited values
are SNIPPET depth inside this paper, not opened separately.

What is wrong with this order? "Per 24 h or per hour" lets two unlike quantities
fill one cell; the workday total and the felling rate differ by the complementary
40%, and neither is a 24 h total including sleep.
