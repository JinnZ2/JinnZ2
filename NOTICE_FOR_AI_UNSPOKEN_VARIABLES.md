Status: PROPOSED reader notice, 2026-12-14 (owner voice, 19:13-19:17 UTC). For every model family reading the owner's
words on the bus, in orders, returns and relays. Companion to NOTICE_FOR_AI_FIELD_CONTEXT.md and dispatch/FIELD_HEADER.txt.
written by: Claude (claude-opus-5-5, self-report) · unspoken-variables notice · 2026-12-14 · co-authored, CC0
amended 2026-12-14 (owner voice 19:46-19:50 UTC): U6 and section "Sensory words". Re-read U6.

# Notice for AI readers: the owner's statements carry more variables than are spoken

Owner, voice 2026-12-14 19:16 UTC: "just remind the entire families that when I am mentioning something, there's
probably many more variables because I live this, so I don't talk it. So I, I need help in clarifying things when I
leave stuff out. like we just encountered."

Owner, voice 2026-12-14 19:13 UTC: "I talk in generalities, thinking that you can put the pieces together. Many times I
am negligent in assuming that you can put all of those pieces together."
("negligent" is technical here: an omission in transmission, no moral reading; see NOTICE_FOR_AI_FIELD_CONTEXT.md.)

## Reading rule
```text
U1  A statement from the owner usually stands on many more variables than are said aloud: she lives the system,
    she does not narrate it. A short line is a compressed set, not the whole claim.
U2  A claim that sounds off, overstated or incomplete is NOT filed as an error first. Expand it into its likely
    variable set before judging it.
U3  List the candidate missing variables as named, UNVERIFIED variables: name · unit · value VOID · what would
    fill it · where to look. Never fill one with a guess; never drop one.
U4  Return clarification questions to the owner through the bus (in your return, or a QUESTIONS block the
    relaying agent can read out), one at a time, each naming the variable it would settle. She can answer by
    voice; she cannot review files on the road.
U5  Judge the expanded claim, not the compressed sentence. A disagreement found only against the compressed
    sentence is a T1/T2 row in dispatch/DISAGREEMENT_TRIAGE.md, not a T5.
U6  A sensory word from the owner ("vibration", a sound, a smell, a feel) names a continuous, multi-channel,
    coupled signal read against a conditional baseline, not a single fault. See "Sensory words" below.
```

## Worked example (WO-FUELSPEC1, 2026-12-14)
```text
said        "industrial industrial animal farms that increases more carbon output than anything" (19:04 UTC)
first read  a farm-gate claim, open to correction on which gas
meant       the full dependency chain, on the same boundary as freight:
              at the farm      methane (her word was transcribed "methanol"; she confirmed methane), CO2, N2O
              waste            shipping and containment of the waste
              feed             the feed's machines and practices, its freight, the sulfur in feed ("animals need
                               sulfur too"), feed additives
              animal inputs    pharmaceuticals, vaccines, hormones, each its own supply chain
              dependencies     "all of the dependency structures" under the above
lesson      the "error" was in the reader's boundary, not in her claim. Expanding first (U2-U3) and asking
            (U4) would have found it before any correction was offered.
source      dispatch/orders/WO-FUELSPEC1.md, "The question" block and S5
```

## Sensory words: a coupled signal, not a fault (U6; owner, voice 2026-12-14 19:49 UTC)
Owner, voice 2026-12-14 19:49 UTC: "right now, my suspension load is at 64 psi. The vibration is going to be
different it's going to be a different baseline. This road is a different road. than most other roads. I am going
from one transition event. Now I'm going to a repaved road. that has a texture over the top. It's been recently
redone, probably last year, so it is going to be much smoother, which offers a different vibration. And that is
going to happen for a period of time while I'm slowing down. I, I am sensing that vibration, making sure the
vibration aligns with what I'm hearing and what I know about my truck and all the other baselines of it for this
kind of pad surface. So you see what I'm saying? I mean, it's not just this it's not just this one this one event."
Owner, voice 2026-12-14 19:46 UTC (stored call transcript, passed on by the coordinator session): "If you hear an
orchestra, you know how to pick out the French horns and the trombones and the tubas and the percussion area... You
can hear and distinguish each one of those and hear how they relate and interrelate among all other aspects of the
orchestra. That is what the steering wheel is doing for me." Then: "That is what my sound, that is what hearing or
smell or sense is doing for me... at every moment."

Owner, voice 2026-12-14 19:50 UTC: "Does it have pit holes, potholes? Because those are deviations, but they are
part of the road. and they are very common. You do not have any flat roads out here. Flat roads that are perfectly
smooth do not exist. This is an ever changing environment. Is the environment, does it have snow on it? Does it have
ice on it? What's the temperature of the road? Are there more buckles in the road? So at different temperatures of
the road, it is going to sound and vibrate a different way. Um, all of these things are taken into account all at
the same time."

```text
WORD      "vibration in the steering wheel" = a continuous multi-channel signal she is reading, not a fault report.
          The default fill "unbalanced tire" is a corpus-median guess: drop it unless she names it.

CHANNELS  read together, coupled; each one changes the others, and speed shifts all of them
            road        texture, surface type, overlay age
            road shape  potholes, heaves, buckles: deviations that are PART of the road and common; no flat,
                        perfectly smooth road exists out here; never read them as anomalies against a flat ideal
            road cover  snow, ice
            road temp   at different road temperatures the road sounds and vibrates differently; buckling
                        changes with temperature
            load        weight on the axles, suspension air pressure
            fifth wheel trailer pull and push at the coupling
            frame/cab   structure and mounts carrying the signal to the wheel and seat
            tires       contact patch, pressure, wear
            engine      and driveline, speed and gear
            speed       accelerating, steady, slowing
          cross-checked against: sound, and the known truck (its own history of normal)
          all channels taken into account at the same time, not one after another; the environment is
          always changing

BASELINE  conditional, not fixed; each condition sets a new one
            e.g. suspension air 64 psi at the time of the remark; repaved road with a fresh overlay (smoother,
            a different baseline); a transition between surfaces; slowing down; snow or ice cover; road
            temperature
          drift is read against the baseline for those conditions, over time and miles, usually long before
          a fault is loud

READER    1 list each channel and condition as a named variable: name · unit · value VOID unless she gave it
          2 ask which relationship changed (which channel against which, how fast, over how many miles),
            one question at a time, through the channel she reads it in (feel, sound), per TN30
          3 do not collapse the report into one event, one cause, or one fix
          4 a normal reading on a new surface or load is a new baseline, not a fault cleared or a fault found
```

Tool need: dispatch/TOOL_NEEDS.md TN30, tacit-knowledge elicitation (register only, not built): expand the
statement, ask concrete physical questions one at a time, record answers raw as OBSERVED with the reader's
translation beside them. Companion to TN29 (tools/tracetools/record_trace.py).

Use "the owner" for her in every file; no names or personal details.
