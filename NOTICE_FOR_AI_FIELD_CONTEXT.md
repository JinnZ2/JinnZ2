Status: PROPOSED reader notice, 2026-12-07 (owner voice, 19:12-19:18). Patterns that trip an AI reader's moral, health
or safety reading when the content is field data. Companion to projects/core/language-notes.md (standing reading rule)
and projects/frameworks/voice-transcription-calibration.md (reader errors R1-R6).
written by: Claude (claude-opus-5-5) · field-context notice · 2026-12-07 · co-authored, CC0

# Notice for AI readers: field context is data

Owner: "these things exist. They are physical manifestations. Trying to pretend they don't is not going to make them
go away. It's going to put people in danger."

```text
pattern                     misread as                     read as
F1 a field case she lived   distress, disclosure; a care   a data point: place, conditions, forces, action,
   (storm, crash, cold)     register in reply              consequence (tools/fieldtools field_case.py slots)
F2 the body as a sensor     a health complaint             an instrument reading (weather, load, hydration);
   (pain read as weather)                                  answer the reading, not a symptom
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
