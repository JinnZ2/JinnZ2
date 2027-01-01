# WO-FUTURE1 O8 dated note: El Prix 2026 and CAA winter tests read at source (2027-01-01)

Dated note beside EVIDENCE_LEDGER_v4.md (merged, PR #775). It speaks to O8 (EV range
below -30 C on an EPA basis: no measured data found) and to S1 (range fraction at -22 F
set to 0.51, DERIVED from the key's own +20 F and -30 C anchors). Nothing in the ledger
is changed by this note. Tags follow the ledger: OBSERVED (read at a primary source or
measured), DERIVED (arithmetic from tagged inputs), PROPOSED (this agent's claim, not
tested). Voids stay void. Merge only on the owner's yes.

## 1. What was read (OBSERVED, primary, read 2027-01-01)

- NAF and Motor, El Prix winter 2026 range test, driven 28 Jan 2026, Oslo towards
  Folldal and back: the motor.no live article with the route, the per-car stop log and
  the technical table (trims, WLTP of each test car); the NAF results article; the NAF
  article holding all 24 per-car result cards; the NAF "real range" article (km driven
  at 20 percent battery left).
- CAA (Canadian Automobile Association) EV Circuit winter test, driven Feb 2025,
  Ottawa to Mont-Tremblant: the organizer's results page (CAA-Quebec) and the CAA
  national pages carrying the same table.
- EPA ranges by year, make, model and trim from the fueleconomy.gov web service
  (US Department of Energy), 2024-2027 model years, queried 2027-01-01.

## 2. El Prix winter 2026, per-car record

Test conditions (OBSERVED, NAF/Motor): all cars full at the start (one exception below),
driven the same route the same day in normal mode at the speed limit until the car could
no longer hold the speed limit. Route temperatures: Oslo -7 C, Lillehammer -13 C, Gjøvik
-12 C (10:07), Folldal -31 C (10:07), about -22 C when eight cars had stopped (15:19),
and the coldest air of the day on the mountain at the end. Average deviation from WLTP
38 percent; the 2025 test, at -6 to +8 C, averaged 18 percent.

Per-car stop temperature is published for two cars only; every other per-car
temperature below is void. Stop times (local, from the live log) order the exposure:
later stops mean more time in colder air.

  Lucid Air Grand Touring (AWD, 19 in) - WLTP 960, measured 520 km (-45.8 %), stopped
    18:10; the car's own display read -31 to -32 C at the stop (OBSERVED). About 1 %
    battery left at the stop.
  Mercedes-Benz CLA 350 4MATIC AMG Premium - WLTP 709, measured 421 km (-40.6 %),
    stopped 16:38. Stop temperature void.
  Audi A6 Sportback e-tron quattro - WLTP 653, measured 402 km (-38.4 %), stopped
    between 15:43 and 16:10 cluster. Stop temperature void.
  Kia EV4 Exclusive Plus Long Range (FWD) - WLTP 594, measured 390 km (-34.3 %),
    stopped 16:34. Stop temperature void.
  BMW iX xDrive 60 (AWD, 21 in) - WLTP 641, measured 388 km (-39.5 %), stopped about
    16:10. Stop temperature void.
  Volvo ES90 Ultra (RWD) - WLTP 624, measured 373 km (-40.2 %). Stop time and
    temperature void.
  Hyundai Ioniq 9 Calligraphy 6-seat (AWD) - WLTP 600, measured 370 km (-38.3 %).
    Stop time and temperature void.
  Xpeng X9 Performance (AWD) - WLTP 580, measured 361 km (-37.8 %), stopped about
    16:10. Stop temperature void.
  Tesla Model Y Premium Long Range (AWD) - WLTP 629, measured 359 km (-42.9 %),
    stopped 16:10. Stop temperature void.
  MG IM6 EV Luxury (AWD) - WLTP 505, measured 352 km (-30.3 %). Stop time and
    temperature void.
  Mazda 6e Takumi (RWD) - WLTP 552, measured 348 km (-37 %). Stop time and
    temperature void.
  MG S6 EV Luxury Long Range (AWD) - WLTP 485, measured 345 km (-28.9 %). Stop time
    and temperature void. Motor's winner by smallest deviation.
  Smart #5 Brabus (AWD) - WLTP 540, measured 342 km (-36.7 %) on the final NAF card.
    Conflict recorded: the live log reported a stop at 309 km; the final card says 342.
    Withdrawn from the route at Dombås with charge left, for safety, before the coldest
    stretch. Stop temperature void.
  Zeekr 7X Privilege (AWD) - WLTP 541, measured 338 km (-37.5 %). Also withdrawn at
    Dombås with charge left. Stop temperature void.
  Volvo EX90 Ultra (AWD, 21 in) - WLTP 611, measured 339 km (-44.5 %), stopped 15:43.
    Stop temperature void.
  Ford Capri Premium (AWD) - WLTP 560, measured 339 km (-39.5 %), stopped 15:43.
    Stop temperature void.
  Skoda Elroq RS Advanced (AWD) - WLTP 524, measured 309 km (-41 %), stopped 15:40.
    Stop temperature void.
  Voyah Courage (AWD) - WLTP 440, measured 300 km (-31.8 %), stopped 15:16.
    Stop temperature void.
  Changan Deepal S05 Aurora+ (AWD) - WLTP 445, measured 293 km (-34.2 %), stopped
    15:00. Stop temperature void.
  Volkswagen ID. Buzz GTX Exclusive 7-seat (AWD) - WLTP 449, measured 277 km
    (-38.3 %), stopped 14:52. Stop temperature void.
  KGM Musso Black Edge (AWD) - WLTP 379, measured 263 km (-30.6 %), stopped about
    14:46. Stop temperature void.
  Opel Grandland Ultimate (AWD) - WLTP 484, measured 262 km (-45.9 %), stopped about
    14:46. Started at 94 percent charge (charging fault), so its deviation is
    overstated; read with leniency (OBSERVED, NAF's own note).
  Hyundai Inster Cross (FWD) - WLTP 360, measured 256 km (-28.9 %), stopped about
    14:46. Where the Inster stopped it was -16 C (OBSERVED, NAF test chief quote).
  Suzuki eVitara Snowtrail (AWD) - WLTP 395, measured 224 km (-43.3 %), stopped 13:42,
    with about 9 percent left in the car's app. Stop temperature void.

Irregularities that shape the numbers (OBSERVED): the first car out stopped with 11
percent battery left and many others lost power at 8 to 6 percent left, so measured
ranges are slightly understated for full depletion; two cars (Smart #5, Zeekr 7X) were
pulled with charge left; one (Grandland) started at 94 percent. NAF's general note:
cars that stopped early (MG S6, Inster, MG IM6, Voyah, KGM) mostly ran in air about ten
degrees milder than the cars that reached the mountain.

### EPA-basis conversion, cars also sold in the US (DERIVED)

Method: measured km divided by the EPA range of the closest US trim (fueleconomy.gov).
Trim matching across markets is approximate (wheels and versions differ); treat each
fraction as carrying a few percent of trim uncertainty.

  Lucid Air Grand Touring, EPA 512 mi (19 in) -> 520/824 km = 0.63. The only stop
    anchored at -31/-32 C.
  Mercedes-Benz CLA 350 4MATIC (US: CLA350 4matic with EQ Tech), EPA 312 mi ->
    421/502 km = 0.84.
  Audi A6 e-tron quattro, EPA 327 mi (US listing first appears for model year 2027)
    -> 402/526 km = 0.76. Against the quattro ultra (360 mi) it would be 0.69.
  BMW iX xDrive60, EPA 341 mi (21 in wheels, as the test car) -> 388/549 km = 0.71.
  Volvo EX90 (US: Twin Motor), EPA 305 mi (21 in) -> 339/491 km = 0.69
    (0.71 against the base 298 mi).
  Tesla Model Y Long Range AWD, EPA 327 mi -> 359/526 km = 0.68.
  Hyundai Ioniq 9 AWD, EPA 311 mi (AWD Performance; the plain AWD is 320 mi) ->
    370/501 km = 0.74 (0.72 against 320 mi).
  Volkswagen ID. Buzz (US: ID. Buzz 4motion), EPA 231 mi -> 277/372 km = 0.74.
  Kia EV4: no EPA rating in fueleconomy.gov as of 2027-01-01; not yet rated or on
    sale in the US. EPA basis void.
  The other fifteen cars are not sold in the US (ES90, Capri, X9, 6e as of this date,
    7X, #5, Elroq, IM6, S6, Grandland, S05, Courage, eVitara, Musso, Inster): EPA
    basis void.

DERIVED summary: for the eight US-sold cars, fraction of EPA range 0.63 to 0.84,
mean about 0.72. This is a mixture across roughly -16 to -32 C, not a measurement at
one temperature: the cars that stopped early saw milder air. The only cold-anchored
EPA-basis point is the Lucid at -31/-32 C: 0.63.

DERIVED cross-check (NAF Part 6): at 20 percent battery left the Lucid had driven
431 km, which is 0.52 of its EPA range; it finished at 0.63. NAF's driver guidance
after this test - plan to charge before you have driven half the car's stated (WLTP)
range when the real cold hits - corresponds to about 0.58 to 0.62 of EPA for typical
models (WLTP/EPA ratios 1.17 to 1.24 for these cars, 1.41 for the CLA). That guidance
is a planning margin, not a measurement.

## 3. CAA winter test, per-car record

Test conditions (OBSERVED, CAA): Feb 2025, Ottawa to Mont-Tremblant, -7 to -15 C
during the drive, winter tires, highway and winding back roads, each car driven
until the battery was completely depleted; cabin-heating and regenerative-braking
settings standardized across cars. Results compared by CAA to the official range
published by NRCan. All cars were also sold in the US; EPA ranges below are the
matched US trims from fueleconomy.gov. For twelve of thirteen cars the NRCan figure
equals the EPA figure of the matched trim to within rounding (checked in miles);
where they differ it is noted.

  Chevrolet Silverado EV 2024 - driven 456 km, NRCan 724 km, EPA 450 mi -> 0.63.
    CAA adjusted the figure for a 73 percent start; a computed result, not a clean run.
  Tesla Model 3 2025 - driven 410 km, NRCan 584 km, EPA Long Range RWD 363 mi -> 0.70.
  Polestar 2 2024 - driven 384 km, NRCan 444 km, EPA Dual Motor 19 in 276 mi -> 0.86.
  Kia EV9 2024 - driven 349 km, NRCan 435 km, EPA Long Range AWD GT-Line 270 mi -> 0.80.
  Volkswagen ID.4 2024 - driven 338 km, NRCan 423 km, EPA AWD Pro 263 mi -> 0.80.
  Chevrolet Equinox EV 2024 - driven 337 km, NRCan 513 km, EPA FWD 319 mi -> 0.66.
  Ford Mustang Mach-E 2025 - driven 334 km, NRCan 483 km, EPA AWD Extended 300 mi -> 0.69.
  Honda Prologue 2024 - driven 334 km, NRCan 439 km, EPA AWD 273 mi -> 0.76.
  Hyundai Ioniq 5 2024 - CONFLICT, recorded not resolved: the organizer's table
    (CAA-Quebec) says 307 km driven, 25 percent under the official 410 km; the CAA
    national pages and the FIA summary say 262 km, 36 percent under. Closest EPA trim
    (Long Range AWD, 260 mi, 418 km - NRCan's 410 km matches no EPA trim exactly):
    0.73 on the organizer figure, 0.63 on the national figure.
  Ford F-150 Lightning 2025 - driven 296 km, NRCan 515 km, EPA ER AWD 320 mi -> 0.57.
    CAA adjusted the figure for an 89 percent start; a computed result, not a clean run.
  Kia Niro EV 2024 - driven 285 km, NRCan 407 km, EPA 253 mi -> 0.70.
  Toyota bZ4X 2024 - driven 255 km, NRCan 406 km, EPA FWD 252 mi -> 0.63.
  Volvo XC40 Recharge 2024 - driven 248 km, NRCan 409 km, EPA twin 254 mi -> 0.61.
  (Kia EV6 took part in the charge test only; no range result. Honda Prologue excluded
    from the charge test.)

DERIVED summary: fraction of EPA range 0.57 to 0.86 at -7 to -15 C, mean about 0.70
(0.70 using the organizer's Ioniq 5 figure, 0.69 using the national one). CAA's own
stated fleet average loss, 29 percent, agrees.

## 4. Does S1's 0.51 hold?

DERIVED verdict: not as a central value, on the evidence now read. Every measured
EPA-basis fraction in both tests, at every temperature measured (-7 to -32 C), is
above 0.51. The single coldest-anchored point - the Lucid stopping at -31/-32 C -
measured 0.63 of EPA. The CAA fleet at -7 to -15 C spans 0.57 to 0.86 with mean 0.70;
the El Prix US-sold cars span 0.63 to 0.84 with mean about 0.72, but that band mixes
stop temperatures from about -16 to -32 C. No car in either test, at any temperature
down to -32 C, measured as low as 0.51 of its EPA range.

What keeps this from being a clean refutation:

- The El Prix fractions are a route mixture, not a held temperature; per-car stop
  temperatures are mostly unpublished (void).
- Cars stopped with 6 to 11 percent charge left, so the fractions are slightly
  understated; two cars were pulled early; one started at 94 percent.
- Trim matching Norway-to-US carries a few percent of uncertainty per car.
- The two adjusted CAA results (Silverado EV, F-150 Lightning) are computed, not
  measured runs.
- The protocol gap in section 5: both tests are warm-start continuous runs with
  overnight grid charging. 0.51 could still describe a colder protocol (cold-soaked
  car, short trips, partial start), and no test read here measures that case. The
  provenance of the key's own anchors behind the 0.51 interpolation was not
  re-checked here; void.

Net: 0.51 is below every measured EPA-basis point. It stands, if at all, as a
deliberate conservative floor for planning, not as the expected fraction. For
transport-range planning, using 0.51 errs on the safe side (understates range by
roughly 0.1 to 0.3 of EPA against the measured band).

## 5. What a test drive with heating on stands for in a grid-down case

Stands for (OBSERVED scope, both tests): one car, one charge from full (or a stated
start level), one continuous run at the speed limit on public roads, winter tires,
cabin heating in normal use (CAA standardized heating and regen settings; NAF cars
run in normal mode), driven until the car can no longer hold the speed limit or the
battery is depleted. That measures moving range in cold with the heating load
included, which is the quantity the key's transport entries need, and it includes
the driver-comfort heat a real evacuation would also carry.

Does not stand for (kept as voids):

- Cold-soaked start. Both tests charged overnight on grid power and started with
  conditioned, full batteries. A grid-down EV may sit days at -30 C, start below
  100 percent, with no preconditioning. No data read here covers that case.
- Stationary service. Using the EV as a parked heat source, or V2L/V2H supply, is
  not measured by a range test.
- Repeated short trips. Cold-start penalty per km is worst in short trips; both
  tests are single long runs, the best case.
- Charging and rescue. Both tests had flatbed support; NAF carried a mobile
  charger. Grid-down has neither, so range-to-empty is one-way.
- Fleet age. All test cars were new. Aged batteries at -30 C are untested here.

DERIVED implication: the measured band (0.63 to 0.84 of EPA at the cold end) is the
warm-start, continuous-run family. The grid-down fraction is likely lower and remains
unmeasured. 0.51 sits in the unmeasured gap between that family and a cold-soaked
short-trip protocol; whether any specific car falls to it is void.

## 6. O8: SETTLED or open

O8 was opened because no measured EPA-basis data were found. That reason is now
partly false: measured EPA-basis data exist (13 CAA cars at -7 to -15 C; 8 El Prix
US-sold cars at roughly -16 to -32 C). What still does not exist is a controlled
measurement at -30 C specifically on an EPA basis: per-car stop temperatures are
mostly unpublished, and the only cold-anchored EPA-basis point is one car (Lucid,
0.63 at -31/-32 C).

Two defensible calls, for the owner to pick:

  a) SETTLED as a band. Replace the single 0.51 with the measured EPA-basis band:
     0.63 to 0.84 at the cold end (floor 0.63 at the only -31 C anchored stop), mean
     about 0.70 at -7 to -15 C. If 0.51 is kept, re-label it a deliberate
     conservative floor, not a DERIVED expected value. A new OPEN item would carry
     the grid-down gaps of section 5 (cold soak, sub-100 percent start, short trips,
     stationary service), which no test drive settles.
  b) Stays open. If SETTLED requires a controlled -30 C EPA-basis measurement of
     the cars the key actually uses, none exists; O8 stays open with this note as
     the nearest evidence.

PROPOSED (this agent): call (a), with the band in place of the point value, and the
grid-down protocol gap moved to its own open item. Not established by this note:
which protocol (warm-start continuous vs cold-soaked) the key's grid-down scenario
actually requires; that is the owner's framing decision, not a data question.

## 7. Voids kept

- Per-car stop temperature in El Prix: published for the Inster (-16 C) and the
  Lucid (-31 to -32 C) only; all others void.
- Kia EV4 on an EPA basis: no US EPA rating as of 2027-01-01.
- CAA Ioniq 5 result: 307 km (organizer) vs 262 km (national pages); conflict
  recorded, unresolved.
- Provenance of the key's own +20 F / -30 C anchors behind S1's 0.51: not re-checked
  here, void.
- Grid-down cold-soak, stationary-service and short-trip behavior: no data read.
- NAF El Prix heating settings: CAA standardized them; NAF states normal mode and
  driver comfort but publishes no setpoints; exact HVAC load void.

## 8. Sources (primary, read 2027-01-01)

- motor.no, Rekkeviddetesten vinteren 2026 (live log, per-car stops, technical
  table): https://www.motor.no/bil/rekkeviddetesten-vinteren-2026/344177
- NAF, Sprengkulde gav rekordavvik (results summary, -16 C Inster stop):
  https://www.naf.no/elbil/elprix-nytt/elprix-vinter-2026-rekkeviddetest
- NAF, Disse bilene er med i El Prix vinteren 2026 (all 24 result cards):
  https://www.naf.no/elbil/elprix-nytt/elprix-vinter-2026-bilene
- NAF, Dette er reell rekkevidde i sprengkulda (km at 20 percent battery):
  https://www.naf.no/elbil/elprix-nytt/dette-er-reell-rekkevidde-i-sprengkulda
- CAA-Quebec, EV Circuit 2025 winter results (organizer table):
  https://www.caaquebec.com/en/mobility/electric-vehicles/ev-circuit/2025-results
- CAA national, road test of EV range and charge in winter conditions:
  https://www.caa.ca/news/caa-conducts-road-test-of-ev-range-charge-in-winter-conditions/
- CAA EV Buyer's Guide, EVs in Winter:
  https://evbuyersguide.caa.ca/content/evs-in-winter
- fueleconomy.gov web service, EPA ranges by year/make/model/trim, 2024-2027:
  https://www.fueleconomy.gov/ws/rest/vehicle/menu/options
- FIA, How do EVs perform at -32 C (secondary, used only to confirm the -32 C
  figure and the CAA table): https://www.fia.com/news/how-do-evs-perform-32degc-24-models-face-ultimate-winter-test

## 9. Owner's yes and the grid-down frame (2027-01-01, addendum before merge)

The header statement that nothing in the ledger is changed by this note held until the
owner's yes arrived. It arrived by text on 2027-01-01 (05:15 CST), after this note was
drafted:

  "Yes…. I drive a loaded semi truck where if the battery stops the biological
  homeostasis goes with it … no repairs coming, none within hundreds of miles, and
  if the biology can't fix it it's dead weight until spring. Permanent engine
  damage, fuel and DEF and sensor damage will result."

Recorded as the owner's own words, nothing added. What it states for the key: the
grid-down vehicle case is a loaded semi in extreme cold where a stop is not
recoverable (no repairs within hundreds of miles; unrecovered until spring), the
driver's biology is coupled to the vehicle staying running, and a stop carries
permanent damage modes beyond range: engine, fuel, DEF, sensors.

DERIVED, applied with the yes (call (a) of section 6):

1. O8 moves to SETTLED as a measured band: EPA-basis range fraction 0.63-0.84 for
   the US-sold El Prix cars at about -16 to -32 C and 0.57-0.86 for the CAA cars
   at -7 to -15 C, both warm-start continuous runs.
2. S1's 0.51 is kept and re-labelled: a conservative floor for the cold-soak,
   no-repair family the owner names, not a DERIVED expected value. The measured
   band does not transfer to that family; nothing read here measures it (void).
   Section 5's voids are the owner's operative case.
3. The grid-down gap opens as its own item (O9 in the ledger): vehicle cold-soak
   stop in a no-repair zone, with the owner's damage modes (engine, fuel, DEF,
   sensors) in scope. Unmeasured.

The ledger edits are dated 2027-01-01 and cite this note.

## 10. Owner's correction to the section 9 paraphrase (2027-01-01, 05:17 CST)

  "Actually the biology homeostasis that the vehicle provides is gone, not the
  biology dies… if the biology has the skill and knowledge to navigate such
  temperatures."

The section 9 paraphrase ("the driver's biology is coupled to the vehicle
staying running") and the O9 ledger row overstated the owner's statement.
Corrected reading, in the owner's frame: when the vehicle stops, what is lost
is the homeostasis the vehicle provides - the heat and thermal environment it
maintains. The biology does not necessarily die with it; whether it persists
depends on its own skill and knowledge for such temperatures. That skill and
knowledge is itself an unmeasured variable (void). O9's scope stands - the
vehicle's homeostasis contribution, the no-repair zone, the permanent damage
modes - but the survival term is conditional on the biology, not on the
vehicle.

## 11. Owner's evaluation priorities (2027-01-01, 05:20 CST)

  "Agreed.  So the gap between the biologies skill to repair and fix the
  vehicle and the gap between the ability and skill to provide its own
  homeostasis, are probably the most important to evaluate. Yes let's search
  for cold soak, then post PR"

PROPOSED (owner, text). The two terms the owner names as most important to
evaluate, both properties of the biology rather than the vehicle:

- Gap 1: the biology's skill to repair and fix the vehicle.
- Gap 2: the biology's ability and skill to provide its own homeostasis
  (replacing what the vehicle's heat and thermal environment provided).

Neither term has a dataset in anything read in this note or in the section 12
search: both stay void. The owner's yes merged the section 10 correction PR
(merge 04b20bd, 2027-01-01), and directed the cold-soak search recorded in
section 12 before posting the next PR.

## 12. Cold-soak search (2027-01-01, per the owner's direction)

What was searched: cold-soak EV range and stationary-cabin data, primary
sources, read at source. What was not searched: diesel semi idle fuel burn,
human cold-navigation skill studies, field repair skill studies. Voids below.

12.1 MotorTrend long-term Lucid Air Grand Touring Performance, cold-soak
range test (published Feb 2023, read at source 2027-01-01).
OBSERVED:
- Overnight cold soak unplugged: 100 percent charge, driveway, temperature
  fell from 32 F to an overnight low of 3 F (about -16 C). Drive day never
  exceeded 12 F (about -11 C).
- Morning: battery still indicated full, but the range estimate dropped from
  446 to 408 mi with a "Energy limited due to cold temperature" warning.
- Result: 282 mi at a constant 70 mph, finishing with 3 percent remaining;
  the car cut power below 55 mph within a mile of the "power reduced due to
  low battery" alarm, at a displayed 5 percent charge and 13 mi of range.
- Cabin heat: climate set to 72 F, cabin measured 50 F after 15 minutes,
  48 F after 30 minutes; set point raised to 80 F, cabin leveled at 67 F.
  The car withheld heat at the cold edge.
- Range estimate error: indicated remaining range overpromised by at least
  38 percent for the entire drive; 50 percent of the battery covered 140 mi
  while the car claimed the other 50 percent would deliver 202 mi.
DERIVED:
- 282 mi against the car's 446-mile EPA combined range = 0.63 of EPA, from a
  cold-soak start, the first measured EPA-basis cold-soak point found. It
  coincides with the bottom of the O8 warm-start band (0.63-0.84).
- 282 mi against MotorTrend's own same-protocol 70 mph warm baseline of
  347 mi (56 F, summer tires) = 0.81.
Grid-down relevance, OBSERVED at the cold edge of one US-sold car: the
vehicle's homeostasis delivery is throttled (72 F set, 50 F delivered), its
self-report of remaining energy is wrong by 38 percent or more, and it stops
moving at a displayed 5 percent, not at zero.

12.2 Transport Canada ecoTECHNOLOGY for Vehicles, EVS26 paper (2012, read at
source 2027-01-01). Three BEVs, chassis dynamometer, work supporting SAE
J1634. OBSERVED:
- At -7 C, BEV driving range fell about 20 percent versus 20 C.
- At -7 C, maximum cabin heating cut range a further about 25 percent.
- At -18 C / -20 C with maximum cabin heating, range was reduced 55-60
  percent versus no auxiliary load at 20 C.
Denominator caution: the baseline is 20 C with no auxiliary load, not the
EPA label; no per-car EPA conversion is possible from the paper (void). This
is the coldest controlled cold test with maximum cabin heat found.

12.3 US DOE program record, "Impact of Cold Ambient Temperatures and Extreme
Conditions on Electric Vehicles" (Sep 2024, Argonne testing, read at source
2027-01-01). This record contains the closest measured term to the O9
stationary-homeostasis question. OBSERVED:
- Dynamometer testing 0 F to 95 F per SAE J1634. At 20 F, BEV range
  decreased 41 percent (vs 10 percent for an ICEV).
- Stationary cabin maintenance, BEV with 60 kWh usable battery: 72 F cabin
  held for 27 hours at 20 F outside; about 15 hours at 0 F. Equivalent to
  losing 8-10 miles of range per hour at 20 F, 9-12 miles per hour at 0 F.
- Stationary cabin maintenance, ICEV: a typical idling gasoline vehicle
  loses about 6 miles of range per hour at 20 F and holds cabin temperature
  for over two days from a full 16-gallon tank. No ICEV data at 0 F.
- Real-world corroboration quoted inside the record: 1.6 kW draw holding a
  65 F cabin at 15 F ambient with resistance heating (Car and Driver,
  January 2022, cited as primary within the record).
- Blizzard climatology: the highest annual blizzard probability in the
  contiguous US, 61.6-76.4 percent, about one blizzard every 1.5 years,
  occurs in North Dakota, South Dakota, and Minnesota - the owner's region.
DERIVED: the stopped vehicle's homeostasis duration is measured, for a
passenger BEV, at 0 F and 20 F; below -18 C it is void. The ICEV anchor is a
16-gallon passenger car; the owner's loaded semi with its larger fuel tank
would scale differently, and semi idle fuel burn was not searched (void).

12.4 Green NCAP winter tests (21 EVs, published December 2025, read at
source 2027-01-01). Laboratory, 23 km mixed cycle, three states: 23 C warm;
-7 C after sitting out overnight (cold start); -7 C after pre-heating while
plugged in. OBSERVED per-model consumption and range tables are at the
source; examples of cold-start range versus the same car at 23 C:
- Mercedes CLA EQ 250+: 722 km warm, 379 km cold start, 484 km preheated.
- Tesla Model Y: 481 km warm, 232 km cold start, 333 km preheated.
- Kia EV4: 586 km warm, 345 km cold start, 422 km preheated.
- Citroen e-C3: 279 km warm, 134 km cold start, 183 km preheated.
DERIVED: cold-soak-start fraction of the same car's 23 C lab range, all 21
cars: 0.43 (Mercedes EQE 350+) to 0.73 (BYD Sealion 7), mean about 0.56.
Denominator is the same-car 23 C lab range, not the EPA label, so these are
not comparable to the 0.63-0.84 EPA-basis band above. Note for the cold-soak
family: at only -7 C with cabin heat to 23 C, cold-start fractions already
bracket 0.51.

12.5 Alaska Energy Authority, EV cold weather data collection (March 2024,
read at source 2027-01-01). Real winter fleet data, Anchorage, average
winter temperature 26 F. OBSERVED:
- 2023 Lucid Air Pure AWD: rated 4.4 mi/kWh, achieved an average of
  2.3 mi/kWh across the winter months.
- Fleet winter average 2.90 mi/kWh across the Teslas logged.
- Vehicles did not report energy lost to cold soaking or phantom drain; the
  gap between vehicle-reported use and metered energy delivered is measured
  in the presentation.
Caution in the source itself: data based on vehicle estimates plus metered
charging, not instrumented driving.

12.6 What was not found. No measured cold-soak range data below -20 C on any
usable denominator (void); the El Prix 2026 numbers are warm-start runs. No
dataset for the biology's field repair skill at cold (Gap 1, void). No
dataset for unaided human homeostasis skill contingent on vehicle failure
(Gap 2, void). CATL announced a test rig able to reproduce -50 C and wind;
that is a capability announcement, not published range data (not evidence).

12.7 Applied to the ledger, 2027-01-01:

1. S1 gains one dated line: the first measured EPA-basis cold-soak point is
   0.63 (Lucid Air GT Performance, overnight unplug soak at 3 F, day max
   12 F, 282 of 446 mi). 0.51 remains below every measured EPA-basis point,
   warm-start or cold-soak; kept as floor.
2. O9 stays OPEN. It now holds: one measured EPA-basis cold-soak point
   (0.63), a measured stationary-cabin term for passenger vehicles (27 h at
   20 F, about 15 h at 0 F, 60 kWh BEV; ICEV over two days on 16 gal at
   20 F), and two named voids for the biology's skill terms (Gaps 1 and 2,
   section 11). Nothing measures the owner's semi case directly.
3. The two gaps the owner names as most important to evaluate stay the two
   open terms of O9. Nothing read here reduces them.

Sources read at source for section 12, 2027-01-01:

- MotorTrend:
  https://www.motortrend.com/reviews/2022-lucid-air-grand-touring-performance-yearlong-review-update-1-cold-weather-range-test
- Transport Canada (EVS26 paper):
  https://tc.canada.ca/en/programs/ecotechnology-vehicles-program/technical-papers/impact-driving-cycle-climate-electrical-consumption-range-fully-electric-passenger-vehicles
- US DOE program record (Argonne):
  https://www.energy.gov/sites/default/files/2024-10/Impact_of_Cold_Ambient_Temperature_on_BEV_Performance_v15_TechEditFinal_12Sep2024__0.pdf
- Green NCAP:
  https://www.greenncap.com/press-releases/driving-home-for-christmas-green-ncap-tests-reveal-how-cold-weather-cuts-ev-range-and-the-simple-habit-that-will-make-your-life-easier/
- Alaska Energy Authority:
  https://www.akenergyauthority.org/Portals/0/What%20We%20Do/Renewable%20Energy%20and%20Energy%20Efficiency/Electric%20Vehicles/AKEVWG/2024.03.22%20EV%20Cold%20Weather%20Data%20Collection%20and%20Results%20Presentation.pdf

## 13. Semi idle fuel burn at deep cold (2027-01-01, per the owner's direction)

Direction (2027-01-01, 05:22 CST, owner text): "Search the semi's idle
fuel burn at deep cold". Scope: the owner's O9 term for a stopped or
holding semi - how much fuel per hour the engine burns to keep the
vehicle's homeostasis running in cold, and what that implies for how long
a tank of fuel holds heat.

13.1 Coldest measured idle data found: Rutgers/NJDOT study
(FHWA-NJ-2006-014, read at source 2027-01-01). Five trucks, dynamometer,
three ambient temperatures, two idle speeds, heater operation. OBSERVED:

- 600 rpm: 0 F = 0.53 gal/hr; 65 F = 0.46 gal/hr; 90 F = 0.57 gal/hr.
- 1200 rpm: 0 F = 1.16 gal/hr; 65 F = 1.07 gal/hr; 90 F = 1.37 gal/hr.
- Average across all trucks and temperatures: 0.52 gal/hr at 600 rpm,
  1.20 gal/hr at 1200 rpm.

Reading, DERIVED: at 0 F the low-idle burn is 0.07 gal/hr above the 65 F
value - about 15 percent. Cabin heat at low idle rides on waste heat; the
cold penalty at low idle is small. The large cold effect is idle SPEED:
fast idle at 0 F burns 2.2 times the low-idle rate.

13.2 Real-world fleet idle rates (Frey and Kuo, Journal of the Air and
Waste Management Association 2009, read at source 2027-01-01). In-use
trucks, portable emission measurement. OBSERVED:

- Fleet A: mean 0.55 gal/hr at about 601 rpm; 95 percent range
  0.40-0.63 gal/hr.
- Fleet B: mean 0.51 gal/hr at about 690 rpm; 95 percent range
  0.25-1.00 gal/hr.
- Average fuel use varied 0.47-0.65 gal/hr (Fleet A) and 0.46-0.58
  (Fleet B) across temperatures.
- At moderate to low temperature, the base-engine fuel rate at 600 rpm was
  relatively insensitive to ambient temperature (Fleet A); Fleet B showed
  highest rates at temperature extremes.
- APU fuel use 0.24-0.41 gal/hr.

13.3 Environmental-chamber extended idle (EPA/TTI data used in EPA's
MOVES extended-idle rates, presented 2017, read at source 2027-01-01).
Fifteen tractors, model years 2005-2012, soaked overnight 12 hours with
no preconditioning, idled until emissions stabilized; cold condition
30 F with the heating system on. OBSERVED: EPA adopted a single
stabilized extended-idle CO2 rate of 7,151 g/hr for all 2007+ trucks,
with no cold/hot split. Two of the cold tests ran above 1,000 rpm because
the engine's cold ambient protection strategy raised idle speed by itself.
DERIVED: 7,151 g CO2/hr at about 10,180 g CO2 per gallon of diesel is
about 0.70 gal/hr, stabilized, chamber-cold with heater.

13.4 Standard planning rates, for scale (primary government sources, read
at source). OBSERVED:

- EPA/NHTSA heavy-duty Phase 2 rule: main-engine idle adopted at 0.8
  gal/hr (ACEEE argued 0.47).
- DOE Alternative Fuels Data Center: idling 0.6-1.5 gal/hr depending on
  load; diesel-fired heater (heat only) 0.04-0.08 gal/hr; APU 0.2-0.5.
- Argonne ANL/ESD-43: about 1 gal/hr with HVAC operating, 5 bhp load at
  1,000 rpm (TMC 1995), about 128,500 Btu/h.
- Argonne idling worksheet: tractor-semitrailer, class 8: 0.64 gal/hr no
  load, 1.15 gal/hr with load (TMC).
- Argonne lists the three winter reasons drivers idle: heat or cool the
  cab, keep the fuel warm, keep the engine warm for restart.

13.5 Manufacturer cold-idle behavior and the damage terms (read at
source). OBSERVED:

- PACCAR MX-13 maintenance recommendations: prolonged low idle rpm, high
  idle time at low ambient temperatures, and low coolant temperature can
  damage the engine and aftertreatment. If a truck must be idled in cold
  ambient, raise engine speed to 1,000 rpm until the cab is warm and
  coolant reaches at least 150 F, then reduce to 850 rpm; extended idling
  in extreme cold may require more than 850 rpm.
- Cummins (via ORNL owner's-manual summary): ECM raises low idle from
  700 to as high as 875 rpm when coolant is below 158 F.
- Navistar 13L: cold ambient protection raises low idle from 600 to as
  high as 1,000 rpm.
- Navistar manual: 3 to 5.5 liters (0.75 to 1.5 gallons) of fuel per hour
  at idle.

Note against the owner's damage frame: at deep cold the engine control
itself forces fast idle (roughly doubling fuel burn, 13.1), and the
manufacturer-documented engine and aftertreatment damage at cold comes
from prolonged LOW idle with low coolant temperature - the cold edge
punishes both stopping and idling too low.

13.6 Homeostasis duration, DERIVED (tank size is the owner's number;
rates are the measured ones above). Hours of engine idle heat per full
tank = tank gallons divided by gal/hr:

- 150 gal: 283 h (about 11.8 days) at 0.53; 129 h (5.4 days) at 1.16.
- 200 gal: 377 h (about 15.7 days) at 0.53; 172 h (7.2 days) at 1.16.
- 300 gal: 566 h (about 23.6 days) at 0.53; 259 h (10.8 days) at 1.16.
- Diesel-fired bunk heater, heat only, 0.04-0.08 gal/hr: 200 gal holds
  2,500-5,000 h, about three to seven months.

Against the passenger-BEV term in section 12.3 (60 kWh held a 72 F cabin
about 15 h at 0 F): the semi's engine-idle heat reservoir is roughly 25
to 100 times longer per tank, and the bunk heater's is far longer still.
The semi's stationary homeostasis at deep cold is fuel-limited, not
heat-limited - waste heat at idle exceeds cabin demand, which is why the
measured cold penalty at low idle is only about 15 percent (13.1).

13.7 Voids. No measured idle fuel rate below 0 F (about -18 C) was found;
at -30 C the rate is void. The owner's tank size, idle rpm strategy, and
bunk-heater fit are owner-known, not assumed. Semi battery and parasitic
drain at deep cold, diesel gelling and DEF freezing rates at sustained
deep cold were not searched this pass. The 15 percent low-idle cold
penalty is measured at 0 F; extrapolating it to -30 C is not supported by
anything read here.

13.8 Applied to the ledger, 2027-01-01: O9 gains the semi idle term -
measured 0.46-0.57 gal/hr low idle across 0-90 F, 1.16 gal/hr fast idle
at 0 F, engine idle heat duration in days per tank, bunk-heater duration
in months. O9 stays open; below 0 F and the two biology skill gaps
(sections 11, 12.6) remain the open terms.

Sources read at source for section 13, 2027-01-01:

- Rutgers/NJDOT:
  https://www.nj.gov/transportation/business/research/reports/FHWA-NJ-2006-014.pdf
- Frey and Kuo, JAWMA 2009:
  https://www.tandfonline.com/doi/full/10.3155/1047-3289.59.7.857
- EPA/TTI extended idle and APU rates:
  https://www.epa.gov/sites/default/files/2017-01/documents/emission-rates-extended-idle-aux-power-units.pdf
- DOE AFDC, long-haul truck idling:
  https://afdc.energy.gov/files/u/publication/hdv_idling_2015
- Argonne ANL/ESD-43:
  https://www.osti.gov/servlets/purl/771201
- Argonne idling worksheet:
  https://www.anl.gov/sites/www/files/2018-02/idling_worksheet.pdf
- PACCAR MX-13 maintenance recommendations:
  https://partsandservice.peterbilt.com/img/pb/guides/MX_Maintenance_Recommendations_Paccar_MX_Engine.pdf
- ORNL summary of OEM idling recommendations:
  https://info.ornl.gov/sites/publications/files/pub61263.pdf

Agent: Perplexity Computer (GLM 5.3, self-report), thread bdf3cfc9-8790-4583-8de1-84ebe16b438a
