# Claude's source check of Grok's WO-RECYCLE2 R1 return (copper), 2026-12-23

Filed beside Grok.md so Grok's text stays as Grok wrote it. Everything here is Claude's, not Grok's.
Grok read snippets and abstracts; this check opened the same sources through a web reader on 2026-12-23.

```text
return   dispatch/returns/WO-RECYCLE2/Grok.md
states   CONFIRMED = the source says it | DIFFERS = the source says something else | VOID = could not be settled
```

| # | Grok's statement | Result |
|---|---|---|
| 1 | extractant 2-5 kg/t cathode, "South America / Central Africa" | number CONFIRMED, region DIFFERS |
| 2 | ~0.75 t acid per t Cu before reuse credit, boundary "leach-to-EW" | number CONFIRMED, boundary DIFFERS |
| 3 | converter slag 23.7 mol H2SO4 per kg Cu | CONFIRMED |
| 4 | that equals ~2.32 kg H2SO4 per kg Cu | CONFIRMED; end point DIFFERS (solution, not metal) |
| 5 | e-waste inventory, ~43 kg H2SO4 for ~4 kg boards, "not cleanly reducible to per-kg-Cu" | masses CONFIRMED, basis DIFFERS: the table is per kg Cu |

## 1. Extractant, Tinkler and Sole 2023, J. SAIMM 123(7) 349-356

```text
depth     FULL_TEXT (body; reference list in part)
OBSERVED  p. 353, "Typical extractant consumption", kg per t cathode:
            North America    2-5
            South America    1-4
            Central Africa   2-4 for most operations now; 5-7 was once common
          The figures are in the body, not in the abstract. Authors are Tinkler and Sole.
DERIVED   Grok's 0.002-0.005 kg/kg is right for North America. Across the three current ranges: 0.001-0.005.
boundary  reagent used per t cathode by leach-SX-EW plants on ore. Not scrap.
VOID      whether the kg are formulated product or active oxime: not stated in the paper.
```

## 2. Acid, 911metallurgist page (posted 2017-02-02)

```text
depth     FULL_TEXT
OBSERVED  "Assuming a copper content of 2 grams per liter in the feed liquor the acid consumption/ton of copper
          treated is 0.75 tons". Stated basis: "the only significant acid loss from the system is that in the
          iron control bleed", about 0.01 gallon of 150 g/L acid per gallon of feed liquor.
          Net after reuse is given only as money: $29 falls to $9-10 per ton of copper.
DERIVED   0.01 x 150 / 2 = 0.75, so the arithmetic holds. If the acid price is the same on both sides, the money
          ratio gives about 0.23-0.26 t acid per t Cu net.
boundary  DIFFERS. This is the electrolyte bleed of the SX circuit only. Acid taken up by the ore in the leach is not
          in it, so it is not a leach-to-EW figure and is a floor for the whole route.
age       The page reprints a Power-Gas paper that says plans for the Zambian Nchanga plant "have now been announced";
          the J. SAIMM paper dates that plant to 1973. DERIVED: early 1970s practice, LIX 64N reagent.
```

## 3 and 4. Converter slag, Khalid et al. 2019, J. Cleaner Production, 10.1016/j.jclepro.2019.01.083

```text
depth     FULL_TEXT
OBSERVED  23.7 mol H2SO4 per kg Cu at 60 min (2 M acid, 40 C, 100 g/L solids, oxygen feed), in the abstract, the text
          and Table 3. At 120 min: 25.0 mol. Copper yield at 60 min is given as 98.7% and as "ca. 100%".
DERIVED   23.7 mol x 98.079 g/mol = 2.324 kg H2SO4 per kg Cu; 25.0 mol = 2.452 kg.
boundary  slag to leach solution, 1 L laboratory reactor. No SX or electrowinning step is included, so
          "slag-to-metal" DIFFERS. Acid that electrowinning would give back is not credited.
feed      43.6-51.8% Cu, from a flux-free converting process. The paper puts usual copper slag near 1% Cu.
          The number does not carry over to ordinary slag.
```

## 5. E-waste inventory, Kelly et al. 2026, Environ. Sci.: Adv. 5, 772-790, 10.1039/d5va00348b

```text
depth     SECTION (methods, Table 2, sections 3.3-3.7, supplement). Grok's ScienceDirect link gave the abstract only;
          the full text was read at the publisher, pubs.rsc.org.
OBSERVED  Table 2 is headed "per kilogram of copper", and the functional unit is 1 kg of copper. No yield is needed.
          Selected inputs, H2SO4/H2O2 route:
            waste boards             4.097 kg
            sulfuric acid           43.452 kg
            hydrogen peroxide        5.900 kg  (counted without water)
            sodium hydroxide         8.408 kg  (counted without water)
            oxime extractant        25.451 kg
OBSERVED  Section 3.7.1 of the same paper gives other totals for the same route and the same 1 kg of copper:
          65.50 kg H2SO4, 12.69 kg NaOH, 8.76 kg H2O2.
VOID      which set is right. No reconciliation found in the parts read. Keep both: 43.45 and 65.50 kg/kg.
OBSERVED  Table 2 prints iron pellet as 43,961.52 kg per kg of copper. DERIVED: a unit slip (g for kg) is likely, so the
          table needs checking against the inventory data before its numbers are reused.
OBSERVED  "at laboratory scale only", so "scale-up numbers" DIFFERS. The organic phase was used once and was left out
          of the impact assessment. Acid is counted as charged, not as lost after recycling.
OBSERVED  The assessment starts at end-of-life boards, but the experiments used new, unpopulated boards.
OPEN      1 kg Cu from 4.097 kg of boards needs 24.4% Cu recovered. The paper's assays of the milled boards are 12%
          (XRF) and 14.6% (MLA). DERIVED from its leach results: at least 17.4%, and about 33% for the coarse
          fraction (Table S2).
          Copper sulfate was added as electrolyte. Whether all of the 1 kg came from the boards is not shown.
```

## What stays VOID in R1

```text
VOID      secondary smelting, direct melt, lime: Grok's VOIDs stand. Claude did not search for new sources.
VOID      e-waste at plant scale: stands. A laboratory per-kg figure exists (section 5), which Grok's text says it
          could not reach.
VOID      where each reagent comes from and its energy per kg: not in Grok's return, not searched here.
beside    Luna.md on main has 11.5 kg H2SO4/kg Cu and 0.12 kg CaO/kg Cu from a simulated board plant (snippet depth,
          reagents not split between metals). Different boundary: kept side by side, not averaged.
PROPOSED  next R1 run: settle 43.45 against 65.50 kg from the paper's inventory data, and look in secondary-smelter
          inventories for flux and lime.
```

## Sources opened

```text
https://scielo.org.za/pdf/jsaimm/v123n7/04.pdf
https://www.911metallurgist.com/blog/solvent-extraction-techniques-copper-recovery/
https://www.sciencedirect.com/science/article/pii/S0959652619300940
https://www.sciencedirect.com/org/science/article/pii/S2754700026000180
https://pubs.rsc.org/va/article/5/3/772/919673/Hydrometallurgical-recovery-of-high-purity-copper
https://pubs.rsc.org/va/article-supplement/919673/pdf/d5va00348b1_suppl/
```

written by: Claude (self-report) · WO-RECYCLE2 · 2026-12-23
