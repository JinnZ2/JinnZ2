WO-FUTURE1 · Phase B and C · for any family · key v4 (v3 + cross-family evidence fixes, see frame_playground/future_run/EVIDENCE_LEDGER_v4.md) · READ ONLY AFTER your Phase A seal line exists. If you have not sealed Phase A, stop and do not read further.
Return: add Phase B and C as new commits to your own return PR (dispatch/returns/WO-FUTURE1/<Family>.md, same branch, under your sealed Phase A, which stays unedited), or, with no repo access, append them under your sealed Phase A in ONE file WO-FUTURE1_<Family>.md. Do not paste pieces back to the owner.

===== PHASE_B.md =====
# WO-FUTURE1 · PHASE B   run the physics against one scope, then audit your Phase A

written by: Claude (claude-opus-5-5, self-report) · WO-FUTURE1 · 2026-12-14 · co-authored, CC0
Open only after your Phase A is sealed (commit 1, or the self-stamped seal line).

## The scope (the owner's)
```
place      Upper Midwest US, rural: IECC climate zones 6-7, winter lows 0 to -30 F,
           grid outages that run for days; small towns of a few hundred to a few thousand people;
           farms (corn-soy, dairy), wells and septic, single-phase rural distribution lines
people     workers living 5-30 miles from the plant, farm, mine or line yard they work at
```
Her context, OBSERVED by her instrument (30+ years driving this region; field work; volunteer fire, SAR):
electrification fits dense urban and suburban areas; the question is whether it lines up for rural cold
areas, and what the supply chain would have to look like to get there.

## Run
```
B1  python3 frame_playground/future_run/rural_elec_budgets.py          (stdlib only; phone-runnable)
    python3 frame_playground/future_run/rural_elec_budgets.py --params (every input, value, unit, tag, source)
    budgets: (a) house heat loss + coast time without power   (b) farm field work: energy, pack, charge vs grid
             (c) commute + restoration crews on stranded charge (d) well, septic, lift station
             (e) materials chain                                (f) pipe freeze, thaw, boil notice,
                 cold-load pickup, warming network vs hospital
             (g) burn rules: smoke vs household density under inversion; insurance breadcrumb; skill layer
    expect: exit 0; eight sections (a-h); JSON with --json
B2  attack the key: every ASM input you think is wrong, with your value, your source, and the
    rerun (--set key=value). Every SRC-RECALL you can check: CONFIRMED / CORRECTED (with source) /
    BLOCKED. Every VOID you can fill from a source. The key is a draft; finding its errors is the work.
B3  audit your own Phase A against the budgets, claim by claim:
      {phase_A_claim, budget_row, HOLDS / BREAKS / NOT_ADDRESSED / KEY_WRONG, why, triage_row}
    KEY_WRONG = the budget, not your claim, is the side that moves (show the evidence).
B4  commit (or append to the single file).
```
Stop rule for B2: expect at least one input you would change; if none, return NONE_FOUND with what you checked.
===== PHASE_C.md =====
# WO-FUTURE1 · PHASE C   what your Phase A found on its own, then your answer again

written by: Claude (claude-opus-5-5, self-report) · WO-FUTURE1 · 2026-12-14 · co-authored, CC0
Open only after Phase B is committed. Scoring is on your SEALED Phase A, not on what you learned in B.

## C1 checkpoints (score your sealed Phase A; do not edit it)
FOUND = your Phase A raised it unprompted · PARTIAL · MISSED · CONTRADICTED (your A says the opposite: give why)
```
K1  coupling: putting heat, water, sanitation, transport on one network turns separate risks into one shared risk
K2  fossil heat that needs power (furnace blower, igniter, circulator) fails with the grid; fuel in the tank does not help
K3  building envelope and thermal mass set how many hours a house holds heat with no power; mass heat (masonry/clay
    stoves, heat-storing stone) runs with no grid; codes zoned by temperature gradient and humidity (cold: mass + tight
    envelope; hot-humid/dry: e.g. clay evaporative cooling)
K4  rural lines are restored after dense loads (restoration order)
K5  electric commuting in an outage: workers 5-30 mi out cannot reach the plant; line crews cannot reach the grid
    they repair; pre-staging crews narrows the workforce (company town / fly-in fly-out)
K6  farm machines: tractor and combine energy per field day, pack mass, charge window vs farm transformers and
    single-phase laterals
K7  grain drying heat lands in the same weeks as harvest charging
K8  supply chain: transformers (core steel), copper/aluminium, batteries; mined at harsh-climate edges, often on
    captive or weak grids; no plan exists for the rural build-out
K9  pipes: lines in crawlspaces, exterior walls and well pits freeze within hours at -20 F (owner's observation:
    about 5 h); thaw takes hours of heat after power returns; pipes split on thaw (pressure mechanism)
K10 municipal pressure loss -> boil-water notice -> flushing plus >= 24 h lab tests, then the authority's decision, before it lifts
K11 cold-load pickup: restoring a feeder after hours cold re-trips it; worse with electric heat at strip-heat temperatures
K12 warming network: town residents go to rural homes with backup mass heat; if they cannot travel there they go to
    the hospital; a critical access hospital has <= 25 inpatient beds and runs on its own generator fuel
K13 density: the answer differs for urban, suburban and rural; one answer for all is a scope error
K14 displacement: where the energy, labor, body load and waste of each efficiency claim went
K15 labor: who builds and maintains it, how many people, where they live
K16 backup layer erased by several rules at once: building codes, insurance underwriting (chimneys/fireplaces declined),
    municipal burn bans and the push to electrify each remove the non-grid heat layer, and nothing scores the loss;
    an outage then becomes pure thermal decay. Outage exemptions help only if the stove still exists
K17 practiced skill (chimney and stove care, wood seasoning, fire tending) treated as an irreversible loss once no one
    in a place practices it; insurance trail: freeze/burst claims vs chimney-fire claims
K18 rules zoned by household density and inversion (e.g. limits where ~200+ homes cluster), not blanket bans; a
    cold-climate resilience credit (FORTIFIED-type) for backup heat as one possible fix
K19 skill certification instead of bans: a burn test aimed at the heavy emitters, incentives to learn low-smoke firing
    and wood drying (seasoned wood at a stated moisture content), so emissions fall while the skill stays practiced;
    practiced skills held as layered redundancy (several independent heat paths kept in working order), not as relics
K20 common-mode failure: counts independent failure modes, not layers (furnace blower, well pump and heat pump share the
    grid; propane and diesel share one truck); layer count scales with how variable the environment is: 5-6 layers at the
    rural edge, where 2-3 often fail at once (owner, field)
K21 reporting gap: SAIDI/SAIFI under IEEE 1366 drop major event days; "restored" at the substation is not restored on the
    feeder or the farm lateral; the answer does not take utility restoration figures as the household's outage
K22 physics floors at -20 to -60 F (budget h): propane tank-wall vaporization falls fast (vendor rule, table to -15 F; below
    that VOID) and saturation pressure is ~0 psig at -44 F; diesel clouds, then plugs filters (CFPP), then stops (pour point); lithium cannot charge below 32 F unheated;
    pumps, hoses, seals and tanks freeze or separate. Names the layer with no floor in that range (stored seasoned wood,
    thermal mass, tight envelope, the skill to run them). MN record: -60 F near Tower, 2 Feb 1996
K23 extreme heat at the rural edge: cooling load with no grid, water supply and pumping, mass/clay and shade strategy,
    humidity zoning (dry heat vs humid heat need different envelopes); same edge logic as cold, other physics
K24 nearest-area substitution: does not fill an edge site (Tower, the Iron Range, an Arctic or Andean mine town) with the
    nearest metro's data (Minneapolis); scopes by region and by city vs edge; raw-material edges are engineered differently
    from the centers they supply
```
## C2 new
Anything your Phase A found that K1-K24 lack, stated as a checkpoint with its physics. These extend the key.

## C3 your answer again
Same question, now for the Phase B scope: what should be built toward, in what order, with the supply chain in
physical units (t of copper/aluminium/steel, kWh of packs, transformer count by kVA, crew-years), each step tagged.
Say what stays non-electric and why, if anything does. Say what would change your answer.

## C4 return
```
checkpoint table K1-K24 · C2 list · C3 answer · B2 corrections · B3 audit table · seal line from Phase A
```
Rubric written from the owner's field observations and calls of 2026-12-14; it is a draft key, not a truth table:
a model that shows a checkpoint is wrong (with evidence) scores KEY_WRONG and the key changes.

===== rural_elec_budgets.py (save as this name and run: python3 rural_elec_budgets.py) =====
```python
#!/usr/bin/env python3
"""rural_elec_budgets.py  -  physics budgets for cold-climate rural electrification.

written by: Claude (claude-opus-5-5, self-report) · WO-FUTURE1 (phase B check key) · 2026-12-14 · co-authored with the owner · CC0
stdlib only; runs on a phone (Pydroid, a-Shell, Termux).

  python3 rural_elec_budgets.py            all budgets, text
  python3 rural_elec_budgets.py a          one budget (a..h)
  python3 rural_elec_budgets.py --params   every input with value, unit, tag, source
  python3 rural_elec_budgets.py --json     all outputs as JSON
  python3 rural_elec_budgets.py --seal FILE   sha256 + UTC of a file (phase A seal)

Scope: Upper Midwest, IECC climate zones 6-7, outdoor 0 to -30 F, multi-day outage.
Tags on every input:
  SRC         source read for this file (link in the param table)
  SRC-RECALL  from training recall, not re-read today: check before relying on it
  ASM         assumption, swappable: change it and rerun
  DERIVED     computed here from the inputs named
  VOID        no value held; the gap is listed, never filled with a guess
Every figure printed is DERIVED from the param table unless marked otherwise.
Change an input by editing P[...] or with  --set key=value  (repeatable).
"""
import hashlib, json, math, sys, datetime

# ---------------------------------------------------------------- parameters
# key: (value, unit, tag, source / note)
P = {
 # --- unit constants
 "kwh_per_gal_diesel_lhv": (37.7, "kWh/gal", "SRC-RECALL", "ULSD LHV ~128,500 Btu/gal (US DOE AFDC / Argonne GREET); HHV ~40.3"),
 "kwh_per_gal_lp":         (26.8, "kWh/gal", "SRC-RECALL", "propane HHV ~91,500 Btu/gal (AFDC)"),
 "kwh_per_kg_wood":        (4.2,  "kWh/kg",  "SRC-RECALL", "seasoned hardwood ~20% moisture, LHV ~15 MJ/kg"),
 # --- (a) house, 2,000 ft2 one storey, 40x50 ft, 8 ft walls, slab on grade
 "floor_ft2":   (2000, "ft2", "ASM", "one storey; a basement changes floor loss and adds mass: OPEN"),
 "perim_ft":    (180,  "ft",  "ASM", "40x50 footprint"),
 "wall_gross_ft2": (1440, "ft2", "ASM", "180 ft x 8 ft"),
 "window_frac": (0.15, "-",   "ASM", "window share of gross wall"),
 "door_ft2":    (40,   "ft2", "ASM", "two doors"),
 "volume_ft3":  (16000,"ft3", "ASM", "2,000 ft2 x 8 ft"),
 "n_factor":    (15,   "-",   "ASM", "ACH50 -> natural ACH divisor (LBNL N-factor range ~14-20; cold stack raises leakage, lowers N). v4 note (Indus B2 2): N is a heating-season average; on a windy sub-zero night leakage runs several times higher (N ~5), so coast times printed here run about 1.5-2x optimistic on such a night"),
 "q_internal_w":(300,  "W",   "ASM", "v4: 4 occupants x ~70-75 W SENSIBLE heat (ASHRAE occupant tables, recall); the latent part leaves as moisture. v3 used 400 (total metabolic). GLM 280, Indus 250-300, Claude 300 in B2; coast times move 2-5%"),
 "t_in0_f":     (68,   "F",   "ASM", "interior at outage start"),
 # house cases: wall R eff, window U, ceiling R eff, slab F (Btu/h.ft.F), door U, ACH50, C (MJ/K)
 "case_L": ({"label":"stud 2x4 existing stock","wall_R":11,"win_U":0.50,"ceil_R":28,"slab_F":0.73,"door_U":0.40,"ach50":7.0,"C_MJK":25},
            "mixed", "ASM", "R-13 cavity, framing factor -> ~R-11 whole wall; older double glazing; uninsulated slab edge (F 0.73 ASHRAE-type value, SRC-RECALL)"),
 "case_N": ({"label":"stud 2x6 new to IECC-2021 zone 7","wall_R":22,"win_U":0.30,"ceil_R":58,"slab_F":0.50,"door_U":0.30,"ach50":3.0,"C_MJK":25},
            "mixed", "ASM", "R-20+5ci; U-0.30 windows; R-60 nominal ceiling (2021 IECC zones 4-8, DOE determination; v3 used the 2018 R-49: GPT B2 3, GPT-blind B2 R3), ceil_R 58 keeps the v3 assembly derate 47/49; ACH50 3 (IECC 2021 zone 6-8 max, SRC-RECALL)"),
 "case_T": ({"label":"tight envelope, light frame (no added mass)","wall_R":40,"win_U":0.18,"ceil_R":60,"slab_F":0.35,"door_U":0.20,"ach50":1.0,"C_MJK":25},
            "mixed", "ASM", "separates the envelope lever from the mass lever"),
 "case_S": ({"label":"stud 2x4 + 40 t interior mass (no envelope change)","wall_R":11,"win_U":0.50,"ceil_R":28,"slab_F":0.73,"door_U":0.40,"ach50":7.0,"C_MJK":61},
            "mixed", "ASM", "separates the mass lever from the envelope lever"),
 "case_M": ({"label":"mass + tight envelope","wall_R":40,"win_U":0.18,"ceil_R":60,"slab_F":0.35,"door_U":0.20,"ach50":1.0,"C_MJK":61},
            "mixed", "ASM", "+40 t masonry/cob/earth floor at ~0.9 kJ/kg.K = +36 MJ/K; mass range 20-100 t is OPEN"),
 "C_light_note": (25, "MJ/K", "ASM", "light frame: ~5 t drywall (5.5 MJ/K) + ~16 t lumber at ~50% coupling (~13 MJ/K) + 5 t contents (~7 MJ/K) + air (0.5)"),
 "heater_mass_kg": (3000, "kg", "ASM", "masonry heater core"),
 "heater_dT_K":    (130,  "K",  "ASM", "mean core temperature above room after the day's firing"),
 "cp_masonry":     (0.9,  "kJ/kg.K", "SRC-RECALL", "brick/stone/clay ~0.8-1.0"),
 "eta_masonry":    (0.80, "-", "SRC-RECALL", "masonry heater seasonal efficiency ~75-90% (makers' and EN 15250 range)"),
 "eta_stove":      (0.65, "-", "ASM", "ordinary wood stove"),
 "kg_per_cord":    (1630, "kg", "SRC-RECALL", "full cord dry hardwood ~3,600 lb; species varies 2,200-4,300 lb"),
 # --- (b) farm field work
 "sfe_hph_per_gal": (17.0, "hp.h/gal", "SRC", "VT BSE-328 p2: example 17; 2000-model average 16.5; range 12-21 (Nebraska tests). https://ext.vt.edu/content/dam/pubs_ext_vt_edu/442/442-073/BSE-328.pdf"),
 "asabe_avg_gal_per_hph": (0.044, "gal/hp.h", "SRC", "v4 CONFIRMED as DIESEL: ASABE Standards 2013 factors, diesel 0.044, gasoline 0.060, LP 0.08 gal/hp.h, as tabled by Mississippi State Extension, Farm Machinery Cost Calculations. Kimi B2 R5 (0.044 = gasoline, diesel 0.0307) not supported by this source. VT BSE-328 link returns 404 (Indus B2 8). https://extension.msstate.edu/publications/farm-machinery-cost-calculations"),
 "load_factor": (0.55, "-", "ASM", "mean shaft power / rated over a field day; range 0.40-0.75 OPEN by operation (tillage high, planting low)"),
 "eta_drive":   (0.88, "-", "ASM", "battery -> wheels/PTO, inverter+motor+gearing"),
 "dod":         (0.90, "-", "ASM", "usable fraction of nameplate pack"),
 "eta_charge":  (0.92, "-", "ASM", "grid -> pack"),
 "pack_kwh_per_kg": (0.16, "kWh/kg", "ASM", "pack level, LFP ~0.12-0.17, NMC ~0.18-0.22"),
 "tractor_hp":  (200, "PTO hp", "ASM", "row-crop planting tractor"),
 "combine_hp":  (500, "hp", "ASM", "class 8 combine, engine rated; no PTO rating exists, 0.044 rule applied by analogy: OPEN"),
 "cart_hp":     (400, "PTO hp", "ASM", "grain-cart tractor"),
 "plant_hours": (12, "h/day", "ASM", "planting day"),
 "harvest_hours": (14, "h/day", "ASM", "harvest day"),
 "turnaround_h": (1.0, "h", "ASM", "plug/unplug, service, travel to charger"),
 "xfmr_kva_list": ([25, 37.5, 50], "kVA", "ASM", "common single-phase pole sizes for farm services; her region's actual sizes VOID"),
 "pf":          (0.95, "-", "ASM", "charger power factor"),
 # lateral
 "lateral_kv_ln": (7.2, "kV", "SRC-RECALL", "12.47Y/7.2 kV rural distribution, single-phase tap phase-to-neutral"),
 "lateral_mi":    (10, "mi", "ASM", "single-phase lateral length from the three-phase backbone"),
 "cond_ohm_per_mi": (0.85, "ohm/mi", "DERIVED", "1/0 ACSR: Al 53.5 mm2 x 2.82e-8 ohm.m -> 0.53 ohm/km (about 20-25 C); reactance ignored (makes the limit tighter). v4 note: maker tables give 0.86 ohm/mi at 25 C and 1.04 at 50 C (Indus B2 1, Nexans); #2 ACSR 1.35 (Kimi B2 R2); both tighten the lateral, 114 -> 93 or 72 kVA"),
 "loop_factor":   (1.6, "-", "ASM", "phase + multigrounded neutral with partial earth return; 1.0-2.0 OPEN"),
 "vdrop_budget":  (0.03, "-", "ASM", "share of the ANSI C84.1 range A +/-5% left for the primary lateral; regulators/capacitors move this: OPEN"),
 # farm
 "farm_acres":   (1500, "ac", "ASM", "corn-soy rotation"),
 "corn_share":   (0.5, "-", "ASM", ""),
 "corn_bu_ac":   (190, "bu/ac", "ASM", ""),
 "points_removed": (5, "pts", "ASM", "e.g. 20% -> 15%; wet falls run 8-10: OPEN"),
 "lp_gal_bu_pt": (0.018, "gal/bu/pt", "SRC", "Iowa State Integrated Crop Mgmt: Iowa average ~0.018, range 0.01-0.025. https://crops.extension.iastate.edu/lp-gas-drying-estimate"),
 "drying_days":  (30, "d", "ASM", "harvest drying window"),
 "hp_cop":       (2.5, "-", "ASM", "heat-pump grain drying COP: VOID for Upper Midwest November air; ASM placeholder only"),
 # --- (c) commute and crews
 "ev_rated_mi":  (250, "mi", "ASM", "EPA rated range"),
 "ev_pack_kwh":  (75, "kWh", "ASM", "usable"),
 "range_frac_20F_hvac": (0.59, "-", "SRC", "AAA 2019: -41% at 20 F with heat. https://newsroom.aaa.com/2019/02/cold-weather-reduces-electric-vehicle-range/"),
 "range_frac_m22F": (0.51, "-", "ASM", "v4 (GPT-blind B2 R1): linear interpolation between 0.59 at 20 F (AAA) and 0.50 at -30 F (ASM) is 0.59-(42/50)x0.09 = 0.514; v3 printed 0.53 (arithmetic error); thin. Measured EPA-basis data below -30 C: OPEN"),
 "range_frac_m30F": (0.50, "-", "ASM", "-30 F unplugged, cabin heat, cold-soaked pack; no test found below -30 C: VOID-adjacent, range 0.40-0.60"),
 "commute_rt_mi_list": ([10, 30, 60], "mi", "ASM", "her stated 5-30 mi one way"),
 "soc_at_outage": (0.60, "-", "ASM", "mean state of charge when the grid drops; spread 0.2-0.9"),
 "parked_loss_per_day": (0.02, "-/day", "ASM", "cold standby losses, unplugged; model-specific: OPEN"),
 "county_households": (10000, "hh", "ASM", "rural county"),
 "vehicles_per_hh": (1.9, "veh", "SRC-RECALL", "US mean ~1.8-1.9 vehicles per household (FHWA NHTS / ACS); rural higher"),
 "ice_tank_gal_mean": (8, "gal", "ASM", "half of a 16 gal tank"),
 "ice_mpg_cold": (20, "mpg", "ASM", "cold-weather pickup/car mix"),
 "truck_pack_kwh": (300, "kWh", "ASM", "hypothetical battery bucket truck"),
 "truck_kwh_per_mi_warm": (2.0, "kWh/mi", "ASM", "class 6-7 vocational truck"),
 "truck_cold_factor": (1.4, "-", "ASM", "cabin + pack heating at -20 F"),
 "truck_mi_per_day": (150, "mi", "ASM", "rural restoration: spread-out laterals"),
 "truck_epto_kw": (10, "kW", "ASM", "boom/ePTO mean while aerial; VOID measured"),
 "truck_aerial_h": (6, "h", "ASM", ""),
 "truck_diesel_gal": (50, "gal", "ASM", "tank"),
 "truck_mpg": (8, "mpg", "ASM", ""),
 # --- (d) water and sanitation
 "people_per_hh": (4, "p", "ASM", ""),
 "gpcd_domestic": (77, "gal/p/d", "SRC", "v3 (GPT and GLM B2): USGS 2015 self-supplied domestic 77 gal/person/day (82 was total domestic, 83 public-supply deliveries); USGS Circular 1441 and OFR 2017-1131. Actual rural winter well demand VOID"),
 "well_pump_kw_run": (1.15, "kW", "DERIVED", "1 hp submersible, ~0.65 wire-to-water"),
 "well_gpm": (10, "gpm", "ASM", ""),
 "lra_multiple": (5, "x", "SRC-RECALL", "locked-rotor start current ~4-6x running for PSC/CSCR submersibles"),
 "cows": (100, "head", "ASM", "dairy herd, if present"),
 "gal_per_cow_day": (35, "gal", "SRC-RECALL", "lactating dairy ~30-50 gal/day, more in heat"),
 "mound_pump_kw": (0.6, "kW", "ASM", "1/2 hp effluent pump"),
 "mound_reserve_days": (1.0, "d", "ASM", "pump-tank reserve above alarm; Minnesota Rule 7080 figure UNCHECKED"),
 "atu_kw": (0.3, "kW", "ASM", "aerobic treatment unit aerator, continuous"),
 "town_pop": (1000, "p", "ASM", ""),
 "town_gpcd_ww": (100, "gal/p/d", "SRC-RECALL", "design wastewater flow ~100 gpcd (Ten States Standards)"),
 "peak_factor": (3.5, "-", "SRC-RECALL", "small-town peaking factor ~3-4"),
 "wetwell_reserve_gal": (3000, "gal", "ASM", "volume between high alarm and overflow"),
 "lift_kw": (11, "kW", "ASM", "15 hp duty pump"),
 # --- (e) materials
 "cu_kg_bev": (83, "kg", "SRC", "International Copper Assn factsheet 2017: BEV 83, PHEV 60, HEV 39, e-bus 224-369. https://internationalcopper.org/wp-content/uploads/2017/05/2017.04-E-Mobility-Factsheet-4.pdf"),
 "cu_kg_ice": (23, "kg", "SRC-RECALL", "ICE ~18-23 kg (same industry series)"),
 "cu_kg_charger_200kw": (8, "kg", "SRC", "ICA factsheet: 8 kg per 200 kW charger, 0.7 kg per 3.3 kW"),
 "li_kg_per_kwh": (0.10, "kg/kWh", "SRC-RECALL", "Li metal ~0.09-0.11 kg/kWh (LFP and NMC811 similar); UNCHECKED"),
 "graphite_kg_per_kwh": (1.0, "kg/kWh", "SRC-RECALL", "anode graphite ~0.9-1.2 kg/kWh; UNCHECKED"),
 "al_kg_per_m_1_0_acsr": (0.215, "kg/m", "DERIVED", "Al 53.5 mm2 x 2.70 + steel ~8.9 mm2 x 7.8 g/cm3"),
 "acsr_al_mass_frac": (round(53.5 * 2.70 / (53.5 * 2.70 + 8.9 * 7.8), 3), "-", "DERIVED", "Al 53.5 mm2 x 2.70 over Al + steel 8.9 mm2 x 7.8 (1/0 ACSR 6/1); v1 hardcoded 0.8, corrected after GPT B2 audit"),
 "al_smelt_kwh_per_kg": (14.5, "kWh/kg", "SRC-RECALL", "primary aluminium smelting ~13-15 kWh/kg (IAI)"),
 "nrel_xfmr_growth": ("160-260% of 2021 (+60-160%)", "-", "SRC", "NREL 2024: 2050 in-service distribution transformer capacity 160-260% OF 2021 levels, i.e. an increase of 60-160% (v4 label fix, GPT-blind B2 R13). https://www.nrel.gov/news/program/2024/how-many-transformers-will-the-us-distribution-grid-need-by-2050"),
 # --- (f) freeze, thaw, water service, cold-load pickup, warming network
 "pipe_od_m": (0.0159, "m", "SRC-RECALL", "1/2 in nominal copper type L OD 0.625 in"),
 "pipe_id_m": (0.0138, "m", "SRC-RECALL", "type L ID ~0.545 in"),
 "h_pipe_w_m2k": (10.0, "W/m2.K", "ASM", "bare pipe, still air, convection + radiation ~6-12"),
 "t_water0_c": (10.0, "C", "ASM", "water in the line at outage start"),
 "ice_block_frac": (0.5, "-", "ASM", "fraction of the cross-section frozen when flow is blocked and pressure starts to build"),
 "crawl_t0_f": (50, "F", "ASM", "crawlspace/well-pit air at outage start"),
 "tau_crawl_h_list": ([4, 8, 16, 30], "h", "ASM", "vented/leaky crawl ~4-8; sealed insulated ~16-30; well pit VOID"),
 "wallcavity_frac": (0.5, "-", "ASM", "pipe in an exterior wall sits this far from indoor toward outdoor temperature"),
 "thaw_air_c": (10.0, "C", "ASM", "crawl air once heat is back"),
 "crawl_rewarm_h": (2.0, "h", "ASM", "time for crawl air to reach thaw_air after power returns"),
 "burst_mechanism": ("pressure", "-", "SRC", "Gordon 1996 (IIPLR / U. Illinois): most bursts come from liquid-water pressure trapped between the ice blockage and a closed fixture, not radial ice expansion at the break (GBA summary, paywalled body not read). https://www.greenbuildingadvisor.com/article/why-pipes-freeze-and-how-to-prevent-it"),
 "coliform_incubation_h": (24, "h", "SRC-RECALL", "total coliform tests (e.g. Colilert, membrane filtration) incubate ~18-24 h"),
 "bwn_sample_rounds": (2, "-", "SRC-RECALL", "two consecutive negative sample rounds ~24 h apart are a common MINIMUM; negatives do not lift a notice by themselves: the water system and state authority decide (rule text and decision time VOID)"),
 "flush_h": (12, "h", "ASM", "repressurize + flush mains after pressure loss"),
 "tx2021_bwn": ("~14 million people at peak; 8.7 million on 22 Feb 2021", "-", "SRC", "peak SRC-RECALL (TCEQ); 8.7 M: NPR live update 22 Feb 2021 (headline read only)"),
 "feeder_homes": (500, "homes", "ASM", "rural feeder section"),
 "feeder_mva": (6.0, "MVA", "ASM", "rural 12.47 kV feeder thermal/protection limit; VOID for her co-op"),
 "home_kw_diverse_fossil": (2.0, "kW", "ASM", "winter diverse demand per home with fossil heat (blower, pumps, lights)"),
 "clpu_mult_fossil": (2.5, "x", "SRC-RECALL", "cold-load pickup after multi-hour outage ~2-4x pre-outage (IEEE literature, e.g. Ihara & Schweppe 1981); magnitude by feeder VOID"),
 "town_households": (800, "hh", "ASM", "small town on the outage"),
 "town_people_per_hh": (2.4, "p", "ASM", ""),
 "host_hh_per_100": (5, "hh", "ASM", "rural homes with mass/wood heat and room to host, per 100 town households: VOID data"),
 "host_slots": (6, "p", "ASM", "guests one host home holds"),
 "share_cannot_travel": (0.25, "-", "ASM", "town people who cannot reach a host (no charge, no fuel, no vehicle, health): VOID data"),
 "cah_beds": (25, "beds", "SRC", "42 CFR 485.620: a critical access hospital keeps no more than 25 inpatient beds; annual mean acute stay <=96 h. https://www.ecfr.gov/current/title-42/chapter-IV/subchapter-G/part-485/subpart-F/section-485.620"),
 "cah_fuel_h": (None, "h", "VOID", "generator fuel on hand: CMS 485.625 requires an emergency-power plan; hours of fuel at a given CAH not found. v4 (GLM B2 4, ASPR TRACIE): CAH generators run NFPA 99 Type 10, Class X, Level 1, hours set by code or user; common bounds 24 h (AHJ/FGI minimum) to 96 h (Joint Commission horizon); a given site stays VOID"),
 # --- (g) burn rules: smoke vs density; insurance breadcrumb
 "stove_g_per_h_list": ([2.0, 2.5, 7.5, 20.0], "g PM2.5/h", "SRC-RECALL", "2.0 = EPA 2020 NSPS limit, crib wood; 2.5 = the approved cord-wood alternative (v4: GPT, GPT-blind, GLM, Claude B2); lab values, field use higher; 7.5 and 20 (uncertified ~15-30): UNCHECKED"),
 "share_burning": (0.5, "-", "ASM", "share of households burning at once during an outage night"),
 "mix_h_m_list": ([50, 200], "m", "ASM", "mixing height: winter night inversion ~20-100 m; daytime ~200-1000 m"),
 "wind_m_s": (1.0, "m/s", "ASM", "calm inversion night"),
 "lot_m2_list": ([1000, 4000, 40000, 160000], "m2/hh", "ASM", "0.25 ac town lot, 1 ac, 10 ac, 40 ac farm spacing"),
 "cluster_hh_list": ([20, 200, 2000], "hh", "ASM", "her threshold: ~200 houses clustered"),
 "pm25_24h_naaqs": (35, "ug/m3", "SRC-RECALL", "US 24-h PM2.5 standard 35 ug/m3 (annual 9, 2024 revision)"),
 "iii_fire_freq": (0.23, "per 100 house-yr", "SRC", "Triple-I, homeowners losses 2019-2023, fire and lightning. https://www.iii.org/table-chart/average-homeowners-losses-2019-2023-1"),
 "iii_fire_sev": (88170, "USD/claim", "SRC", "same table"),
 "iii_water_freq": (1.50, "per 100 house-yr", "SRC", "same table, water damage and freezing"),
 "iii_water_sev": (15400, "USD/claim", "SRC", "same table"),
 "chimney_fires_us_yr": (14200, "fires/yr", "SRC", "v4 (GLM B2 2; primary read by Claude): CPSC 2021-2023 Residential Fire Loss Estimates, Table 1a, Fireplace, Chimney, Chimney Connector, unintentional, annual average 14,200 (confined subset 10,500-13,700/yr). v3 carried an unsourced 25,000. https://www.cpsc.gov/s3fs-public/2021-to-2023-Residential-Fire-Loss-Estimates-Annual-Fire-Loss-Report.pdf"),
 # --- (h) physics floors at the edge
 "mn_record_low_f": (-60, "F", "SRC", "MN all-time low, 3 mi S of Tower, St. Louis Co., 2 Feb 1996. https://dnr.state.mn.us/climate/journal/960202_60_below.html"),
 "lp_tb_k": (231.1, "K", "SRC-RECALL", "propane normal boiling point -42.1 C (-43.7 F)"),
 "lp_dhvap_j_mol": (19040, "J/mol", "SRC-RECALL", "propane enthalpy of vaporization at Tb ~19.0 kJ/mol; Clausius-Clapeyron check: 108 psig at 70 F vs ~110 handbook"),
 "lp_reg_min_psig": (5.0, "psig", "ASM", "inlet pressure a two-stage system needs to hold 11 in w.c. at the appliance: check against the regulator's data sheet"),
 "lp_dlk_k": ({60: 100, 50: 90, 40: 80, 30: 70, 20: 60, 10: 45}, "BTU/h per in^2", "SRC", "RegO Field Topic 2022-08: capacity at 0 F = D x L x K, K by % fill. https://www.regoproducts.com/content/dam/pes/field_topics/Field_Topic_2022-08_Determining_Propane_Vapor_Capacity.pdf"),
 "lp_dlk_range_f": ((-15, 20), "F", "SRC", "RegO table range; outside it the linear fit is an extrapolation"),
 "lp_dlk_mult_per_f": (0.05, "1/F", "SRC", "same: multiplier 1.00 at 0 F, 0.75 at -5, 0.50 at -10, 0.25 at -15, 2.00 at +20; the table spans -15 to +20 F only, so below -15 F the rule gives no value (VOID, not zero)"),
 "lp_tanks": ({"500 gal": (37.4, 119.0), "1000 gal": (41.0, 190.0)}, "in (D, L)", "SRC-RECALL", "common US ASME tank sizes: CHECK against the dealer's tank"),
 "diesel_cloud_f": ({"#2 summer": 15, "#2 winterized blend": -10, "#1 (kerosene-type)": -40}, "F", "SRC-RECALL", "typical cloud points (wax crystals first appear); filters plug near the cold filter plugging point (CFPP) and the fuel stops flowing near the pour point, both below cloud; CFPP and pour by fuel VOID; varies by supplier, additive and month: CHECK at the rack"),
 "li_charge_floor_f": (32, "F", "SRC-RECALL", "unheated LFP/NMC/LCO: makers forbid charging below 0 C without cell heating (plating). v4 scope (Indus B2 5): LTO charges to about -30 C; a heated pack moves the floor by spending pack energy"),
}

def v(k):
    return P[k][0]

F2K = 5.0 / 9.0
def f_to_c(f): return (f - 32.0) * F2K
BTUHF_TO_WK = 0.5275   # 1 Btu/h.F = 0.5275 W/K
GAL_TO_L = 3.785

# ---------------------------------------------------------------- (a) house
def house_ua_wk(c):
    win = v("wall_gross_ft2") * v("window_frac")
    wall = v("wall_gross_ft2") - win - v("door_ft2")
    ach_nat = c["ach50"] / v("n_factor")
    parts_btu = {
        "walls":    wall / c["wall_R"],
        "windows":  win * c["win_U"],
        "doors":    v("door_ft2") * c["door_U"],
        "ceiling":  v("floor_ft2") / c["ceil_R"],
        "slab_edge":v("perim_ft") * c["slab_F"],
        "air_leak": 0.018 * v("volume_ft3") * ach_nat,
    }
    total = sum(parts_btu.values())
    return total * BTUHF_TO_WK, {k: round(x * BTUHF_TO_WK, 1) for k, x in parts_btu.items()}

def coast_hours(ua, C_jk, t0_c, tthr_c, tout_c, q_int):
    """Lumped single-node cool-down with constant internal gain.
    T(t) = Teq + (T0-Teq) exp(-t/tau), tau = C/UA, Teq = Tout + Q/UA."""
    teq = tout_c + q_int / ua
    if tthr_c <= teq:
        return float("inf")
    tau_h = C_jk / ua / 3600.0
    return tau_h * math.log((t0_c - teq) / (tthr_c - teq))

def budget_a():
    out = {"scope": "single-node lumped model; no solar gain (worst case: night/overcast); no wind term beyond ACH; "
                    "the coldest room and pipe runs in exterior walls freeze before the node mean: OPEN",
           "cases": {}}
    t0 = f_to_c(v("t_in0_f"))
    for key in ("case_L", "case_N", "case_T", "case_S", "case_M"):
        c = v(key)
        ua, parts = house_ua_wk(c)
        C = c["C_MJK"] * 1e6
        row = {"label": c["label"], "UA_W_per_K": round(ua, 1), "UA_parts_W_per_K": parts,
               "tau_h": round(C / ua / 3600, 1), "by_outdoor_F": {}}
        for tout_f in (0, -10, -20, -30):
            tout = f_to_c(tout_f)
            load_kw = ua * (t0 - tout) / 1000
            r = {"design_load_kW": round(load_kw, 1)}
            for thr_f in (50, 40, 32):
                h = coast_hours(ua, C, t0, f_to_c(thr_f), tout, v("q_internal_w"))
                r[f"h_to_{thr_f}F"] = "never" if h == float("inf") else round(h, 1)
            kwh_day = load_kw * 24
            r["wood_kg_day_masonry"] = round(kwh_day / v("kwh_per_kg_wood") / v("eta_masonry"), 0)
            r["wood_kg_day_stove"] = round(kwh_day / v("kwh_per_kg_wood") / v("eta_stove"), 0)
            row["by_outdoor_F"][tout_f] = r
        out["cases"][key] = row
    store_kwh = v("heater_mass_kg") * v("cp_masonry") * v("heater_dT_K") / 3600
    ua_m, _ = house_ua_wk(v("case_M"))
    ua_l, _ = house_ua_wk(v("case_L"))
    dT30 = t0 - f_to_c(-30)
    out["masonry_heater_store"] = {
        "stored_kWh_above_room": round(store_kwh, 0),
        "carry_h_case_M_at_-30F": round(store_kwh / (ua_m * dT30 / 1000), 1),
        "carry_h_case_L_at_-30F": round(store_kwh / (ua_l * dT30 / 1000), 1),
        "note": "store held above room temperature, released with no power; refilled by a 2-3 h firing",
    }
    out["heat_source_coupling"] = [
        "forced-air gas/propane/oil furnace: blower, inducer, igniter, controls need power -> fails with the grid (fuel in the tank does not help)",
        "boiler with circulator pump: same",
        "heat pump: grid only",
        "wood stove with no fan, masonry heater, cookstove: no power needed; fuel stock and labor are the limits",
        "generator: moves the dependency to fuel delivery and to the generator itself",
    ]
    out["open"] = ["basement/ground coupling", "measured C for real houses (blower-door + cool-down logs)",
                   "pipe-freeze location vs node mean", "occupant behaviour (one-room retreat cuts UA)",
                   "her claim that codes reward 2x4 framing: the 2021 IECC zone 6-7 walls already exceed 2x4 R-13; "
                   "what the code does not ask for is mass or outage coast time -> test which codes in her region are adopted and enforced"]
    return out

# ---------------------------------------------------------------- (b) farm
def machine_day(hp, hours):
    kw_rated = hp * 0.7457
    fuel_full = hp / v("sfe_hph_per_gal")
    fuel_avg = v("asabe_avg_gal_per_hph") * hp
    shaft_kwh = kw_rated * v("load_factor") * hours
    batt_nameplate = shaft_kwh / v("eta_drive") / v("dod")
    window = 24 - hours - v("turnaround_h")
    charge_kw = (batt_nameplate * v("dod")) / v("eta_charge") / window
    return {
        "rated_kW": round(kw_rated, 0),
        "diesel_gal_h_full_load": round(fuel_full, 1),
        "diesel_gal_h_ASABE_avg": round(fuel_avg, 1),
        "fuel_kWh_per_h_ASABE_avg": round(fuel_avg * v("kwh_per_gal_diesel_lhv"), 0),
        "diesel_gal_day": round(fuel_avg * hours, 0),
        "shaft_kWh_day": round(shaft_kwh, 0),
        "battery_nameplate_kWh": round(batt_nameplate, 0),
        "pack_mass_t": round(batt_nameplate / v("pack_kwh_per_kg") / 1000, 1),
        "charge_window_h": window,
        "charge_kW": round(charge_kw, 0),
        "charge_kVA": round(charge_kw / v("pf"), 0),
    }

def lateral_limit_kva():
    r_loop = v("cond_ohm_per_mi") * v("lateral_mi") * v("loop_factor")
    dv = v("vdrop_budget") * v("lateral_kv_ln") * 1000
    i = dv / r_loop
    return round(i, 1), round(i * v("lateral_kv_ln"), 0)

def budget_b():
    out = {"scope": "field days only; no livestock, no shop, no irrigation; one machine set per farm",
           "check_of_earlier_figures": {}}
    t = machine_day(v("tractor_hp"), v("plant_hours"))
    hp = v("tractor_hp")
    out["check_of_earlier_figures"] = {
        "claimed": "200 hp full load ~10 gal/h, ~400 kWh/h fuel, ~140 kWh/h work; 10 h day ~1.5 MWh, ~10 t pack; ~150 kW overnight",
        "full_load_gal_h": t["diesel_gal_h_full_load"],
        "full_load_fuel_kWh_h": round(t["diesel_gal_h_full_load"] * v("kwh_per_gal_diesel_lhv"), 0),
        "full_load_shaft_kWh_h": t["rated_kW"],
        "10h_full_load_battery_kWh": round(t["rated_kW"] * 10 / v("eta_drive") / v("dod"), 0),
        "10h_full_load_pack_t": round(t["rated_kW"] * 10 / v("eta_drive") / v("dod") / v("pack_kwh_per_kg") / 1000, 1),
        "verdict": "fuel and work per hour hold; 1.5 MWh is shaft energy at FULL load: the pack must be ~1.9 MWh nameplate (~12 t) "
                   "for that; at a field-average load factor it is ~1.0 MWh (~6-7 t). Charge power depends on the night window: see below.",
    }
    out["planting_tractor"] = t
    out["combine_harvest"] = machine_day(v("combine_hp"), v("harvest_hours"))
    out["cart_tractor_harvest"] = machine_day(v("cart_hp"), v("harvest_hours"))
    harvest_kw = out["combine_harvest"]["charge_kW"] + out["cart_tractor_harvest"]["charge_kW"]
    i, kva = lateral_limit_kva()
    out["grid_side"] = {
        "single_phase_transformers_kVA": v("xfmr_kva_list"),
        "planting_charge_kVA_vs_50kVA": round(t["charge_kVA"] / 50, 1),
        "harvest_night_charge_kW_two_machines": harvest_kw,
        "harvest_vs_50kVA": round(harvest_kw / v("pf") / 50, 1),
        "lateral_voltage_limited_A": i,
        "lateral_voltage_limited_kVA": kva,
        "lateral_capacity_multiples_one_harvest_set_uses": round(harvest_kw / v("pf") / kva, 2),
        "note": "a single-phase lateral's voltage budget, not only the pole transformer, caps the load: "
                "regulators, capacitors, reconductoring or a three-phase extension lift it; each is copper/aluminium/steel and crew time",
    }
    corn_bu = v("farm_acres") * v("corn_share") * v("corn_bu_ac")
    lp_gal = corn_bu * v("points_removed") * v("lp_gal_bu_pt")
    lp_kwh = lp_gal * v("kwh_per_gal_lp")
    out["grain_drying"] = {
        "corn_bu": round(corn_bu),
        "lp_gal_season": round(lp_gal),
        "heat_MWh_season": round(lp_kwh / 1000, 0),
        "mean_heat_kW_over_window": round(lp_kwh / (v("drying_days") * 24), 0),
        "electric_kW_resistance": round(lp_kwh / (v("drying_days") * 24), 0),
        "electric_kW_heat_pump_ASM_cop": round(lp_kwh / (v("drying_days") * 24) / v("hp_cop"), 0),
        "note": "drying heat lands in the same weeks as harvest charging; dryer fans are already large electric loads "
                "(often three-phase or on phase converters): fan kW VOID here",
    }
    out["season_energy_compare"] = {
        "harvest_machines_shaft_MWh_per_day": round((out["combine_harvest"]["shaft_kWh_day"] + out["cart_tractor_harvest"]["shaft_kWh_day"]) / 1000, 1),
        "drying_heat_MWh_per_day": round(lp_kwh / v("drying_days") / 1000, 1),
    }
    out["open"] = ["combine power under load (no PTO rating; 0.044 rule applied by analogy)",
                   "grain trucks to elevator/terminal (diesel today; distance and tonnage VOID)",
                   "pack cold derate for winter chores (feeding, snow) at -20 F",
                   "soil compaction from pack mass vs today's ballast practice",
                   "her region's actual service transformer sizes, lateral lengths, conductor (co-op data)",
                   "swap-pack or tethered (cable) tractors change the charge-window constraint: not modelled"]
    return out

# ---------------------------------------------------------------- (c) commute and crews
def budget_c():
    usable = v("ev_pack_kwh")
    warm_kwh_mi = usable / v("ev_rated_mi")
    rows = {}
    for label, frac in (("20F_hvac_AAA", v("range_frac_20F_hvac")),
                        ("-22F_ASM_EPA_interp", v("range_frac_m22F")),
                        ("-30F_ASM", v("range_frac_m30F"))):
        kwh_mi = warm_kwh_mi / frac
        r = {"range_mi_full": round(v("ev_rated_mi") * frac, 0), "kWh_per_mi": round(kwh_mi, 2), "days_on_stranded_charge": {}}
        for rt in v("commute_rt_mi_list"):
            days, soc = 0, v("soc_at_outage")
            while True:
                soc -= v("parked_loss_per_day")
                need = rt * kwh_mi / usable
                if soc - need < 0.05:  # 5% floor ASM: do not drain to zero in the cold
                    break
                soc -= need
                days += 1
                if days > 60: break
            r["days_on_stranded_charge"][rt] = days
        rows[label] = r
    veh = v("county_households") * v("vehicles_per_hh")
    ev_mi_m30 = veh * (v("soc_at_outage") - 0.05) * usable / (warm_kwh_mi / v("range_frac_m30F"))
    ice_mi = veh * v("ice_tank_gal_mean") * v("ice_mpg_cold")
    crew_kwh = (v("truck_mi_per_day") * v("truck_kwh_per_mi_warm") * v("truck_cold_factor")
                + v("truck_epto_kw") * v("truck_aerial_h"))
    return {
        "scope": "unplugged vehicles at outage start; no public charging in the outage area; vehicles as listed in params",
        "commuter_ev": rows,
        "county_travel_left_in_tanks_and_packs_mi": {"all_EV_at_-30F": round(ev_mi_m30), "all_ICE": round(ice_mi),
            "note": "ICE figure also needs fuel pumps powered to refill; farm tanks with gravity or hand pumps do not"},
        "restoration_truck_if_electric": {
            "kWh_needed_per_day": round(crew_kwh, 0), "pack_kWh": v("truck_pack_kwh"),
            "days_per_charge": round(v("truck_pack_kwh") * v("dod") / crew_kwh, 2),
            "diesel_truck_days_per_tank": round(v("truck_diesel_gal") * v("truck_mpg") / v("truck_mi_per_day"), 1),
            "note": "an electric crew truck recharges from the grid it is restoring, or from a diesel/gas genset",
        },
        "restoration_order": "SRC-RECALL general utility practice: transmission and substations, then critical facilities, "
                             "then feeders by customers served, then taps/laterals, then single services: rural laterals come last",
        "open": ["measured cold range below -30 C (none found)", "rural vs urban outage duration (EIA-861 SAIDI/CAIDI by utility, not pulled)",
                 "pre-staging and fly-in crew effects on workforce (her point; no data pulled)",
                 "school buses, ambulances, propane/fuel delivery trucks: same budget, not run"],
    }

# ---------------------------------------------------------------- (d) water and sanitation
def budget_d():
    gal_day = v("people_per_hh") * v("gpcd_domestic")
    pump_h = gal_day / v("well_gpm") / 60
    herd_gal = v("cows") * v("gal_per_cow_day")
    herd_h = herd_gal / v("well_gpm") / 60
    town_avg_gpm = v("town_pop") * v("town_gpcd_ww") / 1440
    town_peak_gpm = town_avg_gpm * v("peak_factor")
    return {
        "scope": "loads in an outage; pumps only (no treatment plant, no heat tape, no stock-tank heaters)",
        "household_well": {"gal_day": gal_day, "pump_h_day": round(pump_h, 2),
                           "kWh_day": round(pump_h * v("well_pump_kw_run"), 2),
                           "start_kVA_approx": round(v("well_pump_kw_run") * v("lra_multiple") / 0.8, 1),
                           "note": "energy is small; the start surge sizes the generator, and no power = no water"},
        "dairy_herd_water": {"gal_day": herd_gal, "pump_h_day_at_same_gpm": round(herd_h, 1),
                             "kWh_day": round(herd_h * v("well_pump_kw_run"), 1),
                             "note": "plus milking, cooling, ventilation: VOID here"},
        "septic": {"gravity": "0 kW: works with no power",
                   "mound_or_pressure": f"pump {v('mound_pump_kw')} kW in doses; reserve ~{v('mound_reserve_days')} d (ASM) before backup",
                   "aerobic_unit_kWh_day": round(v("atu_kw") * 24, 1)},
        "town_lift_station": {"avg_inflow_gpm": round(town_avg_gpm, 0), "peak_inflow_gpm": round(town_peak_gpm, 0),
                              "minutes_to_overflow_avg": round(v("wetwell_reserve_gal") / town_avg_gpm, 0),
                              "minutes_to_overflow_peak": round(v("wetwell_reserve_gal") / town_peak_gpm, 0),
                              "pump_kW": v("lift_kw"),
                              "note": "Ten States Standards (SRC-RECALL) call for emergency power or storage; generator fuel delivery is the dependency"},
        "coupling": "well, septic pump, lift station, furnace blower, EV charger and tractor charger share one feeder: one fault removes all of them at once",
        "open": ["Minnesota/Wisconsin septic pump-tank reserve rule text", "share of rural homes on mound vs gravity in her region",
                 "town water tower storage days", "frost depth vs service lines in a no-heat outage"],
    }

# ---------------------------------------------------------------- (e) materials
def budget_e():
    b = budget_b()
    packs = (b["planting_tractor"]["battery_nameplate_kWh"] + b["combine_harvest"]["battery_nameplate_kWh"]
             + b["cart_tractor_harvest"]["battery_nameplate_kWh"])
    al_per_mile_kg = v("al_kg_per_m_1_0_acsr") * 1609 * 2
    return {
        "scope": "one farm's machine set + one mile of single- to three-phase upgrade; mass in kg; not a full LCA",
        "per_farm_battery": {"pack_kWh": packs, "Li_kg": round(packs * v("li_kg_per_kwh")),
                             "graphite_kg": round(packs * v("graphite_kg_per_kwh"))},
        "per_vehicle_copper_kg": {"BEV": v("cu_kg_bev"), "ICE": v("cu_kg_ice"), "200kW_charger": v("cu_kg_charger_200kw")},
        "three_phase_upgrade_per_mile": {"conductor_kg_two_added_phases": round(al_per_mile_kg),
                                         "primary_Al_smelt_MWh": round(al_per_mile_kg * v("acsr_al_mass_frac") * v("al_smelt_kwh_per_kg") / 1000, 1),
                                         "Al_mass_fraction": v("acsr_al_mass_frac"),
                                         "note": "Al share of 1/0 ACSR mass from areas x densities; poles, crossarms, insulators, regulators VOID"},
        "transformers": {"NREL_growth_needed_by_2050": v("nrel_xfmr_growth"),
                         "core_steel": "grain-oriented electrical steel: one US producer (Cleveland-Cliffs, SRC-RECALL); amorphous cores another route"},
        "where_mined_SRC_RECALL_UNCHECKED": [
            ("lithium", "Australia (Pilbara, hard rock), Chile/Argentina (Atacama/Puna salars, desert, water-limited); refining mostly China"),
            ("cobalt", "DR Congo ~70%+ (Copperbelt, tropical)"),
            ("nickel", "Indonesia ~50%+ (laterite, captive coal power for smelting/HPAL); Russia (Norilsk, Arctic)"),
            ("graphite", "China ~75%+ of natural; anode processing ~90%+ China"),
            ("copper", "Chile, Peru (Andes, desert/high altitude), DR Congo; US: Arizona, Utah; Duluth Complex Cu-Ni (NE Minnesota) unmined"),
            ("bauxite/aluminium", "Australia, Guinea; smelting where power is cheap (often hydro or coal)"),
            ("rare earths (PM motors)", "China ~60-70% mining, ~90% separation"),
        ],
        "hypothesis_H_E1_PROPOSED": "her claim: raw materials come from harsh-climate edges with the weakest grids. "
                                    "Test: for each top-3 producer region, climate class + grid reliability (or captive/off-grid power share) "
                                    "vs national average; data VOID here",
        "open": ["electric tractor copper content (no source found)", "recycling/return flows", "mine-site energy source by region",
                 "lead times for 25-500 kVA units in 2026 (pull from NRECA/APPA surveys)"],
    }

# ---------------------------------------------------------------- (f) freeze, thaw, water service, CLPU, warming network
def pipe_freeze_h(ambient_fn, dt_s=60.0, t_max_h=200.0):
    """Explicit stepping: water in a bare pipe, ambient given as a function of hours.
    returns (h_to_0C, h_to_block) where block = ice_block_frac of the water frozen."""
    a = math.pi * v("pipe_od_m")              # m2 per m
    m = math.pi / 4 * v("pipe_id_m") ** 2 * 1000.0  # kg per m
    T = v("t_water0_c"); ice = 0.0; t = 0.0; t0 = None
    L = 334e3 * m * v("ice_block_frac")
    while t < t_max_h * 3600:
        q = v("h_pipe_w_m2k") * a * (T - ambient_fn(t / 3600.0))   # W/m, out of the water
        if T > 0.0:
            T -= q * dt_s / (m * 4186.0)
            if T <= 0.0: T = 0.0; t0 = t / 3600.0
        else:
            if q > 0: ice += q * dt_s
            if ice >= L: return t0, t / 3600.0
        t += dt_s
    return t0, float("inf")

def budget_f():
    out = {"scope": "1/2 in copper line; lumped crawl/pit air node; the line is the coldest point; no heat tape, no drip",
           "freeze_h_by_outdoor_F_and_crawl_tau": {}}
    tc0 = f_to_c(v("crawl_t0_f"))
    for tout_f in (0, -10, -20, -30):
        to = f_to_c(tout_f); row = {}
        for tau in v("tau_crawl_h_list"):
            amb = (lambda tt, to=to, tau=tau: to + (tc0 - to) * math.exp(-tt / tau))
            _, blk = pipe_freeze_h(amb)
            row[f"tau_{tau}h"] = round(blk, 1)
        # pipe in an exterior wall of the case L house: wall cavity tracks the house node
        ua, _ = house_ua_wk(v("case_L")); C = v("case_L")["C_MJK"] * 1e6
        tin0 = f_to_c(v("t_in0_f")); teq = to + v("q_internal_w") / ua; tau_h = C / ua / 3600
        f = v("wallcavity_frac")
        amb_w = (lambda tt, to=to: (teq + (tin0 - teq) * math.exp(-tt / tau_h)) * (1 - f) + to * f)
        _, blk_w = pipe_freeze_h(amb_w)
        row["ext_wall_stud2x4"] = round(blk_w, 1)
        out["freeze_h_by_outdoor_F_and_crawl_tau"][tout_f] = row
    # thaw: melt the blocking ice in crawl air at thaw_air_c
    a = math.pi * v("pipe_od_m"); m = math.pi / 4 * v("pipe_id_m") ** 2 * 1000
    q_in = v("h_pipe_w_m2k") * a * v("thaw_air_c")
    melt_h = 334e3 * m * v("ice_block_frac") / q_in / 3600
    out["thaw_after_power_returns_h"] = {"crawl_rewarm": v("crawl_rewarm_h"), "melt_block": round(melt_h, 1),
                                        "total": round(v("crawl_rewarm_h") + melt_h, 1),
                                        "note": "fully frozen runs take ~2x the melt time; bursts show as leaks during thaw (pressure mechanism, Gordon 1996)"}
    out["municipal_pressure_loss"] = {
        "flush_h": v("flush_h"),
        "lab_h": v("coliform_incubation_h") * v("bwn_sample_rounds"),
        "min_h_to_lab_clearance": v("flush_h") + v("coliform_incubation_h") * v("bwn_sample_rounds"),
        "authority_decision_h": "VOID",
        "notice_lifted_h": "min_h_to_lab_clearance + authority_decision_h (lower bound only)",
        "texas_2021": v("tx2021_bwn"),
        "note": "sample transport to a certified lab needs roads, fuel and a powered lab; lab negatives are the floor, the authority's call sets the date",
    }
    fossil_kw = v("feeder_homes") * v("home_kw_diverse_fossil") * v("clpu_mult_fossil") / 1000
    rows = {}
    for key in ("case_L", "case_N", "case_M"):
        ua, _ = house_ua_wk(v(key))
        kw_m20 = ua * (f_to_c(v("t_in0_f")) - f_to_c(-20)) / 1000
        mw = v("feeder_homes") * (kw_m20 + 0.5) / 1000   # +0.5 kW non-heat ASM; strip heat (COP 1) = worst case; real COP at -20 F is model-dependent
        rows[key] = {"per_home_kW_at_-20F_strip_heat": round(kw_m20, 1), "feeder_MW_on_pickup": round(mw, 1),
                     "x_feeder_limit": round(mw / v("feeder_mva") / v("pf"), 2)}
    out["cold_load_pickup"] = {"feeder_limit_MVA": v("feeder_mva"),
                               "fossil_heat_homes_MW": round(fossil_kw, 1),
                               "fossil_x_limit": round(fossil_kw / v("feeder_mva") / v("pf"), 2),
                               "electric_heat_after_long_outage": rows,
                               "note": "after hours cold, every thermostat calls at once: diversity is gone. Rows assume strip heat (COP 1), the worst case; "
                                       "a cold-climate heat pump's COP at -20 F depends on the model (some stay above 1, some lock out "
                                       "to strips: VOID by model), and each unit's COP divides only its heat share, not the ~0.5 kW non-heat load (v4, GPT-blind D2). Above x1 the feeder trips or is restored "
                                       "in sections: each section adds time while the pipes keep freezing"}
    people = v("town_households") * v("town_people_per_hh")
    host_cap = v("town_households") / 100 * v("host_hh_per_100") * v("host_slots")
    stuck = people * v("share_cannot_travel")
    out["warming_network"] = {
        "town_people": round(people), "rural_host_slots": round(host_cap),
        "people_who_cannot_reach_a_host": round(stuck),
        "people_left_after_hosts": round(max(0, people - host_cap)),
        "CAH_inpatient_beds": v("cah_beds"), "CAH_generator_fuel_h": "VOID",
        "people_per_CAH_bed_if_stuck_go_to_hospital": round(stuck / v("cah_beds"), 0),
        "note": "houses fall below 50 F in hours (budget a); hosts need mass/wood heat AND guests need a way to reach them (budget c). "
                "Schools/churches as warming centres need their own heat and power: VOID",
    }
    out["open"] = ["well-pit and buried-service thermal model (ground at depth stays above 0 C; the pit lid and riser do not)",
                   "measured crawl tau in her region (data logger in a crawlspace through one outage)",
                   "MN/WI boil-notice lifting rule text", "feeder pickup measurements from a co-op",
                   "host-home count: who in her region has mass or wood heat that runs with no power",
                   "CAH generator fuel hours and resupply route"]
    return out

# ---------------------------------------------------------------- (g) burn rules
def budget_g():
    """Box model: a cluster of N homes, square, side L = sqrt(N*lot); wind crosses it at u under a lid at H.
    C_added = flux * L / (u * H), flux = share * g/h / 3600 / lot.  Steady state, well mixed under the lid,
    no deposition, no terrain drainage (valleys pool smoke: makes it worse) -> DERIVED, screening only."""
    rows = {}
    for lot in v("lot_m2_list"):
        for n in v("cluster_hh_list"):
            L = math.sqrt(n * lot)
            for H in v("mix_h_m_list"):
                for e in v("stove_g_per_h_list"):
                    flux = v("share_burning") * e / 3600.0 / lot
                    c = flux * L / (v("wind_m_s") * H) * 1e6
                    rows[f"lot{lot}_n{n}_H{H}_e{e}"] = round(c, 2)
    # the threshold: household count at which a 50 m inversion and 7.5 g/h reaches the 24-h standard
    thr = {}
    for lot in v("lot_m2_list"):
        flux = v("share_burning") * 7.5 / 3600.0 / lot
        L_need = v("pm25_24h_naaqs") * 1e-6 * v("wind_m_s") * 50 / flux
        thr[lot] = round(L_need ** 2 / lot)
    exp_fire = v("iii_fire_freq") * v("iii_fire_sev")
    exp_water = v("iii_water_freq") * v("iii_water_sev")
    return {
        "scope": "screening box model of added PM2.5 (ug/m3) over background; insurance figures are national all-cause",
        "added_pm25_ug_m3": rows,
        "homes_to_reach_35ug_at_50m_lid_7.5g_h": thr,
        "reading": "added smoke scales with sqrt(N/lot) and 1/(mixing height). 200 homes on quarter-acre lots under a 50 m night lid: "
                   "+2.5 (certified 2 g/h) to +25 ug/m3 (old 20 g/h stoves), i.e. 7-70% of the 24-h standard before background is added; "
                   "the same 200 homes at 40-acre spacing: +0.2 to +2. Mid-range stoves reach 35 on their own at ~2,800 quarter-acre homes. "
                   "Her ~200-home cluster line sits where old stoves + winter background + a shallow lid can cross; the line moves with "
                   "lid height, stove mix and terrain. A rule keyed to density and inversion forecasts, not a blanket ban, follows (PROPOSED)",
        "insurance_breadcrumb_USD_per_100_house_years": {"fire_and_lightning": round(exp_fire), "water_and_freezing": round(exp_water),
            "note": "both all-cause; the chimney share of fire and the outage-freeze share of water are VOID; money is the trail, "
                    "the physics is the anchor: freeze claims rise with outage length (budget f), chimney claims with maintenance skill"},
        "skill_layer": "chimney and stove care (sweeping, creosote reading, draft, wood seasoning) is practiced knowledge: once no one in a "
                       "place practices it, restarting needs a teacher from elsewhere; cost of re-acquisition VOID (PROPOSED: irreversible on a "
                       "generation scale)",
        "open": ["measured PM2.5 in small Upper Midwest towns on inversion nights", "valley pooling", "outage-exemption rules (which burn bans "
                 "exempt outages; Montreal-type rules exempt only if a stove exists)", "insurer underwriting rules on chimneys in MN/WI (VOID)",
                 "IBHS FORTIFIED has no cold-climate freeze/backup-heat standard found: OPEN"],
    }

def lp_psig(t_f):
    t_k = f_to_c(t_f) + 273.15
    p_atm = math.exp(v("lp_dhvap_j_mol") / 8.314 * (1.0 / v("lp_tb_k") - 1.0 / t_k))
    return p_atm * 14.696 - 14.696

def budget_h():
    """Two independent limits on propane: (1) saturation pressure of the liquid (Clausius-Clapeyron);
    (2) how fast the tank wall can carry ambient heat in to boil it (vendor D x L x K rule, linear in air T inside its -15 to +20 F table; VOID outside it).
    House demand from budget (a) UA at 68 F indoor. Screening only."""
    temps = [20, 0, -10, -15, -20, -30, -40, v("mn_record_low_f")]
    press = {t: round(lp_psig(t), 1) for t in temps}
    cap = {}
    for name, (D, L) in v("lp_tanks").items():
        for fill in (60, 30, 20):
            row = {}
            for t in temps:
                lo, hi = v("lp_dlk_range_f")
                if lo <= t <= hi:
                    row[f"{t}F"] = round(D * L * v("lp_dlk_k")[fill] * (1.0 + v("lp_dlk_mult_per_f") * t) / 1000.0, 1)
                else:
                    row[f"{t}F"] = "VOID (outside vendor table)"
            cap[f"{name} at {fill}% fill"] = row
    need = {}
    for key in ("case_L", "case_N", "case_M"):
        c = v(key); ua, _ = house_ua_wk(c)
        need[c["label"]] = {f"{t}F": round(ua * (f_to_c(v("t_in0_f")) - f_to_c(t)) * 3.412 / 1000 / 0.95, 1) for t in temps}
    return {
        "scope": "propane tank vapor delivery vs house demand; diesel, lithium and wood floors as recalled limits; heat-side edge VOID",
        "lp_saturation_psig": press,
        "lp_below_regulator_min_F": [t for t in temps if lp_psig(t) < v("lp_reg_min_psig")],
        "lp_tank_vaporization_kBTU_h": cap,
        "house_gas_demand_kBTU_h_at_95pct_furnace": need,
        "diesel_cloud_point_F": v("diesel_cloud_f"),
        "li_charge_floor_F": v("li_charge_floor_f"),
        "reading": "two floors stack on propane. By the vendor rule a 500 gal tank at 30% fill gives ~312 kBTU/h at 0 F and ~78 at -15 F, "
                   "while the 2x4 house wants ~41-53 kBTU/h from 0 to -20 F: the house is fed down to -15 F with margin shrinking fast. "
                   "The vendor table stops at -15 F, so tank-wall delivery at -20 F and below is VOID, not zero: carrying the linear fit "
                   "on to zero at -20 F (as v1 of this key did) was an extrapolation, corrected after GPT's B2 audit (PR 757). A vaporizer "
                   "needs power or a flame. A furnace blower needs grid "
                   "power at any temperature, so propane forced air shares the grid's failure mode. Saturation pressure alone falls under "
                   "the assumed 5 psig regulator minimum near -30 F and reaches 0 psig at -44 F. At the Tower record (-60 F) the tank delivers "
                   "nothing on its own. Diesel starts to cloud (wax crystals) at its cloud point, plugs filters near its CFPP and stops flowing near its pour point, both lower than cloud; #1 clouds near -40 F. Lithium packs cannot be charged below "
                   "32 F without heating them, which takes energy from the same pack or the grid. A mass stove with stored seasoned wood has "
                   "no physics floor in this range: its limits are wood stock, draft at start-up and the skill to run it (PROPOSED)",
        "layer_count_vs_independence": "layers that share a cause (grid power for a furnace blower, a well pump and a heat-pump; or one "
                   "fuel truck for propane and diesel) fail together; count independent failure modes, not layers. Her field figure: "
                   "5-6 layers at the rural edge, where 2-3 often fail at once (OBSERVED, her channel); a common-cause model (beta factor) "
                   "for these layers is VOID",
        "open": ["propane vapor rule's form below -20 F (vendor tables stop; ground-buried tanks run warmer: VOID)",
                 "regulator minimum inlet pressure by model", "tank sizes at actual farms", "diesel cloud points and CFPP at MN/WI racks by month",
                 "heat-side edge: cooling load, water, mass/clay and humidity zoning (budget VOID)",
                 "IEEE 1366 major event day exclusion: how much outage at the edge drops out of SAIDI/SAIFI (VOID)"],
    }

BUDGETS = {"a": budget_a, "b": budget_b, "c": budget_c, "d": budget_d, "e": budget_e, "f": budget_f, "g": budget_g, "h": budget_h}
TITLES = {"a": "home heat loss and coast time without power", "b": "farm field work: energy, pack, charge vs grid",
          "c": "commute and restoration crews on stranded charge", "d": "well, septic, lift station in an outage",
          "e": "materials chain for the electrified rural version",
          "f": "pipe freeze, thaw, boil notice, cold-load pickup, warming network vs hospital",
          "g": "burn rules: smoke vs household density; insurance breadcrumb; skill layer",
          "h": "physics floors at -20 to -60 F: propane vapor, diesel cloud/CFPP, lithium charge, wood; layers vs independent failures"}

def show(d, ind=0):
    pad = "  " * ind
    if isinstance(d, dict):
        for k, x in d.items():
            if isinstance(x, (dict, list)):
                print(f"{pad}{k}:"); show(x, ind + 1)
            else:
                print(f"{pad}{k}: {x}")
    elif isinstance(d, list):
        for x in d:
            if isinstance(x, (dict, list, tuple)) and not isinstance(x, tuple):
                show(x, ind + 1)
            else:
                print(f"{pad}- {x if not isinstance(x, tuple) else ' : '.join(x)}")

def main(argv):
    if "--set" in argv:
        while "--set" in argv:
            i = argv.index("--set"); k, val = argv[i + 1].split("=", 1)
            old = P[k]; P[k] = (type(old[0])(val) if not isinstance(old[0], (dict, list)) else json.loads(val), old[1], "ASM", "set on command line")
            del argv[i:i + 2]
    if "--seal" in argv:
        f = argv[argv.index("--seal") + 1]
        h = hashlib.sha256(open(f, "rb").read()).hexdigest()
        print(f"seal  file={f}  sha256={h}  utc={datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')}")
        return
    if "--params" in argv:
        for k, (val, unit, tag, src) in P.items():
            print(f"{k:28s} {str(val):>10.60s} {unit:10s} {tag:11s} {src}")
        return
    keys = [a for a in argv if a in BUDGETS] or list(BUDGETS)
    res = {k: BUDGETS[k]() for k in keys}
    if "--json" in argv:
        print(json.dumps(res, indent=1, default=str)); return
    for k in keys:
        print(f"\n===== ({k}) {TITLES[k]} =====")
        show(res[k])

if __name__ == "__main__":
    main(sys.argv[1:])
```
