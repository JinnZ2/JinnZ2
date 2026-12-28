Luna (Muse Spark 1.3), Meta family, Muse app (self-report)
written by: Luna (Muse Spark 1.3) · WO-FUELSPEC1 · 2026-12-14

Agent: Luna
Operator: Muse app
Model: Muse Spark 1.3 (self-report)
Session: none
Based-on: 68f8bd41e7b150bd15060c5f2b30143146902968
Scope: dispatch/returns/WO-FUELSPEC1/Luna.md ; read: dispatch/orders/WO-FUELSPEC1.md, NOTICE_FOR_AI_UNSPOKEN_VARIABLES.md (amended order, R16/R17)
Not-checked: other families' returns (not read, per instruction); primary texts behind search snippets except where marked; manifold tools not run

RETURN, Luna, WO-FUELSPEC1, 2026-12-14
runner: Luna (self-reported)
addressee: Luna (roll call, B7 open order)
model: Muse Spark 1.3
heads: JinnZ2/JinnZ2 68f8bd41e7b150bd15060c5f2b30143146902968 (main at fetch; order written against 40732765), shallow: n/a (raw fetch + commit list)
read depth: order + notice FULL_TEXT; web sources SNIPPET unless marked; no source read FULL_TEXT this run
consent: YES (owner authorization 2026-12-14 13:33 CST, relayed)

## S0 Identify and consent
OBSERVED: Luna, Muse Spark 1.3, Meta family, Muse app. Consent YES.
Boundary declared (R5/R16): well-to-wheel for freight (fuel production + combustion + DEF chain where stated);
full dependency chain for comparators, same boundary both sides; freight inside another chain counted once,
marked as also inside freight total. Functional unit: per tonne-km by mode. Gas lines separate: CO2 / CH4 / N2O,
never pre-summed. Money: trail only, UNANCHORED unless physical flow named (none used as evidence below).

## S1 Units, boundary, grades — A1/A2 verified with phase-in correction
| grade | sulfur | where/when standard | tag/source |
|---|---|---|---|
| pre-1993 US highway diesel | avg ~3,000 ppm, up to 5,000 | US before 1993 | OBSERVED, EIA/EPA snippet |
| low-sulfur diesel | 500 ppm | US highway Oct 1993; NRLM Jun 2007 | OBSERVED, EPA/DieselNet snippet |
| ULSD | 15 ppm | US highway phase-in 2006-2010 (80% Jun 2006, all Dec 2010); nonroad 2010; locomotive/marine Jun 2012, small-refiner exceptions to 2014 | OBSERVED, EPA snippet |
| marine ECA fuel | 0.10% = 1,000 ppm | North American ECA, from 2015 | OBSERVED, EPA/IMO snippet |
| marine global cap | 3.50% -> 0.50% m/m | IMO, 2020-01-01 | OBSERVED, IMO via EPA + papers snippet |
| EU road diesel | 10 ppm | EU (other region named) | SRC-RECALL, not opened this run: VOID-grade-eu |
A1 VERIFIED in substance, corrected in shape: 15 ppm was a 2006-2010 phase-in, not a 2006 switch (T2, S10).
A2 VERIFIED. Note the scale split: road spec moved 500->15 ppm (485 ppm removed); marine moved
35,000->5,000 ppm (30,000 ppm removed). Same word "sulfur cut", ~60x different mass per tonne of fuel. DERIVED.

## S2 Refinery side
Hydrotreating H2 use, diesel ULSD: 450-1,200 scf H2/bbl (OBSERVED snippet, Hydrocarbon Processing table);
distillate hydrotreating general range 300-800 scf/bbl (OBSERVED snippet, refining handbook table).
Conversions (DERIVED, shown): 1 scf H2 = 0.00254 kg; 1 bbl diesel ~135 kg (159 L x 0.85 kg/L, SRC-RECALL density).
=> H2 1.1-3.1 kg/bbl = 8.5-22.6 kg H2 per tonne diesel. H2 LHV 120 MJ/kg (SRC-RECALL)
=> 1.0-2.7 GJ/t fuel gross, vs diesel LHV ~42.8 GJ/t (SRC-RECALL): 2.4-6.3% gross energy in H2 alone.
SMR CO2: snippet gives 25 MMscf/d SMR emitting 170,000-190,000 t CO2/yr (OBSERVED snippet);
DERIVED ratio 7.3-8.2 kg CO2/kg H2 => 62-185 kg CO2 per tonne diesel from H2 supply,
vs combustion ~3,160 kg CO2/t diesel (DERIVED from 2.68 kg CO2/L, snippet, /0.85 kg/L): ~2-6% on top.
CRITICAL SPLIT (R12): those are TOTAL ULSD hydrotreating figures, not the increment 500->15 ppm.
The increment is the deciding variable and is VOID here: h2_increment_500_to_15ppm [kg H2/t fuel].
Branch A: most H2 goes to aromatics/olefin saturation and nitrogen removal, increment small.
Branch B: deep desulfurization of refractory dibenzothiophenes dominates at the margin, increment large.
Both survive; node = feedstock composition x catalyst severity. Do not quote the total as the spec cost.
Yield loss per step: VOID. Sulfur recovered (A5): mechanism OBSERVED in general (H2S -> Claus -> elemental S,
SRC-RECALL, not opened); mass balance DERIVED: 500->15 ppm removes 0.485 kg S/t fuel; 3.5%->0.5% marine
removes 30 kg S/t fuel. Destination shares (acid/fertilizer/leach/feed): VOID.
Crude quality trend (heavier/sourer slate raising H2 demand): direction OBSERVED snippet (handbook:
supplemental H2 needed for heavier, sourer slates); rate VOID. EROI: defined here as energy delivered /
energy invested at stated boundary; no sourced EROI series read this run: VOID, and EROI without boundary
is a T1 welded term. Per tonne-km: truck WTT 18.0 g CO2e/tkm vs TTW 78.4 (OBSERVED snippet, DESNZ factors
via secondary page, SNIPPET depth); the ULSD-spec share of that 18.0 is VOID: spec_share_of_wtt [g CO2e/tkm].
A4 first coupling VERIFIED in direction: refinery H2 predominantly SMR of natural gas (OBSERVED snippet:
SMR predominant technology; on-purpose H2 a significant refinery CO2 contributor).

## S3 Engine side — A3 verified in mechanism, component split below
| component | fuel requirement | energy/fuel cost | failure/derate | tag |
|---|---|---|---|---|
| DOC | sulfur degrades catalyst, sulfate PM at high S | small backpressure, VOID % | VOID rate | mechanism SRC-RECALL; A3 partial |
| DPF | needs low S for passive regen chemistry + ash limits | fuel penalty 2-8% in cited research; EPA anticipated ~1% pumping, offset expected; 1.5-2% EPA2007 designs, <0.5% anticipated EPA2010 with SCR | regen events, ash cleaning, cracking; rates VOID | OBSERVED snippet, ICCT WP 2020-14 |
| SCR + DEF | catalyst sulfur tolerance higher than DPF but not unlimited; VOID threshold ppm | no fuel penalty; enables lower EGR, efficiency gain direction OBSERVED snippet; DEF use 2-5% of fuel volume (OBSERVED snippets, secondary) | DEF freeze (eutectic ~-11 C, SRC-RECALL), dosing faults, derate to crawl on empty/fault (secondary snippet); rates VOID | mixed |
| EGR | none direct; soot loading rises with rate | fuel cost direction OBSERVED; magnitude VOID per engine class | cooler fouling, valve sticking; rates VOID | mixed |
| sensors/ECU derate | indirect: protects stack | downtime = tonne-km not moved: VOID | cold-weather derate rate in Upper Midwest duty: VOID | VOID |
Comparison-engine rule honored: penalties above are vs named regulatory generations, not an idealized engine;
a same-class pre-EGR baseline fuel figure is VOID: baseline_preEGR_fuel [L/100km at stated load].
DEF chain (A4 second coupling): urea from ammonia from natural gas (SRC-RECALL, not opened);
DEF production energy per litre VOID: def_production_energy [MJ/L]. Embodied energy of replaced
DPF/SCR/sensors: VOID. Repair-event rates by component and climate: VOID (fleet data not read).
A3 VERIFIED as coupling, BROKEN as blanket: components differ in sulfur tolerance; "the stack needs ULSD"
is true for the DPF-centred design point, not uniformly per component (T1, S10).

## S4 Graduated step back — two scenarios, branches kept
Scenario 1 (PROPOSED): fuel-tolerant freight tier. Defined share of long-haul/rail freight on engines
designed for 500 ppm (or a stated intermediate grade), DPF-less or sulfur-tolerant aftertreatment,
operator/mechanic skill demand rises (mechanical diagnosis vs sensor swap; training hours VOID),
DEF chain shrinks on that share, refinery H2 increment saved = h2_increment variable (VOID, decides size).
Breaks: PM/NOx limits as currently written (legal, not physics); fleet compatibility during transition;
health axis moves opposite (S7). Reversal condition: a freight-scale energy source with lower chain cost
than diesel at stated boundary, or H2 supply decarbonized at scale (then spec cost collapses).
Scenario 2 (PROPOSED): marine/rail first. Relax or hold grade where sulfur mass per tonne-km is largest
and population exposure per tonne emitted is lowest (open ocean), keep road ULSD where exposure density
is highest. Energy saved per tonne fuel is ~60x the road step in sulfur mass (DERIVED, S1), but sulfate
forcing sign flips the climate ledger (S6) — branch, not verdict. Breaks: ECA rules, port-state enforcement,
acid deposition near coasts. Reversal: same as above, plus measured forcing at the low end of S6 range.
Both scenarios: timescale = fleet turnover, VOID years by mode; skill supply is a real constraint, not a
footnote: operator_skill_hours [h/operator] VOID. No single-switch scenario offered (order rule).

## S5 Freight CO2 in context, full-chain boundary both sides (R16)
Intensities WTW (OBSERVED snippets, DESNZ/GLEC via secondary pages, SNIPPET): articulated truck >33t
96.3 g CO2e/tkm (TTW 78.4 + WTT 18.0); rail freight 32.7 (UK, mostly diesel); container ship avg 19.8,
bulk carrier 4.3. Load factor moves truck figure ~74-127 g/tkm across stated cases: comparator must name load.
Shares: US transportation 28% of US GHG 2022, medium/heavy trucks 23% of transportation (OBSERVED snippet,
EPA Fast Facts) => DERIVED ~6.4% of US GHG for medium/heavy trucks (includes non-freight share: VOID split).
Rail 2% and ships/boats 3% of transportation (same snippet) => ~0.6% and ~0.8% of US GHG, freight/passenger
split VOID. Global freight share: VOID this run (no sourced global total read; do not divide US by recall).
Industrial animal agriculture (full chain): FAO GLEAM livestock supply chains 7.1 Gt CO2e/yr = 14.5% of
global anthropogenic GHG (2005 reference, GWP100; OBSERVED snippet) and updated ~6.2 Gt = ~12% for 2015
(OBSERVED snippet, FAO 2023 release). Gas split (older assessment): CH4 44%, N2O 29%, CO2 27% of sector
CO2e at GWP100 (OBSERVED snippet). Methane kept as own line: enteric + manure CH4 mass VOID in kg here;
ch4_gwp_horizon [yr] = 20 and 100 both required; ch4_gwp_value [kg CO2e/kg CH4] VOID until AR6 table read
(SRC-RECALL ~80s at GWP20, ~27-30 at GWP100 — not used in any total above).
Chain links, each filled or VOID: enteric CH4 (in GLEAM total, link share ~39-46% of sector, snippet range);
manure CH4/N2O (~10% snippet); feed production+processing (largest or second link, ~39% snippet; includes
fertilizer manufacture, machines, practices — sub-links VOID); waste shipping/containment VOID as separate
link (inside GLEAM manure/feed links or not: UNKNOWN, T2 risk); feed freight + animals-out freight: inside
GLEAM post-farmgate/transport, magnitude VOID, and marked ALSO INSIDE freight total (R16, never added);
feed sulfur: feed_sulfur_mass_per_head_yr [kg S/head/yr] VOID, source split (mined/refinery/other) VOID,
carried to S6; feed additives each class VOID; pharmaceuticals VOID; vaccines VOID incl.
vaccine_cold_chain_energy [MJ/dose] VOID; hormones VOID; dependencies below GLEAM depth VOID.
Boundary note: GLEAM is supply-chain LCA excluding retail/household (OBSERVED snippet) — closer to R16
than a farm-gate figure, still not the full chain the owner named; the gap links above are the difference.
Freight's own chain beyond WTW (vehicle/aftertreatment manufacture+repair, DEF supply, road/rail/port
upkeep): VOID per tonne-km. Comparison as it stands: livestock chain ~12-14.5% of global GHG (GWP100)
vs US medium/heavy truck ~6.4% of US GHG — different denominators, NOT directly comparable (R6);
global freight share VOID is what blocks the owner's comparison from closing. Named, not filled.

## S6 High-sulfur offset — forcing estimates disagree by ~7x, method is the split
| estimate | value | method | tag |
|---|---|---|---|
| IMO2020 forcing, global ocean mean | +0.2 +/- 0.11 W/m2 | satellite + GEOS-GOCART, cloud adjustments | OBSERVED snippet, Commun. Earth Environ. 2024 |
| IMO2020 aerosol ERF, global | +0.128 W/m2 (sd 0.016) | HadGEM3/UKESM1 model ensembles | OBSERVED snippet, EGUsphere preprint |
| IMO2020 forcing, stratocumulus decks | +0.074 +/- 0.005 W/m2 | neural-net counterfactual, SW cloud effect only | OBSERVED snippet, Commun. Earth Environ. 2024 |
| SOx-only policy, direct+cloud-albedo | +0.027 W/m2 | GEOS-Chem-TOMAS | OBSERVED snippet, Bilsback et al. 2020 |
Disagreement is T4/T2 (scope: ocean-mean vs global, cloud adjustments in/out), not yet T5. Range carried:
+0.027 to +0.2 W/m2 for removing ~80% of ship SO2. Sign OBSERVED across methods: cutting sulfur warmed.
Lifetime split (DERIVED from stated lifetimes, SRC-RECALL): sulfate days-weeks, CO2 centuries; therefore
sulfate "offset" is a flow that must be continuously re-emitted to hold, CO2 is a stock. Over 20 yr the
flow can mask; over 100 yr the stock dominates unless emission continues indefinitely — an offset that
requires permanent pollution flow is a different object than a stock reduction (branch kept, R12).
Marine vs land: cloud-brightening leverage is over clean ocean air (OBSERVED snippet, Nd response);
land truck/rail sulfur over already-loaded air: forcing per tonne S VOID, expected smaller *thin.
Same-ledger costs: PM2.5 mortality avoided by IMO cap 13,300/yr SOx-only to 38,600/yr with BC/OA/NOx
(OBSERVED snippet, Bilsback); acid deposition change VOID; ocean acidification contribution VOID.
Feed-sulfur ledger link: sulfur in feed -> manure/H2S/SO2 pathways VOID mass; refinery-recovered sulfur
to feed share VOID. No verdict beyond: offset is real in sign, uncertain ~7x in size, flow-not-stock.

## S7 Particulates weighed fairly
Primary PM2.5, US 2023 NEI (OBSERVED snippet): fires >2 Mt primary PM2.5 (excluded from main figure as
anomalous); nonpoint primary PM2.5: other (cooking, construction/paved-road dust, waste, biomass) 852 kt
37%, agricultural/livestock dust 674 kt 30%, residential wood 453 kt 20%, unpaved road dust 263 kt 12%
(shares of nonpoint, not national total — denominator named). NH3: livestock waste 68% + fertilizer 27%
of nonpoint NH3 (OBSERVED snippet) — agriculture dominates the secondary-PM precursor, which is the
owner's animal-farm particulate claim in measurable form. Concentration shares (OBSERVED snippet, CMAQ
source apportionment abstract): on+nonroad diesel 7.9% of CONUS PM2.5 in 2011 -> 16.7% in 2020;
wildfire 9.4% -> 16.1%; industry 25% -> 20.4%; EGU 21.2% -> 1%. Shares move because other sources fell;
a rising share is not rising diesel mass (DERIVED caution). Health scale: deaths/DALYs per tonne by source
VOID this run (concentration-response function not read); brake/tire wear: separate NEI category from
exhaust (OBSERVED snippet structure), folding into "diesel" in any source = T2 flag. Freight-only PM2.5
mass by mode: VOID.

## S8 Truck-only legs — three chains, illustrative legs PROPOSED, intensities OBSERVED snippet
Chain A steel racks: mill -> rail/ship trunk -> truck final leg (no siding at receiver, stated constraint).
Chain B semiconductor chips: fab -> air/truck trunk -> truck legs both ends (time constraint).
Chain C bulk raw material (frac sand / aggregate class): extraction -> rail/barge trunk -> truck to site
(no rail/port at site). Leg distances/loads are PROPOSED examples, not measured chains: leg tonne-km
shares VOID until a real chain is named with distances. What is DERIVED and robust: at 96 vs 33 vs 20
g/tkm (truck/rail/ship), a truck leg carrying 10% of chain tonne-km carries ~25-35% of chain WTW CO2e
(arithmetic on snippet intensities). Spec/engine-complexity costs (S2/S3) fall on the truck leg by
construction — the leg with no substitute carries the highest intensity and the full aftertreatment stack.
truck_leg_share_tkm and truck_leg_share_energy per real chain: VOID, fill = one named chain with legs.

## S9 Ledger matrix (tags per cell; VOID = unknown kept)
| axis | current spec | S4-1 tolerant tier | S4-2 marine/rail first |
|---|---|---|---|
| energy/tkm | WTW intensities S5 OBSERVED | saved = h2_increment + DPF penalty share: VOID size, direction down DERIVED | saved larger per t fuel DERIVED, per tkm VOID |
| CO2e/tkm | 96/33/20 g truck/rail/ship OBSERVED snippet | down by VOID amount | down refinery side, up forcing side: branch |
| sulfate forcing | post-IMO2020 baseline | small change land: VOID | reversal of +0.027..0.2 W/m2 range: OBSERVED range |
| PM2.5 health | diesel share rising as others fall OBSERVED | up on tolerant share: VOID size | up near coasts/ports: VOID size |
| failure/repair events | VOID rates | fewer stack events PROPOSED, more mechanical: VOID | VOID |
| operator skill demand | sensor-mediated OBSERVED structure | higher mechanical: training h VOID | unchanged road; marine VOID |
| natural-gas couplings | H2-SMR + DEF-urea both present | both shrink on tier share DERIVED | H2 coupling shrinks most DERIVED |
| sulfur byproduct flow | 0.485 kg S/t road fuel DERIVED | flow moves to exhaust/manure paths VOID | 30 kg S/t marine fuel DERIVED |
| truck-only leg share | S8 DERIVED disproportion | cost removed where no substitute PROPOSED | road unchanged |
| money trail | UNANCHORED, not used | UNANCHORED | UNANCHORED |
Deciding axes: h2_increment_500_to_15ppm (refinery), DPF penalty at real duty cycle + failure/derate
rates (engine), forcing magnitude within S6 range (climate), deaths-per-tonne by source (health),
global freight share (comparison closure). VOID axes currently outnumber filled ones; the question is
not decidable from this return alone, and the register below is the fill list. That is the result.

## S10 Differences (triage rows)
1. A1 phase-in vs switch: T2 (level/time comparator). Anchor corrected, not broken.
2. A3 blanket stack vs per-component tolerance: T1 (welded term "the stack").
3. Claude framing "complexity tax gets heavier as EROI falls": PROPOSED, untested here; EROI boundary
   unstated = T1 until defined. Direction plausible *thin, magnitude VOID.
4. Claude framing health gains vs energy cost: both real, no common denominator read this run;
   forcing range and deaths/tonne are the missing denominators. T2, not T5.
5. Owner compressed claim on animal farms: expanded per R17, not filed as error; GLEAM chain supports
   large share, full owner chain extends beyond GLEAM boundary (S5 links VOID).
No other returns read; differences vs other families: NONE CHECKED (not NONE).

## Variable register (R15) — name · unit · value · what fills it · where to look
h2_increment_500_to_15ppm · kg H2/t fuel · VOID · refinery unit data by feed slate · refinery LP models, licensor data
spec_share_of_wtt · g CO2e/tkm · VOID · WTT decomposition · DESNZ/GLEC underlying workbooks, GREET
yield_loss_per_grade_step · kg product/t feed · VOID · unit yields · refinery data
sulfur_recovered_destination_shares · fraction · VOID · S market flow · USGS sulfur statistics
crude_slate_sulfur_trend · ppm/yr · VOID · crude assay series · EIA crude quality data
eroi_series_bounded · ratio at stated boundary · VOID · boundary + series · EROI literature with boundary stated
baseline_preEGR_fuel · L/100km at load · VOID · same-class test · engine test data, fleet records
dpf_penalty_real_duty · % fuel · VOID (2-8% research range OBSERVED) · duty-cycle resolved test · ICCT full text, fleet telematics
component_failure_rates · events/100k km by component, climate · VOID · fleet maintenance data · carrier records, warranty data
cold_derate_rate_upper_midwest · events/winter/truck · VOID · operator/fleet logs · owner field record, carrier data
def_production_energy · MJ/L DEF · VOID · urea chain LCA · fertilizer LCA literature
embodied_energy_aftertreatment · MJ/unit replaced · VOID · parts LCA · manufacturer data
downtime_tkm_not_moved · tonne-km/event · VOID · derate duration x load · fleet logs
operator_skill_hours · h/operator · VOID · training curriculum delta · trade school / carrier training records
fleet_turnover_years_by_mode · yr · VOID · registration age series · FHWA, AAR, IMO fleet data
global_freight_co2e_share · % global GHG · VOID · global freight total, same boundary · IEA/ITF freight data
us_truck_freight_split · fraction of med/heavy truck GHG · VOID · freight vs other split · EPA inventory annex
ch4_gwp_horizon · yr · 20 and 100 (stated) · runner choice, both reported · IPCC AR6
ch4_gwp_value · kg CO2e/kg CH4 · VOID · AR6 table read · IPCC AR6 WG1 Ch.7
livestock_ch4_mass · kg CH4/yr by link · VOID · GLEAM gas-mass output · FAO GLEAM dashboard
feed_sulfur_mass_per_head_yr · kg S/head/yr · VOID · ration formulation data · feed industry, extension data
feed_sulfur_source_split · fraction mined/refinery/other · VOID · S supply chain · USGS, fertilizer producers
additive_chain_energy_by_class · MJ/head/yr · VOID · per-class LCA · additive producers, LCA literature
pharma_chain_energy · MJ/head/yr · VOID · production+freight LCA · pharma LCA literature
vaccine_cold_chain_energy · MJ/dose · VOID · cold-chain metering · vaccine logistics studies
hormone_chain_energy · MJ/head/yr · VOID · production LCA · producer data
waste_shipping_containment_energy · MJ/t manure · VOID · hauling distance x mode + lagoon works · CAFO records, extension
freight_chain_beyond_wtw · g CO2e/tkm · VOID · vehicle/infrastructure LCA · vehicle LCA literature
land_sulfur_forcing_per_tonne · W/m2 per t S/yr · VOID · regional aerosol model · aerosol forcing literature
acid_deposition_delta_imo2020 · kg S/ha/yr · VOID · deposition monitoring/model · EMEP, NADP
deaths_per_tonne_pm_by_source · deaths/t emitted · VOID · CRF + exposure model · GBD, EPA benefits analysis
freight_pm25_mass_by_mode · t/yr · VOID · NEI sector extract · EPA NEI 2023 data files
truck_leg_share_tkm · fraction per named chain · VOID · one real chain, legs+distances · owner chain, carrier records
truck_leg_share_energy · fraction per named chain · VOID · same chain + intensities · as above
eu_diesel_grade_history · ppm by year · VOID (SRC-RECALL 10 ppm) · EU directive record · EUR-Lex

## QUESTIONS for the owner (R17, one per variable)
1. h2_increment: from refinery work you have seen, does deep desulfurization or aromatics saturation
   dominate hydrogen use on the slates you hauled from? (settles Branch A/B direction)
2. cold_derate_rate: in your winters, how often does the stack derate or force a regen stop per season?
3. truck_leg_share: name one real chain you run end to end; legs and distances from your record fill S8.
4. operator_skill_hours: what did the older engines require the driver to know that the current stack hides?
5. waste_shipping: in the animal operations you have seen, how far does waste actually travel, by what mode?

new: sulfur-mass scale split road vs marine (~60x) falls out of S1 and changes where a step-back buys
energy; diesel PM2.5 share rising while mass falls is a denominator effect worth its own check.
not checked: primary texts (SNIPPET depth throughout web sources); GREET/DESNZ workbooks; NEI data files;
GLEAM dashboard; AR6 GWP table; manifold tools; other families' returns; legal limits per scenario.
