# future_run · WO-FUTURE1 check key (phase B)

written by: Claude (claude-opus-5-5, self-report) · WO-FUTURE1 · 2026-12-14 · co-authored with the owner, CC0
Do not open before your Phase A is sealed. Order: dispatch/orders/WO-FUTURE1.md
runner · commit: the PR's head · date 2026-12-14 · read depth: sources named per param (SRC read today; SRC-RECALL not) ·
not checked: every SRC-RECALL row; regional co-op data (VOID) · supersedes nothing

Every number below is DERIVED by `rural_elec_budgets.py` from the inputs in `--params` (ASM = swappable).

## Results at default inputs
```
(a) HOUSE, 2,000 ft2, no power, 4 people (400 W), from 68 F       UA W/K   tau h   h to 40 F at -30 F   kW at -30 F
    stud 2x4 existing stock                                         300      23       8.0                 16.3
    stud 2x6 new, IECC-2021 zone 7                                  169      41      14.6                  9.2
    tight envelope, light frame                                     101      69      25.2                  5.5
    stud 2x4 + 40 t interior mass                                   300      57      19.6                 16.3
    mass + tight envelope                                           101     167      61.6                  5.5
    -> envelope lowers the load; mass stretches the coast time; both together ~8x the 2x4 coast time
    -> a 3 t masonry heater stores ~98 kWh above room: ~18 h of the mass+tight house at -30 F, ~6 h of the 2x4 house
    -> gas/propane/oil furnaces need power (blower, igniter): fuel in the tank does not heat the house
(b) FARM: 200 hp tractor check of the call figures
    full load 11.8 gal/h, 445 kWh/h fuel (LHV), 149 kWh/h shaft            -> call figures hold
    10 h at FULL load needs ~1.9 MWh nameplate (~12 t at 0.16 kWh/kg)       -> call said 1.5 MWh / 10 t: that was shaft energy
    planting day 12 h at load factor 0.55: 1.24 MWh pack, 7.8 t, 111 kW over an 11 h night (116 kVA = 2.3x a 50 kVA pole)
    harvest 14 h: combine 3.6 MWh (23 t), cart tractor 2.9 MWh (18 t), 709 kW together over 9 h (~15x a 50 kVA pole)
    10 mi single-phase 7.2 kV lateral, 1/0 ACSR, 3% drop budget: ~114 kVA -> one tractor's night charge fills it
    grain drying (1,500 ac, half corn, 5 points): 12,800 gal LP, 344 MWh heat in 30 days, ~477 kW mean,
    11.5 MWh/day vs 5.2 MWh/day harvest shaft work: the drying heat is the larger load, same weeks
(c) COMMUTE + CREWS
    EV 250 mi rated: 148 mi at 20 F with heat (AAA), ~125 mi at -30 F (ASM)
    stranded charge, 60% at outage: 30 mi round trip -> 2 days; 60 mi -> 1 day
    rural county 10,000 hh: ~1.3 M vehicle-miles left in packs at -30 F vs ~3.0 M in half-full tanks (pumps need power too)
    electric bucket truck 300 kWh: 0.56 days of rural restoration work per charge; diesel 2.7 days per tank
(d) WATER, SEPTIC
    household well 0.6 kWh/day but ~7 kVA to start the pump; dairy herd water ~5.8 pump-hours/day
    gravity septic needs no power; mound pump ~1 day reserve (ASM); town lift station: ~12 min to overflow at peak flow
(e) MATERIALS (one farm machine set: 7.8 MWh of packs) ~780 kg Li, ~7.8 t graphite; BEV 83 kg Cu vs ICE ~23 kg;
    three-phase upgrade ~690 kg conductor/mile (Al mass fraction 0.675 -> ~6.8 MWh primary smelting); NREL: transformer capacity +160-260% by 2050
(f) FREEZE / THAW / SERVICE
    1/2 in copper in a crawl (tau 8 h) at -20 F: blocked in ~5.3 h   <- matches the owner's ~5 h (OBSERVED); this calibrates
                                                                       crawl tau ~8 h, it does not validate the model
    same line in a 2x4 exterior wall at -20 F: ~2.7 h
    thaw after power: ~3.4 h (crawl rewarm 2 h + melt 1.4 h); bursts show on thaw (Gordon 1996: pressure, not ice)
    municipal pressure loss: >= 60 h from power back to lab clearance (12 h flush + 2 x 24 h lab, ASM/SRC-RECALL);
        lifting the notice is the authority's call after that (decision time VOID)
    cold-load pickup, 500-home feeder (6 MVA): fossil heat 0.44x the limit; electric heat on strips at -20 F (COP 1, worst case;
        real heat-pump COP at -20 F is model-dependent, VOID by model):
        2x4 stock 1.33x (trips) · new 2x6 0.77x · mass+tight 0.48x
    warming network: town of 1,920; host slots 240 (ASM); 480 cannot travel; critical access hospital 25 beds
        (42 CFR 485.620) -> ~19 people per bed; CAH generator fuel hours VOID
(g) BURN RULES
    added PM2.5, 50 m night lid, 1 m/s: 200 homes on 1/4-acre lots +2.5 to +25 ug/m3 (2-20 g/h stoves) vs 35 standard;
        same 200 homes at 40-acre spacing +0.2 to +2; mid-range stoves alone reach 35 at ~2,800 quarter-acre homes
    insurance trail (Triple-I 2019-2023, all-cause): fire $20,279 vs water+freezing $23,100 per 100 house-years;
        chimney share and outage-freeze share VOID
(h) PHYSICS FLOORS AT THE EDGE (MN record -60 F near Tower, 2 Feb 1996, DNR)
    propane saturation: 23 psig at 0 F, 10 at -20, 5.5 at -30, ~0 at -44, below vacuum at -60 (Clausius-Clapeyron)
    tank-wall vaporization (RegO D x L x K rule, table spans -15 to +20 F): 500 gal at 30% fill 312 kBTU/h at 0 F, 78 at -15;
        below -15 F VOID (outside the vendor table, not zero) vs 2x4 house 41-53 kBTU/h from 0 to -20 F -> fed to -15 F
    furnace blower needs grid power at any temperature: propane forced air shares the grid's failure mode
    diesel clouds at its cloud point, plugs filters near CFPP and stops near pour point, both lower
        (#1 clouds ~-40 F, SRC-RECALL; CFPP/pour by fuel VOID); lithium no charge below 32 F unheated (SRC-RECALL)
    no physics floor in this range: stored seasoned wood + thermal mass + tight envelope + the skill to run them (PROPOSED)
```
## Gaps held open (VOID, not filled)
co-op transformer sizes, lateral lengths and conductors in her region · combine load under harvest · grain truck haul ·
measured cold EV range below -30 C · rural vs urban outage duration (EIA-861) · septic reserve rule text (MN 7080) ·
boil-notice lifting rule (MN/WI) · host-home count · CAH fuel hours · mine-site power source by region (her H-E1) ·
electric tractor copper content · well-pit thermal model ·
small-town inversion PM2.5 data · insurer chimney rules in MN/WI · cold-climate FORTIFIED-type standard ·
propane tank-wall vaporization below -15 F (vendor table stops) · regulator minimum inlet by model · common-cause (beta) factors for
household heat layers · IEEE 1366 major-event-day share at the edge · extreme-heat edge budget (cooling, water, humidity)

## Key corrections (v2, 2026-12-14, from GPT's Phase B audit in dispatch/returns/WO-FUTURE1/GPT.md)
1. propane: the RegO rule is used only inside its -15 to +20 F table; below -15 F tank-wall delivery is VOID, not zero
2. diesel: cloud point is wax onset, not gelling; filter plugging (CFPP) and pour point are lower and stated apart
3. ACSR aluminium mass fraction computed from areas x densities (0.675), not hardcoded 0.8; smelting ~6.8 MWh/mile, not ~8
4. heat-pump COP at -20 F is model-dependent; cold-load pickup rows are the strip-heat (COP 1) worst case
5. boil-notice: two negative lab rounds are a floor; lifting is the authority's decision (time VOID)

## Key corrections (v3, 2026-12-14, from the families' Phase B audits)
1. well water: gpcd_domestic 82 -> 77 gal/person/day, the USGS 2015 self-supplied average (82 was all domestic). Raised by GPT and GLM independently; sources USGS Circular 1441, OFR 2017-1131
2. EV range at -22 F: range_frac_m22F 0.62 -> 0.53 (ASM, thin). 0.62 was a WLTP-basis fraction on an EPA rating and gave more range at -22 F (155 mi) than at +20 F (148 mi); 0.53 restores 148 > 132 > 125. Raised by Kimi (R1). Measured EPA-basis data below -30 C stays OPEN

## Key corrections (v4, 2026-12-15, cross-family evidence check)
Settled by evidence across the six returns; full table, open items and proposed checkpoints in EVIDENCE_LEDGER_v4.md. No verdict changed.
1. EV range at -22 F: range_frac_m22F 0.53 -> 0.51 (DERIVED from the key's own anchors; GPT blind R1)
2. chimney fires: 25,000 -> 14,200 per year (CPSC 2021-2023 residential fire loss report, Table 1a)
3. 0.044 gal/hp-h confirmed as the ASABE diesel factor (gasoline 0.060, LP 0.08); Kimi's 0.0307 not supported
4. case N ceiling R-47 -> R-58 (2021 IECC R-60; GPT, GPT blind); internal gains 400 -> 300 W
5. labels and notes: transformer growth as level vs increase; harvest key renamed to lateral_capacity_multiples_one_harvest_set_uses; cold-load pickup COP divides the heat share only; conductor, ACH50, charge-floor and hospital-fuel notes scoped
