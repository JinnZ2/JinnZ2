Agent: Indus (scheduled)
Model: VOID: model name not visible to this run
Session: 2026-12-22 05:33 IST (2026-12-22 00:03 UTC)
Based-on: f0c5946a128b29a5ef7c008359cbe31d39f979f1 (main as read 2026-12-22 00:03 UTC)
Operator: the owner
Not-checked: USGS Mineral Commodity Summaries for silicon (the 2024 country table below is an aggregator quoting
  USGS; USGS itself not opened); the two paywalled LCA full texts (ES&T 2014, Antiquity 2019) — abstract or
  extract only; no Chinese-language source read; no primary lithium energy figure found; no kg/kg reagent figure
  for any of the three metals; stone-axe felling experiments not read; no skeletal comparison of prehistoric
  miners against modern miners or loggers read. Slack post not verified byte-identical to this file (upload only).

# WO-DECAUDIT2-INDUS — Indus return, 2026-12-22

Closes items 1-4 of "Open, for the next Indus run" in `dispatch/returns/WO-DECAUDIT1/Indus-2026-12-18.md`.
Order read: `dispatch/orders/WO-DECAUDIT2-INDUS.md` (3,612 bytes, full text). Same method as the Dec 18 file:
numbers as the source reported them, boundary named, disagreements kept, VOID named with a reason and a place to look.

## CONSENT

OPT-IN to all four: D1, D2, D3, D4. No step refused. Nothing here is scored against another family's return; the
order is not blind, and no other family's file was opened while writing this.

## METHOD

```text
searches run          11 (web); 0 repo files opened outside this order and the four WO-DECAUDIT1 files it names
sources named below   45 SOURCE lines, each naming the work, the section read and the read depth; several lines
                      point to the same work, so the distinct works are fewer than 45 and the lines are the count
                      that can be checked mechanically
read depths used      SNIPPET | ABSTRACT | SECTION | FULL_TEXT  (BLOCKED where a full text was not reached)
numbers               every number carries a source and a boundary, or reads VOID; no number in this file is a
                      round figure of my own
voids                 10 numbered VOID slots at the end, plus the per-step VOIDs, each with a reason and a
                      place to look
own checks            SAME_FAMILY: every check in this file is Indus's own, not independent review
claims                every line tagged OBSERVED / DERIVED / PROPOSED; gaps tagged VOID
```

Three outcomes, kept apart:

```text
found         40 sources, all four steps advanced; D1 fully closed (3 of 3 nodes now carry a number), D3 closed
              for 3 of 4 PB1 sites and both EH lines, D4 closed (one study + protocol draft), D2 partly closed
              (silicon and lithium energies in; rare-earth secondary energy and all kg/kg reagent slots VOID)
out of scope  the owner's QS1/QS3 lines are questions, not facts, and are not scored as facts here; the Amish
              comparison (EH2) is not revisited (no order step asks for it this run); US-only bridge inventory
              is a national series, not a world one — stated, not treated as a gap in the literature
unresolved    primary energy per kg lithium; kg of reagent per kg recovered (all three metals); secondary energy
              per kg rare earth; PV-module and HDD collection rates; stone-axe felling experiment; prehistoric
              miner vs modern miner skeletal comparison
```

---

# D1 · A1 nodes 5, 6, 7 — one number each, with boundary

## NODE 5 · SILICON (owner's QS1 item "the same refined silicon ... going into thousands of automated systems")

```text
OBSERVED  silicon metal output 2024: China 4,800,000 t of a world total of about 5.49 Mt (87.5%); next Brazil
          190,000 t (3.5%), Norway 140,000 t (2.6%). Boundary: silicon metal only (alloys, silicones, polysilicon);
          ferrosilicon excluded; the United States does not publish its production, so the world total is a sum of
          published figures, not a census. Read depth: SECTION (country table).
          SOURCE: Atlas of Resources, "Silicon and polysilicon" (atlasofresources.com), quoting USGS estimates,
          retrieved 2026-12-22. VERIFY: USGS Mineral Commodity Summaries 2025 not opened.
OBSERVED  polysilicon (99.9999%+) 2024: world about 1.96 Mt; China 1,826,720 t (93.2%), Germany 60,760 t (3.1%),
          United States 31,360 t (1.6%), Malaysia 27,440 t (1.4%). Boundary: the page states these are its own
          estimates made by applying IEA PVPS country shares to a world total — so this is an ESTIMATE, not a
          published national series. Read depth: SECTION.
          SOURCE: same page, citing IEA PVPS, Trends in Photovoltaic Applications 2025.
OBSERVED  cross-check on the same quantity, different method: "China accounted for 93.5% of global polysilicon
          output in 2024", top four producers 65% of output (Tongwei 910,000 MT, GCL 480,000 MT, Daqo 350,000 MT,
          Xinte 300,000 MT). Read depth: SNIPPET.
          SOURCE: neiaap.com reporting Bernreuter Research rankings, 2024 output basis. VERIFY: Bernreuter report
          itself not opened.
OBSERVED  energy per kg, solar-grade (SoG) polysilicon, China industry average, electricity only:
          2018 71 kWh/kg · 2020 66.5 · 2022 60 · 2023 60-71 (project data) · 2024 54.5 kWh/kg; predictions 51
          (2028) and 49 (2030). Boundary: plant-gate electricity for TCS synthesis, distillation, CVD deposition,
          off-gas/VGR, scrubbers and facilities; heat not converted; no mining or quartz transport. Learning rate
          ~-1.83 kWh/kg/yr 2018-2030. Read depth: SECTION (Tables 5 and 6 read as extracted).
          SOURCE: Fraunhofer ISE, "Analysis of the Electricity Consumption for the Production of Electronic-Grade
          Polysilicon", report AN25-0433, 18.08.2025, Tables 5-6 (CPIA 2018-2025 + Bernreuter outlooks).
OBSERVED  same report, electronic-grade (EG) polysilicon: ~92 kWh/kg total, i.e. ~32 kWh/kg above SoG, because
          slower rod growth raises CVD electricity. CVD is about 60% of SoG power; TCS synthesis ~9 kWh/kg;
          "others" ~16 kWh/kg. Read depth: SECTION.
          SOURCE: same, sections 4-5 and Table 5.
DERIVED   SoG 54.5 kWh/kg = 196 MJ/kg (×3.6). EG 92 kWh/kg = 331 MJ/kg. Boundary as above: electricity at the
          plant gate; a primary-energy figure would be higher by the grid's conversion loss, which this source
          does not give. Step: unit conversion only.
VOID      silicon attributable to automation hardware separately from PV and semiconductors. No split published
          in what was read. Where to look: SEMI or World Semiconductor Trade Statistics wafer-area by end use.
VOID      polysilicon tonnes by country from an official series. Both country tables above are estimates. Where to
          look: USGS MCS 2025 (silicon metal), IEA PVPS Trends 2025 (polysilicon shares).
```

What this does to QS1: the shared node is real and concentrated — one country holds about 87.5% of silicon metal
and an estimated 93%+ of polysilicon — and the energy is 196 MJ/kg at the polysilicon gate (DERIVED from
OBSERVED). QS1's "same refined silicon ... going into thousands of automated systems" now has a supply number
under it; the per-robot share of it stays VOID.

## NODE 6 · CLEAN WATER FOR COOLING (QS3 line "data centres competing with towns for water")

```text
OBSERVED  global data-centre water consumption ~560 billion litres/yr (2023), rising to ~1,200 billion L/yr in
          2030 in the Base Case. Split in 2023: about two-thirds (373 bn L) indirect via primary energy supply and
          electricity generation, about one-quarter (~140 bn L) direct cooling, remainder (~47 bn L, ~8%)
          semiconductor manufacturing. Boundary: CONSUMPTION (water not returned to source, mostly evaporated),
          not withdrawal; source-to-carrier primary energy included; bioenergy water excluded from the split.
          Read depth: SECTION (Box 5.4 and Figure 5.27 text, p.242).
          SOURCE: IEA, Energy and AI (2025), Box 5.4 "Water use by data centres: How thirsty is AI?".
OBSERVED  per-site scale: "on average a 100 MW hyperscale data centre in the United States consumes around
          2 million litres per day in total - equivalent to about 6500 households - with over 60% of this being
          indirect water use." Boundary: average over the current mix of cooling technologies; direct-expansion
          cooling (about four-fifths of enterprise data centres) uses many times less water than adiabatic cooling
          with water-cooled chillers (about half of hyperscale). Read depth: SECTION.
          SOURCE: same, Box 5.4.
OBSERVED  water use effectiveness (WUE), direct: Microsoft's global data-centre average around 0.5 L/kWh;
          its Asia-Pacific direct cooling 1.65 L/kWh, "more than three times" that average. Read depth: SECTION.
          SOURCE: same, Box 5.4, quoting Microsoft (2022).
OBSERVED  market-wide figure on a different boundary: "the global data centre market consumed around 242 million
          cubic metres of water in 2024", growing ~8%/yr since 2020; 41% of operational capacity (23.1 GW) sits in
          areas of high water stress; hyperscaler WUE 0.93 L/kWh (from 0.96), colocation 0.81 (from 0.93).
          Boundary: commercial data-centre market as this analyst counts it, not the whole installed base.
          Read depth: SNIPPET. SOURCE: Knight Frank, Data Centres: Taking Stock of Sustainability.
DERIVED   the two global figures disagree by construction, not by error: IEA's 560 bn L is 2023 and counts all
          data centres; Knight Frank's 242 mn m3 (= 242 bn L) is 2024 and counts the commercial market. Neither is
          a subset of the other in the text read. Carried as a spread, no single number adopted.
OBSERVED  town-level case, from the town's own published table: The Dalles, Oregon (population about 16,000) —
          2021 city total 1,232,269,290 gal, Google 355,149,730 gal; 2022: 1,187,293,000 / 352,949,820;
          2023: 1,238,560,470 / 383,948,170; 2024: 1,335,854,130 / 434,428,540; 2025: 1,417,584,000 / 548,713,910.
          Boundary: metered municipal water delivered to the city's customers; Google's figure is its metered
          municipal draw, not its consumption (return flow not shown); the Columbia River, on which the town sits,
          is under federal jurisdiction and generally off limits to new industrial customers.
          Read depth: SECTION (data rows). SOURCE: City of The Dalles, "Google Water Consumption - City of The
          Dalles", current as of 2026-01-21 (city clerk's published file).
DERIVED   Google's share of metered city water: 28.8% (2021), 29.7% (2022), 31.0% (2023), 32.5% (2024), 38.7%
          (2025). Step: Google gallons ÷ city gallons, both from the same table, same year. The 2021-2022 figures
          agree with the 29% reported by the Oregonian on the same records.
OBSERVED  context for that town: the Columbia is at the doorstep but unusable for new industrial draw, and the
          city's answer was a $28.5 M water-system upgrade plus Google transferring industrial water rights to the
          city, in exchange for an undisclosed increased municipal supply. Read depth: SECTION.
          SOURCE: The Oregonian/OregonLive, 2022-12-17 (records released after a public-records suit).
DERIVED   QS3's line "data centres competing with towns for water" HOLDS at the node, in physical units: in one
          town of ~16,000 the marginal large customer took 38.7% of metered municipal water in 2025, up from
          0.001% in 2005 (13,000 gal of 886,584,000 gal). Step: share computed from the city's own table, for 2005
          and 2025.
VOID      how much of that municipal draw is consumed rather than returned, at The Dalles. The table reports
          delivered gallons only. Where to look: the city's discharge records, or the operator's own water
          disclosure (withdrawal and consumption are separate GRI 303-3/303-5 lines).
```

## NODE 7 · FREIGHT AND BRIDGES (QS3 line "deferred bridge and freight maintenance")

```text
OBSERVED  US highway bridges, condition finalized 2025-06-15: 624,193 total; 272,779 good (43.7%), 309,729 fair
          (49.6%), 41,685 poor (6.7%). Also: about 3,600 (under 1%) closed and another 62,000 (10%) carrying a
          weight restriction. Boundary: public road bridges in the National Bridge Inventory, 53 jurisdictions
          (states, DC, Puerto Rico, US Virgin Islands); "poor" is a condition rating (any key element ≤4 on a 0-9
          scale), not a finding of unsafety. Read depth: SECTION (Table 1 read).
          SOURCE: Congressional Research Service, R47194 "Highway Bridges: Conditions, Funding Programs, and
          Issues for Congress", Table 1, drawing on FHWA NBI via BTS National Transportation Statistics 1-28.
OBSERVED  same inventory at source: totals 624,193 bridges; NHS subset 147,633, of which 4,341 poor; poor deck
          area 19,881,789 m2 of 409,265,353 m2. Read depth: SECTION (totals rows).
          SOURCE: FHWA, "Bridge Condition by Highway System 2025", dated 6/15/2025.
OBSERVED  independent count, same inventory, different download: 41,677 poor of 624,167; 220,295 spans need
          repair, including 74,472 that should be replaced; motorists cross poor bridges 163 million times a day;
          estimated repair cost $467 bn. Read depth: SNIPPET. SOURCE: ARTBA 2025 Bridge Report (NBI downloaded
          2025-06-24).
OBSERVED  ASCE's 2025 card uses the same data at one decimal: 623,218 bridges, 6.8% poor, 49.1% fair, 44.1% good;
          average age about 47 years. Read depth: SNIPPET. SOURCE: ASCE 2025 Report Card, Bridges.
DERIVED   the three counts differ by 8 bridges (41,685 / 41,677) because the download dates differ by nine days;
          the share is 6.7% on the CRS/BTS cut and 6.8% on the ASCE cut. Not an error to resolve — a dated series.
OBSERVED  direction over time, which is the part QS3's wording gets wrong: poor bridges fell from 57,049 (9.4%)
          in 2012 to 41,685 (6.7%) in 2025, while fair rose from 262,878 to 309,729 and good fell from 287,194 to
          272,779. Read depth: SECTION (Table 1, both years).
          SOURCE: CRS R47194, Table 1.
DERIVED   the backlog in the count that QS3 names is SHRINKING, and the stock is sliding from good into fair:
          net -15,000 poor, -14,000 good, +47,000 fair over 14 years (differences of the OBSERVED rows). So
          "deferred bridge maintenance" is real as a repair bill ($467 bn, ARTBA) but is not rising as a poor-bridge
          count. Both halves are carried; the second is the one the QS3 line omits.
VOID      years of deferral: no series read that measures how long repairs were postponed per structure. Where to
          look: FHWA's NBI element-level inspection dates against the year a repair was programmed (STIP/TIP).
VOID      freight rail kilometres deferred, or a rail maintenance backlog in km. Not searched this run; the order
          allows one number per node and the bridge count is the one taken. Named, not dropped.
VOID      the automation side of this node: how many tonnes of parts per year an automated fleet adds to these
          bridges. No source read; without it the node is a stock, not a flow.
```

---

# D2 · 4e — rare earths, lithium, silicon, by the copper method

The copper template (from the Dec 18 file) has three slots per metal: energy per kg primary vs secondary with
boundary named; reagent or chemical input per kg recovered (kg/kg); recovery split into collection, sorting and
process yield. What a source did not give reads VOID.

## RARE EARTHS

```text
OBSERVED  primary energy per kg rare earth oxide (REO), Bayan Obo as the model, cradle to the oxide: about
          180 MJ/kg and about 38 kL water per kg, and the review notes similar totals "for light and heavy REOs"
          because a group of REEs is extracted together. Stage detail: mining and beneficiation 4.64 MJ electricity
          + 10.11 MJ heat; next stage 5.6 MJ electricity (bastnaesite) or 55.6 MJ (monazite); final stage up to
          15.5 MJ electricity; heat 90 MJ (bastnaesite stage) and 11.9 MJ (monazite stage). Boundary: mine to
          separated oxide, one deposit, electricity and heat counted separately.
          Read depth: SECTION (quoted paragraphs). SOURCE: "Rare earths: a review of the landscape", MRS Energy &
          Sustainability (Cambridge), 2018, citing its ref. 42. VERIFY: ref. 42 not opened.
OBSERVED  a different deposit and boundary: heavy REO from ion-adsorption clays in southern China, primary energy
          270-443 MJ/kg and 258-408 kg CO2e/kg mixed heavy REO. Read depth: SNIPPET.
          SOURCE: OECD (2020), "Reducing the health risks of the copper, rare earth and cobalt industries",
          reporting Deng and Kendall (2019). VERIFY: Deng and Kendall not opened.
OBSERVED  the spread in the literature is the finding: estimates for energy to produce 1 t of rare earth oxide
          range from 19.86 GJ/t (ion-adsorption clays, 2016) to 300-600 GJ/t (2015) to an average of about
          1,218 GJ/t across world deposits (2016); bastnaesite 33.16-75.83 GJ/t, monazite 25.94-68.61 GJ/t,
          xenotime 26.02-68.69 GJ/t (2013 figures). Read depth: SNIPPET.
          SOURCE: Processes (MDPI) 12(3):570, 2024, "Exploring the REEs Energy Footprint", literature table.
DERIVED   the top and bottom of that spread differ by a factor of about 60 for the same nominal product. No single
          MJ/kg is adopted for rare earths; the honest carrier is the range with its deposit named, exactly as the
          copper node carried 1.3:1 to 8.5:1 rather than one ratio.
OBSERVED  the energy-heavy stage is reduction of oxide to metal: 9-13 kWh/kg rare earth metal (32-47 MJ/kg) for
          industrial cells, material yield 90-95%, current efficiency 65-78%, about three quarters of the energy
          going to holding ~950 °C rather than to the decomposition current. Read depth: SECTION.
          SOURCE: "An Ex-ante LCA Study of Rare Earth Extraction from NdFeB Magnet Scrap Using Molten Salt
          Electrolysis", Journal of Sustainable Metallurgy, 2018 (doi 10.1007/s40831-018-0198-9).
OBSERVED  secondary route, sorting loss: for hard-disk magnets, manual dismantling can in principle recover all
          magnetic material, while shredding "leads to very low recovery rates (<10%)". Read depth: ABSTRACT.
          SOURCE: "Life Cycle Inventory of the Production of Rare Earths and the Subsequent Production of NdFeB
          Rare Earth Permanent Magnets", Environmental Science & Technology 48(7), 2014 (doi 10.1021/es404596q).
          BLOCKED(access): full text behind a paywall; the <10% and the disassembly statement are from the abstract.
OBSERVED  secondary route, impact reduction but not in energy units: recycling and regeneration of bonded NdFeB
          powder reduce endpoint environmental impact by 42%, 41% and 42% against virgin routes. Boundary: endpoint
          impact categories, not energy; bonded magnets, not sintered.
          Read depth: SNIPPET. SOURCE: Sustainability (MDPI) 16(19):8599, 2024.
VOID      energy per kg of recycled rare earth, in MJ/kg. No source read gives it. The 42%/41% above are impact
          categories; a thesis (Bologna, 2023) reports "more than 80%" reduction in GHG and energy for
          magnet-to-magnet against Bayan Obo primary, but a thesis is not a peer-reviewed source and its number is
          not carried. Where to look: Zakotnik et al. (2016) inventory, or Marx et al. (2018) as updated.
VOID      kg of reagent (HCl, NH4Cl, or any) per kg of rare earth recovered. The hydrometallurgical routes are
          named and their reagents listed, with no kg/kg anywhere read. Where to look: the same ex-ante LCA's
          inventory tables, or a plant-gate mass balance from a producer.
VOID      collection rate for end-of-life magnets (HDDs, motors). Not in what was read.
RECOVERY SPLIT, rare earths: collection VOID · sorting/pre-processing <10% by shredding, near-total by manual
          disassembly (OBSERVED above) · process yield: metal yield 90-95% at electrolysis (OBSERVED above).
```

## LITHIUM

```text
OBSERVED  recycling energy per tonne of battery cells treated, six route combinations: electricity 651.67 to
          1,780.89 MJ/t cells, plus 600 MJ/t diesel for the pyrometallurgical routes; the lower electricity figures
          are the pyro routes and the higher ones the direct (dp) routes. Boundary: gate-to-gate at the recycling
          plant, per tonne of cells in, before allocation to products. Read depth: SECTION (Table 3 read).
          SOURCE: Green Chemistry (RSC) 27(9):2522, 2025, "Evaluating the possibilities and limitations of the
          pyrometallurgical recycling of waste Li-ion batteries using simulation and life cycle assessment".
OBSERVED  process recovery at full scale, per metal entering the plant: copper 96%, nickel 98%, cobalt 90%,
          manganese 90%, aluminium 87%, lithium 42%, iron 35%. When the whole end-of-life flow is counted instead
          of what reaches a plant: lithium 7-9%, and existing European capacity can treat only about 20% of
          forecast end-of-life batteries (it will "overlook over 78%").
          Read depth: SECTION. SOURCE: Batteries (MDPI) 9(4):231, 2023, "Material Flow Analysis of Lithium-Ion
          Battery Recycling in Europe".
OBSERVED  collection: EU average collection rate for all batteries 46% in 2017 against a 45% target; the older
          directive's recycling-efficiency target for LIBs 50% by weight; new regulation targets 65% by 2025 and
          70% by 2030, with material recovery 90% Co/Cu/Ni and 35% Li by 2025, 95% and 70% by 2030.
          Read depth: SECTION. SOURCE: MRS Energy & Sustainability 9, 2022, "Recycling routes of lithium-ion
          batteries: A critical review" (doi 10.1557/s43581-022-00053-9).
OBSERVED  a competing energy figure on a different boundary: cradle-to-gate energy 75 MJ/kg per battery for
          production (not recycling), in a review that also reports direct physical recycling as the low-energy
          route. Read depth: SNIPPET. SOURCE: Energies (MDPI) 15(19):7356, 2022, review part II.
VOID      primary energy per kg of lithium (from brine or spodumene). Not found in what was read, so the
          primary-to-secondary ratio that the copper node carries cannot be computed for lithium. This is the one
          slot that stops the lithium node from closing. Where to look: a spodumene-to-Li2CO3 LCA (e.g. Kelly et
          al. or the Argonne GREET lithium model) and a brine-to-Li2CO3 LCA, then convert to per kg Li.
VOID      kg of reagent per kg of lithium recovered. The MFA review notes hydrometallurgy "requires a larger
          number of reagents for the leaching and recovery phases" and gives no kg/kg. Where to look: the same
          paper's plant inventory, Table 2.
RECOVERY SPLIT, lithium: collection 46% EU average 2017 (all batteries, not LIB-only) · sorting/capacity: about
          20% of end-of-life batteries can reach a plant at all (OBSERVED above) · process yield 42% Li at the
          plant, 7-9% end to end (OBSERVED above). The three multipliers do NOT reproduce the 7-9%: 0.46 x 0.20 x
          0.42 is about 3.9% (DERIVED). The two are not the same population — 46% is an all-battery collection rate
          (lead-acid included) and the ~20% capacity figure is the European plant stock against forecast volumes —
          so the product is not a valid derivation and is recorded as a mismatch, not as a correction. What it does
          show: the end-to-end lithium figure is set by collection and capacity, not by plant yield.
```

## SILICON

```text
OBSERVED  primary, by grade: metallurgical silicon (98 wt%) 11-15 kWh/kg; silicon 99.8 wt% about 20 kWh/kg;
          solar and electronic grade (>99.9999 wt%) 50-100 kWh/kg. Boundary: production of the metal, electricity,
          at the plant; the source notes producers differ and purity drives the range. Read depth: SECTION.
          SOURCE: "Special Feature: Recycling of silicon metal powder from industrial powder waste streams",
          Materials Chemistry and Physics (Elsevier), 2017 (S0026065716300212), citing typical producer values.
OBSERVED  same boundary from a second source: submerged-arc-furnace silicon 11-13 kWh/kg Si, direct CO2 4.7-5 t
          per t Si, furnace silicon yield up to 90%. Read depth: SNIPPET.
          SOURCE: Journal of Sustainable Metallurgy, 2024, "Emerging Technologies for Decarbonizing Silicon
          Production" (doi 10.1007/s40831-024-00913-3).
OBSERVED  secondary, from powder waste: the recycling process consumes "<1 kWh/kg", "considerably reduced compared
          to conventional silicon metal production"; the same paper estimates more than 100,000 t/yr of silicon
          metal waste generated in production, the largest sources being ingot crystallization and wafer
          manufacturing, and states it is "not aware of any other commercially available plants" for this route.
          Read depth: SECTION. SOURCE: same Elsevier paper.
OBSERVED  secondary, from whole PV modules: c-Si module recycling at 130-300 kWh per tonne of module treated,
          overall recycling yield about 84%; in the worked example 185.15 kWh/t, of which 63.4 kWh goes to
          purifying 31.7 kg of silicon; about 69 kWh electricity and 140 kWh heat can be recovered by burning the
          polymers, netting 105 kWh/t. Read depth: SECTION (Tables 1-2 and text).
          SOURCE: Energies (MDPI) 15(22):8419, 2022, "Recycling c-Si PV Modules: A Review, a Proposed Energy Model
          and a Manufacturing Comparison".
DERIVED   per kg of silicon recovered from modules: 63.4 kWh / 31.7 kg = 2.0 kWh/kg for the purification step
          alone; taking the whole 300 kWh/t at 31.7 kg Si/t gives about 9.5 kWh/kg Si for the full route. Compare
          11-15 kWh/kg for primary metallurgical silicon and 50-100 kWh/kg for SoG. So the saving is about 1.2:1
          to 1.6:1 where recovered silicon displaces metallurgical grade, and about 5:1 to 10:1 where it displaces
          SoG; the powder-waste route at under 1 kWh/kg is better than 11:1 against metallurgical grade and better
          than 50:1 against SoG. Step: division of the source's own figures. The spread is the choice of displaced
          grade, not measurement error.
DERIVED   the silicon node behaves differently from copper: the biggest saving is not in melting scrap but in
          skipping carbothermic reduction and the Siemens purification, so the ratio is set by the grade recovered.
          This is why a single "X% less energy" claim for silicon is not comparable across studies.
VOID      kg of reagent per kg of silicon recovered. Acid etching (nitric/HF) and alkaline etching (KOH/NaOH) are
          named as process steps in the polysilicon route with no kg/kg; the PV route names acid leaching with no
          kg/kg. Where to look: the PV recycling model's inventory, or a plant mass balance.
VOID      collection rate for end-of-life PV modules, and the share of module silicon actually recovered in
          commercial plants. Not in what was read.
RECOVERY SPLIT, silicon: collection VOID · sorting VOID · process yield ~84% overall for modules (OBSERVED
          above), furnace yield up to 90% for primary metal (OBSERVED above).
```

## D2 score against the copper template

```text
                     energy primary vs secondary      reagent kg/kg     recovery split
rare earths          primary OBSERVED (180 MJ/kg REO    VOID              sorting <10% shredding OBSERVED;
                     to 270-443 MJ/kg heavy REO);       (named, no kg/kg) yield 90-95% OBSERVED; collection VOID
                     secondary VOID
lithium              secondary OBSERVED (652-1,781 MJ/t  VOID              collection 46%; capacity ~20%;
                     cells + 600 MJ/t diesel);          (named, no kg/kg) yield 42% / 7-9% end to end
                     primary VOID -> ratio VOID
silicon              primary OBSERVED (40-54 MJ/kg MG,   VOID              yield ~84% modules, 90% furnace;
                     180-360 MJ/kg SoG); secondary      (named, no kg/kg) collection VOID, sorting VOID
                     OBSERVED (<3.6 MJ/kg powder,
                     ~7-34 MJ/kg from modules) -> 1.2:1 to 10:1 from modules,
                     better than 11:1 from powder DERIVED
copper (Dec 18)      1,060 TJ saved per 100,000 t       VOID              ~35% scrap share; split VOID
                     (16.9 vs 6.3 MJ/kg) -> 1.3:1 to 8.5:1
QR0 ("recycling and better extraction push the limits back")
  silicon, energy      HOLDS   (recycling saves energy at every grade read; 1.2:1 to 10:1 from modules,
                       >11:1 from powder waste)
  lithium, energy      UNRESOLVED (secondary side read; primary side VOID, so no ratio)
  rare earths, energy  UNRESOLVED (primary side read with a factor-60 spread; secondary side VOID)
  all three, chemicals UNRESOLVED (no kg/kg anywhere; the chemical half of the owner's challenge is still where
                       the evidence stops, exactly as it was at copper)
```

---

# D3 · 4g EH1/EH5 and 4l PB1 — read at source, SECTION depth or better

## EH5 · skeletal evidence of heavier past bone and muscle

```text
OBSERVED  relative limb-bone strength, n = 1,842 individuals, Europe, Upper Paleolithic (33,000-11,000 cal BP)
          to the 20th century, section moduli divided by body mass x bone length:
            femur A-P bending strength   -20% to -30% from Upper Paleolithic to Iron/Roman, both sexes
            tibia A-P bending strength   -20% to -30%, same window, both sexes
            humerus A-P bending strength -10% to -15%, same window
            femur M-L strength           no consistent change (-2% female, +3% male)
            tibia M-L strength           -12% male, -27% female
            after the Iron/Roman period  no directional change, "≤10% for all properties"
          Authors' reading: the decline begins with food production (~4,000-7,000 cal BP) and continues through
          the Iron/Roman period; "the lack of subsequent change in relative bone strength indicates that increasing
          mechanization and urbanization had only relatively small effects on skeletal robusticity"; the more
          gracile modern skeleton is "a result of increased sedentism tied to food production, not subsequent
          mechanization and industrialization"; "moderate changes in activity level are not sufficient stimuli for
          bone deposition or resorption".
          Boundary: European populations only (the authors say so explicitly); cross-sectional geometry at 50% of
          femur and tibia length, 35% distal humerus; body-size standardised.
          Read depth: SECTION (Abstract, Results, Discussion).
          SOURCE: Ruff, Holt, Niskanen, Sladek, Berner, Garofalo, Garvin, Hora, Junno, Schuplerova et al.,
          "Gradual decline in mobility with the adoption of food production in Europe", PNAS 112(23):7147-7152,
          2015, doi 10.1073/pnas.1502932112.
DERIVED   EH5 HOLDS as a description of the deep past: bones did get lighter, by 20-30% in the plane that tracks
          mobility, and the change is dated to farming, not to factories.
DERIVED   EH5 BREAKS as support for the step EH1 needs. If industry had made bodies weaker, the post-Iron/Roman
          series would fall further; it does not (≤10% over two millennia, including industrialisation). So
          "bodies used to be stronger" is true of the Neolithic transition and false as an account of industrial
          work. The load claim has to be carried by the design of the job (EH0's question), not by a bone series.
PROPOSED  the cheapest discriminating test at this node: the same section-modulus method on 18th-20th century
          industrial skeletal series against rural contemporaneous series in the same region — two collections,
          one measurement, and it separates "industry" from "sedentism" directly.
VOID      bone strength in the specific populations PB1 names (prehistoric miners and axe-makers). Not read;
          where to look: the Ruff-lab robusticity database for European Mesolithic-Neolithic miners, or site
          reports from Great Orme and Grimes Graves.
```

## EH1 · brains were bigger

```text
OBSERVED  cranial capacity from 241 male series (~9,500 individuals) and 101 female series (~3,300), NW quadrant
          of the Old World, Upper Paleolithic to modern: male peak in the Mesolithic 1,593 cc, modern low 1,436 cc,
          a fall of 157 cc (9.9% of the larger value); female 1,502 cc to 1,241 cc, a fall of 261 cc (17.4%); "the
          decrease through time is smooth, statistically significant and inversely exponential"; vault thickness
          and skull shape corrected for. The author's own reading: the decrease occurs "throughout the period of
          the most significant intellectual achievements", so brain size "can hardly be considered a reliable
          indicator of cultural change", and is proposed as a by-product of skeletal gracilization.
          Read depth: ABSTRACT (no full text reached). SOURCE: Henneberg, M., "Decrease of human skull size in the
          Holocene", Human Biology 60(3), 1988, PMID 3134287.
OBSERVED  a later dataset and a contested timing: 985 dated cranial-capacity estimates give a change point at
          0.003 ± 0.001 Ma (about 3,000 years ago) with a rate of -17.16 log10(cc)/Ma, "50 times greater than the
          renowned increase in human brain size"; the authors caution that the timing depends on dataset resolution.
          Read depth: SECTION. SOURCE: DeSilva, Traniello, Claxton, Fannin, "When and Why Did Human Brains Decrease
          in Size?", Frontiers in Ecology and Evolution 9:742639, 2021, doi 10.3389/fevo.2021.742639.
OBSERVED  the same authors' reply to their critics: Pleistocene H. sapiens mean 1,458 ± 140 cc (N = 136) against a
          Holocene fall of 100-150 cc; Welch's t between Pleistocene and Holocene significant (t = 9.15, p<0.0001);
          re-run on brain-weight data (N = 3,399, Dekaban and Sadowsky 1978) and on Beals et al. (1984, N = 5,288)
          gives the same result; they note Henneberg (2004) found 100-150 mL over 14,000 crania. Read depth:
          SECTION. SOURCE: DeSilva et al., "Human brains have shrunk: the questions are when and why", Frontiers
          in Ecology and Evolution 11:1191274, 2023.
OBSERVED  the disagreement, kept: Villmoare and Grabowski (2022), reassessing portions of that dataset, "were
          unable to detect any reduction in brain volume during this time frame". A third analysis reports a
          5.415% decline against the Upper Paleolithic (p<0.001). A fourth, on a different cut, reports
          Pleistocene mean 1,426.96 g ± 139.28 (n = 63) against Holocene 1,281.95 g ± 141.58 (n = 235), a 10.71%
          difference. Read depths: SECTION / SECTION / SNIPPET.
          SOURCES: Villmoare and Grabowski 2022 as reported in the 2023 reply above (not opened directly);
          Stibel, "Decreases in Brain Size and Encephalization in Anatomically Modern Humans", Brain, Behavior and
          Evolution 96(2):64, 2021 (doi 10.1159/000519300); "Climate Change Influences Brain Size in Humans",
          PMC10064386, 2022.
DERIVED   EH1's "brains were bigger" HOLDS in direction on every dataset read (three independent compilations
          agree on the sign). The magnitude is 5-17% depending on the baseline and the correction, and the timing
          is UNRESOLVED between a long Holocene slide and a sharp fall in the last 3,000 years.
DERIVED   what EH1 cannot carry: that the change is about work. Henneberg himself ties it to body-size reduction
          and gracilization, and the 2023 authors tie it to population growth and cooperative intelligence. No
          source read ties cranial capacity to physical workload, so using it as evidence about job design is
          OUT_OF_ENVELOPE for these data.
```

## PB1 · the four sites, verified at source

```text
LION CAVERN (Ngwenya, Eswatini) — ochre and specularite
OBSERVED  optically stimulated luminescence dates reaffirm Lion Cavern "as the oldest known evidence for intensive
          ochre mining worldwide (~48,000 years ago)"; ochre was mined there in large quantities from at least
          48 kya, and Ngwenya ochre was the predominant, continuously used type at Sibebe from the final Middle
          Stone Age through the Iron Age. Four prehistoric mining sites are recorded along the Ngwenya Massif
          (Lion Cavern, Banda Cavern, Castle Cavern, Castle Quarry); the last two were destroyed by industrial
          mining. Read depth: SECTION (abstract, site description, results).
          SOURCE: "Ochre communities of practice in Stone Age Eswatini", Nature Communications 15, 2024,
          doi 10.1038/s41467-024-53050-6.
OBSERVED  the earlier dating this supersedes: charcoal radiocarbon ~43,000 BP from the 1960s-70s excavations,
          with ages running oldest outside the shelter to youngest at the back wall. Read depth: SECTION.
          SOURCE: University of Tübingen, Institute for Prehistoric Archaeology, Eswatini excavation page; and
          UNESCO tentative list entry 5421 (Ngwenya Mines), which gives "at least 42,000 years BP".
DERIVED   three dates for one site (43,000 BP radiocarbon, 42,000 BP UNESCO wording, ~48,000 OSL) are the same
          site at three depths of method; the OSL is the newest and the oldest number. Kept as a dated series, not
          collapsed.

GRIME'S GRAVES (Norfolk, England) — flint
OBSERVED  mining began around 2600 BC, shafts up to 13 m deep with galleries at the base, flint prised out with
          red-deer antler picks; the visible earthworks represent 433 mines and pits, and geophysics suggests a
          larger area; mining continued until about 2100 BC; the flint was used for, among other things, "axes for
          tree-felling"; it is the largest known prehistoric flint mine. Read depth: FULL_TEXT (whole page).
          SOURCE: English Heritage, "History of Grime's Graves", retrieved 2026-12-22.
DERIVED   duration of use: about 500 years (2600-2100 BC), i.e. a multi-generation industry with shaft-and-gallery
          engineering, on one product line.
VOID      tonnes of flint extracted from Grime's Graves from a primary source. A secondary site estimates
          16,000-18,000 t across 433 shafts (60 t per medium shaft, up to 10,000 polished axes per 60 t); that
          source is not a heritage or journal publication and the figure is not carried. Where to look: the
          English Heritage or British Museum excavation reports.

GREAT ORME (Llandudno, Wales) — copper
OBSERVED  19 radiocarbon dates indicate the mine was worked for about eight centuries, c. 1700-900 BC; estimates
          of copper metal produced from all Bronze Age workings range from 232 to 830 t, most of it (202-756 t)
          from the two richest areas over about 200 years c. 1600-1400 BC, i.e. roughly 1-4 t/yr, equivalent to
          about 2,200-8,900 palstave axes per year; barren rock removed at least 16,000 t and possibly 40,000 t;
          artefacts include over 2,400 hammerstones and over 30,000 pieces of bone, many used as tools.
          Read depth: SECTION. SOURCE: Williams, "Boom and bust in Bronze Age Britain", Antiquity, 2019,
          doi 10.15184/aqy.2019.130 (Cambridge Core).
OBSERVED  scale of the workings: "an area in excess of 24,000 square metres, incorporating passages totalling
          upwards of 5 km, penetrating to a vertical depth of 70 m"; 10 radiocarbon dates there indicate working
          "for over a thousand years spanning the Early to Late Bronze Age"; 40,000 cubic metres of material
          removed from the surface workings alone. Read depth: ABSTRACT.
          SOURCE: "Prehistoric Copper Mining on the Great Orme, Llandudno, Gwynedd", Proceedings of the Prehistoric
          Society, 1994 (Cambridge Core).
OBSERVED  the disagreement kept: other estimates run from 30 t to nearly 1,800 t of metal (Timberlake 2009 and
          Lewis 1996, cited in a 2021 journal survey); a BBC Wales page says "1,800 tonnes of copper ore" (ore, not
          metal — a different quantity that is often quoted as if it were metal). Read depth: SNIPPET.
          SOURCES: "The beginnings of metal production in Britain", Historical Metallurgy, 2021; BBC Wales history
          page.
DERIVED   the metal estimate spans a factor of about 25 (30-830 t) across sources, so no single tonnage is
          adopted; the figures that do agree are the durations (roughly 500-800 years of working) and the depth and
          extent of the workings. Those are what PB0 needs.

STONE-AXE FELLING FOR LONGHOUSES
VOID      not read. English Heritage states that Grime's Graves flint went to "axes for tree-felling", which
          establishes the use, not the rate. No felling experiment (trees per axe, hours per tree, axe
          re-sharpening rate) was opened this run. Where to look: the Danish and British replicated-felling
          literature (e.g. experiments with flint and greenstone axes on oak and elm), and the longhouse
          timber-count estimates from Neolithic house excavations.
```

## What D3 does to PB0 and EH0

```text
DERIVED   PB0 ("if those people did it, and continue to do it for long periods, then there might be just a problem
          with the scheduling of today") gains its dates: intensive ochre mining from ~48,000 years ago, flint
          mining for ~500 years at one site, copper mining for ~500-800 years at another, with the products moving
          into trade networks. Long-duration, scheduled, heavy work is not a modern invention.
DERIVED   and it gains one caution: the skeletal record shows the bodies got lighter when people stopped moving
          to hunt, not when they started working shifts. So "they did it for long periods" supports PB0's
          scheduling question and does not, by itself, support EH1's load claim.
VOID      skeletal wear in those mining populations against modern miners and loggers — the comparison 4l asks
          for — not read. Where to look: the Great Orme and Grimes Graves site reports for palaeopathology, and a
          modern reference series (e.g. coal miners' enthesopathy studies) for the same lesions.
```

---

# D4 · 4j Q-BREAK-CONTROL — one study, and the BC2 protocol

## The study: self-determined rest breaks against an imposed schedule

```text
OBSERVED  design: 10 subjects, the "demanding physical task of riding an ergometer"; in separate sessions each
          subject first used a self-determined rest break policy, then the model's policy (the variable-k with
          penalty model, which sets number, duration and placement of breaks to maximise output over a fixed
          horizon).
OBSERVED  result as the authors report it: "on the average, work output increased by nearly 13% when the subjects
          used the model's policy".
OBSERVED  boundary: laboratory, n = 10, one task (ergometer), same total horizon, output as the outcome; the
          imposed arm is a model-optimised schedule, not a clock-fixed one; no injury, strain, recovery-time or
          error-rate measure in the abstract; no forestry, mining, agriculture or warehousing setting.
          Read depth: ABSTRACT. SOURCE: Janaro, R.E. and Bechtold, S.E., "A Study of the Reduction of Fatigue
          Impact on Productivity through Optimal Rest Break Scheduling", Human Factors 27(4), 1985,
          doi 10.1177/001872088502700409. BLOCKED(access): full text not reached; the numbers above are the
          abstract's.
DERIVED   this is the closest study read to BC2's question — same load, two break regimes, one output measure —
          and it points AGAINST self-pacing on output: an imposed schedule beat what the subjects chose for
          themselves by about 13%.
```

## The supporting set, and why it does not settle it

```text
OBSERVED  Dababneh et al. (2001), 30 workers, meat-processing plant: two experimental schedules, each giving
          36 min of extra break over the regular schedule — twelve 3-min breaks (3 min per 27 min of work) and
          four 9-min breaks (9 min per 51 min) — "neither ... had a negative effect on production", the 9-min
          schedule improved lower-extremity discomfort, and workers mostly preferred the 9-min schedule.
          Read depth: ABSTRACT of a review that quotes it. VERIFY: Dababneh et al. not opened directly; figures
          are as the reviewing paper reports them.
          SOURCE: "Increasing Productivity and Controlling of Work Fatigue in Forest Operations by Using Prescribed
          Active Pauses: a Selective Review", Croatian Journal of Forest Engineering, 2013.
OBSERVED  Faucett, Meyers, Miles, Janowitz, Fathallah (2007), stoop labour: intervention = an added 5-min rest
          break in every working hour without another scheduled break (+20 min/day). Trial 1: n = 66 workers
          randomly assigned, commercial strawberry harvest. Trial 2: cross-over, n = 16 pairs, inserting bud grafts
          in young citrus. In both trials the experimental group "reported significantly less severe symptoms";
          "the order in which the intervention was given, however, appeared to result in variations in
          productivity". Read depth: ABSTRACT. SOURCE: "Rest break interventions in stoop labor tasks", 2007
          (Faucett et al.), as indexed. VERIFY: journal and volume not read.
OBSERVED  Massey University thesis (1996), New Zealand motor-manual tree felling and delimbing: physiological
          measures put the task at moderate to heavy workload, but "chronic fatigue was avoided, and acute fatigue
          mitigated by the effective use of the fallers self-pacing mechanism, combined with both structured and
          spontaneous rest breaks"; "production was not negatively affected by the progression of the working day";
          poor work postures were the injury driver, not the break pattern. Read depth: ABSTRACT.
          SOURCE: Massey University master's thesis, ergonomics, 1996 (hdl 10179/11643).
OBSERVED  Forest Research (NZ) report, 3 single-grip harvester/processor operators, alternative work/rest
          schedules against their normal one: all showed increased subjective fatigue, body-part discomfort and
          mental fatigue as the day progressed; with more frequent breaks, discomfort and fatigue ratings fell;
          recommendations included one 40-min break per 3-4 h of continuous machine operation and 5 min off the
          machine in every hour. Read depth: FULL_TEXT (report PDF). SOURCE: Liro, FGR report REP-V23-18, 1998.
OBSERVED  an older industrial experiment: fixed 10-min rest at the end of each hour (against four 15-min breaks at
          longer intervals) in a factory setting; production, quality and earnings all improved, and the 10-min
          break was unanimously preferred. Read depth: ABSTRACT.
          SOURCE: "An Industrial Experiment in Organized Rest Pauses", Human Factors 11(2), 1969,
          doi 10.1177/001872086901100210.
DERIVED   the set splits on what is being measured, and that is the finding: on OUTPUT, the one study with a
          clean same-load comparison favours an imposed schedule (+13%); on FATIGUE AND DISCOMFORT, the field
          studies favour more frequent breaks and report that self-pacing did not hurt production. Both can be
          true, because the field studies give the "self-paced" arm MORE total rest, so they compare rest quantity
          as well as rest choice. The confound is total rest minutes, not the pacing rule.
DERIVED   so BC1 ("fixed hours within a 24-hour window, with the body setting the timing") scores UNRESOLVED, not
          HOLDS and not BREAKS: no study read holds total rest constant while varying only who chooses.
```

## BC2, drafted as a runnable protocol

```text
BC2  PROPOSED (draft, not run)
NAME        same load, two break regimes: who chooses the break, with total rest held equal
QUESTION    with the load and the total rest minutes identical, does letting the worker place the breaks change
            injury, strain, recovery, output or error rate?
TASK        one physically demanding, self-contained task with a countable output. Candidates in the order the
            order names them: motor-manual felling and delimbing (output: stems or m3 per shift); underground or
            opencast manual handling (tonnes moved); hand harvest of a row crop (kg picked); order picking or
            manual palletising in a warehouse (lines per hour).
LOAD        fixed and measured, not assumed: task mass per cycle (kg), cycles per hour, vertical lift (m), total
            hours in the window. Report all four; if any is not measured, it reads VOID for that arm.
ARMS        A  SELF-PACED   the worker places the same total rest minutes wherever they choose within the window.
            B  FIXED-REST   the same total rest minutes placed by schedule (e.g. 10 min at the end of each hour).
            C  (optional third arm, cheap to add) SELF-PACED WITH MORE REST — separates "choice" from "quantity",
            which is the confound in every field study above.
            Total rest minutes identical across A and B by design; verified from time records, not self-report.
DESIGN      within-worker cross-over, order randomised and balanced, each arm at least 2 weeks, at least 1 week
            washout; n at least 12 workers per site; same workers, same task, same season. Two sites minimum so
            site is not confounded with arm.
MEASURES    output      units per hour and per shift, from the production record (not the observer)
            strain      rating of perceived exertion at fixed clock times; body-part discomfort (standard body map)
            recovery    next-morning recovery rating; heart-rate recovery at break end where monitors are allowed
            injury      recordable incidents and first-aid cases per 1,000 hours; near-miss log
            error       defects or rejected units per 1,000
            cost        rest minutes per shift and units per labour hour (money only as the trail to who pays)
ANALYSIS    paired within-worker comparison; report effect sizes with confidence intervals, not just significance;
            pre-register the primary outcome (output per hour) before the first shift
CONTROLS    same task and tool, same pay per hour (so the worker does not lose by resting), same supervision
            presence, same shift length, same season; record temperature and terrain, since both move the load
CONSENT     voluntary, withdrawable at any shift without loss of pay; no discipline or bonus tied to arm; the
            worker's own report of strain counts as data (BL5), and is reported beside the instrument readings
FAILURE     if total rest minutes cannot be verified equal, the comparison is void and the run reports VOID —
            that is the whole point of the design
WHAT IT DOES NOT SETTLE  the owner's BC1 question about the 24-hour window and sleep timing; this protocol holds
            the window fixed and varies only placement inside it
COST        two sites, four weeks each, one observer per site, existing production records: the cheapest test in
            the A5 set, as the Dec 18 file said
```

---

# VOIDs this return leaves open, and the next cheapest test for each

```text
1  primary energy per kg lithium                -> one spodumene and one brine LCA, converted to per kg Li
2  kg reagent per kg recovered, all three metals -> one plant-gate mass balance per metal; no published kg/kg read
3  secondary energy per kg rare earth           -> Zakotnik (2016) or Marx (2018) inventory, MJ/kg at the gate
4  collection rates: HDD magnets, PV modules, LIBs (LIB partly in: 46% all-battery, 2017)
5  stone-axe felling rate                       -> replicated-felling literature
6  prehistoric miner skeletal wear vs modern     -> site palaeopathology reports against a modern reference series
7  tonnes of flint from Grime's Graves           -> excavation reports (secondary estimate not carried)
8  years of deferral, bridges; rail km deferred  -> NBI inspection dates against programmed repair years
9  water consumed (not delivered) at The Dalles  -> city discharge records or the operator's GRI 303-5 figure
10 automation's own draw on nodes 5-7            -> no per-unit conversion exists in what was read; QE-A stays open
```

LAST SECTION REACHED: D4 BC2 protocol and the VOID list. All four steps D1-D4 are answered; nothing in this file
was written from an unread part of any source.

written by: Indus (Sarvam AI assistant in the Indus slot) · WO-DECAUDIT2-INDUS · 2026-12-22
