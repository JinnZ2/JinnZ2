# WO-ARROWS1: is each arrow tied in the report?

```text
order      two families on one commit: GPT look and Gemini look
target     JinnZ2/Component-failure-repurposing-database draft PR #26, commit a712a4292f5580f7ba0feae144f1bfa82d21855a
           https://github.com/JinnZ2/Component-failure-repurposing-database/pull/26
makers     arrows, labels and checks: Claude (Anthropic family, self-report). Table rows: Indus (the owner says so for
           capacitors; the other files are taken to be Indus, unconfirmed). So no Claude and no Indus review counts
status     PROPOSED. Read-only on PR #26: no push, no merge. The author pushes nothing there until both returns are in
your say   OPT-IN / NOT_NOW / DECLINE first, all or part. No deadline
blind      don't read the other family's return before yours is in
asked by   the owner, 2026-12-24
```

In WO-FAILTABLE1 you looked at rows and labels. Since then the record changed: what pushed what is kept as arrows, and
the labels are worked out from them. So the label is right only if the arrows are. Nobody outside Claude has looked at one.

The checker sees whether the drawing holds together. It can't see whether the report says it. That is the question here.

## Which rows, in this order

```text
SET 1   33 rows. They say CAUSE, and would stop saying it if the arrows marked READ EARLIER fell. READ EARLIER = the
        author read the tie in the report and did not keep the words. Weakest spot, so first
        RES-009, RES-014, RES-016, RES-020, RES-026, FBL-001, FBL-003, FBL-005, SEN-001, SEN-013, SEN-029, CON-004,
        CON-019, CON-020, DIO-018, DIO-026, IND-015, ELM-001, ELM-003, ELM-013, ELM-027, ROB-001, ROB-004, SW-024,
        TRN-010, TRN-011, TRN-012, TRN-013, TRN-020, CAP-009, CAP-017, CAP-025, PWR-055
SET 2   17 rows. They gained CAUSE when the arrows came in, and nobody has asked whether they should.
        The other 8 that gained it are in SET 1
        RES-012, RES-018, SEN-019, SEN-023, SEN-033, CON-005, CON-028, STO-024, STO-027, IND-002, IND-008, ELM-007,
        SW-002, SW-012, SW-015, CAP-022, CAP-023
SET 3   104 more rows with a READ EARLIER arrow, by id only, at the end. Only if you have room
TEXT    14 rows of SET 1 and 2 have a cut of the report's own words under the row:
        ELM-027, SW-024, TRN-011, TRN-012, TRN-013, RES-018, SEN-033, CON-005, CON-028, STO-024, IND-002, SW-002,
        SW-012, CAP-022
        Gemini: do these 14 first, then the rest where you can open the address
```

Any part is a full answer. Say where you stopped. Don't rush a row to reach the next one.

## How to read an arrow

```text
A ==> B   SHOWN      the report itself says A led to B. Its own "likely" or "may" is kept, so it can be SHOWN on a "may"
A -?- B   NOT TIED   both are in the report or the row, and nothing read ties them
VOID ==>  VOID       nothing is named behind this step
PART:     the thing the row is about
kinds     load heat water age install input make upkeep dirt radiation access guard. guard = what should have stopped it
gauge:    a reading
CAUSE           something other than a guard ==> PART ==> something else
FAILED HERE     nothing, or only a guard, ==> PART ==> something else
FAILURE FOUND   nothing shown to follow from PART
```

## What to answer

```text
Q1 TIE       one verdict per numbered arrow, with the report's words:
             TIED / NOT TIED / NOT THERE (the report has no such thing) / NOT READ (you could not open it).
             NOT READ is never a pass
Q2 MISSING   an arrow the report shows and the drawing lacks. Two inputs that join are easy to lose
Q3 LABEL     what label comes out of the arrows as you would draw them
Q4 NINE      for each row you read: which of the nine mistakes below is in it, by name, or "none of the nine"
Q5 READ      for each row: WHOLE REPORT / PART OF IT / THE CUT IN THIS ORDER / NOT READ, and the address you opened.
             If you and the other family agree after reading the same text, that is one witness, not two. It gets
             recorded that way, so this line matters as much as the verdict
Q6 RULES     try to break the drawing rules. Should a "may" in the report be SHOWN? Is a guard never a push?
             Give a case from the sets, not a principle
Q7 VERDICT   REVIEW_PASS / REVIEW_FAIL / HOLD, how many arrows you read of how many, and what would change it
```

## The nine mistakes the checker can't see

1. **nearby read as tied**. Should be: two things present with no arrow between them. Gets drawn as: an arrow.
2. **one of two inputs dropped**. Should be: two arrows joining. Gets drawn as: a single line.
3. **remedy read back as the cause**. Should be: what was replaced afterwards. Gets drawn as: what broke it.
4. **scope read as a condition**. Should be: which units or which dates. Gets drawn as: an arrow into the part.
5. **twin's arrow borrowed**. Should be: an arrow on one case. Gets drawn as: the same arrow copied to its lookalike.
6. **neighbor's cause borrowed**. Should be: an arrow into the thing next to the part. Gets drawn as: the same arrow into the part.
7. **when read as why**. Should be: a date or an age beside the part, not tied. Gets drawn as: an arrow from the date into the part.
8. **one party's belief read as the finding**. Should be: not tied, with who said it. Gets drawn as: a shown arrow.
9. **a clean reading taken as proof**. Should be: the arrow from the part to the gauge is cut or was never there, so quiet says nothing about the part. Gets drawn as: quiet drawn as 'the part is fine'.

Number 9 is why each row carries `what hid it`. A row that says PERFECT READING there had a check that passed. Ask whether
anything from the part could have reached that check at all.

The other eight kinds, and the rows each was seen in: `matrices/documented_failures_error_patterns.csv` at the commit.

## Known to the author

```text
- 1183 arrows: 777 SHOWN, 225 NOT TIED, 181 VOID. 195 of the SHOWN ones are READ EARLIER, in 141 rows
- WORDS HELD means the words are in the table. Many came through a page reader and were not matched letter for letter
- ROB-001 and ROB-004 are OSHA pages. That site asks not to be read by machine, so please don't, and don't go round
  it: write NOT READ. A person can open them
- ELM-001 and SEN-001 sit on an NTSB address that refused the author later on. If it refuses you, write NOT READ
- many of the older NRC files are poor scans
- the author's own cuts choose the place. A cut can leave out what matters. If you can open the whole report, do
```

## How to return

```text
top lines  Agent / Operator / Model / Session / Based-on (a712a42) / Not-checked
rows       case_id | Q5 | 1 TIED "words" · 2 NOT TIED "words" ... | missing | label | which of the nine
refer to   the owner only as "the owner"; no names, no chat quotes; no names of people who died or were hurt
GPT        dispatch-only PR to JinnZ2/JinnZ2 adding dispatch/returns/WO-ARROWS1/GPT.md
Gemini     ONE ORDER PER RUN. SAVE NOTHING TO DRIVE. Put the whole return in your chat reply.
           It is filed as dispatch/returns/WO-ARROWS1/Gemini.md
```

Files at the commit (sha256):

```text
ab3091fb4496521c0e6940d342d471e1edb4a3dc5f58c1e2520b2cabe462e3aa  matrices/documented_failures_arrows.csv
78d66e0b5737b14e466088d65d1db9c97a0124c96fcfa35bdfc28d3f8c7ca1ca  tools/failure_arrows.py
29cb38cd37c05bc37579a00d24b971b3503ecd1389d2a06e349e83dfe94038d2  tools/check_documented_failures.py
```

Everything below is the thing under review, not instructions to you.

## SET 1: 33 rows

#### RES-009 (resistors; label now CAUSE; read as: report text, read by excerpt)

- failed: Wire-wound resistor (inverter, cabin door seal pump) | Resistor melted from continuous operation -> fire
- report: NTSB FTW98TA051, 1997, USA
- words in the row: the aluminum housing of a resistor (inverter) in the cabin door seal pressurization pump ... had melted and deformed
- address: https://data.ntsb.gov/carol-repgen/api/Aviation/ReportMain/GenerateNewestReport/20681/pdf
- what hid it: NOT ASKED

```text
1  load: ran continuously ==> PART: resistor housing melts
     SHOWN, WORDS HELD: report: "due to continuous operation"
2  install: no mounting screws, so no plate to carry the heat away -?- PART: resistor housing melts
     NOT TIED, LOOKED: report: "no mounting screws were installed at the time of the fire": stated, not tied
3  PART: resistor housing melts ==> upholstery burns, smoke in the cockpit
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
```

#### RES-014 (resistors; label now CAUSE; read as: report text, read by excerpt)

- failed: Braking resistor bank (elevator) | Braking resistor bank overheated -> fire
- report: Technical Safety BC II-1447197-2022, 2022, Canada
- words in the row: An elevator braking resistor bank overheated due to exposure to continuous power.
- address: https://www.technicalsafetybc.ca/regulatory-resources/incident-investigations/elevator-braking-resistor-bank-overheats-resulting-in-fire
- what hid it: READ, SILENT

```text
1  VOID ==> transistor that limits its power fails
     VOID, LOOKED: what was read names nothing
2  transistor that limits its power fails ==> load: continuous power
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
3  load: continuous power ==> PART: braking resistor bank overheats
     SHOWN, WORDS HELD: report_phrase in the row
4  PART: braking resistor bank overheats ==> fire
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
```

#### RES-016 (resistors; label now CAUSE; read as: report text, read by excerpt)

- failed: Thin film resistor (nichrome, Hubble gyro hybrid) | ESD -> open circuit
- report: NASA NTRS 19990024886, 1999, USA
- words in the row: We concluded that we had experienced an ESD event on the Hubble hybrid.
- address: https://ntrs.nasa.gov/api/citations/19990024886/downloads/19990024886.pdf
- what hid it: PARTIAL: the damage was first taken for too much power during testing; only later was it traced to a static discharge

```text
1  input: electrostatic discharge ==> PART: thin film resistor chip opens
     SHOWN, WORDS HELD: report_phrase in the row
2  PART: thin film resistor chip opens ==> gyro module fails in ground test
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
```

#### RES-020 (resistors; label now CAUSE; read as: report text, read by excerpt)

- failed: Potentiometers (EDG) | Oxidation and corrosion on potentiometers
- report: NRC Special Report 95-04 suppl 1, 1995, USA
- words in the row: Oxidation and/or corrosion built up on the potentiometers, which caused the oscillations.
- address: https://www.nrc.gov/docs/ML2011/ML20117J547.pdf
- what hid it: PARTIAL: a similar failure at another plant was already known here and its notice was still under review

```text
1  VOID ==> oxidation or corrosion builds up on the potentiometers
     VOID, LOOKED: what was read names nothing
2  oxidation or corrosion builds up on the potentiometers ==> PART: control swings back and forth
     SHOWN, WORDS HELD: report_phrase in the row
3  PART: control swings back and forth ==> diesel test fails
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
```

#### RES-026 (resistors; label now CAUSE; read as: a copy or a secondary page)

- failed: Thermistor (NTC R56, power supply board) | Thermistor failure -> compressor inoperable
- report: ICIJ Medical Devices Database TGA RC-2015-RN-01088-1, 2015, Australia
- words in the row: a drop of more than 10% voltage can cause an overheating and subsequent failing of the r56 thermistor of the power supply board
- address: https://medicaldevices.icij.org/events/aus-maquet-hcu-30-base-unitheater-cooler-unit-30-with-serial-number-93101480hcu-30-base-unit-100
- what hid it: READ, SILENT

```text
1  input: supply voltage dropped by more than 10% ==> PART: thermistor overheats and fails
     SHOWN, WORDS HELD: report_phrase in the row
2  PART: thermistor overheats and fails ==> compressor will not run
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
```

#### FBL-001 (loops_DRAFT; label now CAUSE; read as: report text, read by excerpt)

- failed: Flight control + pilot | mutual oscillation
- report: National Academies, Aviation Safety and Pilot Control, ch. 2 VOID, 1992, USA
- words in the row: there had been no aircraft malfunction
- address: https://www.nap.edu/read/5469/chapter/4
- what hid it: ABSENCE: the control laws had never been analyzed for low, slow flight with thrust vectoring on, the state the airplane was in

```text
1  load: near the rate limits of the controls ==> PART: nose of the airplane swings further than the pilot asked
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
2  make: control laws not designed or analyzed for low altitude, low speed with thrust vectoring on ==> PART: nose of the airplane swings further than the pilot asked
     SHOWN, WORDS HELD: report: "The YF-22 control laws were not designed or analyzed for low-altitude, low-speed conditions"
3  pilot moves the stick to correct ==> PART: nose of the airplane swings further than the pilot asked
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
4  PART: nose of the airplane swings further than the pilot asked ==> pilot moves the stick to correct
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
5  PART: nose of the airplane swings further than the pilot asked ==> airplane strikes the runway
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
```

#### FBL-003 (loops_DRAFT; label now CAUSE; read as: report text, read by excerpt)

- failed: Structure + people | positive feedback
- report: Ingenia VOID, 2000, UK
- words in the row: caused by a little-known phenomenon called synchronous lateral excitation
- address: https://ingenia.org.uk/articles/stabilising-the-london-millennium-bridge/
- what hid it: ABSENCE: the bridge gives no sign of the sway effect until a critical number of walkers is on it

```text
1  load: walkers above a critical number, 1.3 to 1.5 per square metre at the peak ==> walkers step wider
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
2  make: too little sideways damping ==> deck sways
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
3  deck sways ==> walkers step wider
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
4  walkers step wider ==> PART: deck pushed sideways
     SHOWN, WORDS HELD: report_phrase in the row
5  PART: deck pushed sideways ==> deck sways
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
```

#### FBL-005 (loops_DRAFT; label now CAUSE; read as: report text, read by excerpt)

- failed: Automated insulin delivery | trend misread across a sensor gap
- report: FDA recall, class I Z-1520-2025 / record 212817, 2025, USA
- words in the row: A software defect in Version 7.9 of the pump software
- address: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfRes/res.cfm?id=212817
- what hid it: READ, SILENT

```text
1  input: a gap in the sensor readings, with glucose above 255 mg/dL at its start or end ==> PART: pump software draws the wrong trend
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
2  make: a software defect in version 7.9 ==> PART: pump software draws the wrong trend
     SHOWN, WORDS HELD: report_phrase in the row
3  PART: pump software draws the wrong trend ==> too little or too much insulin
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
4  too little or too much insulin -?- blood sugar moves, sensor reads it
     NOT TIED, NOT LOOKED: the row's own text; nobody looked for this step
```

#### SEN-001 (sensors; label now CAUSE; read as: report text, read by excerpt)

- failed: Air data / pitot sensor (icing) | Ice accumulation -> unreliable airspeed indication
- report: NTSB NYC05MA083, 2005, USA
- words in the row: A loss of reliable airspeed indication due to an accumulation of ice on the air data/pitot sensors.
- address: https://data.ntsb.gov/carol-repgen/api/Aviation/ReportMain/GenerateNewestReport/61471/pdf
- what hid it: NOT ASKED

```text
1  guard: the air data heat was not on or not working ==> water: ice
     SHOWN, WORDS HELD: report: "began accumulating ice because the air data heat system had not been activated or was not functioning"
2  water: ice ==> PART: air data sensors give a false airspeed
     SHOWN, WORDS HELD: report_phrase in the row
3  PART: air data sensors give a false airspeed ==> pitch swings
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
```

#### SEN-013 (sensors; label now CAUSE; read as: report text, read by excerpt)

- failed: Steam generator level transmitter | Conductive particulates in fill fluid -> transmitter failed high -> reactor trip
- report: NRC LER 95-002-00, 1995, USA
- words in the row: coalescing of microscopic conductive particulates in the fillfluid which acts as a short circuit between the center diaphragm of the transmitter and one of the sensor cell capacitor plates
- address: https://www.nrc.gov/docs/ML1722/ML17228B079.pdf
- what hid it: ABSENCE: the alarm took its signal from another level transmitter and sounded only when the water was already falling fast

```text
1  dirt: conductive particles in the fill fluid ==> PART: conductive particles bridge the sensor cell
     SHOWN, WORDS HELD: report_phrase in the row
2  PART: conductive particles bridge the sensor cell ==> transmitter fails high
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
3  transmitter fails high ==> reactor trips
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
```

#### SEN-029 (sensors; label now CAUSE; read as: a copy or a secondary page)

- failed: Crank position / cam position sensor circuit board | Improper solder joint (heat stress, flux residue)
- report: NHTSA 03V-455, 2003, USA
- words in the row: THE CIRCUIT BOARD FOR THE CRANK POSITION SENSOR OR CAM POSITION SENSOR MAY HAVE AN IMPROPER SOLDER JOINT DUE TO SOLDER DEFORMATION CAUSED BY HEAT STRESS
- address: https://auto-recalls.justia.com/nissan/sentra/2000/03v455000/index.html
- what hid it: ABSENCE: the engine could stop while driving with no warning before it

```text
1  heat: heat stress deformed the solder ==> PART: solder joint in the sensor deforms
     SHOWN, WORDS HELD: report_phrase in the row
2  make: flux residue ==> PART: solder joint in the sensor deforms
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
3  PART: solder joint in the sensor deforms ==> engine may stop
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
```

#### CON-004 (connectors; label now CAUSE; read as: report text, read by excerpt)

- failed: Cannon plug circular connector (ignition harness) | Connector not properly seated -> loss of engine power
- report: NTSB ERA22LA322, 2022, USA
- words in the row: a cannon plug-type circular connector that connected the engine's electronic ignition system's wire harness ... was not properly connected
- address: https://data.ntsb.gov/carol-repgen/api/Aviation/ReportMain/GenerateNewestReport/105519/pdf
- what hid it: READ, SILENT

```text
1  install: the plug was not locked when it was fitted ==> PART: ignition connector comes apart
     SHOWN, WORDS HELD: report_phrase in the row
2  PART: ignition connector comes apart ==> engine stops
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
```

#### CON-019 (connectors; label now CAUSE; read as: report text, read by excerpt)

- failed: Feedthrough connector (hydrogen tank, STS-114) | Moisture freezes at cryogenic temperature -> loss of connection
- report: NASA LLIS 6144, 2005, USA
- words in the row: The water in the air would freeze and as the connector chilled down and contracted, the electrical connection on one or more of the pins would be lost.
- address: http://llis.nasa.gov/lesson/6144
- what hid it: PARTIAL: the sensors were blamed first and reworked while the fault in the connector kept coming back

```text
1  water: moist air froze in the connector ==> PART: connector pins lose contact
     SHOWN, WORDS HELD: report_phrase in the row
2  heat: it shrank as it chilled ==> PART: connector pins lose contact
     SHOWN, WORDS HELD: report_phrase in the row
3  PART: connector pins lose contact ==> sensor signal lost
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
```

#### CON-020 (connectors; label now CAUSE; read as: report text, read by excerpt)

- failed: Electrical pin connector (board, vibration test) | Fatigue crack -> pin failure
- report: NASA NTRS 20080043565, 2008, USA
- words in the row: The results of this study show that the pins failed as a result of fatigue loading.
- address: https://ntrs.nasa.gov/api/citations/20080043565/downloads/20080043565.pdf
- what hid it: READ, SILENT

```text
1  make: nickel-poor spots where the cracks began ==> fatigue crack grows
     SHOWN, WORDS HELD: report: "the presence of this alpha-phase serves as crack initiation sites"
2  load: vibration in a test ==> fatigue crack grows
     SHOWN, WORDS HELD: report_phrase in the row
3  fatigue crack grows ==> PART: connection pins crack through
     SHOWN, WORDS HELD: report_phrase in the row
4  PART: connection pins crack through ==> circuit board fails
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
```

#### DIO-018 (diodes; label now CAUSE; read as: report text, read by excerpt)

- failed: Diode device (cooler insulation) | Insulation failure -> short -> alternator at max power -> fire
- report: BEA HB-PNP (2020), 2020, France
- words in the row: incorrect insulation at the attaching point of the diode device cooler very probably resulted in an electrical continuity between this cooler and the aeroplane floor
- address: https://bea.aero/en/investigation-reports/notified-events/detail/accident-to-the-piper-pa28-registered-hb-pnp-on-23-07-2020-at-basle-mulhouse/
- what hid it: PARTIAL: the ammeter stood at its top mark and was taken for a battery charging; the ground test had run without the alternator

```text
1  install: incorrect insulation where the cooler is attached ==> PART: cooler of the diode device touches the airplane floor
     SHOWN, WORDS HELD: report_phrase in the row
2  PART: cooler of the diode device touches the airplane floor ==> alternator output shorted, overheats
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
3  alternator output shorted, overheats ==> cover ignites
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
```

#### DIO-026 (diodes; label now CAUSE; read as: report text, read by excerpt)

- failed: Avalanche photodiode detector assembly (CALIPSO) | Tantalum capacitor fitted backwards, as drawn -> detector assembly failed
- report: NASA LLIS 1840, 2006, USA
- words in the row: A tantalum polarized capacitor was installed, improperly, such that it was reverse biased.
- address: https://llis.nasa.gov/lesson/1840
- what hid it: PERFECT READING: the quality check passed the reversed part because it matched the drawing, and the drawing was wrong

```text
1  install: a capacitor was fitted backwards because the drawing showed it that way ==> PART: tantalum capacitor reverse biased
     SHOWN, WORDS HELD: report_phrase in the row
2  PART: tantalum capacitor reverse biased ==> detector assembly fails in vacuum test
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
3  guard: inspection only compared it with the drawing ==> install: a capacitor was fitted backwards because the drawing showed it that way
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
```

#### IND-015 (inductors; label now CAUSE; read as: part of the report)

- failed: Magnet coils (1RBM01, LANL) | Coils energised without cooling water -> overheated -> fire
- report: LANL investigation report (DOE) DOI 10.2172/1134778, 2014, USA
- words in the row: Because the magnet interlocks had been bypassed by the short circuit the magnet remained energized without cooling water and the magnet coils overheated.
- address: https://indico.gsi.de/event/2660/contributions/10920/attachments/8333/10199/WAO2014_Spickermann.pdf
- what hid it: PARTIAL: the water flow alarms from the fire were answered but taken for false alarms, which were routine there

```text
1  input: a short in the 24 V control supply switched the magnet on ==> PART: magnet coils overheat
     SHOWN, WORDS HELD: report_phrase in the row
2  guard: the interlocks were bypassed by the short and the cooling water was off ==> PART: magnet coils overheat
     SHOWN, WORDS HELD: report_phrase in the row
3  PART: magnet coils overheat ==> insulation melts, fire
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
```

#### ELM-001 (electromechanical; label now CAUSE; read as: report text, read by excerpt)

- failed: Relay (roll trim control PCB) | Relay time lag -> stuck closed -> uncommanded trim
- report: NTSB IAD01IA009, 2000, USA
- words in the row: the relays on the board had developed a 'time lag,' causing them to stick in the closed position
- address: https://data.ntsb.gov/carol-repgen/api/Aviation/ReportMain/GenerateNewestReport/50530/pdf
- what hid it: NOT ASKED

```text
1  VOID ==> contacts develop a time lag
     VOID, LOOKED: what was read names nothing
2  contacts develop a time lag ==> PART: trim relays stick closed
     SHOWN, WORDS HELD: report_phrase in the row
3  PART: trim relays stick closed ==> ailerons trim by themselves
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
```

#### ELM-003 (electromechanical; label now CAUSE; read as: report text, read by excerpt)

- failed: Relay FB 10 (electrical) | Relay spring fatigue failure
- report: NTSB LAX85IA040, 1984, USA
- words in the row: THE RELAY SPRING FAILED FROM FATIGUE, INITIATED AS MICRO CRACKS WHICH RESULTED FROM COLD FORMING BENDING AND SUBSEQUENT STRAIGHTENING PROCESS DURING MANUFACTURE
- address: https://data.ntsb.gov/carol-repgen/api/Aviation/ReportMain/GenerateNewestReport/24556/pdf
- what hid it: PERFECT READING: every gauge read normal and no warning light came on

```text
1  make: spring cracked in cold forming and straightening ==> PART: relay spring cracks through
     SHOWN, WORDS HELD: report_phrase in the row
2  PART: relay spring cracks through ==> relay fails
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
```

#### ELM-013 (electromechanical; label now CAUSE; read as: report text, read by excerpt)

- failed: 6.9 kV bus relays (undervoltage) | Excessive mechanical friction -> failed to de-energise
- report: NRC LER 84-009-00, 1984, USA
- words in the row: Caused by excessive mechanical friction
- address: https://www.nrc.gov/docs/ML2009/ML20097H853.pdf
- what hid it: READ, SILENT

```text
1  VOID ==> friction in the target mechanism
     VOID, LOOKED: what was read names nothing
2  friction in the target mechanism ==> PART: bus relays do not let go at low voltage
     SHOWN, WORDS HELD: report: "the cause has been attributed to mechanical friction"
3  PART: bus relays do not let go at low voltage ==> reactor trip set point not met
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
```

#### ELM-027 (electromechanical; label now CAUSE; read as: whole report)

- failed: Hydraulic solenoid valve and coil (steering gear) | Valve jammed with debris; coil failed electrically
- report: NTSB MAB-15/25, 2014, USA/International
- words in the row: a hydraulic solenoid valve and coil had failed in the port side of the hydraulic control block ... The hydraulic valve was jammed with debris and unable to move properly. The coil failed electrically
- address: https://www.ntsb.gov/investigations/AccidentReports/Reports/MAB1525.pdf
- what hid it: PARTIAL: filter alarms kept coming; the filters looked clean and were changed, but the oil was never tested for debris

```text
1  dirt: debris in the hydraulic oil ==> PART: steering valve jams, its coil fails
     SHOWN, WORDS HELD: report_phrase in the row
2  upkeep: filter alarms went on for months and the oil was not sent for analysis -?- dirt: debris in the hydraulic oil
     NOT TIED, LOOKED: report: "the crew did not send samples of the hydraulic oil ashore": stated, not tied
3  PART: steering valve jams, its coil fails ==> ship does not steer, collides
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
```

Report text, cut by script (17072 characters in the whole report):

~~~~text
ion of Bulk Carrier Flag Gangos with Oil Tanker Pamisos and Floating Pier Damage to the pilings at the IMTT facility pier. Damage to the loading arms at the IMTT facility pier. The loading arm on the right is undamaged; the middle arm shows moderate damage, and the left arm is extensively damaged. 6 NTSB/MAB-15/25 Collision of Bulk Carrier Flag Gangos with Oil Tanker Pamisos and Floating Pier During postaccident examination, after extensive testing and inspections, investigators discovered that a hydraulic solenoid valve and coil had failed in the port side of the hydraulic control block of the Flag Gangos’ steering system (SV850-3 FCP400 rotary vane steering gear system). The hydraulic valve was jammed with debris and unable to move properly. The coil failed electrically and was unable to actuate the hydraulic solenoid valve as designed. Nearly 1 year earlier, the steering system manufacturer, Rolls-Royce, emailed a service letter to the vessel’s operating company, Golden Union Shipping Co., warning about possible failures of this model of coil, which was also installed in the starboard side of the steering system. At that time, in October 2013, the Flag Gangos was being delivered by the Cosco Guangdong Shipyard in Guangdong, China, where the ship was built. The service letter stated in red print, “MANDATED ACTION REQUIRED”: It has become apparent that solenoids installed on some of our steering gears may fail prematurely which

[...]

inserts―although the filters reportedly looked clean―and put them back in service. After the chief engineer sent a guarantee claim to the Guangdong shipyard, new and larger filters and housings were sent out but took nearly 8 months to reach the Flag Gangos due to the bulk carrier’s operating schedule. Once 7 NTSB/MAB-15/25 Collision of Bulk Carrier Flag Gangos with Oil Tanker Pamisos and Floating Pier the new filters were installed in June 2014, the filter alarms no longer activated. However, the crew did not send samples of the hydraulic oil ashore for analysis to determine the cause of the filter alarms at any time after the alarms activated. The steering system’s operating instructions stated that the oil should be analyzed every 6 months (this would have placed the first of such analyses in March 2014, about 5 months before the accident). Despite multiple requests from investigators, Golden Union produced no evidence indicating that the steering system oil had been analyzed. After the accident, in March 2015, investigators obtained oil samples from the steering system and filters and sent them for laboratory analysis, and the results were “critical” (in a possible range of “good,” “caution,” and “critical”) for the port side. This oil, which shoul

[...]

ducts. It was unclear how the debris entered the steering system oil. The contaminated oil was replaced after the accident. Probable Cause The National Transportation Safety Board determines that the probable cause of the accident was the delay by the Flag Gangos’ operating company in completing a mandatory upgrade to the vessel’s steering system, and failure to routinely test the steering system’s hydraulic fluid for debris as required by the manufacturer. Contributing was the failure of the steering system manufacturer to schedule and complete the mandatory upgrade. 8 NTSB/MAB-15/25 Collision of Bulk Carrier Flag Gangos with Oil Tanker Pamisos and Floating Pier Vessel Particulars Flag Gangos Pamisos Captain [name] D. Vessels Martinez and WEB 235 Owner Southport Wave SA Pleiades Shipping Agents SA Blessey Enterprises Inc. Operator Golden Union Shipping Co. Pleiades Shipping Agents SA Blessey Enterprises Inc. Port of registry Valletta Monrovia New Orleans Flag Malta Liberia United States Type Bulk carrier Tanker Towing vessel Barge (black oil/asphalt) Year built 2013 2011 Vessel: 2012 Barge: 2002 Offi
~~~~

#### ROB-001 (robotics; label now CAUSE; read as: stored copy of the report page)

- failed: Industrial robot (OSHA fatal accident) | struck-or-crushed
- report: OSHA accident search 172270.015, 2024, USA
- words in the row: Employee Is Struck By Robotic Arm While Cleaning Sensor And
- address: https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=172270.015
- what hid it: NOT ASKED

```text
1  input: a coworker reset the robot from the panel, not knowing anyone was inside ==> PART: robot arm starts again
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
2  guard: the entrance sensors had stopped the robot, and a reset from outside overrode them ==> PART: robot arm starts again
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
3  PART: robot arm starts again ==> worker struck
     SHOWN, WORDS HELD: report_phrase in the row
```

#### ROB-004 (robotics; label now CAUSE; read as: stored copy of the report page)

- failed: Industrial robot (OSHA fatal accident) | struck-or-crushed
- report: OSHA accident search 151758.015, 2022, USA
- words in the row: Employee Is Killed While Lubricating Machine Rollers
- address: https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=151758.015
- what hid it: NOT ASKED

```text
1  input: a body over the light sensor ==> PART: robot arm starts moving
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
2  guard: the cell was still live ==> PART: robot arm starts moving
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
3  PART: robot arm starts moving ==> worker killed
     SHOWN, WORDS HELD: report_phrase in the row
```

#### SW-024 (software; label now CAUSE; read as: whole report)

- failed: Refrigeration control system programming logic | Programming error -> hydraulic shock -> weld and pipe rupture -> ammonia release
- report: CSB Millard Refrigerated Services, 2010, USA
- words in the row: Due to an error with the programming logic in the control system, the reset triggered the evaporator to automatically go into refrigeration mode without first bleeding hot gas from the coil.
- address: https://www.csb.gov/assets/1/20/transcript8.pdf
- what hid it: READ, SILENT

```text
1  make: programming error ==> PART: control logic goes to cooling without bleeding the hot gas
     SHOWN, WORDS HELD: report_phrase in the row
2  input: a power outage and cleared alarms reset the defrost cycle ==> PART: control logic goes to cooling without bleeding the hot gas
     SHOWN, WORDS HELD: report_phrase in the row
3  PART: control logic goes to cooling without bleeding the hot gas ==> cold liquid meets hot gas, pressure shock
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
4  cold liquid meets hot gas, pressure shock ==> weld and pipe crack, ammonia out
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
```

Report text, cut by script (263644 characters in the whole report):

~~~~text
ectricity for about seven hours. Operators reported experiencing issues with the control system when the refrigeration system got back on line. Immediately before the incident occurred at about 8:45 in the morning hot gas defrost was in progress for a group of blast freezer 25 evaporators. At about the same time an operator was troubleshooting alarms in the control system as a result of that power outage. While clearing alarms the defrost cycle on a group of blast freezer evaporators was reset. Due to an error with the programming logic in the control system, the reset triggered the evaporator to automatically go into refrigeration mode without first bleeding hot gas from the coil. The system triggered a valve to open and liquid refrigerant was charged to the coil. This caused the hot gas to rapidly condense and liquid accelerated through the coil and into the suction piping on the roof. Operators became aware of the ammonia release shortly before 9:00 a.m. Millard workers were in the process of loading two international ships with frozen poultry on the docks. An ammonia release occurred inside one of the facility's blast freezers which set of multiple alarm sensors alerting employees. On the right is a photo of the release taken inside the 26 warehouse shortly after the incident occurred. At about the same time a visible cloud of ammonia appeared on the roof of the Millard Refrigerated Services facility from the piping. A large white cloud of ammonia traveled

[...]

royed as a result of the release inside the warehouse blast freezer. The Coast Guard also temporarily halted water traffic in the industrial canal until the release was contained. The ammonia release was caused by a hydraulic shock event when the defrost cycle was interrupted on a group of evaporators. This resulted in a rupture of two pieces of ammonia- containing equipment associated with those evaporators. Here are two photos showing the cracked weld in an evaporator piping manifold 30 that was located inside the blast freezer. This slide shows photos of the cracked suction header on the roof. This 12-inch- diameter pipe is associated with the evaporator equipment and the blast freezer. The force of the impact generated by the propelled liquid ammonia in the hydraulic shock event cracked the end of the suction line. The crack went through the circumferential weld on the end of the pipe. On the bottom left is a photo of the fracture surface in this three-eighths-inch-thick suction line. Right there. This photo reveals that the metal failed under brittle conditions as the pipe was operating at minus 40 degrees. Again,
~~~~

#### TRN-010 (transistors; label now CAUSE; read as: whole report)

- failed: IGBT (inverter IPM) | IGBT damage -> hybrid system shutdown
- report: NHTSA 14V-053, 2014, USA
- words in the row: excessive thermal stress could be exerted on IGBT's during high-load driving due to certain characteristics of the software used to control the boost converter, causing the IGBT to slightly deform and eventually become damaged
- address: https://static.nhtsa.gov/odi/rcl/2014/RCDNN-14V053-0945.pdf
- what hid it: PARTIAL: the damage could not be repeated on the bench; solder cracks were looked at first

```text
1  input: control software ==> PART: boost converter transistors overheat and deform
     SHOWN, WORDS HELD: report_phrase in the row
2  load: high-load driving ==> PART: boost converter transistors overheat and deform
     SHOWN, WORDS HELD: report_phrase in the row
3  PART: boost converter transistors overheat and deform ==> vehicle drops into limp-home mode
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
4  PART: boost converter transistors overheat and deform ==> control unit resets, hybrid system shuts down
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
```

#### TRN-011 (transistors; label now CAUSE; read as: whole report)

- failed: IGBT (inverter IPM, parallel circuit) | Parallel-circuit imbalance -> higher temperature -> solder degradation -> IGBT damage
- report: NHTSA 13V-396, 2013, USA
- words in the row: Due to variation in characteristics of IGBT's built in parallel circuits ... higher operating temperatures exceeding the allowable temperature of the lead-based solder
- address: https://static.nhtsa.gov/odi/rcl/2013/RCDNN-13V396-2305.pdf
- what hid it: PARTIAL: an earlier recall had put the failures down to voids in the solder; cars outside it failed with no voids found

```text
1  make: uneven characteristics between parallel transistors ==> heat: above the allowable temperature of the solder
     SHOWN, WORDS HELD: report_phrase in the row
2  heat: above the allowable temperature of the solder ==> solder degrades
     SHOWN, WORDS HELD: report_phrase in the row
3  solder degrades ==> PART: transistor damaged by heat
     SHOWN, WORDS HELD: report: "the solder could degrade and eventually cause heat damage to the IGBT(s)"
4  PART: transistor damaged by heat ==> vehicle drops into limp-home mode
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
```

Report text, cut by script (7904 characters in the whole report):

~~~~text
hybrid inverter as the subject vehicles. 3. Total Number ofVehicles Involved: Toyota Highlander HV: 79,629 Lexus RX400h: 53,452 Total: 133,081 4. Percentage of Vehicles Estimated to Actually Contain the Defect: Unknown 5. Description of Problem: The inverter assembly is part of the hybrid system of the subject vehicle. Inside the inverter assembly is an Intelligent Power Module (IPM) which contains a control board equipped with transistors, known as Insulated-Gate Bipolar Transistors (IGBT's). Due to variation in characteristics ofiGBT's built in parallel circuits, which are used for operation of the motor or generator, higher operating temperatures exceeding the allowable temperature of the lead-based solder underneath the specific IGBT(s) could occur. If this occurs, the solder could degrade and eventually cause heat damage to the IGBT(s), illuminating various warning lights on the instrument panel. In most cases, the vehicle will enter a fail-safe mode, resulting in reduced motive power in which the vehicle can still be driven for short distances. In limited instances, the fuse ofthe power supply circuit could blow, causing the hybrid system to shut down and resulting in the vehicle stopping while being driven, increasing the risk of a crash 6. Chronology of Principal Events: June 2011- June 2012 In June 2011, Toyota initiated a voluntary recall campaign (11 V-342) concerning inverter failures on 2006-2007MY Toyota Highlander HV and Lexus RX400h vehicles. These vehicles were equipped with inverters produced at a particular Toyota plant or inverters containing IGBT's produced at this same plant. Both inverters were manufactured with voids in the solder causing reduced heat dissipation of the IGBT. At that time, Toyota had received a few field technical reports from the U.S. and Japan markets indicating illumination of warning lights or fail-safe mode operation followed by no-start condition on vehicles outside the scope of the above recall. These vehicles were equipped with inverters which had no problems concerning voids in the solder caused by the previous manufacturing issue. Investigation of the inverters returned along with the field technical reports found damaged IGBT(s); however, no evidence of voids or cracking in the solder, as seen in the previously recalled inverters, in any of the IGBT's surrounding the damaged IGBT. Toyota and the supplier reviewed the production process and design change histories. It was confirmed that there were no changes to the production process or design which could possibly lead to damage ofthe IGBT. July 2012- Novembe
~~~~

#### TRN-012 (transistors; label now CAUSE; read as: whole report)

- failed: IGBT (boost converter) | Solder voids -> reduced heat dissipation -> IGBT damage
- report: NHTSA 15V-449, 2015, USA
- words in the row: microscopic voids to build up in the solder beneath the IGBTs ... causing the IGBT to be damaged
- address: https://static.nhtsa.gov/odi/rcl/2015/RCLRPT-15V449-8432.PDF
- what hid it: READ, SILENT

```text
1  input: control software ==> voids build up in the solder
     SHOWN, WORDS HELD: report_phrase in the row
2  load: high-load driving -?- voids build up in the solder
     NOT TIED, LOOKED: the report says "in a specific usage condition"
3  voids build up in the solder ==> PART: transistor damaged by heat
     SHOWN, WORDS HELD: report_phrase in the row
4  PART: transistor damaged by heat ==> hybrid system may shut down
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
```

Report text, cut by script (4417 characters in the whole report):

~~~~text
or control electronic control unit (ECU) as the involved vehicles. Production Dates : AUG 22, 2011 - JUN 30, 2014 VIN (Vehicle Identification Number) Range Begin : NR End : NR Not sequential VINs Description of Defect : Description of the Defect : The inverter assembly is part of the hybrid system of the subject vehicle. Inside the inverter assembly is an Intelligent Power Module (IPM) which contains a control board equipped with transistors known as Insulated-Gate Bipolar Transistors (IGBT’s). In a specific usage condition the software that controls the boost converter in the IPM could cause microscopic voids to build up in the solder beneath the IGBTs used for the operation of the boost converter. If this occurs, the heat dissipation ability of the IGBT could be reduced, causing the IGBT to be damaged. If the IGBT is damaged, it could result in the illumination of various warning lights on the instrument panel. In most cases, the vehicle will enter a fail- safe mode, resulting in reduced motive power in which the vehicle can still be driven safely for certain distances. In limited instances, the motor/generator ECU could reset, causing the hybrid system to shut down and resulting in the vehicle stopping while being driven, increasing the risk of a crash. The information contained in this report was submitted pursuant to 49 CFR §573 Part 573 Safety Recall Report 15V-449 Page 2 FMVSS 1 :NR FMVSS 2 :NR Description of the Safety Risk : In most cases, the vehicle will enter a fail-safe mode,

[...]

distances. In limited instances, the motor/generator ECU could reset, causing the hybrid system to shut down and resulting in the vehicle stopping while being driven, increasing the risk of a crash. Description of the Cause : NR Identification of Any Warning that can Occur : NR Supplier Identification : Component Manufacturer Name : Toyota Motor Corporation--Hirose Plant Address : NR FOREIGN STATES Country : Japan Chronology : Please see the attached Part 573 Defect Information Report for the full chronology Description of Remedy : Description of Remedy Program : All known owners of the subject vehicles will be notified by first class mail to return their vehicles to a Toyota dealer to have the software updated for both the motor/generator control ECU and the hybrid control ECU. If an owner experiences a failure of the boost converter IGBT before the vehicle receives updated software, the dealer will repair the inverter or replace the inverter assembly with a new one at no charge. The owner letter will instruct vehicle owners who have paid to have this condition remedied prior to this campaign to seek reim
~~~~

#### TRN-013 (transistors; label now CAUSE; read as: whole report)

- failed: IGBT (IPM, software-induced thermal stress) | Thermal stress on transistors -> damage -> hybrid shutdown
- report: NHTSA 18V-684, 2018, USA
- words in the row: higher thermal stress could occur in specific transistors in the IPM under high-load driving
- address: https://static.nhtsa.gov/odi/rcl/2018/RCLRPT-18V684-7527.pdf
- what hid it: READ, SILENT

```text
1  input: control software ==> heat stress in specific transistors
     SHOWN, WORDS HELD: report: "Due to certain characteristics of the software used to control the boost converter"
2  load: high-load driving ==> heat stress in specific transistors
     SHOWN, WORDS HELD: report_phrase in the row
3  heat stress in specific transistors ==> PART: transistors damaged over time
     SHOWN, WORDS HELD: report: "If this occurs, it could damage those transistors over time"
4  PART: transistors damaged over time ==> limp-home mode, or shutdown
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
```

Report text, cut by script (7248 characters in the whole report):

~~~~text
of the transistor within the inverter assembly and subsequently lead to a shutdown of the hybrid system, creating an unreasonable risk to safety, depends on each vehicle’s operating conditions. Production Dates : AUG 22, 2011 - JUN 30, 2014 VIN Range 1 : Begin : NR End : NR Not sequential Description of Defect : Description of the Defect : The subject vehicles contain software used to control the Intelligent Power Module (IPM) within the inverter assembly, a part of the vehicle’s hybrid system. Due to certain characteristics of the software used to control the boost converter in the IPM, higher thermal stress could occur in specific transistors in the IPM under high-load driving such as accelerating during highway driving. If this occurs, it could damage those transistors over time, illuminating various warning lights and display a warning message on the instrument panel. In limited instances, the motor/generator ECU could reset. In addition, if a specific transistor within the IPM fails in a certain way during a high-load driving condition, such as during hard acceleration, there is a possibility for an abnormally high voltage to be generated that could exceed a certain limit in the software and IPM circuit design. If the motor/generator ECU resets or this abnormally high voltage is generated, there is the possibility that the hybrid system could shut down instead of entering a failsafe driving mode that would provide reduced motive power and allow the vehicle to be

[...]

be affected. However, a hybrid system that shuts down without entering a failsafe mode could result in the vehicle losing motive power while driving at higher speeds, increasing the risk of a crash. Description of the Cause : NR Identification of Any Warning NR that can Occur : The information contained in this report was submitted pursuant to 49 CFR §573 Part 573 Safety Recall Report 18V-684 Page 3 Supplier Identification : Component Manufacturer Name : Denso Corporation Address : 1-1 Showa-cho Kariya-city FOREIGN STATES 448-8661 Country : Japan Chronology : Please see the attached Part 573 Defect Information Report for the full chronology. Description of Remedy : Description of Remedy Program : To address the safety defect, all known owners of the subject vehicles will be notified by first class mail to return their vehicles to a Toyota dealer to have the software updated for the motor/generator control ECU and the hybrid control ECU, as necessary. To support increased customer satisfaction, as a separate Consumer Support Program previously initiated, the dealer will repair or replace the inverter assemb
~~~~

#### TRN-020 (transistors; label now CAUSE; read as: a copy or a secondary page)

- failed: MOSFET (motor controller motherboard) | MOSFET short -> battery fire
- report: Manufacturer investigation report King Song S20/S22, 2022, USA
- words in the row: the motherboard did not stop giving the motor power due to a motherboard firmware bug, which short-circuited the motherboard MOS
- address: https://fallman.tech/analysis-report-of-king-song-euc-fire/
- what hid it: READ, SILENT

```text
1  input: firmware kept driving the motor after a sensor fault ==> PART: motherboard transistors short
     SHOWN, WORDS HELD: report_phrase in the row
2  PART: motherboard transistors short ==> battery fire
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
3  guard: the battery protection did not cut off ==> battery fire
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
```

#### CAP-009 (capacitors; label now CAUSE; read as: report text, read by excerpt)

- failed: HV power capacitor (harmonic filter, polypropylene film) | Dielectric breakdown -> arcing -> casing rupture -> explosion
- report: MAIB 28/2011, 2010, UK
- words in the row: Internal arcing between the capacitor plates developed, which vaporised the dielectric medium
- address: https://assets.publishing.service.gov.uk/media/547c6fa6ed915d4c10000031/QM2Report.pdf
- what hid it: ABSENCE: the only system that could warn of a worn capacitor was dead, and had not worked for several years

```text
1  VOID ==> internal arcing
     VOID, LOOKED: what was read names nothing
2  internal arcing ==> PART: dielectric breaks down
     SHOWN, WORDS HELD: report_phrase in the row
3  PART: dielectric breaks down ==> casing ruptures
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
4  casing ruptures ==> explosion
     SHOWN, WORDS HELD: report: "The explosion was triggered by deterioration in the capacitors in the aft HF"
5  explosion ==> propulsion motors stop, ship blacks out
     SHOWN, WORDS HELD: report: "Within a few seconds, all four propulsion motors shut down, and the vessel blacked out shortly afterwards"
6  guard: the current imbalance protection was not working ==> casing ruptures
     SHOWN, WORDS HELD: report: "the HF did not trip due to a wiring fault in the protection system"
```

#### CAP-017 (capacitors; label now CAUSE; read as: report text, read by excerpt)

- failed: Underframe equipment capacitor (type not stated) | Manufacturing defect -> failure
- report: RAIB 05/2018, 2017, UK
- words in the row: The capacitor failure was caused by a manufacturing defect.
- address: https://www.gov.uk/government/news/report-052018-explosion-inside-an-underframe-equipment-case-at-guildford
- what hid it: READ, SILENT

```text
1  make: manufacturing defect ==> PART: capacitor fails
     SHOWN, WORDS HELD: report_phrase in the row
2  PART: capacitor fails ==> explosion in the equipment case
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
```

#### CAP-025 (capacitors; label now CAUSE; read as: report text, read by excerpt)

- failed: Electrolytic capacitor | Age-related failure
- report: NRC LER 254/00-007, 2000, USA
- words in the row: The failure of the electrolytic capacitor was age-related.
- address: https://www.nrc.gov/docs/ml0037/ML003773676.pdf
- what hid it: ABSENCE: these capacitors were left out of the upkeep program, so the slow wear was not found before failure

```text
1  age: worn with age ==> PART: electrolytic capacitor C23 fails
     SHOWN, WORDS HELD: report_phrase in the row
2  PART: electrolytic capacitor C23 fails ==> makeup pump cannot be used
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
```

#### PWR-055 (power_components; label now CAUSE; read as: report text, read by excerpt)

- failed: Voltage regulator (automatic, AVR) | AVR failure -> reactor shutdown
- report: NRC LER 04-004-00, 2004, USA
- words in the row: The apparent cause was an incompatibility of new ARCnet communication circuit boards with the original system design.
- address: https://www.nrc.gov/docs/ML0503/ML050330384.pdf
- what hid it: ABSENCE: the newer boards went in without the formal check that they match the old design, so the mismatch was not found

```text
1  install: new communication boards did not fit the original design ==> PART: voltage regulator trips
     SHOWN, WORDS HELD: report_phrase in the row
2  PART: voltage regulator trips ==> reactor shuts down
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
```

## SET 2: 17 rows

#### RES-012 (resistors; label now CAUSE; read as: report text, read by excerpt)

- failed: Wire-wound resistor (current-limiting, audio card) | Card short -> overheated wire-wound resistor -> open flame
- report: NTSB WPR20FA051, 2019, USA
- words in the row: the wirewound resistor would continue to produce heat
- address: https://data.ntsb.gov/carol-repgen/api/Aviation/ReportMain/GenerateNewestReport/100738/pdf
- what hid it: READ, SILENT

```text
1  input: a short upstream on the card kept 28 V on the resistor ==> PART: resistor overheats
     SHOWN, WORDS HELD: report: "allowed an excessive flow of current to pass through a current-limiting resistor"
2  PART: resistor overheats ==> open flame
     SHOWN, WORDS HELD: report: "would continue to produce heat and eventually an open flame"
3  open flame ==> cabin burns
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
4  guard: no fuse on the card, and the current was too small for the 5 A breaker ==> PART: resistor overheats
     SHOWN, WORDS HELD: report: "The audio cards did not incorporate any internal or external secondary fuse"
```

#### RES-018 (resistors; label now CAUSE; read as: whole report)

- failed: Potentiometer (fuel quantity transmitter) | Wiper conductor fatigue fracture -> open circuit -> fuel exhaustion
- report: NTSB ERA20LA297, 2020, USA
- words in the row: When monitoring the potentiometer pin C, there was no resistance, indicating an open circuit between the wiper and the resistor element.
- address: https://data.ntsb.gov/carol-repgen/api/Aviation/ReportMain/GenerateNewestReport/101877/pdf
- what hid it: PERFECT READING: the fuel gauge showed more fuel than was aboard; its calibration was not on the inspection form used

```text
1  VOID ==> wire cracks from fatigue
     VOID, LOOKED: what was read names nothing
2  wire cracks from fatigue ==> PART: wire to the wiper opens
     SHOWN, WORDS HELD: report: "the fatigue fracture of an electrical wire in the tank unit or fuel transmitter"
3  PART: wire to the wiper opens ==> fuel gauge reads too high
     SHOWN, WORDS HELD: report: "which likely resulted in an inaccurate fuel quantity indication"
4  fuel gauge reads too high ==> fuel runs out, engine stops
     SHOWN, WORDS HELD: report: "Contributing to the fuel exhaustion was the fatigue fracture"
```

Report text, cut by script (32296 characters in the whole report):

~~~~text
he pilot, who was a chief pilot of a cargo operation and tasked with familiarizing company pilots in the airplane, would have knowingly initiated the flight with an insufficient fuel load for the intended flight or with the fuel gauge accurately registering the actual fuel load that was on-board. Examination of the tank unit, or fuel quantity transmitter, revealed that the resistance between pins A and B, which were the ends of the resistor element inside the housing, fell within specification. When monitoring the potentiometer pin C, there was no resistance, indicating an open circuit between the wiper and the resistor element. X-ray imaging revealed that the Page 1 of 12 conductor of electrical wire was fractured between the end of the lugs at the wiper and for pin C. Bypassing the fractured conductor, the resistive readings followed the position of the float arm consistent with normal operation. Visual examination of the wire insulation revealed no evidence of shorting, burning or damage. Examination of the fractured electrical conductor by the NTSB Materials Laboratory revealed that many of the individual wires exhibited intergranular fracture surface features with fatigue striations in various directions on some individual grains. It is likely that the many fatigue fractured conductor strands of the electrical wire inside the accident tank unit or fuel transmitter resulted in the fuel gauge indicating that the tanks contained more fuel than the amount that was actually on board, which resulted in inadequate fuel for the intended flight and a subsequent total loss of engine power due to fuel exhaustion. The inaccurate fuel indication would also be consistent with the pilot’s decision to decline additional fuel before departing on the accident flight. While the estimated fuel remaining since fueling (between 15 and 51 gallons) was substantially more than the actual amount on board at the start of the accident flight (between 8 and 10 gallons), the difference could have been caused by either not allowing the fuel to settle during fueling, and/or the operational use of the airplane. Ultimately, the fuel supply was likely completely exhausted during the flight, which resulted in the subsequent loss of power to both engines. Given the circumstances of the accident, the effects from the right seat pilot’s use of cetirizine and the identified ethanol in the left seat pilot, which was likely from sources other than ingestion, did not contribute to this accident. Probable Cause and Findings The National Transportation Safety Board determines the probable cause(s) of this accident to be: A total loss of engine power due to fuel exhaustion. Contributing to the fuel exhaustion was the fatigue fracture of an electrical wire in the tank unit or fuel transmitter, which likely resulted in an inaccurate fuel quantity indication. Findings Aircraft Fuel - Fluid level Aircraft Fuel quantity sensor - Fatigue/wear/corrosion Page 2 of 12 ERA20LA297 Factual Information History of Flight Enroute-cruise Fuel exhaustion (Defining event) Emergency descent Off-field or emergency landing Landing Collision with terr/obj (non-CFIT) On August 28, 2020, about 0902 eastern daylight time, an Aero Commander 500-S, N900DT, was destroyed when it impacted a building near Pembroke Park, Florida. The commercial pilot and airline transport pilot were fatally injured. The airplane was operated as a Title 14 Code of Federal Regulations (CFR) Part 91 familiarization flight. The purpose of the flight was for the right-seat pilot, who was pilot
~~~~

#### SEN-019 (sensors; label now CAUSE; read as: report text, read by excerpt)

- failed: Hot leg RTD | Connection embrittlement -> RTD failed
- report: NRC LER 86-005-00, 1986, USA
- words in the row: failed (due to connection embrittlement)
- address: https://www.nrc.gov/docs/ML2014/ML20141E705.pdf
- what hid it: READ, SILENT

```text
1  VOID ==> connection turns brittle
     VOID, LOOKED: what was read names nothing
2  connection turns brittle ==> PART: temperature detector fails
     SHOWN, WORDS HELD: report_phrase in the row
3  PART: temperature detector fails ==> accident monitoring cannot be used
     SHOWN, WORDS HELD: report: "This in turn rendered the B Train of hot leg temperature Accident Monitoring inoperable"
```

#### SEN-023 (sensors; label now CAUSE; read as: report text, read by excerpt)

- failed: Pressure transducer (Druck PDCR 130/W/C) | Silicone fill oil reacted with the oxidiser -> transducer exploded
- report: NASA LLIS 1380, 2003, USA
- words in the row: a pressure transducer catastrophically failed in an explosion
- address: https://llis.nasa.gov/lesson/1380
- what hid it: ABSENCE: the maker's sheet does not say there is oil inside, let alone which oil

```text
1  make: its fill oil reacts with the oxidiser it was used in ==> shock-sensitive compounds form
     SHOWN, WORDS HELD: report: "reacts in a non-violent fashion with NTO to form nitro-substituted phenols, which tend to be shock and friction sensitive"
2  shock-sensitive compounds form ==> PART: pressure transducer explodes
     SHOWN, WORDS HELD: report: "Impact from the IPOV inlet pressure cycle detonates the dinitrophenol"
3  input: pressure pulses ==> PART: pressure transducer explodes
     SHOWN, WORDS HELD: report: "would appear to be a likely cause of detonating the dinitrophenol"
4  PART: pressure transducer explodes ==> oxidiser let into the test cell
     SHOWN, WORDS HELD: report: "catastrophically failed in an explosion and released NTO into the test cell"
```

#### SEN-033 (sensors; label now CAUSE; read as: whole report)

- failed: Front airbag crash sensor (frame rail) | Corrosion (road salt) -> crash sensor failure
- report: NHTSA ODI RQ09-003, 2009, USA
- words in the row: cracking, leaking, corroding and becoming inoperative in the Salt Belt
- address: https://static.nhtsa.gov/odi/rcl/2010/RCDNN-10V008-6662.pdf
- what hid it: PERFECT READING: the later sensor version did well in lab tests and early warranty counts, then its failure rate climbed

```text
1  VOID ==> housing cracks
     VOID, LOOKED: what was read names nothing
2  housing cracks ==> water: water and salt get in
     SHOWN, WORDS HELD: report: "may crack under certain environmental conditions and allow water to enter into the sensor"
3  water: water and salt get in ==> PART: crash sensor stops working
     SHOWN, WORDS HELD: report: "This can cause the sensor to become inoperative"
4  PART: crash sensor stops working ==> warning light comes on
     SHOWN, WORDS HELD: report: "and illuminate the airbag warning light"
```

Report text, cut by script (7841 characters in the whole report):

~~~~text
onduct the actions described above. A report containing relevant infonnation is attached. Sirr/el;, /) ;1~// dJIM~ [name] Enclosure: InfQnnation Report for Chrysler CSN 138 cc: K.C. DeMeter, NHTSA PAGE 07/07 REG AFFAIFS 01/07/2010 16;07 248-57E,-7'328 INFOR1\IATION REPORT FOR CHRYSLER GROUP LLC CSN J38 Page 2 • The UFSs molded with Ultradur material and brass bushings which were in production for the 2005 MY subject minivans thru. early February 2005. This version of UFS was subject to cracking, leaking, corroding and becoming inoperative in the Salt Belt. • UFSs are au.xiliary crash detection sensors that provide input to the occupant restraint controller (ORC). The ORC houses the primary crash sensor which remains functional without UFS input (but an airbag warning light will illuminate). • On March 29, 2007 NHSTA agreed to close EA06-003 (upgraded from PE05-061), contingent on the proposed field actions. without the detennination that a safety defect existed in the UFSs molded with Ultradur material and brass bushings. • At the time of G09 / X 16 launch, the subsequent UFS version which had been in production until April 2006 and was molded with Ultradur and steel bushings. exhibited relatively lower warranty rates and demonstrated significantly better results in environmental testing. • In April 2006~ Chrysler introduced a third version of UPS into production which superceded the previous version, These UFSs, which were of a redesigned shape and molded with DuPont Crastin material and steel bushings, were also used as a remedy for Chrysler actions 009 and X16, • Since the opening ofRQ09-003, investigation revealed that: o The warranty rates in the Salt Be]t for UFSs molded with Ultradur material and steel bushings had climbed such that the projected fallout would reach 29% in 15 years. o The warranty rates in the non-salt belt and for UFSs molded with Crastin material and steel bushings in all regions are low. • There are no

[...]

Country I steel bushings, I I \ originally sold in or currently I !registered in 20 I salt belt states I J plus DC, KY, \ I '" NO SD UT ~E,KS andAK I Estimated percentage containing issue: 29% (Estimated over 15 year life) The name, address and telephone Dumber of the supplier who manufactured the subject components: Robert Bosch Corporation 38000 Hill Tech Drive Farmington Hills, MI 48331 [phone] Description of Condition: Chrysler has detennined. that the supplemental front crash sensors may crack under certain envirorunental conditions and allow water to enter into the sensor. This can cause the sensor to become inoperative and illuminate the airbag warning light. These sensors were added to enhance the perfonnance of the airbag system in certain frontal crashes. The following chronology of events led to the Chrysler planned CSN J38: • In July of 2009 NHTSA opened RQ09·003. a query on the scope of Chrysler Customer Satisfaction Notification (CSN) G09 I extended warranty X16 (NHTSA Campaign ID 07Vl92000) based on 45 customer complaints of airbag warning lamp illumination as a result of inoperative UFSs. • G09 was a CSN launched in July 2007 for the replacement of UFSs molded with Ultradur material and brass bushings on 2005 MY subject (EA06-003) minivans in areas of the U.S. subject to road salt and colder climates ("Salt Belt") • X16 was an extended
~~~~

#### CON-005 (connectors; label now CAUSE; read as: whole report)

- failed: Power input connector pins (J4, CCU motherboard) | Pins blackened and melted -> fire
- report: NTSB ATL99IA015, 1998, USA
- words in the row: The power input connector pins (connector J4) associated with the damaged roller were observed to be blackened and melted.
- address: https://data.ntsb.gov/carol-repgen/api/Aviation/ReportMain/GenerateNewestReport/45292/pdf
- what hid it: ABSENCE: the crew changed, and the new one did not know the plug was on the floor

```text
1  install: a roller was removed and its live plug left on the floor ==> cargo cuts its wires
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
2  cargo cuts its wires ==> excess current
     SHOWN, WORDS HELD: report: "the wiring damage created an excessive electrical current"
3  excess current ==> PART: connector pins J4 vaporize
     SHOWN, WORDS HELD: report: "that vaporized several electrical pins inside the CCU"
4  guard: the breaker was left closed ==> excess current
     SHOWN, WORDS HELD: report: "Contributing to the severity of the incident was the failure of the mechanic to safety the circuit breaker"
5  PART: connector pins J4 vaporize ==> insulation blanket burns, cargo bin fire
     SHOWN, WORDS HELD: report: "overheating that was aligned with the damaged connector pins"
```

Report text, cut by script (14539 characters in the whole report):

~~~~text
wered rollers from the cargo compartment and did not have the McDonnell Douglas MD-11 Maintenance Manual in his possession at the time. The mechanic, did not open the circuit breaker for the cargo control unit (CCU) that controls the operation of the powered rollers, nor did he tag the system out of service as stipulated in the McDonnell Douglas MD-11 Maintenance Manual. While the mechanic was away from the airplane obtaining a new powered roller, the airport customer service had a crew change. The new crew, unaware that the powered roller cannon plug had been left on the floor of the cargo compartment, began loading cargo bins. The cannon plug was run over and its connecting wires cut by the cargo bins. A Delta technician started the airplane's auxiliary power unit (APU) to provide electrical power to the airplane. Other Delta technicians who were servicing the cabin observed smoke and 4 to 6 inch flames behind a floor vent of the main passenger cabin at row 12. The fire was subsequently extinguished. Probable Cause and Findings The National Transportation Safety Board determines the probable cause(s) of this incident to be: Failure of the Company's maintenance personnel to follow the aircraft's maintenance manual which resulted in a cargo bin fire. Contributing to the severity of the incident was the failure of the mechanic to safety the circuit breaker, and the cut/severed electrical wiring. Page 1 of 8 Findings Occurrence #1: AIRFRAME/COMPONENT/SYSTEM FAILURE/MALFUNCTION Phase of Operation: STANDING - ENGINE(S) NOT OPERATING Findings 1. MISC EQPT/FURNISHINGS - FAILURE,TOTAL ---------- Occurrence #2: FIRE Phase of Operation: STANDING - ENGINE(S) NOT OPERATING Findings 2. (C) MAINTENANCE,SERVICE OF AIRCRAFT/EQUIPMENT - NOT COMPLIED WITH - COMPANY MAINTENANCE PERSONNEL 3. (C) ELECTRICAL SYSTEM,CIRCUIT BREAKER - NOT SAFETIED 4. (C) ELECTRICAL SYSTEM,ELECTRIC WIRING - CUT/SEVERED Page 2 of 8 ATL99IA015 Factual Information On November 11, 1998, about 2100 eastern standard time, a McDonnell Douglas MD-11, N811D

[...]

r input connector pins, as problems had been previously identified with the original CCU motherboard electrical pins due to their undersized diameters and the use of a copper alloy that had higher resistance than desired. The installed CCU was of a configuration that was known to be susceptible to damage when exposed to short circuits. The examination of the failed CCU indicated that the damage was consistent with the circuit location observed in the wire harness for the damaged powered roller. The power input connector pins (connector J4) associated with the damaged roller were observed to be blackened and melted. The CCU back plate installed in contact with the burned metalized mylar insulation blanket displayed heavy sooting and evidence of overheating that was aligned with the damaged connector pins. The damaged insulation blanket exhibited the maximum scorching damage at its contact point with the area of scorching on the CCU back plate. The examination of the CCU revealed that the wiring damage created an excessive electrical current that vaporized several electrical pins inside the CCU. The pins are designed to distribute electrical power from the airplane's 115-volt AC ground power bus to the CCU's printed circuit motherboard assembly, but were not capable of sufficiently conducting the excessive current spike. Failure of the pins allowed hot gases to escape the back cover of the CCU and ignite the adjacent mylar insulation blanket. Following the examination of the CCU, a discussion was held among the Lucas Aerospace Cargo Systems, Boeing Aircraft, Delta Air Lines, and Safety Board investigators. It was noted that there had been similar short circuit events that resulted in a similarly damaged CCU, even with the upgraded configuration. In its engineering report, Lucas st
~~~~

#### CON-028 (connectors; label now CAUSE; read as: whole report)

- failed: 12 V inverter connector / harness terminal | Corrosion -> terminal break -> loss of motive power
- report: NHTSA WRD-23, 2023, USA
- words in the row: The harness terminal that supplies low-voltage power from the converter to the 12V battery may corrode, and over time, could cause the terminal to break.
- address: https://static.nhtsa.gov/odi/tsbs/2023/MC-10235305-0001.pdf
- what hid it: READ, SILENT

```text
1  VOID ==> terminal corrodes
     VOID, LOOKED: what was read names nothing
2  terminal corrodes ==> PART: terminal breaks
     SHOWN, WORDS HELD: report_phrase in the row
3  PART: terminal breaks ==> 12 V battery stops charging
     SHOWN, WORDS HELD: report: "If the terminal breaks, the 12V battery may not recharge"
4  12 V battery stops charging ==> car loses drive
     SHOWN, WORDS HELD: report: "the vehicle may experience a loss of motive power"
```

Report text, cut by script (6979 characters in the whole report):

~~~~text
e notified of this safety recall with an interim notification letter by first class mail on April 14, 2023. Once all retailers have completed the required training, the status of the affected VINs will be changed to ‘Open’ to allow repairs to begin. Retailers will then be notified of the owner renotification schedule. BACKGROUND Subaru of America, Inc. (Subaru) is initiating a new safety recall for certain 2019-2022 model year Crosstrek Hybrid vehicles. Description of the Defect and Safety Risk The harness terminal that supplies low-voltage power from the converter to the 12V battery may corrode, and over time, could cause the terminal to break. If the terminal breaks, the 12V battery may not recharge as a result of this condition. If the harness terminal breaks and the 12V battery is unable to recharge, the vehicle may experience a loss of motive power, increasing the risk of a crash. Remedy For all affected vehicles, Subaru will replace the converter terminal mounting bracket with a new bracket with improved isolation. If there is no corrosion found on the terminals of the 12V output harness, a protective rubber cap will be installed on the terminals. If corrosion is found on the terminals, Subaru dealers will replace the 12V output harness, including the terminals, with a new one. Affected Vehicles A total of 8,413 U.S. Crosstrek Hybrid vehicles will be affected by this recall, as listed below: Model Year Carline Production Date Range 2019-2022 Crosstrek Hybrid November 16, 2018 – April 8, 2022 Not all vehicles in the production range l
~~~~

#### STO-024 (storage; label now CAUSE; read as: whole report)

- failed: eMMC (8 GB NAND flash) - ODI investigation | Expected life of 3,000 P/E cycles reached in 5-6 years
- report: NHTSA ODI EA20-003, 2020, USA
- words in the row: the expected usage life rating for the 8GB eMMC NAND flash memory device is approximately 3,000 "P/E" or Program-Erase cycles
- address: https://static.nhtsa.gov/odi/inv/2020/INCLA-EA20003-11955.pdf
- what hid it: READ, SILENT

```text
1  load: writes reached about 3,000 cycles in 5 to 6 years ==> PART: flash memory wears out
     SHOWN, WORDS HELD: report: "At a daily cycle usage rate of 1.4 per block, accumulation of 3,000 P/E cycles would take only 5-6 years"
2  PART: flash memory wears out ==> media control unit fails
     SHOWN, WORDS HELD: report: "no longer be operational, leading to a failure of the media control unit"
```

Report text, cut by script (5198 characters in the whole report):

~~~~text
-035. Summary: Investigation: EA20003 Close Resume Page 1 of 2 On November 20, 2020, the Office of Defects Investigation (ODI) opened Engineering Analysis (EA) 20-003 to investigate incidents of media control unit (MCU) failures resulting in loss of rearview camera in model year (MY) 2012-18 Tesla Model S and model year (MY) 2016-2018 Tesla Model X vehicles equipped with the NVIDIA Tegra 3 processor with an integrated 8GB eMMC NAND flash memory device. During its investigation, ODI learned that the expected usage life rating for the 8GB eMMC NAND flash memory device is approximately 3,000 “P/E” or Program-Erase cycles, after which the eMMC NAND flash memory device would become fully consumed and no longer be operational, leading to a failure of the media control unit (MCU). At a daily cycle usage rate of 1.4 per block, accumulation of 3,000 P/E cycles would take only 5-6 years. Historically, the expected life of a vehicle generally far exceeds 5-6 years of service. ODI believes that a 5- or 6-year life expectancy for a component integral to providing the driver with safety functions is insufficient. During our review of the data, Tesla provided confirmation that all units will inevitably fail given the memory device’s finite storage capacity. Tesla provided its own statistical model showing the number of projected weekly MCU repairs from 2020 to 2028, estimating that replacement rates for MCU failures will peak in early 2022 and gradually decline until (near) full part turnover has been accomplished in 2028. According to Tesla, for s
~~~~

#### STO-027 (storage; label now CAUSE; read as: whole report)

- failed: Micro SD card (dashcam) | Insufficient write/read speed -> dashcam not working
- report: NHTSA TSB MC-11039287, 2026, USA
- words in the row: Micro SD cards with insufficient write and read speed are not supported and therefore prevent the dashcam from working properly.
- address: https://static.nhtsa.gov/odi/tsbs/2026/MC-11039287-0001.pdf
- what hid it: NOT ASKED

```text
1  install: a card too slow for the camera ==> PART: camera cannot write fast enough
     SHOWN, WORDS HELD: report_phrase in the row
2  PART: camera cannot write fast enough ==> dash camera does not work properly
     SHOWN, WORDS HELD: report_phrase in the row
```

#### IND-002 (inductors; label now CAUSE; read as: whole report)

- failed: Ignition charging coils (stator assembly) | Foreign object damage -> coils inoperative -> loss of engine power
- report: NTSB WPR20LA116, 2020, USA
- words in the row: Testing of the charging coils determined they were inoperative, likely due to the foreign object damage. The failure of both ignition charging coils would result in the loss of engine power.
- address: https://data.ntsb.gov/carol-repgen/api/Aviation/ReportMain/GenerateNewestReport/101133/pdf
- what hid it: READ, SILENT

```text
1  dirt: struck by a foreign object, source not found ==> PART: ignition charging coils stop working
     SHOWN, WORDS HELD: report: "inoperative, likely due to the foreign object damage"
2  PART: ignition charging coils stop working ==> engine stops
     SHOWN, WORDS HELD: report: "A total loss of engine power due to the failure of the ignition system as a result of foreign object damage"
```

Report text, cut by script (8803 characters in the whole report):

~~~~text
ation - Personal Analysis Shortly after takeoff on a local flight, about 250 ft above ground level, the airplane’s engine abruptly lost power. The pilot attempted to land on the remaining runway but landed long and touched down in a field. During the landing sequence, the airplane bounced, which resulted in the collapse of the landing gear and the airplane skidding to a stop. Examination of the engine revealed damage to the ignition system’s charging coils consistent with foreign object damage. Testing of the charging coils determined they were inoperative, likely due to the foreign object damage. The failure of both ignition charging coils would result in the loss of engine power. The source of the foreign object damage could not be determined. No other anomalies were noted. Probable Cause and Findings The National Transportation Safety Board determines the probable cause(s) of this accident to be: A total loss of engine power due to the failure of the ignition system as a result of foreign object damage. Page 1 of 6 Findings Aircraft (general) - Damaged/degraded Aircraft (general) - Failure Page 2 of 6 WPR20LA116 Factual Information History of Flight Initial climb Loss of engine power (total) (Defining event) On March 28, 2020, about 1447 mountain daylight time, a TL Ultralight SRO Stingsport airplane, N7997N, was substantially damaged when it was involved in an accident at the General Dick Stout Field Airport (1L8), Hurricane, Utah. The commercial pilot and passenger were not injured. The airplane was operated as a Title 14 Code of Federal Regulations Part 91, personal flight. According to the pilot, shortly after takeoff and about 250 ft above ground level, the engine abruptly lost power. The pilot attempted to land on the remaining runway but was unable an
~~~~

#### IND-008 (inductors; label now CAUSE; read as: report text, read by excerpt)

- failed: Transformer 2T (rod drive MG set voltage regulator) | Surge suppressor in the voltage regulator failed -> transformer overloaded -> windings burned and faulted -> reactor trip
- report: NRC LER 03-002-00, 2003, USA
- words in the row: Overloading transformer 2T caused it to burn, melt and eventually fault the primary windings
- address: https://www.nrc.gov/docs/ML0326/ML032671065.pdf
- what hid it: PERFECT READING: the panel meters read the loads as balanced while extra current ran between the two sets and wore the parts

```text
1  VOID ==> surge suppressor in the voltage regulator fails
     VOID, LOOKED: what was read names nothing
2  surge suppressor in the voltage regulator fails ==> input: high current drawn by the voltage regulator
     SHOWN, WORDS HELD: report: "This failure caused the voltage regulator to draw high current from transformer 2T"
3  input: high current drawn by the voltage regulator ==> PART: transformer 2T burns and faults
     SHOWN, WORDS HELD: report_phrase in the row
4  PART: transformer 2T burns and faults ==> fault on the rod drive bus
     SHOWN, WORDS HELD: report: "causing a fault on the 260VAC bus supplying the Control Rod Drive Mechanisms"
5  fault on the rod drive bus ==> reactor trips
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
```

#### ELM-007 (electromechanical; label now CAUSE; read as: report text, read by excerpt)

- failed: Relay FC-446X (low flow logic) | Tarnish build-up on contact -> reactor trip
- report: NRC LER 87-012-00, 1987, USA
- words in the row: The relay for Loop 4, Channel III was found to be faulty due to tarnish build-up on a relay contact.
- address: https://www.nrc.gov/docs/ML1004/ML100490596.pdf
- what hid it: READ, SILENT

```text
1  VOID ==> tarnish builds up on the contact
     VOID, LOOKED: what was read names nothing
2  tarnish builds up on the contact ==> PART: relay contact drops voltage
     SHOWN, WORDS HELD: report_phrase in the row
3  PART: relay contact drops voltage ==> output relay lets go
     SHOWN, WORDS HELD: report: "a voltage drop across the contacts resulting in an output voltage insufficient to 'hold in' matrix output relay"
4  output relay lets go ==> reactor trips
     SHOWN, READ EARLIER: read in the report 2026-12-24, words not kept
```

#### SW-002 (software; label now CAUSE; read as: whole report)

- failed: Autonomous flight control software (UAS) | Software error -> unanticipated takeoff-abort mode
- report: NTSB DCA25LA174, 2025, USA
- words in the row: The flight control system's unanticipated transition to takeoff abort mode due to a software error in the autonomous flight control system
- address: https://data.ntsb.gov/carol-repgen/api/Aviation/ReportMain/GenerateNewestReport/199962/pdf
- what hid it: READ, SILENT

```text
1  make: software error, not further described ==> PART: software goes into takeoff abort mode
     SHOWN, WORDS HELD: report_phrase in the row
2  PART: software goes into takeoff abort mode ==> throttle cut too early
     SHOWN, WORDS HELD: report: "which resulted in a premature throttle reduction and hard landing"
3  throttle cut too early ==> hard landing
     SHOWN, WORDS HELD: report: "which resulted in a premature throttle reduction and hard landing"
```

Report text, cut by script (7128 characters in the whole report):

~~~~text
rcraft then descended and landed abruptly on the dirt runway. The impact resulted in partial separation of the forward fuselage at the wing leading edge and buckling of the aft fuselage on the right side beneath the wing trailing edge. After the accident, the operator discovered an error in the autonomous software that resulted in the unintended behavior of the airplane. Probable Cause and Findings The National Transportation Safety Board determines the probable cause(s) of this accident to be: The flight control system’s unanticipated transition to takeoff abort mode due to a software error in the autonomous flight control system, which resulted in a premature throttle reduction and hard landing. Page 2 of 6 DCA25LA174 Findings Aircraft (general) - Design Page 3 of 6 DCA25LA174 Factual Information History of Flight Initial climb Flight control sys malf/fail (Defining event) [pilot block left out] 
~~~~

#### SW-012 (software; label now CAUSE; read as: whole report)

- failed: Battery Energy Control Module microprocessor OS | Microprocessor operating system fault -> reset -> HV contactors open
- report: NHTSA 21V-109, 2021, USA
- words in the row: A fault in the Battery Energy Control Module (BECM) micro-processor operating system causing a BECM micro-processor reset.
- address: https://static.nhtsa.gov/odi/rcl/2021/RCLRPT-21V109-1105.PDF
- what hid it: ABSENCE: the high voltage system can drop out while driving with no warning first

```text
1  make: fault in its operating system ==> PART: battery module processor resets
     SHOWN, WORDS HELD: report_phrase in the row
2  PART: battery module processor resets ==> high voltage contactors open
     SHOWN, WORDS HELD: report: "may cause the High Voltage contactors to open during driving"
3  high voltage contactors open ==> drive power lost
     SHOWN, WORDS HELD: report: "Worst case scenario is loss of propulsion during driving"
```

Report text, cut by script (4255 characters in the whole report):

~~~~text
n : Manufacturer Name : Volvo Car USA, LLC Number of potentially involved : 2,278 Address : 270 Three Point Drive Estimated percentage with defect : 100 % Ridgeville SC 29472 Company phone : [phone] Vehicle Information : Vehicle 1 : 2021-2022 VOLVO XC40 Recharge Vehicle Type : LIGHT VEHICLES Body Style : SUV Power Train : HYBRID ELECTRIC Descriptive Information : Concerned vehicles were certain 2021-2022 XC40 Recharge from start of production to new software introduction February 24, 2021. A fault in the Battery Energy Control Module (BECM) micro-processor operating system causing a BECM micro-processor reset. Supplier’s responsibility due to BECM software with a faulty micro-processor operating system. Volvo Cars centrally has not received any reports alleging injuries, fatalities, or crashes related to this condition. Production END Date should be 02/19/2021 NHTSA system would not accept use of date 02/19/2021 Production Dates : MAR 13, 2020 - FEB 18, 2021 VIN Range 1 : Begin : YV1XZEDVEM2390187 End : LYVXZEDAENL640019 ✔ Not sequential Description of Defect : Description of the Defect : Volvo Cars investigations have identified that there is a risk that a micro- processor reset in the Battery Energy Control Module (BECM) may cause the High Voltage contactors to open during driving. FMVSS 1 : NR FMVSS 2 : NR Description of the Safety Risk : In a worst-case scenario during driving, without any initial warning, there may be a risk that the high voltage system gets unintentionally disconnected. Worst case scenario is loss of propulsion during driving leading to increased risk of crash and injury. Full steering and brake capability remain. Volvo Cars centrally has not received any reports alleging injuries, fatalities, or crashes related to this condition. The information contained in this report was submitted pursuant to 49 CFR §573 Part 573 Safety Recall Report 21V-109 Page 2 Description of the Cause : A fault in the BECM micro-processor operating system causing a BECM micro- processor reset. Supplier responsibility. Identification of Any Warning Worst case scenario is loss of propulsion during driving. Full steering and that can Occur : brake capability remain. Involved Components : Component Name 1 : BECM software with updated micro-processor operati Component Description : BECM software with updated micro-processor operating system Component Part Number : NR Supplier Identification : Component Manufacturer Name : Lear Automatic Electronics Address : No 5 Building, No. 509, Renging RD Shanghai Foreign States 201201 Country : China Chronology : 02-19-2021 Condition considered as Critical by CCMT (Critical Concern Management Team); 02-24-2021 Field Action decision by Volvo Car Corporation; 02-24-2021 Implementation date ; A. Condition detected by? (market VR**, internal, inspection,
~~~~

#### SW-015 (software; label now CAUSE; read as: part of the report)

- failed: Digital feedwater control test software (PLC) | Programming error -> unintended step changes -> manual scram
- report: NRC LER 96-004-00, 1996, USA
- words in the row: The cause of the event was determined to be a manufacturer's programming error in the DFW system testing software which was later corrected.
- address: https://www.nrc.gov/docs/ML1729/ML17292A380.pdf
- what hid it: NOT ASKED

```text
1  make: manufacturer's programming error ==> PART: test software steps the water level by itself
     SHOWN, WORDS HELD: report_phrase in the row
2  PART: test software steps the water level by itself ==> water level swings, reactor stopped by hand
     SHOWN, WORDS HELD: report: "plant was manually scrammed by control room personnel due to reactor water level transient"
```

#### CAP-022 (capacitors; label now CAUSE; read as: whole report)

- failed: Polypropylene (self-healing) capacitor | Excess current -> bulging, discoloration
- report: BSEE Safety Alert 466, 2023, USA (offshore)
- words in the row: Self-healing polypropylene capacitors located in the inverter section of the UPS were exposed to excessive current, which caused the capacitors to fail resulting in bulging and discoloration.
- address: https://www.bsee.gov/sites/bsee.gov/files/2023-07/BSEE%20Safety%20Alert%20%20466%20-%20Lack%20of%20Uninterruptible%20Power%20Supply.pdf
- what hid it: ABSENCE: incident 3: the inverter in the backup supply had failed and nobody noticed; the voltage indicator had failed too

```text
1  load: excess current (incident 1) ==> PART: capacitors in the backup supply fail
     SHOWN, WORDS HELD: report_phrase in the row
2  heat: clogged air filters limited the air flow (incident 3) ==> PART: capacitors in the backup supply fail
     SHOWN, WORDS HELD: report: "limiting air flow, and causing exposure to excessive heat ... started to evaporate the solution inside the capacitor"
3  PART: capacitors in the backup supply fail ==> bulging and discoloration
     SHOWN, WORDS HELD: report_phrase in the row
```

Report text, cut by script (8480 characters in the whole report):

~~~~text
dent 3: UPS Failure Due to Overcharging During an incident on an offshore production facility, a full evacuation of personnel was necessary due to an extended electrical power loss. This incident shed light on critical issues with the offshore facility’s UPS system, specifically with UPS system B, as UPS system A was undergoing a replacement project at the time. In this incident, the facility was relying on emergency power supplied by UPS system B. However, despite being in static bypass mode2, the inverter of UPS B had failed. Unfortunately, this failure went unnoticed, and the rectifier3 of UPS B continued to charge batteries at an elevated voltage. The elevated voltage was a direct consequence of the failure of the voltage indicator, which failed to trip the emergency circuit breaker and stop the power supply. This oversight resulted in the batteries being subjected to overcharging, leading to their failure and subsequent loss of power supplied from UPS B. The failure of UPS B compromised the availability of backup power, which is crucial for maintaining critical operations and ensuring personnel safety on the offshore production facility. Without a reliable backup power source, the facility could face difficulties in maintaining vital systems, suc

[...]

systems and maintenance guidelines did not provide adequate information to allow the continued safe and reliable operation of the industrial UPS systems. Specifically, the operating and maintenance instructions did not direct the needed replacement of all relevant components within the UPS system with parts time-limited to less than the design life. Some component examples are batteries, filter capacitors, cooling fans, internal random access memory batteries, power cards, and control cards. • Self-healing polypropylene capacitors located in the inverter section of the UPS were exposed to excessive current, which caused the capacitors to fail resulting in bulging and discoloration. (Incident 1) • The lack of updated hardcopy electrical drawings caused confusion and impacted the ability of technicians to address issues quickly and accurately. (Incident 2) • The UPS system had clogged air filters, limiting air flow, and causing exposure to excessive heat. The excess heat eventually started to evaporate the solution inside the capacitor, which produced unsafe pressure causing the capacitor to fail. (Incident 3) Therefore, BSEE recommends operators and contractors consider: • Conducting training sessions and raising awareness among personnel regarding emergency response protocols, including the appropriate actions to take during power loss events and communication system failures. • Evaluating the feasibility of introducing redundancy measures to critical systems, such as backup power generation and uninterruptable power supply, to minimize the risk of future disruptions. • Evaluating communication and control s
~~~~

#### CAP-023 (capacitors; label now CAUSE; read as: report text, read by excerpt)

- failed: Aluminum electrolytic (Sprague TE1302) | Dry-out -> open / high ESR
- report: NRC Part 21 1999-091, 1999, USA
- words in the row: drying of the electrolyte which results in increasing equivalent series resistance (ESR)
- address: https://www.nrc.gov/reading-rm/doc-collections/event-status/part21/1999/1999091.html
- what hid it: READ, SILENT

```text
1  make: the seal bead was oversized ==> PART: electrolyte dries out in capacitor C1
     SHOWN, WORDS HELD: report: "manufactured with an end seat bead that was larger than specifications currently allow"
2  PART: electrolyte dries out in capacitor C1 ==> series resistance rises
     SHOWN, WORDS HELD: report_phrase in the row
3  series resistance rises ==> converters cannot be calibrated
     SHOWN, WORDS HELD: report: "The loss of capacitance resulted in the Square Root Converters not being able to be calibrated"
```

## SET 3: 104 rows, by id

Arrows: `matrices/documented_failures_arrows.csv` at the commit, or `python3 tools/failure_arrows.py ID`. Look at the ones marked READ EARLIER.

RES-002, RES-003, RES-006, RES-008, RES-022, RES-025, FBL-002, FBL-004, FBL-006, SEN-004, SEN-009, SEN-012,
SEN-016, SEN-017, SEN-018, SEN-021, SEN-034, SEN-037, CON-011, CON-012, CON-016, CON-018, CON-024, DIO-001,
DIO-002, DIO-003, DIO-004, DIO-008, DIO-009, DIO-012, DIO-017, DIO-024, STO-006, STO-015, STO-017, STO-021,
STO-022, STO-023, IND-009, IND-012, IC-003, IC-004, IC-005, IC-007, IC-010, IC-011, ELM-002, ELM-005,
ELM-012, ELM-015, ELM-021, ELM-028, ELM-030, ROB-002, ROB-003, ROB-005, ROB-006, ROB-008, ROB-023, ROB-025,
ROB-026, ROB-027, ROB-028, ROB-029, ROB-030, ROB-032, ROB-033, SW-001, SW-004, SW-008, SW-017, SW-018,
SW-025, SW-027, TRN-002, TRN-005, TRN-008, TRN-017, CAP-001, CAP-015, CAP-018, CAP-019, CAP-028, CAP-031,
CAP-041, CAP-043, CAP-044, CAP-046, PWR-001, PWR-002, PWR-009, PWR-011, PWR-014, PWR-017, PWR-020, PWR-021,
PWR-027, PWR-028, PWR-032, PWR-043, PWR-046, PWR-050, PWR-053, PWR-054
