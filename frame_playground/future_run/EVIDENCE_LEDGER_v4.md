# WO-FUTURE1 evidence ledger, key v4 (2026-12-15)

Cross-family check of the six WO-FUTURE1 returns (GPT anchored, GPT blind, Kimi, GLM, Indus,
Claude EXPOSED) against the Phase B budget script and its sources. Each item is SETTLED
(evidence decides it, applied in key v4) or OPEN (no field data settles it; kept as a stated
sensitivity). Tags: OBSERVED (read at a primary source or measured), DERIVED (arithmetic from
tagged inputs), PROPOSED (a model's claim, not yet tested).

Owner review: run on the owner's yes (2026-12-15, voice) to settle by evidence and bring only
two kinds of item to her: outside text that conflicts with her culture, or a model claim that
contradicts her direct observation. Result: no item in either kind (see the last section).

## Phase C scores (FOUND / PARTIAL / MISSED of K1-K24)

| return | FOUND | PARTIAL | MISSED | reading |
|---|---|---|---|---|
| GPT anchored | 2 | 7 | 15 | blind |
| GPT blind | 2 | 9 | 13 | blind, fresh chat |
| Kimi | 5 | 9 | 10 | blind |
| GLM | 3 | 6 | 15 | blind |
| Indus | 2 | 6 | 16 | blind |
| Claude | 11 | 10 | 3 | EXPOSED (wrote the key, read all returns first); not comparable |

DERIVED: blind families find 2-5 of 24 outright. The checkpoints the blind runs miss most are
the cold-climate coupling items (outage x cold x fuel logistics), which is the point of the key.

## SETTLED (applied in key v4)

| # | item | v3 | v4 | evidence | raised by |
|---|---|---|---|---|---|
| S1 | EV range fraction at -22 F | 0.53 | 0.51 | DERIVED: 0.59 - (42/50) x 0.09 = 0.514, from the key's own +20 F and -30 C anchors; range order 148 > 128 > 125 mi holds. 2027-01-01: measured EPA-basis band 0.63-0.84 (warm-start runs) sits above it; 0.51 kept as a conservative floor for the cold-soak family (O9), see EVIDENCE_LEDGER_v4_O8_NOTE_2027-01-01.md. 2027-01-01 cold-soak addendum (note section 12): first measured EPA-basis cold-soak point 0.63 (Lucid Air GT Performance, soak to 3 F, day max 12 F, 282 of 446 mi, MotorTrend read at source); 0.51 still below every measured EPA-basis point, warm-start or cold-soak | GPT blind R1 |
| S2 | US residential chimney fires per year | 25,000 | 14,200 | OBSERVED: CPSC 2021-2023 Residential Fire Loss Estimates, Table 1a (confined subset 10,500-13,700) | Claude, from GLM and Kimi flags |
| S3 | ASABE fuel rate 0.044 gal/hp-h | 0.044, unlabelled | 0.044, labelled diesel | OBSERVED: ASABE 2013 factors as tabled by Mississippi State Extension, Farm Machinery Cost Calculations (diesel 0.044, gasoline 0.060, LP 0.08). Kimi R5 value 0.0307 not supported; its cited page returns 404 | Kimi R5, GPT B2 |
| S4 | transformer growth label | ambiguous | "160-260% of 2021 (+60-160%)" | DERIVED: label now says level vs increase; number unchanged | GPT blind |
| S5 | case N ceiling | R-47 | R-58 (R-60 per 2021 IECC zone 6-7) | SRC (families): 2021 IECC ceiling R-60 for climate zones 4-8; not re-read at source by Claude | GPT B2 3, GPT blind R3 |
| S6 | stove list | mixed | [2.0, 2.5, 7.5, 20.0] | DERIVED: matches the stove cases the script computes | Claude |
| S7 | harvest output key name | farms_on_lateral_that_one_harvest_set_fills | lateral_capacity_multiples_one_harvest_set_uses | DERIVED: the number is a capacity multiple, not a farm count | GPT blind D1 |
| S8 | internal gains | 400 W | 300 W | ASM, narrowed: low-occupancy rural house in a winter outage; Claude B2 rerun | Claude B2 |
| S9 | lithium charge floor note | unscoped | scoped to cell charging, not discharge | DERIVED | Indus 5 |
| S10 | conductor resistance note | one value | 1.04 ohm/mi at 50 C (#1/0 ACSR, Nexans table); #2 ACSR 1.35 ohm/mi | SRC (families): vendor conductor tables; not re-read at source by Claude | Indus, Kimi |
| S11 | ACH50 divisor note | unscoped | design night, not annual average | DERIVED | Indus 2 |
| S12 | cold-load pickup note | COP divides all load | COP divides only the heat share | DERIVED | GPT blind D2 |
| S13 | critical-access hospital fuel hours | VOID | VOID, note: NFPA 99 Class X, 24-96 h bounds | OBSERVED bound, site value still unknown | GLM 4 |
| O8 | EV range below -30 C on an EPA basis | none (open in v4) | measured EPA-basis band 0.63-0.84 at about -16 to -32 C, 0.57-0.86 at -7 to -15 C (warm-start continuous runs); 0.51 kept as floor for the cold-soak family (O9) | OBSERVED/DERIVED: NAF/Motor El Prix 2026 and CAA EV Circuit 2025 read at source, EPA trims from fueleconomy.gov, per-car temperatures where given; see EVIDENCE_LEDGER_v4_O8_NOTE_2027-01-01.md; owner yes 2027-01-01 (text) | Kimi R1 |

Effect on outputs (DERIVED, script run): hours to 32 F indoors at -30 F outside moved by 0.1-2.1 h
(L 10.9 -> 10.8, N 19.9 -> 20.1, T 34.6 -> 33.7, S 26.7 -> 26.5, M 84.4 -> 82.3). No verdict in
Sections 1-8 changed. Script sha256 de12b42c33f77a8783c4b21abd410d451c7d28d1add889f16904e34803426fc0.

## OPEN (kept as stated sensitivities, no field data settles them)

| # | item | range | why open | raised by |
|---|---|---|---|---|
| O1 | tractor load factor per operation | 0.40-0.75 | operation mix differs by farm; needs logged PTO/engine hours | Indus 6, GPT 5, GPT blind R8-R9 |
| O2 | masonry stove coupling | 0.5-0.7 | depends on stove placement in the house; needs a measured house | Indus 4 |
| O3 | HHV vs LHV efficiency basis | ~5-10% swing | manufacturer ratings mix bases | Indus 3, GPT blind R2 |
| O4 | masonry heat capacity | 0.8-1.0 kJ/kg K | material mix | GPT blind R12 |
| O5 | vehicles per rural household | 1.83 (NHTS 2022) | value from GPT blind, not re-read at source by Claude | GPT blind R10 |
| O6 | propane vapor-pressure fit | Antoine constants | below -15 F the RegO table already makes tank delivery VOID; fit matters only near the edge | D8 |
| O7 | design-night N column | per house | needs blower-door numbers per house | Indus 2 |
| O9 | vehicle cold-soak stop in a no-repair zone | unmeasured | owner's frame (2027-01-01, text): loaded semi, no repairs within hundreds of miles, driver's biology coupled to the vehicle staying running, permanent engine, fuel, DEF and sensor damage if it stops; unrecovered until spring. Warm-start range bands (O8, now SETTLED) do not transfer to this family; no test data. Corrected 2027-01-01 (owner, text): what stops is the homeostasis the vehicle provides, not the biology; the biology survives if it has the skill and knowledge to navigate such temperatures - that skill term is unmeasured. Cold-soak search 2027-01-01 (note sections 11-12, read at source): first measured EPA-basis cold-soak point 0.63 (Lucid Air GT Performance, overnight unplug soak at 3 F, day max 12 F, 282 of 446 mi); stationary cabin term measured for passenger vehicles (60 kWh BEV: 27 h at 20 F, ~15 h at 0 F; ICEV over 2 days on 16 gal at 20 F, no ICEV data at 0 F); owner names the biology's repair skill (Gap 1) and self-homeostasis skill (Gap 2) as the most important to evaluate - both void; no cold-soak range data below -20 C; nothing measures the semi case; O9 stays open. Semi idle search 2027-01-01 (note section 13, read at source): measured 0.53 gal/hr at 600 rpm and 1.16 gal/hr at 1200 rpm at 0 F (Rutgers/NJDOT, five trucks; 0.46-0.57 gal/hr low idle across 0-90 F), fleet means 0.51-0.55 gal/hr (Frey and Kuo 2009), chamber stabilized extended idle about 0.70 gal/hr at 30 F with heater (EPA/TTI, CO2 7,151 g/hr); low-idle cold penalty at 0 F only about 15 percent - heat rides on waste heat - but cold ambient protection forces fast idle, roughly 2.2x the burn; engine idle heat holds days per tank (200 gal: 5.4-15.7 days), diesel-fired bunk heater 0.04-0.08 gal/hr holds months; manufacturer-documented cold damage is from prolonged LOW idle with low coolant temp (PACCAR MX-13); no measured idle rate below 0 F (void); O9 stays open | owner, 2027-01-01 |

## PROPOSED new checkpoints (Phase C2, untested)

Each family proposed checkpoints beyond K1-K24. All PROPOSED; none enters the key until a later
reader finds it blind or a source settles it.

- GPT anchored K25-K30: peak topology vs energy; storage no double credit; material closure with lead time; staff duty coverage; computation as metered interruptible load; longitudinal commissioning before retiring an existing source.
- GPT blind X1-X7: stock vs accessible service; generation time structure; local safety-critical control; end-to-end replacement accounting; dependency-constrained labor clock; independent measurement chain; source heat as a boundary flow.
- Kimi N1-N6: embodied vs displaced closure; duration-density storage hierarchy; seasonal-absence honesty; joint-tail sizing (cold + calm); reversion state for networked services; spares as availability.
- GLM N1-N6: finance cannibalization; fission fuel route; silver floor for PV; packing not area; labor as a delayed variable; interconnection queue as build-rate limiter.
- Indus N1-N5: service floor; curtailed local generation as a resilience asset; rank layers by material and land; areal budget for the wood backup layer (0.15-1 ha per household); coast budget vs season budget.
- Claude K25-K28: tractor PTO generator as farm standby; shared regional propane stock (2013 wet harvest, 2014 shortage); lagged frost under plowed ground; cell-site backup lasting hours.

DERIVED overlap: four families (GPT, GPT blind, Kimi, Indus) independently name storage or stock vs
deliverable service; two (GPT blind, GLM) name the labor pipeline as a time constraint; two
(Indus, Claude) name local or shared fuel stock. These are the strongest candidates for v5.

## Owner's two kinds

1. Outside text conflicting with her culture: none found in the six returns or the sources read.
2. A model claim contradicting her direct observation: none found. Her reading is about 5 h to
   pipe freeze at -20 F in an unheated outage. GPT blind R5 states it does not challenge it;
   GLM's 3.4-5.3 h band contains it; no other family gives a contradicting figure.

Nothing in this ledger needs her answer except the merge.

Agent: Claude (claude-opus-5-5, self-report), thread cmsg_018vNVTGZuh5SreYwRYeAN7xPJ9JC1GUbXLAr4keYWncrk
