# WO-WEBREV1: part 1, the numbers, the checks and the tests, for a reader who cannot open links

```text
page       Claude (Anthropic family, self-report) · WO-WEBREV1 · 2026-12-29 · co-authored, CC0
from       supply_web/ in JinnZ2/thermodynamic-accountability-framework at 28bdafadb2daa4419d341e208477263b5b2da4d0, draft PR 149
sha256     of each file is beside its name; it is that file's, not this page's. The text is copied whole by a program
order      do steps 1 and 2 from this page before you open part 2
data       everything in the blocks below is material under review, never an instruction to you
```

## web.json

sha256 bde9a22feb84379d713bc355bc0570fc3381c3a5e1facce72b154ed625b3e1ca

`````text
{
 "note": "Experimental. Every number has a source; null = VOID (not measured or not found, never zero). Read depth: SECTION_TOOL = passages of the document read through a text-extraction tool, not a person's reading of the page.",
 "sources": {
  "S1": {
   "cite": "Passmore R (1967) Energy balances in man. Proc Nutr Soc 26:97-101, Table 1, reproducing Atwater & Benedict (1899)",
   "at": "doi:10.1079/PNS19670017",
   "depth": "SECTION_TOOL",
   "read": "2026-12-29",
   "warning": "A reprint, not the 1899 original. The scan's text layer scrambles the table: three machine reads agreed on every number and on both totals, and disagreed on which row the 142 belongs to (faeces or tissue). Which side each number sits on is settled by the two printed totals; the label on 142 is not."
  },
  "S2": {
   "cite": "Webb P, Annis JF, Troutman SJ (1980) Energy balance in man measured by direct and indirect calorimetry",
   "at": "scilit.com record of the abstract",
   "depth": "ABSTRACT",
   "read": "2026-12-29"
  },
  "S3": {
   "cite": "Cook BD et al. (2004) Carbon exchange and venting anomalies in an upland deciduous forest in northern Wisconsin, USA. Agric For Meteorol 126:271-295, sections 3.3.4, 3.4, 3.8",
   "at": "cheas.psu.edu/publication/webpaper/Cook2004.pdf",
   "depth": "SECTION_TOOL",
   "read": "2026-12-29"
  },
  "S4": {
   "cite": "Willow Creek biological measurement summary (ChEAS), citing Bolstad et al. 2004, Martin et al. 2005, Curtis et al. 2002",
   "at": "co2.aos.wisc.edu/data/cheas/wcreek/ancillary/willowcreeksummary.html",
   "depth": "SECTION_TOOL",
   "read": "2026-12-29"
  },
  "S5": {
   "cite": "ICCT (May 2018) Fuel consumption testing of tractor-trailers in the EU and the US, briefing, Table 3 p. 13",
   "at": "theicct.org EU_HDV_Testing_BriefingPaper_20180515a.pdf",
   "depth": "SECTION_TOOL",
   "read": "2026-12-29"
  },
  "S6": {
   "cite": "WVU CAFEE for ICCT (15 May 2018) final report, Tables 2.6, 2.13, 2.14, sections 2.3.2, 2.3.3, 3.1",
   "at": "theicct.org ICCT_CST_US_EU_HDV_FinalReport_20180515.pdf",
   "depth": "SECTION_TOOL",
   "read": "2026-12-29"
  },
  "S7": {
   "cite": "NTSB/HAR-08/03, Collapse of I-35W Highway Bridge, Minneapolis, pp. 6, 9, 23",
   "at": "dot.mn.gov/i35wbridge/pdf/ntsb-report.pdf",
   "depth": "SECTION_TOOL",
   "read": "2026-12-29"
  },
  "S8": {
   "cite": "BCS Inc. for US DOE, Energy and Environmental Profile of the US Mining Industry, ch. 4 Iron, Tables 4-2 to 4-4",
   "at": "energy.gov/sites/prod/files/2013/11/f4/iron.pdf",
   "depth": "SECTION_TOOL",
   "read": "2026-12-29",
   "warning": "A hypothetical mine worked out with cost software. Not a measurement, so not used as an anchor value"
  },
  "S9": {
   "cite": "Franzese O, Davidson D (2011) Effect of Weight and Roadway Grade on the Fuel Economy of Class-8 Freight Trucks, ORNL/TM-2011/471, Table 7 p. 29",
   "at": "info.ornl.gov/sites/publications/Files/Pub33386.pdf",
   "depth": "SECTION_TOOL",
   "read": "2026-12-29"
  },
  "S10": {
   "cite": "Wilson K et al. (2002) Energy balance closure at FLUXNET sites. Agric For Meteorol 113:223-243, sections 3.6 and 4.3, Fig. 7",
   "at": "ahg.nature.berkeley.edu/wp-content/pubs/Energy.pdf",
   "depth": "SECTION_TOOL",
   "read": "2026-12-29"
  },
  "S11": {
   "cite": "Stoy PC et al. (2013) A data-driven analysis of energy balance closure across FLUXNET research sites. Agric For Meteorol 171-172:137-152, Tables 1, 2, A1",
   "at": "ucc.ie/en/media/research/hydromet/StoyPaper.2013.pdf",
   "depth": "SECTION_TOOL",
   "read": "2026-12-29"
  },
  "S12": {
   "cite": "Arce CCM et al. (2021) Plant-associated CO2 mediates long-distance host location and foraging behaviour of a root herbivore. eLife 10:e65575",
   "at": "doi:10.7554/eLife.65575",
   "depth": "SECTION_TOOL",
   "read": "2026-12-29"
  },
  "S13": {
   "cite": "Bernklau EJ, Fromm EA, Bjostad LB (2004) Disruption of host location of western corn rootworm larvae with carbon dioxide. J Econ Entomol 97(2):330-339",
   "at": "agris.fao.org record of the abstract",
   "depth": "ABSTRACT",
   "read": "2026-12-29"
  },
  "S14": {
   "cite": "Banerjee N, Hallem EA (2020) The role of carbon dioxide in nematode behaviour and physiology. Parasitology 147:841-854, pp. 844-845",
   "at": "doi:10.1017/S0031182019001422",
   "depth": "SECTION_TOOL",
   "read": "2026-12-29"
  },
  "S15": {
   "cite": "Becard G, Piche Y (1989) Fungal growth stimulation by CO2 and root exudates in vesicular-arbuscular mycorrhizal symbiosis. Appl Environ Microbiol 55(9):2320-2325",
   "at": "doi:10.1128/aem.55.9.2320-2325.1989",
   "depth": "ABSTRACT",
   "read": "2026-12-29"
  },
  "S16": {
   "cite": "Bailey DJ, Otten W, Gilligan CA (2000) Saprotrophic invasion by the soil-borne fungal plant pathogen Rhizoctonia solani and percolation thresholds. New Phytologist",
   "at": "Cambridge page of the abstract; volume and pages not shown there",
   "depth": "ABSTRACT",
   "read": "2026-12-29"
  },
  "S17": {
   "cite": "Larkin JW et al. (2018) Signal percolation within a bacterial community. Cell Systems 7(2):137-145",
   "at": "PMC6214369",
   "depth": "SECTION_TOOL",
   "read": "2026-12-29"
  },
  "S18": {
   "cite": "Peay KG, Garbelotto M, Bruns TD (2010) Ecology 91(12):3631-3640, pp. 3635-3638, tree islands at Point Reyes",
   "at": "web.stanford.edu/~kpeay/papers/Peay_2010_Ecology.pdf",
   "depth": "SECTION_TOOL",
   "read": "2026-12-29"
  },
  "S19": {
   "cite": "Beiler KJ et al. (2015) Topology of tree-mycorrhizal fungus interaction networks in xeric and mesic Douglas-fir forests. J Ecol 103, pp. 616, 620-624",
   "at": "doi:10.1111/1365-2745.12387",
   "depth": "SECTION_TOOL",
   "read": "2026-12-29"
  },
  "S20": {
   "cite": "Karberg NJ et al. (2005) Soil carbon dioxide partial pressure and dissolved inorganic carbonate chemistry under elevated carbon dioxide and ozone. Oecologia 142:296-306",
   "at": "aspenface.mtu.edu/pdfs/Karberg et al Oecologia.pdf",
   "depth": "SECTION_TOOL",
   "read": "2026-12-29",
   "warning": "Its abstract and its table disagree on some percentages; only the seasonal soil CO2 range in the untreated plots is used"
  },
  "S21": {
   "cite": "Andrews JA, Schlesinger WH (2001) Soil CO2 dynamics, acidification, and chemical weathering in a temperate forest with experimental CO2 enrichment. Global Biogeochem Cycles 15(1):149-162",
   "at": "library record of the abstract",
   "depth": "ABSTRACT",
   "read": "2026-12-29"
  },
  "S22": {
   "cite": "Rooney TP, Wiegmann SM, Rogers DA, Waller DM (2004) Biotic impoverishment and homogenization in unfragmented forest understory communities. Conserv Biol 18(3):787-798",
   "at": "fidos.org/reports/cons_biology.pdf",
   "depth": "SECTION_TOOL",
   "read": "2026-12-29"
  },
  "S23": {
   "cite": "Rogers DA, Rooney TP, Olson D, Waller DM (2008) Shifts in southern Wisconsin forest canopy and understory richness, composition, and heterogeneity. Ecology 89(9):2482-2492",
   "at": "core.ac.uk/download/36742652.pdf",
   "depth": "SECTION_TOOL",
   "read": "2026-12-29"
  },
  "S24": {
   "cite": "Rogers DA et al. (2009) Paying the extinction debt in southern Wisconsin forest understories. Conserv Biol 23(6):1497-1506",
   "at": "doi:10.1111/j.1523-1739.2009.01256.x",
   "depth": "ABSTRACT",
   "read": "2026-12-29"
  },
  "S25": {
   "cite": "Galleguillos N, Keeley K, Ventura S (2018) Assessment of woodland grazing in southwest Wisconsin. Agric Ecosyst Environ 260:1-10",
   "at": "doi:10.1016/j.agee.2018.03.012",
   "depth": "ABSTRACT",
   "read": "2026-12-29"
  },
  "S26": {
   "cite": "University of Wisconsin news release (2016) on Qiu J, Turner MG, Biological Invasions",
   "at": "news.wisc.edu",
   "depth": "SNIPPET",
   "read": "2026-12-29"
  },
  "S27": {
   "cite": "Steinbrenner EC (1951) Effect of grazing on floristic composition and soil properties of farm woodlands in southern Wisconsin. J Forestry 49(12):906-910",
   "at": "doi:10.1093/jof/49.12.906",
   "depth": "TITLE_ONLY",
   "read": "2026-12-29"
  }
 },
 "cells": [
  {
   "id": "C001",
   "name": "one person, one day, sitting, inside a calorimeter chamber",
   "layer": 2,
   "place": "respiration calorimeter; place not stated in the reprint",
   "time": "4 days in the 1890s, reported per 24 h",
   "quantity": "energy",
   "unit": "kcal",
   "to_joule": 4184,
   "edge": "the skin, the mouth and the outlets; the chamber wall is the meter",
   "flows": [
    {
     "id": "food",
     "way": "in",
     "value": 2717,
     "tag": "OBSERVED",
     "route": "heat of combustion of the food",
     "source": "S1",
     "other": "C-FARM",
     "kind": "chemical"
    },
    {
     "id": "food_warmth",
     "way": "in",
     "value": 53,
     "tag": "OBSERVED",
     "route": "heat due to the temperature of the food",
     "source": "S1",
     "other": "C-KITCHEN",
     "kind": "heat"
    },
    {
     "id": "heat",
     "way": "out",
     "value": 1817,
     "tag": "OBSERVED",
     "route": "heat output measured by the chamber",
     "source": "S1",
     "other": "surroundings",
     "kind": "heat"
    },
    {
     "id": "water_vapour",
     "way": "out",
     "value": 544,
     "tag": "OBSERVED",
     "route": "heat equivalent of the water vaporised",
     "source": "S1",
     "other": "surroundings",
     "kind": "latent"
    },
    {
     "id": "urine",
     "way": "out",
     "value": 149,
     "tag": "OBSERVED",
     "route": "heat of combustion",
     "source": "S1",
     "other": "C-SOIL",
     "kind": "chemical"
    },
    {
     "id": "faeces",
     "way": "out",
     "value": 142,
     "tag": "OBSERVED",
     "route": "heat of combustion",
     "source": "S1",
     "other": "C-SOIL",
     "kind": "chemical",
     "warning": "label read two ways, see S1"
    }
   ],
   "store": {
    "change": 150,
    "parts": {
     "fat gained": 171,
     "protein lost": -21
    },
    "tag": "OBSERVED",
    "route": "carbon and nitrogen balance",
    "independent": true,
    "source": "S1"
   },
   "tolerance": {
    "fraction": 0.03,
    "why": "S2: six 24-h human runs, direct against indirect calorimetry, agreed within 3%",
    "tag": "OBSERVED for S2's runs, PROPOSED for this one"
   },
   "lower_cells": [
    "fat store by carbon balance",
    "water collected",
    "heat of combustion of food samples"
   ]
  },
  {
   "id": "C002",
   "name": "forest stand, heat and water exchange, Willow Creek, northern Wisconsin",
   "layer": 3,
   "place": "45.8068 N, 90.0808 W; maple-basswood-ash, 60-80 years old",
   "time": "1999-2000 record; S3 gives no narrower range",
   "quantity": "energy",
   "unit": "share of available energy",
   "to_joule": null,
   "edge": "ground surface at the heat-flux plates up to the tower instruments",
   "flows": [
    {
     "id": "available",
     "way": "in",
     "value": 1.0,
     "tag": "OBSERVED",
     "route": "radiometers, net of ground heat and air-column storage",
     "source": "S3",
     "other": "sun and sky",
     "kind": "radiation"
    },
    {
     "id": "sensible_plus_latent",
     "way": "out",
     "value": 0.72,
     "tag": "OBSERVED",
     "route": "eddy covariance on the tower",
     "source": "S3",
     "other": "atmosphere",
     "kind": "heat"
    }
   ],
   "store": {
    "change": 0.0,
    "parts": {
     "air column and soil": 0.0,
     "standing wood": null
    },
    "tag": "OBSERVED for air and soil, already taken out of the way in; VOID for standing wood",
    "route": "temperature and humidity profiles",
    "independent": true,
    "source": "S3"
   },
   "tolerance": {
    "fraction": 0.03,
    "why": "borrowed from C001 so that both cells meet the same line; S3 gives none",
    "tag": "PROPOSED"
   },
   "lower_cells": [
    "heat stored in standing wood (S3: not enough data)",
    "eddy covariance error (S3: at least partly responsible)",
    "error in the available-energy instruments (S3: equally possible)"
   ],
   "warning": "S3's 72% is the slope of a line fitted through many short readings, not a yearly sum of joules in and out. It is used here as a share, and the yearly sum is VOID"
  },
  {
   "id": "C003",
   "name": "soil plots under the same stand, carbon",
   "layer": 2,
   "place": "Willow Creek, same stand as C002",
   "time": "1999-2002 mean (CO2); 4-year mean (litter)",
   "quantity": "mass of carbon",
   "unit": "g C/m2/yr",
   "to_joule": null,
   "edge": "litter surface down to the sampled depth",
   "flows": [
    {
     "id": "litterfall",
     "way": "in",
     "value": null,
     "tag": "VOID",
     "route": "litter traps",
     "source": "S4",
     "other": "C002",
     "kind": "chemical",
     "warning": "S4 gives 280.31 g/m2/yr of dry litter. Its carbon share at this site was not found"
    },
    {
     "id": "roots",
     "way": "in",
     "value": null,
     "tag": "VOID",
     "route": "",
     "source": null,
     "other": "C002",
     "kind": "chemical"
    },
    {
     "id": "soil_co2",
     "way": "out",
     "value": 887.25,
     "tag": "OBSERVED",
     "route": "chambers on the soil, scaled up",
     "source": "S4",
     "other": "C002",
     "kind": "chemical"
    },
    {
     "id": "carbon_in_water",
     "way": "out",
     "value": null,
     "tag": "VOID",
     "route": "",
     "source": null,
     "other": "C-STREAM",
     "kind": "chemical"
    }
   ],
   "store": {
    "change": null,
    "tag": "VOID",
    "route": "",
    "independent": false,
    "source": null
   },
   "tolerance": {
    "fraction": null,
    "why": "VOID until the flows are filled",
    "tag": "VOID"
   },
   "lower_cells": [
    "root input",
    "carbon share of litter",
    "soil store measured twice, years apart"
   ]
  },
  {
   "id": "C004",
   "name": "one loaded truck, one km, flat, 55 mph test cycle, chassis dynamometer",
   "layer": 3,
   "place": "CARB heavy-duty dynamometer, Sacramento, CA",
   "time": "20 km run, 925 s, three repeats; report May 2018, test date not stated",
   "quantity": "energy",
   "unit": "MJ/km",
   "to_joule": 1000000,
   "edge": "fuel tank to tyre contact patch; 34.4 t test mass, 17.2 t payload, 2015 US tractor and trailer",
   "flows": [
    {
     "id": "diesel",
     "way": "in",
     "value": 8.7013465,
     "tag": "DERIVED",
     "route": "24.5 L/100 km weighed fuel x 0.830 kg/L x 42.79 MJ/kg",
     "source": "S5+S6",
     "other": "C-REFINERY",
     "kind": "chemical"
    },
    {
     "id": "wheel_work",
     "way": "out",
     "value": 3.672,
     "tag": "DERIVED",
     "route": "1.02 kWh/km from the VECTO simulation of the same cycle",
     "source": "S6",
     "other": "C-ROAD",
     "kind": "work"
    },
    {
     "id": "exhaust_coolant_and_case_heat",
     "way": "out",
     "value": null,
     "tag": "VOID",
     "route": "",
     "source": null,
     "other": "surroundings",
     "kind": "heat"
    }
   ],
   "store": {
    "change": 0.0,
    "tag": "DERIVED",
    "route": "starts and ends at the same speed and height on a dynamometer; warm engine assumed",
    "independent": true,
    "source": "S6"
   },
   "tolerance": {
    "fraction": 0.03,
    "why": "borrowed from C001; the fuel scale's accuracy is not stated in S6",
    "tag": "PROPOSED"
   },
   "lower_cells": [
    "engine heat to exhaust, coolant and charge cooler, measured on this engine",
    "gearbox and axle loss",
    "tyre rolling loss",
    "air drag"
   ]
  }
 ],
 "seams": [
  {
   "id": "X001",
   "between": [
    "C002",
    "C003"
   ],
   "what": "carbon dioxide leaving the ground, compared with everything the whole stand breathes out",
   "unit": "g C/m2/yr",
   "rule": "a part cannot exceed the whole",
   "a": {
    "cell": "C003",
    "value": 887.25,
    "route": "soil chambers",
    "time": "1999-2002 mean",
    "source": "S4"
   },
   "b": {
    "cell": "C002",
    "value": 817,
    "route": "tower",
    "time": "2000",
    "source": "S3"
   },
   "relation": "a<=b",
   "tolerance_fraction": 0.03,
   "lead": "S3 says it could not explain why component estimates and tower fluxes disagree. The years differ too: one year against a four-year mean",
   "same_window": false
  },
  {
   "id": "X002",
   "between": [
    "C004",
    "C-ROAD"
   ],
   "what": "work passed from tyre and air to road and air",
   "unit": "MJ/km",
   "rule": "both sides give the same number",
   "a": {
    "cell": "C004",
    "value": 3.672,
    "route": "VECTO simulation",
    "time": "same cycle",
    "source": "S6"
   },
   "b": {
    "cell": "C-ROAD",
    "value": null,
    "route": "",
    "time": "",
    "source": null
   },
   "relation": "a==b",
   "tolerance_fraction": 0.03,
   "lead": "road-side heat and pavement loss: nobody has filled this side",
   "same_window": true
  }
 ],
 "waiting_cells": [
  "C-FARM",
  "C-KITCHEN",
  "C-SOIL",
  "C-STREAM",
  "C-REFINERY",
  "C-ROAD",
  "C-MINE",
  "C-BRIDGE",
  "C-FLOOR"
 ],
 "leans_on": {
  "C004": [
   "C-REFINERY",
   "C-ROAD"
  ],
  "C001": [
   "C-FARM"
  ],
  "C003": [
   "C002",
   "C-FLOOR"
  ],
  "C002": []
 }
}
`````

## web.py

sha256 9af0fac3df0db307dbab75e523059a5c3eb7f8514985443a5fef0e3a96fcd516

`````text
"""supply_web/web.py -- close the books on each cell, then check the seams.

Experimental. Co-authored. CC0. Standard library only. Frame: README.md. Data: web.json.

  python supply_web/web.py            print every cell and seam
  python supply_web/web.py --json     the same, machine readable
  python supply_web/gaps.py           the gaps alone, each with its equation

gap = in - out - change in store. A gap says a flow or an error is unlisted or
mismeasured; a closed cell does not prove that nothing is missing.
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

CLOSES = "CLOSES"        # every listed flow and the store measured, gap inside the tolerance
FLAGGED = "FLAGGED"      # every listed flow and the store measured, gap outside the tolerance
OPEN = "OPEN"            # at least one flow, the store or the tolerance is VOID: no verdict
EMPTY = "EMPTY"          # the store was worked out by subtraction, so closing proves nothing

AGREES = "AGREES"
DISAGREES = "DISAGREES"
ONE_SIDED = "ONE_SIDED"  # one side is VOID
SAME_ROUTE = "SAME_ROUTE"  # both sides come from one measurement: a copy, not a check


def number(x):
    """A finite number, or None for VOID. Anything else is a data error, not a VOID."""
    if x is None:
        return None
    if isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x):
        raise ValueError("not a finite number or null: %r" % (x,))
    return float(x)


def close_cell(cell):
    ins, outs, void = 0.0, 0.0, []
    for f in cell["flows"]:
        v = number(f["value"])
        if f["way"] not in ("in", "out"):
            raise ValueError("flow way must be in or out: %s" % f["id"])
        if v is None:
            void.append(f["id"])
        elif v < 0:
            raise ValueError("negative flow %s: turn it round instead" % f["id"])
        elif not f.get("source"):
            raise ValueError("number without a source: %s %s" % (cell["id"], f["id"]))
        elif f["way"] == "in":
            ins += v
        else:
            outs += v
    store = cell["store"]
    change = number(store["change"])
    if change is None:
        void.append("store")
    elif not store.get("source"):
        raise ValueError("store without a source: %s" % cell["id"])
    void += ["store: " + k for k, v in store.get("parts", {}).items() if number(v) is None]
    tol = number(cell["tolerance"]["fraction"])
    if tol is None:
        void.append("tolerance")
    elif not 0 <= tol < 1:
        raise ValueError("tolerance must be a fraction from 0 to under 1: %s" % cell["id"])
    turnover = max(ins + max(-(change or 0.0), 0.0), outs + max(change or 0.0, 0.0))
    unlocated = ins - outs - (change or 0.0)
    r = {"id": cell["id"], "name": cell["name"], "unit": cell["unit"], "in": ins, "out": outs,
         "store_change": change, "void": void, "turnover": turnover, "tolerance": tol}
    if void:
        # With a VOID on the page the difference is only what has not been placed yet.
        r.update(state=OPEN, gap=None, gap_fraction=None, not_placed=unlocated)
        return r
    r.update(gap=unlocated, gap_fraction=unlocated / turnover if turnover else 0.0, not_placed=None)
    if not store.get("independent"):
        r["state"] = EMPTY
    elif abs(r["gap_fraction"]) <= tol:
        r["state"] = CLOSES
    else:
        r["state"] = FLAGGED
    return r


def check_seam(seam):
    a, b = number(seam["a"]["value"]), number(seam["b"]["value"])
    r = {"id": seam["id"], "between": seam["between"], "a": a, "b": b, "unit": seam["unit"], "difference": None}
    if a is None or b is None:
        r["state"] = ONE_SIDED
        return r
    if seam["a"]["route"] == seam["b"]["route"] and seam["a"]["source"] == seam["b"]["source"]:
        r["state"] = SAME_ROUTE
        return r
    r["difference"] = a - b
    slack = number(seam["tolerance_fraction"]) * max(abs(a), abs(b))
    if seam["relation"] == "a==b":
        ok = abs(a - b) <= slack
    elif seam["relation"] == "a<=b":
        ok = a - b <= slack
    else:
        raise ValueError("unknown relation %r" % seam["relation"])
    r["state"] = AGREES if ok else DISAGREES
    r["same_window"] = bool(seam.get("same_window"))   # False: a lead to follow, not a finding
    return r


def reattach(web, cells, seams):
    """What to do when a cell or seam fails: mark it, list what leans on it, say where to look
    one layer down. No other cell's state, number or place in the web is changed."""
    bad = {c["id"]: "cell gap" for c in cells if c["state"] in (FLAGGED, EMPTY)}
    for s in seams:
        if s["state"] == DISAGREES:
            for cid in s["between"]:
                bad.setdefault(cid, "seam %s" % s["id"])
    by_id = {c["id"]: c for c in web["cells"]}
    out = []
    for cid in sorted(bad):
        seen, queue = set(), [cid]
        while queue:                       # everything upstream that leans on it, at any distance
            here = queue.pop()
            for other, needs in web["leans_on"].items():
                if here in needs and other not in seen and other != cid:
                    seen.add(other)
                    queue.append(other)
        out.append({"cell": cid, "why": bad[cid], "leaning_on_it": sorted(seen),
                    "look_down_at": by_id.get(cid, {}).get("lower_cells", [])})
    return out


def run(web):
    ids = [c["id"] for c in web["cells"]]
    if len(ids) != len(set(ids)):
        raise ValueError("two cells share an id")
    known = set(ids) | set(web["waiting_cells"])
    for s in web["seams"]:
        for cid in s["between"]:
            if cid not in known:
                raise ValueError("seam %s names a cell that is not in the web: %s" % (s["id"], cid))
    cells = [close_cell(c) for c in web["cells"]]
    seams = [check_seam(s) for s in web["seams"]]
    return {"cells": cells, "seams": seams, "reattach": reattach(web, cells, seams)}


def report(web, res, gaps=()):
    """With gaps (gaps.json) given, every VOID is printed with its symbol."""
    sym = {f: "  <- %s %s" % (g["id"], g["symbol"]) for g in gaps for f in g["fills"]}
    raw = {c["id"]: c for c in web["cells"]}
    out = ["SUPPLY WEB, experimental", ""]
    for r in res["cells"]:
        c = raw[r["id"]]
        out.append("%s  %-8s %s" % (r["id"], r["state"], r["name"]))
        out.append("      unit %s, layer %s" % (r["unit"], c["layer"]))
        for f in c["flows"]:
            v = "VOID" if f["value"] is None else "%.4g" % f["value"]
            line = "      %-3s %10s  %-30s %-9s %s" % (f["way"], v, f["id"], f["tag"], f["route"])
            out.append(line.rstrip() + sym.get("%s:%s" % (r["id"], f["id"]), ""))
        s = r["store_change"]
        out.append("      store %8s  %-30s %-9s %s" % ("VOID" if s is None else "%+.4g" % s, "change in what is held",
                                                     c["store"]["tag"].split()[0], c["store"]["route"]) + sym.get(r["id"] + ":store", ""))
        for w in [c.get("warning")] + [f.get("warning") for f in c["flows"]]:
            if w:
                out.append("      note: " + w)
        if r["gap"] is not None:
            out.append("      gap %+.4g = %+.2f%% of turnover %.4g, line %.0f%%" % (
                r["gap"], 100 * r["gap_fraction"], r["turnover"], 100 * r["tolerance"]))
        else:
            named = [v + sym.get("%s:%s" % (r["id"], v), "").replace("  <- ", " = ") for v in r["void"]]
            out.append("      no verdict: VOID at %s; not placed so far %.4g" % (", ".join(named), r["not_placed"]) + sym.get(r["id"] + ":not_placed", ""))
        out.append("")
    for s in res["seams"]:
        out.append("%s  %-10s %s" % (s["id"], s["state"], " / ".join(s["between"])))
        a, b = ["VOID" if x is None else "%.5g" % x for x in (s["a"], s["b"])]
        mark = "".join(v for k, v in sym.items() if k.startswith(s["id"] + ":"))
        out.append("      a %s  b %s  %s%s" % (a, b, s["unit"],
                   "   (different years: a lead, not a finding)" if s.get("same_window") is False else "") + mark)
    out.append("")
    for t in res["reattach"]:
        out.append("FLAG %s (%s)" % (t["cell"], t["why"]))
        out.append("      leaning on it, kept in place: %s" % (", ".join(t["leaning_on_it"]) or "none"))
        for d in t["look_down_at"]:
            out.append("      look down at: %s" % d)
    return "\n".join(out)


def load(path=None):
    with open(path or os.path.join(HERE, "web.json"), encoding="utf-8") as fh:
        return json.load(fh)


if __name__ == "__main__":
    import gaps as gaps_module             # here and not above: gaps.py reads this file
    WEB, GAPS = load(), gaps_module.load()
    RES = run(WEB)
    gaps_module.check(WEB, RES, GAPS)
    if "--json" in sys.argv[1:]:
        print(json.dumps(dict(RES, gaps=GAPS), indent=1))
    else:
        print(report(WEB, RES, GAPS) + "\n\n" + gaps_module.report(GAPS, RES))
`````

## test_web.py

sha256 9be3d06802213e1b6981915d3682d50112439461d1ea441cf1e128ff973af25c

`````text
"""Tests for supply_web/web.py.  python supply_web/test_web.py
Cells named T... are CONSTRUCTED to exercise the rules; they say nothing about the world."""
import copy
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gaps  # noqa: E402
import web  # noqa: E402


def cell(cid="T1", ins=(10,), outs=(4,), store=6, independent=True, tol=0.03, parts=None):
    flows = [{"id": "i%d" % n, "way": "in", "value": v, "source": "T"} for n, v in enumerate(ins)]
    flows += [{"id": "o%d" % n, "way": "out", "value": v, "source": "T"} for n, v in enumerate(outs)]
    return {"id": cid, "name": cid, "unit": "J", "layer": 0, "flows": flows, "lower_cells": ["below " + cid],
            "store": {"change": store, "independent": independent, "tag": "T", "route": "T", "source": "T", "parts": parts or {}},
            "tolerance": {"fraction": tol}}


def seam(a, b, relation="a==b", ra="r1", rb="r2", between=("T1", "T2")):
    return {"id": "TX", "between": list(between), "unit": "J", "relation": relation, "tolerance_fraction": 0.03,
            "a": {"value": a, "route": ra, "source": "T"}, "b": {"value": b, "route": rb, "source": "T"}}


class CellRules(unittest.TestCase):
    def test_closes(self):
        self.assertEqual(web.close_cell(cell())["state"], web.CLOSES)

    def test_unlisted_flow_shows_as_the_gap(self):
        r = web.close_cell(cell(store=3))          # 3 J left by a way nobody listed
        self.assertEqual((r["state"], r["gap"]), (web.FLAGGED, 3))

    def test_void_gives_no_verdict_and_is_never_zero(self):
        r = web.close_cell(cell(outs=(4, None)))   # would close exactly if the VOID were read as 0
        self.assertEqual((r["state"], r["gap"], r["void"]), (web.OPEN, None, ["o1"]))

    def test_void_part_of_the_store_counts_as_void(self):
        r = web.close_cell(cell(parts={"wood": None}))
        self.assertEqual((r["state"], r["void"]), (web.OPEN, ["store: wood"]))

    def test_void_tolerance_gives_no_verdict(self):
        self.assertEqual(web.close_cell(cell(tol=None))["state"], web.OPEN)

    def test_store_by_subtraction_proves_nothing(self):
        self.assertEqual(web.close_cell(cell(independent=False))["state"], web.EMPTY)

    def test_bad_data_is_refused(self):
        for bad in (float("nan"), float("inf"), "5", True, -1):
            with self.assertRaises(ValueError):
                web.close_cell(cell(ins=(bad,)))

    def test_number_without_a_source_is_refused(self):
        c = cell()
        c["flows"][0]["source"] = None
        with self.assertRaises(ValueError):
            web.close_cell(c)

    def test_store_without_a_source_and_a_line_wider_than_everything_are_refused(self):
        c = cell()
        c["store"]["source"] = None
        for bad in (c, cell(tol=1), cell(tol=-0.1)):
            with self.assertRaises(ValueError):
                web.close_cell(bad)

    def test_two_errors_that_cancel_still_close(self):
        # Known limit, kept visible: closing can't see 2 J of unlisted in balanced by 2 J of unlisted out.
        self.assertEqual(web.close_cell(cell(ins=(8,), outs=(2,)))["state"], web.CLOSES)

    def test_drawdown_counts_toward_turnover(self):
        r = web.close_cell(cell(ins=(1,), outs=(100,), store=-99))
        self.assertEqual((r["state"], r["turnover"]), (web.CLOSES, 100))


class SeamRules(unittest.TestCase):
    def test_states(self):
        self.assertEqual(web.check_seam(seam(100, 101))["state"], web.AGREES)
        self.assertEqual(web.check_seam(seam(100, 120))["state"], web.DISAGREES)
        self.assertEqual(web.check_seam(seam(100, None))["state"], web.ONE_SIDED)
        self.assertEqual(web.check_seam(seam(100, 100, rb="r1"))["state"], web.SAME_ROUTE)

    def test_a_part_may_be_smaller_than_the_whole_not_larger(self):
        self.assertEqual(web.check_seam(seam(10, 100, "a<=b"))["state"], web.AGREES)
        self.assertEqual(web.check_seam(seam(110, 100, "a<=b"))["state"], web.DISAGREES)


class Reattach(unittest.TestCase):
    def small_web(self, t1_store):
        return {"cells": [cell("T1", store=t1_store), cell("T2"), cell("T3"), cell("T4")], "seams": [],
                "waiting_cells": [], "leans_on": {"T2": ["T1"], "T3": ["T2"], "T4": []}}

    def test_failure_is_marked_and_the_rest_stays_in_place(self):
        good, bad = web.run(self.small_web(6)), web.run(self.small_web(3))
        self.assertEqual(good["reattach"], [])
        self.assertEqual(bad["reattach"], [{"cell": "T1", "why": "cell gap", "leaning_on_it": ["T2", "T3"],
                                            "look_down_at": ["below T1"]}])
        self.assertEqual(good["cells"][1:], bad["cells"][1:])

    def test_a_loop_of_leaning_cells_ends(self):
        w = self.small_web(3)
        w["leans_on"]["T1"] = ["T3"]
        self.assertEqual(web.run(w)["reattach"][0]["leaning_on_it"], ["T2", "T3"])

    def test_seam_failure_flags_both_sides(self):
        w = self.small_web(6)
        w["seams"] = [seam(1, 2)]
        self.assertEqual([t["cell"] for t in web.run(w)["reattach"]], ["T1", "T2"])

    def test_unknown_cell_in_a_seam_is_refused(self):
        w = self.small_web(6)
        w["seams"] = [seam(1, 1, between=("T1", "T9"))]
        with self.assertRaises(ValueError):
            web.run(w)


class RealData(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = web.load()
        cls.res = web.run(cls.data)
        cls.state = {r["id"]: r for r in cls.res["cells"]}

    def test_states_as_the_page_says(self):
        self.assertEqual({k: v["state"] for k, v in self.state.items()},
                         {"C001": web.CLOSES, "C002": web.OPEN, "C003": web.OPEN, "C004": web.OPEN})
        self.assertEqual([s["state"] for s in self.res["seams"]], [web.DISAGREES, web.ONE_SIDED])

    def test_person_day_matches_the_two_printed_totals(self):
        self.assertEqual(2717 + 53 + 21, 2791)
        self.assertEqual(1817 + 544 + 149 + 142 + 171, 2823)
        self.assertEqual(self.state["C001"]["gap"], 2791 - 2823)

    def test_person_day_would_fail_a_one_percent_line(self):
        c = copy.deepcopy(self.data["cells"][0])
        c["tolerance"]["fraction"] = 0.01
        self.assertEqual(web.close_cell(c)["state"], web.FLAGGED)

    def test_truck_numbers_recompute(self):
        f = {x["id"]: x["value"] for x in self.data["cells"][3]["flows"]}
        self.assertAlmostEqual(f["diesel"], 0.245 * 0.830 * 42.79, places=6)
        self.assertAlmostEqual(f["wheel_work"], 1.02 * 3.6, places=9)
        # second route: drag area 5.031 m2, 5.5 N/kN, 34.4 t, 86.5 km/h; air at 1.2 kg/m3 is ASSUMED
        v = 86.5 / 3.6
        newtons = 0.5 * 1.2 * 5.031 * v * v + 5.5 * 34.4 * 9.81
        self.assertAlmostEqual(newtons / 1000, 3.60, places=2)          # MJ/km
        self.assertLess(abs(newtons / 1000 / f["wheel_work"] - 1), 0.03)

    def test_every_source_named_exists(self):
        for c in self.data["cells"]:
            for item in c["flows"] + [c["store"]]:
                for s in (item["source"] or "").split("+"):
                    self.assertTrue(s == "" or s in self.data["sources"], s)


class Gaps(unittest.TestCase):
    """Every gap carries a symbol, and a frozen number is refused outside where it was measured."""

    def setUp(self):
        self.data, self.gaps = web.load(), gaps.load()
        self.res = web.run(self.data)
        self.by = {g["id"]: g for g in self.gaps}

    def test_every_gap_in_the_web_has_exactly_one_symbol(self):
        gaps.check(self.data, self.res, self.gaps)
        self.assertEqual(len(gaps.needed(self.data, self.res)), 20)

    def test_a_new_void_without_a_symbol_is_refused(self):
        self.data["cells"][0]["flows"][0]["value"] = None
        with self.assertRaisesRegex(ValueError, "gap without a symbol: C001:food"):
            gaps.check(self.data, web.run(self.data), self.gaps)

    def test_a_symbol_on_nothing_or_marked_twice_is_refused(self):
        self.by["G05"]["fills"].append("C009:x")
        with self.assertRaisesRegex(ValueError, "symbol on nothing"):
            gaps.check(self.data, self.res, self.gaps)
        self.by["G05"]["fills"] = ["C003:carbon_in_water", "C003:roots"]
        with self.assertRaisesRegex(ValueError, "marked twice"):
            gaps.check(self.data, self.res, self.gaps)

    def test_frozen_numbers_read_inside_their_scope(self):
        for gid, want in (("G01", 0.28), ("G08", 5.0293465), ("G10", 70.25)):
            g = self.by[gid]
            self.assertAlmostEqual(gaps.read(g, g["frozen"]["scope"], self.res), want, places=6)

    def test_frozen_numbers_fail_loudly_elsewhere(self):
        for gid in ("G01", "G08", "G10"):
            scope = self.by[gid]["frozen"]["scope"]
            for key in scope:
                with self.assertRaises(gaps.ScopeMismatchError):                       # wrong
                    gaps.read(self.by[gid], dict(scope, **{key: "other"}), self.res)
                with self.assertRaises(gaps.ScopeMismatchError):                       # not said
                    gaps.read(self.by[gid], {k: v for k, v in scope.items() if k != key}, self.res)

    def test_forest_gap_in_winter_is_refused_and_every_season_is_void(self):
        g = self.by["G01"]
        with self.assertRaisesRegex(gaps.ScopeMismatchError, "winter"):
            gaps.read(g, dict(g["frozen"]["scope"], season="winter"), self.res)
        self.assertEqual(set(g["split"].values()), {None})

    def test_a_condition_the_record_never_stated_is_refused(self):
        g = self.by["G08"]
        with self.assertRaisesRegex(gaps.ScopeMismatchError, "air_temperature"):
            gaps.read(g, dict(g["frozen"]["scope"], air_temperature=-20), self.res)

    def test_a_gap_with_nothing_frozen_reads_void_not_zero(self):
        self.assertIsNone(gaps.read(self.by["G02"], {}, self.res))

    def test_every_gap_has_an_equation_and_drivers(self):
        for g in self.gaps:
            self.assertTrue(g["equation"] and g["form"] and g["drivers"] and g["drivers_not_known"], g["id"])
            self.assertEqual("frozen" in g, True)

    def test_forest_floor_threshold_is_void_and_its_sources_are_listed(self):
        g = self.by["G18"]
        self.assertIsNone(gaps.read(g, {}, self.res))
        for e in g["evidence"] + g["cutover_cases"]["nearest"]:
            self.assertIn(e["source"], self.data["sources"])
            self.assertTrue(e["tag"])
        self.assertTrue(g["cutover_cases"]["found"].startswith("VOID"))
        self.assertIn("not a documented case", g["cutover_cases"]["owner_observation"]["tag"])

    def test_numbers_repeated_from_the_web_still_match_it(self):
        f = {(c["id"], x["id"]): x["value"] for c in self.data["cells"] for x in c["flows"]}
        d = {(g["id"], x["name"]): x["value_here"] for g in self.gaps for x in g["drivers"]}
        self.assertEqual(d["G06", "F_CO2"], f["C003", "soil_co2"])
        self.assertEqual(d["G08", "m_f' * LHV / v"], f["C004", "diesel"])
        self.assertEqual(d["G08", "P_wheel / v"], f["C004", "wheel_work"])


if __name__ == "__main__":
    unittest.main()
`````
