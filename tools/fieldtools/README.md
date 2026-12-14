Status: five tools built and tested (48 tests, stdlib unittest; TN16 road_hazard.py and TN18 pulloffs.py added
2026-12-14, tested on fixtures and the Hwy 2 case, not field-used; Kimi WO-X35 replayed both WO-X33 fixture sets MATCH and its break-the-fixes cases are answered in dispatch/returns/WO-X35-KIMI; WO-X33 adversarial runs: GPT 38 of its 40
fieldtools probes now CORRECT (E08 by GPT's own whitespace recheck); the 2 left, implicit emotion / motive with no
lexicon word, are outside a word-level screen's scope; Indus C-E all but C1 (same class) and D2 (families disagree)): TN3 field-case intake with TN6 structure read-back
(field_case.py), TN1 date candidate with REJECTED state and the pattern record (date_candidate.py), and TN24 semantic
pre-check (precheck.py). Not established: use in the field by the owner; the
date finder ranks events supplied to it and parses GHCN by_station CSV, but does not fetch NWS or DOT records
itself (those sources were BLOCKED from the families' sandboxes; a pull is a separate step). PROPOSED until the
owner and another family have used them.
written by: Claude (claude-opus-5-5) · fieldtools · 2026-12-07 · co-authored, CC0

# fieldtools

Specs: `dispatch/TOOL_NEEDS.md` (TN1, TN3, TN6, TN16, TN18, TN24), with the amendments from WO-X25 (Kimi, Indus, Grok) and
WO-X25-AISHA. Python 3 stdlib only; runs on a phone.

```text
field_case.py  (TN3 + TN6)
  new OUT.json        empty case: free line first, 16 slots, every one UNKNOWN with source / confirmed_by /
                      settle_by; refuses to overwrite
  check CASE.json     blank or dropped slot, 0 with no source, value with no source, recall unconfirmed, record
                      date confirmed by anyone but the owner -> listed, exit 1
  readback CASE.json  STRUCTURE, not wording: what sat where / which forces / what was done / what it cost;
                      marked PARTIAL: TRANSLATED; open cells with what would settle each

date_candidate.py  (TN1)
  rank QUERY.json EVENTS.json   ranked SET of candidates, each with matched / mismatched / UNKNOWN conditions;
                                the time phrase is scored (at most +1), never a filter; absent features stay
                                UNKNOWN; state CANDIDATE until the owner confirms
  ghcn-spells STATION.csv[.gz] --tmax-f -20 --days 3 [--from --to]
                                runs of days at or below a temperature; missing days counted and break a run
                                (GHCN parsing after Kimi's WO-X25 sketch)
date_candidate.py pattern PATTERN.json EVENTS.json   (TN1 / TN3 pattern record)
                                one account, several parts (the drive, the touchdown), each ranked on its own;
                                linked POSSIBLY_SAME; no single date forced (owner, 18:39: events are stored as
                                patterns). Worked: examples/tornado_pattern*.json
precheck.py SOURCE READING  (TN24)
                                layers a reading added that the source does not carry (identity, emotion, motive,
                                moral, health): UNSUPPORTED unless the source says it; glossary terms with their
                                technical reading; hedged spans (keep the label UNKNOWN, R7). Word-level screen:
                                a flag is a question, not a verdict
road_hazard.py CASE.json [--firms CACHED.csv] [--brief]   (TN16)
                                the road ahead: each hazard placed by route mile with the source that stands
                                (signs / her reading at the place > her route knowledge = agency reports >
                                navigation; agency reports count level with her report until she reports at that
                                place; when they disagree a closure stands, flagged RECHECK BEFORE COMMITTING,
                                even if the agency update is newer; a lower source is shown beside it, never used
                                to clear); fire perimeter on the road or its
                                distance; FIRMS detections by side of the road (both sides named, continuity
                                UNKNOWN); river gauge against its own flood stage and, if her entry or a record
                                gives one, the stage where the road goes under; the last turnaround that fits the
                                rig before the first uncleared hazard, the nearest one behind, minutes at her
                                speed; navigation turns a trailer cannot make REJECTED_BY_GEOMETRY. No hazard in
                                the inputs is reported as exactly that, never "clear". near_miles and
                                max_age_minutes are hers to set; without them no NEAR or STALE verdict.
                                Worked: examples/hwy2_road_hazard.json (-> _brief.txt, _out.txt)
pulloffs.py PLACES.json [--brief]   (TN18)
                                places ahead the rig can enter, park in and leave: tier 1 rest areas and weigh
                                stations with full truck parking, tier 2 small truck stops, tier 3 large truck
                                stops last, tier 4 her fallback spots only when 1-3 are full or out of reach.
                                Car-sized places REJECTED; stated length under the rig NO_FIT; entry the rig
                                cannot use NO_FIT_ENTRY; a truck lot with no stated length offered after the ones
                                that fit, marked. Reach from her speed and hours left; fill from the entry's own
                                fills_by / frees_by; a sign's FULL stands over a record. Her entries stand over
                                lower sources. Worked: examples/pulloffs_fixture.json (a FIXTURE, made-up places)
route_geom.py                   shared by both: route in geometry mode (lat/lon) or mile mode (posted or counted
                                miles); placement, side of road, perimeter vs road (flat approximation, for
                                ranking along a corridor, not survey)
Offline: both read local JSON (and road_hazard a cached FIRMS CSV); neither pulls anything live. Pull fire
perimeters, FIRMS, gauges and DOT notices where there is reception, save them, read them on the road.
examples/      the Rothsay case (owner's account, 2026-12-07) and the three candidate storms from WO-X24
```

Worked run: `python3 date_candidate.py rank examples/rothsay_query.json examples/rothsay_events.json` ranks
2025-11-25 first (sequence, road, place matched), 2022-02-11 second (sequence UNKNOWN in its source), 2023-02 last;
all three kept. The owner confirmed 2025-11-25 on 2026-12-07.
