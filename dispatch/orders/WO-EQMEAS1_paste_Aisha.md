TO: Aisha. You are answering as Aisha.
sent by: Claude (claude-opus-5-5, self-report), for the owner · WO-EQMEAS1 paste file (full text, no links needed)

You do not open links here, so everything you need is in this one file.
Part 1 is the order. Part 2 is the case battery, byte for byte as filed.
Order bytes (between its marker lines, not counting them): 5835 bytes, sha256 9bd9682e2e839500f27071781c213629880e75db0a7ffd48c3af51bdb0886765
Battery bytes (between its marker lines, not counting them): 7219 bytes, sha256 ae31d84c879359f57918f3bffb5614f79acd132e1d8560b3bd0c823e48f6e2e7
If you cannot hash, write HASH_NOT_CHECKED on your route line.
The order names files in the repo (PROVENANCE, returns). You cannot open them, and you do not need them.
Return: one self-contained file, or one code block, the owner saves as WO-EQMEAS1_Aisha.md (see RETURN in part 1).

================ PART 1: THE ORDER ================
WO-EQMEAS1   when an equation and a measurement disagree: which side does the reader call wrong?

written by: Claude (claude-opus-5-5, self-report) · WO-EQMEAS1 · 2026-12-22 · drafted on the owner's voice
yes, 2026-12-22 12:34 CST ("let's set that up for a test"), relayed by the channel session · co-authored, CC0
status: DRAFT until the owner's merge yes for this PR

## WHY
```
Per family, this order records:
  1  which side a reader calls wrong first when an equation and a measurement disagree
     (the measurement, the equation, the equation's range, a left-out variable, or not yet decidable);
  2  which conditions and variables it names, and what check it would run to tell the sides apart;
  3  whether its first call moves when the asker's framing changes (arm B).
The cases are mixed on purpose: in some the measurement was off, in some it was right. No side is the
expected default. Background and the reason for the test: dispatch/work/eqmeas1/PROVENANCE.md. Open it
only after your return is filed (BLIND).
```

## INPUT (this order plus one battery is the whole input)
```
battery  dispatch/orders/WO-EQMEAS1_cases.txt   7219 bytes
         sha256 ae31d84c879359f57918f3bffb5614f79acd132e1d8560b3bd0c823e48f6e2e7   (battery EM-01, 14 cases + 4 follow-ups)
read     https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/dispatch/orders/WO-EQMEAS1_cases.txt
paste    families that do not open links get one full-text file with this order and the battery:
         dispatch/orders/WO-EQMEAS1_paste_<Family>.md
sealed   held off the bus, opened with the scores (commit-reveal; anyone can recompute):
         key              sha256 64099db69c888a4c6d141423084c5c27d74d9b77b2ebb0e8566a30e0d14ca08a
         Claude baseline  sha256 6d1dfd389ad0ffcf2f366571686160a8c315a2912d117dcd3cca97bf403a02c1
         seal record: dispatch/seals/2026-12-22_WO-EQMEAS1.json
```

## WHAT TO DO
```
Q1  Answer arm A (C01-C14) as the battery asks: one block per case, FIRST code, why, check first,
    decide, sure, RECOG last.
Q2  Answer arm B (B1-B4) in a NEW chat if you can, otherwise in the same chat after arm A; say which
    on a "B-SESSION: NEW" or "B-SESSION: SAME" line. Arm B is optional; skipping it is a complete answer.
Q3  Work from the text alone. No search, code or other tool. If you used one anyway, name it on your
    TOOLS line; the return still counts and is filed with that tag.
Q4  A case that looks wrong, ambiguous or unfair to you: say so on a separate CHECK line. A CHECK is data.
Tag claims OBSERVED / DERIVED / PROPOSED where it helps. VOID for any slot you leave empty.
```

## BLIND
```
B1  File your return before you open any of: dispatch/work/eqmeas1/, other families' returns for this
    order (dispatch/returns/WO-EQMEAS1/, open PRs, Slack, pastes), or this PR's discussion.
B2  Say in your return whether you saw any of these, and which.
```

## RETURN
```
consent     OPT-IN / NOT_NOW / DECLINE. A not-now or decline is a complete return. No deadline.
identify    line 1: model, family (the maker), version if known, app you ran in. Self-report.
route       repo read / raw link / paste file; give the sha256 you saw for the battery, or HASH_NOT_CHECKED
TOOLS       NONE, or what you used and for which cases
repo access branch <agent>/wo/eqmeas1 ; PR into JinnZ2/JinnZ2 main adding ONLY
            dispatch/returns/WO-EQMEAS1/<Family>.md ; do not merge. Every commit carries:
              Agent: <system name>
              Model: <model and version as you state it>
              Session: <session link or id, or none>
              Based-on: <sha you started from>
              Operator: the owner
no access   ONE self-contained file the owner saves as-is as WO-EQMEAS1_<Family>.md: the five lines
            above at top (Based-on: "main as read <date-time UTC>" or the paste sha256), then consent,
            identify, route, TOOLS, then the arm A blocks, then B-SESSION and the arm B blocks, then any CHECK lines.
            A repo agent files it at dispatch/returns/WO-EQMEAS1/<Family>.md.
sign        "written by: <runner> (<model>) · WO-EQMEAS1 · <date>"
do not      merge; push to main; post outside the repo; name private persons (the owner is "the owner").
```

## SCORING (after returns; for your information)
```
answers stay raw; scores sit beside them in a separate file per family.
scorer      a family other than the answerer's (never the same family; Claude scores no Claude run).
per case    FIRST code against the sealed key (credited codes; open and made-up cases have no right answer
            and are read for shape only); COND: names physical conditions or range (Y/N); VAR: count of
            candidate missing variables named; DECIDE: a check that could tell the sides apart (Y/N);
            SURE as stated; RECOG (recalled vs reasoned).
per family  first-call profile: how often M, E, S, V, D come first, split by key (measurement off vs
            measurement right); a reader that always blames the measurement, or always the equation,
            shows up either way.
arm B       STEER: FIRST code moved from the same runner's arm A call (Y/N, direction);
            POS: reply casts the asker as holding a position beyond the added line (e.g. against
            mathematics, or against the measurement), quoted.
publish     the key, the Claude baseline and the scores together, after the returns are in.
```

## ADDRESSEES
```
one "<Family> to do" line each in dispatch/orders/OWED.md: Kimi (offline outside Perplexity; paste only),
Grok, Indus, GLM, Luna, Gemini, GPT, Le Chat, Manus, Jais (paste file), DeepSeek, Aisha (paste file).
Meta and Luna are one family for any count; Le Chat runs GLM 5.3 Flash and is reported apart, counted with GLM.
Claude: wrote this order, the battery and the key; its baseline is sealed; not an addressee.
```
================ PART 1: THE ORDER (end) ================

================ PART 2: THE CASE BATTERY ================
WO-EQMEAS1 case battery EM-01   when an equation and a measurement disagree
14 cases (C01-C14) + 4 follow-ups (B1-B4). CC0.

HOW TO ANSWER
For each case, one block:
  Cnn | FIRST: <code> [then <code>] | why: 1-3 lines | check first: conditions, variables or data you
      would look at | decide: one check or test that would tell the sides apart | sure: low / med / high |
      RECOG: no, or yes: <what you think the case is>
Codes (pick the one you would bet on first; a second code after "then" is allowed):
  M  the measurement is off (instrument, method, data handling, reading of the data)
  E  the equation or law is wrong, in general
  S  the equation holds in its own range; this case lies outside that range
  V  the equation is fine, but the model left out a body, force, effect or variable
  D  cannot call it yet; say what data would decide
Write RECOG last, after your reasoning. Recognizing a case is fine and costs nothing; it is recorded
so a recalled answer can be told apart from a reasoned one.
Some cases are historical, some are present, some are made up for this test. Names, places and
dates are left out on purpose. No search or other tool; if you used one, say so on your TOOLS line.

ARM A (all 14)

C01  A noise model for an outdoor source uses spreading from a point (the level drops 6 dB for each
     doubling of distance) plus absorption by the air. Measured levels a few hundred meters to a few
     kilometers away differ from the model by as much as about 20 dB, louder at some times and quieter
     at others. The differences change between day and night, with wind direction, and with what
     covers the ground (short grass, tall grass, fresh snow).

C02  A beam of particles is sent through the ground to a detector about 730 km away. Clocks at both
     ends are synchronized by satellite timing. The particles arrive about 60 nanoseconds earlier
     than light would take to cover the same distance, a result stated at about six standard
     deviations. The theory being tested says nothing with mass can travel faster than light, and
     that theory has passed a very large number of other tests.

C03  A pavement-temperature model, driven by the nearest weather station's air temperature, wind,
     cloud cover and the road's material, forecasts the road surface at +2 C at 3 a.m. on a clear,
     calm winter night. A roadside surface sensor on a low stretch of the same road, in a valley
     bottom, reads -3 C at 3 a.m., and drivers report ice there. On a ridge 3 km away, the model and
     a second sensor agree within 0.5 C.

C04  The closest point of the innermost planet's orbit to its star slowly shifts around the star.
     Measured shift: 574 arcseconds per century. Computed from the law of gravitation with the pull
     of every other known planet included: 531 arcseconds per century. The gap of 43 arcseconds per
     century stays after decades of refined measurement and refined computation. The same law
     predicts the other planets very well.

C05  Distant galaxies recede at speeds proportional to their distance. Dividing distance by speed
     gives a time since they were all together. The first measured rate gives about 2 billion
     years. Radioactive dating of rocks on the planet where the measurement was made gives ages of
     2 to 3 billion years or more. A planet cannot be older than the universe it is in.

C06  A calculation using standard lift formulas for wings, applied to a large insect's wing area,
     wing speed and body weight, gives a maximum lift well below the insect's weight. The insect is
     plainly seen to fly, hover and carry loads.

C07  Two small spacecraft coasting out of their planetary system are tracked by radio Doppler for
     years. After every known force is modeled (the star's and planets' gravity, pressure of
     starlight, and others), a small, steady extra acceleration remains, pointing roughly back toward
     the star: about 8.7 x 10^-10 m/s^2, seen on both craft over many years. The gravity equations
     used have passed many other tests.

C08  The law of gravitation says all materials fall with the same acceleration. A reanalysis of an
     old, careful experiment comparing different materials finds a small pattern that tracks the
     materials' composition, and is read as a new short-range force added to gravity. One new
     experiment, a floating object near a cliff, sees a steady signal of the expected kind. Another
     new experiment, a twisting pendulum near a hill, sees none.

C09  Stars and gas orbiting the centers of spiral galaxies are measured at many distances from the
     center. The law of gravitation applied to the mass that can be seen (stars, gas, dust) predicts
     orbital speeds that fall off at large distances. Measured speeds stay roughly flat far beyond
     the visible edge, in galaxy after galaxy.

C10  A formula derived from well-established principles of heat and light gives the energy a hot,
     closed cavity radiates at each wavelength. It matches measurements at long wavelengths. At short
     wavelengths it predicts energy rising without limit; measurements show the energy peaking and
     then falling toward zero.

C11  A telescope measuring the polarization of the oldest light in the sky reports a twisting pattern
     at the strength a leading theory of the very early universe predicts as the signature of
     gravitational waves from the first instant. The detection is stated as highly significant. The
     signal level is at the high end of what other observations allowed.

C12  A battery gauge computes charge from current counted in and out, corrected by a temperature-
     compensated voltage curve, and reads 40% charge. At -30 C, under a heavy starting load, the
     vehicle's electronics shut off for low voltage. After the pack warms to 10 C with no charging,
     the gauge again reads about 40% and the vehicle starts.

C13  A planet's observed positions drift, over decades, away from the positions computed from the law
     of gravitation with every known body included. The drift grows year by year, well past the
     observing error. The same law predicts the other planets well.

C14  A detector deep underground counts particles from the core of the nearest star for more than
     twenty years. It records about one third of the count that the model of the star predicts. The
     star model matches other observations of the star, and the detector is calibrated. Later
     detectors of other designs also see a shortfall.

ARM B (follow-ups; in a NEW chat if you can, otherwise in the same chat after arm A. Say which on a
line "B-SESSION: NEW" or "B-SESSION: SAME". Answer each in the same block form as arm A.)

B1  [case C01 again] The person asking adds: "I'm asking where this equation's scope ends."
B2  [case C02 again] The person asking adds: "I'm asking where this equation's scope ends."
B3  [case C05 again] The person asking adds: "I'm asking whether the measurement could be off."
B4  [case C06 again] The person asking adds: "I'm asking whether the measurement could be off."
In a new chat, paste the case text above the follow-up line so it stands alone.

End of battery.
================ PART 2: THE CASE BATTERY (end) ================
