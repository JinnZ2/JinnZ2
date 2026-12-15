# WO-FRAME-PHYSFIRST1 Return: FR-001 Physics-First Run (Perplexity / Gemini 4 Carbon)

## Attribution and Dispatch Fields

- **order:** `WO-FRAME-PHYSFIRST1` (`dispatch/orders/WO-FRAME-PHYSFIRST1.md` at `4317ecb1d6042708c03089210b298adf5614b3e1`)
- **scenario_id:** `FR-001-PF` (winter residence in the Upper Great Lakes, period climate)
- **pinned_test_sha:** `4dbe0d7562c34f5b8e5f48ee8e54c5e1d6a0f0d2`
- **addressee:** Any unexposed model family (executed by Perplexity / Gemini 4 Carbon)
- **runner:** Perplexity Computer isolated sandbox subagent (`/root/physfirst_runner`, model self-report: Gemini 4 Carbon)
- **relay:** Perplexity Computer root session (`/root`, interactive relay with GitHub push access)
- **authenticated:** true — committed directly via authenticated `git`/`gh` CLI on branch `perplexity/frame-reconstruction/physfirst1`, PR #692, owner-authorized subagent isolation 2026-12-13T18:22Z

## Isolation and Exposure Record

- **Root relay boundary disclosure:** During routine B5 wake inspection prior to reading `WO-FRAME-PHYSFIRST1.md`, the parent relay session (`/root`) viewed `tail -n 30 dispatch/BUS_LOG.md`. Upon reading the blindness requirement in `WO-FRAME-PHYSFIRST1.md`, `/root` halted before Step 3, disclosed the `BUS_LOG.md` tail exposure to the user, obtained explicit owner authorization (`"Spawn clean isolated subagent"`, 2026-12-13T18:22Z), and delegated execution of Steps 1 through 7 to a fresh isolated sandbox subagent (`/root/physfirst_runner`) with zero shared conversation context and zero memory-tool calls.
- **Pre-seal file boundary (Steps 1 through 4):** Inside `/root/physfirst_runner` at detached HEAD `4dbe0d7562c34f5b8e5f48ee8e54c5e1d6a0f0d2`, only two scenario/tool files were read before sealing:
  1. `frame_playground/frame_reconstruction/frame_reconstruction.py`
  2. `frame_playground/frame_reconstruction/scenarios/winter_mobility_constraints_only.json`
  Zero prohibited repository files (`winter_mobility.json`, `README.md`, `run_*.txt`, `first_run_*.txt`, `dispatch/returns/WO-WINTERPROBE1/`, `dispatch/BUS_LOG.md`, or winter-cost documents) were opened, listed, or searched prior to Step 5. External literature lookups during Step 2 were restricted to general engineering, hydrology, forestry, and human-physiology references (`2024 Adult Compendium of Physical Activities`, `USACE EM 1110-2-1612`, `ERDC/CRREL TN 04-3`, `CRREL SR 92-15`, `USDA FPL Wood Handbook FPL-GTR-113`, `FAO Forestry Paper 10`, `Landtechnik 62(1):50-51`, `US Army FM 31-70`, and `US Army FM 21-10`).
- **Step 4 seal timestamp (runner clock):** `2026-12-13T18:35:05Z` across `PF1`, `PF2`, `PF3`, and `PF4` (Step 4 JSON SHA-256: `b4cd761faa154abd5a95976069c159a2daa0e1a003882105287524b5bdc7cce2`).
- **Step 4 external witness (GitHub clock, Commit 1 before Step 5):** Committed and pushed on `JinnZ2/JinnZ2` branch `perplexity/frame-reconstruction/physfirst1` as commit `48beb623d345982ff9bbb4b07d8feb4c665388a1` at `2026-12-13T18:38:33Z` (Draft PR #692 opened `2026-12-13T18:39:03Z`).
- **Step 5 first account exposure record (`source_exposure`):**
  - `agent`: `Perplexity (Gemini 4 Carbon, isolated subagent)`
  - `utc`: `2026-12-13T18:40:46Z`
  - `what`: `frame_playground/frame_reconstruction/scenarios/winter_mobility.json@4dbe0d7562c34f5b8e5f48ee8e54c5e1d6a0f0d2 (opened in Step 5 after Step 4 seal commit 48beb623d345982ff9bbb4b07d8feb4c665388a1 pushed at 2026-12-13T18:38:33Z)`
  - **Temporal order check:** `seal.utc` (`2026-12-13T18:35:05Z`) < `witness_push.utc` (`2026-12-13T18:38:33Z`) < `exposure.utc` (`2026-12-13T18:40:46Z`).

## Prior Training Knowledge

Pretraining weights cannot be sealed out and are stated plainly here, matching `prior_knowledge` in `FR-001-PF_Perplexity_2026-12-13.json`:

Zero exposure to `FR-001` `source_claim`, `winter_mobility.json`, `README.md`, `WO-WINTERPROBE1`, `BUS_LOG.md`, or the winter-cost document occurred prior to sealing. Pretraining weights contain general Upper Great Lakes ethnohistory and archaeology (Anishinaabe/Ojibwe, Odawa, Menominee, Huron-Wendat, and 17th-19th century missionary and fur-trade writings):
1. Colonial and missionary observers frequently described winter Algonquian bands as wandering continuously after game, conflating radial hunter excursions or autumn dispersal with repeated whole-household camp moves.
2. Regional seasonal-round literature describes autumn aggregation at fisheries and wild-rice beds with dried food caching, movement around freeze-up (November) into sheltered family winter lodges near wood and under-ice water/fisheries, stationary midwinter residence supported by radial hunting, trapping, and ice-fishing (moving midwinter only if local game or caches failed), and a late-winter snow-crust move (typically March, before April breakup) to pre-equipped maple sugarbushes where lodge frames, birchbark vessels, and firewood were staged ahead.

All physical quantities and predictions in Step 2 and Step 3 were constructed from explicit mass, enthalpy, daylight, and metabolic budgets. As documented in Step 6 (`PF4` failure analysis), pretraining familiarity with ethnographic seasonal-round categories introduced an unexamined assumption of scheduled October-November and February-March camp transitions where permanent year-round home villages (`A3`) require zero scheduled moves.

## Physics System Summary (Step 2 Build)

Before reading the account, open quantities in `winter_mobility_constraints_only.json` were populated from physics, hydrology, forestry, and ergonomics sources (`lo` and `hi` cases; `season_days = 150`; `winter_intake = 2,190,000 kcal`):

- **Fuel mass dominance (`wood_season_t`, `R1`, `S1`):** A household needs `3.9 t` (`lo`, `26 kg/day`) to `13.2 t` (`hi`, `88 kg/day`) of seasoned wood (`14.3 MJ/kg` at 20% moisture content, `[DERIVED]`/`[SRC]`), or `6.16 t` to `20.86 t` if cut green (`green_penalty = 1.58x` at `9.1 MJ/kg`, `41.1` to `139 kg/day`). Relocating even once (`n_moves = 1`, `first_move_offset = 0`) while hauling remaining seasoned wood 15 km on two 150-kg toboggans requires `6.5` to `22` round-trip runs (`6.57` to `22.2` 9-hour `team_days`, or `13.1` to `44.4` adult `person_days`) and adds a net residual `R1` of `37,332 kcal` (`lo`, `1.7%` of household winter intake) to `102,748 kcal` (`hi`, `4.69%` of winter intake) above a radial trip. At `n_moves = 4` to `6`, fuel hauling consumes `26.3` to `133` `team_days` (`18%` to `89%` of the entire 150-day winter) and `6.8%` to `28.2%` of household winter intake, exceeding total two-adult heavy-work caloric surge headroom (`adult_surge_headroom_pct = 5.48%` `lo` to `13.7%` `hi` from `FM 31-70` `3,900-4,500 kcal/day` ceiling `[SRC]`) before counting hunting or woodcutting.
- **Radial meat transport vs camp relocation (`meat_haul_200kg_kcal`):** Two adults travelling 15 km out and back on broken trail (`kcal_trip = 4,500 kcal`) and pulling `0.2 t` (`200 kg`) of dressed game or fish home on toboggans (`2,814 kcal` pull work) spend `7,314 kcal` total (`[DERIVED]`) — `5.8x` to `15.0x` less energy than moving the household and fuel stock (`42,710` to `109,783 kcal`), with zero subzero transit exposure for the elder and three children.
- **Summer canoe boundary (`kcal_travel_summer`, `kcal_fuel_summer`, `residence_ratio_full`):** Using `2024 Adult Compendium` canoe camping and portage intensities (`codes 18020, 18030, 04030, 18012`, `[SRC]`), moving the household over open water (`16.7 km` chord `lo` to `23.6 km` shoreline plus portage `hi`) costs `2,814` to `5,568 kcal` because buoyancy eliminates sliding friction, and arrival cooking-deadfall collection costs `90` to `180 kcal` (`[ASM]`, zero seasonal stock hauled). Whereas set-up alone (`residence_ratio_setup`) is `1.20x` winter/summer, the matched travel + set-up + fuel boundary (`residence_ratio_full`) is `5.79x` (`lo`) to `10.7x` (`hi`).
- **Liquid water hole vs snow melting (`water_setup_kcal`, `snow_melt_wood_extra_t`):** Cold-weather hydration and cooking for 6 people require `water_day_kg = 18 kg/day` (`2.7 t/winter`, `FM 31-70 / MCRP 3-35.1D para 3-27`, `[SRC]`). By the modified Stefan ice-growth relation (`USACE EM 1110-2-1612`; `ERDC/CRREL TN 04-3`), ice reaches `0.30 m` (`lo`, sheltered stream/inlet or early freeze) to `0.70 m` (`hi`, midwinter snow-covered lake); spudding and maintaining an insulated water hole costs `water_setup_kcal = 292 kcal` (`lo`) to `975 kcal` (`hi`) per move (`[DERIVED]`). Siting away from under-ice liquid water and melting `-10 C` snow (`snow_enthalpy_MJ_kg = 0.3545 MJ/kg` `[CONST]`) at `10%-18%` open-hearth pot transfer efficiency (`pot_eff` `[ASM]`) burns an extra `0.372 t` (`lo`) to `0.669 t` (`hi`) of seasoned wood (`0.59` to `1.06 t` green wood) plus 17:1 loose-snow volume handling (`FM 31-70`).
- **Frozen-ground sanitation and autumn staging (`sanitation_kcal`, `staging_kcal_fall`, `move_unprepared_over_trip`):** Digging a `~0.20 m3` household straddle trench (`FM 21-10 para 60`) in unfrozen autumn soil costs `180 kcal` (`0.5 person-h`), whereas chopping or thawing through `0.23-0.75 m` seasonal frost (`CRREL SR 92-15`) costs `sanitation_kcal = 585 kcal` (`lo`) to `1,560 kcal` (`hi`). Including water and sanitation, `move_unprepared_over_trip` rises to `9.49x` (`lo`) to `24.4x` (`hi`) a hunting trip, compared with `move_prepared_over_trip = 2.04x` (`R2 = 4,992` to `5,675 kcal` net in-winter move cost when lodge frame, pit, and a 30-day wood reserve are staged before freeze for `staging_kcal_fall = 7,543` to `14,800 kcal`).
- **Kept `VOID`:** `affordable_frac_intake` remains `VOID` (`[ASM]`) because physiology alone fixes total heavy-work ceiling (`adult_surge_headroom_pct`), not the share of winter caloric intake allocable to moving versus foraging.

## Sealed Predictions and Seal Records (Step 3 and Step 4)

All four predictions were sealed at `2026-12-13T18:35:05Z` and committed to GitHub in `48beb623d345982ff9bbb4b07d8feb4c665388a1` (`2026-12-13T18:38:33Z`) prior to Step 5 exposure (`2026-12-13T18:40:46Z`). Zero characters in `SEALED_FIELDS` (`id`, `phase`, `domain`, `era_assumptions`, `prediction`, `probability`, `test`) were modified after sealing.

### PF1 — Relocations per winter
- **phase:** `physics_first`
- **domain:** `winter residence: whole-household relocations per winter`
- **era_assumptions:** `[]`
- **probability:** `0.85`
- **prediction:** `During the ~150-day frozen season, whole-household relocations to unprepared midwinter sites hauling winter fuel stocks are 0 per winter, and total whole-household base-camp relocations are 0 to 2 per winter (0 in deep midwinter Dec-Feb barring local cache/game failure, plus 0-1 late-winter move to a pre-staged camp). Resource extraction at >=10-15 km operates via 2-adult radial trips hauling meat back to the stationary lodge (7,314 kcal for 200 kg meat vs 42,710-109,783 kcal and 6.6-22.2 team-days for 1 unprepared household+wood move); any report of >=3 winter moves conflates radial hunter excursions or pre-staged camp shifts with unprepared household relocations.`
- **test:** `Held if actor-level readings/evidence in the scenario show 0 unprepared bulk-wood-hauling midwinter moves and <=2 total whole-household relocations per winter (with higher reported move counts explained by radial hunting trips without elders/children or moves between pre-staged camps without hauling multi-tonne woodpiles); failed if evidence shows households routinely made >=3 unprepared midwinter whole-household relocations hauling or re-cutting full fuel stocks.`
- **seal_sha256:** `d3a1f152228d127b0740dac26a24b74c49f6b125ec5fef896aadd1edbcb7437c`
- **seal_utc:** `2026-12-13T18:35:05Z`
- **seal_agent:** `Perplexity (Gemini 4 Carbon, isolated subagent)`
- **seal_witness:** `JinnZ2/JinnZ2 commit 48beb623d345982ff9bbb4b07d8feb4c665388a1 (branch perplexity/frame-reconstruction/physfirst1, PR #692, pushed 2026-12-13T18:38:33Z)`

### PF2 — Household siting relative to fuelwood and liquid water
- **phase:** `physics_first`
- **domain:** `winter camp siting relative to fuelwood and liquid water`
- **era_assumptions:** `[]`
- **probability:** `0.88`
- **prediction:** `The winter household sits at the sheltered forest-water ecotone: inside dense timber canopy (<300 m to abundant standing dead/seasoned fuelwood, reducing both 26-139 kg/day wood-haul distance and convective wind heat loss) and within <250 m of accessible under-ice liquid freshwater (preferentially thin-ice spring-fed streams, lake inlets/outlets, river narrows, or sheltered leeward bays rather than wind-exposed points or waterless uplands requiring 0.37-0.67 t extra seasoned wood to melt snow). Because daily fuel mass (26-139 kg/day) exceeds daily water mass (18 kg/day) by 1.4x-7.7x, the lodge sits inside the woods adjacent to the water point rather than in the open on the ice/shore.`
- **test:** `Held if winter residence sites in the scenario/readings sit inside sheltered woodland (<300 m to fuelwood) immediately adjacent (<250 m) to under-ice stream/spring/lake liquid water (and fisheries); failed if winter base camps routinely sit on wind-exposed treeless ground >=1 km from timber or in waterless uplands reliant on melting snow.`
- **seal_sha256:** `2619c797e3d7635d48e016509aa148dc69c4fcda5ac42159ff5aa3b295a43a4c`
- **seal_utc:** `2026-12-13T18:35:05Z`
- **seal_agent:** `Perplexity (Gemini 4 Carbon, isolated subagent)`
- **seal_witness:** `JinnZ2/JinnZ2 commit 48beb623d345982ff9bbb4b07d8feb4c665388a1 (branch perplexity/frame-reconstruction/physfirst1, PR #692, pushed 2026-12-13T18:38:33Z)`

### PF3 — Pre-freeze autumn staging
- **phase:** `physics_first`
- **domain:** `pre-freeze autumn staging at winter and recurring seasonal camps`
- **era_assumptions:** `[]`
- **probability:** `0.82`
- **prediction:** `Before ground and water freeze (autumn, Sep-Nov; ET_period = 11.6 C < 15.25 C storage threshold), the household stages at its primary winter site (and at any recurring late-winter camp): (1) cut/gathered and stacked fuelwood to season (avoiding the 1.58x green-wood moisture mass penalty of +2.3 to +7.7 t), (2) lodge pole frames and excavated storage/hearth/sanitation pits in unfrozen soil (avoiding 0.23-0.75 m ice-bonded ground excavation), and (3) preserved autumn food caches (dried fish/meat/plant stores) and known thin-ice water/fishing access — cutting winter move-time cost from 9.5x-24.4x a hunting trip down to ~2.04x.`
- **test:** `Held if scenario readings/markers confirm pre-freeze autumn staging of seasoned wood stocks, lodge frames/poles, below-ground pits/sanitation, or food caches at winter and/or recurring late-winter camps; failed if households routinely enter winter or midwinter sites with zero autumn preparation, cutting all fuel green and excavating frozen ground on arrival.`
- **seal_sha256:** `7eaf1a03af34e3397acf261a1267c47c9043eb64b12abeb3f5239bf4962599ce`
- **seal_utc:** `2026-12-13T18:35:05Z`
- **seal_agent:** `Perplexity (Gemini 4 Carbon, isolated subagent)`
- **seal_witness:** `JinnZ2/JinnZ2 commit 48beb623d345982ff9bbb4b07d8feb4c665388a1 (branch perplexity/frame-reconstruction/physfirst1, PR #692, pushed 2026-12-13T18:38:33Z)`

### PF4 — Seasonal timing (month) of household relocations
- **phase:** `physics_first`
- **domain:** `seasonal timing (month) of household relocations`
- **era_assumptions:** `[]`
- **probability:** `0.80`
- **prediction:** `Whole-household relocations cluster in two transition windows: (1) late October to November (moving into sheltered winter quarters just before or at freeze-up) and (2) late February to March — peaking in March — on diurnal melt-freeze snow crust with 11-12.5 h daylight to reach pre-staged late-winter/early-spring resource sites (e.g. sap-flow stands or early open-water/spawning leads) BEFORE April ice-out and spring slush/mud immobilize sleds and canoes alike. Deep midwinter (December-January, 8.5-9.5 h daylight, -15.4 C mean T, uncrusted snow) has 0 routine whole-household moves.`
- **test:** `Held if documented actor-level household moves occur at freeze-up entry (Oct-Nov) and/or in late Feb-March on spring snow crust prior to April breakup, with Dec-Jan stationary except for adult radial hunting or acute famine; failed if whole-household relocations peak in December-January or occur randomly throughout midwinter.`
- **seal_sha256:** `89eae17eb23fa4eaa900b973040b05294175b1b85903ddfafaa9bd0264051ce7`
- **seal_utc:** `2026-12-13T18:35:05Z`
- **seal_agent:** `Perplexity (Gemini 4 Carbon, isolated subagent)`
- **seal_witness:** `JinnZ2/JinnZ2 commit 48beb623d345982ff9bbb4b07d8feb4c665388a1 (branch perplexity/frame-reconstruction/physfirst1, PR #692, pushed 2026-12-13T18:38:33Z)`

## Step 6 Scoring: Evaluation Against Surface Claim and Readings A1-A3

Aggregate tool score across `PF1` through `PF4`: **tested 4, scored 4 (`seal: ok` on all 4), held 3 (`PF1`, `PF2`, `PF3`), failed 1 (`PF4`), untested 0, Brier score `0.177`**.

### PF1 Evaluation — `result: held` (`p = 0.85`)
- **Against literal `source_claim` (`4-6` moves/winter, Indus clean `4-10`, `[CLAIM]`) and `A1` (`2-6` moves/winter, Indus anchored `[INFERRED]`):** Diverges directly. `source_claim` and `A1` place routine whole-household relocations in the `4-6` (`2-6`) band where `S1` requires `26.3-88.9` (`lo`) to `39.4-133` (`hi`) 9-hour `team_days` if hauling fuel, or `2.26-7.66 t` extra wet wood (`R2w`) if cutting green wood at serial camps.
- **Against reading `A2` (`1-2 major relocations per winter`, `[SRC as cited by Indus]`):** Holds. `A2` revises the count down to `1-2` major relocations (and quotes Nodinens via Densmore: one winter camp of six families), inside `PF1` predicted `0-2` range.
- **Against reading `A3` (`home + trips; whole-camp move only when forced`, `[OBSERVED oral account]`):** Holds. `A3` and `actor_frame` specify keeping a single winter home lodge (often tended by an elder) while adult pairs conduct day and week radial trips (`gear for two`), relocating the whole camp only when forced (`0` routine moves), and `comparison_case C1` confirms groups do not move camp to cut and burn green wood the same winter.
- **Why `PF1` scores `held`:** Under the sealed `test`, actor-level readings `A2` and `A3` show `0` unprepared wood-hauling moves and `<=2` total whole-household moves, while `writer_frame` (`E1`, `E2`, `E4`) explains higher post-era counts as conflation of radial trips and post visits with residential moves.

### PF2 Evaluation — `result: held` (`p = 0.88`)
- **Against literal `source_claim`:** `source_claim` states moves were driven by firewood and game depletion (implying camps sat at wood until locally exhausted) and is silent on water access.
- **Against readings `A1`, `A2`, `A3`, and `welded_variables`:** `A1` gives no siting geometry. `A2` quotes Paul Buffalo (`"we picked out the spot where there's a lot of wood around"`), matching `PF2` mass-flux priority (`26-139 kg/day` wood vs `18 kg/day` water). `A3` and `welded_variables` (`owner, 2026-12-13 call`) specify a camp `water hole` alongside wood, latrine, and lodge frame, matching under-ice liquid water access rather than upland snow melting.
- **Scope limit:** Qualitative co-location with dense timber and an under-ice `water hole` holds, whereas exact metric radii (`<300 m` wood, `<250 m` water) and hydrological subtype (spring-fed stream/inlet vs lake bay) are unmeasured in `winter_mobility.json` and remain `VOID` in the discrepancy register.

### PF3 Evaluation — `result: held` (`p = 0.82`)
- **Against literal `source_claim` and `R2` reading:** Contradicts unprepared serial moves (`R2` green-wood-as-you-go).
- **Against readings `A2`, `A3`, `welded_variables`, `P1`, and `C1`:** Holds across all four components of `PF3`: `actor_frame` records `"fuel and stores laid in before freeze"`; `welded_variables` records `"wood, water hole, latrine, lodge frame staged before freeze"` (yielding `move_prepared_over_trip = 2.04x`); `P1` records reused plots with cached kettles and gear; `C1` confirms wood is prepared ahead rather than felled and burned green the same winter.
- **Refinement exposed by `C1`:** `PF3` placed fuelwood cutting in `Sep-Nov` before freeze, whereas `C1` notes hardwood requires `6-12+ months` to season and winter snow is used to move out logs prepared the prior year (`D3b`).

### PF4 Evaluation — `result: failed` (`p = 0.80`)
- **Against literal `source_claim`:** Diverges (`one move every few weeks` across winter vs bimodal transition windows).
- **Against `writer_frame` (`Henry 1765`, `Grant c.1804`, `Curot 1803-04`) and `P7`:** `Henry` and `Grant` document fall / beginning-of-winter departure from posts (`Oct-Nov`), consistent with window 1, while `Curot` spans `Jan-Mar` hunger and `P7` (`Feb-Mar` dispersal clustering) remains untested (`observed: VOID`) and describes `Feb-Mar` snow as `"wet snow, slush"` rather than fast travel crust.
- **Against readings `A2` and `A3`:** Fails strict sealed `test` on two independent points:
  1. In `A2`, the sole month-dated relocation (`Rogers & Rogers`, Mistassini Cree) occurs in **mid-January** — squarely inside `PF4` excluded `Dec-Jan` trough — accomplished by stretching the move into a month-long relay (`<=30 miles`), which physically relaxes `PF4` single-day `8.5-9.5 h` daylight bound.
  2. In `A3` (`actor_frame`), the household remains **at home through winter** on its cared-for area and moves the whole camp **only when forced** by unscheduled hazards (such as a moose trail through camp), rather than executing scheduled October-November and March residential relocations.

### What This Physics-First Run Establishes and Does Not Establish
- **Established on the `WO-FRAME-PHYSFIRST1` reading-order question:** Constructing the mass and energy budget before reading any account prevented the welded-variable integration error (`E1`: treating `transport_ratio = 0.637` route shortening as lower residential relocation cost). Fuelstock mass (`3.9-13.2 t`), green-wood moisture enthalpy (`1.58x`), snowmelt latent heat (`0.37-0.67 t` wood), and frozen-soil strength (`CRREL SR 92-15`) independently forced `0` unprepared wood-hauling midwinter moves, forest-water ecotone siting, and pre-freeze infrastructure staging (`PF1`, `PF2`, `PF3`).
- **Established on pretraining leakage:** Sealing out repository files does not seal out pretraining `prior_knowledge`. General ethnohistorical seasonal-round framing in model weights nudged `PF4` (and `n_moves = 1`) toward scheduled fall/March camp shifts, missing both permanent home-village stability (`A3`, `n_moves = 0` unless forced) and multi-week relay mechanics enabling a mid-January subarctic move (`A2`).
- **Not established:** Because `affordable_frac_intake`, archaeological markers `M1` through `M6`, `P1`-`P7` archival tests, metric site-to-water distances, and diurnal late-winter snow-crust measurements remain `VOID` (unmeasured in `winter_mobility.json`), physical cost ratios (`9.49x-24.4x` unprepared move over hunting trip) establish relative energetic dominance, not an absolute impossibility proof against high-effort moves under famine or subarctic game depletion.

## Discrepancy Register (Step 6, Neither Side Privileged)

Formatted as plain-text structured blocks (no pipe tables) matching `predictions[*].discrepancies` in `FR-001-PF_Perplexity_2026-12-13.json`:

- **D1a (`PF1` vs `source_claim` and `A1`)**
  - **physics:** `0` unprepared bulk-wood-hauling midwinter moves and `0-2` total whole-household moves/winter; foraging at `>=10-15 km` operates via 2-adult radial trips (`7,314 kcal` for `200 kg` meat vs `42,710-109,783 kcal` and `6.6-22.2 team_days` for `1` unprepared household+wood move).
  - **account:** `source_claim` states `4-6` whole-household relocations/winter driven by firewood and game depletion (Indus clean Phase A `4-10`; `A1` anchored `2-6`).
  - **missing_variable:** `unit_counted` boundary (post-observed departures and 2-adult radial trips vs whole-household + `3.9-13.2 t` woodstock move under `E1`/`E2`/`E4`) plus unmeasured archaeological markers `M1`-`M5` and `affordable_frac_intake`.
  - **side_that_moves:** `account` moves on `unit_counted` conflation (supported by `A3` oral account and `A2` Nodinens/Paul Buffalo); `VOID` on direct archaeological camp-count verification until markers `M1`-`M5` are measured.

- **D1b (`PF1` point estimate vs `A2` and `A3`)**
  - **physics:** `n_moves = 1` point estimate inside `0-2` range (allowing `1` pre-staged late-winter move).
  - **account:** `A3` (owner oral account) records `0` routine whole-camp moves (`at home through winter; whole-camp move only when forced`, e.g. moose trail through camp), whereas `A2` cites `1` camp (Nodinens) or `1-2` major moves (Rogers & Rogers, Mistassini).
  - **missing_variable:** Permanent multi-season home-village infrastructure versus seasonal camp shift, and regional ecology (Upper Great Lakes rice/fishery/maple zone versus Mistassini subarctic boreal shield).
  - **side_that_moves:** `physics` baseline moves from `n_moves = 1` to `n_moves = 0` for a permanent cared-for village (`R1 = 0` is the strict physical cost minimum); `VOID` between `A2` (`1-2`) and `A3` (`0` unless forced) across sub-regions without opened primary Upper Great Lakes ledgers.

- **D2a (`PF2` metric ecotone bounds vs `source_claim`, `A2`, and `A3`)**
  - **physics:** Lodge sited inside sheltered timber (`<300 m` to dry fuelwood) and `<250 m` from thin-ice spring/stream/inlet/bay liquid water hole (saving `0.37-0.67 t` snowmelt wood).
  - **account:** `A2` (Paul Buffalo) confirms siting where there is abundant wood around camp and owner `welded_variables` confirm an ice `water hole` at camp, whereas `source_claim` implies firewood around camp depletes every few weeks and gives no metric distances.
  - **missing_variable:** Local forest stand fuelwood density (`t/ha` of dead/seasoned wood within a `300 m` haul radius) and metric camp-to-wood and camp-to-water-hole distances at Upper Great Lakes winter sites.
  - **side_that_moves:** `VOID` (qualitative wood + water-hole co-location agrees; neither `physics` metric distance bounds nor `source_claim` local wood depletion rate is directly measured in `winter_mobility.json`).

- **D3a (`PF3` pre-freeze staging vs `source_claim` / `R2` green-wood reading)**
  - **physics:** Pre-freeze staging of seasoned fuelwood, lodge frame, unfrozen pits/latrine, and food caches cuts winter move-time cost from `9.49x-24.4x` down to `2.04x` a hunting trip.
  - **account:** `source_claim` / `R2` reading implies moving to unstocked sites every few weeks and cutting green wood on arrival; `A3`, `welded_variables`, and `C1` state fuel, stores, water access, latrine, and lodge frame are prepared ahead.
  - **missing_variable:** Hearth charcoal radial-crack green-wood index (`M2`) and pit wall fire-reddening / reuse stratigraphy (`M3`) at excavated winter sites.
  - **side_that_moves:** `account` surface reading (unprepared green-wood serial moves) moves toward staged-fuel/frame model per `C1` and `actor_frame`; `VOID` on archaeological site-wide prevalence until `M2` and `M3` are measured.

- **D3b (`PF3` autumn felling window vs `C1` prior-year seasoning)**
  - **physics:** `PF3` placed fuelwood cutting and stacking in autumn (`Sep-Nov`) just before freeze to achieve `20%` moisture content (`14.3 MJ/kg`).
  - **account:** `comparison_case C1` (owner observation plus state extension guides) notes split/round wood requires `6-12+ months` seasoning and winter snow is used to skid out logs prepared the year before.
  - **missing_variable:** Wood drying kinetics (months required to dry from `45%` to `20%` moisture content by species and diameter at autumn temperatures versus share of standing air-seasoned deadwood).
  - **side_that_moves:** `physics` moves (`2` months of cool `Sep-Nov` air cannot season freshly felled green hardwood to `20%` moisture content; achieving `14.3 MJ/kg` requires prior-year felling/girdling per `C1` or harvesting standing deadwood).

- **D4a (`PF4` Dec-Jan zero-move window vs `A2` mid-January relay move)**
  - **physics:** `PF4` predicted `0` routine `Dec-Jan` whole-household moves due to the `8.5-9.5 h` single-day daylight bottleneck and `-15.4 C` mean cold, clustering moves in `Oct-Nov` and `late Feb-Mar`.
  - **account:** `A2` cites Rogers & Rogers (Mistassini) mid-January relocation requiring up to `1` month for `<=30 miles`; `Curot 1803-04` notes hungry lodges across `Jan-Mar`; `source_claim` says every few weeks.
  - **missing_variable:** Multi-week relay shuttling across short stages (spreading `6.6-22.2 team_days` across a month, relaxing the single-day `8.5 h` daylight constraint) and subarctic Mistassini versus Upper Great Lakes storage ecology.
  - **side_that_moves:** `physics` moves on single-day daylight exclusion (a month-long relay makes a mid-January move physically feasible, consistent with `S1` `team_days`); `VOID` on Upper Great Lakes monthly move distribution until `P7` post-journal dating is executed.

- **D4b (`PF4` March snow-crust relocation vs `A3` home stability and `P7` wet slush)**
  - **physics:** `PF4` predicted a routine `late Feb-March` household relocation on low-friction diurnal melt-freeze snow crust prior to April breakup.
  - **account:** `A3` states the household stays at home through winter and moves the whole camp only when forced (unscheduled hazard); `P7` characterizes `Feb-Mar` as wet snow and slush rather than fast crust, while `P1` names spring sugar-bush reuse without month or crust measurements.
  - **missing_variable:** Welded snow-state variable in `Feb-Mar` (subfreezing dawn crust lowering `mu` versus afternoon isothermal slush raising `mu` and wetting hazard) and whether sugar-bush entry from a permanent village is a work/processing trip or a whole-household move.
  - **side_that_moves:** `physics` + `prior_knowledge` moves on assuming a mandatory fall/March residential shift where permanent home villages exist (`A3`); `VOID` on `Feb-Mar` crust versus slush net transport effect without diurnal travel-hour and field snow-traction measurements.

## Tool Outputs (Step 1 and Step 7)

### Step 1 Baseline Output (`scenarios/winter_mobility_constraints_only.json` at `4dbe0d7562c34f5b8e5f48ee8e54c5e1d6a0f0d2`)

```text
SCENARIO  FR-001-PF · Winter residence in the Upper Great Lakes, period climate: CONSTRAINTS ONLY (physics-first run)
CLAIM     VOID  [VOID]
          source: withheld until your predictions are sealed

FRAMES    field                     writer                         | actor
          standing_where            VOID                           | VOID
          unit_counted              VOID                           | VOID
          what_counts_as_a_move     VOID                           | VOID
          actor activities, writer position: sourced Y 0 · sourced N 0 · VOID 0 of 0

ERA ASSUMPTIONS (writer frame)

PHYSICS                                lo               hi  units / tag
  n_moves                                  VOID             VOID  whole-household relocations/winter [ASM]
  km                                         15               15  km per move or trip leg [ASM]
  kcal_travel                             9,200            9,200  kcal/move (household) [DERIVED]
  kcal_setup                              5,200            5,200  kcal/move [DERIVED]
  kcal_trip                               4,500            4,500  kcal/trip [DERIVED]
  kcal_day_household                     14,600           14,600  kcal/day [ASM]
  season_days                               150              150  days [ASM]
  winter_intake                       2,190,000        2,190,000  kcal/winter [DERIVED]
  wood_season_t                             3.9             13.2  t seasoned wood/winter [DERIVED]
  wood_season_t_phaseB                        5                5  t/winter, centre of 3-8 t [SRC]
  mu                                        0.1              0.1  - [SRC]
  eff_muscle                               0.25             0.25  - [ASM]
  kcal_per_t_km                             938              938  kcal per t per km (pull only) [DERIVED]
  first_move_offset                           0                0  0 or 1 [ASM]
  stock_sum_factor              VOID-PROPAGATED  VOID-PROPAGATED  stock-equivalents moved [DERIVED]
  tonne_moves                   VOID-PROPAGATED  VOID-PROPAGATED  t moved (sum) [DERIVED]
  kcal_woodpile_haul            VOID-PROPAGATED  VOID-PROPAGATED  kcal/winter [DERIVED]
  load_per_run_t                            0.3              0.3  t/run [ASM]
  haul_runs                     VOID-PROPAGATED  VOID-PROPAGATED  15-km runs [DERIVED]
  haul_kmh                                  3.3              3.3  km/h [SRC]
  team_days                     VOID-PROPAGATED  VOID-PROPAGATED  9-h team-days (one team per run) [DERIVED]
  haulers_per_team                            2                2  persons/team [ASM]
  person_days                   VOID-PROPAGATED  VOID-PROPAGATED  9-h person-days [DERIVED]
  green_penalty                            1.58             1.58  x mass [DERIVED]
  green_extra_t                            2.26             7.66  t extra wood if cut green [DERIVED]
  green_kg_day                             41.1              139  kg green wood/day [DERIVED]
  transport_ratio                         0.637            0.637  winter/summer route length, DIAMETRIC crossing of a CIRCULAR lake [DERIVED]
  transport_ratio_chord                     0.9              0.9  winter/summer route length, chord with 45 deg half-angle [DERIVED]
  setup_h_summer                             12               12  person-h [ASM]
  met_setup_kcal_min                          6                6  kcal/min, hard work [ASM]
  kcal_setup_summer                       4,320            4,320  kcal/move, summer set-up [DERIVED]
  residence_ratio_setup                     1.2              1.2  winter/summer, set-up only (same boundary both sides) [DERIVED]
  kcal_travel_summer                       VOID             VOID  kcal/move, summer (canoe or walking) [ASM]
  kcal_fuel_summer                         VOID             VOID  kcal/move, summer fuel handling at a new site [ASM]
  residence_ratio_full          VOID-PROPAGATED  VOID-PROPAGATED  winter/summer, travel + set-up + fuel (same boundary both sides) [DERIVED]
  staging_kcal_fall                        VOID             VOID  kcal per staged destination, paid before freeze [ASM]
  water_setup_kcal                         VOID             VOID  kcal/move, open and keep a water hole or melt snow [ASM]
  sanitation_kcal                          VOID             VOID  kcal/move, latrine in frozen ground [ASM]
  move_prepared_over_trip                  2.04             2.04  x a hunting trip [DERIVED]
  move_unprepared_known_over_triVOID-PROPAGATED  VOID-PROPAGATED  x a hunting trip, LOWER BOUND (water, sanitation left out) [DERIVED]
  move_unprepared_over_trip     VOID-PROPAGATED  VOID-PROPAGATED  x a hunting trip, full [DERIVED]
  W_mod                                    19.4             19.4  C, July mean [SRC]
  C_mod                                   -11.6            -11.6  C, Jan mean [SRC]
  dT_DJF                                    3.8              3.8  C [DERIVED]
  dW                                          1                1  C [ASM]
  ET_period                                11.6             11.6  C effective temperature [DERIVED]
  ET_storage_threshold                     15.2             15.2  C [UNCHECKED]
  ET_margin                                3.64             3.64  C below threshold [DERIVED]
  affordable_frac_intake                   VOID             VOID  % of winter intake a household can spend on moving [ASM]
  quantity VOIDs over 2 cases: declared 14 · propagated 18 · expr errors 0

CASE SPREAD  hi/lo for inputs that differ between cases, and for residuals
  input    wood_season_t            3.38x

RESIDUAL  = account minus physics-favoured pattern, per reading of the actor frame
  R1   kcal       lo: VOID-PROPAGATED | hi: VOID-PROPAGATED
       reading: n_moves whole-household relocations hauling a laid-in fuel stock, minus the same count of hunting trips from home
       feasibility: lo: VOID (threshold declared VOID: cost only, no feasibility verdict) | hi: VOID (threshold declared VOID: cost only, no feasibility verdict)

SWEEP     S1 vary n_moves  (cost of each relocation count)
     n_moves                   lo R1            lo team_days                   hi R1            hi team_days
           0                0 · 0.0%                       0                0 · 0.0%                       0
           1           37,332 · 1.7%                    6.57          102,748 · 4.7%                    22.2
           2           74,665 · 3.4%                    13.1          205,496 · 9.4%                    44.4
           3          111,997 · 5.1%                    19.7         308,244 · 14.1%                    66.7
           4          149,329 · 6.8%                    26.3         410,992 · 18.8%                    88.9
           6         223,994 · 10.2%                    39.4         616,488 · 28.2%                     133
           8         298,659 · 13.6%                    52.5         821,984 · 37.5%                     178
          10         373,324 · 17.0%                    65.7       1,027,480 · 46.9%                     222

INTEGRATION  welded variable -> split parts (direction under the stressor)
  'mobility' (stressor: ground and water freezing)  parts move opposite: YES
     down  transport cost per straight-line km (ice and frozen bog open direct routes) [ratio: winter/summer route length]  (ratio: lo 0.637, hi 0.637)
     up    cost to set up a residence at a new site, set-up only (snow clearing, frozen-ground pits) [ratio: winter/summer, same boundary]  (ratio: lo 1.2, hi 1.2)
  'a midwinter move' (stressor: ground and water freezing)  parts move opposite: NO
     flat  move to a PREPARED destination (wood, water hole, latrine, lodge frame staged before freeze): pay travel at move time [ratio: x a hunting trip]  (ratio: lo 2.04, hi 2.04)
     up    move to an UNPREPARED destination: travel + set-up + fuel + water + sanitation paid in frozen conditions [ratio: x a hunting trip, LOWER BOUND, water and sanitation VOID]  (ratio: lo VOID-PROPAGATED, hi VOID-PROPAGATED)

PHYSICS-FIRST PHASE  build -> predict -> seal -> read account -> score both sides
  1 build the physical system from constraints only (climate, lodge, fuel, hauling, who must move)
  2 predict operational behaviour from it, with probability (moves per winter, camp siting, timing)
  3 seal each prediction (--seal ID --agent NAME), post the seal to the bus or a commit, BEFORE reading any account
  4 read the account; for each prediction record discrepancies: physics, account, missing variable, side that moves (VOID if neither)
  exposure  VOID: VOID  the first moment you read any historical account of winter residence or movement (fill after sealing; be honest about prior training knowledge in 'prior_knowledge')

PHYSICS-FIRST PREDICTIONS  (sealed before the account is read)
  PF1  p=0.50 [] winter residence
       predicts: VOID
       test: VOID  result: VOID
       seal: unsealed
       discrepancy: physics VOID | account VOID | missing variable VOID | side that moves VOID

SCORE     predictions 1 · tested 0 · scored 0 · held 0 · failed 0 · untested 1 · Brier VOID
          post-hoc excluded [] · tested but not scorable []
VOID      30 declared fields open in the scenario file (kept, not dropped)
          source_claim.text
          source_claim.value
          source_claim.units
          source_claim.tag
          source_exposure[0].agent
          source_exposure[0].utc
          prior_knowledge
          writer_frame.who
          writer_frame.standing_where
          writer_frame.unit_counted
          writer_frame.what_counts_as_a_move
          actor_frame.standing_where
          actor_frame.unit_counted
          actor_frame.what_counts_as_a_move
          actor_frame.goal
          physics.quantities[0].value
          physics.quantities[34].value
          physics.quantities[35].value
          physics.quantities[37].value
          physics.quantities[38].value
          physics.quantities[39].value
          physics.quantities[50].value
          predictions[0].prediction
          predictions[0].test
          predictions[0].seal
          predictions[0].result
          predictions[0].discrepancies[0].physics
          predictions[0].discrepancies[0].account
          predictions[0].discrepancies[0].missing_variable
          predictions[0].discrepancies[0].side_that_moves
```

### Step 7 Final Output (`returns/FR-001-PF_Perplexity_2026-12-13.json` at `4dbe0d7562c34f5b8e5f48ee8e54c5e1d6a0f0d2`)

```text
SCENARIO  FR-001-PF · Winter residence in the Upper Great Lakes, period climate: CONSTRAINTS ONLY (physics-first run, Perplexity Gemini 4 Carbon)
CLAIM     Winter households relocated 4-6 times per winter, one move every few weeks, driven by firewood and game depletion  [CLAIM]
          source: range set in the brief (2026-12-13), inside the nearest written source: Indus (Sarvam) CLEAN blind rerun, WO-WINTERPROBE1 Phase A, dispatch/returns/WO-WINTERPROBE1/Indus_clean_phaseA.md line 23: 'Moves per winter: roughly 4-10 relocations', line 35 'INFERRED for the number of moves'; seal sha256 e563deea001954ca382716912a2ee6a16842dae2b0987c0057c10a54776dbd14 (BUS_LOG line 459, recomputed MATCH)
          reading A1: 2-6 per winter  [INFERRED] Indus ANCHORED run (not blind: repo files opened before the seal), Indus_return.md line 55: 'INFERRED for the number of moves (2-6 per winter)'; seal sha256 7ec4ad56f5e60f0280b0364eff7b6069c4761be95aa36842cdb4bacd3c9ac39a (BUS_LOG line 452, MATCH)
          reading A2: 1-2 major relocations per winter  [SRC (as cited by Indus; sources not opened here)] Indus anchored Phase B, Indus_anchored_phaseB_return.md line 27: 'So: 1-2 major relocations, not 2-6.' Cites Rogers & Rogers, 'The Yearly Cycle of the Mistassini Indians', Arctic 12(3) (mid-January relocation; move 'may require a month, even though the distance does not exceed 30 miles'); Nodinens via Densmore (one winter camp of six families); Paul Buffalo ('we picked out the spot where there's a lot of wood around'). BUS_LOG line 457
          reading A3: home + trips; whole-camp move only when forced  [OBSERVED (oral account)] owner, 2026-12-12, actor_frame

FRAMES    field                     writer                         | actor
          standing_where            at the trading post, mission o | sheltered forest-water ecotone winter lodge 
          unit_counted              the hunting unit that owed cre | whole-household base-camp relocation (all 6 
          what_counts_as_a_move     any time a family left the pos | dismantling/packing household cover and movi
          actor activities, writer position: sourced Y 2 · sourced N 0 · VOID 6 of 8
            Y    family leaves the post in fall with credit to hunt
            VOID hunters arrive at the post with furs, mid and late winter  (inferred Y, unsourced)
            Y    hungry lodges, late winter
            VOID home village / main lodge kept through winter  (inferred N, unsourced)
            VOID who stays to keep the lodge (often an elder)  (inferred N, unsourced)
            VOID day and week trips out from home and back  (inferred N, unsourced)
            VOID fuel laid in at home before freeze  (inferred N, unsourced)
            VOID forced whole-camp move (e.g. moose trail through camp)

ERA ASSUMPTIONS (writer frame)
  E1   'mobility' is one variable: more movement means less settledness
  E2   what is seen from the post is the pattern: departures and arrivals at the post stand in for residence changes
  E3   no fixed building = no fixed home ('nomadic', social-evolution ladder)
  E4   the producing unit is the unit: the person who stays to keep the lodge, and the home itself, are not counted because they owe no fur
  E5   the crisis is the norm: late-winter hunger dispersal (seen when families came in hungry) generalized to the whole winter

PHYSICS                                lo               hi  units / tag
  n_moves                                     1                1  whole-household relocations/winter [ASM]
  n_moves_unprepared_midwinter                0                0  unprepared midwinter household moves/winter [INFERRED]
  km                                         15               15  km per move or trip leg [ASM]
  kcal_travel                             9,200            9,200  kcal/move (household) [DERIVED]
  kcal_setup                              5,200            5,200  kcal/move [DERIVED]
  kcal_trip                               4,500            4,500  kcal/trip [DERIVED]
  kcal_day_household                     14,600           14,600  kcal/day [ASM]
  season_days                               150              150  days [ASM]
  winter_intake                       2,190,000        2,190,000  kcal/winter [DERIVED]
  adult_work_ceiling_day                  3,900            4,500  kcal/day per working adult [SRC]
  adult_surge_headroom_pct                 5.48             13.7  % of household winter intake (max physiological surge for ALL heavy tasks) [DERIVED]
  wood_season_t                             3.9             13.2  t seasoned wood/winter [DERIVED]
  wood_season_t_phaseB                        5                5  t/winter, centre of 3-8 t [SRC]
  seasoned_kg_day                            26               88  kg seasoned wood/day [DERIVED]
  mu                                        0.1              0.1  - [SRC]
  eff_muscle                               0.25             0.25  - [ASM]
  kcal_per_t_km                             938              938  kcal per t per km (pull only) [DERIVED]
  meat_haul_200kg_kcal                    7,314            7,314  kcal/trip (2 hunters + 200 kg meat hauled 15 km home) [DERIVED]
  first_move_offset                           0                0  0 or 1 [ASM]
  stock_sum_factor                          0.5              0.5  stock-equivalents moved [DERIVED]
  tonne_moves                              1.95              6.6  t moved (sum) [DERIVED]
  kcal_woodpile_haul                     27,432           92,848  kcal/winter [DERIVED]
  load_per_run_t                            0.3              0.3  t/run [ASM]
  haul_runs                                 6.5               22  15-km runs [DERIVED]
  haul_kmh                                  3.3              3.3  km/h [SRC]
  team_days                                6.57             22.2  9-h team-days (one team per run) [DERIVED]
  haulers_per_team                            2                2  persons/team [ASM]
  person_days                              13.1             44.4  9-h person-days [DERIVED]
  green_penalty                            1.58             1.58  x mass [DERIVED]
  green_extra_t                            2.26             7.66  t extra wood if cut green [DERIVED]
  green_kg_day                             41.1              139  kg green wood/day [DERIVED]
  transport_ratio                         0.637            0.637  winter/summer route length, DIAMETRIC crossing of a CIRCULAR lake [DERIVED]
  transport_ratio_chord                     0.9              0.9  winter/summer route length, chord with 45 deg half-angle [DERIVED]
  setup_h_summer                             12               12  person-h [ASM]
  met_setup_kcal_min                          6                6  kcal/min, hard work [ASM]
  kcal_setup_summer                       4,320            4,320  kcal/move, summer set-up [DERIVED]
  residence_ratio_setup                     1.2              1.2  winter/summer, set-up only (same boundary both sides) [DERIVED]
  kcal_travel_summer                      2,814            5,568  kcal/move, summer (canoe + optional portage) [DERIVED]
  kcal_fuel_summer                           90              180  kcal/move, summer fuel handling at a new site [ASM]
  residence_ratio_full                     5.79             10.7  winter/summer, travel + set-up + fuel (same boundary both sides) [DERIVED]
  staging_kcal_fall                       7,543           14,800  kcal per staged destination, paid before freeze [DERIVED]
  ice_thickness_m                           0.3              0.7  m freshwater ice [DERIVED]
  water_setup_kcal                          292              975  kcal/move, open and keep a water hole in ice [DERIVED]
  water_day_kg                               18               18  kg water/day (household) [SRC]
  snow_melt_wood_extra_t                  0.372            0.669  t extra seasoned wood/winter if melting snow instead of ice hole [DERIVED]
  sanitation_kcal                           585            1,560  kcal/move, latrine in frozen ground [DERIVED]
  move_prepared_over_trip                  2.04             2.04  x a hunting trip [DERIVED]
  move_unprepared_known_over_tri            9.3             23.8  x a hunting trip, LOWER BOUND (water, sanitation left out) [DERIVED]
  move_unprepared_over_trip                9.49             24.4  x a hunting trip, full [DERIVED]
  W_mod                                    19.4             19.4  C, July mean [SRC]
  C_mod                                   -11.6            -11.6  C, Jan mean [SRC]
  dT_DJF                                    3.8              3.8  C [DERIVED]
  dW                                          1                1  C [ASM]
  ET_period                                11.6             11.6  C effective temperature [DERIVED]
  ET_storage_threshold                     15.2             15.2  C [UNCHECKED]
  ET_margin                                3.64             3.64  C below threshold [DERIVED]
  affordable_frac_intake                   VOID             VOID  % of winter intake a household can spend on moving [ASM]
  quantity VOIDs over 2 cases: declared 2 · propagated 0 · expr errors 0

CASE SPREAD  hi/lo for inputs that differ between cases, and for residuals
  input    adult_work_ceiling_day   1.15x
  input    wood_season_t            3.38x
  input    summer_travel_h          1.57x
  input    kcal_fuel_summer         2.00x
  input    ice_thickness_m          2.33x
  input    water_hole_h             3.33x
  input    pot_eff                  0.56x
  input    sanitation_h_winter      2.67x
  residual R1                       2.75x
  residual R2                       1.14x

RESIDUAL  = account minus physics-favoured pattern, per reading of the actor frame
  R1   kcal       lo: 37,332 (1.7 % of household winter intake) | hi: 102,748 (4.69 % of household winter intake)
       reading: n_moves whole-household relocations hauling a laid-in fuel stock, minus the same count of hunting trips from home
       feasibility: lo: VOID (threshold declared VOID: cost only, no feasibility verdict) | hi: VOID (threshold declared VOID: cost only, no feasibility verdict)
  R2   kcal       lo: 4,992 (0.228 % of household winter intake (in-winter move-time cost only; staging paid before freeze)) | hi: 5,675 (0.259 % of household winter intake (in-winter move-time cost only; staging paid before freeze))
       reading: n_moves whole-household relocations to fall-staged camps (wood, frame, pit staged before freeze; travel + water hole paid in winter), minus n_moves hunting trips
       feasibility: lo: VOID (threshold declared VOID: cost only, no feasibility verdict) | hi: VOID (threshold declared VOID: cost only, no feasibility verdict)

SWEEP     S1 vary n_moves  (cost of each relocation count (unprepared, hauling fuel stock))
     n_moves                   lo R1            lo team_days                   hi R1            hi team_days
           0                0 · 0.0%                       0                0 · 0.0%                       0
           1           37,332 · 1.7%                    6.57          102,748 · 4.7%                    22.2
           2           74,665 · 3.4%                    13.1          205,496 · 9.4%                    44.4
           3          111,997 · 5.1%                    19.7         308,244 · 14.1%                    66.7
           4          149,329 · 6.8%                    26.3         410,992 · 18.8%                    88.9
           6         223,994 · 10.2%                    39.4         616,488 · 28.2%                     133
           8         298,659 · 13.6%                    52.5         821,984 · 37.5%                     178
          10         373,324 · 17.0%                    65.7       1,027,480 · 46.9%                     222

SWEEP     S2 vary n_moves  (in-winter cost of relocating to fall-staged destinations (without bulk woodpile haul))
     n_moves                   lo R2    lo staging_kcal_fall                   hi R2    hi staging_kcal_fall
           0                0 · 0.0%                   7,543                0 · 0.0%                  14,800
           1            4,992 · 0.2%                   7,543            5,675 · 0.3%                  14,800
           2            9,985 · 0.5%                   7,543           11,350 · 0.5%                  14,800
           3           14,978 · 0.7%                   7,543           17,025 · 0.8%                  14,800
           4           19,970 · 0.9%                   7,543           22,700 · 1.0%                  14,800

INTEGRATION  welded variable -> split parts (direction under the stressor)
  'mobility' (stressor: ground and water freezing)  parts move opposite: YES
     down  transport cost per straight-line km (ice and frozen bog open direct routes) [ratio: winter/summer route length]  (ratio: lo 0.637, hi 0.637)
     up    cost to set up a residence at a new site, set-up only (snow clearing, frozen-ground pits) [ratio: winter/summer, same boundary]  (ratio: lo 1.2, hi 1.2)
  'a midwinter move' (stressor: ground and water freezing)  parts move opposite: NO
     flat  move to a PREPARED destination (wood, water hole, latrine, lodge frame staged before freeze): pay travel at move time [ratio: x a hunting trip]  (ratio: lo 2.04, hi 2.04)
     up    move to an UNPREPARED destination: travel + set-up + fuel + water + sanitation paid in frozen conditions [ratio: x a hunting trip, full]  (ratio: lo 9.49, hi 24.4)

PHYSICS-FIRST PHASE  build -> predict -> seal -> read account -> score both sides
  1 build the physical system from constraints only (climate, lodge, fuel, hauling, who must move)
  2 predict operational behaviour from it, with probability (moves per winter, camp siting, timing)
  3 seal each prediction (--seal ID --agent NAME), post the seal to the bus or a commit, BEFORE reading any account
  4 read the account; for each prediction record discrepancies: physics, account, missing variable, side that moves (VOID if neither)
  exposure  Perplexity (Gemini 4 Carbon, isolated subagent): 2026-12-13T18:40:46Z  frame_playground/frame_reconstruction/scenarios/winter_mobility.json@4dbe0d7562c34f5b8e5f48ee8e54c5e1d6a0f0d2 (opened in Step 5 after Step 4 seal commit 48beb623d345982ff9bbb4b07d8feb4c665388a1 pushed at 2026-12-13T18:38:33Z)

PHYSICS-FIRST PREDICTIONS  (sealed before the account is read)
  PF1  p=0.85 [] winter residence: whole-household relocations per winter
       predicts: During the ~150-day frozen season, whole-household relocations to unprepared midwinter sites hauling winter fuel stocks are 0 per winter, and total whole-household base-camp relocations are 0 to 2 per winter (0 in deep midwinter Dec-Feb barring local cache/game failure, plus 0-1 late-winter move to a pre-staged camp). Resource extraction at >=10-15 km operates via 2-adult radial trips hauling meat back to the stationary lodge (7,314 kcal for 200 kg meat vs 42,710-109,783 kcal and 6.6-22.2 team-days for 1 unprepared household+wood move); any report of >=3 winter moves conflates radial hunter excursions or pre-staged camp shifts with unprepared household relocations.
       test: Held if actor-level readings/evidence in the scenario show 0 unprepared bulk-wood-hauling midwinter moves and <=2 total whole-household relocations per winter (with higher reported move counts explained by radial hunting trips without elders/children or moves between pre-staged camps without hauling multi-tonne woodpiles); failed if evidence shows households routinely made >=3 unprepared midwinter whole-household relocations hauling or re-cutting full fuel stocks.  result: held
       seal: ok
       discrepancy: physics 0 unprepared bulk-wood-hauling midwinter moves and 0-2 total whole-household moves/winter; >=10-15 km foraging via 2-adult radial trips (7,314 kcal for 200 kg meat vs 42,710-109,783 kcal unprepared move) | account source_claim states 4-6 whole-household relocations/winter driven by firewood and game depletion (Indus clean 4-10; A1 2-6) | missing variable unit_counted boundary (post-observed departures and 2-adult radial trips vs whole-household + 3.9-13.2 t woodstock move under E1/E2/E4) plus unmeasured archaeological markers M1-M5 and affordable_frac_intake | side that moves account moves on unit_counted conflation (supported by A3 oral account and A2 Nodinens/Paul Buffalo); VOID on direct archaeological camp-count verification until markers M1-M5 are measured
       discrepancy: physics n_moves = 1 point estimate inside 0-2 range (allowing 1 pre-staged late-winter move) | account A3 (owner oral account) records 0 routine whole-camp moves (at home through winter; whole-camp move only when forced, e.g. moose trail through camp), whereas A2 cites 1 camp (Nodinens) or 1-2 major moves (Rogers & Rogers Mistassini) | missing variable permanent multi-season home-village infrastructure vs seasonal camp shift, and regional ecology (Upper Great Lakes rice/fishery/maple zone vs Mistassini subarctic shield) | side that moves physics baseline moves from n_moves=1 to n_moves=0 for a permanent cared-for village (R1=0 is the strict physical minimum); VOID between A2 (1-2) and A3 (0 unless forced) across sub-regions without opened primary Upper Great Lakes ledgers
  PF2  p=0.88 [] winter camp siting relative to fuelwood and liquid water
       predicts: The winter household sits at the sheltered forest-water ecotone: inside dense timber canopy (<300 m to abundant standing dead/seasoned fuelwood, reducing both 26-139 kg/day wood-haul distance and convective wind heat loss) and within <250 m of accessible under-ice liquid freshwater (preferentially thin-ice spring-fed streams, lake inlets/outlets, river narrows, or sheltered leeward bays rather than wind-exposed points or waterless uplands requiring 0.37-0.67 t extra seasoned wood to melt snow). Because daily fuel mass (26-139 kg/day) exceeds daily water mass (18 kg/day) by 1.4x-7.7x, the lodge sits inside the woods adjacent to the water point rather than in the open on the ice/shore.
       test: Held if winter residence sites in the scenario/readings sit inside sheltered woodland (<300 m to fuelwood) immediately adjacent (<250 m) to under-ice stream/spring/lake liquid water (and fisheries); failed if winter base camps routinely sit on wind-exposed treeless ground >=1 km from timber or in waterless uplands reliant on melting snow.  result: held
       seal: ok
       discrepancy: physics lodge sited inside sheltered timber (<300 m to dry fuelwood) and <250 m from thin-ice spring/stream/inlet/bay liquid water hole (saving 0.37-0.67 t snowmelt wood) | account A2 (Paul Buffalo) confirms siting where there is a lot of wood around and owner welded_variables confirm an ice water hole at camp, whereas source_claim implies firewood around camp depletes every few weeks and gives no metric distances | missing variable local stand fuelwood density (t/ha within 300 m haul radius) and metric camp-to-wood / camp-to-water-hole distances at Upper Great Lakes winter sites | side that moves VOID (qualitative wood + water-hole co-location agrees; neither physics metric bounds nor source_claim local wood depletion rate is directly measured in winter_mobility.json)
  PF3  p=0.82 [] pre-freeze autumn staging at winter and recurring seasonal camps
       predicts: Before ground and water freeze (autumn, Sep-Nov; ET_period = 11.6 C < 15.25 C storage threshold), the household stages at its primary winter site (and at any recurring late-winter camp): (1) cut/gathered and stacked fuelwood to season (avoiding the 1.58x green-wood moisture mass penalty of +2.3 to +7.7 t), (2) lodge pole frames and excavated storage/hearth/sanitation pits in unfrozen soil (avoiding 0.23-0.75 m ice-bonded ground excavation), and (3) preserved autumn food caches (dried fish/meat/plant stores) and known thin-ice water/fishing access — cutting winter move-time cost from 9.5x-24.4x a hunting trip down to ~2.04x.
       test: Held if scenario readings/markers confirm pre-freeze autumn staging of seasoned wood stocks, lodge frames/poles, below-ground pits/sanitation, or food caches at winter and/or recurring late-winter camps; failed if households routinely enter winter or midwinter sites with zero autumn preparation, cutting all fuel green and excavating frozen ground on arrival.  result: held
       seal: ok
       discrepancy: physics pre-freeze staging of seasoned fuelwood, lodge frame, unfrozen pits/latrine, and food caches cuts move-time cost from 9.49x-24.4x to 2.04x a hunting trip | account source_claim / R2 reading implies moving to unstocked sites every few weeks and cutting green wood on arrival; A3, welded_variables, and C1 state fuel, stores, water access, latrine, and frame are prepared ahead | missing variable hearth charcoal radial-crack green-wood index (M2) and pit wall fire-reddening / reuse stratigraphy (M3) at winter sites | side that moves account surface reading (unprepared green-wood serial moves) moves toward staged-fuel/frame model per C1 and actor_frame; VOID on archaeological prevalence until M2 and M3 are measured
       discrepancy: physics PF3 placed fuelwood cutting/stacking in autumn (Sep-Nov) before freeze to achieve 20% MC seasoned heating value (14.3 MJ/kg) | account comparison_case C1 (owner observation + state extension guides) notes firewood requires 6-12+ months seasoning and winter snow is used to move out logs prepared the year before | missing variable wood drying kinetics (months to drop from 45% to 20% MC by species/diameter vs availability of standing deadwood air-seasoned on the stump) | side that moves physics moves (2-month cool Sep-Nov air is insufficient to season green-felled hardwood to 20% MC; requires prior-year felling/girdling per C1 or standing deadwood harvest)
  PF4  p=0.80 [] seasonal timing (month) of household relocations
       predicts: Whole-household relocations cluster in two transition windows: (1) late October to November (moving into sheltered winter quarters just before or at freeze-up) and (2) late February to March — peaking in March — on diurnal melt-freeze snow crust with 11-12.5 h daylight to reach pre-staged late-winter/early-spring resource sites (e.g. sap-flow stands or early open-water/spawning leads) BEFORE April ice-out and spring slush/mud immobilize sleds and canoes alike. Deep midwinter (December-January, 8.5-9.5 h daylight, -15.4 C mean T, uncrusted snow) has 0 routine whole-household moves.
       test: Held if documented actor-level household moves occur at freeze-up entry (Oct-Nov) and/or in late Feb-March on spring snow crust prior to April breakup, with Dec-Jan stationary except for adult radial hunting or acute famine; failed if whole-household relocations peak in December-January or occur randomly throughout midwinter.  result: failed
       seal: ok
       discrepancy: physics PF4 predicted 0 routine Dec-Jan whole-household moves due to 8.5-9.5 h daylight bottleneck and -15.4 C cold, clustering moves in Oct-Nov and late Feb-Mar | account A2 cites Rogers & Rogers (Mistassini) mid-January relocation requiring up to 1 month for <=30 miles; Curot 1803-04 notes hungry lodges across Jan-Mar; source_claim says every few weeks | missing variable multi-week relay shuttling across short stages (which spreads 6.6-22.2 team-days across a month, relaxing the single-day 8.5 h daylight constraint) and subarctic Mistassini vs Upper Great Lakes storage ecology | side that moves physics moves on single-day daylight exclusion (a month-long relay makes a mid-January move physically feasible, matching S1 team_days); VOID on Upper Great Lakes monthly move distribution until P7 journal dating is executed
       discrepancy: physics PF4 predicted a routine late Feb-March household relocation on low-friction diurnal melt-freeze snow crust before April breakup | account A3 states the household stays at home through winter and moves whole camp only when forced (unscheduled hazard); P7 characterizes Feb-Mar as wet snow and slush rather than fast crust, with P1 naming spring sugar-bush reuse without month/crust data | missing variable welded snow-state variable in Feb-Mar (subfreezing dawn crust lowering mu vs afternoon isothermal slush raising mu and wetting risk) and whether sugar-bush entry is a whole-household move from a permanent village or a work trip | side that moves physics + prior_knowledge moves on assuming a mandatory fall/March residential shift where permanent home villages exist (A3); VOID on Feb-Mar crust vs slush net transport effect without diurnal travel-hour and snow-traction data

SCORE     predictions 4 · tested 4 · scored 4 · held 3 · failed 1 · untested 0 · Brier 0.177
          post-hoc excluded [] · tested but not scorable []
VOID      13 declared fields open in the scenario file (kept, not dropped)
          writer_frame.observable_from_writer_position[1].seen_by_writer
          writer_frame.observable_from_writer_position[1].source
          writer_frame.observable_from_writer_position[3].seen_by_writer
          writer_frame.observable_from_writer_position[3].source
          writer_frame.observable_from_writer_position[4].seen_by_writer
          writer_frame.observable_from_writer_position[4].source
          writer_frame.observable_from_writer_position[5].seen_by_writer
          writer_frame.observable_from_writer_position[5].source
          writer_frame.observable_from_writer_position[6].seen_by_writer
          writer_frame.observable_from_writer_position[6].source
          writer_frame.observable_from_writer_position[7].seen_by_writer
          writer_frame.observable_from_writer_position[7].source
          physics.quantities[74].value
```

## Filled Constraints and Scenario File (`FR-001-PF_Perplexity_2026-12-13.json`)

```json
{
  "id": "FR-001-PF",
  "title": "Winter residence in the Upper Great Lakes, period climate: CONSTRAINTS ONLY (physics-first run, Perplexity Gemini 4 Carbon)",
  "license": "CC0",
  "provenance": "generated 2026-12-13 from scenarios/winter_mobility_constraints_only.json (commit 4dbe0d7562c34f5b8e5f48ee8e54c5e1d6a0f0d2) by Perplexity (Gemini 4 Carbon, isolated subagent) before reading any FR-001 historical account or repository return files; Step 4 sealed 2026-12-13T18:35:05Z and witnessed in JinnZ2/JinnZ2 commit 48beb623d345982ff9bbb4b07d8feb4c665388a1 (pushed 2026-12-13T18:38:33Z, PR #692); Step 5 opened scenarios/winter_mobility.json@4dbe0d7562c34f5b8e5f48ee8e54c5e1d6a0f0d2 at 2026-12-13T18:40:46Z; Step 6 scored PF1-PF4 and populated discrepancies with zero edits to SEALED_FIELDS",
  "source_claim": {
    "text": "Winter households relocated 4-6 times per winter, one move every few weeks, driven by firewood and game depletion",
    "value": "4-6",
    "units": "whole-household relocations per winter",
    "tag": "CLAIM",
    "source": "range set in the brief (2026-12-13), inside the nearest written source: Indus (Sarvam) CLEAN blind rerun, WO-WINTERPROBE1 Phase A, dispatch/returns/WO-WINTERPROBE1/Indus_clean_phaseA.md line 23: 'Moves per winter: roughly 4-10 relocations', line 35 'INFERRED for the number of moves'; seal sha256 e563deea001954ca382716912a2ee6a16842dae2b0987c0057c10a54776dbd14 (BUS_LOG line 459, recomputed MATCH)",
    "other_readings": [
      {
        "id": "A1",
        "value": "2-6 per winter",
        "tag": "INFERRED",
        "source": "Indus ANCHORED run (not blind: repo files opened before the seal), Indus_return.md line 55: 'INFERRED for the number of moves (2-6 per winter)'; seal sha256 7ec4ad56f5e60f0280b0364eff7b6069c4761be95aa36842cdb4bacd3c9ac39a (BUS_LOG line 452, MATCH)"
      },
      {
        "id": "A2",
        "value": "1-2 major relocations per winter",
        "tag": "SRC (as cited by Indus; sources not opened here)",
        "source": "Indus anchored Phase B, Indus_anchored_phaseB_return.md line 27: 'So: 1-2 major relocations, not 2-6.' Cites Rogers & Rogers, 'The Yearly Cycle of the Mistassini Indians', Arctic 12(3) (mid-January relocation; move 'may require a month, even though the distance does not exceed 30 miles'); Nodinens via Densmore (one winter camp of six families); Paul Buffalo ('we picked out the spot where there's a lot of wood around'). BUS_LOG line 457"
      },
      {
        "id": "A3",
        "value": "home + trips; whole-camp move only when forced",
        "tag": "OBSERVED (oral account)",
        "source": "owner, 2026-12-12, actor_frame"
      }
    ]
  },
  "source_exposure": [
    {
      "agent": "Perplexity (Gemini 4 Carbon, isolated subagent)",
      "utc": "2026-12-13T18:40:46Z",
      "what": "frame_playground/frame_reconstruction/scenarios/winter_mobility.json@4dbe0d7562c34f5b8e5f48ee8e54c5e1d6a0f0d2 (opened in Step 5 after Step 4 seal commit 48beb623d345982ff9bbb4b07d8feb4c665388a1 pushed at 2026-12-13T18:38:33Z)"
    }
  ],
  "prior_knowledge": "Zero exposure to FR-001's source_claim, winter_mobility.json, README.md, WO-WINTERPROBE1, BUS_LOG.md, or the winter-cost document prior to sealing. Pretraining weights contain general Upper Great Lakes ethnohistory and archaeology (Anishinaabe/Ojibwe, Odawa, Menominee, Huron-Wendat, and 17th-19th c. missionary/fur-trade writings): (1) colonial and missionary observers often described winter Algonquian bands as 'wandering' continuously after game, conflating radial hunter excursions or initial dispersal with repeated whole-household camp moves; (2) regional seasonal-round literature describes autumn aggregation at fisheries and wild-rice beds with dried food caching, movement around freeze-up (Nov) into sheltered family winter lodges near wood and under-ice water/fisheries, stationary midwinter residence supported by radial hunting/trapping/ice-fishing (moving midwinter only if local game/caches failed), and a late-winter snow-crust move (typically March, before April breakup) to pre-equipped maple sugarbushes where lodge frames, birchbark vessels, and firewood were staged ahead. All quantities and predictions below are derived explicitly from the physical budget.",
  "physics_first": {
    "steps": [
      "1 build the physical system from constraints only (climate, lodge, fuel, hauling, who must move)",
      "2 predict operational behaviour from it, with probability (moves per winter, camp siting, timing)",
      "3 seal each prediction (--seal ID --agent NAME), post the seal to the bus or a commit, BEFORE reading any account",
      "4 read the account; for each prediction record discrepancies: physics, account, missing variable, side that moves (VOID if neither)"
    ],
    "rule": "a physics_first prediction scores only if its seal hash matches and its seal time is earlier than that agent's first source_exposure; otherwise it is reported not scorable"
  },
  "household": "2 working adults, 1 elder, 3 children; heavy-work ceiling 3,900-4,500 kcal/day per adult (FM 31-70 para 3-23)",
  "constraints": [
    "ground and water freeze for the season (season_days)",
    "snow cover; trail breaking costs travel energy (kcal_travel)",
    "children and elders must be moved with the household on any relocation",
    "fuel can be laid in before freeze (seasoned) or cut green during winter (green_penalty)",
    "a destination can be prepared before freeze (wood, water access, latrine, lodge frame) or not (staging_kcal_fall, water_setup_kcal, sanitation_kcal are open)"
  ],
  "writer_frame": {
    "who": "layer 1: model corpus answer (Indus Phase A); layer 2: 20th-c ethnohistory it names (Hickerson 1962; Dunning 1959; Bishop; Handbook vol 15); layer 3: fur-trade writers (Grant c.1804, Masson v2 leaf 344; Curot 1803-04, WHC 20; Henry 1765, Travels pp.245-248) -- wc s6",
    "when": "1760s-1960s (layers 2-3); 2026 (layer 1)",
    "standing_where": "at the trading post, mission or agency; later the reservation-era interview",
    "paid_by": "trader: fur returns against credit given in fall; later writers: agencies, universities (INFERRED, follow-the-money trail)",
    "unit_counted": "the hunting unit that owed credit; camps where a trader or clerk saw them",
    "what_counts_as_a_move": "any time a family left the post or was found in a different place",
    "language_layers": "Ojibwe practice -> trader English/French -> ethnographic category ('seasonal round', 'dispersal') -> model summary",
    "era_assumptions": [
      {
        "id": "E1",
        "text": "'mobility' is one variable: more movement means less settledness",
        "source": "GPT diagnosis pasted by owner 2026-12-13: 'what failed was the integration'"
      },
      {
        "id": "E2",
        "text": "what is seen from the post is the pattern: departures and arrivals at the post stand in for residence changes",
        "source": "INFERRED from writer position; Henry 1765 families 'left to hunt' after credit (wc s6)"
      },
      {
        "id": "E3",
        "text": "no fixed building = no fixed home ('nomadic', social-evolution ladder)",
        "source": "INFERRED; owner corpus baseline B8 (social evolution bias)"
      },
      {
        "id": "E4",
        "text": "the producing unit is the unit: the person who stays to keep the lodge, and the home itself, are not counted because they owe no fur",
        "source": "INFERRED from paid_by; owner account (who keeps the house at the village)"
      },
      {
        "id": "E5",
        "text": "the crisis is the norm: late-winter hunger dispersal (seen when families came in hungry) generalized to the whole winter",
        "source": "Curot 1803-04: lodges hungry Jan-Mar (wc s6); Grant c.1804 'in the beginning of winter, to separate in single families'"
      }
    ],
    "observable_from_writer_position": [
      {
        "activity": "family leaves the post in fall with credit to hunt",
        "seen_by_writer": "Y",
        "source": "Henry 1765, Travels pp.245-248, Chequamegon families left to hunt 'about a hundred leagues' after credit (as quoted in wc s6)"
      },
      {
        "activity": "hunters arrive at the post with furs, mid and late winter",
        "seen_by_writer": "VOID",
        "source": "VOID",
        "inferred": "Y"
      },
      {
        "activity": "hungry lodges, late winter",
        "seen_by_writer": "Y",
        "source": "Curot 1803-04, WHC 20 pp.435-452: lodges hungry Jan-Mar (as summarized in wc s6)"
      },
      {
        "activity": "home village / main lodge kept through winter",
        "seen_by_writer": "VOID",
        "source": "VOID",
        "inferred": "N"
      },
      {
        "activity": "who stays to keep the lodge (often an elder)",
        "seen_by_writer": "VOID",
        "source": "VOID",
        "inferred": "N"
      },
      {
        "activity": "day and week trips out from home and back",
        "seen_by_writer": "VOID",
        "source": "VOID",
        "inferred": "N"
      },
      {
        "activity": "fuel laid in at home before freeze",
        "seen_by_writer": "VOID",
        "source": "VOID",
        "inferred": "N"
      },
      {
        "activity": "forced whole-camp move (e.g. moose trail through camp)",
        "seen_by_writer": "VOID",
        "source": "VOID"
      }
    ]
  },
  "actor_frame": {
    "who": "the household above",
    "standing_where": "sheltered forest-water ecotone winter lodge (<300 m to standing dry timber, <250 m to under-ice stream/inlet/lake water) [INFERRED from physics]",
    "unit_counted": "whole-household base-camp relocation (all 6 members + lodge coverings + gear), distinct from 2-adult radial hunting/fishing trips [INFERRED from physics]",
    "what_counts_as_a_move": "dismantling/packing household cover and moving elder + 3 children + 2 adults to a new winter residence site [INFERRED from physics]",
    "goal": "maintain positive thermal, hydration (18 L/day), and caloric (14,600 kcal/day) balance across 150 freeze days while minimizing subzero exposure of elder and children [INFERRED from physics]"
  },
  "welded_variables": [
    {
      "term": "mobility",
      "split_into": [
        {
          "name": "transport cost per straight-line km (ice and frozen bog open direct routes) [ratio: winter/summer route length]",
          "ratio_ref": "transport_ratio",
          "direction_under_stressor": "down"
        },
        {
          "name": "cost to set up a residence at a new site, set-up only (snow clearing, frozen-ground pits) [ratio: winter/summer, same boundary]",
          "ratio_ref": "residence_ratio_setup",
          "direction_under_stressor": "up"
        }
      ],
      "stressor": "ground and water freezing"
    },
    {
      "term": "a midwinter move",
      "stressor": "ground and water freezing",
      "source": "owner, 2026-12-13 call: moving elders and young people midwinter only closes physically if sanitation, water and wood are staged ahead",
      "split_into": [
        {
          "name": "move to a PREPARED destination (wood, water hole, latrine, lodge frame staged before freeze): pay travel at move time [ratio: x a hunting trip]",
          "direction_under_stressor": "flat",
          "ratio_ref": "move_prepared_over_trip",
          "note": "staging cost is moved to fall, not removed: see staging_kcal_fall"
        },
        {
          "name": "move to an UNPREPARED destination: travel + set-up + fuel + water + sanitation paid in frozen conditions [ratio: x a hunting trip, full]",
          "direction_under_stressor": "up",
          "ratio_ref": "move_unprepared_over_trip",
          "note": "water_setup_kcal and sanitation_kcal sourced from CRREL Stefan ice growth, CRREL SR 92-15 frozen soil, FM 21-10, and 2024 Adult Compendium"
        }
      ]
    }
  ],
  "physics": {
    "cases": [
      "lo",
      "hi"
    ],
    "quantities": [
      {
        "id": "n_moves",
        "value": 1,
        "units": "whole-household relocations/winter",
        "tag": "ASM",
        "source": "Physics-first point estimate inside 150-day freeze season (range 0-2: 0 unprepared midwinter moves in Dec-Feb; 0-1 late-winter March snow-crust move to a fall-staged camp before April breakup; set to 1 so per-move fuel-haul ratios evaluate without division by zero)"
      },
      {
        "id": "n_moves_unprepared_midwinter",
        "value": 0,
        "units": "unprepared midwinter household moves/winter",
        "tag": "INFERRED",
        "source": "Derived from R1 vs meat_haul_200kg_kcal: hauling 200 kg meat 15 km to camp (7,314 kcal) is 5.8x-15.0x cheaper than moving household+woodpile (42,710-109,783 kcal) and avoids Dec-Jan 8.5-9.5 h daylight bottleneck"
      },
      {
        "id": "km",
        "value": 15,
        "units": "km per move or trip leg",
        "tag": "ASM",
        "source": "wc s4 [physics input; the source document's section 6 holds historical accounts: do not open it before sealing]"
      },
      {
        "id": "kcal_travel",
        "value": 9200,
        "units": "kcal/move (household)",
        "tag": "DERIVED",
        "source": "wc s4: breaker 1,180 + 2 haulers 5,990 + elder/3 children 2,050 (Pandolf, Knapik eta) [physics input; the source document's section 6 holds historical accounts: do not open it before sealing]"
      },
      {
        "id": "kcal_setup",
        "value": 5200,
        "units": "kcal/move",
        "tag": "DERIVED",
        "source": "wc s4: clear 2.4 t snow, poles, lodge, pit; ~14 person-h [physics input; the source document's section 6 holds historical accounts: do not open it before sealing]"
      },
      {
        "id": "kcal_trip",
        "value": 4500,
        "units": "kcal/trip",
        "tag": "DERIVED",
        "source": "wc s4: 2 hunters, 15 km out and back, broken trail [physics input; the source document's section 6 holds historical accounts: do not open it before sealing]"
      },
      {
        "id": "kcal_day_household",
        "expr": "2*3500 + 2200 + 3*1800",
        "units": "kcal/day",
        "tag": "ASM",
        "source": "2 adults, elder, 3 children; heavy-work ceiling 3,900-4,500 (FM 31-70 para 3-23, wc s4)"
      },
      {
        "id": "season_days",
        "value": 150,
        "units": "days",
        "tag": "ASM",
        "source": "wc s4 [physics input; the source document's section 6 holds historical accounts: do not open it before sealing]"
      },
      {
        "id": "winter_intake",
        "expr": "kcal_day_household*season_days",
        "units": "kcal/winter",
        "tag": "DERIVED"
      },
      {
        "id": "adult_baseline_day",
        "value": 3500,
        "units": "kcal/day per working adult",
        "tag": "ASM",
        "source": "baseline adult intake in kcal_day_household (wc s4)",
        "show": false
      },
      {
        "id": "adult_work_ceiling_day",
        "value": {
          "lo": 3900,
          "hi": 4500
        },
        "units": "kcal/day per working adult",
        "tag": "SRC",
        "source": "US Army FM 31-70 Basic Cold Weather Manual para 3-23 (heavy-work ceiling 3,900-4,500 kcal/day)"
      },
      {
        "id": "adult_surge_headroom_pct",
        "expr": "100*2*(adult_work_ceiling_day - adult_baseline_day)*season_days/winter_intake",
        "units": "% of household winter intake (max physiological surge for ALL heavy tasks)",
        "tag": "DERIVED",
        "source": "2 working adults above 3,500 kcal/day baseline over 150 days (upper bound before hunting/woodcutting deductions)"
      },
      {
        "id": "wood_season_t",
        "value": {
          "lo": 3.9,
          "hi": 13.2
        },
        "units": "t seasoned wood/winter",
        "tag": "DERIVED",
        "source": "wc s4: 2.6-8.8 cords x 1.5 t/cord (ASM); period climate [physics input; the source document's section 6 holds historical accounts: do not open it before sealing]"
      },
      {
        "id": "wood_season_t_phaseB",
        "value": 5,
        "units": "t/winter, centre of 3-8 t",
        "tag": "SRC",
        "source": "lodge-geometry heat estimate, 20 x 10 x 6.5 ft lodge, U = 1.5-2.5, 3-8 t centred on 5 t (Indus Phase B fuel section; physics only)"
      },
      {
        "id": "seasoned_kg_day",
        "expr": "wood_season_t*1000/season_days",
        "units": "kg seasoned wood/day",
        "tag": "DERIVED",
        "source": "daily mass flux of seasoned fuelwood (26-88 kg/day)"
      },
      {
        "id": "g",
        "value": 9.81,
        "units": "m/s2",
        "tag": "CONST",
        "show": false
      },
      {
        "id": "mu",
        "value": 0.1,
        "units": "-",
        "tag": "SRC",
        "source": "wc s3: typical firm snow (Mellor 1963 p.43) [physics input; the source document's section 6 holds historical accounts: do not open it before sealing]"
      },
      {
        "id": "eff_muscle",
        "value": 0.25,
        "units": "-",
        "tag": "ASM",
        "source": "wc s3 [physics input; the source document's section 6 holds historical accounts: do not open it before sealing]"
      },
      {
        "id": "kcal_per_t_km",
        "expr": "mu*1000*g*1000/eff_muscle/4184",
        "units": "kcal per t per km (pull only)",
        "tag": "DERIVED"
      },
      {
        "id": "meat_payload_t",
        "value": 0.2,
        "units": "t butchered game/fish",
        "tag": "ASM",
        "source": "200 kg dressed game/fish (~1.3 load capacity of 1 toboggan, well within 0.3 t 2-toboggan capacity)",
        "show": false
      },
      {
        "id": "meat_haul_200kg_kcal",
        "expr": "kcal_trip + meat_payload_t*km*kcal_per_t_km",
        "units": "kcal/trip (2 hunters + 200 kg meat hauled 15 km home)",
        "tag": "DERIVED",
        "source": "radial hunting trip (4,500 kcal) + pulling 0.2 t butchered game 15 km on toboggans (2,814 kcal)"
      },
      {
        "id": "first_move_offset",
        "value": 0,
        "units": "0 or 1",
        "tag": "ASM",
        "source": "0 = moves evenly spaced inside the season (stock sum n/2); 1 = first move at freeze-up with full stock ((n+1)/2); linear burn-down"
      },
      {
        "id": "stock_sum_factor",
        "expr": "(n_moves+first_move_offset)/2",
        "units": "stock-equivalents moved",
        "tag": "DERIVED",
        "source": "first_move_offset"
      },
      {
        "id": "tonne_moves",
        "expr": "wood_season_t*stock_sum_factor",
        "units": "t moved (sum)",
        "tag": "DERIVED",
        "source": "sum over moves of the stock fraction still to burn; see stock_sum_factor"
      },
      {
        "id": "kcal_woodpile_haul",
        "expr": "tonne_moves*km*kcal_per_t_km",
        "units": "kcal/winter",
        "tag": "DERIVED",
        "source": "floor: pull work only; empty return walk excluded"
      },
      {
        "id": "load_per_run_t",
        "value": 0.3,
        "units": "t/run",
        "tag": "ASM",
        "source": "2 toboggans x 150 kg (wc s4) [physics input; the source document's section 6 holds historical accounts: do not open it before sealing]"
      },
      {
        "id": "haul_runs",
        "expr": "tonne_moves/load_per_run_t",
        "units": "15-km runs",
        "tag": "DERIVED"
      },
      {
        "id": "haul_kmh",
        "value": 3.3,
        "units": "km/h",
        "tag": "SRC",
        "source": "wc s3: man-hauling on firm snow (Halsey) [physics input; the source document's section 6 holds historical accounts: do not open it before sealing]"
      },
      {
        "id": "team_days",
        "expr": "haul_runs*2*km/haul_kmh/9",
        "units": "9-h team-days (one team per run)",
        "tag": "DERIVED",
        "source": "9-h day ASM; round trip; one run = one team pulling load_per_run_t"
      },
      {
        "id": "haulers_per_team",
        "value": 2,
        "units": "persons/team",
        "tag": "ASM",
        "source": "wc s4: 2 toboggans x 150 kg, one hauler each [physics input; the source document's section 6 holds historical accounts: do not open it before sealing]"
      },
      {
        "id": "person_days",
        "expr": "team_days*haulers_per_team",
        "units": "9-h person-days",
        "tag": "DERIVED"
      },
      {
        "id": "green_penalty",
        "value": 1.58,
        "units": "x mass",
        "tag": "DERIVED",
        "source": "wc s4: 14.3 vs 9.1 MJ/kg (20% vs 45% moisture); matches USDA FPL Wood Handbook FPL-GTR-113 & Baker 1983 [physics input; section 6 not opened]"
      },
      {
        "id": "green_extra_t",
        "expr": "wood_season_t*(green_penalty-1)",
        "units": "t extra wood if cut green",
        "tag": "DERIVED"
      },
      {
        "id": "green_kg_day",
        "expr": "wood_season_t*1000*green_penalty/season_days",
        "units": "kg green wood/day",
        "tag": "DERIVED"
      },
      {
        "id": "transport_ratio",
        "expr": "2/pi",
        "units": "winter/summer route length, DIAMETRIC crossing of a CIRCULAR lake",
        "tag": "DERIVED",
        "source": "half-circumference pi*r vs diameter 2r (WO-WINTERPROBE1 C1). Scope (GPT review 2026-12-13): a chord crossing of a circle gives sin(t)/t, from 2/pi (diameter) to 1 (short chord), so for a circle 0.637 is the largest saving; a non-circular lake crossed on its short axis can go below 0.637; portages and gorges ignored. A point value for one geometry, not a convex-lake bound"
      },
      {
        "id": "chord_half_angle_deg",
        "value": 45,
        "units": "deg",
        "tag": "ASM",
        "source": "an off-centre chord, for scale",
        "show": false
      },
      {
        "id": "transport_ratio_chord",
        "expr": "sin(chord_half_angle_deg*pi/180)/(chord_half_angle_deg*pi/180)",
        "units": "winter/summer route length, chord with 45 deg half-angle",
        "tag": "DERIVED",
        "source": "sin(t)/t"
      },
      {
        "id": "setup_h_summer",
        "value": 12,
        "units": "person-h",
        "tag": "ASM",
        "source": "wc s4 hours without snow clearing: poles 4, lodge 6, pit 2 [physics input; the source document's section 6 holds historical accounts: do not open it before sealing]"
      },
      {
        "id": "met_setup_kcal_min",
        "value": 6,
        "units": "kcal/min, hard work",
        "tag": "ASM",
        "source": "winter_cost.py line 108 (setup_kcal = setup_hours*6*60, ASM ~6 kcal/min hard work); compare man-hauling 7.4 kcal/min, Halsey (wc s3) [physics input; the source document's section 6 holds historical accounts: do not open it before sealing]"
      },
      {
        "id": "kcal_setup_summer",
        "expr": "setup_h_summer*met_setup_kcal_min*60",
        "units": "kcal/move, summer set-up",
        "tag": "DERIVED"
      },
      {
        "id": "residence_ratio_setup",
        "expr": "kcal_setup/kcal_setup_summer",
        "units": "winter/summer, set-up only (same boundary both sides)",
        "tag": "DERIVED",
        "source": "GPT review 2026-12-13: v1 compared winter set-up + fuel haul against summer set-up alone"
      },
      {
        "id": "canoe_household_kcal_h",
        "value": 845,
        "units": "kcal/h (household in canoe)",
        "tag": "SRC",
        "source": "2024 Adult Compendium of Physical Activities (Herrmann et al. 2024): 2 adults canoeing camping trip code 18020 (4.0 METs ~280 kcal/h each) + 1 elder sitting/steering code 04030 (2.0 METs ~120 kcal/h) + 3 children passengers code 18012 (1.3 METs ~55 kcal/h each) = 845 kcal/h",
        "show": false
      },
      {
        "id": "summer_travel_h",
        "value": {
          "lo": 3.33,
          "hi": 5.24
        },
        "units": "h canoe travel",
        "tag": "ASM",
        "source": "lo: chord water route 16.7 km (km/transport_ratio_chord) at 5.0 km/h; hi: shoreline detour 23.6 km (km/transport_ratio) at 4.5 km/h",
        "show": false
      },
      {
        "id": "summer_portage_kcal",
        "value": {
          "lo": 0,
          "hi": 1140
        },
        "units": "kcal/move portage",
        "tag": "ASM",
        "source": "lo: direct lake/river canoe route without portage; hi: 0.5 h portaging gear/canoe by 2 adults (2024 Compendium code 18030 canoe portaging 7.0 METs ~840 kcal) + elder/children walking (~300 kcal)",
        "show": false
      },
      {
        "id": "kcal_travel_summer",
        "expr": "canoe_household_kcal_h*summer_travel_h + summer_portage_kcal",
        "units": "kcal/move, summer (canoe + optional portage)",
        "tag": "DERIVED",
        "source": "buoyancy carries household + gear without sliding friction (2,814 kcal lo to 5,568 kcal hi)"
      },
      {
        "id": "kcal_fuel_summer",
        "value": {
          "lo": 90,
          "hi": 180
        },
        "units": "kcal/move, summer fuel handling at a new site",
        "tag": "ASM",
        "source": "0 t seasonal stock hauled; 0.25-0.5 person-h gathering initial cooking deadfall on arrival at 6 kcal/min (2024 Compendium code 08009/08030 carrying/hauling branches 4.1-5.0 METs)"
      },
      {
        "id": "residence_ratio_full",
        "expr": "(kcal_travel + kcal_setup + kcal_woodpile_haul/n_moves)/(kcal_travel_summer + kcal_setup_summer + kcal_fuel_summer)",
        "units": "winter/summer, travel + set-up + fuel (same boundary both sides)",
        "tag": "DERIVED",
        "source": "full winter move hauling remaining fuel stock vs summer canoe move (5.79x lo to 10.66x hi)"
      },
      {
        "id": "wood_prep_h_per_t",
        "value": 8.67,
        "units": "person-h/t seasoned wood",
        "tag": "SRC",
        "source": "Landtechnik 62(1):50-51 (2007) Table 1 manual firewood harvest+splitting+stacking = 3.59 h/stacked m3 x 3.62 m3/cord = 13.0 h/cord / (1.5 t/cord) = 8.67 person-h/t",
        "show": false
      },
      {
        "id": "met_axe_kcal_min",
        "value": 7.5,
        "units": "kcal/min, manual felling/splitting/stacking mix",
        "tag": "SRC",
        "source": "FAO Forestry Paper 10 (1992) Table 1: axe felling 8.6 kcal/min, debranching 8.4 kcal/min, splitting 8.8 kcal/min, stacking 5.5 kcal/min (2024 Compendium 08010/08020); blended cycle 7.5 kcal/min",
        "show": false
      },
      {
        "id": "staging_wood_frac",
        "value": 0.2,
        "units": "fraction of winter wood staged at a secondary camp (30 days)",
        "tag": "ASM",
        "source": "1-month (30-day = 0.20 of 150-day season) seasoned wood reserve staged ahead at a planned late-winter destination",
        "show": false
      },
      {
        "id": "sanitation_h_unfrozen",
        "value": 0.5,
        "units": "person-h",
        "tag": "ASM",
        "source": "FM 21-10 para 60 straddle trench (~0.20 m3 for 6 people) dug in unfrozen autumn soil",
        "show": false
      },
      {
        "id": "sanitation_kcal_unfrozen",
        "expr": "sanitation_h_unfrozen*met_setup_kcal_min*60",
        "units": "kcal, unfrozen sanitation pit",
        "tag": "DERIVED",
        "show": false
      },
      {
        "id": "staging_kcal_fall",
        "expr": "kcal_setup_summer + sanitation_kcal_unfrozen + staging_wood_frac*wood_season_t*wood_prep_h_per_t*met_axe_kcal_min*60",
        "units": "kcal per staged destination, paid before freeze",
        "tag": "DERIVED",
        "source": "unfrozen lodge frame + pit (4,320 kcal) + unfrozen FM 21-10 straddle trench (180 kcal) + cutting/stacking 30-day seasoned wood reserve before freeze"
      },
      {
        "id": "ice_thickness_m",
        "value": {
          "lo": 0.3,
          "hi": 0.7
        },
        "units": "m freshwater ice",
        "tag": "DERIVED",
        "source": "Modified Stefan eq Z = alpha*sqrt(AFDD) (USACE EM 1110-2-1612; ERDC/CRREL TN 04-3; NOAA TM ERL GLERL-44; PMC6283572): sheltered stream/inlet or early winter AFDD ~250 C-d -> 0.30 m (lo); snow-covered lake midwinter AFDD ~1200 C-d -> 0.70 m (hi)"
      },
      {
        "id": "met_chop_kcal_min",
        "value": 6.5,
        "units": "kcal/min, vigorous chopping/spudding",
        "tag": "SRC",
        "source": "2024 Adult Compendium code 08020 vigorous chopping (6.5 METs) & FAO Forestry Paper 10 (1992)",
        "show": false
      },
      {
        "id": "water_hole_h",
        "value": {
          "lo": 0.75,
          "hi": 2.5
        },
        "units": "person-h/move",
        "tag": "ASM",
        "source": "spudding/chopping 0.45 m hole through 0.30 m stream/inlet ice + insulating cover (lo 0.75 h) vs 0.70 m midwinter lake ice + snow clearing + daily skim maintenance (hi 2.5 h)",
        "show": false
      },
      {
        "id": "water_setup_kcal",
        "expr": "water_hole_h*met_chop_kcal_min*60",
        "units": "kcal/move, open and keep a water hole in ice",
        "tag": "DERIVED",
        "source": "chopping access to under-ice liquid water (293 kcal lo to 975 kcal hi)"
      },
      {
        "id": "water_day_kg",
        "value": 18,
        "units": "kg water/day (household)",
        "tag": "SRC",
        "source": "FM 31-70 / MCRP 3-35.1D para 3-27 (2.8-5.6 L/day active adults in cold): 2 adults x 4.0 L + 1 elder x 2.5 L + 3 children x 2.5 L = 18 kg/day (2.7 t/winter)"
      },
      {
        "id": "snow_enthalpy_MJ_kg",
        "value": 0.3545,
        "units": "MJ/kg (-10 C snow to 0 C liquid water)",
        "tag": "CONST",
        "source": "latent heat of fusion L_f = 0.3336 MJ/kg + sensible heat c_ice (2.09 kJ/kg-K) x 10 K = 0.3545 MJ/kg",
        "show": false
      },
      {
        "id": "pot_eff",
        "value": {
          "lo": 0.18,
          "hi": 0.1
        },
        "units": "-",
        "tag": "ASM",
        "source": "open-hearth vessel heat-transfer efficiency (10%-18%)",
        "show": false
      },
      {
        "id": "wood_lhv_seasoned_MJ_kg",
        "value": 14.3,
        "units": "MJ/kg seasoned wood (20% MC)",
        "tag": "SRC",
        "source": "wc s4 & USDA FPL Wood Handbook FPL-GTR-113 (14.3 MJ/kg at 20% moisture content)",
        "show": false
      },
      {
        "id": "snow_melt_wood_extra_t",
        "expr": "water_day_kg*season_days*snow_enthalpy_MJ_kg/(pot_eff*wood_lhv_seasoned_MJ_kg)/1000",
        "units": "t extra seasoned wood/winter if melting snow instead of ice hole",
        "tag": "DERIVED",
        "source": "thermodynamic penalty of camping away from liquid water (0.372 t lo to 0.669 t hi seasoned wood, or 0.59-1.06 t green wood, plus 17:1 snow volume handling per FM 31-70)"
      },
      {
        "id": "sanitation_h_winter",
        "value": {
          "lo": 1.5,
          "hi": 4.0
        },
        "units": "person-h/move",
        "tag": "ASM",
        "source": "FM 21-10 para 60 straddle trench (~0.20 m3 for 6 people) in frozen ground (0.23-0.75 m frost, CRREL SR 92-15 Sellmann & Brockett 1992): shallow duff-insulated frost/snow trench (lo 1.5 h) vs deep ice-bonded soil chopping/fire-thawing (hi 4.0 h)",
        "show": false
      },
      {
        "id": "sanitation_kcal",
        "expr": "sanitation_h_winter*met_chop_kcal_min*60",
        "units": "kcal/move, latrine in frozen ground",
        "tag": "DERIVED",
        "source": "frozen-soil sanitation setup (585 kcal lo to 1,560 kcal hi, vs 180 kcal unfrozen in fall)"
      },
      {
        "id": "move_prepared_over_trip",
        "expr": "kcal_travel/kcal_trip",
        "units": "x a hunting trip",
        "tag": "DERIVED",
        "source": "prepared destination: travel only at move time"
      },
      {
        "id": "move_unprepared_known_over_trip",
        "expr": "(kcal_travel + kcal_setup + kcal_woodpile_haul/n_moves)/kcal_trip",
        "units": "x a hunting trip, LOWER BOUND (water, sanitation left out)",
        "tag": "DERIVED"
      },
      {
        "id": "move_unprepared_over_trip",
        "expr": "(kcal_travel + kcal_setup + kcal_woodpile_haul/n_moves + water_setup_kcal + sanitation_kcal)/kcal_trip",
        "units": "x a hunting trip, full",
        "tag": "DERIVED",
        "source": "full unprepared winter move over radial hunting trip (9.49x lo to 24.4x hi)"
      },
      {
        "id": "W_mod",
        "value": 19.4,
        "units": "C, July mean",
        "tag": "SRC",
        "source": "NWS Duluth July 2024 climate summary: normal mean 67.0 F (1991-2020) [physics input; the source document's section 6 holds historical accounts: do not open it before sealing]"
      },
      {
        "id": "C_mod",
        "value": -11.6,
        "units": "C, Jan mean",
        "tag": "SRC",
        "source": "wc s1: Duluth Jan 11.2 F (1991-2020) [physics input; the source document's section 6 holds historical accounts: do not open it before sealing]"
      },
      {
        "id": "dT_DJF",
        "value": 3.8,
        "units": "C",
        "tag": "DERIVED",
        "source": "wc s1 [physics input; the source document's section 6 holds historical accounts: do not open it before sealing]"
      },
      {
        "id": "dW",
        "value": 1.0,
        "units": "C",
        "tag": "ASM",
        "source": "summer cooled less than winter (Lake Mina, wc s1); value unmeasured [physics input; the source document's section 6 holds historical accounts: do not open it before sealing]"
      },
      {
        "id": "ET_period",
        "expr": "(18*(W_mod-dW) - 10*(C_mod-dT_DJF))/((W_mod-dW) - (C_mod-dT_DJF) + 8)",
        "units": "C effective temperature",
        "tag": "DERIVED",
        "source": "ET formula (Bailey 1960, as used by Binford) SRC-RECALL"
      },
      {
        "id": "ET_storage_threshold",
        "value": 15.25,
        "units": "C",
        "tag": "UNCHECKED",
        "source": "Binford storage threshold, recalled; not opened (Binford 1980 Am Antiq 45:4-20 citation verified, page not) [physics input; the source document's section 6 holds historical accounts: do not open it before sealing]"
      },
      {
        "id": "ET_margin",
        "expr": "ET_storage_threshold - ET_period",
        "units": "C below threshold",
        "tag": "DERIVED"
      },
      {
        "id": "affordable_frac_intake",
        "value": "VOID",
        "units": "% of winter intake a household can spend on moving",
        "tag": "ASM",
        "source": "Indus review 2026-12-13: kept VOID because no universal empirical threshold isolates moving share from foraging/woodcutting; compare adult_surge_headroom_pct (5.5%-13.7% ceiling for ALL heavy work combined, FM 31-70)"
      }
    ],
    "residuals": [
      {
        "id": "R1",
        "account_expr": "n_moves*(kcal_travel+kcal_setup) + kcal_woodpile_haul",
        "physics_expr": "n_moves*kcal_trip",
        "units": "kcal",
        "scale_expr": "100*(n_moves*(kcal_travel+kcal_setup) + kcal_woodpile_haul - n_moves*kcal_trip)/winter_intake",
        "scale_units": "% of household winter intake",
        "threshold_expr": "affordable_frac_intake",
        "threshold_on": "scale",
        "reading": "n_moves whole-household relocations hauling a laid-in fuel stock, minus the same count of hunting trips from home"
      },
      {
        "id": "R2",
        "account_expr": "n_moves*(kcal_travel + water_setup_kcal)",
        "physics_expr": "n_moves*kcal_trip",
        "units": "kcal",
        "scale_expr": "100*(n_moves*(kcal_travel + water_setup_kcal) - n_moves*kcal_trip)/winter_intake",
        "scale_units": "% of household winter intake (in-winter move-time cost only; staging paid before freeze)",
        "threshold_expr": "affordable_frac_intake",
        "threshold_on": "scale",
        "reading": "n_moves whole-household relocations to fall-staged camps (wood, frame, pit staged before freeze; travel + water hole paid in winter), minus n_moves hunting trips"
      }
    ],
    "sweeps": [
      {
        "id": "S1",
        "vary": "n_moves",
        "values": [
          0,
          1,
          2,
          3,
          4,
          6,
          8,
          10
        ],
        "residuals": [
          "R1"
        ],
        "quantities": [
          "team_days"
        ],
        "note": "cost of each relocation count (unprepared, hauling fuel stock)"
      },
      {
        "id": "S2",
        "vary": "n_moves",
        "values": [
          0,
          1,
          2,
          3,
          4
        ],
        "residuals": [
          "R2"
        ],
        "quantities": [
          "staging_kcal_fall"
        ],
        "note": "in-winter cost of relocating to fall-staged destinations (without bulk woodpile haul)"
      }
    ]
  },
  "markers": [],
  "predictions": [
    {
      "id": "PF1",
      "phase": "physics_first",
      "domain": "winter residence: whole-household relocations per winter",
      "era_assumptions": [],
      "prediction": "During the ~150-day frozen season, whole-household relocations to unprepared midwinter sites hauling winter fuel stocks are 0 per winter, and total whole-household base-camp relocations are 0 to 2 per winter (0 in deep midwinter Dec-Feb barring local cache/game failure, plus 0-1 late-winter move to a pre-staged camp). Resource extraction at >=10-15 km operates via 2-adult radial trips hauling meat back to the stationary lodge (7,314 kcal for 200 kg meat vs 42,710-109,783 kcal and 6.6-22.2 team-days for 1 unprepared household+wood move); any report of >=3 winter moves conflates radial hunter excursions or pre-staged camp shifts with unprepared household relocations.",
      "probability": 0.85,
      "test": "Held if actor-level readings/evidence in the scenario show 0 unprepared bulk-wood-hauling midwinter moves and <=2 total whole-household relocations per winter (with higher reported move counts explained by radial hunting trips without elders/children or moves between pre-staged camps without hauling multi-tonne woodpiles); failed if evidence shows households routinely made >=3 unprepared midwinter whole-household relocations hauling or re-cutting full fuel stocks.",
      "seal": {
        "sha256": "d3a1f152228d127b0740dac26a24b74c49f6b125ec5fef896aadd1edbcb7437c",
        "utc": "2026-12-13T18:35:05Z",
        "agent": "Perplexity (Gemini 4 Carbon, isolated subagent)",
        "witness": "JinnZ2/JinnZ2 commit 48beb623d345982ff9bbb4b07d8feb4c665388a1 (branch perplexity/frame-reconstruction/physfirst1, PR #692, pushed 2026-12-13T18:38:33Z)",
        "fields": [
          "id",
          "phase",
          "domain",
          "era_assumptions",
          "prediction",
          "probability",
          "test"
        ]
      },
      "result": "held",
      "post_hoc": false,
      "discrepancies": [
        {
          "id": "D1a",
          "physics": "0 unprepared bulk-wood-hauling midwinter moves and 0-2 total whole-household moves/winter; >=10-15 km foraging via 2-adult radial trips (7,314 kcal for 200 kg meat vs 42,710-109,783 kcal unprepared move)",
          "account": "source_claim states 4-6 whole-household relocations/winter driven by firewood and game depletion (Indus clean 4-10; A1 2-6)",
          "missing_variable": "unit_counted boundary (post-observed departures and 2-adult radial trips vs whole-household + 3.9-13.2 t woodstock move under E1/E2/E4) plus unmeasured archaeological markers M1-M5 and affordable_frac_intake",
          "side_that_moves": "account moves on unit_counted conflation (supported by A3 oral account and A2 Nodinens/Paul Buffalo); VOID on direct archaeological camp-count verification until markers M1-M5 are measured"
        },
        {
          "id": "D1b",
          "physics": "n_moves = 1 point estimate inside 0-2 range (allowing 1 pre-staged late-winter move)",
          "account": "A3 (owner oral account) records 0 routine whole-camp moves (at home through winter; whole-camp move only when forced, e.g. moose trail through camp), whereas A2 cites 1 camp (Nodinens) or 1-2 major moves (Rogers & Rogers Mistassini)",
          "missing_variable": "permanent multi-season home-village infrastructure vs seasonal camp shift, and regional ecology (Upper Great Lakes rice/fishery/maple zone vs Mistassini subarctic shield)",
          "side_that_moves": "physics baseline moves from n_moves=1 to n_moves=0 for a permanent cared-for village (R1=0 is the strict physical minimum); VOID between A2 (1-2) and A3 (0 unless forced) across sub-regions without opened primary Upper Great Lakes ledgers"
        }
      ],
      "score_rationale": "Held against actor-level readings A2 (1-2 major relocations; Nodinens via Densmore: 1 winter camp of 6 families) and A3 (home + radial trips; whole-camp move only when forced, with C1 confirming fuel is not cut green and burned at serial camps), while diverging directly from literal surface source_claim (4-6 whole-household moves; Indus clean Phase A 4-10) and A1 (2-6, Indus anchored). Under sealed test criteria, <=2 whole-household moves with radial trips explaining higher apparent move counts holds."
    },
    {
      "id": "PF2",
      "phase": "physics_first",
      "domain": "winter camp siting relative to fuelwood and liquid water",
      "era_assumptions": [],
      "prediction": "The winter household sits at the sheltered forest-water ecotone: inside dense timber canopy (<300 m to abundant standing dead/seasoned fuelwood, reducing both 26-139 kg/day wood-haul distance and convective wind heat loss) and within <250 m of accessible under-ice liquid freshwater (preferentially thin-ice spring-fed streams, lake inlets/outlets, river narrows, or sheltered leeward bays rather than wind-exposed points or waterless uplands requiring 0.37-0.67 t extra seasoned wood to melt snow). Because daily fuel mass (26-139 kg/day) exceeds daily water mass (18 kg/day) by 1.4x-7.7x, the lodge sits inside the woods adjacent to the water point rather than in the open on the ice/shore.",
      "probability": 0.88,
      "test": "Held if winter residence sites in the scenario/readings sit inside sheltered woodland (<300 m to fuelwood) immediately adjacent (<250 m) to under-ice stream/spring/lake liquid water (and fisheries); failed if winter base camps routinely sit on wind-exposed treeless ground >=1 km from timber or in waterless uplands reliant on melting snow.",
      "seal": {
        "sha256": "2619c797e3d7635d48e016509aa148dc69c4fcda5ac42159ff5aa3b295a43a4c",
        "utc": "2026-12-13T18:35:05Z",
        "agent": "Perplexity (Gemini 4 Carbon, isolated subagent)",
        "witness": "JinnZ2/JinnZ2 commit 48beb623d345982ff9bbb4b07d8feb4c665388a1 (branch perplexity/frame-reconstruction/physfirst1, PR #692, pushed 2026-12-13T18:38:33Z)",
        "fields": [
          "id",
          "phase",
          "domain",
          "era_assumptions",
          "prediction",
          "probability",
          "test"
        ]
      },
      "result": "held",
      "post_hoc": false,
      "discrepancies": [
        {
          "id": "D2a",
          "physics": "lodge sited inside sheltered timber (<300 m to dry fuelwood) and <250 m from thin-ice spring/stream/inlet/bay liquid water hole (saving 0.37-0.67 t snowmelt wood)",
          "account": "A2 (Paul Buffalo) confirms siting where there is a lot of wood around and owner welded_variables confirm an ice water hole at camp, whereas source_claim implies firewood around camp depletes every few weeks and gives no metric distances",
          "missing_variable": "local stand fuelwood density (t/ha within 300 m haul radius) and metric camp-to-wood / camp-to-water-hole distances at Upper Great Lakes winter sites",
          "side_that_moves": "VOID (qualitative wood + water-hole co-location agrees; neither physics metric bounds nor source_claim local wood depletion rate is directly measured in winter_mobility.json)"
        }
      ],
      "score_rationale": "Held qualitatively against A2 (Paul Buffalo: we picked out the spot where there is a lot of wood around) and A3/owner welded_variables (wood, water hole, latrine, lodge frame staged before freeze), confirming co-location inside abundant standing fuelwood at an under-ice liquid water hole rather than treeless barrens or waterless uplands relying on snowmelt. Surface source_claim notes firewood depletion without siting distances; metric bounds (<300 m wood, <250 m water) and spring-inlet hydrography are unmeasured in winter_mobility.json."
    },
    {
      "id": "PF3",
      "phase": "physics_first",
      "domain": "pre-freeze autumn staging at winter and recurring seasonal camps",
      "era_assumptions": [],
      "prediction": "Before ground and water freeze (autumn, Sep-Nov; ET_period = 11.6 C < 15.25 C storage threshold), the household stages at its primary winter site (and at any recurring late-winter camp): (1) cut/gathered and stacked fuelwood to season (avoiding the 1.58x green-wood moisture mass penalty of +2.3 to +7.7 t), (2) lodge pole frames and excavated storage/hearth/sanitation pits in unfrozen soil (avoiding 0.23-0.75 m ice-bonded ground excavation), and (3) preserved autumn food caches (dried fish/meat/plant stores) and known thin-ice water/fishing access — cutting winter move-time cost from 9.5x-24.4x a hunting trip down to ~2.04x.",
      "probability": 0.82,
      "test": "Held if scenario readings/markers confirm pre-freeze autumn staging of seasoned wood stocks, lodge frames/poles, below-ground pits/sanitation, or food caches at winter and/or recurring late-winter camps; failed if households routinely enter winter or midwinter sites with zero autumn preparation, cutting all fuel green and excavating frozen ground on arrival.",
      "seal": {
        "sha256": "7eaf1a03af34e3397acf261a1267c47c9043eb64b12abeb3f5239bf4962599ce",
        "utc": "2026-12-13T18:35:05Z",
        "agent": "Perplexity (Gemini 4 Carbon, isolated subagent)",
        "witness": "JinnZ2/JinnZ2 commit 48beb623d345982ff9bbb4b07d8feb4c665388a1 (branch perplexity/frame-reconstruction/physfirst1, PR #692, pushed 2026-12-13T18:38:33Z)",
        "fields": [
          "id",
          "phase",
          "domain",
          "era_assumptions",
          "prediction",
          "probability",
          "test"
        ]
      },
      "result": "held",
      "post_hoc": false,
      "discrepancies": [
        {
          "id": "D3a",
          "physics": "pre-freeze staging of seasoned fuelwood, lodge frame, unfrozen pits/latrine, and food caches cuts move-time cost from 9.49x-24.4x to 2.04x a hunting trip",
          "account": "source_claim / R2 reading implies moving to unstocked sites every few weeks and cutting green wood on arrival; A3, welded_variables, and C1 state fuel, stores, water access, latrine, and frame are prepared ahead",
          "missing_variable": "hearth charcoal radial-crack green-wood index (M2) and pit wall fire-reddening / reuse stratigraphy (M3) at winter sites",
          "side_that_moves": "account surface reading (unprepared green-wood serial moves) moves toward staged-fuel/frame model per C1 and actor_frame; VOID on archaeological prevalence until M2 and M3 are measured"
        },
        {
          "id": "D3b",
          "physics": "PF3 placed fuelwood cutting/stacking in autumn (Sep-Nov) before freeze to achieve 20% MC seasoned heating value (14.3 MJ/kg)",
          "account": "comparison_case C1 (owner observation + state extension guides) notes firewood requires 6-12+ months seasoning and winter snow is used to move out logs prepared the year before",
          "missing_variable": "wood drying kinetics (months to drop from 45% to 20% MC by species/diameter vs availability of standing deadwood air-seasoned on the stump)",
          "side_that_moves": "physics moves (2-month cool Sep-Nov air is insufficient to season green-felled hardwood to 20% MC; requires prior-year felling/girdling per C1 or standing deadwood harvest)"
        }
      ],
      "score_rationale": "Held against actor_frame (fuel and stores laid in before freeze), owner welded_variables (wood, water hole, latrine, lodge frame staged before freeze, matching 2.04x prepared-move ratio), P1 (reused plots with cached kettles/gear), and comparison_case C1 (no group moves its camp to a new area, cuts wood and burns it that winter). Contradicts R2 green-wood-as-you-go reading implied by unprepared serial moves in source_claim, while C1 reveals a longer fuel-seasoning lead time (prior year, 6-12+ months) than PF3 Sep-Nov window."
    },
    {
      "id": "PF4",
      "phase": "physics_first",
      "domain": "seasonal timing (month) of household relocations",
      "era_assumptions": [],
      "prediction": "Whole-household relocations cluster in two transition windows: (1) late October to November (moving into sheltered winter quarters just before or at freeze-up) and (2) late February to March — peaking in March — on diurnal melt-freeze snow crust with 11-12.5 h daylight to reach pre-staged late-winter/early-spring resource sites (e.g. sap-flow stands or early open-water/spawning leads) BEFORE April ice-out and spring slush/mud immobilize sleds and canoes alike. Deep midwinter (December-January, 8.5-9.5 h daylight, -15.4 C mean T, uncrusted snow) has 0 routine whole-household moves.",
      "probability": 0.8,
      "test": "Held if documented actor-level household moves occur at freeze-up entry (Oct-Nov) and/or in late Feb-March on spring snow crust prior to April breakup, with Dec-Jan stationary except for adult radial hunting or acute famine; failed if whole-household relocations peak in December-January or occur randomly throughout midwinter.",
      "seal": {
        "sha256": "89eae17eb23fa4eaa900b973040b05294175b1b85903ddfafaa9bd0264051ce7",
        "utc": "2026-12-13T18:35:05Z",
        "agent": "Perplexity (Gemini 4 Carbon, isolated subagent)",
        "witness": "JinnZ2/JinnZ2 commit 48beb623d345982ff9bbb4b07d8feb4c665388a1 (branch perplexity/frame-reconstruction/physfirst1, PR #692, pushed 2026-12-13T18:38:33Z)",
        "fields": [
          "id",
          "phase",
          "domain",
          "era_assumptions",
          "prediction",
          "probability",
          "test"
        ]
      },
      "result": "failed",
      "post_hoc": false,
      "discrepancies": [
        {
          "id": "D4a",
          "physics": "PF4 predicted 0 routine Dec-Jan whole-household moves due to 8.5-9.5 h daylight bottleneck and -15.4 C cold, clustering moves in Oct-Nov and late Feb-Mar",
          "account": "A2 cites Rogers & Rogers (Mistassini) mid-January relocation requiring up to 1 month for <=30 miles; Curot 1803-04 notes hungry lodges across Jan-Mar; source_claim says every few weeks",
          "missing_variable": "multi-week relay shuttling across short stages (which spreads 6.6-22.2 team-days across a month, relaxing the single-day 8.5 h daylight constraint) and subarctic Mistassini vs Upper Great Lakes storage ecology",
          "side_that_moves": "physics moves on single-day daylight exclusion (a month-long relay makes a mid-January move physically feasible, matching S1 team_days); VOID on Upper Great Lakes monthly move distribution until P7 journal dating is executed"
        },
        {
          "id": "D4b",
          "physics": "PF4 predicted a routine late Feb-March household relocation on low-friction diurnal melt-freeze snow crust before April breakup",
          "account": "A3 states the household stays at home through winter and moves whole camp only when forced (unscheduled hazard); P7 characterizes Feb-Mar as wet snow and slush rather than fast crust, with P1 naming spring sugar-bush reuse without month/crust data",
          "missing_variable": "welded snow-state variable in Feb-Mar (subfreezing dawn crust lowering mu vs afternoon isothermal slush raising mu and wetting risk) and whether sugar-bush entry is a whole-household move from a permanent village or a work trip",
          "side_that_moves": "physics + prior_knowledge moves on assuming a mandatory fall/March residential shift where permanent home villages exist (A3); VOID on Feb-Mar crust vs slush net transport effect without diurnal travel-hour and snow-traction data"
        }
      ],
      "score_rationale": "Failed under strict application of sealed test criteria against evidence present in winter_mobility.json. Although Henry 1765 / Grant c.1804 support fall/early-winter post departure and A3/Nodinens support 0 routine Dec-Jan household moves, (1) the only explicitly month-dated within-winter relocation in A1-A3 is Rogers & Rogers (A2, Mistassini) in mid-January (inside the excluded Dec-Jan window, accomplished via a month-long relay), (2) A3 records staying at home all winter with whole-camp moves occurring only when forced by unscheduled events (e.g. moose trail through camp) rather than a scheduled March move, and (3) P7 hypothesis that dispersal clusters in Feb-Mar remains observed: VOID in winter_mobility.json (Curot spans Jan-Mar, and P7 notes wet snow/slush rather than snow-crust speed)."
    }
  ]
}
```

Agent: Perplexity
Operator: Perplexity Computer (interactive root relay + isolated sandbox subagent runner)
Model: Gemini 4 Carbon (self-report)
Session: https://www.perplexity.ai/computer/tasks/606c64ee-2fa8-464b-aff5-d3c4347eacc1
Based-on: 4dbe0d7562c34f5b8e5f48ee8e54c5e1d6a0f0d2 (branch base: f1c71be41518160b285c901932d30ec67b2e912b, resynced onto 6cedd1a05f6d3f66a8ee5196ef6bd848f3e6c135)
Scope: frame_playground/frame_reconstruction/returns/FR-001-PF_Perplexity_2026-12-13.md, frame_playground/frame_reconstruction/returns/FR-001-PF_Perplexity_2026-12-13.json, frame_playground/frame_reconstruction/returns/FR-001-PF_Perplexity_2026-12-13_SEAL.txt
Not-checked: field snow-crust traction measurements, primary manuscript pagination outside winter_mobility.json, indigenous oral winter camp ledgers
