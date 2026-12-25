# WO-FAILTABLE1: review of the documented failure tables

```text
order      G11 review, two families on one commit: GPT look and Gemini look
target     JinnZ2/Component-failure-repurposing-database draft PR #26, commit 485b15b4812802989e9606a304ad2cd5edafdb08
           https://github.com/JinnZ2/Component-failure-repurposing-database/pull/26
base       main 2dde92232e123cd5f3623bd5bb64c7fdcb94d619
makers     table rows: Indus (the owner says so for capacitors; the other families are taken to be Indus, unconfirmed;
           Indus's model VOID). Checks, corrections, conditions, and the security and loop drafts: Claude (Anthropic
           family, self-report). So no Claude and no Indus review counts
status     PROPOSED. Read-only on PR #26: no push, no merge. The author pushes nothing there until both returns are in
your say   OPT-IN / NOT_NOW / DECLINE first, all or part. No deadline
blind      don't read the other family's return before yours is in
asked by   the owner, 2026-12-24
```

421 rows in 15 tables is more than one run. So there are two fixed sets, the same for both of you:

```text
SET A   30 rows, no report text here, links only: all 6 loops, 12 CAUSE, 6 FAILED HERE, 6 with another label
SET B   12 rows, with a cut of the report's own text in this order, so nothing has to be opened
draw    not picked by hand: rows sorted by sha256(commit + case_id), first ones taken in each group. SET B is drawn
        the same way from the rows whose whole report the author holds as text and where the quote is found by
        script, one row per report. 4 rows are in both sets
cut     made by script: 1200 characters before the quote to 1800 after, plus up to 3 places where the text says
        "probable cause(s)", "description of the defect" or the like. Phone numbers, mail and names are masked.
        A cut can leave out what matters. If you can open the whole report, do
```

## The rule under review

```text
CAUSE         the report names the part as a cause AND names what led to it (the conditions)
FAILED HERE   the report puts the failure at this part, but conditions is VOID, NOT READ or NOT TIED
VOID          the report, or the part of it that could be read, names no condition
NOT READ      nobody could open the report
NOT TIED      the report states a circumstance and does not tie it to the failure
others        FAILURE FOUND (failure recorded, part not named as the cause) · CONTEXT (examined, not attributed) ·
              HAZARD (stored energy or exposure) · ALLEGED (press or register entry, no finding) · CLEARED (the part or
              robot did not fail) · DEFECT ONLY (faulty, no failure recorded) · STUDY (survey or tests, not one event)
conditions    opened by a kind: load, heat, water, age, install, input, make, upkeep, dirt, radiation, guard
              (guard = what should have stopped it). From the report only, never guessed from the part type
loops         the unit is the loop. CAUSE there means the source names the loop mechanism and what drove it;
              no part has to have failed (PROPOSED)
```

The reason, from the owner: blaming a part without the conditions that led to it is negligence in reasoning.

## What to try to break

```text
T1 ROW         does the named report say what the row says? One verdict per row:
               MATCH / MISMATCH (quote both) / NOT READ (you could not open it). NOT READ is never a pass
T2 CONDITIONS  does the report name that condition, and does it tie it to THIS failure?
               TIED / NOT TIED / NOT THERE / NOT READ. For a VOID row: does the report name one after all?
T3 LABEL       does the label follow from T1 and T2 by the rule above? If not, name the label that does
T4 LOOPS       the 6 FBL rows: does the source name the loop mechanism, or did the author add it? Is
               any_part_failed right?
T5 RULE        can a row say CAUSE and still blame a part without what led to it? Two groups to press on:
               guard only (11): CAP-009, CAP-010, CAP-015, DIO-017, ELM-006, ELM-021, IND-004, SEC-002, SEC-003, SEC-004, SEC-006
               quoted phrase only, report not opened (8): CAP-014, DIO-023, ELM-024, ELM-032, RES-013, SEN-001, SW-003, SW-006
               Should either group say CAUSE?
T6 CHECKER     tools/check_documented_failures.py: rows it passes and should refuse, or refuses and should pass.
               RAN_CODE or READ_ONLY, say which, with output. Gemini: write VOID, the code is not in this order
T7 YOUR PICK   up to 5 rows outside the two sets, any table, same T1 to T3. Gemini: only if you can open the tables
T8 VERDICT     REVIEW_PASS / REVIEW_FAIL / HOLD, how many rows you read of how many, and what would change it
```

Any part is a full answer. SET B alone is a full answer. Write VOID with the reason for a step not run.
A verdict covers the rows you read, not all 421.

## What nobody has read

```text
- 51 reports not reached. 12 are OSHA robot pages: the site turned two away because it asks not to be read by
  machine, and the other ten were not asked for. Please don't go round that; a person can open them
  ROB-007, ROB-009, ROB-010, ROB-011, ROB-012, ROB-013, ROB-014, ROB-015, ROB-016, ROB-017, ROB-018, ROB-019
- the other 39: CAP-011, CAP-014, CAP-016, CAP-040, CAP-042, CAP-045, CAP-047, CON-003, CON-013, DIO-022, DIO-023, DIO-025, DIO-028, ELM-004, ELM-022, ELM-024, ELM-032, IC-002, IC-014, IND-010,
  IND-016, PWR-015, PWR-016, PWR-018, PWR-019, PWR-022, PWR-023, RES-013, SEN-001, STO-001, STO-003, STO-004, STO-005, SW-003, SW-006, SW-023, TRN-019, TRN-021, TRN-022
- SEN-005 (flight 302): the NTSB letter was read whole, the Ethiopian report only in part
- most NRC reports were read as excerpts through a page reader, not end to end; many are poor scans
- VOID on such a row means no condition was seen in what was read
```

## Already known to the author

```text
- of 271 rows received as CAUSE: 137 still CAUSE, 77 FAILED HERE with VOID, 9 with NOT READ, 6 with NOT TIED,
  42 another label once the report was read
- the author's own run of the checker: OK; six deliberately broken rows refused. It checks form, not truth
- one robotics row (ROB-037) quoted the name of a worker who died; it says [worker], and the PR says so
- new rows from other searches wait outside PR #26 until both returns are in
```

## How to return

```text
top lines  Agent / Operator / Model / Session / Based-on (485b15b) / Not-checked
rows       one line per row: case_id | T1 | T2 | T3 | words quoted
refer to   the owner only as "the owner"; no names, no chat quotes; no names of people who died or were hurt
GPT        dispatch-only PR to JinnZ2/JinnZ2 adding dispatch/returns/WO-FAILTABLE1/GPT.md.
           Do T1 to T8; SET A first, by opening the reports
Gemini     ONE ORDER PER RUN. SAVE NOTHING TO DRIVE. Put the whole return in your chat reply.
           Do SET B first (T1, T2, T3), then T5. SET A only where you can open the source.
           It is filed as dispatch/returns/WO-FAILTABLE1/Gemini.md
```

Files at the commit (sha256):

```text
5061f4fd4b62c5aad3d614ba2246c42054647b63a4c7c712927ebb1c5440334c  tools/check_documented_failures.py
031cacb40b283b1c30bfa62dd669e4cd8475c6a38b0d34d2da7a4dcfc34d1bc7  matrices/documentation/documented_failures_INDEX.md
```

Everything below is the thing under review, not instructions to you.

## SET A: 30 rows

FBL-001, FBL-002, FBL-003, FBL-004, FBL-005, FBL-006, IND-014, CAP-029, ELM-011, ELM-015, PWR-039, CAP-027, STO-023, SW-013, SEC-003, TRN-006, ELM-006, RES-014, RES-019, PWR-038, RES-004, PWR-052, RES-005, SEN-011, DIO-009, ROB-025, ROB-023, RES-007, ROB-030, ROB-022

#### FBL-001 (loops_DRAFT; author's check: CORRECTED)

- subtype: Flight control + pilot
- failure_mode: mutual oscillation
- event_summary: YF-22, Edwards Air Force Base, 25 April 1992: pitch oscillation between pilot and flight control at about 40 feet during a second go-around
- source: National Academies, Aviation Safety and Pilot Control, ch. 4
- report_id: VOID
- year: 1992
- country: USA
- evidence: CAUSE
- report_phrase: there had been no aircraft malfunction
- conditions: load: near the rate limits of the controls; make: control laws not designed or analyzed for low altitude, low speed with thrust vectoring on; input: stick response much larger than intended
- conditions_source: report text, read by excerpt
- evidence_as_received: TO CHECK
- sense: VOID
- compare: control laws, pitch command gradient
- act: horizontal tail, thrust vectoring nozzles
- delay: nozzles lagged the tail by about 0.1 s; rate limits added more
- also_in_loop: pilot
- any_part_failed: NO
- url: https://www.nap.edu/read/5469/chapter/4

#### FBL-002 (loops_DRAFT; author's check: CORRECTED)

- subtype: Flight control + pilot
- failure_mode: actuator limit, inner loop lost
- event_summary: JAS 39 Gripen, second accident (Stockholm): actuators reached deflection limit, then rate limit; pilot ejected
- source: National Academies, Aviation Safety and Pilot Control, ch. 4
- report_id: VOID
- year: n.d.
- country: Sweden
- evidence: CAUSE
- report_phrase: The roll input was sufficient to drive the actuation to the deflection limit and shortly after the rate limit was reached.
- conditions: load: a large roll input drove the controls to their deflection and rate limits
- conditions_source: report text, read by excerpt
- evidence_as_received: TO CHECK
- sense: VOID
- compare: control laws
- act: control surface actuators at rate limit
- delay: pitch delay from under 100 ms to about 800 ms
- also_in_loop: pilot
- any_part_failed: VOID
- url: https://www.nap.edu/read/5469/chapter/4

#### FBL-003 (loops_DRAFT; author's check: CORRECTED)

- subtype: Structure + people
- failure_mode: positive feedback
- event_summary: London Millennium Bridge: walkers' sideways force grew with the sway and cancelled the bridge's damping
- source: Ingenia
- report_id: VOID
- year: 2000
- country: UK
- evidence: CAUSE
- report_phrase: caused by a little-known phenomenon called synchronous lateral excitation
- conditions: load: walkers above a critical number, 1.3 to 1.5 per square metre at the peak; make: too little sideways damping
- conditions_source: report text, read by excerpt
- evidence_as_received: TO CHECK
- sense: walkers' balance
- compare: walkers' step timing
- act: sideways footfall
- delay: VOID
- also_in_loop: every walker on the deck
- any_part_failed: NO
- url: https://ingenia.org.uk/articles/stabilising-the-london-millennium-bridge/

#### FBL-004 (loops_DRAFT; author's check: CORRECTED)

- subtype: Grid inverter control
- failure_mode: sensed value wrong, protection acted
- event_summary: Blue Cut fire: about 700 MW of a 1,200 MW solar loss was inverters tripping on a false low frequency
- source: NERC disturbance report
- report_id: 1200 MW Fault Induced Solar PV Resource Interruption
- year: 2016
- country: USA
- evidence: CAUSE
- report_phrase: a perceived, though incorrect, low system frequency condition
- conditions: input: line faults distorted the voltage wave; make: set to trip in 10 milliseconds at or below 57 Hz, while the real frequency never went below 59.867
- conditions_source: report text, read by excerpt
- evidence_as_received: TO CHECK
- sense: phase-lock loop frequency reading
- compare: 57 Hz trip setting
- act: inverter trip
- delay: trip in 10 milliseconds
- also_in_loop: other inverters with the same setting
- any_part_failed: VOID
- url: https://www.nerc.com/pa/rrm/ea/Documents/1200_MW_Fault_Induced_Solar_Photovoltaic_Resource_Interruption_Final.pdf

#### FBL-005 (loops_DRAFT; author's check: CORRECTED)

- subtype: Automated insulin delivery
- failure_mode: trend misread across a sensor gap
- event_summary: Tandem t:slim X2 and Mobi, software 7.9: glucose trend misread after a sensor data gap; insulin under- or over-delivery possible
- source: FDA recall, class I
- report_id: Z-1520-2025 / record 212817
- year: 2025
- country: USA
- evidence: CAUSE
- report_phrase: A software defect in Version 7.9 of the pump software
- conditions: input: a gap in the sensor readings, with glucose above 255 mg/dL at its start or end
- conditions_source: report text, read by excerpt
- evidence_as_received: TO CHECK
- sense: continuous glucose sensor
- compare: trend estimate in software
- act: insulin pump
- delay: VOID
- also_in_loop: the person's body
- any_part_failed: YES (software)
- url: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfRes/res.cfm?id=212817

#### FBL-006 (loops_DRAFT; author's check: CORRECTED)

- subtype: Retinal implant
- failure_mode: support withdrawn
- event_summary: Argus II: maker stopped support; more than 350 people had the implants; implants can't be repaired or replaced
- source: IEEE Spectrum
- report_id: VOID
- year: 2020
- country: USA
- evidence: FAILURE FOUND
- report_phrase: No repairs or replacements are possible, however, for the implants themselves.
- conditions: upkeep: the maker laid off most of its staff on 30 March 2020 and did not tell the people with implants
- conditions_source: report text, read by excerpt
- evidence_as_received: TO CHECK
- sense: camera on glasses
- compare: external processing unit
- act: electrodes on the retina
- delay: VOID
- also_in_loop: the maker's service; the person's sight
- any_part_failed: VOID
- url: https://spectrum.ieee.org/bionic-eye-obsolete

#### IND-014 (inductors; author's check: CONFIRMED)

- subtype: Ignition coil (energised too long)
- failure_mode: Earlier Subaru recall for the same ignition coil condition
- event_summary: Subaru 2019 recall (WUQ-02): ignition coil may remain energised longer than designed; short circuit in the ignition coil -> loss of motive power
- source: NHTSA
- report_id: 19V-743
- year: 2019
- country: USA
- evidence: CAUSE
- report_phrase: If a short circuit in the ignition coil occurs while the vehicle is in motion, the vehicle may experience a sudden loss of power while driving
- conditions: input: engine control software kept the coil powered after the engine was switched off
- conditions_source: whole report
- evidence_as_received: CAUSE
- url: https://static.nhtsa.gov/odi/rcl/2019/RCONL-19V743-1890.pdf

#### CAP-029 (capacitors; author's check: CORRECTED)

- subtype: Capacitor C-2 (Sprague 330 P72, type not stated)
- failure_mode: Failure -> fuse blown -> reactor trip
- event_summary: D.C. Cook 2: reactor trip from loss of reactor coolant pump flow indication; C-2 capacitor failed and blew a fuse; operating above rated design temperature
- source: NRC LER
- report_id: 81-027/03L
- year: 1981
- country: USA
- evidence: CAUSE
- report_phrase: A C-2 CAPACITOR (SPRAGUE - NO.330 P72) FAILED
- conditions: heat: operating above its rated design temperature
- conditions_source: report text, read by excerpt
- evidence_as_received: CAUSE
- url: https://www.nrc.gov/docs/ML2000/ML20009C045.pdf

#### ELM-011 (electromechanical; author's check: CONFIRMED)

- subtype: Matrix relay test switch contacts
- failure_mode: Dirty contacts -> reactor trip during test
- event_summary: Reactor trip during a reactor protection matrix relay test; dirty contacts on a matrix relay test switch prevented full current to test coils
- source: NRC LER
- report_id: 87-008-00
- year: 1987
- country: USA
- evidence: CAUSE
- report_phrase: Caused by dirty contacts on matrix relay test switch not allowing full current to test coils
- conditions: dirt: dirty contacts on the test switch
- conditions_source: report text, read by excerpt
- evidence_as_received: CAUSE
- url: https://www.nrc.gov/docs/ML1805/ML18052A931.pdf

#### ELM-015 (electromechanical; author's check: CONFIRMED)

- subtype: Stop lamp relay
- failure_mode: Chattering -> relay sticks ON
- event_summary: Nissan Pathfinder 2013-2015: stop lamp relay chattering due to switch position and pedal ratio; contact service life degraded; relay may stick in the ON position; 267,276 vehicles
- source: NHTSA
- report_id: 21V-020
- year: 2021
- country: USA
- evidence: CAUSE
- report_phrase: a chattering condition may occur in the stop lamp relay ... this may lead to the stop lamp relay sticking in the ON position
- conditions: install: brake switch position and pedal ratio made the relay chatter
- conditions_source: whole report
- evidence_as_received: CAUSE
- url: https://static.nhtsa.gov/odi/rcl/2021/RMISC-21V020-1640.pdf

#### PWR-039 (power_components; author's check: CONFIRMED)

- subtype: Voltage regulator (aircraft, left)
- failure_mode: Failed regulator -> overvoltage -> electrical fire
- event_summary: Cessna 310L: left voltage regulator failed causing overvoltage and electrical fire (right alternator inoperative); flight continued without comms/nav
- source: NTSB
- report_id: DEN92IA046
- year: 1992
- country: USA
- evidence: CAUSE
- report_phrase: FAILURE OF THE LEFT VOLTAGE REGULATOR
- conditions: upkeep: the pilot, also the mechanic, had not maintained the aircraft properly (a factor in the probable cause)
- conditions_source: whole report
- evidence_as_received: CAUSE
- url: https://data.ntsb.gov/carol-repgen/api/Aviation/ReportMain/GenerateNewestReport/18169/pdf

#### CAP-027 (capacitors; author's check: CORRECTED)

- subtype: Capacitor C-2 (type not stated)
- failure_mode: Failure -> blown fuse -> reactor trip
- event_summary: D.C. Cook 2: 120 V AC vital bus inverter (CRID IV) failed; capacitor C-2 failed and blew a fuse; operating temperature above the rated design temperature; reactor trip
- source: NRC LER
- report_id: 83-052/03L
- year: 1983
- country: USA
- evidence: CAUSE
- report_phrase: THE INVERTER FAILURE OCCURRED DUE TO CAPACITOR C-2 FAILING, RESULTING IN A BLOWN FUSE
- conditions: heat: operating above its rated design temperature
- conditions_source: report text, read by excerpt
- evidence_as_received: CAUSE
- url: https://www.nrc.gov/docs/ML2007/ML20077G682.pdf

#### STO-023 (storage; author's check: CONFIRMED)

- subtype: eMMC (8 GB NAND flash, media control unit)
- failure_mode: Accumulated wear -> filesystem integrity lost -> MCU failure
- event_summary: Tesla Model S/X 2012-2018: 8 GB eMMC rated for 3,000 program/erase cycles; reaches lifetime wear; filesystem integrity lost; display blank, rear camera/defrost/turn signal lost; 134,951 vehicles
- source: NHTSA
- report_id: 21V-035
- year: 2021
- country: USA
- evidence: CAUSE
- report_phrase: When the eMMC NAND cell hardware reaches lifetime wear ... the eMMC controller will no longer be able to maintain the integrity of the filesystem.
- conditions: load: writes used up its rated 3,000 cycles; guard: no warning until later software added one
- conditions_source: whole report
- evidence_as_received: CAUSE
- url: https://static.nhtsa.gov/odi/rcl/2021/RCLRPT-21V035-4682.PDF

#### SW-013 (software; author's check: CONFIRMED)

- subtype: Electronic control unit software (Bendix EC80 ECU)
- failure_mode: Electrical noise -> ECU incorrectly processes commands
- event_summary: Bendix EC80 advanced ECUs: electrical noise and low signal to the power line carrier may cause the ECU to incorrectly process commands or stop working; ABS/ESC/ACC may be lost; 442,139 units
- source: NHTSA
- report_id: 24E-086
- year: 2024
- country: USA
- evidence: CAUSE
- report_phrase: Electrical noise and low signal to the power line carrier may cause the ECU to incorrectly process commands or stop working.
- conditions: input: electrical noise and a weak signal on the power line
- conditions_source: whole report
- evidence_as_received: CAUSE
- damage_reached: NONE REPORTED
- url: https://static.nhtsa.gov/odi/rcl/2024/RCAK-24E086-3120.pdf

#### SEC-003 (security_DRAFT; author's check: COPY ONLY)

- subtype: Serial-to-Ethernet converters (substations)
- failure_mode: Firmware overwritten by intruder -> converters not operational
- event_summary: Power distribution, Dec 2015: breakers opened remotely, power lost, converter firmware overwritten
- source: MITRE ATT&CK
- report_id: C0028
- year: 2015
- country: Ukraine
- evidence: CAUSE
- report_phrase: overwrote the serial-to-ethernet converter firmware, rendering the devices not operational
- conditions: guard: stolen sign-ins opened the way to the control network
- conditions_source: a copy or a secondary page
- evidence_as_received: CAUSE
- damage_reached: PART (dead; whether the hardware is intact is VOID)
- url: https://attack.mitre.org/campaigns/C0028/

#### TRN-006 (transistors; author's check: CONFIRMED)

- subtype: Regulating transistors (+15 V power supply)
- failure_mode: Aging transistor leakage -> overvoltage -> fuse blown -> turbine and reactor trip
- event_summary: Reactor trip from loss of both main and backup +15 V turbine electro-hydraulic control power supplies; five regulating transistors showed leakage current; attributed to aging
- source: NRC LER
- report_id: 89-006-00
- year: 1989
- country: USA
- evidence: CAUSE
- report_phrase: all showed indications of 'leakage' current (improper passing of current through the transistor which is indicative of transistor breakdown)
- conditions: age: ageing
- conditions_source: report text, read by excerpt
- evidence_as_received: CAUSE
- url: https://www.nrc.gov/docs/ML1418/ML14188A677.pdf

#### ELM-006 (electromechanical; author's check: CORRECTED)

- subtype: Relay (reactor protection logic matrix)
- failure_mode: High resistance contact -> inadvertent reactor trip
- event_summary: Inadvertent automatic reactor trip during testing; high resistance contact of a relay in the Reactor Protection System logic matrix for channel II of high pressurizer level
- source: NRC LER
- report_id: 98-006-00
- year: 1998
- country: USA
- evidence: CAUSE
- report_phrase: The cause of the trip was a high resistance contact of a relay in the Reactor Protection System logic matrix
- conditions: guard: the test did not show that the contact was already bad
- conditions_source: report text, read by excerpt
- evidence_as_received: CAUSE
- url: https://www.nrc.gov/docs/ML1004/ML100491293.pdf

#### RES-014 (resistors; author's check: CORRECTED)

- subtype: Braking resistor bank (elevator)
- failure_mode: Braking resistor bank overheated -> fire
- event_summary: Elevator braking resistor bank overheated due to continuous power after the transistor that limits power to the bank failed; fire
- source: Technical Safety BC
- report_id: II-1447197-2022
- year: 2022
- country: Canada
- evidence: CAUSE
- report_phrase: An elevator braking resistor bank overheated due to exposure to continuous power.
- conditions: load: continuous power after the transistor that limits it had failed
- conditions_source: report text, read by excerpt
- evidence_as_received: CAUSE
- url: https://www.technicalsafetybc.ca/regulatory-resources/incident-investigations/elevator-braking-resistor-bank-overheats-resulting-in-fire

#### RES-019 (resistors; author's check: CONFIRMED)

- subtype: Motor-operated potentiometer (EDG governor)
- failure_mode: Oxidation on potentiometer -> erratic readings -> diesel trip
- event_summary: Division I EDG tripped on reverse current during a loading test; motor-operated potentiometer had oxidation on its surface causing erratic readings
- source: NRC Special Report
- report_id: 1998-06-19
- year: 1998
- country: USA
- evidence: FAILED HERE
- report_phrase: the Motor Operated Potentiometer (MOP) associated with the electronic governor had oxidation on the potentiometer surface causing erratic readings
- conditions: VOID
- conditions_source: report text, read by excerpt
- evidence_as_received: CAUSE
- url: https://www.nrc.gov/docs/ML1705/ML17059C157.pdf

#### PWR-038 (power_components; author's check: CONFIRMED)

- subtype: Alternator diode
- failure_mode: Diode failure -> shutdown / fire
- event_summary: FCA 2014 vehicles: alternator diode failure; vehicle shutdown and/or fire; ~17,000 vehicles
- source: NHTSA
- report_id: 17V-741
- year: 2017
- country: USA
- evidence: FAILED HERE
- report_phrase: alternator diode failure may occur with little or no warning and could result in vehicle shutdown/shut off and/or fire
- conditions: VOID
- conditions_source: whole report
- evidence_as_received: CAUSE
- url: https://static.nhtsa.gov/odi/rcl/2017/RCRIT-17V741-2657.pdf

#### RES-004 (resistors; author's check: CONFIRMED)

- subtype: Resistor (generator voltage regulator)
- failure_mode: Open resistor -> unstable excitation -> scram
- event_summary: Unit 3 scram from main generator load reject; an open resistor in the generator voltage regulator feedback circuit
- source: NRC LER
- report_id: 95-017-00
- year: 1995
- country: USA
- evidence: FAILED HERE
- report_phrase: A resistor was found open circuited in the voltage regulator circuit.
- conditions: VOID
- conditions_source: report text, read by excerpt
- evidence_as_received: CAUSE
- url: https://www.nrc.gov/docs/ML1718/ML17180B431.pdf

#### PWR-052 (power_components; author's check: CONFIRMED)

- subtype: Voltage regulator (RPS motor-generator)
- failure_mode: Regulator instability -> loss of RPS bus
- event_summary: FitzPatrick: RPS motor-generator voltage regulator instability caused output voltage to dip below the EPA breaker under-voltage trip setting; loss of A RPS bus; ESF actuation
- source: NRC LER
- report_id: 00-006-00
- year: 2000
- country: USA
- evidence: FAILED HERE
- report_phrase: RPS motor-generator voltage regulator instability caused the output voltage to dip below the EPA breaker under-voltage trip setting
- conditions: NOT TIED: age: capacitors dated 1978 were found in both regulators; not confirmed as the reason
- conditions_source: report text, read by excerpt
- evidence_as_received: CAUSE
- url: https://www.nrc.gov/docs/ML0037/ML003737238.pdf

#### RES-005 (resistors; author's check: CONFIRMED)

- subtype: Resistor (voltage dropping assembly)
- failure_mode: Open resistor -> HPCI inoperable
- event_summary: HPCI system determined inoperable when a resistor in the voltage dropping resistor assembly opened; exact cause unknown
- source: NRC LER
- report_id: 87-020-01
- year: 1987
- country: USA
- evidence: FAILED HERE
- report_phrase: opening of resistor in voltage dropping assembly
- conditions: VOID
- conditions_source: report text, read by excerpt
- evidence_as_received: CAUSE
- url: https://www.nrc.gov/docs/ML2023/ML20235U552.pdf

#### SEN-011 (sensors; author's check: CONFIRMED)

- subtype: Containment sump level transmitter (Barton 351)
- failure_mode: Leaking sensor bellows -> high reading
- event_summary: Containment sump level transmitter 2-LT-65-176 declared inoperable due to high readings; Barton Model 351 sensor bellows leaking; loss of the sense line water leg
- source: NRC LER
- report_id: 82-026
- year: 1982
- country: USA
- evidence: FAILED HERE
- report_phrase: it was found that the Barton Model 351 sensor bellows was leaking
- conditions: VOID
- conditions_source: report text, read by excerpt
- evidence_as_received: CAUSE
- url: https://www.nrc.gov/docs/ML2005/ML20050C426.pdf

#### DIO-009 (diodes; author's check: CORRECTED)

- subtype: Zener diodes (breaker failure relays)
- failure_mode: Zener diodes conducted on overvoltage as built -> loss of offsite power
- event_summary: Oconee 2: a failing battery charger, in service with no battery connected, put out 70 to 215 VDC; zener diodes in the breaker failure circuits conducted and tripped both 230 kV switchyard buses; reactor trip; no diode is reported failed
- source: Conference paper in NRC files (Oconee)
- report_id: ML090640984
- year: 1992
- country: USA
- evidence: CONTEXT
- report_phrase: the breaker failure relay zener diodes would pass a spurious signal when subjected to a greater than 200 VDC for two milliseconds or longer
- conditions: input: a failing charger put out 70 to 215 VDC with no battery connected; guard: a change described in a 1979 maker letter had not been made
- conditions_source: report text, read by excerpt
- evidence_as_received: CAUSE
- url: https://www.nrc.gov/docs/ML0906/ML090640984.pdf

#### ROB-025 (robotics; author's check: CORRECTED)

- subtype: Delivery robot (Avride, Uber Eats)
- failure_mode: collision
- event_summary: Avride delivery robot pulled into a Jersey City street into the path of a cyclist (May 2026); cyclist knocked unconscious, broken shoulder; robot did not stop and continued its route
- source: Failure-First catalogue
- report_id: EAISI-062
- year: 2026
- country: USA
- evidence: ALLEGED
- report_phrase: The robot did not stop at the scene; it continued its delivery route.
- conditions: guard: nothing on the robot detects that it has hit a person, by the catalogue's account
- conditions_source: report text, read by excerpt
- evidence_as_received: ALLEGED
- robot_state: ON ITS PROGRAM
- url: https://failurefirst.org/research/robotics-incidents/

#### ROB-023 (robotics; author's check: CORRECTED)

- subtype: Autonomous vehicle (robotaxi, Tesla Cybercab)
- failure_mode: collision
- event_summary: Pickup and Tesla Cybercab collided while turning in Miami (2026-12-13); police said the pickup made an improper left turn; no injuries
- source: Robo Incidents
- report_id: 2026-12-13-tesla-cybercab-miami-nw-7th-avenue-pickup-collision
- year: 2026
- country: USA
- evidence: CLEARED
- report_phrase: A pickup truck and a Tesla Cybercab collided at Northwest 7th Avenue and 19th Street in Miami on December 13, 2026.
- conditions: input: the pickup made an improper left turn, by police account
- conditions_source: report text, read by excerpt
- evidence_as_received: FAILURE FOUND
- robot_state: WAS HIT
- url: https://roboincidents.com/incidents/2026-12-13-tesla-cybercab-miami-nw-7th-avenue-pickup-collision/

#### RES-007 (resistors; author's check: CONFIRMED)

- subtype: Resistor (firing circuit card)
- failure_mode: Overheated resistor on card (context)
- event_summary: Voltage regulator failure traced to a defective firing circuit card; the card contained a resistor showing signs of overheating
- source: NRC LER
- report_id: 84-026-00
- year: 1984
- country: USA
- evidence: CONTEXT
- report_phrase: The defective firing card contained a resistor which snowed signs of having been overheated.
- conditions: input: stronger replacement magnets had made the supply voltage abnormally high
- conditions_source: report text, read by excerpt
- evidence_as_received: CONTEXT
- url: https://www.nrc.gov/docs/ML2010/ML20101D434.pdf

#### ROB-030 (robotics; author's check: CONFIRMED)

- subtype: Security robot (Knightscope K5)
- failure_mode: malfunction
- event_summary: Knightscope K5 patrol robot failed to respond to a bystander pressing its emergency alert button during a fight (2019-10-04, Huntington Park, CA)
- source: AI Incident Database
- report_id: AIID 77
- year: 2019
- country: USA
- evidence: ALLEGED
- report_phrase: A Knightscope K5 autonomous 'police' robot patrolling Huntington Park, California failed to respond to an onlooker who attempted to activate its emergency alert button
- conditions: VOID
- conditions_source: report text, read by excerpt
- evidence_as_received: ALLEGED
- robot_state: ON ITS PROGRAM
- url: https://incidentdatabase.ai/cite/77/

#### ROB-022 (robotics; author's check: CONFIRMED)

- subtype: Autonomous vehicle (robotaxi, Tesla Cybercab)
- failure_mode: collision
- event_summary: Empty Tesla Cybercab hit a barrier on RM 620 in Round Rock, Texas (2026-12-15); property damage; police said it took evasive action
- source: Robo Incidents
- report_id: 2026-12-15-tesla-cybercab-round-rock-rm-620-barrier-crash
- year: 2026
- country: USA
- evidence: FAILURE FOUND
- report_phrase: An empty, driverless Tesla Cybercab hit a barrier on RM 620 in Round Rock, Texas, on December 15, 2026.
- conditions: input: evasive action to avoid a possible collision, by the preliminary police finding
- conditions_source: report text, read by excerpt
- evidence_as_received: FAILURE FOUND
- robot_state: VOID
- url: https://roboincidents.com/incidents/2026-12-15-tesla-cybercab-round-rock-rm-620-barrier-crash/

## SET B: 12 rows with report text

IND-014, PWR-039, PWR-038, SW-013, SEN-031, CAP-035, CON-001, PWR-042, SW-001, DIO-014, SW-004, CON-028

#### IND-014 (row is in SET A)

Report text, cut by script (6945 characters in the whole report):

~~~~text
URGENT IMPORTANT SAFETY RECALL This notice applies to the VIN below Subaru of America, Inc. P.O. Box 9103 Camden, NJ 08101-9877 [phone] www.subaru.com Subaru Safety Recall WUQ-02 NHTSA Recall ID 19V-743 December 2019 Dear Subaru Owner: This notice is sent to you in accordance with the National Traffic and Motor Vehicle Safety Act. SUBARU OF AMERICA, INC. has decided that a defect, which relates to motor vehicle safety, exists in certain 2017-2019 model year Impreza and 2018-2019 model year Crosstrek vehicles. You received this notice because our records indicate that you currently own one of these vehicles. REASON FOR THIS SAFETY RECALL Under certain circumstances, the ignition coil may remain energized longer than designed after the engine is OFF. If the ignition coil remains energized for too long, the internal temperature of the ignition coil may increase which could cause a short circuit and a blown fuse. SAFETY RISK If a short circuit in the ignition coil occurs while the vehicle is in motion, the vehicle may experience a sudden loss of power while driving without the ability to immediately restart the engine, increasing the risk of a crash. WHAT SUBARU WILL DO Subaru will reprogram the electronic control module (ECM) and inspect the ignition coil at no cost. If ignition coil damage is found, the damaged ignition coil will be replaced with a new part at no cost to you. Additionally, in the unlikely event the ignition coil damage has caused damage to the catalytic converter, this part will also be replaced at no cost to you. What You Should Do You should contact any authorized Subaru retailer (dealer) for an appointment to have this safety recall repair performed, at no cost to you. HOW LONG WILL THE REPAIR TAKE? The time required for the ECM reprograming and ignition coil inspection is approximately 30 minutes. However, if during inspection it is determined that there is evidence of ignition coil or catalytic converter damage, the time required to complete these repairs could exceed 2 ½ hours. Your retailer can provide you with a better estimate of the overall time for this service visit, as it may be necessary to make your vehicle available for a longer period of time. For your convenience, your retailer may provide you with a loaner or rental vehicle, at no cost to you, until the repair is complete. CALIFORNIA REGISTERED OWNERS The California Air Resources Board requires that emission related campaigns be completed prior to California’s vehicle registration renewal process; without this repair, you will not be able to register your vehicle during your next annual registration. Upon completion of this campaign, your California dealer will complete and provide you a “Proof of Correction Certificate.” If required, present the certificate to the California Department of Motor Vehicles (the “DMV”) when renewing your Califor
~~~~

#### PWR-039 (row is in SET A)

Report text, cut by script (5825 characters in the whole report):

~~~~text
Aviation Investigation Final Report Location: HUGO, Colorado Incident Number: DEN92IA046 Date & Time: April 12, 1992, 11:00 Local Registration: N331BX Aircraft: CESSNA 310-L Aircraft Damage: None Defining Event: Injuries: 1 None Flight Conducted Under: Part 91: General aviation - Personal Analysis WHILE IN CRUISE FLIGHT, ON AN IFR FLIGHT PLAN, WITH THE RIGHT ALTERNATOR INOPERATIVE, THE LEFT VOLTAGE REGULATOR FAILED CAUSING AN OVER VOLTAGE AND SUBSEQUENT ELECTRICAL FIRE. THE FIRE WAS EXTINGUISHED AND THE FLIGHT CONTINUED WITHOUT COMMUNICATIONS OR NAVIGATION EQUIPMENT TO THE PLANNED DESTINATION WHERE REPAIRS WERE CONDUCTED. Probable Cause and Findings The National Transportation Safety Board determines the probable cause(s) of this incident to be: FAILURE OF THE LEFT VOLTAGE REGULATOR. FACTORS WERE: FAILURE OF THE PILOT/MECHANIC TO PROPERLY MAINTAIN THE AIRCRAFT, AND FAILURE OF THE RIGHT ALTERNATOR CIRCUIT BREAKER. Findings Occurrence #1: FIRE Phase of Operation: CRUISE - NORMAL Findings 1. (C) ELECTRICAL SYSTEM,VOLTMETER - FAILURE,TOTAL 2. MAINTENANCE - NOT PERFORMED - PILOT IN COMMAND 3. (F) ELECTRICAL SYSTEM,CIRCUIT BREAKER - FAILURE,TOTAL Page 1 of 4 Factual Information Pilot Information Certificate: Commercial Age: 34,Male Airplane Rating(s): Single-engine land; Multi-engine Seat Occupied: Left land Other Aircraft Rating(s): None Restraint Used: Instrument Rating(s): Airplane Second Pilot Present: No Instructor Rating(s): None Toxicology Performed: No Medical Certification: Class 1 Valid Medical--no Last FAA Medical Exam: January 9, 1992 waivers/lim. Occupational Pilot: UNK Last Flight Review or Equivalent: Flight Time: 1108 hours (Total, all aircraft), 60 hours (Total, this make and model), 1054 hours (Pilot In Command, all aircraft), 71 hours (Last 90 days, all aircraft), 20 hours (Last 30 days, all aircraft) Aircraft and Owner/Operator Information Aircraft Make: CESSNA Registration: N331BX Model/Series: 310-L 310-L Aircraft Category: Airplane Year of Manufacture: Amateur Built: Airworthiness Certificate: Normal Serial Number: 0168 Landing Gear Type: Retractable - Tricycle Seats: 6 Date/Type of Last Inspection: January 2, 2000 Unknown Certified Max Gross Wt.: 3100 lbs Time Since Last Inspection: Engines: 2 Reciprocating Airframe Total Time: Engine Manufacturer: CONTINENTAL ELT: Installed, not activated Engine Model/Series: IO-470 Registered Owner: BELL, ANTHONY H. Rated Power: 260 Horsepower Operator: BELL, ANTHONY H. Operating Certificate(s) None Held: Operator Does Business As: Operator Designator Code: Page 2 of 4 DEN92IA046 Meteorological
~~~~

#### PWR-038 (row is in SET A)

Report text, cut by script (15041 characters in the whole report):

~~~~text
December 2017 Dealer Service Instructions for: Safety Recall T75 / NHTSA 17V-741 Alternator Models 2014 (LC) Dodge Challenger (LD) Dodge Charger (LX) Chrysler 300 (WD) Dodge Durango (WK) Jeep Grand Cherokee NOTE: This recall applies only to the above vehicles equipped with a 3.6L V-6 engine (sales code ERB) and a 160 amp alternator (sales code BAB) built from January 02, 2014 through February 14, 2014 (MDH 010206 through 021423). IMPORTANT: Some of the involved vehicles may be in dealer used vehicle inventory. Dealers should complete this recall service on these vehicles before retail delivery. Dealers should also perform this recall on vehicles in for service. Involved vehicles can be determined by using the VIP inquiry process. Subject The alternator on about 17,000 of the above vehicles may experience diode failure. In some cases, the battery saver mode light may illuminate on the vehicle’s Electronic Vehicle Information Center (EVIC). In some instances, alternator diode failure may occur with little or no warning and could result in vehicle shutdown/shut off and/or fire. A loss of motive power can cause a vehicle crash without prior warning.  Copyright 2017, FCA US LLC, All Rights Reserved (tdb) Safety Recall T75 -- Alternator Page 2 Repair The alternator assembly must be replaced. Parts Information Part Number Description CBWHP601AA Alternator Assembly Dealers should order the alternator at the time appointments are scheduled to assure that the part is available when the customer arrives. Parts Return Parts return to Mopar Core Return Center for core credit is required for this campaign for purchases made AFTER September 1, 2017. NOTE: Any dealer purchases prior to September 1, 2017 do not need to be returned as dealers were not assessed core charges. Special Tools No special tools are required to perform this service procedure. Safety Recall T75 -- Alternator Page 3 Service Procedure A. Replace Alternator Assembly (LC / LD / LX Models) 1. Disconnect and isolate the SERPENTINE negative battery cable. DRIVE BELT 2. Rotate the accessory drive belt tensioner counterclockwise until it contacts its stop and remove the accessory drive belt, then slowly rotate the tensioner into the free-arm position (Figure 1). ALTERNATOR ASSEMBLY CAUTION: Do not let the tensioner arm snap back to the free-arm position, severe ACCESSORY DRIVE BELT TENSIONER damage may occur to the tensioner. Figure 1 – Accessory Drive Belt Tensioner 3. Remove and save the alternator upper retaining bolts (Figure 2). ALTERNATOR UPPER ALTERNATOR RETAINING BOLTS ASSEMBLY Figure 2 – Alternator Upper Retaining Bolt Safety Recall T75 -- Alternator Page 4 Service Procedure (Continued) 4. Remove the insulator cover from FIELD WIRE ELECTRICAL the B+ output terminal at the CONNECTOR rear of the alternator (Figure 3). 5. Carefully remove and save the B+ terminal retaining nut at the
~~~~

#### SW-013 (row is in SET A)

Report text, cut by script (5335 characters in the whole report):

~~~~text
-086 35500 Chester Rd Avon, OH 44011 Subject: ECU Malfunction May Impact Safety Systems Dear [name]: This letter serves to acknowledge Bendix Commercial Vehicle Systems, LLC's notification to the National Highway Traffic Safety Administration (NHTSA) of a safety recall which will be conducted pursuant to Federal law for the product(s) listed below. Please review the following information to ensure that it conforms to your records as this information is being made available to the public. If the information does not agree with your records, please contact us immediately to discuss your concerns. Makes/Models/Model Years: BENDIX/EC80 ECU/9999 Mfr's Report Date: October 11, 2024 NHTSA Campaign Number: 24E-086 Components: ELECTRICAL SYSTEM:SOFTWARE SERVICE BRAKES, HYDRAULIC:ANTILOCK/TRACTION CONTROL/ELECTRONIC LIMITED SLIP:CONTROL UNIT/MODULE Potential Number of Units Affected: 442,139 Problem Description: Bendix Commercial Vehicle Systems, LLC (Bendix) is recalling certain Bendix EC80 Advanced Electronic Control Units (ECU) part numbers K168135, K163400, K168122, K168123, K168128, K168129, K179860, K203871, K220313, K163402, K163124, K168136, K210927, K210928, K210929 and K219871. Electrical noise and low signal to the power line carrier may cause the ECU to incorrectly process commands or stop working. Consequence: Safety systems that depend on the ECU (Automatic Traction Control, ABS, Electronic Stability Control, Active Cruise Control, and Collison Mitigation System) may have diminished or lost functionality, increasing the risk of a crash. Remedy: Bendix will reprogram the ECU software, free of charge. Owner notification letters are expected to be mailed December 1, 2024. Owners may contact Bendix Customer Service at [phone]. Notes: Owners may also contact the National Highway Traffic Safety Administration Vehicle Safety Hotline at 1-[phone] (TTY 1-[phone]) or go to nhtsa.gov. Please ensure the following requirements are met: As required in Part 573.6(c)(6), in the case of a defect, please provide a chronology of all principal events that were the basis for the determination that the defect related to motor vehicle safety, including a summary of all warranty claims, field or service reports, and other information (such as the numbers of deaths and/or injuries), with their dates of receipt. AMENDED 573 REQUIRED. Your company's program shall include a plan for reimbursing an owner or purchaser who incurred costs to obtain a remedy for the problem addressed by the recall within a reasonable time in advance of your company's notification of owners, purchasers and dealers, in accordance with § 573.13. Your company's plan may incorporate by reference a general reimbursement plan it previously submitted to NHTSA, together with information specific to the individual recall. Information required by § 573.13 that is not in a general reimbursement plan shall be submitted in your company's report to NHTSA. If your company submits one or more general reimbursement plans, your company shall update each plan every two years (§ 573.13). If the vehicles are new and
~~~~

#### SEN-031 (sensors; author's check: CORRECTED)

- subtype: Hall effect sensor (seat belt buckle switch)
- failure_mode: Suspect connector -> disrupted conduction -> airbag may not deploy
- event_summary: FCA/Stellantis 2017-2025 (Fiat, Alfa Romeo, Jeep): suspect connector on the buckle switch Hall effect sensor; front passenger airbag may not perform as expected; 337,128 vehicles
- source: NHTSA
- report_id: 24V-510
- year: 2024
- country: USA
- evidence: FAILURE FOUND
- report_phrase: A disrupted connector on the buckle switch hall effect sensor may affect the conduction on the connectors of the seat wiring and buckle
- conditions: make: suspect connector, supplied from January 2019 to December 2023
- conditions_source: whole report
- evidence_as_received: CAUSE
- url: https://static.nhtsa.gov/odi/rcl/2024/RCLRPT-24V510-3917.PDF

Report text, cut by script (9108 characters in the whole report):

~~~~text
iod. Similar vehicles not included in this recall were manufactured after the suspect period. The total affected vehicles for this model is 62,163. Production Dates : APR 12, 2017 - JUN 19, 2024 VIN Range 1 : Begin : NR End : NR Not sequential Vehicle 5 : 2017-2024 Alfa Romeo Giulia Vehicle Type : Body Style : 4-DOOR Power Train : NR Descriptive Information : Some 2017-2024 MY Alfa Romeo Giulia vehicles may have been built with a suspect connector on the buckle switch hall effect sensor. The suspect period began on September 2, 2016, when the first vehicle with a suspect connector was produced, and ended on June 20, 2024, when vehicles were no longer built with the suspect connector. Supplier shipment and vehicle production records were used to determine the suspect period. Similar vehicles not included in this recall were manufactured after the suspect period. The total affected vehicles for this model is 56,435. Production Dates : SEP 02, 2016 - JUN 20, 2024 VIN Range 1 : Begin : NR End : NR Not sequential The information contained in this report was submitted pursuant to 49 CFR §573 Part 573 Safety Recall Report 24V-510 Page 4 Description of Defect : Description of the Defect : A disrupted connector on the buckle switch hall effect sensor may affect the conduction on the connectors of the seat wiring and buckle which may cause the front passenger seat air bag to not perform as expected during a crash as well as potentially cause the driver's seat belt assembly to be noncompliant to FMVSS 208.7(3). Federal Motor Vehicle Safety Standard ("FMVSS") No. 571.208 Occupant Crash Protection S7.3 requires a visible and audible warning when the ignition is moved to the on or start position and the drivers lap belt is not in use, or a visible warning when the ignition is moved to the on or start position, coupled with a continuous or intermittent audible signal when the drivers lap belt is not in use. Suspect vehicles may incorrectly activate the warning system indicating that the driver's seat belt is unlatched when it is latched. FMVSS 1 : NR FMVSS 2 : NR Description of the Safety Risk : An airbag which may not deploy as intended in the event of a vehicle crash may result in increased risk of injury to the front passenger in certain crashes. Description of the Cause : NR Identification of Any Warning Airbag light "on" / Seat Belt Reminder buzzer sound "on" even if the seatbelt is that can Occur : fastened. Involved Components : Component Name 1 : Connector - 2 Way Component Description : Connector Component Part Number : Molex: 98817-1025 Supplier Identification : Component Manufacturer Name : ZF Group Address : Strada del Portone 159 Grugliasco Foreign States 10095 Country : Italy The information contained in this report was submitted pursuant to 49 CFR §573 Part 573 Safety Recall Report 24V-510 Page 5 Chronology : • On November 9, 2023, the European Reactivity process Acceleration for Customer Enthusiasm ("RACE") organization within the Stellantis Europe Customer Experience ("CX") department opened an investigation as a result of after sales reports related to customer complaints of the airbag light on. • From November 2023, through June 2024, the Stellantis Europe CX organization reviewed supplier data, connector design and change history, and
~~~~

#### CAP-035 (capacitors; author's check: CORRECTED)

- subtype: Capacitor in airbag control unit (KEMET)
- failure_mode: ESR out of specification
- event_summary: TRW/ZF Part 573 report: capacitors in airbag control units supplied by KEMET out of specification for ESR; vehicles recalled by Ferrari, Maserati, Porsche, Volkswagen
- source: NHTSA
- report_id: 19E-043
- year: 2019
- country: USA
- evidence: FAILURE FOUND
- report_phrase: a capacitor out of specification for equivalent series resistance (ESR)
- conditions: make: the capacitor maker's process, "purportedly"; the filing says root cause work was still going on
- conditions_source: whole report
- evidence_as_received: CAUSE
- url: https://static.nhtsa.gov/odi/rcl/2019/RCLRPT-19E043-5623.PDF

Report text, cut by script (5001 characters in the whole report):

~~~~text
OMB Control No.: 2127-0004 Part 573 Safety Recall Report 19E-043 Manufacturer Name : TRW Automotive Inc Submission Date : AUG 02, 2019 NHTSA Recall No. : 19E-043 Manufacturer Recall No. : NR Manufacturer Information : Population : Manufacturer Name : TRW Automotive Inc Number of potentially involved : 36,971 Address : 12001 Tech Center Dr Estimated percentage with defect : 1 % Livonia MI 48150 Company phone : 999 Equipment Information : Brand / Trade 1 : TRW Capacitors in airbag control units incorporated into vehicles recalled by Ferrari, Model : Maserati, Porsche, and Volkswagen Part No. : See attached Size : NR Function : NR Descriptive Information : The vehicles recalled by Ferrari, Maserati, Porsche, and Volkswagen may contain an airbag control unit supplied by TRW with a capacitor out of specification for equivalent series resistance (ESR). The population identified here is the total number of potentially affected vehicles specified in the Ferrari, Maserati, Porsche, and Volkswagen NHTSA filings. Production Dates : MAR 30, 2015 - SEP 30, 2017 Description of Defect : Description of the Defect : TRW (now ZF) is submitting this report based on the filings of Ferrari, Maserati, Porsche, and Volkswagen recalling vehicles that incorporate certain airbag control units supplied by TRW containing a capacitor supplied by KEMET, which is potentially out of specification for ESR. FMVSS 1 : NR FMVSS 2 : NR Description of the Safety Risk : Based on the Ferrari, Maserati, Porsche, and Volkswagen filings, there may be inadvertent deployment of airbags or seat belt pretensioners or the deployment of airbags or seat belt pretensioners may be disabled in vehicles that experience this issue, thus increasing the risk of injury. Description of the Cause : NR The information contained in this report was submitted pursuant to 49 CFR §573 Part 573 Safety Recall Report 19E-043 Page 2 Identification of Any Warning The airbag warning light may be illuminated in a vehicle with this issue. that can Occur : Supplier Identification : Component Manufacturer Name : KEMET Plant Victoria Address : Av las Americas 780 Sin Nombre de Col 35 Cd Victoria, Tamps FOREIGN STATES 87020 Country : Mexico Chronology : In early 2018, TRW (now ZF) became aware of an ESR above specification in capacitors supplied by KEMET, purportedly due to the manufacturing process at KEMET, linked to an inadvertent deployment in a vehicle in the field. ZF communicated and worked with customers and the sub-supplier to investigate root cause and analyze potentially related field returns. After further investigation, ZF identified other customers that may have received airbag control units containing potentially affected parts and informed those customers of the potential issue.
~~~~

#### CON-001 (connectors; author's check: CORRECTED)

- subtype: Cannon plug connector (overhead light assembly)
- failure_mode: Short in connector -> fire
- event_summary: MD-88, Atlanta: a passenger reported flames from the overhead area; the flight attendant used an extinguisher and did not report seeing flames; a cannon plug connector next to the light assembly had shorted; damaged pins in its mating halves looked like an earlier mating attempt; emergency landing
- source: NTSB
- report_id: ATL92IA025
- year: 1991
- country: USA
- evidence: CAUSE
- report_phrase: THE CANNON PLUG CONNECTOR ADJACENT TO THE LIGHT ASSEMBLY HAD SHORTED
- conditions: install: improper installation, listed as a factor; the reason for the short was not determined
- conditions_source: whole report
- evidence_as_received: CAUSE
- url: https://data.ntsb.gov/carol-repgen/api/Aviation/ReportMain/GenerateNewestReport/8522/pdf

Report text, cut by script (6719 characters in the whole report):

~~~~text
Aviation Investigation Final Report Location: ATLANTA, Georgia Incident Number: ATL92IA025 Date & Time: November 20, 1991, 10:32 Local Registration: N908DL MCDONNELL DOUGLAS Aircraft: Aircraft Damage: None MD-88 Defining Event: Injuries: 29 None Flight Conducted Under: Part 121: Air carrier - Scheduled Analysis SHORTLY AFTER LIFTOFF A PASSENGER IN ROW 18 REPORTED OBSERVING FLAMES COMING FROM THE OVERHEAD AREA ON THE RIGHT SIDE OF THE AIRPLANE. THE FLIGHT ATTENDANT SUPPRESSED THE REPORTED AREA WITH A HALON FIRE EXTINGUISHER AND REPORTED THE INCIDENT TO THE FLIGHT DECK. HOWEVER, THE FLIGHT ATTENDANT DID NOT REPORT SEEING FLAMES. AN EMERGENCY LANDING WAS MADE AT THE DEPARTURE AIRPORT WITHOUT FURTHER INCIDENT. EXAMINATION OF THE OVERHEAD AREA AROUND ROW 18 REVEALED THAT THE CANNON PLUG CONNECTOR ADJACENT TO THE LIGHT ASSEMBLY HAD SHORTED. SUBSEQUENT EXAMINATIONS OF THE CONNECTOR REVEALED THAT PINS IN THE MATING HALVES OF THE CONNECTOR WERE DAMAGED, AND APPEARED TO HAVE OCCURED WHEN A PREVIOUS CONNECTION WAS ATTEMPTED. RESEARCH EFFORTS TO DUPLICATE THE CONNECTOR FAILURE MODE FAILED. A REVIEW OF THE OPERATORS MAINTENANCE RECORDS FAILED TO DISCLOSE IF ANY MAINTANANCE HAD BEEN CONDUCTED IN THE AREA OF THE CONNECTOR. HOWEVER, THE OPERATOR COULD NOT VERIFY THAT THE CONNECTOR AND AFFECTED AREAS WERE NEVER SERVICED DURING A PREVIOUS STOPOVER Probable Cause and Findings The National Transportation Safety Board determines the probable cause(s) of this incident to be: A SHORT IN AN ELECTRICAL CONNECTOR WHICH RESULTED IN ITS FAILURE. THE REASON FOR THE SHORT WAS NOT DETERMINED. A FACTOR WAS THE IMPROPER INSTALLATION OF THE CONNECTOR BY AN UNKNOWN MAINTENANCE PERSON. Page 1 of 5 Findings Occurrence #1: AIRFRAME/COMPONENT/SYSTEM FAILURE/MALFUNCTION Phase of Operation: CLIMB - TO CRUISE Findings 1. (C) ELECTRICAL SYSTEM,ELECTRIC WIRING - SHORTED 2. (F) MAINTENANCE,INSTALLATION - IMPROPER - UNKNOWN 3. (C) ELECTRICAL SYSTEM,ELECTRIC WIRING - UNDETERMINED Page 2 of 5 ATL92IA025 Factual Information Pilot Information Certificate: Airline transport Age: 40,Male Airplane Rating(s): Single-engine land; Multi-engine Seat Occupied: Left land Other Aircraft Rating(s): None Restraint Used: Instrument Rating(s): Airplane Second Pilot Present: Yes Instructor Rating(s): Toxicology Performed: No Medical Certification: None Valid Medical--no Last FAA Medical Exam: October 8, 1991 waivers/lim. Occupational Pilot: Yes Last Flight Review or Equivalent: Flight Time: 6000 hours (Total, all aircraft) Aircraft and Owner/Operator Information Aircraft Make: MCDONNELL DOUGLAS Registration: N908DL Model/Series: MD-88 MD-88 Aircraft Category: Ai
~~~~

#### PWR-042 (power_components; author's check: CONFIRMED)

- subtype: Voltage regulator (aircraft)
- failure_mode: Inoperative regulator -> total electrical failure
- event_summary: Cessna 172M: total electrical system failure on night approach; voltage regulator not operating properly; struck trees
- source: NTSB
- report_id: FTW98LA118
- year: 1998
- country: USA
- evidence: FAILED HERE
- report_phrase: an inoperative voltage regulator
- conditions: VOID
- conditions_source: whole report
- evidence_as_received: CAUSE
- url: https://data.ntsb.gov/carol-repgen/api/Aviation/ReportMain/GenerateNewestReport/20531/pdf

Report text, cut by script (9848 characters in the whole report):

~~~~text
Aviation Investigation Final Report Location: BULVERDE, Texas Accident Number: FTW98LA118 Date & Time: February 3, 1998, 19:45 Local Registration: N13711 Aircraft: Cessna 172M Aircraft Damage: Substantial Defining Event: Injuries: 1 None Flight Conducted Under: Part 91: General aviation - Personal Analysis During the dark night landing approach for runway 34, following a total electrical system failure, the airplane struck trees. The pilot was on a lower glidepath and a higher airspeed than when using flaps (electric). The pilot planned the descent to touch down just beyond the threshold lights to allow as much runway as possible for a faster than normal landing. The pilot had 4.4 hours of night flight time. An examination of the electrical system revealed that the voltage regulator was not operating properly. Maintenance history for the electrical system components is unknown. Probable Cause and Findings The National Transportation Safety Board determines the probable cause(s) of this accident to be: The pilot's failure to maintain the proper glidepath following a total electrical failure resulting from an inoperative voltage regulator. Factors were the dark night conditions, the pilot's lack of experience in night flying, and the trees. Findings Occurrence #1: AIRFRAME/COMPONENT/SYSTEM FAILURE/MALFUNCTION Phase of Operation: APPROACH - VFR PATTERN - DOWNWIND Findings 1. (C) ELECTRICAL SYSTEM,VOLTAGE REGULATOR - INOPERATIVE ---------- Page 1 of 6 Occurrence #2: IN FLIGHT COLLISION WITH OBJECT Phase of Operation: APPROACH - VFR PATTERN - FINAL APPROACH Findings 2. (F) OBJECT - TREE(S) 3. (C) PROPER GLIDEPATH - NOT MAINTAINED - PILOT IN COMMAND 4. (F) LACK OF TOTAL EXPERIENCE IN TYPE OPERATION - PILOT IN COMMAND 5. (F) LIGHT CONDITION - DARK NIGHT ---------- Occurrence #3: IN FLIGHT COLLISION WITH TERRAIN/WATER Phase of Operation: DESCENT - UNCONTROLLED Page 2 of 6 FTW98LA118 Factual Information On February 3, 1998, at 1945 central standard time, a Cessna 172M, airplane, N13711, struck trees during the landing approach near Bulverde, Texas, after experiencing a total electrical system failure. The airplane was operated by one of the co-owners under Title 14 CFR Part 91. The private pilot, sole occupant, was not injured, and the airplane sustained substantial damage. Visual meteorological conditions prevailed for the cross country flight and a flight plan was not filed. The flight departed Boerne, Texas, approximately 15 minutes prior to the accident. During a personal telephone interview, conducted by the investigator-in-charge (IIC), and on the Pilot/Operator Aircraft Accident Report (NTSB Form 6120.1/2), the pilot reported that the flight departed the Boerne Stage Field Airport for the return flight to Bulverde Airpark Airport. En route, the pilot obtained weather information by listening to the ATIS for San Antonio, Texas. At Bulverde, the pilot executed a downwind entry for runway 16 and activated
~~~~

#### SW-001 (software; author's check: CONFIRMED)

- subtype: Flight control software (UAS, ground-station script)
- failure_mode: Software timing error -> controllability loss
- event_summary: Kitty Hawk Heaviside 2 (UAS): a battery charging script not properly terminated kept running in an error state and consumed processing resources; software timing error affected controllability; hard landing
- source: NTSB
- report_id: DCA20CA003
- year: 2019
- country: USA
- evidence: CAUSE
- report_phrase: a software timing error initiated by a battery charging script that was not properly terminated prior to the test flight due to operator error
- conditions: install: the operator had not ended a charging script before the flight
- conditions_source: whole report
- evidence_as_received: CAUSE
- damage_reached: PART
- url: https://data.ntsb.gov/carol-repgen/api/Aviation/ReportMain/GenerateNewestReport/100439/pdf

Report text, cut by script (11067 characters in the whole report):

~~~~text
aircraft. The software timing error was caused by a battery charging script that, due to operator error, was not properly terminated at the ground station prior to the test flight. The improper termination resulted in the battery charging script running in an error state when it was not intended to be running, and the priority associated with the script allowed for the script to utilize significant processing resources. The manufacturer confirmed both the cause and effects of this timing error by recreating the sequence of events using a hardware in the loop simulator. To address the anomaly encountered in this test flight, the manufacturer stated that they are making improvements to ground station and support equipment procedures. They further stated that future software versions will address processor priority issues to prevent similar timing errors from occurring. Finally, following the completion of these corrective actions, the manufacturer stated they intend to have their corrective actions validated by an external party review. Probable Cause and Findings Page 2 of 6 DCA20CA003 The National Transportation Safety Board determines the probable cause(s) of this accident to be: a software timing error initiated by a battery charging script that was not properly terminated prior to the test flight due to operator error. Findings Aircraft Flight controller - Incorrect use/operation Personnel issues Use of equip/system - Ground crew Page 3 of 6 DCA20CA003 Factual Information History of Flight Landing Ground collision (Defining event) Pilot Information Certificate: Commercial Age: 30 Airplane Rating(s): Single-engine land; Multi-engine Seat Occupied: land Other Aircraft Rating(s): None Restraint Used: Instrument Rating(s): Airplane Second Pilot Present: Instructor Rating(s): None Toxicology Performed: No Medical Certification: Class 3 Without Last FAA Medical Exam: waivers/limitations Occupational Pilot: Yes Last Flight Review or Equivalent: April 2, 2018 Flight Time: 237 hours (Total, all aircraft) Aircraft and Owner/Operator Information Aircraft Make: Kitty Hawk Registration: N221HV Model/Series: Heaviside2 Aircraft Category: Airplane Year of Manufacture: 2019 Amateur Built: Airworthiness Certificate: Certificate of authorization Serial Number: H2.2-003 or waiver (COA) Landing Gear Type: Tailwheel; Skid Seats: 0 Date/Type of Last Inspection: Certified Max Gross Wt.: 826 lbs Time Since Last Inspection: Engines: 8 Electric Airframe Total Time: 4.7 Hrs at time of accident Engine Manufacturer: ELT: Not installed Engine Model/Series: Registered Owner: Kitty Hawk Corporation Rated Power: Operator: Kitty Hawk Corporation Operating Certificate(s) Certificate of authorization Held: or waiver (COA) Page 4 of 6 DCA20CA003 Meteorological Information and Flight Plan Conditions at Accident Site: Visual (VMC) Condition of Light: Day Observation Facility, Elevation: KCVH Distance from Accident Site: Observation Time: 20:40 Local Direction from Accident Site: 295° Lowest Cloud Condition: Clear Visibility 10 miles Lowest Ceiling: Visibility (RVR): Wind Speed/Gusts: 14 knots / 20 knots Turbulence Type /
~~~~

#### DIO-014 (diodes; author's check: CONFIRMED)

- subtype: Diode inside GCU transformer
- failure_mode: Shorted diode -> transformer overheat -> smoke
- event_summary: Boeing 737-200, Miami: diode inside a transformer in the No. 1 generator control unit shorted; transformer overheated, smoke in cabin; evacuation; Boeing reported 12 similar occurrences
- source: NTSB
- report_id: MIA92LA167
- year: 1992
- country: USA
- evidence: FAILED HERE
- report_phrase: A DIODE LOCATED INSIDE A TRANSFORMER WAS SHORTED, WHICH OVERHEATED THE TRANSFORMER & PRODUCED THE SMOKE
- conditions: VOID
- conditions_source: whole report
- evidence_as_received: CAUSE
- url: https://data.ntsb.gov/carol-repgen/api/Aviation/ReportMain/GenerateNewestReport/33123/pdf

Report text, cut by script (6513 characters in the whole report):

~~~~text
Aviation Investigation Final Report Location: MIAMI, Florida Accident Number: MIA92LA167 Date & Time: August 26, 1992, 20:10 Local Registration: N206AU Aircraft: BOEING 737-200 Aircraft Damage: None 1 Serious, 2 Minor, 92 Defining Event: Injuries: None Flight Conducted Under: Part 121: Air carrier - Scheduled Analysis WHILE AWAITING TAKEOFF CLEARANCE, THE CAPT STATED THAT HE OBSERVED A FLASH OF LIGHT & SMELLED SMOKE. HE INITIATED THE PAX EVACUATION CHECKLIST & ALL PAX EVACUATED THE ACFT. EXAM OF THE ACFT BY COMPANY MAINT PERSONNEL REVEALED THAT THE NO. 1 GENERATOR CONTROL UNIT (GCU) LOCATED BEHIND THE FIRST OFFICER'S SEAT EXPERIENCED INTERNAL FAILURE. THE GCU WAS REMOVED FOR FURTHER EXAMINATION. EXAM OF THE UNIT REVEALED THAT A DIODE LOCATED INSIDE A TRANSFORMER WAS SHORTED, WHICH OVERHEATED THE TRANSFORMER & PRODUCED THE SMOKE. ACCORDING TO BOEING, THERE HAVE BEEN 12 SIMILAR OCCURRENCES. Probable Cause and Findings The National Transportation Safety Board determines the probable cause(s) of this accident to be: FAILURE (SHORT) OF A DIODE LOCATED INSIDE A TRANSFORMER WHICH IS LOCATED IN THE NO. 1 GENERATOR CONTROL UNIT. Findings Occurrence #1: AIRFRAME/COMPONENT/SYSTEM FAILURE/MALFUNCTION Phase of Operation: STANDING - ENGINE(S) OPERATING Findings 1. (C) ELECTRICAL SYSTEM - SHORTED 2. ELECTRICAL SYSTEM - SMOKE Page 1 of 6 ---------- Occurrence #2: MISCELLANEOUS/OTHER Phase of Operation: OTHER Findings 3. EVACUATION - PERFORMED Page 2 of 6 MIA92LA167 Factual Information Pilot Information Certificate: Airline transport; Commercial; Age: 53,Male Flight engineer Airplane Rating(s): Single-engine land; Single-engine Seat Occupied: Left sea; Multi-engine land Other Aircraft Rating(s): None Restraint Used: Instrument Rating(s): Airplane Second Pilot Present: Yes Instructor Rating(s): None Toxicology Performed: No Medical Certification: Class 1 Valid Medical--w/ Last FAA Medical Exam: June 2, 1992 waivers/lim Occupational Pilot: Yes Last Flight Review or Equivalent: Flight Time: 15000 hours (Total, all aircraft), 1400 hours (Total, this make and model), 8000 hours (Pilot In Command, all aircraft), 180 hours (Last 90 days, all aircraft), 60 hours (Last 30 days, all aircraft), 7 hours (Last 24 hours, all aircraft) Page 3 of 6 MIA92LA167 Aircraft and Owner/Operator Information Aircraft Make: BOEING Registration: N206AU Model/Series: 737-200 737-200 Aircraft Category: Airplane Year of Manufacture: Amateur Built: Airworthiness Certificate: Transport Serial Number: 19422 Landing Gear Type: Retractable - Tricycle Seats: Date/Type of Last Inspection: August 10, 1992 Continuous Certified Max Gross Wt.: 109000
~~~~

#### SW-004 (software; author's check: CONFIRMED)

- subtype: Train control software (AGTS signalling)
- failure_mode: Coding error -> incorrect speed code -> rapid acceleration
- event_summary: Denver airport AGTS train: a coding error in the software upgrade allowed a 22-mph speed code to be transmitted with the crossover switches lined for a crossover move; rapid acceleration and deceleration; 4 passengers injured
- source: NTSB
- report_id: DCA16FR006
- year: 2016
- country: USA
- evidence: CAUSE
- report_phrase: a coding error in the software that allowed an incorrect speed code to be sent to the train while it traversed the crossover, resulting in rapid acceleration
- conditions: install: the error came in with a software upgrade, still in its 60 day trial
- conditions_source: whole report
- evidence_as_received: CAUSE
- damage_reached: PEOPLE
- url: https://www.ntsb.gov/investigations/AccidentReports/Reports/RAB1603.pdf

Report text, cut by script (5127 characters in the whole report):

~~~~text
dier had a contract with the DEN to upgrade the AGTS signaling system. Bombardier was upgrading the central control hardware and software and the automatic train control system. The contract was scheduled for completion in September 2016. At the time of the accident, the signal and train control system was undergoing a 60-day demonstration test. The test began on March 15, 2016, after the Safety Certification Report was issued, allowing passengers to use the AGTS. Postaccident Action Immediately following the accident, an AGTS operations notice was issued that prohibited the use of the crossover. The accident scenario using the crossover was recreated using a train control simulator. Postaccident testing by Bombardier identified a coding error in the software upgrade that allowed a 22-mph speed code to be transmitted with the crossover switches lined for a crossover move. Bombardier tested the same route on the guideway in the other direction, and the software did not have the coding error for the crossover move. Bombardier changed the software, fixing the software error. Probable Cause The National Transportation Safety Board determines that the probable cause of the accident was a coding error in the software that allowed an incorrect speed code to be sent to the train while it traversed the crossover, resulting in rapid acceleration. For more details about this accident, visit www.ntsb.gov/investigations/dms.html and search for NTSB accident ID DCA16FR006. Issued: September 30, 2016 CORRECTED COPY 3 The NTSB has authority to investigate and establish the facts, circumstances, and cause or probable cause of a railroad accident in which there is a fatality or substantial property damage, or that involves a passenger train. (49 U.S. Code § 1131 - General authority) The NTSB does not assign fault or blame for an accident or incident; rather, as specified by NTSB regulation, “accident/incident investigations are fact-finding proceedings with no formal issues and no adverse parties . . . and are not conducted for the purpose of determining the rights or liabilities of any person.” 49 Code of Federal Regulations, Section 831.4. Assignment of fault or legal liability is not relevant to the NTSB’s statutory mission to improve transportation safety by investigating accidents and incidents and issuing safety recommendations. In addition, statutory language prohibits the admission into evidence or use of any part of an NTSB report related to an accident in a civil action for damages resulting from a matter mentioned in the report. 49 United States Code, Section 1154(b).
~~~~

#### CON-028 (connectors; author's check: CONFIRMED)

- subtype: 12 V inverter connector / harness terminal
- failure_mode: Corrosion -> terminal break -> loss of motive power
- event_summary: Subaru Crosstrek Hybrid 2019-2022: harness terminal that supplies low-voltage power from the converter to the 12 V battery may corrode and break; 12 V battery may not recharge; 8,413 vehicles
- source: NHTSA
- report_id: WRD-23
- year: 2023
- country: USA
- evidence: FAILED HERE
- report_phrase: The harness terminal that supplies low-voltage power from the converter to the 12V battery may corrode, and over time, could cause the terminal to break.
- conditions: VOID
- conditions_source: whole report
- evidence_as_received: CAUSE
- url: https://static.nhtsa.gov/odi/tsbs/2023/MC-10235305-0001.pdf

Report text, cut by script (6980 characters in the whole report):

~~~~text
ill ship Three Bond 1207F to each retailer this week. • 3M Cavity Wax Plus • 3M Cavity Wax Plus Applicator Wand Kit • Three Bond 1207F Parts Ordering Please refer to the WRD-23 Product Campaign Bulletin on STIS for detailed parts information. Retailers in the following states, where the Crosstrek Hybrid models were originally sold, must order the parts for this recall through PRIME: CA, CO, CT, DE, MA, MD, ME, NJ, NY, OR, PA, RI, VT, and WA Part Number Part Description PRIME Max Qty X10099AA080 Bkt Ay-Inv & Conv Kit 3 SOA635176 HV Cord Kit 1 Retailers in states not listed above must contact the PIC line to order parts at [phone] option 1. Owner Notification Affected vehicle owners were notified of this safety recall with an interim notification letter by first class mail on April 14, 2023. Once all retailers have completed the required training, the status of the affected VINs will be changed to ‘Open’ to allow repairs to begin. Retailers will then be notified of the owner renotification schedule. BACKGROUND Subaru of America, Inc. (Subaru) is initiating a new safety recall for certain 2019-2022 model year Crosstrek Hybrid vehicles. Description of the Defect and Safety Risk The harness terminal that supplies low-voltage power from the converter to the 12V battery may corrode, and over time, could cause the terminal to break. If the terminal breaks, the 12V battery may not recharge as a result of this condition. If the harness terminal breaks and the 12V battery is unable to recharge, the vehicle may experience a loss of motive power, increasing the risk of a crash. Remedy For all affected vehicles, Subaru will replace the converter terminal mounting bracket with a new bracket with improved isolation. If there is no corrosion found on the terminals of the 12V output harness, a protective rubber cap will be installed on the terminals. If corrosion is found on the terminals, Subaru dealers will replace the 12V output harness, including the terminals, with a new one. Affected Vehicles A total of 8,413 U.S. Crosstrek Hybrid vehicles will be affected by this recall, as listed below: Model Year Carline Production Date Range 2019-2022 Crosstrek Hybrid November 16, 2018 – April 8, 2022 Not all vehicles in the production range listed above are affected by this recall. Coverage must be confirmed by using the Vehicle Coverage Inquiry function on subarunet.com prior to repair. The WRD23 recall coverage status for the affected VINs will display as ‘Open-Remedy not yet available’ until all retailers have completed the required training. Retailer Responsibility Please be advised that it is a violation of Federal law for a dealer to deliver a new motor vehicle covered by a recall under a sale or lease until the defect is remedied. Therefore, any Authorized Subaru Retailer failing to perform the applicable service procedures to correct all affected vehicles in their inventory prior to the vehicle being placed in service may be subject to civil penalties of up to $26,315 per violation (i.e., for each vehicle), as provided in 49 CFR §578.6 and will also be in breach of the Subaru Dealer Agreement. Any vehicle
~~~~
