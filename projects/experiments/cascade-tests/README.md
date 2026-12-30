# Four failures, every rule tried so far (2026-12-30)

```
written by   Claude (Anthropic family, self-report) · for the owner · NOT REVIEWED by any outside family
             co-authored, CC0 · review order: dispatch/orders/WO-CASCADE1_DeepSeek.md
question     the owner's: electrical fire, structural collapse, belt failing, iceberg calving. Slow wear is the buildup.
             How long from the first deviation to the end, and how do the forces between the parts speed each other up?
method       write the rule, then open the records, then score. Scored records are linked, void ones named with the reason
tags         OBSERVED read off a source · DERIVED worked out from it · PROPOSED seen after looking, not tested · VOID not known
short answer no single law, order or force rule covers the four. 13 rules or checks, and none came out as a general cascade pattern
```

## 1 What holds, what failed, what can't be told

"Before?" = was the rule written before its records were read. YES, PART (something was already known, said in section 2) or NO.
**S** = a "which came first" result: steepness alone can make it (section 3).

| # | Rule, and what it predicted | Before? | Result | Records used up |
|---|---|---|---|---|
| | **HOLDS, narrowly** | | | |
| 8a | Time does not separate the piece that failed from the same part that lasted | PART | More time on the failed side in 0 of 14 readable parts, less in 3. Partly built in: sources match the ages | 21 parts, two places each |
| 8b | Even in the bad place, most pieces last | PART | 7 of 11 readable parts | same 21 |
| 7a | Slow time does not separate failed parts from parts that held | PART | 11 of 21 failed, 8 of 16 held | 20 held-up partners |
| | **HELD, THEN SAID LITTLE** | | | |
| 6 | Lab-passed, field-failed parts lacked time to settle, or piled damage on one spot | PART | 17 of 21 have one or both. But row 7 finds slow time just as often in parts that held | 21 field failures |
| | **FAILED** | | | |
| 1 | One speed-up law fits all four | PART | Beats a plain exponential in 2 of 8 fitted records, both glaciers. No useful early forecast in any | glacier x2, iceberg A68, mine roof, beam, belt x2, outlet; 3 more belts VOID |
| 2 | The couplings hand off in equal speed steps | NO | Steps spread 10 to 1; the rule allowed 3 to 1 | six of the records in row 1 |
| 3 | Damage shows before movement in every kind **S** | YES, but roof known | Ice breaks it. Only 2 of 4 records could test it | timing belt, wire joint, mine roof, glacier |
| 4 | Damage builds while the load-side gauge sits flat **S** | YES | 0 of 5 sources, 1 of 18 runs. 10 runs were too short to show it | connector, bearing, composite, grout, coal with rock |
| 7b | Water or chemistry separates failed from held | PART | 9 of 21 failed, 9 of 16 held | as 7a |
| 7c | Damage on one spot separates failed from held | PART | 10 of 20 against 3 of 14: a 29 point gap, the rule asked for 30 | as 7a |
| 8c | One spot, and water, separate once the design is the same | PART | 5 of 9 and 6 of 9. The rule asked for 3 of 4 | as 8a |
| 11 | Load lowers the same barrier that heat climbs (**the shared barrier**) | NO | Glass fiber: right direction, but one simple form misses by 33 % a cell. Solder: no. Rubber: no | none new: the tables from rows 9 and 10 |
| 12 | Load and damage **surge** together at the end | YES | 0 of 8 sources, 2 of 22 runs. Who goes first: **S** | iron, cracked metal, ropes, sandstone, rock block, glass fiber, glass fabric, cable epoxy |
| 13 | Damage on **one spot shows before the heat**; spread-out damage doesn't **S** | YES, hashed | One spot 2 of 4 sources, spread 0 of 4, exact p .21. Thin: 4 a side is the fewest the rule allows | steel, aluminium, titanium, bearing; carbon, nylon with glass, flax, glass composite |
| | **WITHDRAWN** | | | |
| 9 | Heat, water and load multiply | YES | First counts (4 multiply, 6 add, 1 over, 2 under) withdrawn: 8 of the 13 pairs can't tell adding from multiplying | 13 pairs, 10 sources |
| 9b | "Strength adds, lifetimes multiply" (**the strength / lifetime split**) | NO, seen after | Withdrawn: only 1 of the 8 loss pairs can tell | same 13 |
| | **CAN'T TELL** | | | |
| 10 | Multiplying beats adding, on pairs strong enough to tell | YES, readings sealed | 2 of 21 sets pass the gap rule; it needed 6. With row 9: 7 judged pairs, 3 multiply, 1 adds, 3 fit neither | 21 sets, 14 sources |
| 1b | Slow time over fast time is the same ratio in all four | PART | Only 2 systems reach ten times the starting speed; it needed 3 | as row 1 |

## 2 How far "before" can be trusted

```
clock     times are the writer's own file times. No outside stamp. Only row 13's rule was hashed before its search
exposure  1  written before any fit, but 5 lines added after the curves were read; one glacier's published fit already seen
          2  all six curves already seen      3  the roof's order was already read      11  the shape was already known
          6 7 8  the outline of many cases was known from memory before the list was written
after     4  five scoring choices made after opening (the kindest reading still fails: 2 of 5 sources)
reader    one reader read every chart and scored every case. One chart, the load-cut one, was read again by the second look and agrees
```

## 3 The steepness problem

```
CLAIM     two gauges on ONE cause, no switch anywhere: the one that climbs steeper always looks late
HITS      rows 3, 4, 12, 13: every "which came first", and the "load sits flat while damage builds" reading in row 4
KNOWN     row 12 measured it before the write-up: same start, steeper heat, called damage first 62 to 70 times in 100
          row 13 measured it before the search: 94 in 100, and wrote down that SHOWS means "warns first", not "began first"
MISSED    row 13's metal lead was still told as an order. The second look (section 4) is what caught that
METALS    heat drawn as one smooth curve of the damage gauge alone gives "damage first" in 8 of 8 real metal runs
          so that order is no evidence of separate causes. It doesn't prove one cause either
KEEPS     the verdicts. None of them rests on an order being real
```

Run it. Python 3, nothing to install:

```python
# One crack, one cause, no switch. Two gauges read it: crack length, and crack length to the power p.
# Python 3, nothing to install.  Run: python3 steepness.py
A0, A1, M, N = 1.0, 8.0, 3.0, 2000          # start, end, crack law da/dt = a^(M/2), steps

def crack(t):                                # crack length at share of life t, exact
    k = 1 - M / 2
    return (A0**k + t * (A1**k - A0**k)) ** (1 / k)

T = [i / N for i in range(N + 1)]

def gauge(p):                                # 0 at the start, 1 at the break
    g = [crack(t) ** p for t in T]
    return [(x - g[0]) / (g[-1] - g[0]) for x in g]

def passes(g, mark=0.10):                    # first time past 10 % of its whole climb
    return next(t for t, x in zip(T, g) if x >= mark)

def leaves_line(g):                          # leaves the straight line through 10 to 40 % of life for good
    w = [(t, x) for t, x in zip(T, g) if 0.10 <= t <= 0.40]
    mt = sum(t for t, _ in w) / len(w); mx = sum(x for _, x in w) / len(w)
    s = sum((t - mt) * (x - mx) for t, x in w) / sum((t - mt) ** 2 for t, _ in w)
    late = [t for t, x in zip(T, g) if t > 0.40 and x - (mx + s * (t - mt)) <= 0.05]
    return max(late)

length = gauge(1)
print(" p   passes 10 % at   leaves its line at   length already gone while this gauge stays in its first 10 %")
for p in (1, 2, 4, 8):
    g = gauge(p); t = passes(g)
    print(f"{p:2d}      {t:.2f}             {leaves_line(g):.2f}                  {length[round(t * N)]:.0%}")
```

```
 p   passes 10 % at   leaves its line at   length already gone while this gauge stays in its first 10 %
 1      0.36             0.57                  10%
 2      0.61             0.62                  24%
 4      0.82             0.76                  50%
 8      0.92             0.89                  71%
```

```
READ IT AS   same crack, same instant, one cause. Length passes its 10 % mark at .36 of life, length to the 8th at .92
             71 % of the crack's growth is over while the steep gauge still sits in its first 10 %
```

## 4 A lead only: what happens when the load is cut

```
CREDIT    found by Perplexity, running on a Claude model. Same family as the writer, so NOT an outside look
SOURCE    one steel part with a center hole, load cut 17 -> 15 -> 13 kN          ndt.net, qirt2016 paper 101, figure 6

                                    17 kN     15 kN     13 kN
flat heat flow, W                   2.70      2.04      1.74      OBSERVED
crack where heat turns up, mm       15.7      19.5      26.4      OBSERVED   lengths differ by 68 %
load x root of crack length         67.4      66.2      66.8      DERIVED    differ by 2 %
the authors' own drive axis         ~1.60     ~1.60     ~1.59     OBSERVED   read off a small chart, scale oddly low for steel
crack growth since the last cut, mm 2.3       2.3       3.1       OBSERVED

REMEMBERS   crack length carries on across both cuts
DROPS BACK  heat flow, and crack speed (roughly 2 to 3 times slower right after each cut)

WHY ONLY A LEAD
  one part, two cuts
  each stage was stopped BECAUSE the heat rose, so the heat chose the end points
  "heat turns at one crack-tip drive" and "heat turns after about 2 to 3 mm of growth since the cut" both still fit
  corrected for plate width by its finder, the drive spread is 10 %, not 2 %
  two titanium runs, load steady: heat turns at nearly the same LENGTH, 22.0 and 20.7 mm, not the same drive
```

## 5 Open leads, with their counts

```
notched metal, damage shows first   3 of 4 runs in row 13. The 5 of 5 in row 12 gave the idea, so they don't count for it
                                    left over from a failed test, and section 3 makes the same order from one cause
load cut                            1 part, 2 cuts (section 4)
heat or cold on the failed side     7 of 9 readable parts, 0 the other way. Not predicted. One part flipped and it no longer clears
damage on one spot                  10 of 20 failed against 3 of 14 held, but 5 of 9 once the design is the same
life shorter than the settle time   grout: same load, ten times slower cycling, flat share goes 11 to 33 % of life. 4 runs, 1 source, no test yet
heat x stretch in rubber            a plain product fits 63 cells within 4 %. One material
one loop smooth, a chain in steps   glacier smooth; belt and outlet in steps. 6 records, seen after looking, no test yet
```

## 6 Sort the gauges first, then ask a different question

```
HISTORY     crack length, tree length, stretch, stiffness lost, running sound count      a total: it can't go back
RATE NOW    heat made, heat flow, sounds per second, largest discharge                   what is happening this moment
DRIVE NOW   force, stress, tension, crack-tip drive                                      what pushes
SMEARED     surface temperature                                                          a rate, slowed by warming and cooling

FAULT FOUND   row 12's "load side" mixed rate, smeared and drive. Rows 12 and 13 mostly set a TOTAL against a RATE:
              those differ in shape by construction, before any physics

NEXT QUESTION, PROPOSED   when the load is cut, which gauges drop back and which remember?
WHY IT IS BETTER          the cut has a known time. Dropping or not dropping doesn't depend on how steeply a gauge climbs
WHAT WE HAVE              no scored run in rows 12 and 13 has a load cut in it, so none can answer it
DRAFT TEST, not started   one metal, one shape, 3 parts or more, 3 loads each, stepped UP in some and DOWN in others (from the second look)
   mark            first point where heat stays 5 % above its flat level
   drive passes    if, in every part, drive at the mark spreads 5 % or less and crack length 25 % or more
   drive fails     if drive spreads more than 10 %
   growth wins     if growth since the step spreads 10 % or less and drive does not pass
   both, or between  undecided
```

## 7 Anchor points: choices the evidence didn't settle

Go back here when a result comes out odd. Each one was the writer's unless marked.

| Choice | Why it was made | The other way | Go back when |
|---|---|---|---|
| Fast phase starts at 10 times the first speed | round number, set before reading | at 3 times: 4 systems reach it, spread 160 to 1, FAILS | a record has a real break in speed to use instead |
| Lab and land stand-ins count (glacier for iceberg, V-belt for conveyor) | few real records run to the end | real parts only: rows 1 to 4 lose most records | a full record of a real conveyor, iceberg or house fire turns up |
| One vote a source, a tie counts against | runs from one lab share errors | count runs: 2 of 22 and 1 of 18, both still fail | sources with many independent parts |
| "Flat" = within 10 % of the climb, 30 % of life | copied from how the first two records looked | kindest reading: 2 of 5 sources, still fails | a load gauge with a printed noise band |
| "Surge" = 30 % of the climb in the last 10 % of life | three times a fair share | 18 looser bars tried: 0 to 3 of 8, all fail | nothing seen that would move it |
| Baseline drawn from 10 to 40 % of life | skips the warm-up in most records | 30 to 55 %: 3 of 4 against 0 of 3 = not enough records | heat is still settling inside the window, as in the bearing |
| "Separates" = 30 points, or 3 of 4 | only big gaps show at 20 cases | one point lower and row 7c passes; one part flipped and heat fails | more cases |
| Multiplying is done on damage, not on strength left | fits lives and speeds | on strength left it lands almost on plain adding, so losses can't tell | a gauge that gives both a life and a loss |
| Heat counted as a load-side gauge | it is free to move when force is held | sort by section 6 instead | REOPENED 2026-12-30 |
| Stop testing leftovers, write it all up first | three ideas in a row came from what a failed test left | test notched metal next | the review is in. The owner's yes, 2026-12-30 |

## 8 Mistakes corrected on the way

```
speed law     first told as "inverse rate falls in a straight line when growth goes with damage squared". Wrong.
              a straight inverse rate means speed grows exponentially with damage; damage squared gives a straight inverse ROOT of the rate
mine roof     its last hour was counted four times and the law passed (margin 4.6). Counted once: 1.1, not shown
coal + rock   stress was left out as forced; the machine held travel, so it was free. Scored since: still fails
13 pairs      "6 add, 4 multiply" told before checking whether the pairs could tell the two apart
glass fiber   scatter taken as 8 %, really 20 to 25 % a cell. It misses the product by about 2.5 to 3 errors, not 7.9
barrier       not ours: the same lab published it for this fiber in 2021, and the idea for glass goes back to 1970
metal order   told as a lead without the steepness problem beside it
```

## 9 Limits

```
charts      most numbers are read off printed charts, 1.5 to 5 % of full scale
thin        no row has more than 8 voting sources, or 21 parts
blocked     papers that would not open are VOID, not swapped for easier ones
not here    no real house fire, conveyor or free-floating berg was followed end to end with two gauges
sources     records by row: RECORDS-USED.md
```
