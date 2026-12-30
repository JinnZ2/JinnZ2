# WO-WEB02 Luna return

```text
Agent: Luna
Operator: the owner
Model: Muse Spark 1.3
Session: VOID (local subagent run, 2026-12-29)
Based-on: dispatch/orders/WO-WEB02.md sha256 39839850cc618fe365b1ab9605c065d4e0bc7a2f9bfeeb630ec5c4feddaba53c
Return-to: dispatch/returns/WO-WEB02/Luna.md
Scope: one measured alcohol-check value, primary source opened; local only, not filed
Not-checked: other families' returns; electric-heat control series
Consent: OPT-IN
Saw first: NONE
Input: WO-WEB02.md (sha256 above)
```

## Value

```text
value      99.34% of required heat recovered (829.0 / 834.5 cal as printed; DERIVED)
           error VOID for a spread: one quoted test, no replicate spread given for it
measured   bed respiration calorimeter, Boston Nutrition Laboratory; ethyl alcohol of known
           water content burned in a lamp inside the chamber; heat found vs heat required
           from alcohol mass/composition
place      Boston, Massachusetts, bed calorimeter
when       1908-12-31 (quoted check-test)
how many   1 quoted test (authors say "many check-tests", quote one); 142.7 g of
           92.20% alcohol, specific gravity 0.8163, burned during the experiment
source     Benedict & Carpenter, 1910, Respiration Calorimeters for Studying the
           Respiratory Exchange and Energy Transformations of Man, Carnegie Institution
           of Washington Publication No. 123, pp.91-93 ("Control experiments with
           burning alcohol"), full text https://www.book.wiki/full-en/pg28216.html
depth      FULL_TEXT (section read in full)
sentence   "Heat cals. | 829.0 | 834.5" (Found | Required, table p.92)
tag        OBSERVED for 829.0 and 834.5; DERIVED for 829.0/834.5 x 100 = 99.34%
```

Same table, for scale of the other channels in that one test (OBSERVED): CO2 found
259.9 g vs required 251.4 g; O2 278.5 vs 274.8 g; water-vapour 165.8 vs 165.6 g.
Heat is the closest of the four in this test; CO2 is +3.4% (DERIVED). Do not read
99.34% as the chamber's general error: n=1 quoted, and the authors selected it.

Second source: none opened that measured the same chamber another way; not averaged.

Searches: "Benedict Carpenter 1910 respiration calorimeter alcohol check tests percent
heat recovered Carnegie 123" (hit the primary text); contents page pointed to p.91.

What is wrong with this order? "Percent of known heat, with number of tests" assumes
the bulletin reports a series; this one quotes a single selected test, so the honest
denominator is 1, not the "many" the text mentions without tabulating.
