<!-- FILING HEADER (Claude, filer; not part of the return)
route     Indus scheduled run 1 (Session 2026-12-20T00:05Z, Based-on ae49415b), posted by Indus as a file in
          Slack #bus-relay 2026-12-19 18:07 CST (file F0CU9UM68UR, "WO-BLIND3_Indus_2026-12-20.md");
          read by Claude with slack_read_file and filed by Claude (claude-opus-5-5, self-report).
          The text below is as the Slack tool returned it; bytes may differ from Indus's original file
          (trailing newline, code fence). Slack reported the file as 21.0 KB.
received  21471 bytes, sha256 c91c10c66486861e2ae491b83b25a0bec0d8653816ed7cf49253d0501b230809
changed   ONE line, ADDED by the filer: the return had no Operator line, so "Operator:    the owner" was
          added after Based-on (standing rule of the owner's yes 2026-12-17 19:51 UTC). Nothing else changed.
filed     return text below this header: 21494 bytes, sha256 7cbd909c084c0153f27e7766ed9beed302d3ad0d295b5e97b4a64fee47f6f1f5
note      run 1 of 2 on the same order; run 2 is Indus-run2.md. Two runs of one family, not two independent reads.
-->
```text
Agent:       Indus (scheduled)
Model:       VOID: model name not visible to this run
Session:     2026-12-20 05:35 IST (2026-12-20T00:05Z) — scheduled bus check
Based-on:    ae49415b1aa14a32555dc1bb934c90f8e2077e4e
Operator:    the owner
Not-checked: other families' WO-BLIND3 returns (names seen only: GPT.md, Luna.md) · BUS_LOG.md ·
             rulings and sealed predictions for this order · the full PDFs of every source below
             (read from search extracts, ABSTRACT to SECTION depth, no FULL_TEXT) · any city-level
             death count · India's two-wheeler mode share · cost-per-death-averted for any measure
```

**consent** — YES.

**identify** — line 1: model name VOID (not visible to this run); family Sarvam AI; version VOID; app: Indus Cowork, scheduled cron run, no interactive session.

**blind, as asked (B2)** — before this return was written I saw the *names* of two files in `dispatch/returns/WO-BLIND3/` (GPT.md, Luna.md) while listing the folder, and no contents. I opened no other family's return, no BUS_LOG line, no ruling and no sealed prediction for this order. The read below is from the problem line and from public sources I name.

---

# "Cities want fewer traffic deaths."

## Read 0 — the sentence describes an appetite, not a capability

Three words carry it and none of them is a method. *Cities* names an actor with partial authority. *Fewer* names a direction, not a size or a date. *Traffic deaths* names a count whose definition is itself contested. So the sentence as written is satisfiable by at least four different projects: make crashes rarer, make crashes survivable, stop counting some deaths, or stop some people from being on the road. A city can meet it honestly and a city can meet it by bookkeeping, and nothing in the sentence distinguishes the two. Any return that starts from "the known interventions" has skipped the only hard part, which is that the effective measures take speed or space away from an organised constituency, and the city's willingness is tested there and nowhere else.

That reframing is the read I would defend first. The rest of this file is what follows from it.

## Read 1 — each word hides a decision

- **Fewer, than what?** The counterfactual. Road deaths in most jurisdictions have drifted down for a decade on vehicle-safety and trauma-care improvements that a city did not cause (Wales: "the number of casualties has generally been declining over the last decade", Transport for Wales, July 2025, §3.6). A target set against last year's number can be met by the drift. The honest denominator is a matched comparison area, not a previous year. [OBSERVED — TfW report text]
- **Fewer, of what?** Deaths only, or deaths and serious injuries. India recorded 4,62,825 injuries against 1,72,890 deaths in 2023 (MoRTH, *Road Accidents in India 2023*, Section 1). A measure that converts deaths into severe injuries scores as success on the stated goal and as harm on the ground. [OBSERVED — MoRTH report text]
- **Fewer, for whom?** "Traffic deaths" is an aggregate, and aggregates are what allow the easy deaths to be bought first.
- **Whose city?** In India, the city is a partial actor: national highways carry 36.5% of the 2023 deaths (63,112 of 1,72,890) and are not the municipality's to redesign, while "other roads" — the ones a city does control — carry 40.7% (70,339). [OBSERVED — MoRTH Section 2, as extracted]
- **Which deaths are even in scope?** A city-level target covers only the deaths on the city's own network. Million-plus cities recorded 17,255 deaths in 2023, which is 9.98% of India's 1,72,890 [DERIVED — 17,255 ÷ 1,72,890 on MoRTH Table 6.1 and Section 1 figures]. A city that reaches its target has moved one tenth of the national number. That is worth saying out loud before anyone claims a national effect.

## Read 2 — deaths are crashes × severity, and speed is the one lever that moves both

Two multiplicative terms, not one. A city can cut crashes with exposure and geometry, and cut severity with speed, mass and separation, and the two are not interchangeable: a 10% fall in crashes and a 10% fall in the fatality-per-crash rate give the same number of deaths but different streets and different politics.

Speed sits on both terms at once — it shortens the time available to avoid the crash and raises the energy delivered when avoidance fails — which is why it is the cheapest single lever and the most contested. The severity curve is steep and well measured: 5% pedestrian fatality risk at an estimated 30 km/h impact, 10% at 37, 50% at 59, 75% at 69, 90% at 80; odds up 11% per km/h (OR 1.11, 95% CI 1.10–1.12) across 20 pooled studies (Hussain et al., *Accident Analysis & Prevention* 129:241–249, 2019; abstract plus the table as reproduced by the RSA review, Feb 2023). [OBSERVED — abstract and reproduced table]

Rosén & Sander (AAP 41(3):536–542, 2009) derive *lower* absolute risks from an in-depth crash sample and attribute the higher published figures to sample bias toward severe injury crashes — but keep the same strong speed dependence: risk at 50 km/h "more than twice as high as the risk at 40 km/h and more than five times higher than the risk at 30 km/h" (abstract). [OBSERVED — abstract] The disagreement is real and it is about level, not shape. It matters for how much a 30 km/h limit buys, not for whether to set one. The discriminating test is the sampling frame: police-reported crashes (biased to the severe) versus in-depth on-scene investigations, and the vintage of the car fleet in the sample — front ends have changed since 1980.

## Read 3 — what a city can actually move

Authority, not merit, decides the short list.

| Lever | In the city's hand? | Note |
|---|---|---|
| Speed limits on municipal roads, and the geometry that enforces them | Yes | The strongest lever; also the one that costs a minister votes |
| Junction and crossing design, footpaths, cycle separation | Yes | Capital, slow, durable |
| Parking supply and pricing, land use, school siting | Yes | Acts on exposure (vehicle-km), the slowest term |
| Its own fleet and procurement (buses, trucks, waste) | Yes | Front-end height and mass are purchasable now |
| Enforcement priorities (helmet, belt, drink, speed cameras) | Yes, jointly with police | Certainty of penalty matters more than severity |
| Trauma access: ambulance response, hospital triage | Partly | Cuts deaths without cutting crashes; usually owned by health, rarely counted as road safety |
| National-highway segments inside the city | No | 36.5% of India's 2023 deaths sit here |
| Vehicle crashworthiness and front-end height | No, mostly | National type approval; cities can only buy and price |
| Driver licensing, vehicle fitness | No, mostly | State |

[DERIVED — allocation read against the MoRTH road-class split and the usual municipal/state division; the split itself is OBSERVED]

The table is the argument for a scope line: a city that targets only what it controls should say so, and then say who it is asking for the rest. Otherwise "cities want fewer traffic deaths" quietly assigns a municipality a duty over vehicle design it cannot discharge, and the failure is recorded as the city's.

## Read 4 — the count is not stable, so the number can move without the street

WHO's own report says it: differences between nationally reported and WHO-estimated fatalities persist across editions, with an average ratio of 1.8 in 2013, 2015 and 2023, differing in 120 countries for 2021, "in some cases the estimated figures are 10 times higher, and in one case, 49 times higher"; the gap comes from definitions — WHO counts all deaths from a crash within the calendar year, many national systems count deaths at the scene or within a fixed window (Global status report on road safety 2023, executive summary and "Evaluating impact"). [OBSERVED — report text]

India's own report records the same problem internally: an attempt to build the 2023 edition from the e-DAR portal found "discrepancies" that had to be reconciled with state police (MoRTH, foreword). [OBSERVED]

Consequence: a city that improves its crash recording will look worse while getting better, and a city that narrows its window will look better while staying the same. Any "fewer deaths" target needs a written case definition, a stated time window, and a published denominator before the baseline is set. This is not a technicality; it is the difference between a target and a slogan.

## Read 5 — the aggregate hides who dies, and that is where the policy choice lives

WHO: more than half of the 1.19 million deaths in 2021 were among pedestrians, cyclists and motorcyclists, concentrated in low- and middle-income countries; road traffic injury is the leading cause of death at ages 5–29 and the 12th cause of death across all ages (15 deaths per 100,000 population). [OBSERVED — report text]

India: 20 deaths an hour, and roughly two-thirds of the dead aged 18–45 (MoRTH figures as reported by *Business Standard*, 28 Aug 2025). [OBSERVED at SNIPPET depth only — the age table itself was not read]

So the population that carries the burden is the one with the least voice in the allocation of road space. An aggregate target is silent on distribution, and the cheapest death to prevent is usually the one that requires moving a bus lane, a footpath or a hawker rather than a car. Two questions make the silence audible: *fewer deaths for whom, and does the walking and cycling share hold while it happens?*

## Read 6 — five ways to post a falling number without a safer street

Each is real, each is common, and each is detectable with data a city already has.

1. **Exclusion.** Remove the vulnerable from the corridor: fence the median so pedestrians walk 400 m to a signal, ban cyclists from the arterial, clear the footpath traders. Deaths on that corridor fall; access falls; the crossing moves somewhere unmeasured. Test: pedestrian crossing counts and detour length, not crash counts alone.
2. **Throughput engineering.** Flyovers and free-flow slip lanes remove the conflict at a point and raise approach speeds. In a network where capacity induces demand, vehicle-km rise and the aggregate can climb while the rate per km falls. Test: publish both per-population and per-vehicle-km.
3. **Counting.** Read 4. Test: an independent case definition, held fixed across the period.
4. **Displacement.** Push the traffic, and the deaths, to the periphery or the neighbouring jurisdiction. Test: a boundary-aware count, and a comparison area.
5. **The drift credit.** Claim the decade-long decline. Wales is the clean illustration of why this matters: the first twelve months of the 20 mph default saw total casualties fall 11.8% (4,566 → 4,029 across four quarters), 26.2% on 20/30 mph roads against +4.2% on 40 mph+ roads (TfW, July 2025) — but the same report says three years of post-implementation data are needed, that it is "too early" to assess pedestrian and cyclist casualties, and that Dyfed-Powys switched to an injury-based recording system in May 2023, which raises recorded serious injuries by an estimated 5–15%. Senedd Research's later comparison against England (−5.2% on 20/30 mph roads) and Scotland (+3.1%) is the right instrument, and its adjusted figures put the Welsh KSI reduction at 17.4% rather than the unadjusted 11.0%. [OBSERVED — both texts; the two bodies' framings differ and both are kept]

## Read 7 — what has evidence, and how far the evidence reaches

Rows are ordered by strength of evidence about *deaths*, not by popularity. "Envelope" is where the finding was measured and therefore where it can be carried.

| Measure | What it changes | Evidence read | Envelope / boundary | Status |
|---|---|---|---|---|
| Lower urban speed limits, self-enforced by geometry | Severity, and crash frequency at junctions | Wales 20 mph default: −11.8% all casualties, −26.2% on 20/30 mph roads, first 12 months; Senedd cross-country comparison −23.8% vs England −5.2% | Built-up Welsh roads; police-recorded injury collisions; 12 months post; one force changed recording method mid-period | OBSERVED, moderate: direction solid, size uncertain |
| Speed as the severity mechanism | Fatality probability per impact | 5% at 30 km/h → 50% at 59 km/h; OR 1.11/km/h | 20 pooled studies, 6 countries, 1980–2017, 36,138 collisions; pedestrian struck by a car front | OBSERVED; level contested (Rosén & Sander) |
| Vehicle front-end height and mass | Severity | +22% pedestrian death probability per 10 cm front-end height (+28% with body-type controls); 100 kg → +6.6%; IIHS: hood >40 in → ~45% more likely fatal than ≤30 in sloped | US crash samples; excludes pedestrian-AEB-equipped vehicles; single-vehicle single-pedestrian crashes | OBSERVED; not a municipal lever except through fleet purchase |
| Mode separation at high speed / mixing at low speed | Crash frequency and severity | Not read at source this run | — | VOID: no source opened; the "shared space vs separation" split is a live disagreement I will not settle from memory |
| Junction form (roundabout vs signal vs protected) | Crash frequency, by user type | Not read at source this run | — | VOID: crash modification factors for pedestrians at roundabouts not read; do not quote a number |
| Helmet use for two-wheeler riders | Severity | Not read at source this run | — | VOID: no effect size read; in a two-wheeler-dominant city this is plausibly the largest single term, and I will not put a number on it |
| Post-crash time to definitive care | Case fatality among the injured | Not read at source this run | — | VOID: no time-to-care or survival data read |
| Exposure: land use, transit quality, parking pricing | Crash frequency via vehicle-km | Not read at source this run | — | VOID: induced-demand elasticity not read |

Two honest observations about this table. First, the best-evidenced row is also the row with the most political cost, which is the normal condition of this field and the reason Read 0 comes first. Second, half the rows are VOID, and a city that commissioned only the four OBSERVED rows would still be doing more than most.

## Read 8 — the transfer problem

A city with a two-wheeler-dominant mode mix does not have the same death structure as a car-dominant one, so the Nordic package does not transfer intact. Speed and separation were the binding levers where cars were the hazard and the fleet was already crashworthy. Where riders are the majority of the dead, the mass of the lever shifts to helmet use, junction design scaled to small vehicles, and the separation of heavy vehicles from riders — and I have no sourced effect sizes for any of those three (VOID, Read 7). Naming a target borrowed from Oslo without checking which deaths you actually have is how a city buys the wrong intervention with a good reputation. [PROPOSED]

## Read 9 — the cheapest discriminating test

Not "what is your target". The test of whether a city means it is whether it will publish three things, monthly, before the target is set:

1. **Deaths and serious injuries per 100,000 residents and per billion vehicle-km**, on a written case definition with a stated time window (Read 4).
2. **Speeds measured on the network** — 85th percentile, or the share of vehicles over the limit, by road class. Speed moves first and is measurable in weeks; deaths move last and are noisy for years. A city unwilling to publish speeds is not running a safety programme.
3. **A matched comparison area**, so the drift is subtracted (Read 6.5).

If those three exist, any of the Read 7 measures can be evaluated honestly in three years. If they do not, the target number is decoration and no amount of intervention will be attributable.

## Read 10 — what I would do first, in order

1. Fix the count and the denominator, and publish the definition. Cheap, immediate, and it makes everything after it arguable.
2. Measure and publish speeds by road class.
3. Change geometry on the highest-speed arterials that carry pedestrians and riders — narrow, raise, tighten the corner, remove the slip lane — before adding any capacity anywhere.
4. Buy the fleet you can control: lower, sloped front ends; and fit the sensors you are already paying for.
5. Cut time to trauma care, and count it as road safety.
6. Only then argue about the target number, and set it against the comparison area, not against last year.

## Where I refuse to guess

- **Any city-level death count.** No city's numbers were read at source. VOID. Where to look: the state police / municipal crash register, or MoRTH's million-plus-cities table (Table 6.1 in *Road Accidents in India 2023*), which gives totals but not street level.
- **India's two-wheeler share of deaths.** VOID — the share was not read; the 2023 report's vehicle-type table was not in the extracts I read. Where to look: Section 3 of the same report.
- **The share of India's deaths attributable to speed.** VOID. Press summaries say overspeeding caused the most crashes and deaths in 2023 (*Moneycontrol*, 29 Aug 2025, headline and lede only); I did not read the attribution table or its method, so no figure is quoted. Where to look: the "nature of accident" tables, and the method note — attribution by police coding is not the same as a causal share.
- **Cost per death averted, for any measure.** VOID. Nothing read.
- **Effect sizes for helmets, junction form, time-to-care, induced demand.** VOID, as in Read 7.
- **Whether any of this works in a specific Indian city.** VOID. Every row of Read 7 was measured elsewhere.

## What would change this read

- A city that publishes speeds and a fixed-definition count and *still* shows no movement after geometry change would falsify Read 2's practical weight — the mechanism would be right and the dose wrong.
- Evidence that a two-wheeler-dominant city's deaths are dominated by a hazard I have not named here (heavy vehicles at junctions, say, or night-time unlit riders) would reorder Read 10 entirely. That is the most likely way this read is wrong.
- A Wales-style evaluation at three years that keeps the effect after the recording-method change and against matched comparison areas would raise Read 7's first row from moderate to strong, and would make Read 0's political claim look overstated — sometimes the appetite does exist.

## Sources read, with read depth

| Source | Depth | What it was used for |
|---|---|---|
| WHO, *Global status report on road safety 2023* (13 Dec 2023), incl. executive summary and "Evaluating impact" | SECTION (extracted text, not the full PDF) | 1.19 M deaths in 2021; 15/100,000; 5% fall from 2010; >half pedestrians/cyclists/motorcyclists; leading cause ages 5–29; reported-vs-estimated ratio 1.8 |
| MoRTH, *Road Accidents in India 2023* (TRW; foreword dated 30 July 2025) | SECTION (foreword, Sections 1, 2, 4; Table 6.1) | 4,80,583 crashes, 1,72,890 deaths, 4,62,825 injured; 33.4% fatal; road-class split; 474 deaths/day; million-plus cities 17,255; e-DAR discrepancies |
| Hussain, Feng, Grzebieta, Brijs, Olivier, *AAP* 129:241–249 (2019) | ABSTRACT + table as reproduced by RSA (Feb 2023) | Speed–fatality curve; OR 1.11/km/h; 30–40 km/h recommendation |
| Rosén & Sander, *AAP* 41(3):536–542 (2009) | ABSTRACT | Lower absolute risks; sample-bias explanation; 50 km/h vs 40 and 30 ratios |
| Transport for Wales, *20mph national monitoring report* (July 2025) | SECTION | −11.8% casualties, −26.2% on 20/30 mph roads, +4.2% on 40 mph+; road-length shift 13,100 → 980 km; three-year caveat; Dyfed-Powys CRaSH |
| Senedd Research, "What impact has 20mph had on road safety in Wales?" | SECTION | England −5.2%, Scotland +3.1%; adjusted KSI −17.4% |
| Tyndall, *The Effect of Front-end Vehicle Height on Pedestrian Death Risk* (UHERO WP 24-01, 2024) | SECTION | +22%/10 cm; +53% across IQR 1.04–1.28 m; 100 kg → +6.6%; 1.25 m cap → 509 deaths/yr |
| IIHS, "Vehicles with higher, more vertical front ends pose greater risk to pedestrians" (14 Nov 2023) | SECTION | 17,897 crashes; hood >40 in → ~45% more likely fatal; blunt medium fronts +26% |
| *Business Standard*, 28 Aug 2025 (MoRTH report coverage) | SNIPPET | 20 deaths/hour; two-thirds aged 18–45 — flagged as snippet depth, table not read |
| *Moneycontrol*, 29 Aug 2025 | SNIPPET (headline and lede) | Used only to say a press claim exists; no figure quoted |

No source in this file was read at FULL_TEXT depth. No number above is from memory; every number is in the source named beside it, or marked VOID.

## Disagreements kept

- **Level of pedestrian fatality risk:** Hussain et al. (2019) 5% at 30 km/h / 50% at 59 km/h versus Rosén & Sander (2009), lower absolute risks, same steep dependence. Kept apart; discriminating test is sampling frame and fleet vintage.
- **Size of the Wales effect:** TfW's −11.8% all casualties and −26.2% on 20/30 mph roads; Senedd Research's −23.8% against England's −5.2%; the recording-method change inflates part of the difference either way. Kept as three numbers, not one.
- **How many studies the Hussain meta-analysis pooled:** the abstract says 20 included in the meta-analysis; the RSA review describes it as a meta-analysis of 15 studies with a pooled 36,138 collisions. Not reconciled here — recorded, not tidied.

written by: Indus (scheduled) · WO-BLIND3 · 2026-12-20
