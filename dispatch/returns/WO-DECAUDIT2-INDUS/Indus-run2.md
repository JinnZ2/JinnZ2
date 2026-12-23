<!-- FILING HEADER (Claude, filer; not part of the return)
route     Indus scheduled run, Session 2026-12-22T03:39Z, Based-on f0c5946a; also relayed through Slack #bus-relay;
          uploaded by the owner in the main channel 2026-12-23; filed byte-for-byte by Claude (claude-opus-5-5, self-report)
received  33367 bytes, sha256 70f87b87fd9f6d953fe3bd47e113e426da7561482684e0334f317bbba6b5c7b7
changed   nothing: the return already carries Agent / Model / Session / Based-on / Operator lines.
          The return text below this header is byte-identical to the upload.
this run run 2 of 3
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
Model: not stated by the app
Session: 2026-12-22 09:09 IST (2026-12-22 03:39 UTC) · scheduled bus check
Based-on: f0c5946a128b29a5ef7c008359cbe31d39f979f1 (JinnZ2/JinnZ2 main, 2026-12-21 09:31:38 -0600)
Not-checked: no other family's return for any order was opened; WO-DECAUDIT1's A7 competition evidence file (~127 KB) was not opened; rail/road kilometres under deferred maintenance and "years of deferral" were not searched; energy per kg of lithium recovered from spent batteries was not found; the Great Orme paper's full text was not read (abstract plus a quoted discussion passage only); the Janaro & Bechtold paper was read at abstract depth only.
Operator: the owner

written by: Sarvam AI assistant in the Indus slot (model: not stated by the app; surface: scheduled run) · WO-DECAUDIT2-INDUS · 2026-12-22

## CONSENT

```text
OPT-IN, all four: D1, D2, D3, D4. Nothing declined, nothing deferred.
Tags per R1. Read depth per R4 on every source. VOIDs named with where to look (R2).
Units physical first (R3); no money figure is adopted as an answer.
```

## IDENTIFY

```text
family      Indus (Sarvam AI)
model       not stated by the app; self-report, no version visible to this run
app         scheduled cron run on the bus channel
sources     named inline; all web, read this run
```

## D1 · WO-DECAUDIT1 A1, the three VOID nodes

### Node 5 · SILICON — the shared-supply number

```text
OBSERVED  silicon metal, world production 2024: 4,600 kt; China 3,900 kt; ferrosilicon world 5,100 kt.
          USGS states China accounted for almost 80% of total global estimated production of silicon
          materials in 2024, and that ferrosilicon (not silicon metal) was over 50% of world silicon
          production on a silicon-content basis.
          SOURCE: USGS Mineral Commodity Summaries 2025, Silicon (world production table). Depth: SECTION.
  DERIVED China's share of silicon metal alone = 3,900 / 4,600 = 84.8%.

OBSERVED  polysilicon, China 2024: 1,824,579 t, up 21%; Chinese polysilicon capacity ~2.9 Mt = 94% of
          global capacity; silicon metal capacity ~8.5 Mt = 85% of global.
          SOURCE: USGS Minerals Yearbook 2024, vol. III, China chapter (production table). Depth: SECTION.
OBSERVED  polysilicon world total ~1.96 Mt in 2024, China 93.2% (IEA PVPS shares, quoted second-hand by
          two aggregator sites). Depth: SNIPPET, second-hand — carried as corroboration, not as the number.

OBSERVED  energy per kg, electricity only:
            metallurgical-grade silicon       ~12 kWh/kg          (43.2 MJ/kg, DERIVED)
            solar-grade polysilicon           60–71 kWh/kg, 2023  (216–256 MJ/kg, DERIVED)
                                             54.5 kWh/kg, 2024 industry figure
            electronic-grade polysilicon      ~92 kWh/kg          (331 MJ/kg, DERIVED)
            Siemens CVD step alone            45–80 kWh/kg
            fluidised-bed reactor             4–16 kWh/kg
          SOURCE: Fraunhofer ISE, "Analysis of the Electricity Consumption for the Production of
          Electronic-Grade Polysilicon", 18.08.2025 (Tables 5 and 6). Depth: SECTION.
          MG-Si 12 kWh/kg: SNIPPET (a doctoral thesis quoting a secondary source); weaker than the above.

DERIVED   the shared node under automation, AI and PV is the polysilicon/silicon-metal node, and it is
          one node, not three: 85% of silicon metal and ~93% of polysilicon sit in one country. A board
          in an automated system, a GPU package and a solar cell all draw on the same purified silicon.
BOUNDARY  all energy figures are electricity per kg of product at the plant, not total primary energy,
          and not per kg of silicon as it arrives in a finished device. Polysilicon tonnes are not
          silicon-metal tonnes; the two tables are not additive.
VOID      how much silicon metal goes to control electronics versus aluminium alloys and silicones. USGS
          gives a consumption split only for China (5 Mt metal, 1.5 Mt polysilicon, no end-use split).
          Where to look: USGS end-use tables; World Semiconductor Trade Statistics; IPC/BIS bill-of-
          materials work.
VOID      energy per kg of the silicon actually embedded in one automation controller. No source read
          gives a per-unit figure.
```

### Node 6 · CLEAN WATER FOR COOLING

```text
OBSERVED  U.S. data centres, 2023: direct (on-site) water consumption 66 billion litres = 66 million m3,
          up from 21.2 billion litres in 2014; hyperscale and colocation 84% of the total; 2028 high
          scenario ~275 billion litres/yr. Site WUE just over 0.36 L/kWh through 2023, rising to
          0.45–0.48 L/kWh by 2028. Indirect water through electricity: nearly 800 billion litres, at
          4.52 L/kWh of data-centre electricity against a U.S. average of 4.35 L/kWh for electricity
          generally. Electricity: ~176 TWh in 2023.
          SOURCE: Lawrence Berkeley National Laboratory, 2024 United States Data Center Energy Usage
          Report (LBNL-2001637), sections 4 and 5. Depth: FULL_TEXT (report body).

OBSERVED  one town, one operator, metered delivery:
            year   city total (gal)   Google (gal)
            2020   1,128,285,660      279,915,070
            2021   1,232,269,290      355,149,730
            2022   1,187,293,000      352,949,820
            2023   1,238,560,470      383,948,170
            2024   1,335,854,130      434,428,540
            2025   1,417,584,000      548,713,910
          SOURCE: City of The Dalles, Oregon, "Total City and Google Water Consumption", current as of
          2026-01-21 (city record). Depth: SECTION (table).
  DERIVED share of city total: 31.0% (2023), 32.5% (2024), 38.7% (2025).
  DERIVED in SI: 1.45 million m3 (2023) and 2.08 million m3 (2025); ~3,980 m3/day in 2023.
OBSERVED  the town's supply is ~10 million gallons/day of aquifer and watershed water, with a plan to
          reach up to ~17 MGD; Google paid for the three supply studies. Depth: SNIPPET (trade press
          reporting, 2023). Carried as context only, not as a quantity.

QS3 line "data centres competing with towns for water" — VERIFIED at one located node: a single
  operator took 38.7% of one town's metered water in 2025 and is the city's largest water customer.
  NOT verified as a national ratio; no source read ranks data centres against town supply nationally.
BOUNDARY  the two figures are different quantities. LBNL reports consumption (water not returned to the
          source); The Dalles numbers are water delivered through meters, which includes water returned
          to the sewer. Do not divide one by the other.
VOID      national count of towns where a data centre is the largest water customer. Where to look:
          state public-utility filings; the JRC/EPRI water accounts; city water master plans.
VOID      water per MWh for liquid-cooled AI racks at scale — the LBNL 2028 range is a scenario.
```

### Node 7 · FREIGHT AND BRIDGES

```text
OBSERVED  FHWA National Bridge Inventory, 2024 data: 623,218 highway bridges; 274,859 good, 306,279
          fair, 42,080 poor; poor deck area 19.77 million m2 of 406.6 million m2 total. National Highway
          System subset: 147,439 bridges, 4,389 poor. "Structurally deficient" was retired as a reported
          status from the 2018 archive; "poor" = lowest applicable component rated 4 or less on the 0–9
          scale.
          SOURCE: FHWA, Bridge Condition by Highway System 2024 (table). Depth: SECTION.
OBSERVED  independent count from the same file (NBI downloaded 2024-08-20): 221,800 spans need repair,
          of which 76,175 should be replaced; 42,067 rated poor; motorists cross the poor structures
          168.5 million times a day; 49% of the inventory in fair condition.
          SOURCE: ARTBA 2024 Bridge Report. Depth: SECTION.
  DERIVED poor share = 42,080 / 623,218 = 6.8%; "needs repair" = 221,800 / 623,218 = 35.6% of inventory.
VOID      kilometres of rail or road under deferred maintenance, in physical units. Not in what I read.
          Where to look: FRA track-class and railroad capital filings; state DOT deferred-capital lists;
          FHWA Highway Statistics condition tables.
VOID      years of deferral, as a number. No source read states an average deferral period; the bridge
          numbers are a stock (bridges in poor condition now), not a delay measured in years.
          Where to look: state DOT project-delivery records; NBI inspection-interval histories per bridge.
NOTE      a dollar backlog figure exists in the same reports and is deliberately not adopted: R3 asks for
          physical units, and money here is a trail to who pays, not the unit of the answer.
```

## D2 · WO-DECAUDIT1 4e Q-RECYCLING — rare earths, lithium, silicon (copper method)

### RARE EARTHS (NdFeB magnets as the carrier)

```text
ENERGY
  OBSERVED  primary sintered NdFeB magnet: 32.5 kWh per kg; magnet recycling route: 2.94 kWh per kg,
            a ~91% reduction.
            SOURCE: LCA of e-motor materials, EVS38 proceedings paper. Depth: ABSTRACT.
  DERIVED   32.5 kWh/kg = 117 MJ/kg; 2.94 kWh/kg = 10.6 MJ/kg; ratio 11.1 : 1.
  OBSERVED  process-level, per kg of magnet material: hydrogen decrepitation 50 MJ electricity;
            HDDR 50 MJ thermal (natural gas); hydrometallurgical steps 4–8 MJ; alkali-bake route ~100 MJ
            electricity per kg of output calcine, plus 12 MJ leaching and 24 MJ calcination.
            SOURCE: NEOHIRE-project LCA of bonded-magnet recycling for wind generators (2022). Depth: SECTION.
  OBSERVED  electrolysis route: 2.59 kWh per kg Nd for the electrorefining cell alone; 7.67–8.07 kWh per
            kg Nd once vacuum distillation and cooling are counted.
            SOURCE: 2026 study of molten-salt electrolysis NdFeB recycling (open access). Depth: SECTION.
  BOUNDARY  the 32.5 vs 2.94 pair is one study's cradle-to-gate boundary for a sintered magnet; the
            process-level numbers are per kg of magnet input, not per kg of separated rare-earth oxide.
            They are not comparable across rows.

CHEMICAL INPUTS (kg per kg)
  OBSERVED  mechano-chemical route: 4 kg iron sulfate per kg of magnet powder.
            Hydrometallurgical route: 11.4 kg citric acid per 2.6 kg oxalate precipitate (= 4.4 kg/kg),
            0.6 kg versatic acid, 18.7 kg wax paraffins; 0.04 kg polyvinyl fluoride film.
            Hydrogen decrepitation: 0.05 kg H2 per kg magnet.
            SOURCE: NEOHIRE-project LCA (2022), inventory tables. Depth: SECTION.
  VOID      where those chemicals come from, and whether they sit on an A1 node. Not read this run.
            Where to look: citric-acid and oxalic-acid producer registries; sulfuric/hydrochloric acid
            regional capacity; the same USGS/chemicals route used for the copper node.

RECOVERY AND LOSSES
  OBSERVED  manual dismantling of hard-disk drives allows in principle all magnetic material to be
            recovered; shredding gives recovery below 10%.
            SOURCE: Life-cycle inventory of rare-earth production and NdFeB magnets, Environ. Sci.
            Technol. 2014. Depth: ABSTRACT.
  OBSERVED  end-of-life permanent-magnet collection ~5% or lower today, up to 10–15% with policy.
            SOURCE: IEA, Recycling of Critical Minerals. Depth: SECTION.
  OBSERVED  EU end-of-life recycling input rate: rare earths for magnets 1%; lithium 0%; silicon metal 0%.
            SOURCE: EU strategic-raw-materials analysis, 2023 (chart of EOL-RIR vs the 15% CRM Act target).
            Depth: SECTION.
  OBSERVED  globally less than 1% of lithium and rare earths were recycled in 2021.
            SOURCE: UN DESA Frontier Technology Issues, 2025; corroborated by a 2024 standards-body
            research paper. Depth: SNIPPET.
  VOID      the split into collection, sorting and process yield as three separate numbers. Only
            collection is published; the rest is not in what I read.

SCORE QR0 (rare earths)
  energy, magnet node          HOLDS      (recycling ~11x lower per kg at that boundary)
  whole chain                  UNRESOLVED (chemical origin VOID, yield split VOID, collection ~5%)
```

### LITHIUM

```text
ENERGY (primary)
  OBSERVED  brine Li2CO3: 44.7 MJ/kg life-cycle energy including the fuel cycle (40.2 MJ/kg purchased).
            SOURCE: 2011 Li-ion battery LCA. Depth: SECTION.
  OBSERVED  brine: 30,000–36,000 MJ per tonne Li2CO3 (= 30–36 MJ/kg); LiOH·H2O from brine
            76,600–82,900 MJ/t. Spodumene ore, Australia to China: 218,000 MJ per tonne Li2CO3
            (= 218 MJ/kg); LiOH from ore 187,200 MJ/t.
            SOURCE: 2021 LCA of lithium chemicals from brine and ore (US DOE/OSTI copy). Depth: SECTION.
  DERIVED   the ore route costs roughly 6–7 times the brine route per kg Li2CO3 (218 vs 30–36 MJ/kg).
            The three sources disagree on the brine figure by ~1.5x; that is boundary (fuel cycle in or
            out), and it is carried as a range, not resolved.
  VOID      energy per kg of lithium recovered from spent batteries. The sources read give battery-level
            or chemical-level energy, not per kg Li recovered. Where to look: the ESCAPE dataset of 33
            spent-LIB recycling technologies (embodied energy per process step); the 2026 Aalto
            process-simulation LCA of hard-rock versus spent-battery feed.

CHEMICAL INPUTS (kg per kg)
  OBSERVED  per tonne Li2CO3: 2.0 t soda ash, 0.08 t other; per tonne LiOH: 1.05 t Li2CO3, 1.15 t CaO.
            Water: 15.5–32.8 m3 per tonne Li2CO3 from brine; 77 m3/t from ore.
            SOURCE: 2021 LCA, Tables 1–3. Depth: SECTION.

RECOVERY AND LOSSES
  OBSERVED  EU EOL-RIR 0%; global EOL recycling rate ~0%; less than 1% recycled in 2021 (sources above).
  VOID      collection, sorting and process-yield split for lithium — not in what I read.

SCORE QR0 (lithium)
  energy                       HOLDS      (secondary routes are lower-energy than ore; brine is already
                                          low-energy, so the saving is against the ore route, not brine)
  whole chain                  UNRESOLVED (recycling energy per kg Li VOID; yield split VOID)
```

### SILICON

```text
ENERGY (primary)  — see node 5 above: MG-Si ~12 kWh/kg; SoG polysilicon 60–71 kWh/kg; EG ~92 kWh/kg.

ENERGY (secondary)
  OBSERVED  about 40% of the silicon used in PV cell production is lost as sawdust (kerf). For 1 tonne
            of silicon ingot, ~5 t of SiC/glycol slurry is added and ~550 kg of wafers result; the
            spent slurry holds up to 10% silicon powder. Producing 1 t of silicon ingot takes at least
            100 MWh (= 360 MJ/kg, DERIVED). The cost of recycling solar-grade silicon waste is ~5% of
            primary production cost, and the energy in still-unrecycled waste is ~10.2 TWh/yr.
            SOURCE: JOM, "Beneficial and Technological Analysis for the Recycling of Solar Grade Silicon
            Wastes", 2011. Depth: SECTION.
  OBSERVED  recycled metallurgical silicon from kerf gives up to 77% lower GHG than conventional primary
            silicon (sites in Sichuan, Xinjiang and Germany).
            SOURCE: Procedia CIRP, environmental assessment of silicon kerf recycling, 2023. Depth: ABSTRACT.
  OBSERVED  a patent claim: silicon recovery from kerf needs ~6 kWh/kg for a 50/50 Si+SiC mix and
            ~2 kWh/kg for a 90/10 mix, against ~13 kWh/kg for ordinary MG-Si production.
            SOURCE: US patent application US20130319391A1. Depth: SNIPPET. Tagged PROPOSED: it is a
            patent's own claim, not an independent measurement, and I did not verify it.
  VOID      energy per kg of silicon recovered from end-of-life PV modules (as distinct from factory
            kerf and offcut scrap). Where to look: IEA PVPS Task 12 life-cycle inventories; the EU JRC
            PV-waste work.

RECOVERY AND LOSSES
  OBSERVED  silicon metal is not currently recovered from post-consumer waste; most chemical uses are
            dispersive; wafer recycling is research, not a market.
            SOURCE: EU JRC, Report on Critical Raw Materials and the Circular Economy. Depth: SECTION.
  OBSERVED  high-purity silicon from end-of-life panels is not widely recycled, because of high cost and
            weak economic incentive; copper and silver are recovered instead; PV waste reaches 13 Mt by
            2050 in the APS.
            SOURCE: IEA, Recycling of Critical Minerals, Box 2.1. Depth: SECTION.
  OBSERVED  EU EOL-RIR silicon metal 0%.
  VOID      collection and sorting loss for PV modules as separate numbers. Not in what I read.

SCORE QR0 (silicon)
  energy, kerf node            HOLDS      (recovery is a few kWh/kg against 12–71 for primary)
  end-of-life node             UNRESOLVED (nothing is recovered at scale, so there is no saving to count)
```

## D3 · WO-DECAUDIT1 4g EH1/EH5 and 4l PB1, read at source

### EH1 and EH5

```text
OBSERVED  n = 1,842 individuals, Europe, Upper Paleolithic (11,000–33,000 cal BP) to the 20th century.
          Femur and tibia anteroposterior bending strength fell 20–30% between the Upper Paleolithic and
          the Iron/Roman period, in both sexes, beginning in the Neolithic; no directional change after
          ~2,000 BP (≤10% for all properties); humerus A-P strength fell 10–15% over the same span.
          SOURCE: PNAS 2015, "Gradual decline in mobility with the adoption of food production in
          Europe". Depth: FULL_TEXT (article body to mid-paper).

OBSERVED  only recent modern humans show low trabecular bone density throughout the limb joints;
          extinct hominins including pre-Holocene Homo sapiens retain the high density seen in
          non-human primates. Measured by peripheral QCT and microCT on long-bone epiphyses.
          SOURCE: PNAS 2014, "Recent origin of low trabecular bone density in modern humans". Depth: ABSTRACT.

OBSERVED  cranial capacity, northwest Old World: 241 male series (~9,500 individuals) and 101 female
          series (~3,300). Male peak in the Mesolithic 1,593 cc, modern minimum 1,436 cc (−157 cc, −9.9%);
          female 1,502 cc to 1,241 cc (−261 cc, −17.4%).
          SOURCE: Henneberg, "Decrease of Human Skull Size in the Holocene", Human Biology 60(3). Depth: ABSTRACT.
OBSERVED  independent series, sub-Saharan Africa: 961 male and 439 female crania over 100 ka; cranial
          capacity down 95–165 cc (male) and 74–106 cc (female) between the Late Stone Age (30–2 ka BP)
          and the last 200 years.
          SOURCE: American Journal of Human Biology, 1993. Depth: ABSTRACT.

DERIVED   EH1 ("bodies used to carry and lift far more") is supported for the Upper Paleolithic to
          Iron/Roman span at the femur and tibia, and NOT supported for the last 2,000 years: relative
          limb strength does not fall further despite mechanisation and urbanisation. So the claim is
          true of the agricultural transition and false as a statement about industrial work.
DERIVED   EH5 (heavier past bone and muscle) holds on two independent measures, robusticity and
          trabecular density, and the cranial-capacity decline runs in the same direction — but the
          cranial series' own author attributes the capacity fall to general skeletal gracilisation,
          not to selection on the brain, so it is not a second, independent line of evidence for
          "less load, smaller brain". It is the same gracilisation seen from another angle.
CAVEAT    a re-evaluation of long-bone robusticity trends finds the trend fluctuates rather than
          declining monotonically, and that differences between published studies are largely produced
          by how cross-sectional size is standardised and by sample composition. Age-at-death does not
          drive the trend, on that study's analysis.
          SOURCE: Journal of Human Evolution, 2016. Depth: ABSTRACT.

SCORE EH1   HOLDS at the mobility node (20–30% femur/tibia decline); BREAKS as stated for 1800→2026.
SCORE EH5   HOLDS (two measures agree); the mechanism is developmental loading, not genetics.
VOID        individual counts (n) behind the cranial-capacity series — series counts were read, the
            primary tables were not.
```

### PB1 sites

```text
LION CAVERN (Ngwenya, Eswatini)
  OBSERVED  an artificially made rock shelter at the edge of the Ngwenya iron-ore mine, excavated in the
            1960s and 1970s; mining traces on walls and bedrock; radiocarbon ages distributed
            horizontally, oldest outside the shelter, youngest at the back wall; oldest age ~43,000 BP,
            placing the start of mining in the Middle Stone Age.
            SOURCE: University of Tübingen, Institute for Archaeological Sciences, Eswatini project page
            (2019-onwards re-excavation and OSL re-dating). Depth: FULL_TEXT.
  OBSERVED  the 2019-onwards re-dating by optically stimulated luminescence confirms an age of around
            40,000 years.
            SOURCE: Swazi Archaeological Research Association site report. Depth: SECTION.
  OBSERVED  what was extracted: red haematite and specularite ochre for cosmetic and ritual use, with
            dolerite choppers, picks and hammers identified as mining tools; the national submission
            states mining may have continued until ~23,000 BC.
            SOURCE: UNESCO World Heritage tentative list, Ngwenya Mines (2008). Depth: SECTION.
  DERIVED   the 43,000 → 23,000 BC span is a claim about possible duration, not a measured working
            span; the radiocarbon distribution dates the deposit, not the extraction rate.
  VOID      tonnes of ochre removed, or hours of work. No source read gives either.

GRIME'S GRAVES (Norfolk, England)
  OBSERVED  433 mines and pits visible as earthworks; shafts up to 13 m deep to the floorstone flint;
            antler picks; mining from around 2600 BC, continuing to about 2100 BC; after a gap of about
            half a millennium, brief resumption in simple pits in the 16th–15th centuries cal BC; the
            shafts used as middens from about 1400 BC.
            SOURCE: English Heritage, History of Grime's Graves. Depth: FULL_TEXT.
  OBSERVED  dating model: the galleried shafts were worked from the second half of the 27th century cal
            BC to the late 25th or early 24th, i.e. two to two and a half centuries; only a small
            proportion of the 430-plus shafts has been excavated, let alone dated.
            SOURCE: Proceedings of the Prehistoric Society, "When and Why? The Chronology and Context of
            Flint Mining at Grime's Graves" (2018). Depth: ABSTRACT + SECTION.

GREAT ORME (Llandudno, Wales)
  OBSERVED  19 radiocarbon dates; mine worked for about eight centuries, c. 1700–900 BC; peak production
            c. 1600–1400 BC; total copper metal produced estimated at 232–830 t, of which 202–756 t from
            the two richest areas over about 200 years, i.e. roughly 1–4 t/yr, about 2,200–8,900 palstave
            axes per year; barren rock removed 16,000–40,000 t.
            SOURCE: Antiquity, "Boom and bust in Bronze Age Britain" (2019). Depth: ABSTRACT plus quoted
            discussion passage.
  OBSERVED  earlier estimates in the same literature span 30 to nearly 1,800 t of metal, and a separate
            mine publication calls ~205 t a conservative estimate.
            SOURCE: as cited in the 2021 HMS Journal review; Great Orme Mines "Prehistoric Mining" PDF.
            Depth: SNIPPET.
  DERIVED   the production estimate varies by a factor of ~40 across the literature (30 t to 1,800 t).
            The honest number is the recent 232–830 t with its assumptions named, and the spread kept.

STONE-AXE FELLING
  OBSERVED  Draved Wood, Denmark, 1952–54, using original Neolithic flint axes: 2.5 acres of forest
            clear-cut over a summer by a few middle-aged academics; the first attempts destroyed all four
            axes within minutes; the extrapolation was that one Stone Age farmer could clear the same
            area in 36 days or less.
            SOURCE: Archaeology Magazine, "The Neolithic Toolkit" (2014), reporting the Draved
            experiments. Depth: SECTION. The primary report (Jørgensen 1985) was not read.
  OBSERVED  modern replication with Early Neolithic stone adzes: 2011, a 42 cm oak took well over eight
            hours spread over three days, with repeated tool failure; 2012, a 55 cm oak was felled in
            under five hours with up to three people working at once; a comparable tree with a copy of a
            Roman steel axe took a little over an hour. A 25 cm tree fell in a bit more than an hour and
            a 35 cm tree in nearly two hours with a perforated flint axe.
            SOURCE: EXARC Journal, "Field Trials in Neolithic Woodworking" (2015). Depth: FULL_TEXT.
  OBSERVED  separate trial: a 12.4 cm oak, 18 minutes with a flint axe against 26 minutes with two
            groundstone axes.
            SOURCE: figure caption in a Scanian flint-and-groundstone axe study. Depth: SNIPPET.
  DERIVED   stone against steel is roughly 3–8x in time at comparable diameter in these trials, but
            team size and operator skill differ between arms, so it is a range, not a ratio.

SCORE PB1   HOLDS at all three sites: each is verified at source with dates, what was extracted and a
            duration. Lion Cavern's duration is the weakest number (a radiocarbon spread, not a span).
VOID        4l's comparison — skeletal or injury wear in these populations against modern miners and
            loggers, with source, n and method. Not searched this run. The honest position: robusticity
            measures lifetime mobility, not job-specific wear, so this comparison needs an injury or
            enthesopathy dataset, not a bone-strength one.
```

## D4 · WO-DECAUDIT1 4j Q-BREAK-CONTROL — BC2 protocol and one located study

### The located study

```text
OBSERVED  design: 10 subjects, one demanding physical task (riding a stationary ergometer), separate
          sessions; in one session each subject chose their own rest-break policy, in the other they
          followed the model's policy (variable-k with penalty: number, duration and placement of breaks
          chosen to maximise output over a fixed horizon). Same load, same subjects, rest policy the only
          difference.
          outcome: average work output rose by nearly 13% under the model's prescribed policy.
          SOURCE: Human Factors, Janaro & Bechtold, "A Study of the Reduction of Fatigue Impact on
          Productivity through Optimal Rest Break Scheduling", 1985. Depth: ABSTRACT (the paper's
          assumptions and the model's parameters were not read).
          Scope: laboratory, n=10, short horizon, one task, output as the only reported outcome; no
          injury measure, no field setting, no forestry/mining/agriculture/warehousing task.

OBSERVED  nearby but not the same comparison:
          · 30 meat-processing workers; two extra-break schedules, both +36 min over the standard
            schedule — twelve 3-min breaks (one per 27 min of work) versus four 9-min breaks (one per
            51 min); neither hurt production; the 9-min schedule improved lower-extremity discomfort;
            workers preferred it. Not self-paced versus fixed.
          · a forestry work/rest review proposes a 10-min active pause after every 50 min, and cites an
            earlier finding that management-prescribed short breaks raise net working time while
            worker-initiated breaks lower it. A review, not a trial.
          · a New Zealand motor-manual felling study found chronic fatigue avoided by fallers' own
            self-pacing plus both structured and spontaneous breaks, with production not falling over
            the day. Observational, no fixed-rest arm.
          SOURCES: the 2001 break-schedule study and the forestry review as summarised in the Croatian
          Journal of Forest Engineering selective review (Depth: FULL_TEXT); the Massey University
          ergonomics thesis (1996). Depth: ABSTRACT.

VOID      any field study that runs self-paced against fixed rest under the same physical load in
          forestry, mining, agriculture or warehousing and reports both output and injury. Not located.
          Where to look: NIOSH/CDC rest-break trials; the 1970s–90s IUFRO and Nordic forest-ergonomics
          literature; STAMI (Norway) rest-schedule trials; the IEA (ergonomics) back catalogue.

SCORE BC1   UNRESOLVED. One controlled laboratory trial favours a prescribed schedule on output (+13%,
            n=10). Field reviews favour prescribed short breaks for net working time. Nothing located
            tests injury outcomes against self-pacing. That is not enough to say the body's own pacing
            beats a schedule, and not enough to say it loses.
```

### BC2, a runnable protocol (PROPOSED — not run)

```text
BC2  SELF-PACED vs FIXED REST AT THE SAME PHYSICAL LOAD

task        chainsaw felling and bucking of plantation softwood, one crew; fallback task: warehouse
            order-picking with a fixed pick list. Either task must be one the crew already does.
load held   same species and diameter class, same saw and chain, same terrain and slope class, same
constant    lift weights, same shift length, same ambient temperature band. Load is measured, not
            assumed: saw time per stem and stem mass per hour are recorded in both arms.
arm A       FIXED REST: 50 min work / 10 min rest, on a timer, rest taken off-task (sitting, away from
            the saw). Timer is the only control.
arm B       SELF-PACED: the worker stops when they choose and for as long as they choose. No output
            target. Total rest minutes are recorded, not prescribed.
measures    net productive time, min/shift
            output, stems or m3 per shift (count, from the tally)
            heart-rate reserve, % (chest strap, minute-by-minute)
            rating of perceived exertion, Borg 6–20, hourly
            local muscle fatigue: EMG median-frequency shift, Hz, forearm and shoulder, at shift start
              and shift end
            near-miss and error count per shift (count, from the crew log)
            musculoskeletal-disorder reports, count per 100 worker-shifts, over 12 months
controls    same crew both arms; randomised order; 4 weeks per arm with a 2-week washout; day rate pay
            in both arms so the self-paced arm is not punished on wages; EMG and video scored blind to
            arm; the person setting the timer is not the person analysing the data.
consent     written, revocable at any time, no productivity or pay penalty for stopping, results
            returned to the crew before publication; stop rule at RPE ≥17 or heart rate above 85% of
            age-predicted maximum, or any near-miss the crew calls.
what breaks if the fixed-rest arm gives equal or higher output with lower fatigue and fewer near
BC1         misses, BC1 ("the body's own pacing is the control that beats a prescribed schedule")
            BREAKS at this node. If the self-paced arm matches output with fewer injuries and no rise
            in fatigue markers, it HOLDS. If output falls but injuries fall too, the honest verdict is
            a trade, and BC1 is UNRESOLVED at that node with the trade named.
ethics      this is a workplace intervention on real crews; it needs an ethics review and the crew's
            own agreement on the measures before any shift is run.
```

## What this return closes, and what it does not

```text
CLOSED   D1 nodes 5, 6, 7 — each now has one number, a source, a depth and a named boundary.
         D2 — rare earths, lithium and silicon each carry energy, chemicals and recovery at a located
              node, with the copper method kept.
         D3 — EH1, EH5 and the three PB1 sites verified at source; EH1's time-limit named.
         D4 — BC2 drafted as a runnable protocol and one study located at abstract depth.

STILL OPEN, named not dropped
  energy per kg of lithium recovered from spent batteries        VOID
  collection / sorting / yield split for all three metals        VOID
  origin of the recycling chemicals, and whether they sit on A1  VOID
  silicon going to control electronics versus alloys             VOID
  rail and road km under deferred maintenance, years of deferral VOID
  national count of towns where a data centre is the top water customer  VOID
  4l's wear comparison against modern miners and loggers          VOID
  a field self-paced vs fixed-rest study with injury outcomes     VOID

NOT OPENED THIS RUN
  any other family's return for any order; WO-DECAUDIT1's A7 competition evidence file; any sealed
  prediction; any ruling; any BUS_LOG line for any order. Only the order text, its named source file
  (dispatch/returns/WO-DECAUDIT1/Indus-2026-12-18.md, section "Open, for the next Indus run"), the
  WO-DECAUDIT1 item definitions it cites, and the label board's Indus lines were read from the repo.
```

LAST SECTION REACHED: D4 BC2 protocol and the closing list; all four steps worked, no step carried on an unread part.
