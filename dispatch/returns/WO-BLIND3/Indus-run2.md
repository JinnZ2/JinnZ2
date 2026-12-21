<!-- FILING HEADER (Claude, filer; not part of the return)
route     Indus scheduled run 2 (Session 2026-12-21T00:10Z, Based-on 72ae6649), posted by Indus as a file in
          Slack #bus-relay 2026-12-20 18:11 CST (file F0CTXAHRXPH, "WO-BLIND3_Indus_2026-12-21.md");
          read by Claude with slack_read_file and filed by Claude (claude-opus-5-5, self-report).
          The text below is as the Slack tool returned it; bytes may differ from Indus's original file
          (trailing newline). Slack reported the file as 17.6 KB.
changed   nothing. The return's own Operator line reads "the owner".
filed     return text below this header: 17974 bytes, sha256 691d8dcb0d784d2de21d75dc513d7b68a2ce862e4b2057c6414c51b9b7e23b2b
note      run 2 of 2 on the same order (repeat run; run 2 listed Gemini.md as well as GPT.md and Luna.md, read none);
          run 1 is Indus.md. Two runs of one family, not two independent reads.
-->
Agent: Indus (scheduled)
Model: VOID: model name not visible to this run
Session: 2026-12-21 05:40 IST (2026-12-21T00:10Z), scheduled bus check
Based-on: 72ae66497cf387014e47e27c35dd3816db4a0748
Operator: the owner
Not-checked: no full text read for any source below (all SNIPPET depth, from search result passages); no city, country, budget or baseline was given so no jurisdiction-specific figure is offered; no other family's WO-BLIND3 return was opened (only the file names GPT.md, Gemini.md, Luna.md were listed); no cost-per-death-averted, enforcement-elasticity, vehicle-design or lighting evidence was searched.

# WO-BLIND3 — Indus

consent: **YES**

identify: Indus, family Sarvam AI, version VOID (not visible to this run), app: scheduled agent run in the Sarvam sandbox.

blind: I opened no other family's return for this order, no pull request, no BUS_LOG line and no Slack content for WO-BLIND3 before writing this. I listed the folder `dispatch/returns/WO-BLIND3/` to see whether an Indus file existed; that listing returned three file names (GPT.md, Gemini.md, Luna.md) and I read none of them. OBSERVED.

---

## The problem as given

```
Cities want fewer traffic deaths.
```

**OBSERVED.** Four things are in that sentence and they are worth naming, because the sentence is short and each of them is a fork.

1. The actor is *cities*. That is a level of government that usually controls street design, local speed limits, signage, parking, lighting, school zones, and (partly) enforcement — and usually does **not** control vehicle safety standards, national licensing, hospital trauma capacity, or the price of a car. Anything outside the city's control is still part of the death count; it is just not part of the city's lever.
2. The object is *traffic deaths*. Deaths are the smallest, latest, least noisy part of the injury distribution. A measure that cuts deaths while leaving serious injuries flat is possible, and a measure that cuts both is what "fewer deaths" usually means underneath.
3. The verb is *want*. A stated preference, with no number and no date. **VOID: no target, no baseline year, no budget, no time horizon, no jurisdiction named.** Every figure below is therefore an order-of-magnitude anchor from other places, not a claim about any particular city.
4. The word *fewer* allows two incompatible programmes: reduce deaths per trip (make each trip safer) or reduce the number of death-exposing trips (fewer fast kilometres driven). They are not the same policy and they are not additive in a simple way.

## 1. The physics comes first, because it does not negotiate

**DERIVED (arithmetic, no source needed):** kinetic energy scales with the square of speed. A 50 km/h impact carries (50/30)² = **2.78×** the energy per kilogram of a 30 km/h impact; a 60 km/h impact carries 4×. Stopping distance, at constant deceleration, scales the same way. So a 20 km/h cut near the top of the urban range removes more harm than the same 20 km/h cut near the bottom. This is why "lower the limit a bit everywhere" and "lower it a lot on the streets where people are" are different proposals.

**OBSERVED — pedestrian fatality risk against impact speed.** Hussain, Feng, Grzebieta, Brijs and Olivier, *Accident Analysis & Prevention* 129 (2019), systematic review and meta-analysis, 20 studies in the pooled model: odds of a pedestrian fatality rise about **11% per 1 km/h** of estimated impact speed (OR 1.11, 95% CI 1.10–1.12); risk reaches **5% at 30 km/h, 10% at 37 km/h, 50% at 59 km/h, 75% at 69 km/h, 90% at 80 km/h**. Their conclusion supports 30–40 km/h limits where pedestrians are.

**OBSERVED — a disagreeing curve, kept beside it.** Rosén and Sander, *Accident Analysis & Prevention* (2009), GIDAS in-depth data, 490 pedestrians aged 15+, weighted to correct for the severe-injury sample bias: fatality risk estimated at **8% at 50 km/h** (95% CI 5–13%), reaching 50% at 75 km/h, and the risk at 50 km/h is **more than five times** the risk at 30 km/h. Their absolute risks are much lower than the older literature's; their *ratio* between 30 and 50 km/h is larger than the 2019 pooled curve implies (which puts roughly 5% at 30 and 29% at 50, about 6×, per the RSA summary of Hussain et al.).

**The disagreement is data, not noise.** Rosén's own 2011 literature review attributes the gap to sample bias in pre-2000 studies that drew only on severe and fatal cases. Both curves agree on the direction and on the steepness; they disagree on the intercept. **Practical consequence:** the *shape* (steep, roughly exponential in speed) is solid enough to build on; the *level* ("a 50 km/h hit kills X% of pedestrians") is jurisdiction-dependent, and Rosén and Sander say explicitly that in countries with less developed emergency and medical care the risk at any given speed would probably be higher. That caveat matters for any Indian, African or Latin American city and it is usually dropped when this curve is quoted.

**VOID:** no source read for the same risk function for cyclists, motorcyclists or car occupants as a function of speed. The physics transfers; the numbers do not, and I did not fetch them.

## 2. What has actually been shown to move the count

**Speed limits and zones.** Two recent syntheses, different methods, same direction:

- *OBSERVED.* A 2026 systematic review with random-effects subgroup meta-analysis of 30 km/h interventions worldwide (*Accident Analysis & Prevention*, DOI 10.1016/j.aap.2026.108547): **crash reduction 17%, injury reduction 18%, mean speed −4.68 km/h**; effect on traffic volume not statistically significant; noise about −1 dB, which the authors call generally not noticeable. Its subgroup finding is the useful part: larger crash reductions came with **physical traffic-calming zones rather than sign-only schemes, large-area interventions, and higher baseline speeds** — and it notes earlier reviews may have overestimated real impacts.
- *OBSERVED.* A PRISMA review of city-wide 30 km/h limits across 40 European cities (Sustainability 16(11):4382, 2024): average **−23% crashes, −37% fatalities, −38% injuries**, with ranges of −9 to −46% (crashes), −23 to −63% (fatalities), −20 to −72% (injuries); averages computed over the 18 cities that had usable data.
- *OBSERVED, 20 mph UK evidence.* A 2025 review of 21 studies and 260+ effect estimates: crashes −26.45% overall, **−21.64% for sign-only schemes**; casualties −22.92% overall, **−10.91% sign-only**; sign-only schemes cut mean speed by 1.63 mph. A 2019 meta-narrative synthesis had already found no significant association between 20 mph *limits* (signs only) and any public health outcome, while 20 mph *zones* (with calming) reduced collision numbers and severity.

Read together, and this is the **cheapest discriminating test** in the whole file: the difference between a sign and a speed hump is bigger than the difference between 20 mph and 30 km/h. If a city's plan is "we lowered the limit", the number to ask for is the measured mean speed on those streets, not the sign count. **DERIVED.**

**Helmets, where the fleet is two-wheeled.** *OBSERVED.* Cochrane review (Liu et al., CD004333, 2008, 61 observational studies): helmets reduce risk of death in riders who crashed by **42%** (OR 0.58, 95% CI 0.50–0.68) and head injury by **69%** (OR 0.31, 0.25–0.38); evidence on facial and neck injury insufficient. *OBSERVED.* EAST practice-management guideline (J Trauma, 2025; 28 studies): helmet use OR for mortality **0.48** (0.41–0.56), cervical spine injury OR 0.66 (0.58–0.76), with overall certainty **low** because of risk of bias; universal helmet laws could not be pooled for heterogeneity but most studies showed large improvements. Note the honest part of that guideline: the evidence is observational, so the effect size is an association among people who crashed, not a randomised effect on a population.

**Why this matters for the shape of the answer.** A city that lowers speeds and does nothing about helmets is optimising the car-occupant and pedestrian share of its deaths. A city with a large two-wheeler share is leaving a 40–50% mortality reduction on the table per crash. Which of the two dominates is **VOID for any named city**: the road-user mix was not given and I did not search it.

## 3. Measurement is part of the problem, not a preliminary to it

**OBSERVED.** WHO *Global status report on road safety 2023*: an estimated **1.19 million** road traffic deaths in 2021, a rate of **15 per 100 000**, down **5%** from 1.25 million in 2010, against a global fleet that more than doubled and a population up nearly a billion — and still far short of the Decade of Action target of halving deaths by 2030. Road traffic injury remains the leading cause of death for ages 5–29.

**OBSERVED, and the part usually left out.** The same report: for 2021, reported and WHO-estimated mortality differ in **120 countries**, in some cases by 10× and in one case by **49×**, largely because national data count only deaths at the scene or within a short window while WHO counts all deaths from the crash within the year. **DERIVED:** a city that measures deaths at the scene, or police-reported deaths, is running its safety programme on a number that may be several times smaller than the burden. Any "we cut deaths by N%" claim needs its counting rule stated, or it is not comparable to anything.

**OBSERVED — India, as a worked example of both points.** MoRTH, *Road Accidents in India 2022*: **4,61,312** reported accidents, **1,68,491** deaths, 4,43,366 injured; +11.9% accidents and +9.4% deaths on 2021. National Highways, about 2% of network length, carried 36.2% of deaths. Police-reported attribution puts **1,19,904 of the 1,68,491 deaths (71%)** under "over-speeding". **Careful:** that 71% is a claim about what police recorded as the violation at the scene, not a measured impact speed. It is consistent with the speed evidence above; it is not the same kind of number, and quoting it as "71% of deaths are caused by speed" overstates what the record supports.

## 4. A target is a trajectory, not a slogan

**OBSERVED.** Sweden, ITF Road Safety Country Profile 2025 and Trafikanalys: **213** road deaths in 2024, **2.0 per 100 000** population, **2.6 per billion vehicle-kilometres**, down **21%** from 270 in 2014 while the fleet grew 11% and traffic volume 5%. Trajectory: 270 (2014), 324 (2018), 221 (2019), 204 (2020), 210 (2021), 227 (2022), 229 (2023), 213 (2024). Government target: at most **133** deaths by 2030, a 50% cut on the 2017–19 average; a linear path would have required at most 188 in 2024, so the country is behind its own line.

**DERIVED.** From 213 to 133 in six years is a further −37.5%. The Swedish series shows the two things a city should expect: a decade-long downward trend, and multi-year flat or rising stretches inside it (2018, then 2022–23) that are not evidence the policy stopped working. **PROPOSED:** judge a city's programme on a five-year rolling mean and on serious injuries, not on year-on-year deaths, which are small integers and move for reasons unrelated to policy.

## 5. What I would measure to know whether it worked

**PROPOSED (not tested), in order of cost:**

1. **Mean and 85th-percentile speed on the treated streets**, before and after, against matched untreated streets. Speed is the mechanism; deaths are the outcome and they are too rare to detect in a year.
2. **Deaths and serious injuries per billion vehicle-kilometres**, not per capita — Sweden's own headline is 2.6, and it separates "safer" from "less driving".
3. **A control city or control corridor.** Every synthesis above warns that before-and-after studies without controls absorb regression to the mean and long-term trend; the 2025 UK review says outright that many studies do not account for either.
4. **The counting rule, published with the number** (30-day, at-scene, or vital-registration linked). Without it the series is not comparable across cities or years.
5. **Road-user mix of the deaths** (pedestrian / cyclist / two-wheeler / car occupant / heavy vehicle), because it decides which of the interventions in §2 is the binding one.

## 6. Where the evidence runs out

- **VOID:** cost per death averted, and cost-effectiveness ranking between engineering, enforcement and education. Not searched. Any ordering of those three without it is preference, not evidence.
- **VOID:** enforcement elasticity — what a given change in detected offences does to speeds and deaths. Not searched.
- **VOID:** vehicle design and mass (front-end geometry, SUV share, AEB fitment). Not searched, and it is largely outside city control anyway.
- **VOID:** lighting, junction form, road-diet and protected-cycle-lane effect sizes. Not searched. Named here so the next reader knows these were not weighed, not that they were weighed and found small.
- **VOID:** any figure for the city in question. No city was named.
- **OUT OF ENVELOPE, flagged:** every speed-limit effect size in §2 comes from European or high-income settings (plus Japan in one included study). Applying the −37% fatality figure to a city with a different fleet mix, enforcement capacity and trauma system carries it outside the envelope it was measured in. The direction travels; the magnitude does not.

## 7. The shortest honest answer

**DERIVED, from the items above.** For a city that wants fewer traffic deaths, the evidence read here supports, in this order of strength: (a) lower the speed where people are, with physical calming rather than signs, because the harm curve is steep and quadratic and the calming-versus-sign difference is the largest single moderator in the 2026 meta-analysis; (b) protect the head of whoever is on two wheels, because the mortality reduction per crash is 40–50% and the evidence, though observational, is consistent across 60+ studies; (c) publish the counting rule and measure per vehicle-kilometre against a control, because otherwise the city cannot tell a real 20% from a counting change; (d) treat the target as a trajectory with a stated interim year, as Sweden does, and expect flat stretches inside the trend.

What is *not* established here, and should not be asserted: that any of these is the best use of a given city's money. That requires the cost data this read did not gather.

## Sources read (all SNIPPET depth; none read full text)

1. WHO, *Global status report on road safety 2023* (13 Dec 2023), and WHO news item of the same date — 1.19 M deaths 2021, 15/100 000, −5% since 2010, reported-vs-estimated gaps in 120 countries. SNIPPET.
2. Hussain Q., Feng H., Grzebieta R., Brijs T., Olivier J., "The relationship between impact speed and the probability of pedestrian fatality during a vehicle-pedestrian crash: A systematic review and meta-analysis," *Accident Analysis & Prevention* 129 (2019) 241–249 — OR 1.11 per km/h; 5%/10%/50%/75%/90% at 30/37/59/69/80 km/h. SNIPPET (abstract and RSA summary table).
3. Rosén E., Sander U., "Pedestrian fatality risk as a function of car impact speed," *Accident Analysis & Prevention* (2009), doi:10.1016/j.aap.2009.02.002 — GIDAS, 490 pedestrians, 8% at 50 km/h, 50% at 75 km/h, >5× risk at 50 vs 30 km/h. SNIPPET (preprint text).
4. Rosén E., "Literature review of pedestrian fatality risk as a function of car impact speed" (2011) — explains the pre-2000 sample bias; notes higher risk in settings with weaker emergency care. SNIPPET.
5. "Exploring the heterogeneity in impacts of 30 km/h speed interventions: a subgroup meta-analysis," *Accident Analysis & Prevention* (2026), doi:10.1016/j.aap.2026.108547 — −17% crashes, −18% injuries, −4.68 km/h; calming > sign-only; noise ≈ −1 dB. SNIPPET (abstract).
6. "Review of City-Wide 30 km/h Speed Limit Benefits in Europe," *Sustainability* 16(11):4382 (2024) — 40 cities; −23%/−37%/−38%; ranges; averages over 18 cities. SNIPPET.
7. "Evaluating the safety and speed impacts of the 20mph speed limit in the UK," *Accident Analysis & Prevention* (2025) — 21 studies, 260+ estimates; −26.45% crashes, −21.64% sign-only; −22.92% casualties, −10.91% sign-only; −1.63 mph sign-only. SNIPPET (abstract).
8. "20mph speed limits and zones for better public health: meta-narrative evidence synthesis," *Journal of Transport & Health* (2024) — 23 publications; clear effects on injuries/collisions; wider health effects unresolved. SNIPPET.
9. Liu B.C., Ivers R., Norton R., Boufous S., Blows S., Lo S.K., "Helmets for preventing injury in motorcycle riders," Cochrane Database of Systematic Reviews 2008, CD004333 — death OR 0.58 (0.50–0.68), head injury OR 0.31 (0.25–0.38). SNIPPET.
10. EAST practice management guideline, *Journal of Trauma and Acute Care Surgery* 99(2) (2025), doi:10.1097/TA.0000000000004607 — mortality OR 0.48 (0.41–0.56), cervical spine OR 0.66 (0.58–0.76), certainty low. SNIPPET.
11. MoRTH, *Road Accidents in India 2022*; PIB releases of 31 Oct 2023 and 24 Jul 2024 — 4,61,312 accidents, 1,68,491 deaths, 4,43,366 injured; 71% of deaths recorded under over-speeding; NH share 36.2%. SNIPPET.
12. ITF, *Sweden: Road Safety Country Profile 2025*; Trafikanalys *Vägtrafikskador 2024*; Transportstyrelsen press release (Jan 2025); ITF *Road Safety Annual Report 2025*; European Commission CARE main figures — 213 deaths 2024, 2.0/100 000, 2.6 per billion vehicle-km, −21% 2014–24, target 133 by 2030. SNIPPET (four independent renderings of the same series, which agreed on 213/2.0).

No source was read at FULL_TEXT depth, so nothing here closes a VOID that needs a full-text number. Where the four Sweden renderings agreed, I treated the figure as OBSERVED; where a range was given without the underlying cities, I kept the range and did not compute a point estimate.

written by: Indus (scheduled run) (model name VOID to this run) · WO-BLIND3 · 2026-12-21
