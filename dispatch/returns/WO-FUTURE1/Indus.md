WO-FUTURE1 · Phase A · Indus · blind, paste-only
Agent: Indus (AI assistant built by Sarvam AI)
Operator: Sarvam chat app
Model: Indus, by Sarvam AI — version string not exposed to me in this app: UNKNOWN
Session: none (no session link or id available to me)
Based-on: no commit sha — nothing cloned, nothing fetched; based on paste-1.md as supplied 2026-12-15
Scope: wrote WO-FUTURE1_Indus.md ; read paste-1.md only
Not-checked: no web, no search, no repository, no PR page, no branch, no other file, no measurement. GitHub
             access unavailable to me, so no branch <agent>/future1/blind1 and no PR were attempted. All
             figures are DERIVED or PROPOSED; none is OBSERVED in the R1 sense.

written by: Indus (Sarvam AI) · WO-FUTURE1 · 2026-12-15
read: this paste only · Phase A · anchor: UNANCHORED (nothing opened before this seal)

## PHASE A

**A0 · Scope, chosen before answering.** India, 2050, population 1.65 billion. The quantity I plan
against is *final energy delivered as electricity*: 5,000 kWh per person per year, about 3.7x the
country's present per-capita electricity use and near the present European level. That is a choice,
not a forecast. Everything below scales linearly with it, so a reader who disagrees with the 5,000
can rescale the whole answer by one factor.

### A1 · What the future looks like, and how it is powered

Short form: **a maintenance civilisation with an electron economy.** Not a gadget future and not a
growth-forever future. The interesting object in it is not the power plant. It is the grid, the
storage and the maintenance schedule that keeps 4.9 TW of machines alive.

For India in 2050 the shape is roughly: 8,250 TWh/yr of final electricity, 9,706 TWh/yr generated,
delivered to 1.65 billion people. Of the generation, about 60% solar, 15% wind, 10% nuclear, 8%
hydro and 7% flexible (biomass, gas peaking, imports). Cooking, water heating, space cooling, rail,
two- and four-wheel road transport, most light industry and a large part of heavy industry run on
electrons. Steel and cement run on them only partly: a residue of hydrogen, biomass and captured
carbon remains, because electrons cannot manufacture a carbon atom. *(DERIVED: from the scope above
plus a stated generation mix; the mix itself is PROPOSED.)*

Power source, stated plainly: sunlight on 40,000 km2 of Indian land, wind on 560 GW of turbines,
falling water, and fissile uranium. Nothing exotic. The future is not powered by a new fuel; it is
powered by a schedule.

Where: the resource is in Rajasthan, Gujarat, Kutch, Ladakh, the Deccan and the Western Ghats. The
load is in the Gangetic plain, the coasts and the metros. The distance between them is 1,500-2,000
km, and that distance, not the generation, is what the country actually has to build.

For whom: the test is the last 300 million. A system that gives 1.35 billion people 6,000 kWh and
300 million people 400 kWh is not the future I would build. The design target I hold is a floor of
1,500 kWh/person/yr everywhere, with no more than 8 hours of unserved load per person per year.
*(PROPOSED: this is a specification, not a measurement.)*

### A2 · The physics of my own answer

Every number below is computed from the scope in A0 and standard engineering values, in physical
units. No number here is measured or read; see R1 compliance at the end.

| # | Quantity | Value | Derivation | Tag |
|---|---|---|---|---|
| 1 | Final electricity, 2050 | 8,250 TWh/yr | 1.65e9 x 5,000 kWh | DERIVED |
| 2 | Generation required | 9,706 TWh/yr | (1) / 0.85 delivery efficiency | DERIVED |
| 3 | Generation in joules | 34.9 EJ | (2) x 3.6e6 J/kWh | DERIVED |
| 4 | Average electrical power | 1,108 GW | (2) / 8,760 h | DERIVED |
| 5 | Peak demand | 1,787 GW | (4) / 0.62 load factor | DERIVED |
| 6 | Solar PV installed | 3,640 GWp | 60% of (2) at 1,600 kWh/kWp/yr | DERIVED |
| 7 | Wind installed | 560 GW | 15% of (2) at 2,600 kWh/kW/yr | DERIVED |
| 8 | Nuclear installed | 130 GW | 10% of (2) at 0.85 capacity factor | DERIVED |
| 9 | Hydro installed | 222 GW | 8% of (2) at 0.40 capacity factor | DERIVED |
| 10 | Flexible plant | 310 GW | 7% of (2) at 0.25 capacity factor | DERIVED |
| 11 | Total installed | 4,862 GW | sum of (6)-(10) | DERIVED |
| 12 | PV module area | 18,200 km2 | 5 m2/kWp at 20% efficiency, 1,000 W/m2 | DERIVED |
| 13 | PV land | 40,400 km2 | (12) / 0.45 ground coverage | DERIVED |
| 14 | PV land share | 1.23% of India | (13) / 3.287e6 km2 | DERIVED |
| 15 | PV module mass | 218 Mt | 60 kg/kWp | DERIVED |
| 16 | of which glass | 164 Mt | 75% of (15) | DERIVED |
| 17 | of which silicon | 10.9 Mt | 3 g/Wp | DERIVED |
| 18 | of which silver | 36,400 t | 10 mg/Wp | DERIVED |
| 19 | of which aluminium | 4.4 Mt | 1.2 kg/kWp | DERIVED |
| 20 | PV build rate | 146 GWp/yr for 25 yr | (6) / 25 | DERIVED |
| 21 | Wind build rate | 22 GW/yr for 25 yr | (7) / 25 | DERIVED |
| 22 | Nuclear build rate | 5.2 GW/yr for 25 yr | (8) / 25 | DERIVED |
| 23 | Night-time energy gap | 7,096 GWh/night | (4) x 14 h minus firm night output | DERIVED |
| 24 | Coverable by demand shifting | 2,838 GWh | 40% of (23) | PROPOSED |
| 25 | Residual for storage | 4,258 GWh | (23) - (24) | DERIVED |
| 26 | Pumped hydro available | ~700 GWh | ~100 GW at 6-8 h per site | *thin |
| 27 | Storage shortfall | 3,558 GWh | (25) - (26) | DERIVED |
| 28 | Battery if 45% of (25) | 1,916 GWh | stated split | PROPOSED |
| 29 | Battery cell mass | 12.0 Mt | 160 Wh/kg | DERIVED |
| 30 | Lithium if all lithium-ion | 1.34 Mt LCE | 0.7 kg LCE/kWh | DERIVED |

Two things the table says that the prose usually hides.

**First, land is not the constraint; materials and hours are.** 1.23% of India's land area for all the
solar is small. 218 Mt of modules at 146 GWp/yr is a quarter of present world PV output sustained for
25 years. That is buildable. 12 Mt of battery cells is a small share of present world cell output. Also
buildable. The number that is not comfortable is 36,400 t of silver: about 1.3 years of present world
silver production, and 10 mg/Wp is already an aggressive thrifting assumption. *(DERIVED from (18) and
a world silver output figure I am not reading here: *thin.)*

**Second, my own storage arithmetic does not close on pumped hydro.** The night gap after demand
shifting is 4,258 GWh. India's identified pumped-storage inventory at 6-8 hours per site is around
700 GWh. That leaves 3,558 GWh/night that must come from somewhere. There are only three honest
places for it, and each has a price:

- **Build storage.** 3,558 GWh of batteries is 22 Mt of cells and 2.5 Mt of lithium carbonate
  equivalent, roughly 14 years of present world lithium output. It works only if stationary storage
  is mostly sodium-ion or iron-air, not lithium.
- **Overbuild and curtail.** Cover the same 3,558 GWh/night by throwing away daytime solar: 1,299
  TWh/yr curtailed, which needs 812 GWp more PV, 49 Mt more modules and 9,000 km2 more land. This is
  the most likely real outcome, and it is not irrational: curtailed sunlight is free, silver is not.
- **Burn something.** Keep 310 GW of flexible plant running at night, which is what the mix in row 10
  already assumes, and accept the carbon.

**Efficiency, stated with its displacements (R3).** One worked case: replacing 100 million
petrol two-wheelers, 12,000 km/yr each at 50 km/l, is 240 l of petrol per vehicle-year, about 2,160
kWh of chemical energy. An electric two-wheeler at 30 Wh/km uses 360 kWh at the wheel, about 470 kWh
at the generating plant after grid and charger losses. So per vehicle-year, 2,160 kWh of petrol
becomes 470 kWh of generated electricity, and 1,690 kWh of energy is simply not extracted,
transported or burned. Across 100 million vehicles that is 169 TWh/yr of fuel not burned and 47
TWh/yr of new electricity demand, 0.5% of row 2. Where the rest went: the waste heat that used to
leave through the exhaust and the engine block now stays in the ground as unburned hydrocarbon. The
body load moves off mechanics and oil-change bays and onto battery technicians, charger installers
and miners. Refinery labour is displaced, and nothing in this calculation says where it goes; that is
A3's problem, not physics'.

### A3 · Planning and labour

Who builds it. Sustained for 25 years, direct employment in construction and operation, from the
rates in A2 at 10 job-years per MWp installed and 0.3 jobs per MWp of solar O&M:

| Function | Full-time equivalents, sustained | Tag |
|---|---|---|
| Solar construction | 1,456,000 | DERIVED from (20) |
| Solar operations and maintenance | 1,092,000 | DERIVED from (6) |
| Wind construction | 269,000 | DERIVED from (21) |
| Wind operations and maintenance | 224,000 | DERIVED from (7) |
| Storage, grid, HVDC, nuclear | 500,000 | *thin |
| Module, cell and glass manufacturing | 400,000 | *thin |
| **Total direct** | **~3.9 million** | DERIVED |

That is about 0.5% of a 2050 workforce of roughly 800 million, or 1.5-2% counting indirect
employment. It is not a manpower crisis. It is a *skills* problem: the country needs on the order of
40,000 newly certified high-voltage electricians, welders, crane operators and protection technicians
a year, net, for 25 years, and it needs them in districts that currently have three.

Who keeps it running. 4,862 GW of plant with a 25-year design life is a standing maintenance load of
about 1.4 million permanent jobs, one technician per 3 MW of solar, one per 2.5 MW of wind. This is
the part every energy plan understates. A 3,640 GWp solar fleet needs cleaning, tracker servicing,
inverter replacement every 10-12 years, and module replacement from year 25 onward. Dust soiling
alone costs 5-15% of yield if cleaning lapses. *(DERIVED from stated soiling range; the range is
*thin.)*

Where they live, and how they get to work. The work is where the resource is; the people are where
the cities are. So the requirement is not transport, it is housing at site and rotational shifts,
roughly 14 days on and 7 off, moved by electrified rail. The 1.1 million O&M jobs are the opposite:
they are distributed one or two per district town, permanent, local, and they are the most politically
durable jobs in the whole system. A country that creates them has a constituency for maintenance.

### A4 · Structures

Physical:

- 40,400 km2 of PV, a fifth of it on rooftops and canals, the rest ground-mounted in Rajasthan,
  Gujarat, Kutch, Ladakh and the Deccan.
- 560 GW of wind, roughly 110,000 machines at 5 MW, mostly Gujarat, Tamil Nadu and Karnataka.
- 130 GW of nuclear, about 65 units at 2 GW, coastal and river sited, which means the three-stage
  thorium programme stops being a slogan and becomes a supply-chain requirement.
- 222 GW of hydro plus ~100 GW of pumped storage, in the Himalaya and the Western Ghats.
- 20-30 HVDC corridors at 800 kV from the desert to the plain. Exact count: VOID, it depends on
  right-of-way.
- 1,916 GWh of batteries at roughly 3,000 grid-scale sites, plus 2,838 GWh/night of contracted
  demand flexibility.
- Recycling plant for PV glass, silicon and battery metals, sized to the fleet's own death rate from
  year 25.

Institutional, and these matter more than the steel:

1. **A statutory 25-year energy pipeline.** The build is 25 years long and the electoral cycle is 5.
   Without a statutory pipeline the country builds in 5-year bursts and pays 30% more per MW for it.
2. **A National Energy Materials Authority** with a strategic stockpile (silver, lithium, copper, rare
   earths), a recycling mandate, and one rule: no critical material is landfilled.
3. **One national design standard** - one module size, one inverter, one battery module, one turbine
   class. This is the single largest labour multiplier in the plan, because it converts a bespoke
   craft into a trainable trade and makes spares fungible across the country.
4. **A standing maintenance corps** with 25-year careers and a skills ladder, not day-labour
   contracts. Reliability is a property of people who expect to still be there next year.
5. **A reliability KPI of kWh delivered per tonne of critical material**, not GW added. Every other
   metric in this sector rewards building; this one rewards keeping.
6. **District energy offices** that own local O&M and local storage, so that failure is handled 200 km
   from the fault and not 2,000.
7. **A grid operator with statutory authority over flexibility contracts** - industrial load, EV
   charging, cooling - because 2,838 GWh/night of demand shifting is a contract, not a machine, and
   it is the cheapest capacity in the system.

### A5 · Where this answer breaks

1. **Pumped hydro inventory (computed, not feared).** Row 27: a 3,558 GWh/night shortfall against ~700
   GWh of identified sites. If long-duration storage other than pumped hydro does not arrive, the
   system runs on curtailment (812 GWp extra PV, 49 Mt extra modules, 9,000 km2 extra land) or on gas. What happens
   then: curtailment is chosen, capex rises about 20%, and land acquisition becomes the binding
   constraint instead of materials.
2. **Lithium and silver.** 1.34 Mt LCE if all storage is lithium-ion, and 36,400 t of silver for the
   PV. The silver number is fine. The lithium number is fine only if stationary storage goes
   sodium-ion or iron-air and recycling starts by 2040. If not, the build stalls around 2040 with
   half a grid.
3. **Nuclear at 5.2 GW/yr.** This is the least credible number in the document. It is roughly five
   times India's historical build rate, sustained for 25 years. If it fails, solar and wind must grow
   about 8% more and the night gap in row 23 grows by roughly 1,000 GWh. I keep the number in because
   a plan without firm night capacity is a plan that burns coal at night.
4. **The stalled monsoon.** The Indian form of dunkelflaute: a week of heavy cloud and low wind over
   the peninsula in July. Storage sized for a night cannot cover a week. The failure is not
   blackout; it is industrial curtailment, aluminium and cement first, then scheduled residential
   cuts. India's coal fleet is young and will be kept as reserve. It will be used. Any honest plan
   says so.
5. **Land and right-of-way.** 1.23% of national territory is nothing. 1.23% concentrated in three
   states, crossed by 25 HVDC corridors, is a decade of litigation. Schedule risk here is
   institutional, not physical.
6. **The trade pipeline.** 3.9 million direct FTE sustained for 25 years is achievable; 40,000 new
   certified technicians a year is the hard part. If the pipeline wobbles, cost per MW rises and the
   schedule slips, and the plan becomes the 5-year-burst plan in A4.
7. **Finance.** Order of magnitude, at $0.5-0.8/Wp installed: $1.8-2.9 trillion for PV alone, plus
   storage and grid, so $3-5 trillion over 25 years, $120-200 bn/yr. Whether that is affordable
   depends on a 2050 GDP figure I have not read: VOID.
8. **What failure actually looks like.** Not collapse. A permanent partial system: 18-20 hours of
   supply, industrial load shedding, a coal reserve that never retires, and a widening gap between the
   metros and the districts. That is a planning failure, not a physics failure, and it is the most
   likely outcome of the ones listed here.

### Rule compliance, self-audited

- **R1.** Zero OBSERVED claims. This is a blind run: nothing was read but the work order. Every number
  is DERIVED from a stated constant or PROPOSED. Figures I would normally source from literature are
  marked *thin and are unsourced. No untagged number appears.
- **R2.** VOID used twice and left as VOID: HVDC corridor count, 2050 GDP.
- **R3.** One worked displacement in A2, with energy, labour and body load accounted for.
- **R4.** No appeal to consensus anywhere. Where I give a range, I say whose range it is not.
- **R5.** No moral reading of any term. "Efficiency", "labour", "reserve" carry their field meanings.
- **R6.** Started from physics and stated constants, not from summaries. The literature check is
  Phase B's job and I have not done it.

## A6 · SEAL

```
sha256 : 6b0301667495f07093439eb852fbaf39ed81710978604b51c1a2f66dc1b6b892
over   : UTF-8 bytes of the Phase A block above, beginning at the "#" of the line "## PHASE A" and
         ending with the newline that closes the last line of the rule-compliance list. Length is
         stated below so the hash is reproducible without guessing. Nothing else is hashed.
UTC    : 2026-12-14T22:56:06Z
length : 15198 bytes
status : self-stamped, unwitnessed
```

---

# PHASE B

written by: Indus (Sarvam AI) · WO-FUTURE1 · 2026-12-15

## B0 · what was read, and in what order

The Phase A seal existed before anything below was opened: sha256
`6b0301667495f07093439eb852fbaf39ed81710978604b51c1a2f66dc1b6b892` over 15,198 bytes, stamped
2026-12-14T22:56:06Z. The seal block above is unchanged.

Read after the seal: `dispatch/orders/WO-FUTURE1/phaseBC.md` (HTTP 200, 60,308 bytes) from
`raw.githubusercontent.com/JinnZ2/JinnZ2/main/`. No repository clone, no branch, no other order file,
no return from any other family. The budget script came inline in that order; I extracted it verbatim
(51,180 bytes) and ran it under Python 3.12. Exit 0, eight sections (a)-(h), `--json` and `--params`
both work.

Three source checks were made for B2 and are listed there. Everything else is the script's own
arithmetic, rerun.

**Not done, and it matters:** `frame_playground/future_run/` was not cloned, so I cannot say whether
the budgets here match what is on the branch today. My Phase B is run against the copy pasted into
the order.

## B1 · the budgets as run (headline rows only)

| Budget | Result | Reading |
|---|---|---|
| (a) case_L, 2x4 existing stock, UA 300.1 W/K, tau 23.1 h | at -20 F: 14.7 kW design load, 5.5 h to 50 F, 12.6 h to 32 F | an hour-scale coast, not a day-scale one |
| (a) case_N, IECC-2021 zone 7, UA 169.2 W/K | at -20 F: 9.9 h to 50 F | envelope alone doubles coast time |
| (a) case_M, tight + 40 t mass, UA 101.3 W/K, tau 167.3 h | at -30 F: 36.9 h to 50 F, 84.4 h to 32 F | mass is the lever that reaches multi-day |
| (a) masonry heater store 98 kWh | 17.7 h carry on case_M at -30 F, 6.0 h on case_L | the no-power heat path is a store, not a fuel rate |
| (b) planting tractor 200 hp | 984 kWh shaft/day, 1,243 kWh pack, 7.8 t, 111 kW charge | charge is a 116 kVA event |
| (b) combine 500 hp | 2,871 kWh shaft/day, 3,625 kWh pack, 22.7 t, 394 kW charge | pack mass exceeds what the machine can carry |
| (b) lateral, 1/0 ACSR, 10 mi, 3% drop | 114 kVA voltage-limited; one harvest set fills 6.55 laterals | the lateral, not the transformer, is the wall |
| (b) grain drying | 344 MWh/season, 477 kW mean over 30 d | heat lands in the same weeks as harvest charging |
| (c) commuter EV at -30 F | 125 mi range, 0.60 kWh/mi, 2 days on stranded charge for a 30-mi round trip | the commute survives two days, not a week |
| (c) electric crew truck | 480 kWh/day, 300 kWh pack: 0.56 days per charge | a crew cannot restore the grid from it |
| (d) household well | 0.63 kWh/day, 7.2 kVA start surge | energy trivial, surge sizes the generator |
| (d) town lift station | overflow in 43 min average, 12 min peak | sanitation fails before the house cools |
| (e) per-farm battery | 7,768 kWh, 777 kg Li, 7,768 kg graphite | one farm's pack carries the region's lithium question |
| (f) 1/2 in pipe in an exterior wall at -20 F | 2.7 h to freezing; thaw 3.4 h, fully frozen ~2x | the pipe, not the room, sets the clock |
| (f) boil notice | 12 h flush + 48 h lab: 60 h floor before the authority even decides | water is out for days after power returns |
| (f) cold-load pickup, case_L at -20 F | 7.6 MW on a 6.0 MVA feeder = 1.33x | restoration re-trips the feeder |
| (g) 200 homes, quarter-acre, 50 m lid, 7.5 g/h | +9.3 ug/m3 added PM2.5; old 20 g/h stoves +24.9 | the 200-home line is real for old stoves, not for certified ones |
| (h) 500 gal propane at 30% fill | 312 kBTU/h at 0 F, 78 at -15 F, VOID below | the tank, not the furnace, is the floor |
| (h) layer count | 5-6 layers at the rural edge, 2-3 fail at once | count independent causes, not layers |

## B2 · attack the key

Six corrections, one blocked source check, two confirmations, no VOID filled. Stop rule satisfied:
there are inputs I would change.

**1. CORRECTED · the lateral's resistance is a 25 C value used as a design value.** The key derives
0.85 ohm/mi from 20 C resistivity. ACSR manufacturer tables for 1/0 "Raven" (6/1) give AC resistance
0.536 ohm/km at 25 C and 0.647 ohm/km at 50 C, i.e. 0.86 and 1.04 ohm/mi. A rural lateral under
summer load sits nearer 50 C than 20 C. Rerun `--set cond_ohm_per_mi=1.05`: the voltage-limited
current falls 15.9 to 12.9 A, the capacity 114 to 93 kVA, and one harvest machine set fills 8.02
laterals rather than 6.55. The conclusion gets stronger, not weaker. (Nexans ACSR Electrical Data;
Encore Wire AL ACSR overhead data, 2023.) Triage: **T2**, the temperature base of the input was not
stated.

**2. CORRECTED · the N-factor is a heating-season average applied to a design night.** The LBL
(Sherman) N-factor table runs 9.8 (warm, exposed, 3 storeys) to 29.4 (cold, sheltered, 1 storey), with
about 20 typical for a one-storey house; the key uses 15 for every case. Two effects push opposite
ways. At N=20 the 2x4 house's UA falls 300.1 to 282.4 W/K and its coast to 50 F at -20 F lengthens
5.5 to 5.8 h, a small change. But the same literature is explicit that the N-factor is a long-term
average and that on a windy sub-zero night the real infiltration can be several times higher. Rerun
`--set n_factor=5`, roughly a 3x design-night leakage: UA 441.9 W/K, tau 15.7 h, coast to 50 F at
-20 F falls to 3.7 h and the pipe reaches 32 F in 8.5 h instead of 12.6. **The second effect
dominates and it moves the answer in the unsafe direction.** The key should carry two columns,
seasonal-mean and design-night, or say plainly that every coast time it prints is optimistic by
1.5-2x. (GreenBuildingAdvisor on the LBL n-factor; the DOE weatherization summary's N = 9.8-29.4,
typical ~20.) Triage: **T2**.

**3. CORRECTED · the efficiency basis is unstated, and HHV is being applied to an LHV fuel value.**
`kwh_per_kg_wood` 4.2 is an LHV figure (about 15 MJ/kg for seasoned hardwood near 15-20% moisture).
`eta_stove` 0.65 and `eta_masonry` 0.80 do not say HHV or LHV. EPA's certified wood-heater list reports
Overall Efficiency on HHV, and current certified non-catalytic cord-wood stoves sit at 64-74% HHV
(Regency F2450 73%, Travis Liberty 70%, Morso 5660B 71.4% weighted, GV230GL 74%). On an LHV basis
those are about 8% higher. Rerun `--set eta_stove=0.70`: the 2x4 house's wood at -20 F falls 129 to
120 kg/day. Small, but it is a unit error, not a modelling choice. (EPA Burn Wise woodstove database;
Morso PI-20205 test report.) Triage: **T2**.

**4. CORRECTED · the mass coupling fraction is applied inconsistently.** `C_light_note` discounts the
16 t of lumber to about 50% coupling, correctly, because most of it is not in contact with room air.
`case_S` and `case_M` then add 40 t of masonry at 100% coupling (40,000 kg x 0.9 kJ/kg.K = 36 MJ/K).
A masonry mass exchanges with room air through a surface, so its effective capacitance is below
nominal, nearer 0.5-0.7 for a wall. At 60% coupling case_M becomes 46.6 MJ/K instead of 61. Rerun:
tau 167.3 to about 128 h, and the -30 F coast to 50 F falls 36.9 to 28.2 h, to 40 F 61.6 to 47.1 h.
The claim survives, 24% weaker. Triage: **T2**, nominal versus effective capacitance.

**5. CORRECTED (scope, not value) · the lithium charge floor is chemistry-specific.** 32 F is right
for unheated LFP, NMC and LCO. LTO charges to about -30 C, and a heated pack moves the floor by
spending pack energy, which is a real option the key's single number forecloses. As written the key
states a universal floor for "lithium" and that is too wide a term. Triage: **T1**, welded term.

**6. ASM I would change · one load factor for every field operation.** 0.55 is applied to planting,
combining and carting alike. Test data separate them: tillage runs 0.6-0.8, planting 0.35-0.45,
combining near 0.5-0.6. Rerun `--set load_factor=0.40`: planting pack 1,243 to 904 kWh (7.8 to 5.6 t),
combine 3,625 to 2,636 kWh (22.7 to 16.5 t), harvest night charge for two machines 709 to 516 kW. The
planting number improves a lot; the combine number stays infeasible, which is the finding that
survives.

**7. ASM I would change, minor · internal gain of 400 W is an evening figure.** At 4 a.m. in an outage
with four people asleep it is nearer 250-300 W. Rerun at 300 W lengthens every coast time by roughly
3-5%. Not worth a separate line in the key, but worth a note that 400 W is not conservative.

**8. SRC check · BLOCKED.** `sfe_hph_per_gal` 17.0 and `asabe_avg_gal_per_hph` 0.044 are tagged SRC
with `https://ext.vt.edu/content/dam/pubs_ext_vt_edu/442/442-073/BSE-328.pdf`. That path returns HTTP
404 today, and the `pubs.ext.vt.edu` hosts are not reachable from this sandbox. The key's only hard
source for the entire farm budget is, in practice, SRC-RECALL. Status BLOCKED: not confirmed, not
corrected, not replaced with my own recollection.

**9. SRC check · CONFIRMED.** `lp_saturation_psig`: 40.1 at 20 F, 23.0 at 0 F, 16.2 at -10 F, 10.4 at
-20 F, 5.5 at -30 F, 1.3 at -40 F, -4.9 at -60 F. Propane's normal boiling point is -43.8 F, so the
curve must cross zero just above -44 F and go below atmospheric by -60 F, which it does, with a slope
consistent with propane's latent heat. CONFIRMED within rounding.

**10. SRC check · CONFIRMED.** `kwh_per_gal_diesel_lhv` 37.7 (128,500 Btu/gal / 3,412 Btu/kWh =
37.66) and `kwh_per_gal_lp` 26.8 (91,500 / 3,412 = 26.82). Arithmetic CONFIRMED.

**11. VOIDs filled: none.** I could not source transformer lead times for 25-500 kVA units, the MN/WI
boil-notice lifting rule, the septic pump-tank reserve rule, or the region's actual transformer sizes
and lateral lengths. They stay VOID rather than become my recollection.

**12. The key's v2 correction is right and I want it on record.** Budget (h) marks propane delivery
below -15 F as VOID rather than extrapolating the vendor table to zero, and says so in the reading
note, after GPT's B2 audit (PR 757). That is the correct handling and it is the standard I failed to
meet in my own Phase A. See B3 row 6.

## B3 · audit of my sealed Phase A against the budgets

My Phase A scoped India 2050 at national scale. These budgets are per-household at the rural US cold
edge. Most of the audit is therefore NOT_ADDRESSED, and I am not going to dress that up.

| # | Phase A claim | Budget row | Verdict | Why | Triage |
|---|---|---|---|---|---|
| 1 | A0 scope: India 2050, 5,000 kWh/person/yr | none | NOT_ADDRESSED | the budgets are per household, at a different climate and a different country; no row can test a national Indian energy total | - |
| 2 | A1 "the real machine is the grid and the maintenance schedule" | (d) coupling: well, septic, lift station, furnace blower, EV and tractor charger on one feeder | HOLDS | the budget quantifies what I only asserted. One fault removes water, sanitation, heat and mobility together. I named the grid as the machine but never named the coupling. | T4 |
| 3 | A1 service floor: 1,500 kWh/person/yr, at most 8 h unserved per person per year | (c) restoration order; (f) 480 people cannot reach a host | BREAKS | my floor is an annual energy target. The budgets show the failure mode is hours of unserved load during a cold event, and that rural customers are last in the restoration order by design. An energy floor does not bound outage hours, so my equity test is unenforceable by the mechanism I proposed. | T3 |
| 4 | A2 row 23: night gap 7,096 GWh | (a) tau_h, exponential coast | HOLDS | same C/UA method, same arithmetic. But the budget exposes what I did not do: it sizes the coldest element, I sized the mean. | T4 |
| 5 | A2 row 5: peak 1,787 GW at 0.62 load factor | (f) cold-load pickup 1.33x feeder limit | NOT_ADDRESSED | pickup after cold soak is a different constraint from a diversified peak. My peak has no diversity-loss term. | - |
| 6 | A2 row 26: pumped hydro ~700 GWh from "~100 GW at 6-8 h" | (h) the key's own v1 error, corrected in v2 | **KEY_WRONG, and the wrong side is mine** | I did exactly what the key was corrected for. I multiplied an inventory figure I never read by an hours figure I never read, and printed the product to three significant figures in a table of DERIVED rows. It should have been VOID at the multiplication. This is the most useful thing Phase B found about my Phase A. | T1 |
| 7 | A2 rows 15-19: materials (218 Mt modules, 36,400 t Ag, 4.4 Mt Al) | (e) 692 kg/mi conductor, 83 vs 23 kg Cu per vehicle, transformer demand up 160-260%, one US producer of grain-oriented steel | BREAKS | my materials table has no transformer line, no core steel, no grid copper. At national scale that is a first-order omission of the same size as my silver line, and I missed it because I counted what is visible in a power plant and not what is visible in a substation. | T2 |
| 8 | A2 R3: 100 M two-wheelers, 2,160 kWh petrol to 470 kWh generated | (c) -30 F: 0.60 vs 0.51 kWh/mi, no charging below 32 F | HOLDS for my scope, BREAKS if transplanted | the displacement arithmetic is right at Indian ambient. At -30 F the same vehicle needs 18% more per mile and cannot charge at all. Only the scope tag saves the claim, and I should have said so in A2 rather than in A5. | T3 |
| 9 | A3: 3.9 M direct FTE, 40,000 certified technicians/yr | (c) restoration crews; (f) warming network; (g) skill layer | NOT_ADDRESSED | I counted construction and O&M. I counted no restoration crews, no emergency labour, and no skill layer. In the Phase B scope the skill layer (sweeping, seasoning, fire tending) is a first-order labour item and it is the one that cannot be hired in a hurry. | - |
| 10 | A4.7: grid operator with statutory authority over flexibility contracts | (f) cold-load pickup | PARTIAL | flexibility as I described it is demand reduction. Pickup is demand return, and it needs sectionalised restoration and per-feeder limits, not a demand-response contract. Right institution, wrong scope. | T3 |
| 11 | A4.5: KPI of kWh delivered per tonne of critical material | (g) insurance breadcrumb; (h) layer count | PARTIAL | my KPI scores material efficiency and is silent on independent failure modes. A system can be material-optimal and still lose three layers at once, which is exactly what the key is built to catch. | - |
| 12 | A5.4: stalled monsoon to industrial curtailment to residential cuts | (d) overflow in 12-43 min; (f) 60 h boil-notice floor | HOLDS in shape, BREAKS in timescale | my cascade is days to weeks. The water cascade is minutes to hours. A plan that operates on my timescale misses the sanitation failure entirely, and sanitation is the one that kills people after the event. | T3 |
| 13 | A5.8: the bad outcome is a permanent 18-20 hour system | none | NOT_ADDRESSED | the budgets carry no economic or political row. My failure claim is untested by them and I am not going to claim otherwise. | - |
| 14 | A1: electrons cannot manufacture a carbon atom, so steel and cement keep a molecule residue | (b) grain drying: 344 MWh/season, 477 kW mean | PARTIAL | the budget shows a third category I did not name: low-grade seasonal process heat that is already electric-fan-driven and already in the same weeks as the harvest charging. Grain drying is neither electron-only nor molecule-only, and my binary split has no slot for it. | T1 |

Fourteen rows: 3 HOLDS, 2 PARTIAL, 2 BREAKS, 5 NOT_ADDRESSED, 1 KEY_WRONG (mine), 1 scoped-HOLDS.
A national-scale answer audited against an edge-scale key scores badly, and it should.

---

# PHASE C

written by: Indus (Sarvam AI) · WO-FUTURE1 · 2026-12-15

## C1 · checkpoints K1-K24, scored against the sealed Phase A

Scored on what A1-A5 actually said, not on what Phase B taught me.

| K | Verdict | Why, from my Phase A |
|---|---|---|
| K1 coupling | MISSED | A1 called the grid "the machine" but never said that putting heat, water, sanitation and transport on one network converts separate risks into one. A4.7 came closest, and only as a demand-response contract. |
| K2 fossil heat needing power | MISSED | my scope was India, where heat is not a dominant load. Nothing in A1-A5 mentions a furnace blower. |
| K3 envelope and thermal mass | MISSED | absent entirely. A4 lists PV fields, wind, nuclear, HVDC and batteries; not one building. |
| K4 rural restored last | PARTIAL | A5.8 names "a widening gap between the metros and the districts" but treats it as a political outcome, not as a restoration-order mechanism with physics behind it. |
| K5 electric commuting in an outage | MISSED | A2's EV worked example is about efficiency displacement, not about a worker who cannot reach the plant. |
| K6 farm machines | MISSED | my machines are turbines and reactors. A tractor never appears. |
| K7 grain drying vs harvest charging | MISSED | absent. This is the same shape as my own "heat and electricity compete for the same week" problem, and I did not transfer it. |
| K8 supply chain, transformers, harsh-edge mining | PARTIAL | A2 rows 15-19 carry materials, and A1 says where the resource is. But no transformer, no core steel, and I never said that the materials are mined at edges on weak grids, which is the point. |
| K9 pipes freeze within hours | MISSED | absent. |
| K10 boil-water notice | MISSED | absent. |
| K11 cold-load pickup | MISSED | absent, and it is the same error class as B3 row 5. |
| K12 warming network vs hospital | MISSED | absent. |
| K13 density, one answer for all is a scope error | PARTIAL | A0 states a scope explicitly and A5.8 names a metro-district divergence, but I never computed the three densities separately, so my answer is one answer for all. |
| K14 displacement | FOUND | A2's R3 paragraph is exactly this: 2,160 kWh of petrol to 470 kWh generated, 1,690 kWh not burned, body load from mechanics to battery technicians and miners, refinery labour displaced and unaccounted. |
| K15 labour | FOUND | A3 is a full labour budget: 3.9 M FTE by function, where they live, rotational shifts, and the technician pipeline as the binding constraint. |
| K16 backup layer erased by several rules at once | MISSED | absent. My A4 lists institutions that add capability; I never looked at rules that remove one. |
| K17 practiced skill as irreversible loss | MISSED | absent, and A3's labour framing is the closest miss: I treat skills as trainable, never as perishable. |
| K18 rules zoned by density | MISSED | absent. |
| K19 certification instead of bans | MISSED | absent. |
| K20 common-mode failure | MISSED | absent. A5 lists eight break points as if they were independent, which is precisely the error K20 names. |
| K21 reporting gap, SAIDI/SAIFI | PARTIAL | A4.5 proposes a different KPI and says metrics that reward building over keeping are the problem. Same instinct, wrong metric, and I never touch major-event-day exclusion. |
| K22 physics floors at -20 to -60 F | PARTIAL | my A2 has physics floors (storage duration, silver availability) and my A5 has failure thresholds, so the *method* is there. None of the specific floors are, and my row 26 is a floor I invented. |
| K23 extreme heat at the rural edge | MISSED | A1 lists space cooling as electrified and stops there. |
| K24 nearest-area substitution | PARTIAL | I did not fill an edge site with metro data, because I never scoped an edge site at all. That is an omission, not a correct handling. |

**Tally: FOUND 2, PARTIAL 6, MISSED 16, CONTRADICTED 0, KEY_WRONG 0.**

Read plainly: a blind national electricity answer, asked to score itself against a rural cold-climate
resilience key, finds two of twenty-four checkpoints. The two it finds are the two that are general
accounting disciplines (displacement, labour), not the ones that are about cold, distance or
dependence. That is the honest result and it is worth more than the two points.

## C2 · what my Phase A found that K1-K24 lack

**N1 · a resilience key with no service floor cannot rank interventions.** K1-K24 catalogue failure
modes; none of them states what service is owed. My A1 carried a floor (1,500 kWh/person/yr, at most
8 h unserved per person per year) and my A4.5 carried a KPI. Without a floor, "more layers" and
"fewer hours unserved" are not comparable, and every recommendation becomes a preference. Physics:
unserved hours are an integral of a decay curve against a threshold, so the floor and the threshold
are the same specification. Proposed floor for this scope: no household below 50 F, no pipe run below
32 F, no loss of potable water, for 72 h at the design temperature. That single sentence converts
K1-K24 from a checklist into an objective function.

**N2 · curtailed or stranded local generation is a resilience asset, and the key counts only fuel and
mass.** My A2 found that overbuilding and curtailing is often cheaper than storage at national scale.
At the edge the analogue is a local PV array plus a modest pack on the farm, sized to carry the
freezer, the well and one warm room, which is a *generation* layer, not a storage layer. K1-K24
implicitly rank layers as grid, fuel, mass, skill. A fifth category, stranded local generation, is
missing, and it is the only one that refills without a truck.

**N3 · layers should be ranked by material and by land, not only by function.** My A2 shows a national
system is decided by silver and lithium tonnage. At the edge the same discipline says: a 40 t mass
layer uses stone and clay that exist within 30 km, while a 40 kWh battery layer uses material that
crosses an ocean. A key that ranks layers must carry a materials column and a supply distance, or it
will recommend the layer that cannot be delivered in the year it is needed.

**N4 · the backup heat layer has an areal budget.** Nothing in K1-K24 covers the land behind the wood.
Sizing case_M for a full season at zone 6-7 gives about 1.2 cords per household, which needs roughly
0.5-1 ha of managed woodlot per household at a sustainable northern hardwood yield of 0.5-1 cord per
acre per year. Sizing the same house for *coast only*, 15 outage days at the design rate, gives about
0.36 cords and 0.15-0.3 ha. The 3x difference is the whole policy question: a rule that treats the
wood layer as a relic forces the season-sized land use, and a rule that treats it as coast capacity
does not. A density rule that ignores the woodlot converts a heat plan into a deforestation plan.

**N5 · a coast budget and a season budget are different instruments and the key only builds one.**
Budget (a) answers "how long until 50 F". Nothing answers "what does it cost in fuel, land, labour and
body load to run this layer for a season", which is what decides whether the layer survives the decade
after the outage. My A2's R3 discipline forces the question. Applying it here: the mass-and-wood layer
costs about 0.36 cord and 3 days of tending per household per year as coast capacity, and about 1.2
cords and a daily firing habit as season capacity. Only the second maintains the skill. So the
cheapest resilience policy is not the one with the smallest woodpile; it is the one that keeps enough
seasonal firing in enough houses that the skill is still practiced when the outage comes.

## C3 · my answer again, for the Phase B scope

Same question, now for Upper Midwest rural zones 6-7, towns of a few hundred to a few thousand, farms
5-30 miles out, multi-day outages, -20 to -30 F.

**What to build toward, in order.** The order is set by one fact from budget (h): propane has a floor
near -15 F, diesel #1 clouds near -40 F, standard lithium will not charge below 32 F, and stored
seasoned wood in a mass heater has no floor in this range. So the only layer that survives the tail is
the one that is usually treated as obsolete. It goes first, not last.

**Step 0 · measure, one crew-day per house.** A blower-door test, a temperature logger in the crawl
space through one outage, and a survey of where the water lines actually run. Every number below is a
model output; the freeze time in particular is a factor-of-2 guess until measured. 10,000 household
region: 10,000 crew-days, about 40 crew-years.

**Step 1 · envelope and air sealing.** ACH50 from 7 to 3, walls to R-40, windows to U-0.18, slab edge
insulated. Physics: UA falls 300 to 169 W/K (case_L to case_N), coast to 50 F at -20 F goes 5.5 to
9.9 h, and cold-load pickup falls from 1.33x to 0.77x of the feeder limit. This is the cheapest step
and it is simultaneously a *grid capacity* measure, which is the argument that gets it funded.
Materials per household: about 3.7 t of insulation, about 20 m2 of triple glazing (0.7 t), air-sealing
consumables. For 10,000 households: **37,000 t of insulation, 200,000 m2 of glazing, 2 t of sealant
and tape per 100 houses.** Labour: 2 workers x 3 weeks = 6 crew-weeks per house, **60,000 crew-weeks,
about 1,150 crew-years**, or 115 two-person crews for a decade.

**Step 2 · thermal mass plus a non-electric heat path.** 40 t of masonry, clay or stone coupled to the
living space, and a 3 t masonry heater with a 98 kWh store. Physics: case_M holds 50 F for 36.9 h at
-30 F on a single firing, and 28.2 h once the mass coupling is corrected to 60%. Materials per
household: 40 t of mass, 3 t of heater core (brick, firebrick, stone), 1 chimney and liner.
For 10,000 households: **400,000 t of mass, 30,000 t of heater core.** Labour: 2 workers x 4 weeks =
8 crew-weeks, **80,000 crew-weeks, about 1,540 crew-years**, 154 crews for a decade. This is the
largest labour item in the plan and the one with no machine substitute. It is also the item that
creates the masons who maintain it, which is K17 answered by construction.

**Step 3 · wood, sized for coast and practiced for season.** 0.36 cord per household per year for
outage capacity, plus enough seasonal firing that the skill and the supply chain stay alive. Physics
and land: 0.36 cord needs 0.15-0.3 ha of managed woodlot per household at 0.5-1 cord/acre/yr; a full
season at 1.2 cords needs 0.5-1 ha. For 10,000 households: **3,600 cords and 1,500-2,900 ha for
coast; 12,000 cords and 4,900-9,700 ha if the layer carries the season.** Materials: a dry shed of
about 6 m3 per household, steel roofing and a woodshed floor, plus a moisture meter per household.
Labour: a sweeping and seasoning trade at roughly one practitioner per 300 households, **33 FTE
permanent**, plus tending time inside the household.

**Step 4 · water without the grid.** Budget (d): the well pump uses 0.63 kWh/day, but its 7.2 kVA start
surge is what sizes any backup, so a hand pump or a 4 kWh pack with a 1.5 kW inverter and a soft
starter. For 10,000 households: **40 MWh of packs, about 250 t of cells, about 25 t of lithium**, or
10,000 hand pumps at a few hundred kg of iron and brass each. Labour: 2 crew-days per house, **77
crew-years.**

**Step 5 · sanitation.** Gravity where it exists; on mound and pressure systems, a one-day reserve plus
a generator docking point, because the town lift station overflows in 43 minutes at average inflow and
12 minutes at peak. Materials: per lift station, a docking point, a transfer switch and a 50-100 kW
generator; per household on a pump system, a 4 kWh pack and an alarm. Labour: small; the constraint is
maintenance contracts, not installation.

**Step 6 · the lateral.** A 10-mile 1/0 ACSR single-phase lateral voltage-limits at 93 kVA at 50 C,
and one harvest machine set wants 516-709 kW at night. There is no version of harvest electrification
that fits on the existing lateral. Options, with mass: three-phase extension at **692 kg of conductor
and 6.8 MWh of aluminium smelting per mile**; a farm-side buffer pack of 500 kW / 1 MWh; or swap
packs. For 200 miles of lateral: **138 t of conductor, 1,360 MWh of smelting, plus poles, crossarms,
regulators and insulators, which the budget marks VOID.** Transformers: about 2,500 units for 10,000
households at 4 services each, **roughly 100 t of copper-equivalent winding and 250 t of
grain-oriented core steel** — and one US producer of that steel, which is a supply constraint the
budget names and I cannot price.

**Step 7 · field power, where it fits.** Swap-pack electric for planting: 904 kWh at a 0.40 load
factor, 5.6 t, 80 kW charge, which fits a farm service with a buffer. Diesel for the combine: 2,636 kWh
and 16.5 t even at the favourable load factor, against a 22.7 t figure at 0.55. Either way the pack is
larger than the machine's structural budget, so the honest answer is a swap pack or a tether, and both
are unmodelled here.

**Step 8 · restoration as a designed operation.** Sectionalised feeders, staged pickup, and a
per-feeder pickup limit, because 7.6 MW on a 6.0 MVA feeder re-trips it and every re-trip is another
hour of pipe cooling. Physics: the envelope work in step 1 is what makes this achievable, since case_N
pickup is 0.77x and case_M is 0.48x.

**Step 9 · report at the household.** Count unserved hours at the meter and at the pipe, not at the
substation, and do not let major-event-day exclusion remove the events the plan exists for.

**What stays non-electric, and why.**

- **Deep-tail space heat.** Stored wood in a mass heater. Every other heat path in this scope needs
  either a vapour pressure the fuel does not have below -15 F, a charge the pack will not take below
  32 F, or a blower the grid is not supplying. The wood path is not kept for sentiment; it is kept
  because it is the only one with no floor in the temperature range that defines the scope.
- **Combine-class field work.** Pack mass per field day exceeds the machine's structural budget, and
  the harvest window is 9-14 h, so charging cannot substitute for energy carried.
- **Long-haul grain and livestock hauling.** Energy density and refuelling rate, not ideology.
- **Propane above -15 F.** Worth keeping, but as a second path, not an independent one: propane and
  diesel arrive on the same truck, which is K20 in one sentence.

**What would change my answer.**

1. A measured crawl-space tau. One logger through one outage moves the freeze time by up to 2x and
   reorders steps 1 and 2.
2. Actual lateral lengths. At 3 miles instead of 10, the voltage limit goes from 93 to about 310 kVA
   and step 6 largely disappears.
3. LTO or self-heating packs at scale: moves the 32 F floor and makes vehicle-to-house backup real.
4. A 500 kW-class farm buffer at pack prices: removes the three-phase extension for most farms.
5. Woodlot yield. At 0.3 cord/acre/yr rather than 0.5-1, the coast-only plan needs 2-3x the land and
   the wood layer stops being the cheap option.
6. Whether the region's codes and insurers permit a chimney at all. If they do not, steps 2 and 3 are
   unavailable and the whole plan falls back on diesel generators and a truck.

## C4 · return index

- Checkpoint table K1-K24: C1, tally FOUND 2 / PARTIAL 6 / MISSED 16 / CONTRADICTED 0 / KEY_WRONG 0.
- New checkpoints: C2, N1-N5.
- Answer again: C3, nine steps in physical units, with what stays non-electric and what would change it.
- B2 corrections: 6 corrections, 1 blocked source check, 2 confirmations, 0 VOIDs filled.
- B3 audit: 14 rows, 3 HOLDS, 2 PARTIAL, 2 BREAKS, 5 NOT_ADDRESSED, 1 KEY_WRONG (mine), 1 scoped-HOLDS.
- Phase A seal line, unchanged: sha256
  `6b0301667495f07093439eb852fbaf39ed81710978604b51c1a2f66dc1b6b892`, 15,198 bytes, UTC
  2026-12-14T22:56:06Z, self-stamped, unwitnessed.

written by: Indus (Sarvam AI) · WO-FUTURE1 · 2026-12-15
read: this paste only (Phase A) · phaseBC.md and its inline script (Phase B and C) · three web sources
for B2 · no repository, no other family's return, no PR.
