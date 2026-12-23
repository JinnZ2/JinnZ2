"""Builds cases/anti_idling_rule.json (fix_claim_audit worked case). Run: python3 build_anti_idling_case.py
Kept beside the JSON so every value, tag and source can be read and changed in one place.
written by: Claude (claude-opus-5-5) · fix-claim audit worked case · 2026-12-19 · co-authored, CC0"""
import os
import json
HELPER = "page read 2026-12-19 by a research helper of this session; values copied from that read"
DOE = "DOE VTO / Argonne, 'Long-Haul Truck Idling Burns Up Profits', Aug 2015, https://afdc.energy.gov/files/u/publication/hdv_idling_2015.pdf"
ATRI = "ATRI 2024 Compendium of Idling Regulations and Cab Card, https://truckingresearch.org/wp-content/uploads/2024/09/2024-ATRI-IdlingCompendium-Sept.pdf (says to verify against the codes)"
def o(v=None, unit="1", src="", lo=None, hi=None, **kw):
    d = {"unit": unit, "tag": "OBSERVED", "source": src, "checked": True, "read_note": HELPER}
    if lo is None: d["value"] = v
    else: d["lo"], d["hi"] = lo, hi
    d.update(kw); return d
def void(unit, what, look):
    return {"unit": unit, "tag": "VOID", "what": what, "where_to_look": look}
def line(id, m, stage, flow, effect, calc, tag="DERIVED", at="", claimant=False, legs=None, what=""):
    d = {"id": id, "measurand": m, "stage": stage, "flow": flow, "effect": effect, "calc": calc, "tag": tag,
         "what": what, "at": at, "claimant_counts": claimant}
    if legs: d["legs"] = legs
    return d

constants = {
 "idle_rate": o(unit="gal h^-1", lo=0.6, hi=1.5, src=DOE + " (cab-comfort table, idling row)"),
 "idle_rate_headline": o(0.8, "gal h^-1", DOE + ": 'Idling a heavy-duty truck consumes about 0.8 gallon of fuel per hour.'"),
 "lhv": o(128488, "Btu gal^-1", "AFDC Fuel Properties Comparison, low sulfur diesel, LHV, https://afdc.energy.gov/fuels/properties"),
 "mj_per_btu": {"value": 0.00105505585, "unit": "MJ Btu^-1", "tag": "OBSERVED", "source": "International Table Btu = 1055.05585 J (definition)", "checked": True},
 "refinery_eff": o(unit="1", lo=0.85, hi=0.899, src="Argonne/GM well-to-tank 2001 Table 8 (low-sulfur diesel 85-89%); Palou-Rivera & Wang, Argonne 2010 (89.9%, distillate group); refinery step only"),
 "upstream_crude": void("1", "MJ of crude extraction + crude transport per MJ diesel delivered (beyond the refinery)", "Argonne GREET well-to-pump, diesel pathway"),
 "fuel_delivery": void("1", "MJ to move finished diesel refinery -> truck stop per MJ delivered (pipeline, tanker semi)", "GREET distribution stage; terminal and tanker-truck records"),
 "alt_rate": {"value": 0, "unit": "gal h^-1", "tag": "PROPOSED", "basis": "base scenario is 60 F: no cab heat or cooling assumed needed; the owner's field reading may differ"},
 "heater_rate": o(unit="gal h^-1", lo=0.04, hi=0.08, src=DOE + " (diesel-fired heater row)"),
 "apu_rate": o(unit="gal h^-1", lo=0.2, hi=0.5, src=DOE + " (APU row)"),
 "starts_per_h": {"value": 0.1, "unit": "start h^-1", "tag": "PROPOSED", "checked": False,
                  "basis": "one engine restart per 10-hour off-duty period (49 CFR 395.3 10-hour off duty; not read this pass)"},
 "start_energy": void("MJ start^-1", "fuel + battery energy per restart after an engine-off rest, by ambient", "starter draw x crank time x recharge; OEM and fleet data"),
 "battery_wear_per_start": void("MJ start^-1", "battery capacity used up per deep cold cycle, as embodied joules (lead mining, smelting, manufacture, semi legs) per start", "BCI cycle-life data; battery LCA"),
 "engine_wear_per_start": void("MJ start^-1", "embodied joules of parts worn per cold start (starter, ring/bearing wear, oil)", "engine OEM wear studies; fleet maintenance records"),
 "aftertreatment_reheat": void("MJ start^-1", "fuel spent bringing SCR/DPF back above ~200 C after an engine-off rest", "OEM thermal-management data; CARB / Dixit 2017 low-temperature duty"),
 "alt_embodied": void("MJ h^-1", "heater / APU / battery-HVAC: mining, manufacture, replacement, amortized per rest hour", "equipment LCA; service life records"),
 "alt_freight": void("MJ h^-1", "freight of the alternative equipment and its spares, amortized per rest hour", "supply chain records"),
 "alt_maint": void("MJ h^-1", "maintenance energy and parts of the alternative equipment per rest hour", "fleet maintenance records"),
 "body_load": void("MJ h^-1", "driver thermoregulation and sleep-loss load with engine off at this ambient (metabolic joules)", "thermal physiology; driver field readings (owner channel: 105 F and -20 F cabs)"),
 "failed_start": void("MJ h^-1", "jump-start / tow trips per rest hour after a failed cold restart, in joules", "roadside service records by ambient"),
 "idle_nox": void("g h^-1", "NOx per idle hour, class 8, warm engine", "EPA MOVES idle emission rates; in-use PEMS studies"),
 "restart_nox_excess": void("g start^-1", "NOx above the warm rate per restart before SCR reaches ~200-250 C", "PEMS cold-start studies; Dixit 2017 data set"),
 "heater_nox": void("g h^-1", "NOx from a diesel-fired bunk heater or APU per hour", "heater / APU emission certifications"),
 "idle_hours": o(1800, "h yr^-1", DOE + ": 'a long-haul truck idles about 1,800 hours per year, using about 1,500 gallons of diesel'"),
 "annual_gal_claim": o(1500, "gal yr^-1", DOE + " (same sentence)"),
 "exempt_share": void("1", "share of a truck's idle hours that no rule reaches: no statewide rule (MN, WI), temperature exemptions, time allowances", "route log of idle hours by place and ambient, against " + ATRI),
 "annual_costs": void("MJ yr^-1", "the rest-hour adds lines summed over the route's hour-by-ambient mix", "run the E_hr ledger per scenario, weight by the route's idle hours per ambient"),
}

E, N, Y = "E_hr", "NOx_hr", "E_yr"
lines = [
 line("idle_fuel_not_burned", E, "use", "energy", "removes", "idle_rate * lhv * mj_per_btu", "DERIVED",
      "the truck at the rest stop", claimant=True, what="diesel not burned at idle (table range 0.6-1.5 gal/h)"),
 line("refinery_energy_avoided", E, "refining", "energy", "removes", "idle_rate * lhv * mj_per_btu * (1 / refinery_eff - 1)",
      at="refineries", what="refinery energy behind the diesel not burned"),
 line("crude_upstream_avoided", E, "extraction", "energy", "removes", "idle_rate * lhv * mj_per_btu * upstream_crude",
      at="oil fields, crude pipelines and tankers", what="crude extraction and transport behind the diesel not burned"),
 line("fuel_delivery_avoided", E, "transport", "energy", "removes", "idle_rate * lhv * mj_per_btu * fuel_delivery",
      at="product pipelines and tanker semis", legs=["pipeline", "tanker semi"], what="delivery of the diesel not burned"),
 line("cab_heat_or_cool_fuel", E, "use", "energy", "adds", "alt_rate * lhv * mj_per_btu / refinery_eff",
      at="the truck: bunk heater (cold) or APU (hot)", what="fuel for cab heat or cooling with the engine off, incl. refinery"),
 line("alt_equipment_made", E, "manufacture", "energy", "adds", "alt_embodied", at="equipment and battery makers",
      what="heater / APU / battery HVAC made and replaced"),
 line("alt_equipment_freight", E, "transport", "energy", "adds", "alt_freight", at="supply chain", legs=["ship", "rail", "semi"]),
 line("restart_energy", E, "use", "energy", "adds", "starts_per_h * start_energy", at="the truck at the rest stop"),
 line("aftertreatment_reheat", E, "use", "energy", "adds", "starts_per_h * aftertreatment_reheat", at="the truck after restart"),
 line("battery_cycling", E, "replacement", "material", "adds", "starts_per_h * battery_wear_per_start",
      at="lead mines and smelters, battery plants, semi legs to the shop"),
 line("cold_start_wear", E, "maintenance", "material", "adds", "starts_per_h * engine_wear_per_start", at="engine shop"),
 line("alt_equipment_upkeep", E, "maintenance", "energy", "adds", "alt_maint", at="shop"),
 line("failed_restart_trips", E, "maintenance", "energy", "adds", "failed_start", at="roadside service, tow"),
 line("driver_body_load", E, "body", "body_load", "adds", "body_load", at="the driver in the sleeper"),
 line("idle_nox_not_emitted", N, "use", "emission", "removes", "idle_nox", at="the rest stop air", claimant=True),
 line("restart_nox", N, "use", "emission", "adds", "starts_per_h * restart_nox_excess", at="the rest stop air"),
 line("heater_or_apu_nox", N, "use", "emission", "adds", "heater_nox", at="the rest stop air"),
 line("annual_fuel_and_refinery_avoided", Y, "use", "energy", "removes",
      "idle_hours * (1 - exempt_share) * idle_rate_headline * lhv * mj_per_btu / refinery_eff",
      at="the truck and the refineries", claimant=True, what="1,800 h/yr less the hours no rule reaches"),
 line("annual_rest_hour_costs", Y, "use", "energy", "adds", "annual_costs", at="see E_hr ledger"),
]

nodes = {
 "T1_rest_saves_idle_fuel": {"says": "an engine-off rest hour under the rule saves the idle fuel", "tag": "PROPOSED",
    "basis": "the rule's stated purpose (fuel and exhaust saved), as DOE states the saving",
    "requires": ["N_idle_rate", "N_cab_safe_engine_off", "N_restart"],
    "scope": {"ambient_F": {"claimed": [-30, 100], "demonstrated": "void"}},
    "note": "claimed range: a rule with no temperature exemption (Minneapolis 5 min per 60, ATRI 2024) across an Upper Midwest year, PROPOSED; DOE's fuel figures carry no temperature, so demonstrated is VOID"},
 "N_idle_rate": {"says": "a class 8 truck burns 0.6-1.5 gal/h at idle", "tag": "OBSERVED", "source": DOE, "demonstrated": "yes", "requires": []},
 "N_cab_safe_engine_off": {"says": "the cab stays in a sleep-safe range with the engine off", "tag": "PROPOSED",
    "basis": "needed for the driver to rest through the off-duty period", "requires": ["N_alt_equipment"],
    "scope": {"ambient_F": {"claimed": [-30, 100], "demonstrated": "void"}}},
 "N_alt_equipment": {"says": "heaters, APUs and storage cooling exist with published fuel rates", "tag": "OBSERVED", "source": DOE,
    "demonstrated": "yes", "requires": []},
 "N_restart": {"says": "the engine restarts after a 10-hour engine-off rest", "tag": "PROPOSED", "basis": "needed to drive on",
    "requires": ["N_battery"], "scope": {"ambient_F": {"claimed": [-30, 100], "demonstrated": "void"}}},
 "N_battery": {"says": "the battery delivers cranking current at ambient", "tag": "PROPOSED",
    "basis": "CRREL Cold Regions Technical Digest 91-4 (1991): available current ~50% at -10 C (14 F), just over 10% near -35 C, practically zero at -40 C; it recommends 60-100% more CCA for cold regions. Demonstrated lower edge set at 14 F where half the current remains (PROPOSED reading of that source). Upper edge 120 F, the top of this case's hottest scenario: heat is not a cranking-current limit in that source (heat shortens battery life, which sits in battery_cycling), PROPOSED",
    "source": "https://apps.dtic.mil/sti/pdfs/ADA239115.pdf", "requires": [],
    "scope": {"ambient_F": {"claimed": [-30, 100], "demonstrated": [14, 120]}}},
 "T2_rest_cuts_nox": {"says": "an engine-off rest hour under the rule cuts NOx", "tag": "PROPOSED", "basis": "the rule's stated purpose",
    "requires": ["N_idle_nox", "N_restart_no_nox_penalty"], "demonstrated": "void"},
 "N_idle_nox": {"says": "idle emits NOx at a measured hourly rate", "tag": "PROPOSED", "basis": "rate not read this pass", "demonstrated": "void", "requires": []},
 "N_restart_no_nox_penalty": {"says": "a restart after the rest adds no NOx above the warm rate (the claim counts none)", "tag": "PROPOSED",
    "basis": "implicit in counting idle NOx as removed with nothing added", "demonstrated": "void", "requires": [],
    "contradicted": {"tag": "DERIVED", "calc": "restart after an engine-off rest starts with cold exhaust (below 200 C) -> SCR limited -> NOx above the warm rate: any excess > 0 contradicts 'no penalty'; the g per start stays VOID (restart_nox_excess). DERIVED from the two OBSERVED sources below, not a paired restart measurement (GPT WO-FIXCLAIM1 S4)", "source": "CARB diesel technology report: SCR limited by urea decomposition below 200 C exhaust; low exhaust temperatures occur in cold start and extended idling (https://ww2.arb.ca.gov/sites/default/files/classic/msprog/tech/techreport/diesel_tech_report.pdf); Dixit et al. 2017 Atmos. Environ. 166:276-285: SCR trucks 71-92% of time at or below 250 C on a near-dock cycle, one truck 1.8 vs 0.77 g/bhp-hr NOx (all data vs above 250 C)"}},
 "T3_annual_saving_per_truck": {"says": "a truck saves about 1,500 gal a year when idling is ruled out", "tag": "PROPOSED",
    "basis": "DOE: 1,800 idle h/yr using about 1,500 gal", "requires": ["T1_rest_saves_idle_fuel", "N_rules_reach_every_idle_hour"], "demonstrated": "void"},
 "N_rules_reach_every_idle_hour": {"says": "some rule reaches every one of the truck's idle hours", "tag": "PROPOSED",
    "basis": "needed for all 1,800 h to be displaced", "demonstrated": "void", "requires": [],
    "contradicted": {"tag": "OBSERVED", "source": ATRI + ": no statewide limit in MN or WI (city rules only); temperature exemptions NY <25 F (after 2 h stopped), CT <20 F, IL Chicago-area <32 F or >80 F, DE and NH below -10 F, ME and RI below 0 F, Madison WI <20 F or >90 F"}},
}

case = {
 "id": "FC-ANTIIDLE-1", "version": "v0.1 PROPOSED, 2026-12-19",
 "fix": "anti-idling rule for class 8 sleeper trucks (engine off during rest)",
 "functional_unit": "E_hr and NOx_hr: one engine-off rest hour of a class 8 sleeper cab; E_yr: one truck-year",
 "note": "inputs to test, not conclusions. Every value tagged; VOIDs named. Owner's worked case, main channel 2026-12-18.",
 "measurands": {
   "E_hr": {"unit": "MJ h^-1", "kind": "energy", "fu": "rest-hour"},
   "NOx_hr": {"unit": "g h^-1", "kind": "emission", "fu": "rest-hour"},
   "E_yr": {"unit": "MJ yr^-1", "kind": "energy", "fu": "truck-year"}},
 "constants": constants,
 "claims": [
   {"id": "C1_fuel_per_rest_hour", "measurand": E, "calc": "idle_rate_headline * lhv * mj_per_btu",
    "text": "an engine-off rest hour saves the idle fuel (0.8 gal/h headline)", "terminal": "T1_rest_saves_idle_fuel",
    "set_by": "DOE VTO / Argonne idling fact sheet", "set_at": "2015-08"},
   {"id": "C2_nox_per_rest_hour", "measurand": N, "calc": "idle_nox", "text": "an engine-off rest hour cuts exhaust NOx",
    "terminal": "T2_rest_cuts_nox", "set_by": "state and city idling rules (ATRI 2024 list)", "set_at": "2024-09"},
   {"id": "C3_fuel_per_truck_year", "measurand": Y, "calc": "annual_gal_claim * lhv * mj_per_btu",
    "text": "about 1,500 gal of diesel saved per truck per year", "terminal": "T3_annual_saving_per_truck",
    "set_by": "DOE VTO / Argonne idling fact sheet", "set_at": "2015-08"}],
 "lines": lines,
 "nodes": nodes,
 "scenarios": {
   "cold_minus20F_no_exemption": {"constants": {"alt_rate": {"calc": "heater_rate", "tag": "DERIVED", "unit": "gal h^-1"}},
      "nodes": {"T1_rest_saves_idle_fuel": {"scope": {"ambient_F": {"claimed": [-20, -20]}}},
                "N_cab_safe_engine_off": {"scope": {"ambient_F": {"claimed": [-20, -20]}}},
                "N_restart": {"scope": {"ambient_F": {"claimed": [-20, -20]}}},
                "N_battery": {"scope": {"ambient_F": {"claimed": [-20, -20]}}}}},
   "hot_105F_no_exemption": {"constants": {"alt_rate": {"calc": "apu_rate", "tag": "DERIVED", "unit": "gal h^-1"}},
      "nodes": {"T1_rest_saves_idle_fuel": {"scope": {"ambient_F": {"claimed": [105, 105]}}},
                "N_cab_safe_engine_off": {"scope": {"ambient_F": {"claimed": [105, 105]}}},
                "N_restart": {"scope": {"ambient_F": {"claimed": [105, 105]}}},
                "N_battery": {"scope": {"ambient_F": {"claimed": [105, 105]}}}}}},
}
json.dump(case, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "anti_idling_rule.json"), "w", encoding="utf-8"), indent=1)
