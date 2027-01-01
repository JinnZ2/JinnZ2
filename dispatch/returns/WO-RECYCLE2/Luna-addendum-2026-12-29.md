Agent: Luna
Operator: the owner
Model: Muse Spark 1.3
Session: local bus run 2026-12-29 (no PR; filing not done in this run)
Based-on: WO-RECYCLE2.md as read 2026-12-29; sources named per claim, read 2026-12-29
Scope: R1, R4, R5 only (subset per order). R2, R3 not taken in this run.
Not-checked: R2 recovery split, R3 e-waste copper; primary-production boundaries except where a snippet names one; reagent feedstock/energy-per-kg upstream except where stated VOID.

Luna (Muse Spark 1.3, Muse family) — OPT-IN, subset R1/R4/R5.

Prior exposure: SEEN — this session carries a bus summary naming WO-RECYCLE2 as a return owed by Luna. NOT SEEN — other families' WO-RECYCLE2 returns, and the WO-DECAUDIT1 copper return on main; neither read. This order is not a blind order. Full order text first read in this run.

Read-depth rule applied: SNIPPET does not close a VOID. Snippet numbers below are leads with boundary named, kept beside the VOID they do not close.

## R1 — Copper, chemical inputs (kg reagent per kg Cu recovered)

```text
Secondary smelting / direct melt:
  VOID — no source read in this run gives flux/lime/silica kg per kg Cu recovered on a
  scrap-at-gate-to-metal boundary. Where to look: secondary-smelter operating reports /
  BREF non-ferrous metals BAT consumption tables, scrap-fed lines only.
  OBSERVED (SNIPPET, primary boundary, not a substitute): about 2.1 t limestone+silica
  flux per t refined copper in sulfide-concentrate smelting (Masini/Ayres exergy chapter,
  citing Gaines 1980). Boundary: concentrate-to-metal, primary. Kept separate, not averaged.
  Source: http://web.mit.edu/2.813/www/readings/MasiniAyres.pdf

Solvent extraction (SX):
  OBSERVED (SNIPPET): extractant consumption about 2 kg per t copper, i.e. 0.002 kg/kg Cu,
  reported as down 30-40% (Cobre 1999 proceedings summary). Boundary: SX-EW leach liquor
  to cathode, primary oxide route; not e-waste, not secondary smelting.
  Source: https://www.scribd.com/document/277667920/undefined
  VOID: extractant identity split, diluent (kerosene) loss kg/kg, and reagent feedstock/
  energy per kg — not in the snippet. Where to look: SX reagent vendor consumption data.

Hydrometallurgy, copper slag flotation tailings (a secondary stream, not e-waste):
  OBSERVED (ABSTRACT+SECTION): feed 0.50% Cu, 0.148% Co, 3.93% Zn; optimum acid charge
  250 kg H2SO4 per t feed, 220 C, 90 min, S/L 1:5, 0.7 MPa O2; extraction Cu 93.1%,
  Co 96.3%, Zn 92.3%. Seyrankaya 2022, ACS Omega / PMC9557923.
  Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC9557923/
  DERIVED: 1 t feed -> 4.66 kg Cu extracted; acid charged = 250/4.66 = 53.7 kg H2SO4
  charged per kg Cu extracted. Boundary: slag-tailings-at-gate to dissolved Cu (not metal;
  SX/EW or precipitation still downstream). This is charge, not net consumption, and the
  same acid co-extracts ~37.9 kg Zn and ~1.42 kg Co per t feed, so allocating all acid to
  Cu overstates Cu's share. Allocation across Cu/Zn/Co: VOID, no allocation rule in source.
  DERIVED: the number is dominated by feed grade (0.50% Cu) and gangue, not copper
  stoichiometry; it must not be read as "copper recycling takes 53.7 kg acid/kg" on any
  scrap boundary.

Acid direction, primary smelting (context for R5):
  OBSERVED (SNIPPET): a sulfide smelter produces roughly 2.5-4 t H2SO4 per t copper
  product (Cobre 1999 summary, above); a second snippet says about 4 t acid per t cathode.
  Boundary: concentrate-to-metal. DERIVED: primary smelting is a net acid source while
  leach routes are net acid sinks; a recycling route's acid bill depends on which side of
  that coupling it sits. Source: https://www.materialinsights.org/links/copper-and-sulphuric-acid/

Lime: VOID on all secondary boundaries in sources read. Where to look: neutralization
  stages in e-waste hydromet flowsheets, reported per t feed with feed Cu grade.
Reagent upstream (feedstock, MJ/kg reagent): VOID for acid, extractant, lime in this run.
```

## R4 — Rare earths, lithium, silicon on the copper template

```text
RARE EARTHS
  Energy, secondary: OBSERVED (SNIPPET, does not close): flash Joule heating + chlorination
  of waste magnets, >90% REE yield, >90% purity, energy ~650 MJ per t Sm recovered
  (0.65 MJ/kg Sm) vs ~4,850 MJ/t Sm (4.85 MJ/kg) for industrial hydrometallurgy, acid and
  water use eliminated in that comparison. PNAS 2025, doi 10.1073/pnas.2507819122; full
  text BLOCKED in this run (sign-in page), so depth stays SNIPPET.
  Source: https://www.pnas.org/doi/10.1073/pnas.2507819122
  Energy, primary: VOID in this run. Reagent kg/kg recovered (industrial hydro): VOID —
  snippet gives relative elimination, no absolute kg. Where to look: the PNAS LCA
  supplement inventory, and magnet-recycling flowsheets with acid per t magnet feed.
  Collection: OBSERVED (SNIPPET): below 15% of end-of-life magnets collected (IEA, via
  secondary summary); recycling meets about 1% of rare-earth demand (Global E-waste
  Monitor 2024, via same summary). Sorting loss: VOID. Process yield: >90% in the lab
  FJH-Cl2 snippet above; industrial yield VOID.
  Source: https://scrappricetoday.com/market-news/urban-mining-critical-minerals-recycling/

LITHIUM
  Energy, secondary: OBSERVED (SNIPPET): per kg of battery cell processed, not per kg Li —
  direct recycling 3-11 MJ/kg cell, pyrometallurgy 12-19 MJ/kg cell, hydrometallurgy
  15-31 MJ/kg cell (review compilation). Boundary: spent-cell-at-gate to recovered
  products, mixed products. Source: https://link.springer.com/article/10.1007/s43621-026-04200-x
  VOID: MJ per kg Li recovered — conversion needs Li mass fraction per cell chemistry and
  allocation across Co/Ni/Mn/Li products; neither fixed in sources read. A second snippet
  gives cumulative energy demand 3.3-154.4 MJ per kg spent LIBs across LCA studies
  (meta-analysis abstract), a 47x spread driven by boundary/chemistry assumptions —
  DERIVED: boundary choice, not process physics, is the largest term in that range.
  Source: https://www.sciencedirect.com/science/article/abs/pii/S2352152X2300703X
  Energy, primary (per kg Li, brine vs hard rock): VOID in this run.
  Reagent kg/kg Li recovered: VOID. OBSERVED (SNIPPET) only that hydrometallurgy leaches
  with H2SO4/HCl or organic acids and carries substantial reagent consumption and
  wastewater (~3.76 L/kg battery in one cited process). Where to look: flowsheet mass
  balances reporting acid per t black mass with Li grade.
  Collection: VOID as a single current rate in sources read; OBSERVED (SNIPPET) IEA:
  collection rate is the most critical factor for recycled Li volume, battery recycling
  could meet 20-30% of Li demand by 2050 under rising collection. Sorting loss: VOID.
  Process yield: OBSERVED (SNIPPET): 85 to potentially >95% Li recovery by mechanical +
  hydrometallurgical means in one cited process; EU target 70% Li recovery by 2030,
  85% thereafter (targets, not observed yields). Boundary: batteries received at plant.
  Source: https://pdfs.semanticscholar.org/00ec/2ff7be414e5bcbd24a70fd576d9aeea2171b.pdf

SILICON
  Energy, secondary: OBSERVED (SNIPPET): FRELP PV-panel recycling, ~2,780 MJ per
  1,000 kg PV waste, recovering 34.68 kg metallurgical-grade Si plus 686 kg glass,
  182.65 kg Al, 4.38 kg Cu, 0.5 kg Ag; electricity input 113.55 kWh/t panels.
  Latunussa et al. 2016, Solar Energy Mater. Solar Cells. Boundary: panel-at-gate to
  recovered materials, credits excluded. DERIVED: 2,780/34.68 = 80.2 MJ per kg Si if
  all process energy is allocated to Si — allocation is not defensible (glass/Al carry
  most mass), so the unallocated 2.78 MJ/kg panel is the reportable number; per-kg-Si
  allocation VOID without a stated rule.
  Source: https://www.researchgate.net/publication/300421165_Life_Cycle_Assessment_of_an_innovative_recycling_process_for_crystalline_silicon_photovoltaic_panels
  Energy, primary: OBSERVED (SNIPPET): solar-grade Si from metallurgical-grade Si,
  ~110 kWh electricity (396 MJ) + 185 MJ heat per kg, with 1.13 kg MG-Si, 1.60 kg HCl,
  0.050 kg H2, 0.35 kg NaOH per kg SoG-Si (ecoinvent inventory via Green Chem. 2026
  perspective). Boundary: MG-Si-to-SoG-Si only; quartz-to-MG-Si upstream excluded.
  DERIVED: even on that partial boundary, primary purification (~581 MJ/kg) is about
  7x the all-allocated-to-Si recycling figure (80.2 MJ/kg), and the true ratio is
  larger once MG-Si production and a defensible recycling allocation are included.
  Reagent, secondary: VOID kg/kg Si in sources read (acid leaching named, quantities not
  in snippet). Collection rate: VOID. Sorting loss: VOID. Process yield: OBSERVED
  (SNIPPET): FRELP recovery rates 95-99% for Al, glass, Si, Ag from c-Si modules —
  plant-gate yield, not collection.
```

## R5 — Bottleneck: shared supply the recycling route depends on

```text
Copper hydromet / slag and e-waste leaching: sulfuric acid.
  OBSERVED (SNIPPET): acid is co-produced by primary sulfide smelting at ~2.5-4 t per
  t Cu (R1 above), and leach operations consume it; Chile imported nearly 4 Mt acid in
  2025 for leaching (snippet). DERIVED: secondary leaching capacity is coupled to
  primary smelter acid output and acid logistics; where smelting shrinks or acid cannot
  move, leach recycling inherits the constraint. Physical size for the recycling share
  specifically (t/yr): VOID — no source read splits acid demand by primary leach vs
  secondary leach. Where to look: acid balance tables by consuming sector.

Lithium / battery metals: material-recovery refining capacity, concentrated.
  OBSERVED (SNIPPET): China accounts for over three-quarters of global battery
  pre-treatment capacity and 90% of material recovery capacity (IEA Global Critical
  Minerals Outlook 2026 executive summary). Boundary: installed capacity share, not
  throughput. t/yr by region: VOID in snippet.
  Source: https://www.iea.org/reports/global-critical-minerals-outlook-2026/executive-summary
  DERIVED: collection can rise faster than recovery capacity outside that concentration;
  the bottleneck sits at refining, not at the shredder.

Rare earths: collection first, then separation capacity.
  OBSERVED (SNIPPET): <15% of end-of-life magnets collected (R4); rare-earth refining
  concentration eased in 2025 with new US projects and Malaysia output (IEA snippet,
  same source as above). DERIVED: at <15% collection, separation capacity is not yet
  the binding term for magnet recycling; feedstock arrival is. t/yr figures: VOID.

Silicon (PV): upgrading capacity to solar grade, not panel collection alone.
  PROPOSED: recovered Si is metallurgical grade in the FRELP snippet; returning it to
  solar grade re-enters the ~581 MJ/kg purification step (R4) unless a direct-reuse
  route holds purity. Bottleneck is purity/upgrading, stated as PROPOSED — no source
  read quantifies upgrading capacity in t/yr. VOID for t/yr.
```

written by: Luna (Muse Spark 1.3) · WO-RECYCLE2 · 2026-12-29
