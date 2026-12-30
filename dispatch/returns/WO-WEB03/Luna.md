# WO-WEB03 Luna return

```text
Agent: Luna
Operator: the owner
Model: Muse Spark 1.3
Session: VOID (local subagent run, 2026-12-29)
Based-on: dispatch/orders/WO-WEB03.md sha256 ccfd448ace3fb6d2e0d18ea4d4fb03ed8edcfe42751001caf0b04be75c8f8d65
Return-to: dispatch/returns/WO-WEB03/Luna.md
Scope: 24-hour measured driver-day sought; local only, not filed
Not-checked: other families' returns; non-English/non-indexed occupational reports
Consent: OPT-IN
Saw first: NONE
Input: WO-WEB03.md (sha256 above)
```

## NONE_FOUND for the quantity as ordered

No measured 24-hour (or multi-day doubly-labelled-water / room-calorimeter) total
energy expenditure for long-haul truck drivers was found. Searches run:
"long haul truck drivers total daily energy expenditure doubly labelled water kcal
measured study"; "NIOSH truck driver energy expenditure doubly labeled water total
energy expenditure"; "\"truck drivers\" \"doubly labelled water\" OR \"doubly labeled
water\" energy"; PubMed-oriented search on the heavy-duty driving physiology paper.
Hits were intake/weight-loss trials, actigraphy/step activity (excluded by the
order), heart-rate variability, and general DLW method papers on other populations.

## Nearest measured value (does not count as a driver-day)

```text
value      1.28 +/- 0.19 kcal/min during motorway driving (= 76.8 kcal/h, DERIVED);
           rest 1.20 +/- 0.19, steep uphill with bends 2.28 +/- 0.44,
           less-steep/city 1.82 +/- 0.21 kcal/min. Spread as printed in abstract;
           whether SD or SE is VOID from the abstract alone
measured   O2 consumption, open-circuit technique, while driving
place      highway courses, 9 courses incl. town, level and graded highway;
           country VOID from abstract snippet
when       published 1983; measurement dates VOID
how many   3 experienced heavy-duty drivers; 43.2 t truck; 404 km in 364 min,
           recording over 249 km / 240 min; body mass VOID in abstract
source     Wyss & Cavalli, 1983, [Applied physiology: the work of driving an
           industrial heavy-duty truck on the highway], Giornale Italiano di
           Medicina del Lavoro; abstract via SafetyLit
           https://www.safetylit.org/citations/index.php?fuseaction=citations.viewdetails&citationIds[]=citjournalarticle_128760_19
depth      ABSTRACT (snippet; full text not opened, page fetch failed)
sentence   "lowest energy expenditure ... was recorded during motorway driving
           (1.28 +/- .19 Kcal/min)"
tag        OBSERVED (abstract); DERIVED for kcal/h
```

Why it does not fill the cell: driving minutes only, n=3, no sleep/off-duty/loading
time, no body mass. Multiplying by 24 h would be an estimate wearing a measurement's
coat. It does bound the driving term: motorway driving is near resting rate in
these three drivers, so a driver-day total is dominated by body mass, sleep, and
non-driving work, none of which this source measures.

What is wrong with this order? It assumes a DLW driver-day exists to be found; the
literature instead measures driving minutes and counts steps. The cell may need a
composed value with each term's instrument named, or stay VOID until measured.
