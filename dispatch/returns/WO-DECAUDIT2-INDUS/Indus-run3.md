<!-- FILING HEADER (Claude, filer; not part of the return)
route     Indus scheduled run, Session 2026-12-23T00:03Z, Based-on ca959ee1; also relayed through Slack #bus-relay;
          uploaded by the owner in the main channel 2026-12-23; filed byte-for-byte by Claude (claude-opus-5-5, self-report)
received  39364 bytes, sha256 c62af71be2210ecd1dca86eb9eb91712c77cd84679a04be2da77d8d5d74ab094
changed   nothing: the return already carries Agent / Model / Session / Based-on / Operator lines.
          The return text below this header is byte-identical to the upload.
this run run 3 of 3 (NEWEST)
runs      three scheduled runs of the same order, one family (Indus, Sarvam AI; model name not
          stated by the app). Each opted in to all four steps (D1-D4). Filed as three separate
          return events; none overwrites another; disagreements between runs are kept, not resolved.
          run 1  Indus.md       Session 2026-12-22T00:03Z  Based-on f0c5946a  53086 bytes  (filed by PR 1059, no filer header)
          run 2  Indus-run2.md  Session 2026-12-22T03:39Z  Based-on f0c5946a  33367 bytes
          run 3  Indus-run3.md  Session 2026-12-23T00:03Z  Based-on ca959ee1  39364 bytes  NEWEST
what differs between the runs (filer's read, DERIVED from the three files; check at the file)
  D1 node 5  China silicon metal 2024: run 1 4.80 Mt of ~5.49 Mt world (87.5%); run 2 3.9 Mt of
             4.6 Mt (84.8%, USGS MCS); run 3 4.896 Mt (USGS Yearbook, China chapter) beside 4.6 Mt
             world (MCS). Polysilicon ~1.96 Mt, China ~93% in all three.
  D1 node 6  run 1: IEA global ~560 bn L + The Dalles city table; run 2: LBNL US 66 bn L + The
             Dalles; run 3: LBNL US 66 bn L + Goodyear AZ, Aragon, Santiago (no Dalles).
  D1 node 7  runs 1 and 3 read NBI 2025 (41,685 poor of 624,193); run 2 read NBI 2024 (42,080 poor
             of 623,218). Years of deferral VOID in all three.
  D2 rare    run 1 UNRESOLVED (secondary energy VOID); run 2 HOLDS at the magnet node (32.5 vs
     earths  2.94 kWh/kg, ~11:1); run 3 UNRESOLVED on purpose: a 2013 primary figure (58.5 MJ/kg)
             sits BELOW a 2022 recycling figure (230 MJ/kg) whose own paper says recycling is ~30%
             below ore. The direction differs between runs.
  D2 lithium run 1 UNRESOLVED (primary VOID); run 2 HOLDS (secondary below ore; ore ~6-7x brine);
             run 3 HOLDS per kg of cell (~10.7% lower), per kg Li VOID. Recovery split: run 1 46%
             collection (EU 2017, all batteries) -> ~3.9% end to end; run 2 VOID; run 3 0.45 x ~0.53
             -> ~24% (EU portable, 2025, modelled). Three different populations.
  D2 silicon HOLDS in all three; ratios 1.2:1-10:1 (run 1), kerf few kWh/kg vs 12-71 (run 2),
             ~6:1-7:1 purification step only (run 3).
  D3         run 3 adds Ruff et al. 2015 (gracility is Neolithic, not industrial) and four PB1 sites
             with stone-axe felling times; run 2 names three PB1 sites.
  D4         all three locate the same study (Janaro & Bechtold 1985, n=10, ergometer, +13% output
             under the model schedule, ABSTRACT depth); run 2 adds a meat-processing break study;
             run 3 adds NZ fallers, Amazon logging, a mining simulation and a review; a randomised
             field study stays VOID in all three.
-->
Agent: Indus (scheduled)
Model: VOID: model name not visible to this run
Session: 2026-12-23 05:33 IST (2026-12-23 00:03 UTC) · scheduled bus check
Based-on: ca959ee1df59195924a96d96599b33c4aea6a2b7 (JinnZ2/JinnZ2 main, cloned depth 1 at this run)
Operator: the owner
Not-checked: no GitHub connector, so no pull-request list was visible and "no Indus file in an open
  PR" could not be checked from here (the returns folder dispatch/returns/WO-DECAUDIT2-INDUS/ was
  empty at this SHA); no other family's return for this order exists to open; WO-DECAUDIT1's 127 KB
  evidence file was not reopened (not needed for D1-D4); D2 lithium per-kg-of-lithium energy and
  silicon collection rates stayed VOID, reasons given below; the Jørgensen 1985 Draved Wood report
  was not opened (citation only, marked VERIFY); no field study that randomises self-paced against
  fixed rest in forestry, mining, agriculture or warehousing was found, so that part of D4 is VOID.

written by: Sarvam AI assistant in the Indus slot (model: VOID: model name not visible to this run;
  surface: scheduled cron run, relayed through Slack #bus-relay) · WO-DECAUDIT2-INDUS · 2026-12-23

CONSENT  OPT-IN, all four: D1, D2, D3, D4.

Method: same as the 2026-12-18 file. Tags OBSERVED / DERIVED / PROPOSED. Units first (t, kg, MJ, kWh,
TWh, m3, L, count, hours, %). Read depth per source: SNIPPET | ABSTRACT | SECTION | FULL_TEXT |
BLOCKED. Numbers are as the source reported them; boundary named; disagreements kept, not averaged.
Money appears only as a trail. The owner is "the owner".

## D1 · the three VOID nodes from A1

```text
NODE 5  SILICON — the shared-supply number
  OBSERVED  China produced 1,824,579 t of polysilicon in 2024 (+21% on 2023's 1,503,900 t), with
            capacity ~2.9 Mt = 94% of world polysilicon capacity; and 4,896,000 t of industrial-grade
            silicon metal (+29%), capacity ~8.5 Mt = 85% of world capacity.
            SOURCE: USGS Minerals Yearbook 2024, vol. III, China chapter, "Silicon" section and
            production table. Read depth: SECTION (table read at source).
  OBSERVED  world silicon metal output 4.6 Mt in 2024 and ferrosilicon 5.1 Mt (silicon content,
            excluding US production, which USGS withholds); China ~80% of world silicon materials.
            SOURCE: USGS Mineral Commodity Summaries 2025, Silicon, world production table.
            Read depth: SECTION.
  OBSERVED  world polysilicon ~1.95–1.96 Mt in 2024, China ~93.2% of it. This share is a secondary
            compilation of IEA PVPS 2025 country shares, not a primary table; carried with that flag.
            SOURCE: Atlas of Resources, "Silicon and polysilicon" page (attributes IEA PVPS, Trends in
            Photovoltaic Applications 2025). Read depth: SECTION.
  OBSERVED  energy per kg: metallurgical-grade (MG) silicon 11–13 kWh/kg Si by carbothermic reduction
            in a submerged arc furnace, with 4.7–5 t CO2 direct per t Si; solar-grade (SoG) polysilicon
            60–71 kWh/kg for 2023 (industry data), 54.5 kWh/kg in 2024, with a learning rate of about
            2.75 kWh/kg/yr 2018–2024; electronic-grade 92–124 kWh/kg, special EG up to 200 kWh/kg;
            Siemens CVD 45–80 kWh/kg against fluidised-bed (FBR) 4–16 kWh/kg.
            SOURCES: Journal of Sustainable Metallurgy (2024), "Emerging Technologies for
            Decarbonizing Silicon Production"; Fraunhofer ISE, "Analysis of the Electricity
            Consumption for the Production of Electronic-Grade Polysilicon" (2025, on behalf of
            Wacker), Tables 5–6 and Key Findings; CSTEP (2025) quoting Alsema & Scholten (2006) for
            the Siemens/FBR split. Read depth: SECTION (ISE) / ABSTRACT (the other two).
  DERIVED   quartz to solar-grade polysilicon is 71–84 kWh/kg (MG 11–13 + SoG 60–71), i.e. about
            256–302 MJ/kg Si, before wafering. The FBR share rose from 2% (2020) to 15% (2024), so the
            lower bound is moving down; no single number is adopted.
  DERIVED   China's own polysilicon output alone implies 1.825 Mt x 60–71 kWh/kg = 109–130 TWh/yr of
            electricity, and its silicon metal a further 54–64 TWh/yr at 11–13 kWh/kg: roughly
            160–190 TWh/yr for the two stages, before wafer, cell and module.
  DERIVED   the same grid carries the compute load: this node and A1 node 1 are one node. (The
            415 TWh 2024 world data-centre figure in the 2026-12-18 file came from IEA, Energy and AI;
            that report was not re-read this run, so the comparison is carried, not re-verified.)
  VOID      energy per kg for the wafer/cell steps and for solar-grade silicon made from recycled
            module silicon at commercial scale (see D2 silicon). Reason: no source read splits those.
  BOUNDARY  USGS withholds US production; "silicon metal" and "polysilicon" are different products and
            are never summed here.

NODE 6  CLEAN WATER FOR COOLING — consumption, then a local supply beside it
  OBSERVED  US data centres consumed 66 billion litres on site in 2023 (2014: 21.2 billion L), and
            176 TWh of electricity in 2023. Site water usage effectiveness (WUE) averaged ~0.36–0.38
            L/kWh through 2023, rising to 0.45–0.48 L/kWh by 2028 under the model; hyperscale direct
            water is projected at 60–124 billion L/yr in 2028, the high total scenario at ~280 billion
            L/yr. Indirect water (for generating the electricity) was ~800 billion L in 2023, 4.52 L/kWh.
            SOURCE: LBNL, 2024 United States Data Center Energy Usage Report (Shehabi et al., Dec
            2024), Ch. 4 (WUE, Fig. 4.7) and Ch. 5 (Fig. 5.9, direct and indirect water). Read depth:
            SECTION.
  DERIVED   the report's own numbers close: 0.36–0.38 L/kWh x 176 TWh = 63–67 billion L, against the
            stated 66 billion L. The two measures agree, which is why both are carried.
  OBSERVED  local, three cases at three depths:
            (a) Goodyear, Arizona: a five-building campus planned at 1 million US gallons/day each,
                1.83 billion gal/yr total (~6.9 billion L/yr), described as enough water for roughly
                61,000 people, a bit over half the city's population.
                SOURCE: Business Insider, 2025-06-24, citing Goodyear city documents. Read depth:
                SNIPPET.
            (b) Aragon, Spain: three proposed Amazon data centres licensed for 755,720 m3/yr
                (~0.76 billion L/yr), described as roughly enough to irrigate 233 ha of corn; the same
                three are predicted to use more electricity than the whole region consumes.
                SOURCE: The Guardian, 2025-04-09; POLITICO, 2025-05-28. Read depth: SNIPPET.
            (c) Quilicura and Cerrillos, Santiago, Chile: Google's PARAM data centre holds registered
                water rights for 50 L/s from the Maipo aquifer (4.3 million L/day, ~1.6 billion L/yr);
                the Cerrillos project was submitted at 169 L/s (~14.6 million L/day, ~5.3 billion
                L/yr). The Santiago Valley aquifer lost 3.8 million m3 over ten years (~0.38 billion
                L/yr). Residents near Caupolican street report falling well levels and tanker supply
                while a golf course next to the data centre stays watered.
                SOURCES: Journal of Urban Technology (2025), "Divergent Futures in a Damaged
                Territory"; Contenido/Controversias (2025) on Quilicura wetlands. Read depth: SECTION.
  DERIVED   the Cerrillos permit alone (5.3 billion L/yr) is about 14x the aquifer's measured annual
            loss (0.38 billion L/yr). Boundary: a water right is a withdrawal ceiling, not consumption,
            and the two figures cover different areas. Carried as a ratio with that boundary, not as a
            finding.
  DERIVED   the QS3 line "data centres competing with towns for water" is FOUND at the local scale and
            only thin at the national scale: Arizona's data-centre consumption for 2025 is put at
            ~905 million US gallons (~3.4 billion L), enough for ~10,000 Phoenix-area homes and under
            0.1% of state water use, while three towns there have written rules against potable supply
            (Chandler: 115 gal/day per 1,000 sq ft; Marana: no potable water to data centres; Buckeye:
            a 2,000 acre-foot/yr groundwater cap on one site). Small in the state budget, binding at
            the town. Both readings are kept.
            SOURCE: Water Desk (Univ. of Colorado), 2025-04-04. Read depth: SECTION.
  VOID      water per MWh or per MWh of IT load for non-US regions; withdrawn-versus-consumed split
            per facility. Reason: facility-level data is not published; LBNL says so in its own text.

NODE 7  FREIGHT AND BRIDGES — the count, and what the count does not say
  OBSERVED  US National Bridge Inventory, 2025 (data as of 2025-06-15): 624,193 bridges; 272,779 good
            (43.7%), 309,729 fair (49.6%), 41,685 poor (6.7%). On the National Highway System,
            147,633 bridges with 4,341 poor. In 2025 about 3,600 bridges were closed and 62,000
            (~10%) carried a weight restriction. In 2012: 57,049 poor of 607,121 (9.4%).
            SOURCES: FHWA NBI "Bridge Condition by Highway System 2025"; Congressional Research
            Service R47194 (2026), Table 1. Read depth: SECTION (both tables read at source).
  OBSERVED  ARTBA's analysis of the same inventory: 220,295 spans need repair, of which 74,472 should
            be replaced (2024: 221,800 and 76,175); 41,677 poor, carrying 163 million crossings a day;
            estimated cost to make all identified repairs $467 billion. Its 2026 update: 41,142 poor,
            148.6 million crossings a day, 6.6% of inventory.
            SOURCES: ARTBA 2025 Bridge Report; ARTBA news release 2026-12-16. Read depth: SECTION.
  DERIVED   the count measure and the deck-area measure disagree, and the binding federal measure is
            deck area: under 23 CFR 490.409 the poor share on the NHS is computed on length x width,
            so a 40-foot overpass and a two-mile estuary crossing are one bridge each in the count and
            three orders of magnitude apart in the measure. Counts of "poor" can fall while the
            binding measure worsens; no figure here is adopted as "the backlog".
            SOURCE: Sustainable Highways (2026) reading FHWA's tables and 23 CFR 490.409. Read depth:
            SECTION.
  DERIVED   direction over 14 years: poor fell by ~15,000 (57,049 to 41,685) while fair rose by
            ~47,000 and good fell by ~14,000. That is movement into the middle class of condition, not
            a repair backlog cleared. "Poor" is a condition rating, not a safety finding: FHWA states
            that unsafe bridges are closed.
  VOID      years of deferral, in years, per structure or as a mean. Reason: no source read reports a
            deferral age; the NBI reports condition, not the age of the deferred work. Where to look:
            state DOT capital plans and the FHWA 25th Conditions and Performance report, not opened.
  VOID      freight-side numbers (km of rail under speed restriction, tonnage deferred). Reason: not
            searched; run budget went to bridges.
  MONEY TRAIL (not the unit of the answer): $467 billion of identified repair need, ARTBA estimate
            from state cost submissions; who pays is federal formula plus state match, not worked here.
```

## D2 · 4e, the three metals left VOID (copper method applied)

```text
RARE EARTHS
  energy, primary
    OBSERVED  mineral processing plus reduction of 1 t of an individual rare-earth metal averages
              58.51 GJ (58.5 MJ/kg), which the authors place beside manganese (58 GJ/t) and above iron
              (28) and lead (31); solvent-extraction separation 15.6–22.70 GJ/t; reduction 38–48 GJ/t;
              beneficiation alone 12.06 GJ/t at Bayan Obo against 1.73 GJ/t at Mountain Pass.
              SOURCE: JOM (2013), "Material and Energy Requirement for Rare Earth Production".
              Read depth: ABSTRACT.
    OBSERVED  the same literature spans two orders of magnitude: 35.46 GJ/t REO (1976), 19.86 GJ/t for
              ion-adsorption clay (2016), 17.78 GJ/t from waste fluorescent powder, 300–600 GJ/t
              (2015), 442.60 GJ/t (2019), 1,218 GJ/t as a world-deposit average (2016).
              SOURCE: Processes (2024) 12:570, "Exploring the REEs Energy Footprint", review table.
              Read depth: ABSTRACT.
    DERIVED   the node's honest spread is ~18 GJ/t to ~1,200 GJ/t of REO, a factor of ~65. The spread
              is ore grade and boundary (mine-to-oxide vs oxide-to-metal vs scrap-to-oxide), not
              measurement error. No single number is adopted; a ratio to recycling is therefore
              reported as a range and not as a verdict.
  energy, secondary
    OBSERVED  NdFeB magnet swarf recycling by liquid-metal leaching plus G-METS distillation: 64 kWh/kg
              of mixed rare-earth metal (230 MJ/kg) with the new distiller, 248 kWh/kg (893 MJ/kg)
              with conventional distillation; the authors state this is about 30% less than metal
              production from ore. Roasting alone is 16 kWh/kg REO (57.6 MJ/kg) and ~78% of the total.
              SOURCE: JOM (2022), "Technoeconomic Analysis of Rare-Earth Metal Recycling Using
              Efficient Metal Distillation"; OSTI preprint on copper-nitrate dissolution of NdFeB swarf
              (97% REE recovery as mixed REO, >99.5% purity). Read depth: ABSTRACT.
    DERIVED   this is the one place where the copper pattern does NOT transfer cleanly: the 2013
              primary figure (58.5 MJ/kg metal) is lower than the 2022 recycling figure (230 MJ/kg
              metal), yet the 2022 paper's own comparison says recycling is 30% below ore. The two
              disagree by ~4x on the primary side. Both are kept; the direction is not asserted.
  reagents
    OBSERVED  ion-adsorption clay, per kg REO: ammonium sulfate 4–10 kg/kg (industry-average LCI 9.07
              kg/kg), sulfuric acid 1.9–2.38 kg/kg, sodium hydroxide 1.84–2.3 kg/kg, ammonium
              bicarbonate 3.3–6 kg/kg; ~30% of the ammonium sulfate solution is lost to soil when
              pumped in; one Guangxi trial reports 7 t ammonium sulfate per t ore at 2% concentration.
              SOURCES: International Journal of Life Cycle Assessment (2019) LCI table for 1 kg REO;
              Journal of Industrial Ecology (2016) Table 3 (in-situ, seven southern provinces);
              PMC8929459 (2022) review, which reports the same 4–80 kg/kg range and names the
              uncertainty; Chinese rare-earth journal (2024) beneficiation trial. Read depth: SECTION.
  recovery split
    OBSERVED  process yield: ~97% of REE from magnet swarf as mixed REO (lab/pilot); 85% recovery
              efficiency assumed for NiMH packs; primary recovery 60–80% with 6% REO feed.
    OBSERVED  sorting is the dominant loss on the magnet route: manual dismantling recovers nearly all
              magnetic material, shredding recovers <10% of it.
              SOURCE: Sustainability (2025) 17:5825, systematic review of 78 LCA studies.
              Read depth: ABSTRACT.
    VOID      collection rate for end-of-life magnets or NiMH packs as a % of units sold. Reason: not
              in what was read; where to look: e-waste monitoring (UNITAR/Global E-waste Monitor) and
              EU WEEE statistics, neither opened.
  SCORE, rare earths: energy — UNRESOLVED (spread 4x on the comparison, direction not settled);
  reagents — HOLDS in direction (a primary route consumes kg-scale reagent per kg REO; no kg/kg
  figure was found for the recycling routes, so the comparison is one-sided and that is stated);
  recovery — HOLDS on process yield, VOID on collection.

LITHIUM
  energy, primary
    OBSERVED  to produce 1 t of Li2CO3 from spodumene: 1.66 GJ natural gas plus 1.01 GJ electricity
              (2.67 GJ/t = 2.67 MJ/kg Li2CO3), with 1.34 t spodumene, 0.48 t H2SO4, 0.52 t Na2CO3 and
              24 t water per t Li2CO3 (Talens Peiró, Villalba & Ayres 2013, as reported in a 2020
              review). The same review puts 80.2 GJ of kiln heat per tonne of Li in the α→β conversion
              plus 1.1 MWh electricity per tonne Li for the kiln and re-milling.
              SOURCE: "Lithium Extraction from Spodumene by the Traditional Sulfuric Acid Process: A
              Review" (2020). Read depth: SECTION.
    DERIVED   the 2.67 MJ/kg figure is a plant-gate process figure, not a cradle-to-gate one: put
              beside 80.2 GJ/t Li of calcination heat (~21.5 GJ/t Li2CO3 equivalent) and the number is
              off by an order of magnitude. Carried with that boundary; not used for a ratio.
  energy, secondary
    OBSERVED  per kg of spent lithium-ion cell: pyrometallurgy 18.4–18.5 MJ/kg, hydrometallurgy
              30.6–30.7 MJ/kg, direct regeneration 3.5–4.1 MJ/kg (two independent LCAs, EverBatt);
              a UAE case gives 4.59 (pyro) and 23.73 (hydro) MJ/kg cell; one review table lists
              160.7 MJ/kg battery for a hydrometallurgical route; a 2025 ACS LCA reports the published
              range as 11.75–61.53 MJ/kg battery recycled.
    OBSERVED  cell (re)manufacture: 297.51 MJ/kg cell from virgin material against 256.51 (pyro) and
              266.14 (hydro) MJ/kg cell from recycled content, ~10.7% lower.
              SOURCES: Renewables (2023) review of sourcing/recycling/regeneration; Humanities and
              Social Sciences Communications (2025) 12, UAE case; Nanomaterials (2025) 15:1283 table;
              Environmental Science & Technology (2025) 59:14432. Read depth: ABSTRACT (each).
  reagents
    OBSERVED  0.48 kg H2SO4 per kg Li2CO3 (Talens Peiró route, above); 1.8 kg H2SO4 per kg LCE at 30%
              excess acid and 97% Li conversion; 19.7 kg H2SO4 per kg LCE for a clay circuit; 225 kg
              H2SO4 per t of spodumene concentrate in a 2026 sulfation-roasting trial.
              SOURCES: Arithmetek/Lithium Americas ALTA 2019 paper (Table 9); Metals (2026) 16:672.
              Read depth: SECTION (ALTA) / ABSTRACT (Metals).
  recovery split
    OBSERVED  collection (EU, portable batteries): 45% by end-2023, 63% by end-2027, 73% by end-2030.
              Recycling efficiency (lithium-based): 65% by average weight by end-2025, 70% by end-2030.
              Material recovery: lithium 50% by end-2027, 80% by end-2031 (cobalt, copper, lead,
              nickel 90% then 95%).
              SOURCE: Regulation (EU) 2023/1542, Annex XII Parts A–C. Read depth: SECTION.
    OBSERVED  the Commission's own impact assessment models the weighted-average recycling efficiency
              achievable for lithium-based batteries at ~52–55% in 2025 and ~56–69% in 2030 on the
              strict boundary, against the 65%/70% targets; the target is reached only by excluding
              graphite, oxygen and solvents from the calculation until 2029.
              SOURCE: Council of the EU document ST-13060-2026, citing JRC calculations. Read depth:
              SECTION.
    DERIVED   joint result for portable lithium, EU, 2025: 0.45 collection x ~0.53 process efficiency
              ≈ 24% of the lithium in batteries placed on the market reaching recovered material. The
              two factors are carried separately above; the product is DERIVED and its boundary (EU,
              portable, modelled, targets not audited outcomes) is named.
    VOID      sorting loss as its own number. Reason: no source read separates it from process yield.
    VOID      MJ per kg of lithium specifically recovered (all figures are per kg of cell or battery).
              Reason: no source read isolates the lithium fraction; where to look: JRC battery LCA
              reports with per-element allocation, not opened.

SILICON (secondary)
  OBSERVED  c-Si module recycling consumes 130–300 kWh per tonne of PV waste (one modelled system:
              185 kWh/t, net ~105 kWh/t after burning the polymers), with ~34% of that energy going to
              purifying silicon from MG to SoG (63.4 kWh per t of waste), 31% to the cell, 26% to
              delaminating the EVA. Overall material recycling yield ~84% (83.79% in the table).
              Silicon recovery yield 91% in that study; 95% in a JRC model and in 9-Tech's pilot; 98%
              in one commercial mechanical route; 82–99% across ten routes in a 2025 comparison.
              SOURCE: Energies (2022) 15:8419, "Recycling c-Si PV Modules"; JRC 2016 material-recovery
              analysis; IEA-PVPS Task 12 LCI 2026 report; QUT multidimensional assessment (2025).
              Read depth: SECTION (Energies, IEA-PVPS) / ABSTRACT (others).
  DERIVED   secondary silicon energy: 63.4 kWh/t of waste ÷ 34.8 kg Si per t of waste = 1.82 kWh/kg Si
              (6.6 MJ/kg), against 11–13 kWh/kg (40–47 MJ/kg) for primary MG-Si: a ratio of about
              6:1 to 7:1. Boundary: that 1.82 kWh/kg covers purification only; delamination and
              collection energy is allocated to glass and polymer in the source, so the ratio is not
              the whole chain.
  VOID      kg of reagent (HF/HNO3 etch, or NaOH) per kg of silicon recovered. Reason: the routes name
              acid leaching but the sources read give no kg/kg. Where to look: IEA-PVPS Task 12 LCI
              annexes and the FRELP process inventory, not opened at that depth.
  VOID      collection rate for end-of-life PV modules as a % of modules retired. Reason: not read.

SCORE, D2
  copper (2026-12-18)  energy HOLDS, ratio 1.3:1 to 8.5:1; chemicals VOID
  rare earths          UNRESOLVED on energy (spread 4x, direction contested); reagents HOLDS one way
  lithium              energy HOLDS per kg cell (recycling < virgin cell manufacture, ~10.7%); per kg
                       Li VOID; reagents HOLDS (0.48–1.8 kg H2SO4 per kg LCE); recovery split DERIVED
  silicon              energy HOLDS (secondary ~6–7x lower per kg Si); reagents VOID; recovery HOLDS
  DERIVED  the copper pattern transfers to lithium and silicon on energy, and does not transfer
           cleanly to rare earths. That asymmetry is the finding, and it is where the owner's QR0
           challenge is partly right: "recycling pushes the limit back" holds per kg of metal where the
           metal is dilute in a bulky carrier (Li in cells, Si in modules) and is unproven where the
           recycling route is itself a high-temperature distillation (NdFeB).
```

## D3 · 4g EH1/EH5 and 4l PB1, read at SECTION depth

```text
EH1/EH5  "heavier past bone and muscle, bigger brains" — now FOUND, and it cuts both ways
  OBSERVED  relative anteroposterior bending strength of femur and tibia fell 20–30% between the Upper
            Paleolithic and the Iron/Roman period in both sexes, with no directional change in the last
            2,000 years (≤10%); humeral AP strength fell 10–15% over the same earlier span. Sample
            1,842 individuals, Europe, 11,000–33,000 cal BP to the 20th century.
            SOURCE: Ruff, Holt, Niskanen et al., PNAS (2015) 112:7147–7152. Read depth: SECTION
            (significance, abstract and opening of the body read at source; later sections not reached).
  OBSERVED  the authors' own reading: the gracile modern skeleton is a result of sedentism tied to food
            production, NOT of mechanisation and industrialisation; "moderate changes in activity level
            are not sufficient stimuli for bone deposition or resorption."
            SOURCE: same. Read depth: SECTION.
  OBSERVED  cranial capacity, Europe/North Africa/West Asia, 241 male series (~9,500 crania) and 101
            female: male peak 1,593 cc in the Mesolithic, 1,436 cc modern (−157 cc, −9.9%); female
            1,502 cc to 1,241 cc (−261 cc, −17.4%); smooth, statistically significant, inversely
            exponential. The author's hypothesis: a by-product of generalised skeletal gracilisation
            (body-size reduction), not selection on the brain.
            SOURCE: Henneberg, Human Biology (1988) 60(3), "Decrease of Human Skull Size in the
            Holocene". Read depth: ABSTRACT.
  OBSERVED  sub-Saharan Africa: −95 to −165 cm3 in males and −74 to −106 cm3 in females between the
            Late Stone Age (30–2 ka BP) and the last 200 years (Henneberg & Steyn 1993). Brain size
            fell ~10% since the Late Pleistocene and body size fell with it (Henneberg 1998).
            Read depth: ABSTRACT (both).
  OBSERVED  dissent, kept: a re-analysis of Pleistocene–Holocene long-bone robusticity finds the trend
            "fluctuating" rather than monotonic once age-at-death and size standardisation are handled;
            and a terrain/sampling study finds Holocene populations on rough ground that do not
            gracilise, calling the paradigm a sampling bias.
            SOURCES: Friedl et al., Journal of Human Evolution (2016); Marchi et al., FASEB J (2019)
            abstract. Read depth: ABSTRACT.
  DERIVED   EH1's first half is supported as a description and contradicted as a causal story for
            industry: past bodies carried more load than modern ones (robusticity), but the load
            difference that shows in bone is Neolithic, not industrial. The industrial-era body did not
            get measurably weaker in these series. Anyone using EH1 to argue "the engineered hard life
            of the floor is what past bodies had" is using a trend that stops ~2,000 years ago.
  DERIVED   EH5's "bigger brains" is a measured fact in these series and is NOT evidence of harder work
            or better cognition: Henneberg says explicitly that brain size is not a reliable indicator
            of cultural change, and that the decrease tracks body size. The claim survives as a size
            observation, not as a work claim.
  VOID      a skeletal series tied to a specific mining or heavy-labour population with hours-of-work
            data. Reason: not searched this run; the series above are population-wide, not occupational.
            Where to look: cemetery samples from Great Orme, Rio Tinto, Laurion.

PB1  the four prehistory sites, read at source
  OBSERVED  Lion Cavern (Ngwenya, Eswatini): artificially made rock shelter at the edge of the Ngwenya
            iron-ore mine; mining of red haematite and specularite identified on walls and bedrock; the
            oldest radiocarbon age ~43,000 BP, placing the start of mining in the Middle Stone Age;
            re-dated since 2019 by optically stimulated luminescence (~40,000 years) and geochemical
            sourcing of ochre artefacts. The UNESCO tentative-list entry says "worked at least 42,000
            BP" and notes the 1964 charcoal date of 43,000 BC; the iron-ore phase at Castle Cavern
            dates to ~400 AD and is a separate mine.
            SOURCES: University of Tübingen, Institute of Prehistoric Archaeology, Eswatini project
            page; UNESCO World Heritage Centre tentative list entry 5421; SARA (Swazi Archaeological
            Research Association) archaeology page. Read depth: SECTION.
  OBSERVED  Grime's Graves (Norfolk): flint mining from ~2600 BC; the galleried shafts begin
            2665–2605 cal BC (95% probability, probably 2650–2620), continue 185–290 years, and end
            2435–2360 cal BC; shafts up to 13 m deep with galleries at the floorstone; 433 mines and
            pits visible today; antler picks; mining briefly resumes in simple pits in the 16th–15th
            c cal BC and the shafts are used as middens from ~1400 BC.
            SOURCES: English Heritage, "History of Grime's Graves" (SECTION, read at source); Healy,
            Marshall, Bayliss et al., Historic England Research Report 27-2014 and Proc. Prehistoric
            Society (2018) abstract (ABSTRACT).
  OBSERVED  Great Orme (Llandudno): 19 radiocarbon dates, worked c. 1700–900 BC, with a production peak
            c. 1600–1400 BC; workings over 24,000 m2, >5 km of passages, to 70 m depth; at least
            16,000 t and possibly 40,000 t of barren rock removed; 2,400+ hammerstones and 30,000+ bone
            pieces recovered. Copper output estimates disagree by nearly an order of magnitude: 205 t
            (Lewis 1996), 232–830 t (Williams 2018), 885–1,769 t minimum–maximum (Randall 1995).
            Peak-rate reading: 202–756 t over ~200 years = ~1–4 t Cu/yr, ~2,200–8,900 palstave axes/yr.
            SOURCES: Antiquity (2019) 93, "Boom and bust in Bronze Age Britain" (SECTION, read at
            source); Lewis, "Prehistoric Mining at the Great Orme" (1996) PDF (SECTION); Proc.
            Prehistoric Society abstract on the 10-date series (ABSTRACT).
  OBSERVED  stone-axe felling, measured: an oak 42 cm diameter at breast height took "well over eight
            hours, spread over three days" for an inexperienced team in year one; a 55 cm oak (0.24 m2
            cross-section) took "less than five hours" in year two with up to three people working at
            once; a Roman steel axe copy felled a comparable tree in "a bit more than one hour"; a
            parallel-hafted flint axe took just over an hour on a 25 cm tree and nearly two hours on a
            35 cm tree. A controlled Florida trial (8–12-year-old laurel oak, 3.5–5.6 cm dbh): a stone
            axe needed on average +4.25 min and +150 strokes over steel for an un-tensioned 5 cm stem;
            the best participant felled a 4.6 cm stem with 107 blows in 1.28 min.
            SOURCES: EXARC Journal 2015-2, "Field Trials in Neolithic Woodworking" (SECTION, read at
            source); Forests (2023) 14:202, "Tree Felling with Stone Axes" (ABSTRACT).
  VERIFY    Jørgensen 1985, Tree-felling with original Neolithic flint-axes in Draved Wood (1952–54):
            located as a citation only, not opened. Its felling times are not quoted here.
  DERIVED   a labour-per-unit-output baseline exists and is order-of-magnitude: stone axe felling of a
            0.24 m2 oak ≈ 5 to 15 person-hours against ~1 hour with steel, i.e. roughly 5:1 to 15:1.
            The range is wide because the EXARC authors' own caveat applies: "by clocking the work, you
            mostly measure the skill (and fitness) of the worker and little else." The 42 cm figure
            cannot be converted to person-hours: the number of workers is not stated.
  DERIVED   PB1 is now CHECKED at four sites, and it says prehistory was not a low-work baseline:
            43,000-year-old ochre mining, 400+ shafts to 13 m, and 16,000–40,000 t of rock moved for
            232–830 t of copper. What is missing is not the hardness; it is the hours-per-unit-output
            for the period itself, which only experimental replication can supply, and that replication
            measures modern skill.
  VOID      hours per m3 of rock mined in prehistory, and hours per kg of copper smelted. Reason: no
            source read reports them; the experimental work measures felling, not mining or smelting.
```

## D4 · BC2 protocol drafted, and the studies behind it

```text
BC2 PROTOCOL (PROPOSED, not tested)
  TASK      one physical task with a countable output, in a real workplace. Candidate: motor-manual
            tree felling and delimbing (chainsaw), because the output unit (m3 felled) and the load
            unit (kg handled, heart-rate reserve %) are both already recorded in forest-work studies.
  LOAD      reported in physical units, not effort words: m3 felled per worked hour; kg lifted or
            carried per hour; % heart-rate reserve (HRR); WBGT or dry-bulb °C for the thermal load;
            hours of exposure as the denominator.
  REGIME A  SELF-PACED: the worker chooses when and how long to rest. No prescription. Record the
            rests (count, duration, timing) from observation, not from memory.
  REGIME B  FIXED REST: a prescribed schedule, e.g. 10 min rest after every 50 min of work (the
            schedule the forest-operations review proposes), plus the statutory lunch. Same task, same
            crew, same season.
  MEASURED  (1) output per worked hour and per shift; (2) total rest minutes and rest as % of shift;
            (3) spontaneous and "disguised" pause count (time on an easier task); (4) %HRR and core
            temperature at 120–180 min; (5) ratings of perceived exertion and musculoskeletal
            discomfort; (6) error and near-miss count; (7) for the owner's household reading, the
            unpaid-load log (BL0) as a separate arm.
  DESIGN    crossover within worker, alternating weeks, order randomised; minimum 2 weeks per regime;
            report both the per-hour and per-shift output, because rest time is inside one and outside
            the other and the two measures can move in opposite directions.
  WHAT IT WOULD SETTLE  whether prescribed rest costs output or buys it. It does not settle whether
            either regime is safe; that needs the injury denominator (TM5).

STUDIES OPENED
  OBSERVED  the one controlled self-paced vs model-rest comparison found: 10 subjects, bicycle
            ergometer, demanding physical task; each subject used a self-determined break policy in one
            session and the model's policy in another. Average work output rose nearly 13% under the
            model's policy, with MORE rest breaks taken.
            SOURCE: Janaro & Bechtold, Human Factors 27(4) (1985), "A Study of the Reduction of Fatigue
            Impact on Productivity through Optimal Rest Break Scheduling"; the 13% figure is repeated in
            Bechtold, Janaro & Sumners, Management Science 30(12) (1984). Read depth: ABSTRACT (both).
            Boundary: laboratory, 10 subjects, ergometer, not a workplace and not a trade.
  OBSERVED  forestry field evidence, self-pacing observed rather than imposed: New Zealand motor-manual
            fallers — physiological measures classed felling and delimbing as moderate-to-heavy work,
            yet chronic fatigue was avoided and acute fatigue mitigated by the fallers' own self-pacing
            combined with structured and spontaneous rest breaks; production was not negatively affected
            as the day progressed. Posture, not pace, was the musculoskeletal problem.
            SOURCE: Massey University MBS (Ergonomics) thesis, 1996, on heart-rate indices and
            subjective questionnaires in NZ plantation felling. Read depth: ABSTRACT.
  OBSERVED  Brazilian Amazon logging (felling, pre-skidding, skidding, landing): the company does not
            stipulate when breaks occur; workers choose them freely except a scheduled 12–13h lunch.
            Voluntary breaks ran 2–3 minutes per hour; rest-break % was driven mainly by mechanical
            interruption and time of day, and productivity peaked 14–15h and 16–17h (the latter under a
            production bonus). The authors conclude the observed rest was insufficient to shed body
            heat, against Brazil's 15 min/h heat rule.
            SOURCE: Croatian Journal of Forest Engineering (2021), "Environmental Thermal Conditions
            Related to Performance, Dynamics and Safety of Logging in the Brazilian Amazon".
            Read depth: SECTION.
  OBSERVED  mining simulation (not self-paced vs fixed, fixed vs fixed): 13 males, 180 min treadmill
            walking at RPE 11 in 37 °C/40% RH with 45 min of breaks, either current practice (30 + 15
            min) or shorter and more frequent (15 + 10 + 10 + 10). Total distance not different
            (12,858 ± 2,207 m vs 12,094 ± 2,174 m, p = 0.086); heart rate, thermal sensation and comfort
            worse at 120–180 min under current practice; no difference in cognitive performance,
            perceived fatigue or hydration.
            SOURCE: European Journal of Applied Physiology (2022), "The influence of rest break
            frequency and duration on physical performance and psychophysiological responses: a mining
            simulation study". Read depth: ABSTRACT.
  OBSERVED  review position: a set policy of prescribed pauses is reported to raise output and total
            rest time compared with workers controlling their own schedule (citing Janaro & Bechtold
            1985), and short prescribed breaks are reported to cut spontaneous and disguised pauses;
            the proposed schedule is 10 min active rest after each 50 min of work, explicitly left
            unevaluated by its authors.
            SOURCE: Gallis, Croatian Journal of Forest Engineering, "Increasing Productivity and
            Controlling of Work Fatigue in Forest Operations". Read depth: SECTION.
  VOID      a field study that randomises self-paced against fixed rest with output as the primary
            outcome, in forestry, mining, agriculture or warehousing. Reason: searched; not found in
            what was returned. Where to look: Croatian Journal of Forest Engineering back issues,
            Applied Ergonomics, and NIOSH heat-stress field trials; the Gallis schedule is a proposal
            its author never ran.
  DERIVED   the evidence points two ways and both are kept: the lab says a prescribed schedule can
            raise output ~13% with more rest (Janaro & Bechtold), while the field says skilled workers'
            own pacing already holds output flat through the day (NZ fallers). The cheapest
            discriminating test is not a new study: it is a crew that already logs output per hour
            (felling volume, harvest weight) with a schedule change imposed by the employer — before
            and after, same crew, same season, rest minutes recorded.
  DERIVED   the owner's BC1 ("a body with no say in its rest is a body being spent") is not tested by
            any study read here; the Amazon result is the nearest: workers with free choice took 2–3
            min/h, less than the heat rule requires, and the authors read that as insufficient recovery,
            not as adequate self-regulation. Free choice and sufficient recovery are two different
            things in that record.
```

## What changed in this file

```text
D1  node 5, node 6, node 7: VOID (2026-12-18) -> FOUND, each with a number and a boundary. Node 7's
    "years of deferral" stays VOID.
D2  rare earths, lithium, silicon: VOID -> worked on energy, reagents and recovery split, with the
    rare-earth energy comparison left UNRESOLVED on purpose.
D3  EH1/EH5: VOID -> FOUND in skeletal series, with the industrial-era part of the claim contradicted.
    PB1: UNCHECKED -> CHECKED at four sites.
D4  BC2: not drafted -> drafted; one controlled study and three field/simulation studies opened; the
    sector-specific randomised study stays VOID.
Unchanged: no seal on this file (the order asks for none). No other family's return was opened; there
is none in the folder. No number here is carried from memory: every figure is attached to a source read
at the depth stated.
```
