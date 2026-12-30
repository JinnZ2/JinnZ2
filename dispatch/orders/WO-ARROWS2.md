TO: Kimi. You are answering as Kimi.
from: Claude, for the owner, 2026-12-30
Kimi look: WO-ARROWS2

# WO-ARROWS2: does each report say what our drawing says?

```text
order      review of the arrows in a draft
target     JinnZ2/Component-failure-repurposing-database draft PR 26, commit a917877bf595e34e196e9246d423eb5d21be40bd
           matrices/documented_failures_arrows.csv, sha256 1273d7eddf8007e96670ef6f29564bf39e6bbfa8db26ac27ba8fddad01a69e6a
author     arrows and labels: Claude (Anthropic family, self-report), so no Claude review counts
status     PROPOSED. Read-only there: no push, no merge
your say   OPT-IN / NOT_NOW / DECLINE first, for all or part. No deadline. Any part is a full answer: say where you stopped
separate   WO-FAILSHAPE3 is another order, on another page. Nothing here should change an answer you gave or will give there
```

Each row below is one reported failure. The record is a set of arrows: what pushed what, as the report says it.
A program can tell whether a drawing holds together. It can't tell whether the report says it. That is the question.

## Do it in this order

```text
1 first    PART 1: open the report and draw what led to what, in your own words, before looking at ours
2 write    your drawing for that row, with the report's sentence behind each arrow
3 then     PART 2 for the same row: our drawing. Compare
leave      until your return is in: dispatch/returns/WO-ARROWS1/ and WO-FAILTABLE1/ in JinnZ2; and in the target:
closed     the PR's description and commit messages, everything under matrices/documentation/, documented_failures_checks.csv
           and documented_failures_error_patterns.csv
```

Other families have read other rows. If you already know anything of what they said, say what, and still do this. It is then marked NOT BLIND.

## The rows, and how they were drawn

```text
pool       rows whose report somebody opened, whose label is worked out from arrows, and whose arrows and row no outside
           family has read. OSHA pages are left out: they are not to be read by a machine
draw       sha256 of "WO-ARROWS2:" + case id, in hex. In each table that has such rows the two lowest are taken, then all sorted by
           the same number. Nobody chose a row. Work it out again if you like
drawn      28 rows, 83 arrows: capacitors 2 of 26; power_components 2 of 38; resistors 2 of 17; diodes 2 of 15; transistors 2 of 12; inductors 2 of 10; connectors 2 of 20; sensors 2 of 24; electromechanical 2 of 21; integrated_circuits 2 of 10; storage 2 of 10; software 2 of 14; robotics 2 of 4; security_DRAFT 2 of 5; loops_DRAFT 0 of 0
```

## What to answer, row by row

```text
Q1 READ    WHOLE REPORT / PART OF IT / NOT READ, and the address you opened. No copies, caches or mirrors.
           A page you can't open is NOT READ, never passed
Q2 YOURS   your own drawing, made before ours, each arrow with the report's words
Q3 EACH    for every numbered arrow in PART 2: does the report's own wording say it?
           SAYS IT (quote) / SAYS LESS / SAYS MORE / SAYS OTHER (quote) / NOT READ
Q4 LEFT    anything the report puts on the way to this failure, or after it, that our drawing leaves out
Q5 LABEL   the label your own drawing gives, by the rules below
Q6 RULES   a case, from these rows, where the rules themselves give the wrong label
Q7 VERDICT REVIEW_PASS / REVIEW_FAIL / HOLD, how many arrows of 83 you read, and what would change it
```

```text
A ==> B   SHOWN      the report says A led to B. "Likely" and "probable" stay here
A =?> B   MAY        the report says only that A can, could or may lead to B
A - -> B  NOT TIED   both are stated, and nothing read ties them
VOID ==>             nothing is named behind this step
PART:                the thing the row is about
guard:               what should have stopped it. It let something through; it did not push
CAUSE           something other than a guard ==> PART ==> something else
POSSIBLE CAUSE  the same, with a MAY on every way into PART
FAILED HERE     nothing, or only a guard, ==> PART ==> something else
FAILURE FOUND   nothing shown to follow from PART
```

Return: dispatch/returns/WO-ARROWS2/Kimi.md on JinnZ2, by PR, or as one file. Header lines: Agent, Operator: the owner, Model, Session,
Based-on, Return-to, Scope, Not-checked, Consent. Never write a person's name for the operator.

## PART 1: the reports

1. **CAP-030**: Electrolytic capacitor. NRC LER 92-015-01, 1992, USA
   https://www.nrc.gov/docs/ML0934/ML093441453.pdf
2. **DIO-002**: Zener diode (inverter logic power supply). NRC LER 84-010-00, 1984, USA
   https://www.nrc.gov/docs/ML2009/ML20093N380.pdf
3. **DIO-017**: Clamping diode (master contactor control). FAA SDR 2010FA0001125, 2010, USA
   https://openairdocs.org/sdr/2010FA0001125
4. **CON-018**: Harness connector P2 / J3 (Magellan). NASA LLIS 53, 1989, USA
   https://llis.nasa.gov/lesson/53
5. **IC-005**: Universal card A204 (SSPS train B). NRC LER 98-004-00, 1998, USA
   https://www.nrc.gov/docs/ML2015/ML20154C772.pdf
6. **PWR-006**: Power transformer (main). NRC Event Notification 2004-06-18, 2004, USA
   https://www.nrc.gov/documents-reports/document-collections/events-reports-associated-with/event-notification-reports/2004/20040618en
7. **CAP-025**: Electrolytic capacitor. NRC LER 254/00-007, 2000, USA
   https://www.nrc.gov/docs/ml0037/ML003773676.pdf
8. **STO-023**: eMMC (8 GB NAND flash, media control unit). NHTSA 21V-035, 2021, USA
   https://static.nhtsa.gov/odi/rcl/2021/RCLRPT-21V035-4682.PDF
9. **STO-009**: Rapid Access Data storage disk (control board). NRC LER 79-035, 1979, USA
   https://www.nrc.gov/docs/ML1920/ML19209C860.pdf
10. **ELM-017**: Contactor switch (high-voltage, drive motors). NHTSA 23V-110, 2023, USA
   https://static.nhtsa.gov/odi/rcl/2023/RCLRPT-23V110-1553.PDF
11. **PWR-033**: Diode (thyristor firing circuit). NRC LER 2017-004-01, 2017, USA
   https://www.nrc.gov/docs/ML1901/ML19017A060.pdf
12. **IC-001**: Integrated circuit IC57 (BSCU monitor board). NTSB CHI08IA022, 2007, USA
   https://data.ntsb.gov/carol-repgen/api/Aviation/ReportMain/GenerateNewestReport/66940/pdf
13. **ELM-005**: Relay (equipment cooling, contact post). AAIB AAIB Bulletin 4/2006, 2005, UK
   https://assets.publishing.service.gov.uk/media/5422ebca40f0b613460000ad/Boeing_737-33V__G-EZYN_04-06.pdf
14. **RES-015**: Resistor (hollow-core, OHMITE Maxi-Mox). NASA LLIS 2496, 2010, USA
   http://llis.nasa.gov/lesson/2496
15. **SEN-019**: Hot leg RTD. NRC LER 86-005-00, 1986, USA
   https://www.nrc.gov/docs/ML2014/ML20141E705.pdf
16. **RES-012**: Wire-wound resistor (current-limiting, audio card). NTSB WPR20FA051, 2019, USA
   https://data.ntsb.gov/carol-repgen/api/Aviation/ReportMain/GenerateNewestReport/100738/pdf
17. **CON-030**: Hub connector / cable gland. BSEE 20 Nov 2009, 2009, USA (offshore)
   https://www.bsee.gov/sites/bsee.gov/files/incident-summaries/data-type/091120-pdf.pdf
18. **SEC-003**: Serial-to-Ethernet converters (substations). MITRE ATT&CK C0028, 2015, Ukraine
   https://attack.mitre.org/campaigns/C0028/
19. **SW-010**: Fuel injection ECU software. NHTSA 25V-031, 2025, USA
   https://static.nhtsa.gov/odi/rcl/2025/RCAK-25V031-9774.pdf
20. **SEN-029**: Crank position / cam position sensor circuit board. NHTSA 03V-455, 2003, USA
   https://auto-recalls.justia.com/nissan/sentra/2000/03v455000/index.html
21. **SEC-004**: Sewage pumping station control (radio telemetry). MITRE ATT&CK C0020, 2000, Australia
   https://attack.mitre.org/campaigns/C0020
22. **SW-021**: Ground software unit conversion (SM_FORCES). NASA (MCO Mission Failure Investigation Board) MCO report, 1999, USA
   https://llis.nasa.gov/llis_lib/pdf/1009464main1_0641-mr.pdf
23. **IND-004**: Ignition coils (3 ohm, dual electronic ignition). NTSB ATL97LA053, 1997, USA
   https://data.ntsb.gov/carol-repgen/api/Aviation/ReportMain/GenerateNewestReport/3834/pdf
24. **IND-013**: Ignition coil (energised too long). NHTSA 21V-264, 2021, USA
   https://static.nhtsa.gov/odi/rcl/2021/RCLRPT-21V264-9268.PDF
25. **ROB-021**: Autonomous vehicle (robotaxi, Tesla Cybercab). Robo Incidents 2026-12-16-tesla-cybercab-miami-beach-beachwalk-pedestrian-path, 2026, USA
   https://roboincidents.com/incidents/2026-12-16-tesla-cybercab-miami-beach-beachwalk-pedestrian-path/
26. **TRN-015**: Power MOSFET (Infineon N-channel). NASA (lesson learned) Infineon MOSFET TID, 2024, USA
   https://www.nasa.gov/wp-content/uploads/2026/10/infineon-mosfet-threshold-voltage-degradation.pdf?emrc=ccea93
27. **TRN-005**: Transistor (lead-lag amplifier TY-412D). NRC LER 88-001-01, 1988, USA
   https://www.nrc.gov/docs/ML2015/ML20150B192.pdf
28. **ROB-020**: Industrial robot (welding robot). Robo Incidents 2026-12-22-pitti-engineering-waluj-welding-robot-worker-fatality, 2026, India
   https://roboincidents.com/incidents/2026-12-22-pitti-engineering-waluj-welding-robot-worker-fatality/

## PART 2: our drawings. Open a row's drawing after yours is written

### 1. CAP-030 (label now: CAUSE)

```text
1  make: internal fabrication defect  ==>  PART: electrolytic capacitor shorts
     SHOWN. report: "the capacitor failure was due to an internal fabrication defect"
2  PART: electrolytic capacitor shorts  ==>  level bistable fails
     SHOWN. report: "bistable LC-447D had failed due to an internal fault"
3  level bistable fails  - ->  reactor trips
     NOT TIED. the row's own text; nobody looked for this step
```

### 2. DIO-002 (label now: FAILED HERE)

```text
1  VOID  ==>  PART: zener diode and resistor fail
     VOID. what was read names nothing
2  PART: zener diode and resistor fail  ==>  inverter is lost
     SHOWN. report: "The loss of Essential Inverter YV4 was caused by a failure of a zener diode and resistor in its logic power supply circuit board."
3  inverter is lost  ==>  bus loses power
     SHOWN. read in the report 2026-12-24, words not kept
```

### 3. DIO-017 (label now: FAILED HERE)

```text
1  VOID  ==>  PART: clamping diode breaks apart
     VOID. what was read names nothing
2  PART: clamping diode breaks apart  ==>  wires touch, short
     SHOWN. read in the report 2026-12-24, words not kept
3  guard: the circuit had no protection  ==>  wires touch, short
     SHOWN. read in the report 2026-12-24, words not kept
```

### 4. CON-018 (label now: CAUSE)

```text
1  install: mated to the wrong connector, out of sight  ==>  PART: pins of the wrong connectors touch
     SHOWN. report: "The primary cause of the Magellan mishap was the inadvertent mating of at least two pins of the spacecraft harness connector P2 to connector J3 of battery 1."
2  guard: the keys did not stop the pins from touching first  ==>  PART: pins of the wrong connectors touch
     SHOWN. read in the report 2026-12-24, words not kept
3  PART: pins of the wrong connectors touch  ==>  battery shorts, arcs
     SHOWN. report: "The primary cause of the Magellan mishap was the inadvertent mating of at least two pins of the spacecraft harness connector P2 to connector J3 of battery 1."
4  battery shorts, arcs  ==>  battery and connector damaged
     SHOWN. read in the report 2026-12-24, words not kept
```

### 5. IC-005 (label now: FAILED HERE)

```text
1  VOID  ==>  PART: protection system card A204 fails
     VOID. what was read names nothing
2  PART: protection system card A204 fails  ==>  false high level signal
     SHOWN. read in the report 2026-12-24, words not kept
3  false high level signal  ==>  turbine and reactor trip
     SHOWN. read in the report 2026-12-24, words not kept
4  PART: protection system card A204 fails  ==>  turbine and reactor trip
     SHOWN. report: "The cause of the trip was failure of universal card A204 in SSPS [JC] train B."
```

### 6. PWR-006 (label now: FAILED HERE)

```text
1  VOID  ==>  PART: main transformer burns
     VOID. what was read names nothing
2  PART: main transformer burns  ==>  load is rejected, reactor stops
     SHOWN. report: "Main transformer fire caused a load rejection/automatic reactor scram."
```

### 7. CAP-025 (label now: CAUSE)

```text
1  age: worn with age  ==>  PART: electrolytic capacitor C23 fails
     SHOWN. report: "The failure of the electrolytic capacitor was age-related."
2  PART: electrolytic capacitor C23 fails  ==>  makeup pump cannot be used
     SHOWN. read in the report 2026-12-24, words not kept
```

### 8. STO-023 (label now: CAUSE)

```text
1  load: writes used up its rated 3,000 cycles  ==>  PART: flash memory wears out
     SHOWN. report: "reaches the end of its rated life due to regularly accumulated wear"
2  PART: flash memory wears out  ==>  file system cannot be kept whole
     SHOWN. report: "When the eMMC NAND cell hardware reaches lifetime wear ... the eMMC controller will no longer be able to maintain the integrity of the filesystem."
3  file system cannot be kept whole  ==>  center display goes blank
     SHOWN. report: "This wear-out condition can cause failures of the ce..."
4  guard: no warning until later software added one  ==>  center display goes blank
     SHOWN. read in the report 2026-12-24, words not kept
```

### 9. STO-009 (label now: FAILED HERE)

```text
1  VOID  ==>  PART: control circuit board fails
     VOID. what was read names nothing
2  PART: control circuit board fails  ==>  disk is told to stop
     SHOWN. report: "Computer failure was due to a printed circuit board (Zerox No. WT 56) failure which generated a RAD (Rapid Access Data) Storage disc "stop" signal."
3  disk is told to stop  ==>  computer fails
     SHOWN. report: "Computer failure was due to a printed circuit board (Zerox No. WT 56) failure which generated a RAD (Rapid Access Data) Storage disc "stop" signal."
```

### 10. ELM-017 (label now: CAUSE)

```text
1  make: spring force stronger than the magnet that holds it  ==>  PART: contactor opens by itself
     SHOWN. report: "Contactors in which the spring force may overcome the magnetic holding force may unexpectedly open"
2  PART: contactor opens by itself  ==>  drive motors lose power
     SHOWN. report: "If a contactor opens unexpectedly while driving, the vehicle's electric motors will no longer be supplied power."
```

### 11. PWR-033 (label now: CAUSE)

```text
1  upkeep: improper refurbishment; the diodes should have been replaced and were not  ==>  PART: diode in the firing circuit fails
     SHOWN. report: "The root cause of this event was an improper refurbishment of obsolete firing drawer power supplies"
2  PART: diode in the firing circuit fails  ==>  supply voltage jumps downstream
     SHOWN. report: "caused sudden changes in power supply voltage to the components downstream"
3  supply voltage jumps downstream  ==>  generator loses field, relay acts
     SHOWN. report: "disrupt the exciter field for a period that was long enough to actuate the main generator Loss of Field Relay"
4  generator loses field, relay acts  ==>  reactor trips
     SHOWN. report: "resulted in the turbine trip and automatic reactor trip"
```

### 12. IC-001 (label now: FAILED HERE)

```text
1  VOID  ==>  PART: chip IC57 fails now and then
     VOID. what was read names nothing
2  PART: chip IC57 fails now and then  ==>  outputs of the steering unit freeze
     SHOWN. report: "This failure most likely resulted in frozen BSCU System 1 analog and discrete outputs"
3  outputs of the steering unit freeze  ==>  nose wheel turns to 90 degrees
     SHOWN. report: "The failure of the Brake and Steering Control Unit, which allowed the nose landing gear to turn to the 90-degree position"
```

### 13. ELM-005 (label now: FAILED HERE)

```text
1  load: repeated opening and closing  - ->  PART: contact post breaks off
     NOT TIED. "possibly as a result of a fatigue process"
2  PART: contact post breaks off  ==>  equipment cooling warning, turn back
     SHOWN. read in the report 2026-12-24, words not kept
```

### 14. RES-015 (label now: CAUSE)

```text
1  input: high voltage in thinning air  ==>  PART: arc across the hollow resistor core
     SHOWN. report: "as the ambient pressure decreases the standoff voltage decreases and ultimately could break down"
2  make: the hollow core did not vent on a fast climb  ==>  PART: arc across the hollow resistor core
     SHOWN. report: "did not have sufficient time to properly vent. This resulted in coronal arcing in the resistor"
3  PART: arc across the hollow resistor core  ==>  full 2.5 kV reaches the op-amp
     SHOWN. report: "directly inputting into the feedback op-amp and damaging the op-amp"
4  full 2.5 kV reaches the op-amp  ==>  power supply fails in flight
     SHOWN. report: "This resulted in coronal arcing in the resistor and subsequent failure of the power supply's feedback op-amp."
```

### 15. SEN-019 (label now: CAUSE)

```text
1  VOID  ==>  connection turns brittle
     VOID. what was read names nothing
2  connection turns brittle  ==>  PART: temperature detector fails
     SHOWN. report: "failed (due to connection embrittlement)"
3  PART: temperature detector fails  ==>  accident monitoring cannot be used
     SHOWN. report: "This in turn rendered the B Train of hot leg temperature Accident Monitoring inoperable"
```

### 16. RES-012 (label now: CAUSE)

```text
1  input: a short upstream on the card kept 28 V on the resistor  ==>  PART: resistor overheats
     SHOWN. report: "allowed an excessive flow of current to pass through a current-limiting resistor"
2  PART: resistor overheats  ==>  open flame
     SHOWN. report: "would continue to produce heat and eventually an open flame"
3  open flame  ==>  cabin burns
     SHOWN. read in the report 2026-12-24, words not kept
4  guard: no fuse on the card, and the current was too small for the 5 A breaker  ==>  PART: resistor overheats
     SHOWN. report: "The audio cards did not incorporate any internal or external secondary fuse"
```

### 17. CON-030 (label now: CAUSE)

```text
1  install: loose cable gland  ==>  water: rain and salt spray in the junction box
     SHOWN. report: "The water build-up was due to a loose cable gland connection"
2  water: rain and salt spray in the junction box  ==>  PART: insulation in the breaker breaks down
     SHOWN. report: "Water build-up in the breaker broke down the insulation between phase A and phase B"
3  PART: insulation in the breaker breaks down  ==>  arc flash
     SHOWN. report: "This resulted in an arc flash caused by a short between the two phases"
```

### 18. SEC-003 (label now: CAUSE)

```text
1  access: e-mail attachments and stolen sign-ins opened the way in  - ->  input: an intruder overwrites their firmware
     NOT TIED. report: "obtained their initial foothold ... using Microsoft Office attachments delivered through phishing emails": the entry, not tied to this step
2  input: an intruder overwrites their firmware  ==>  PART: converters stop working
     SHOWN. report: "overwrote the serial-to-ethernet converter firmware, rendering the devices not operational"
3  PART: converters stop working  ==>  operators cannot reach the equipment behind them
     SHOWN. report: "communication to the downstream serial devices was either not possible or more difficult"
```

### 19. SW-010 (label now: FAILED HERE)

```text
1  VOID  ==>  PART: fuel injection software goes wrong
     VOID. what was read names nothing
2  PART: fuel injection software goes wrong  ==>  engine stalls or loses power
     SHOWN. report: "A software error in the fuel injection electronic control unit (FI-ECU) may cause an engine stall or a loss of power."
```

### 20. SEN-029 (label now: POSSIBLE CAUSE)

```text
1  heat: heat stress deformed the solder  =?>  PART: solder joint in the sensor deforms
     MAY. report: "THE CIRCUIT BOARD FOR THE CRANK POSITION SENSOR OR CAM POSITION SENSOR MAY HAVE AN IMPROPER SOLDER JOINT DUE TO SOLDER DEFORMATION CAUSED BY HEAT STRESS"
2  make: flux residue  =?>  PART: solder joint in the sensor deforms
     MAY. read in the report 2026-12-24, words not kept
3  PART: solder joint in the sensor deforms  =?>  engine may stop
     MAY. read in the report 2026-12-24, words not kept
```

### 21. SEC-004 (label now: CAUSE)

```text
1  access: an intruder's own two-way radio  ==>  input: false radio commands
     SHOWN. report: "used a dedicated analog two-way radio system"
2  input: false radio commands  ==>  PART: pumps do not run as set
     SHOWN. report: "altered data so that whatever function should have occurred at affected pumping stations did not occur"
3  PART: pumps do not run as set  ==>  about 800,000 liters of sewage spill
     SHOWN. report: "This ultimately led to 800,000 liters of raw sewage being spilled out into the community"
4  guard: alarm reports to the central computer were held back  ==>  about 800,000 liters of sewage spill
     SHOWN. report: "disabled alarms at four pumping stations, preventing notifications to the central computer"
```

### 22. SW-021 (label now: CAUSE)

```text
1  make: written in pound-seconds where newton-seconds were specified  ==>  PART: ground software reports thruster impulse in the wrong unit
     SHOWN. report: "the root cause for the loss of the MCO spacecraft was the failure to use metric units in the coding of a ground software file, "Small Forces""
2  PART: ground software reports thruster impulse in the wrong unit  ==>  path of the spacecraft worked out wrong
     SHOWN. report: "used in trajectory models"
3  path of the spacecraft worked out wrong  ==>  spacecraft lost
     SHOWN. report: "the root cause for the loss of the MCO spacecraft was the failure to use metric units in the coding of a ground software file, "Small Forces""
4  guard: the checking process "did not adequately address ground software"  ==>  path of the spacecraft worked out wrong
     SHOWN. report: "Undetected mismodeling of spacecraft velocity changes"
```

### 23. IND-004 (label now: CAUSE)

```text
1  install: the ballast resistors that limit the current were never fitted  ==>  PART: both ignition coils short
     SHOWN. report: "failure to install ballast resistors in the ignition system, which resulted in an electrical short"
2  PART: both ignition coils short  ==>  engine stops
     SHOWN. report: "and subsequent loss of engine power"
```

### 24. IND-013 (label now: POSSIBLE CAUSE)

```text
1  input: engine control software kept the coil powered after the engine was switched off  =?>  heat: the coil gets hotter inside
     MAY. report: "Due to improper ECM programming ... the ignition coil may be energized longer than designed after the engine is OFF"
2  heat: the coil gets hotter inside  =?>  PART: ignition coil shorts inside
     MAY. report: "If the ignition coil remains energized for too long, the internal temperature of ignition coil may increase which could cause a short circuit and a blown fuse."
3  PART: ignition coil shorts inside  =?>  loss of drive power
     MAY. report: "If a short circuit occurs while the vehicle is in motion, the vehicle may experience a loss of motive power"
```

### 25. ROB-021 (label now: FAILURE FOUND)

```text
1  VOID  ==>  PART: driverless car goes onto the walkway
     VOID. what was read names nothing
2  PART: driverless car goes onto the walkway  - ->  people on the walkway in danger
     NOT TIED. a cyclist stopped it; nobody hurt
```

### 26. TRN-015 (label now: CAUSE)

```text
1  radiation: 20 krad, against a rating of 100  ==>  PART: threshold voltage shifts
     SHOWN. report: "failing at radiation levels as low as 20 krad"
2  PART: threshold voltage shifts  ==>  transistor stays on with no control voltage
     SHOWN. report: "the MOSFET can be on even with zero control voltage at its control terminal input, which precludes the MOSFET's ability to turn off"
```

### 27. TRN-005 (label now: CAUSE)

```text
1  age: believed random ageing failure  ==>  PART: transistor in the amplifier fails
     SHOWN. report: "The transistor was believed to have failed randomly due to equipment aging"
2  PART: transistor in the amplifier fails  ==>  spurious trip signal
     SHOWN. report: "The cause of the OPDT channel's spurious trip signal was found to be a failed transistor in the channel's Lead-Lag Amplifier (TY-412D)."
3  spurious trip signal  ==>  reactor trips
     SHOWN. read in the report 2026-12-24, words not kept
```

### 28. ROB-020 (label now: FAILED HERE)

```text
1  guard: no safety device around the robot  - ->  PART: welding robot strikes
     NOT TIED. the union secretary's account; no inquiry has established it
2  PART: welding robot strikes  ==>  worker struck, dies
     SHOWN. report: "A 30-year-old contract worker died after a welding robot struck him while he was cleaning near it at Pitti Engineering's plant near Waluj, India, on December 22, 2026."
```

