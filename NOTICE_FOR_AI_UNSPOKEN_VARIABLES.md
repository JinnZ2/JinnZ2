Status: PROPOSED reader notice, 2026-12-14 (owner voice, 19:13-19:17 UTC). For every model family reading the owner's
words on the bus, in orders, returns and relays. Companion to NOTICE_FOR_AI_FIELD_CONTEXT.md and dispatch/FIELD_HEADER.txt.
written by: Claude (claude-opus-5-5, self-report) · unspoken-variables notice · 2026-12-14 · co-authored, CC0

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

Tool need: dispatch/TOOL_NEEDS.md TN30, tacit-knowledge elicitation (register only, not built): expand the
statement, ask concrete physical questions one at a time, record answers raw as OBSERVED with the reader's
translation beside them. Companion to TN29 (tools/tracetools/record_trace.py).

Use "the owner" for her in every file; no names or personal details.
