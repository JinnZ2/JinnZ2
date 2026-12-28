"""Builds cases/dpf_def_mandate.json (fix_claim_audit worked case). Run: python3 build_dpf_def_case.py
Kept beside the JSON so every value, tag and source can be read and changed in one place.
written by: Claude (claude-opus-5-5) · fix-claim audit worked case · 2026-12-19 · co-authored, CC0"""
import os
import json
HELPER = "page read 2026-12-19 by a research helper of this session; values copied from that read"
def o(v=None, unit="1", src="", lo=None, hi=None, **kw):
    d = {"unit": unit, "tag": "OBSERVED", "source": src, "checked": True, "read_note": HELPER}
    if lo is None: d["value"] = v
    else: d["lo"], d["hi"] = lo, hi
    d.update(kw); return d
def der(calc, unit, **kw):
    d = {"calc": calc, "unit": unit, "tag": "DERIVED"}; d.update(kw); return d
def void(unit, what, look):
    return {"unit": unit, "tag": "VOID", "what": what, "where_to_look": look}
def line(id, m, stage, flow, effect, calc, tag="DERIVED", at="", claimant=False, legs=None, what=""):
    d = {"id": id, "measurand": m, "stage": stage, "flow": flow, "effect": effect, "calc": calc, "tag": tag,
         "what": what, "at": at, "claimant_counts": claimant}
    if legs: d["legs"] = legs
    return d

CFR = "40 CFR 86.007-11 (Cornell LII) and EPA final rule 66 FR 5002 (18 Jan 2001)"
USGS = "USGS Mineral Commodity Summaries 2026, platinum-group metals: 2025 mine output Pt SA 120,000 kg of 170,000 world (~71%), Russia 20,000; Pd Russia 84,000 of 190,000 (~44%), SA 70,000; US 1,800 kg Pt, 6,200 kg Pd, one company in Montana (https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-platinum-group.pdf)"
constants = {
 "work_per_FU": {"value": 1000, "unit": "bhphr FU^-1", "tag": "OBSERVED", "checked": True, "source": "functional unit definition of this case (1,000 bhp-hr of engine work, the unit the standards are written in); a definition, not a measurement"},
 "hp_hr_MJ": {"value": 2.684519, "unit": "MJ bhphr^-1", "tag": "OBSERVED", "source": "1 hp = 745.69987 W (definition) x 3600 s", "checked": True},
 "pm_std": o(0.01, "g bhphr^-1", CFR),
 "pm_cut_share": o(0.90, "1", CFR + ": PM and NOx cut 'by 90 percent and 95 percent below current standard levels'"),
 "pm_prior": der("pm_std / (1 - pm_cut_share)", "g bhphr^-1", note="prior standard implied by the rule's own 90%"),
 "nox_std": o(0.20, "g bhphr^-1", CFR),
 "nox_cut_share": o(0.95, "1", CFR),
 "nox_prior": der("nox_std / (1 - nox_cut_share)", "g bhphr^-1", note="prior level implied by the rule's own 95%"),
 "bte": o(unit="1", lo=0.411, hi=0.451, src="ICCT 2014 SuperTruck white paper, Table 1: 2009 baseline trucks average PEAK BTE 43.1% (+/-2.0). Peak, not cycle average: cycle fuel per bhp-hr is higher, so every fuel-scaled line here is a floor"),
 "fuel_MJ": der("work_per_FU * hp_hr_MJ / bte", "MJ FU^-1"),
 "lhv": o(128488, "Btu gal^-1", "AFDC Fuel Properties Comparison, low sulfur diesel, LHV"),
 "mj_per_btu": {"value": 0.00105505585, "unit": "MJ Btu^-1", "tag": "OBSERVED", "source": "International Table Btu (definition)", "checked": True},
 "fuel_gal": der("fuel_MJ / (lhv * mj_per_btu)", "gal FU^-1"),
 "refinery_eff": o(unit="1", lo=0.85, hi=0.899, src="Argonne/GM 2001 Table 8; Palou-Rivera & Wang 2010; refinery step only"),
 "def_share": o(unit="1", lo=0.02, hi=0.05, src="Maryland Dept of Environment SCR fact sheet ('about 2% of the diesel fuel'); ICCT 2014 SuperTruck ('about 2 to 5%')"),
 "L_per_gal": {"value": 3.785411784, "unit": "L gal^-1", "tag": "OBSERVED", "source": "US gallon (definition)", "checked": True},
 "def_density": {"value": 1.09, "unit": "kg L^-1", "tag": "PROPOSED", "checked": False, "basis": "32.5% urea solution density ~1.09 kg/L (ISO 22241 value; not read this pass)"},
 "urea_share": o(0.325, "1", "Maryland Dept of Environment SCR fact sheet: 32.5% high purity urea, 67.5% deionized water"),
 "nh3_per_urea": der("2 * 17.031 / 60.056", "1", note="stoichiometry 2 NH3 + CO2 -> CO(NH2)2 + H2O, molar masses 17.031 and 60.056"),
 "nh3_energy": {"unit": "MJ kg^-1", "lo": 28.0, "hi": 36.6, "tag": "PROPOSED", "basis": "low edge: IPCC AR4 WG3 7.4.3.2 best plants 28.0-29.3 GJ/t NH3; high edge: IFA 2009, 2008 AVERAGE of 93 plants 36.6 GJ/t, used as the edge though plants above the average exist, so the DEF line's high end can be low (GPT WO-FIXCLAIM1 S2: a mean, not an upper bound)", "source": "IPCC AR4 WG3 7.4.3.2; IFA 2009 energy efficiency report", "checked": True},
 "urea_synth": o(unit="MJ kg^-1", lo=2.75, hi=3.78, src="Lako, ECN-E-09-011 (2009): urea step 3.05 GJ/t Dutch plants, 2.75 modern; Table 3.10 gives 3.78 (source conflicts with itself; range kept)"),
 "def_freight": void("MJ FU^-1", "DEF and urea moved plant -> blender -> truck stop (jugs, totes, bulk)", "DEF distributor logistics; GREET urea pathway"),
 "def_containers": void("MJ FU^-1", "plastic jugs/totes and deionized water for DEF", "packaging LCA; blender records"),
 "regen_gal": o(1.8, "gal regen^-1", "Truckinginfo/HDT 2011 (TMC Type IV test article), Detroit: 1.8 gal per regeneration (trade article, not peer reviewed)"),
 "regen_interval": o(unit="mi regen^-1", lo=2500, hi=8000, src="same article: newer Detroit engines ~8,000 mi between regens in summer, ~2,500 in winter"),
 "mpg": o(unit="mi gal^-1", lo=5.5, hi=6.5, src="Truckinginfo aftertreatment-maintenance article, Cummins X15 interval table fuel-economy bands 5.5-6.5 mpg (used as an operating band)"),
 "backpressure_penalty": void("1", "share of fuel lost to DPF/SCR exhaust backpressure", "OEM data; ICCT 2014 notes backpressure must be reduced for efficiency but gives no figure"),
 "scr_tuning_gain": void("1", "share of fuel saved because SCR lets the engine run higher engine-out NOx (efficiency tuning)", "ICCT 2014 SuperTruck (direction stated, no figure); OEM calibration data"),
 "pgm_per_truck": o(unit="g truck^-1", lo=4.8, hi=17.5, src="ICCT 2016 (Posada, Chambliss, Blumberg) cost white paper: DPF Table 8 3.2 g Pt + 1.6 g Pd = 4.8; plus DOC Table 7 ~8.5 g Pt + 4.2 g Pd = 17.5 (was 18.0, a rounded edge; GPT WO-FIXCLAIM1 S2); text and tables conflict; a cost-model assumption, not a measured inventory"),
 "pgm_energy": o(unit="MJ g^-1", lo=425.5, hi=494.6, src="IPA LCA 3 fact sheet (2022 production, mass + economic allocation): Pd 425,546 MJ/kg, Pt 494,563 MJ/kg (Rh 508,222)"),
 "catalyst_share": void("truck FU^-1", "share of one truck's catalyst set used up per 1,000 bhp-hr (= 1,000 / aftertreatment life in bhp-hr)", "OEM useful life and warranty; replacement records"),
 "pgm_recovery": void("1", "share of PGM recovered from spent catalysts (credit against primary production)", "IPA recycling data; catalyst recycler records"),
 "substrate_energy": void("MJ truck^-1", "DPF/DOC/SCR ceramic substrates (cordierite or SiC), cans, washcoat: manufacture energy per truck set", "substrate maker LCA; not found 2026-12-19"),
 "pgm_freight": void("MJ FU^-1", "PGM concentrate, matte and metal moved mine -> smelter -> refinery -> catalyst coater -> engine plant", "PGM producer annual reports; IPA LCA transport stage"),
 "replacement_service": void("MJ FU^-1", "shop trips and work to swap aftertreatment units, per 1,000 bhp-hr", "fleet replacement records"),
 "ash_clean": void("MJ FU^-1", "DPF ash cleaning (pull, bake, air-knock, reinstall) per 1,000 bhp-hr; interval 250,000-800,000 mi (Cummins X15)", "shop records; cleaning-oven energy"),
 "mine_body_load": void("MJ FU^-1", "body load of PGM mine and smelter crews per 1,000 bhp-hr (deep-level mining, heat)", "MSHA-equivalent records SA/Russia; mine labor hours per kg PGM"),
 "shop_body_load": void("MJ FU^-1", "driver and technician load from regens, DEF handling, ash cleaning", "shop and driver field readings"),
 "pm_per_g_pgm": void("1", "grams of PM emitted per gram of PGM produced (mining, smelting)", "IPA LCA 3 full report; national pollutant inventories SA/Russia"),
 "pm_upstream_def": void("g FU^-1", "PM from ammonia/urea plants and DEF freight per 1,000 bhp-hr", "ammonia plant emission inventories"),
 "pm_inuse_excess": void("g FU^-1", "in-use PM above the certified 0.01 g/bhp-hr (incl. regens, damaged filters)", "in-use PEMS studies; EPA in-use compliance data"),
 "pm_prior_inuse_excess": void("g FU^-1", "in-use PM above the prior 0.1 g/bhp-hr standard on pre-2007 engines", "older in-use PEMS studies"),
 "nox_upstream": void("g FU^-1", "NOx from ammonia/urea plants, smelters and DEF freight per 1,000 bhp-hr", "plant emission inventories"),
 "nox_inuse_excess": void("g bhphr^-1", "in-use NOx above the certified 0.20 g/bhp-hr on this duty", "in-use PEMS by duty cycle (Dixit 2017 for low-load drayage)"),
 "nox_prior_inuse_excess": void("g FU^-1", "in-use NOx above the prior level on pre-2010 engines", "older in-use PEMS studies"),
}

E, P, X, M = "E", "PM", "NOx", "PGM"
FUELMJ = "lhv * mj_per_btu / refinery_eff"
lines = [
 # energy
 line("regen_fuel", E, "use", "energy", "adds", "fuel_gal * regen_gal * mpg / regen_interval * lhv * mj_per_btu", at="the truck (active DPF regeneration)"),
 line("regen_refinery", E, "refining", "energy", "adds", "fuel_gal * regen_gal * mpg / regen_interval * lhv * mj_per_btu * (1 / refinery_eff - 1)",
      at="refineries", what="refinery energy behind the regen fuel"),
 line("backpressure_fuel", E, "use", "energy", "adds", "fuel_MJ * backpressure_penalty / refinery_eff", at="the truck"),
 line("scr_tuning_saving", E, "use", "energy", "removes", "fuel_MJ * scr_tuning_gain / refinery_eff", at="the truck"),
 line("def_ammonia_and_urea", E, "manufacture", "energy", "adds",
      "fuel_gal * def_share * L_per_gal * def_density * urea_share * (nh3_per_urea * nh3_energy + urea_synth)",
      at="ammonia/urea plants (natural gas)"),
 line("def_containers_water", E, "manufacture", "material", "adds", "def_containers", at="DEF blenders"),
 line("def_freight", E, "transport", "energy", "adds", "def_freight", at="highways and rail", legs=["semi", "rail"]),
 line("pgm_mined_refined", E, "extraction", "material", "adds", "pgm_per_truck * catalyst_share * pgm_energy",
      at="Bushveld (South Africa), Norilsk (Russia), Great Dyke (Zimbabwe), Stillwater MT; " + "see PGM ledger"),
 line("pgm_recycled_credit", E, "extraction", "material", "removes", "pgm_per_truck * catalyst_share * pgm_energy * pgm_recovery", at="catalyst recyclers"),
 line("pgm_freight", E, "transport", "energy", "adds", "pgm_freight", at="global", legs=["ship", "rail", "semi"]),
 line("substrates_made", E, "manufacture", "material", "adds", "substrate_energy * catalyst_share", at="ceramic substrate plants"),
 line("catalyst_replacement_service", E, "replacement", "energy", "adds", "replacement_service",
      at="engine shop", what="shop trips and work to swap DPF/DOC/SCR units (the metal and ceramic themselves ride on catalyst_share above)"),
 line("dpf_ash_cleaning", E, "maintenance", "energy", "adds", "ash_clean", at="shop cleaning ovens"),
 line("mine_crew_body_load", E, "body", "body_load", "adds", "mine_body_load", at="PGM mine and smelter crews"),
 line("shop_driver_body_load", E, "body", "body_load", "adds", "shop_body_load", at="drivers and technicians"),
 # PM
 line("tailpipe_pm_cut", P, "use", "emission", "removes", "(pm_prior - pm_std) * work_per_FU", at="roadside air", claimant=True),
 line("prior_inuse_pm_above_std", P, "use", "emission", "removes", "pm_prior_inuse_excess", at="roadside air"),
 line("inuse_pm_above_cert", P, "use", "emission", "adds", "pm_inuse_excess", at="roadside air"),
 line("pgm_smelter_pm", P, "extraction", "emission", "adds", "pgm_per_truck * catalyst_share * pm_per_g_pgm", at="Bushveld, Norilsk, Great Dyke, Stillwater"),
 line("def_plant_pm", P, "manufacture", "emission", "adds", "pm_upstream_def", at="ammonia/urea plants"),
 # NOx
 line("tailpipe_nox_cut", X, "use", "emission", "removes", "(nox_prior - nox_std) * work_per_FU", at="roadside air", claimant=True),
 line("prior_inuse_nox_above_std", X, "use", "emission", "removes", "nox_prior_inuse_excess", at="roadside air"),
 line("inuse_nox_above_cert", X, "use", "emission", "adds", "nox_inuse_excess * work_per_FU", at="roadside air on low-temperature duty"),
 line("upstream_nox", X, "manufacture", "emission", "adds", "nox_upstream", at="ammonia/urea plants, smelters, freight"),
 # PGM material (no claim; counted so it does not move unseen)
 line("pgm_in_catalysts", M, "extraction", "material", "adds", "pgm_per_truck * catalyst_share", at=USGS),
]

nodes = {
 "T_pm": {"says": "the mandate cuts truck PM 90% per bhp-hr in use", "tag": "PROPOSED", "basis": "rule's stated purpose",
          "requires": ["N_dpf_traps", "N_regen_works", "N_ulsd", "N_pgm_supply"],
          "scope": {"ambient_F": {"claimed": [-30, 110], "demonstrated": "void"}},
          "note": "certification is run in a test cell; in-use compliance data by ambient would fill demonstrated (40 CFR 1065 test-cell range and 86 Subpart T in-use data not read this pass)"},
 "N_dpf_traps": {"says": "a DPF meets 0.01 g/bhp-hr PM on the certification test", "tag": "OBSERVED", "source": CFR + " (engines certified since 2007)", "demonstrated": "yes", "requires": []},
 "N_regen_works": {"says": "the filter regenerates in service", "tag": "OBSERVED", "source": "Truckinginfo 2011: regens every ~500 mi (2007 engines), 2,500-8,000 mi (newer Detroit)", "demonstrated": "yes", "requires": []},
 "N_ulsd": {"says": "ultra-low-sulfur diesel is supplied (97% sulfur cut)", "tag": "OBSERVED", "source": CFR, "demonstrated": "yes", "requires": []},
 "N_pgm_supply": {"says": "Pt and Pd supply meets catalyst demand", "tag": "OBSERVED", "source": USGS + "; Pd can replace about 25% (up to 50%) of Pt in diesel converters", "demonstrated": "yes", "requires": [],
          "note": "supply has held since 2007; concentration (Pt ~71% South Africa, Pd ~44% Russia) is carried in the PGM ledger, not as a gap"},
 "T_nox": {"says": "SCR cuts truck NOx 95% per bhp-hr across in-use operation", "tag": "PROPOSED", "basis": "rule's stated purpose",
           "requires": ["N_scr_window", "N_def_supply"],
           "scope": {"exhaust_C": {"claimed": [20, 600], "demonstrated": [200, 600]}},
           "note": "claimed: operation from cold start (exhaust near ambient, PROPOSED 20 C) to full load; demonstrated: urea decomposition limit 200 C (CARB) up to the widest catalyst window top 600 C (Fe-zeolite, CARB) - DERIVED; Dixit 2017: 71-92% of near-dock time at or below 250 C"},
 "N_scr_window": {"says": "SCR catalysts convert NOx inside their temperature windows", "tag": "OBSERVED",
           "source": "CARB diesel technology report: Cu-zeolite 150-450 C, Fe-zeolite 350-600 C, vanadia 300-450 C; urea decomposition limits SCR below 200 C", "demonstrated": "yes", "requires": []},
 "N_def_supply": {"says": "DEF is on hand and liquid at the truck", "tag": "PROPOSED", "basis": "needed for SCR to dose",
           "scope": {"ambient_F": {"claimed": [-30, 110], "demonstrated": "void"}}, "requires": [],
           "note": "DEF freeze point and tank heating not read this pass"},
}

case = {
 "id": "FC-DPFDEF-1", "version": "v0.1 PROPOSED, 2026-12-19",
 "fix": "DPF + SCR/DEF mandate for heavy trucks (EPA 2007 PM, 2010 NOx standards)",
 "functional_unit": "1,000 bhp-hr of engine work, class 8 diesel truck",
 "note": "inputs to test, not conclusions. Fuel-scaled lines use PEAK BTE, so they are floors. Owner's worked case, main channel 2026-12-18.",
 "measurands": {
   "E": {"unit": "MJ FU^-1", "kind": "energy", "fu": "1000bhphr"},
   "PM": {"unit": "g FU^-1", "kind": "emission", "fu": "1000bhphr"},
   "NOx": {"unit": "g FU^-1", "kind": "emission", "fu": "1000bhphr"},
   "PGM": {"unit": "g FU^-1", "kind": "material", "fu": "1000bhphr"}},
 "constants": constants,
 "claims": [
   {"id": "C1_pm_cut", "measurand": P, "calc": "(pm_prior - pm_std) * work_per_FU", "text": "PM cut 90% (0.1 -> 0.01 g/bhp-hr)", "terminal": "T_pm",
    "set_by": "US EPA, final rule 66 FR 5002", "set_at": "2001-01-18"},
   {"id": "C2_nox_cut", "measurand": X, "calc": "(nox_prior - nox_std) * work_per_FU", "text": "NOx cut 95% (to 0.20 g/bhp-hr)", "terminal": "T_nox",
    "set_by": "US EPA, final rule 66 FR 5002", "set_at": "2001-01-18"}],
 "lines": lines,
 "nodes": nodes,
 "scenarios": {
   "era_2007_regen_every_500mi": {"constants": {"regen_interval": o(500, "mi regen^-1", "Truckinginfo 2011: 2007 engines regenerated about every 500 miles")}},
   "low_exhaust_temp_duty": {"constants": {"nox_inuse_excess": {"value": 1.6, "unit": "g bhphr^-1", "tag": "OBSERVED", "checked": True, "read_note": HELPER,
        "source": "Dixit et al. 2017 Atmos. Environ. 166:276-285: one SCR truck 1.8 g/bhp-hr NOx on all near-dock data, minus the 0.20 certified level (volume: thin, one truck)"}}},
 },
}
SERVES = {"regen_fuel": ["C1_pm_cut"], "regen_refinery": ["C1_pm_cut"], "dpf_ash_cleaning": ["C1_pm_cut"],
  "scr_tuning_saving": ["C2_nox_cut"], "def_ammonia_and_urea": ["C2_nox_cut"], "def_containers_water": ["C2_nox_cut"],
  "def_freight": ["C2_nox_cut"]}
for ln in case["lines"]:
    if ln["measurand"] == "E":
        ln["serves"] = SERVES.get(ln["id"], ["C1_pm_cut", "C2_nox_cut"])
json.dump(case, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "dpf_def_mandate.json"), "w", encoding="utf-8"), indent=1)
