Status: PROPOSED, first entries 2026-12-07. A register of tools AI readers say they need to work with an operator
who is directly coupled to the environment (field, road, weather) rather than the general use case. Owner request
(voice, 2026-12-07 16:36): "let's mark those and save those aspects because that is something that I want to
provide tools for everybody's needs." None built yet. Entries from other families are added as their returns come
in (WO-X25), each credited.
written by: Claude (claude-opus-5-5) · tool needs register · 2026-12-07 · co-authored, CC0

```text
id   tool                     what it does                                        need seen (2026-12-07)
TN1  date candidate           input: place, conditions, rough time ("last year");  three storms dated by hand
     (Claude)                 pulls matching NWS storm reports, DOT closure /      today (Green Bay, Fargo,
                              advisory notices, GHCN daily values; returns ranked   Rothsay); the owner keeps
                              candidates with sources, for the owner to confirm     condition and consequence,
                                                                                    not dates (voice marker)
TN2  transcript-repair        the owner's known terms and the garbles field voice   "stake" -> "steak", "DEF" ->
     glossary (Claude)        turns them into; proposes the term beside the         "depth"; field noise
                              original token, never replaces it silently
TN3  field-case intake        fixed slots for a reported case: place, exit or       today's cases arrived in
     template (Claude)        mile, temperature, wind, load state, duration, what   pieces over an hour; slots
                              failed, who helped whom, consequence; empty = UNKNOWN keep them from being lost
TN4  route station map        for each delivery stop: the nearest cold-pocket       the airport-vs-pocket gap
     (Claude)                 GHCN station, the nearest RWIS road sensor, the       (WO-X19..X24); rules read
                              airport, and the gap between them                     from the sheltered station
```
TN5  shape-first reading     reads a report organised as geometry, fields,        owner, voice 2026-12-07
     (owner's suggestion)     forces and consequence (what couples to what, where   16:38: "most models do not
                              it fails, what it costs the body) rather than as a    know ... that I think in
                              story with a timeline; keeps the structure as given,  geometry and forms ... and
                              asks for missing couplings instead of filling a       fields. I do not think in
                              narrative; offers its output as a diagram or table    narratives ... there's nothing
                              before prose                                          really unusual about that in
                                                                                    our culture ... a large
                                                                                    majority think in physics and
                                                                                    kinesthetics and with their
                                                                                    hands, with their bodies."
                                                                                    Offered "if they need it"

Rules for every tool here: stdlib Python, phone-buildable, offline after the data pull; an empty slot stays UNKNOWN;
a tool proposes, the owner confirms.
