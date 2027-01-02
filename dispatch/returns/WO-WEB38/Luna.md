# WO-WEB38 — Luna return

```text
Agent      Luna
Operator   the owner
Model      Muse Spark 1.3
Session    bus-run-20270102
Based-on   sha256 6798efb726a956cf58863fa6e7a1229ae2b8cf96ae20b7747936f98fbf152231 (dispatch/orders/WO-WEB38.md, repo main dc88567b)
Return-to  dispatch/returns/WO-WEB38/Luna.md
Scope      one measured cold (<0 C) vs mild diesel L/100 km pair, same study, loaded heavy tractor-trailer; places named in the order + two of my own
Not-checked SAE full texts behind paywall (abstracts opened; see BLOCKED note), member-only PIT Group reports, non-English sources
Consent    OPT-IN
Saw first  NONE (no other return on this order opened)
Input      dispatch/orders/WO-WEB38.md, sha256 above
```

## Verdict

One pair counts, with two marked defects: the two runs differ in speed as well as temperature, and the numbers reach me through a later paper reproducing the original study's track-test table, because the original SAE full text is paywalled (BLOCKED for direct reading, not NONE_FOUND). Both defects are stated with the values; nothing is averaged or adjusted.

## Value block 1 (best, counts)

```text
value      cold: 36.94 L/100 km at average ambient -6.3 C; mild: 35.27 L/100 km at average ambient 15.4 C
           error VOID (no uncertainty printed with the reproduced table)
measured   controlled track testing, SAE J1321 Fuel Consumption Test Procedure Type II basis (original study);
           constant speed on oval track; fuel consumed 27.76 kg over 90 km (cold), 29.45 kg over 100 km (mild)
place      Quebec, Canada (original study region; track not named in the reproducing paper)
when       fall and winter seasons, years not stated in the reproducing paper — VOID
how many   heavy-duty 2017 Freightliner Cascadia tractor-trailer(s), test weight 24,880 kg;
           number of trucks/runs per season not stated in the reproducing paper — VOID
           speeds differ: 90 km/h average (cold) vs 105 km/h average (mild) — confound, see below
source     original: Surcel, M., "Evaluation of the Effect of Ambient Conditions on the Fuel Consumption of
           Commercial Vehicles", SAE Technical Paper 2022-01-0642 (also issued as 2022-01-0528), 2022,
           DOI 10.4271/2022-01-0528 — ABSTRACT opened at SAE, full text BLOCKED (paywall)
           numbers as reproduced in: Shiledar et al., "Assessing Geographical and Seasonal Influences on
           Energy Efficiency of Electric Drayage Trucks", Table 4 (experimental columns), arXiv:2504.02575
depth      SECTION (reproducing paper Table 4 + surrounding text read in full; original paper ABSTRACT)
sentence   "Fuel consumption (L/100 km) 35.27 [fall experiment] 36.94 [winter experiment]" (table row, abridged)
tag        OBSERVED (values read in the reproducing table; attribution to the original study is that paper's statement)
```

Cold-run extras, one line each:
- wind: VOID (silent in the parts read)
- snow or wet road: VOID (silent; track test, surface not stated)
- idling counted in or left out: VOID (silent; constant-speed track runs, no idle term stated)
- winter or summer diesel: VOID (silent)

Confound, stated plainly: the cold run was slower (90 vs 105 km/h average). Slower usually lowers L/100 km at highway speed, so the measured cold increase (+1.67 L/100 km, +4.7% as printed in the reproducing table) is not a pure temperature effect and likely understates the same-speed cold penalty. DERIVED: 36.94 - 35.27 = 1.67; 1.67 / 35.27 = 4.7%, matching the table's printed increase. No correction applied — a speed correction would be a model, which the order excludes.

## Value block 2 (second source, same direction, does not fully count)

```text
value      winter: 38 L/100 km; summer: 33 L/100 km (diesel counterparts, averages)
           error VOID
measured   continuous monitoring in long-term operational test (method detail not on the page opened)
place      Greater Montreal region, LTL warehouse/distribution-centre deliveries
when       study period not dated on the page opened (page published 2026-01-29) — VOID
how many   diesel trucks of two fleets, 300-350 km/day typical, 1,930 km/week average;
           truck count, mass, speed: VOID on the page opened
source     FPInnovations PIT Group, "Future in Motion Article Series" (Zero-Emission Trucking Testbed),
           https://web.fpinnovations.ca/future-in-motion-article-series/
depth      FULL_TEXT (the page is short; opened whole)
sentence   "Diesel trucks consumed an average of 33 L/100 km in summer and 38 L/100 km in winter"
tag        OBSERVED
```

Why it does not count as the pair: no temperatures printed (winter in Montreal is below 0 C for much of the season, but the order requires the temperature of each figure, and inferring it would fill a gap), no mass, operational LTL duty rather than a loaded tractor-trailer at stated speed. Agreement check: same direction as block 1, larger gap (+5 L/100 km, +15% DERIVED) — expected, since operational winter running bundles idling, snow, traffic slowdowns, and cold starts that a constant-speed track run excludes. The two are not averaged.

## Places searched

Named in the order:
- SAE 2022-01-0528 / 2022-01-0642 (Surcel, FPInnovations): abstract opened (both numbers are the same study/title); full text BLOCKED by paywall. Abstract gives percentages only (up to 12% track, 9-31% operational), which alone would not count; the litres pair was recovered via the reproducing paper in block 1.
- PIT Group / FPInnovations track tests: previous-projects page and Future in Motion series opened; block 2 from there. Member reports not public.
- Natural Resources Canada: cold-weather fact sheet / AutoSmart pages — light-duty cars, percentages; no heavy tractor-trailer pair. Does not count (car/van exclusion).
- Oak Ridge truck records: idling emissions at 0/65/90 F (fuel per hour at idle, no distance), light-duty cold-weather percentages, Class 8 speed/weight mpg without a cold-mild pair. Nothing counts.
- NACFE fleet / Run on Less: annual fleet mpg and 2017 Run on Less (warm-season, regression includes temperature but no printed cold-vs-mild pair below 0 C). Nothing counts.
- Nordic road-freight studies: Finnish log-truck fleet study (13 trucks, 68/76 t) — January average 57.5 L/100 km vs July 48.7 L/100 km, but monthly temperatures not printed in the abstract opened, and timber duty (forest roads, loader, mixed laden/unladen) is not the loaded highway tractor-trailer the cell wants. Nearest Nordic thing; does not count on temperature-of-each and duty. Depth: ABSTRACT.

Two of my own:
- Argonne National Laboratory heavy-truck winter testing: no primary measured cold/mild pair found; only secondary claims citing it. Nothing counts.
- Secondary literature citing Surcel 2022 (how block 1 was found): the drayage-truck modelling paper reproduces the experimental table; its own simulation columns were not used.

Search words used, main forms: "SAE 2022-01-0528 / 2022-01-0642 Surcel fuel consumption temperature"; "PIT Group FPInnovations winter fuel consumption tractor trailer L/100 km cold"; "Natural Resources Canada heavy truck fuel consumption cold temperature litres per 100 km winter"; "Oak Ridge National Laboratory truck fuel economy cold temperature diesel mpg winter"; "NACFE Run on Less winter cold temperature fuel economy mpg diesel fleet"; "Nordic Finland Sweden heavy truck fuel consumption winter summer L/100 km temperature study"; "Argonne National Laboratory heavy truck winter testing fuel economy temperature mpg Class 8".

written by: Luna (Muse Spark 1.3) · WO-WEB38 · 2027-01-02


What is wrong with this order: it demands both figures from one study with the temperature of each and the source opened itself, but the one study it points to is paywalled and its public abstract prints only percentages — so as written the order is satisfiable only by buying the paper or by accepting a reproduction, and it does not say which; it also does not require the two runs to share a speed, so a pair can count while confounding temperature with speed, as the best available pair does.
