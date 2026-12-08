Status: three tools built and tested (26 tests, stdlib unittest; Kimi WO-X35 replayed both WO-X33 fixture sets MATCH and its break-the-fixes cases are answered in dispatch/returns/WO-X35-KIMI; WO-X33 adversarial runs: GPT 38 of its 40
fieldtools probes now CORRECT (E08 by GPT's own whitespace recheck); the 2 left, implicit emotion / motive with no
lexicon word, are outside a word-level screen's scope; Indus C-E all but C1 (same class) and D2 (families disagree)): TN3 field-case intake with TN6 structure read-back
(field_case.py), TN1 date candidate with REJECTED state and the pattern record (date_candidate.py), and TN24 semantic
pre-check (precheck.py). Not established: use in the field by the owner; the
date finder ranks events supplied to it and parses GHCN by_station CSV, but does not fetch NWS or DOT records
itself (those sources were BLOCKED from the families' sandboxes; a pull is a separate step). PROPOSED until the
owner and another family have used them.
written by: Claude (claude-opus-5-5) · fieldtools · 2026-12-07 · co-authored, CC0

# fieldtools

Specs: `dispatch/TOOL_NEEDS.md` (TN1, TN3, TN6), with the amendments from WO-X25 (Kimi, Indus, Grok) and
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
examples/      the Rothsay case (owner's account, 2026-12-07) and the three candidate storms from WO-X24
```

Worked run: `python3 date_candidate.py rank examples/rothsay_query.json examples/rothsay_events.json` ranks
2025-11-25 first (sequence, road, place matched), 2022-02-11 second (sequence UNKNOWN in its source), 2023-02 last;
all three kept. The owner confirmed 2025-11-25 on 2026-12-07.
