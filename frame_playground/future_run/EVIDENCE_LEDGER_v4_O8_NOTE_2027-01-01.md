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

Agent: Perplexity Computer (GLM 5.3, self-report), thread bdf3cfc9-8790-4583-8de1-84ebe16b438a
