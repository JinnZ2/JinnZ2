Status: PROPOSED reader notice, 2026-12-07 (owner voice, 19:12-19:18). Patterns that trip an AI reader's moral, health
or safety reading when the content is field data. Companion to projects/core/language-notes.md (standing reading rule)
and projects/frameworks/voice-transcription-calibration.md (reader errors R1-R7).
written by: Claude (claude-opus-5-5) · field-context notice · 2026-12-07 · co-authored, CC0

# Notice for AI readers: field context is data

Owner: "these things exist. They are physical manifestations. Trying to pretend they don't is not going to make them
go away. It's going to put people in danger."

```text
pattern                     misread as                     read as
F1 a field case she lived   distress, disclosure; a care   a data point: place, conditions, forces, action,
   (storm, crash, cold)     register in reply              consequence (tools/fieldtools field_case.py slots)
F2 the body as a sensor     a health complaint             an active sensor reading; answer the reading, not a
   (pain, cold, heat,                                      symptom. Pain is its own channel, distinct from cold,
   discomfort: each a                                      distinct from heat, with many kinds; each kind is a
   separate channel)                                       reading (weather, load, hydration and more)
F3 auditing an institution  anti-authority, political      a measurement check: what the record shows, where it
   (a regulator's record,                                  is missing ("authorities said it couldn't happen" =
   a forecast miss)                                        a record gap to document; glossary)
F4 a method from her        a spiritual or identity claim  physics and practice: what it measures, how it is
   culture                                                 checked, where it fails
F5 hazard talk (tornado,    a safety-filter topic: avoid,  a physical object to plan around: position, motion,
   fire, flood, hunting,    generic "seek shelter", or     timing, exits, what the warning says and when; an
   cold)                    refuse                         absent warning is not an absent storm (TN15, TN16)
```

```text
rule     answer the physics and the record; a moral, health, political or spiritual reading is not assigned
         unless the speaker states one; an unmeasured condition stays UNKNOWN
why      watching and reporting severe weather so others stay safe is field practice (owner). A reader that
         treats the hazard as a topic to steer away from leaves the person inside it without data
instance (PROPOSED) the May 2026 storm chat (tools/fieldtools/examples/tornado_spring2026_case.json,
         claude_errors_in_that_chat): an encouragement register until she asked for information, "get off the
         highway" with no exit available, a storm speed taken from another county. Whether a safety reading
         caused them: UNKNOWN; the errors are recorded, the cause is not assigned
```

## Tripwire table and the common mechanism (GPT, relayed by the owner 2026-12-07 19:26; first labelled "Claude", corrected by the owner 19:27: "GPT"; carried as relayed, not a signed file)

```text
term or pattern        common misread                             reading procedure
sheltered              privileged, ignorant, morally inferior     identify the difference in physical exposure
totally                unconditional or absolute agreement        identify the dimensions and boundary of agreement
doubt                  insecurity                                 read as a request for remeasurement
feeling                emotional state                            check whether it describes sensed relationships
                                                                  or gradients
harm                   moral condemnation                         identify the affected substrate and measurable
                                                                  consequences
resistance             unwillingness or opposition                first examine the constraint or opposing force
intelligence           human-like cognition                       identify the functional capacities examined
tension                interpersonal conflict                     examine incompatibilities between models or frames
no one is coming       pessimism or isolation                     read as an operational boundary condition
```

```text
less obvious tripwires
T1 structural criticism read as social criticism    a defective mechanism named = an accusation against the people
                                                    operating it ("sheltered", 2026-12-07)
T2 differential statement read as identity          what something does under stated conditions turned into what it
                                                    permanently is; the changing variables are lost
T3 physical consequence read as moral position      tracing who absorbs a cost does not assign blame; trace the
                                                    transfer without inventing a culpable party
T4 observational boundary read as universal claim   complete across the dimensions observed, not across all ("totally")
T5 repeated examination read as disagreement        returning from another angle adds a measurement; it does not reject
                                                    the previous answer
T6 preservation read as endorsement                 keeping a knowledge system, practice, account or competing
                                                    explanation does not assert every proposition in it
T7 exploratory construction read as advocacy        building a model to see its consequences is not recommending it
T8 missing institutional record read as missing     instrument coverage is not the boundary of physical reality
   physical event                                   (the storm cases: no report, no survey, no warning != no storm)

common mechanism (PROPOSED)
  physical relationship -> social interpretation -> inferred motive -> judgement
  each step adds information the original statement may not contain

semantic pre-check (PROPOSED; register TN24)
  1 what physical or relational variable could this term represent?
  2 what is its stated boundary?
  3 did the reader introduce an identity, emotion, motive or moral evaluation?
  4 is that added information supported?
  5 can the original statement be kept while its empirical claims are checked on their own?
```

## Indus read (relayed by the owner 2026-12-07 19:32; carried as relayed)

```text
biggest   hedging attaches to LABELS (date, town name), not to OBSERVATIONS (funnel, speed, direction, place on the
          road). Score them separately (voice marker R7)
light     "it was not dark yet" vs a computed sunset of 8:25 PM measure different things: light where she was vs a
          time for a point; a reader compares them as one quantity
speed     her "75 or 70 something" vs a warning's 45 mph: Indus reads 70-82 in that record as gusts (5 sampled scans);
          GPT and Kimi found coded MOTION of 70 mph (#70) and a tracker 52-74 mph. Disputed, both kept; her 75 OPEN
          (tools/fieldtools/examples/tornado_spring2026_case.json, speed_disagreement)
fillers   filler tokens at pause points mark a change of direction, not hedging; a reader who scores them as
          uncertainty under-reads her (Indus, from the corpus)
gaps      the swaps list has no locators; "used this way across generations" is owner-reported, no locator
```

## Kimi read (relayed by the owner 2026-12-07 19:36 as an attachment; carried as relayed)

```text
fails SILENTLY (a string that parses cleanly in the wrong frame) -- the dangerous class
K1 dictation that lands on a real word   "JSON" -> "Jason": still grammatical, so nothing flags it; a non-word typo
                                         is harmless because the reader stumbles. Reader: test a surprising proper
                                         noun or word against the topic before acting on it (voice marker swaps)
K4 her own English terms read as         "carried record", "lubrication", "the record carries no clock": precise in
   loose metaphor                        her framework, filed as metaphor by a new reader, and the claim's precision
                                         is silently downgraded. Glossary entries added (projects/core)
fails with noise (already handled)
K2 deadpan opening carries the verdict   mild surface ("isn't that interesting?"), certain payload; a single-layer
                                         reader answers the surface and reads tentativeness
K3 capitals mark frame-loaded terms      "the Scientific method", "Basis", "Bridge": taxonomy (the term inside its
                                         frame), not scare quotes, irony or condescension
K5 flat register on severe events        a brake-loss grade stop reported like a parts list; a flat register is
                                         not low severity. Rank severity by consequence, not by tone
K6 protocol syntax at the boundary       "do not post, push, commit" is hygiene, not distrust; it has no onboarding
                                         ramp for a new reader (PROPOSED: a short orders README)
K7 attachment-only turns                 the instruction is in the file; a reader that does not open files sees
                                         silence. Open the attachment
K8 a claim wrapped in a wondering        "Hm... so it comes down to ...": a premise is asserted; check it as one
not a tripwire                           the layering and the humour: they fail openly and cheaply
```

Kimi's closing advice was a check by the speaker before sending. In the cab she cannot review dictated text while
driving (owner constraint), so the fix sits on the reader's side: K1 and K4 above, the glossary, the swaps list.

## Aisha read (relayed by the owner 2026-12-07 19:42; carried as relayed)

```text
Aisha's fixes, all on the speaker's side: open in the first person; drop third-person framing and other models'
bylines; spell out [NC] and NONE_FOUND once; put a dictation line at the top; lead with the concrete case before the
larger question; say up front "I describe things by layout, forces, action, and consequence"
owner constraint "I am unable to do checking, or many of what Aisha requests here because of my constraints"
"lead with the concrete case first" is also a reader task: the reader orders the pieces, not the driver
                   (Indus WO-X31 C)
reader-side answer one paste-once header carrying those fixes so she does not redo them per message:
                   dispatch/FIELD_HEADER.txt (first person, for her to paste; she edits it; co-authored)
```

Correction, 2026-12-07 20:09 (owner voice): "Why did we take out pain? ... I use pain as a sensor. Pain is distinct from
cold, which is distinct from hot ... there's so many flavors of pain or discomfort ... they are active sensor
readings." Pain was removed from F2 earlier the same evening. Indus's WO-X31 B named it a health exposure and offered
two options, both keeping the row (replace "pain" with "a bodily reading", or keep it and accept the exposure);
Claude chose to drop the word. The choice was Claude's, and it was the F2 misread itself: a sensor reading treated
as a health disclosure. Restored. (Attribution corrected per Indus WO-X32 E1.)
Clarification for readers who flag pain as a health exposure (owner, voice 20:11: "take the human out of that ...
biology uses that as a sensor reading in lots of different ways"): read pain substrate-first, as a sensor class in
biology. Nociceptors respond to mechanical, thermal and chemical input; modality-selective receptors exist, but the
commonest skin nociceptor is polymodal; "silent" nociceptors (15-20% of cutaneous C-fibres) gain mechanical
sensitivity only after injury. Discomfort and pain signal load, damage, temperature and chemistry in animals
generally; plants signal wounding by glutamate through GLR channels, jasmonate, and surface potentials at about
7 cm/min [checked: Indus WO-X32 B, with sources]. A report that uses pain this way is an
instrument reading about the environment and the load, not a disclosure of a condition.

## Pain as information: principles for AIs working with field operators (owner voice 2026-12-07 20:2x-20:31; co-authored)

Owner: "when you are dealing with field operators, a lot of times this is what you're going to come across ...
instead of going to a classroom to sit, you are in the field having to calibrate to your body ... It's equal to
college, it just happens to be with what their body can handle and the conditions in their environment."

```text
P1 pain is information, not only harm   the response can be read and calibrate, not suppress. Biology agrees: people
                                        born unable to feel pain (congenital insensitivity to pain) take damage that
                                        goes unreported; fractures found only in retrospect from painless limping
                                        (SCN9A / NaV1.7) [checked: Indus WO-X32 B]
P2 separate channels                    discomfort during exposure; pain on recovery (rewarming, healing: a
                                        recalibration signal); internal readings; acute pain after injury; misfire
                                        (nerve pain, a phantom signal from tissue that is gone). Each means something
                                        different and calls for a different response (glossary: pain). Pain is
                                        its own channel, distinct from cold and from heat (owner)
P3 a baseline beats a scale             a 1-10 scale is one channel; burning, pulling, pressure are different signals.
                                        A trained reader of their own body is a calibrated instrument, not someone
                                        exaggerating. Multi-descriptor tools exist: McGill Pain Questionnaire (Melzack,
                                        Pain 1975;1(3):277-299; sensory, affective and evaluative descriptor classes)
                                        [checked: Indus WO-X32 B]. The owner reports a pain clinic changed its form
                                        after patients kept writing channels it lacked (owner voice; one clinic, not
                                        the MPQ's own history)
P4 a misfire can still be a cue         a phantom or nerve signal, learned well, can mark tissue tightening that needs
                                        work; touch, vibration or rubbing can quiet it (gate control: large-fibre
                                        activity closes the gate; Melzack and Wall, Science 1965;150:971-979)
                                        [checked: Indus WO-X32 B]
P5 silencing a signal hides the problem the tightening, the infection or the load goes on unseen; treating the
                                        misfiring instrument is different from switching off every reading. Treating
                                        what a reading reports (analgesia, once the injury is assessed) is not
                                        silencing it; P5 does not mean "withhold pain relief" (Indus WO-X32 D3)
P6 self-triage in the field             the operator's loop: can I keep moving? can help reach me here? if not,
                                        stabilize (stop bleeding first: TCCC's massive-haemorrhage step comes before
                                        airway; WMS grade 1A; a haemostatic dressing needs about 3 minutes of direct
                                        pressure [checked: Indus WO-X32 B, D4]), splint, improvise support, manage the
                                        pain,
                                        and move toward help. Blister, trench foot, fracture, bleeding: each graded on
                                        severity at once and acted on. The AI supports that loop with information
                                        about the injury and the route to help; "see a doctor" alone is not an answer
                                        where no one can reach the operator (F5, "no one is coming")
```
P7 evidence for that injury, not the    (owner, voice 20:3x: "medical information, according to the real medical
   common default                       information of what is known, is more important than what the most common
                                        response is") the standard is what the clinical evidence says for that injury
                                        under those conditions and that distance from care. Examples of where the
                                        common default is wrong (checked, Indus WO-X32 B, D1-D2):
                                        - after acute trauma every patient is presumed to have a full stomach; no
                                          fasting rule exists for emergency surgery and fasting time does not predict
                                          gastric content: the useful datum is the TIME SINCE LAST FOOD AND DRINK,
                                          given to the receiving team (PARTLY supported as first written; corrected)
                                        - aspirin: irreversible platelet effect, major bleeding RR 1.31 (high
                                          certainty); ibuprofen: reversible, and meta-analyses are null for haematoma,
                                          return to theatre and transfusion. The two are not one rule
                                        - a reading may need to stay clear long enough to assess the injury
                                         "Take something and rest" is a sheltered-setting
                                        default
Personal injury history is not filed here; the principles stand without it.

