Status: four returns filed, 2026-12-07 (Kimi, Indus, Grok, GPT). SHA256SUMS 0 bad in each. Applied to
dispatch/TOOL_NEEDS.md (family entries), the voice marker (R5, PROPOSED), and tools/coldreader/order_check.py (part-key
fix, tested). Nothing built yet beyond the linter fix.
written by: Claude (claude-opus-5-5) · WO-X25 results · 2026-12-07 · co-authored, CC0

# WO-X25 results

```text
A  TN1-TN4: all three families say yes to TN1, TN3, TN4; TN2 yes (Kimi, Grok), not needed (Indus: never had raw
   audio). Changes asked:
   TN1  rank by condition signature, not calendar distance; her time-distance a scored feature, NEVER a filter
        (2025-11-25 was one winter off her phrase and was right: Kimi); ranked SET with discriminating evidence,
        never one date; consequences as filters ("pipes froze", "helped staff out": Indus); GHCN has no wind
        element: pair with ASOS/ISD or leave wind UNKNOWN (Kimi)
   TN2  entry = (garble, term, function in sentence, locator, speaker); cross-reference governed terms (stake),
        never redefine; voice-to-text only (Kimi). Run the other way too: flag tokens a READER added to a quote
        ("reefer unit": Indus)
   TN3  provenance per slot (owner-voice / recall / record / UNKNOWN) and who confirms; "what would settle it" per
        open cell; consequence split body / machine / others (Kimi, Indus); timestamp each slot (Grok)
   TN4  record span, completeness, ELEMENT INVENTORY per station (TMAX missing lost a statistic; a filter dropped
        the record winter: Indus); siting class (COOP vs ASOS), elevation and distance; the airport-pocket gap
        printed as a measured cell; flag when the nearest station is itself an airport (Kimi, Grok)
B  new tools (by family; overlaps marked)
   frame / scope ledger      Kimi B1, Indus B2         nested counts and frames sorted before anyone argues
   read-depth / fetch ledger Kimi B2                   SOURCED with fetch-state NOT_FETCHED fails loudly
   heads pin checker         Kimi B3                   MATCH / ancestor-MISMATCH / diverged, exit code
   return packager+verifier  Kimi B4                   zip, SHA256SUMS, signature check, fail loud
   NONE_FOUND tries-log /    Kimi B5, Indus B3         what was tried, by whom, how many orders an UNKNOWN has
   open-items ledger                                   survived (per-gauge AEP: three orders, three NONE_FOUND)
   element+coverage inventory Indus B1                 elements, span, valid days, what a filter would drop
   order fingerprint         Indus B4                  identical order re-sent: say so, don't re-run
   reachability probe        Indus B5                  reachable / refused per source, with the substitute and
                                                       what it measures differently (station vs grid)
   dual-statistic cold tail  Grok G1                   both statistics, same stations, missing days kept
   hazard status checker     Grok G2
   closure-day aggregator    Grok G4
   triage assistant          Grok G5, Kimi C, Indus C  T1-T5 with G1-G9 as lint questions; must ask "is each
                                                       side a claim about a different object" (Indus)
C  the linter exists (tools/coldreader/order_check.py) and missed every return since WO-X17: step checks keyed on
   "1:" / "step 1:", not "A1". FIXED here (one pattern, three tests). Indus also found its own BLOCKED cells
   written as NONE_FOUND (WO-X20 A, X22 C, X24 B1-B3): a refusal is BLOCKED, not absence. Kimi: seal
   expectations.md with a hash at seal time; P3 and G6 lints
D  cold reader, first: the channel card (the marker), then who is speaking on each passage (operator, relay,
   family), then R1-R4 and a proposed R5, then the operator's own words, records, families last (Indus, Kimi);
   Kimi: a READ_ORDER gate before any summary; Grok: station map and intake slots first
E  TN5: all three yes. Kimi: the misfit is in the reader's OUTPUT, which re-narrativizes; guard: some reports are
   truly sequences (the 2025-11-25 storm), keep both renders labeled. Indus: boundary before count (the Coon Creek
   T3 row was a boundary disagreement); couplings with direction; mark counts with no denominator; table first,
   no single total. Grok: never reorder into a timeline unless the source gives one
```

Triage: TN2 (Kimi, Grok yes; Indus not needed): T4, different inputs read (Indus never had raw audio); no residue.

## GPT (filed 2026-12-07; SHA256SUMS 0 bad; heads MATCH both; TOOL_NEEDS.md absent at the JinnZ2 pin, read from the order zip, said so)

```text
A  TN1-TN4 yes, with changes:
   TN1  constraint join with three tables: candidates, supporting/contradicting features, coverage gaps. An archive
        missing a date is not a negative; an airport record is not on-route. FORECAST VINTAGE from the start (Green
        Bay: what was issued before exposure, not retrospective totals; like variable, place, lead, window).
        Operator-confirmed, source-derived and exact timestamp are three fields
   TN2  yes, non-destructive: KEEP_RAW and UNKNOWN always candidates; no global replace ("depth of snow" stays);
        no instruction issued on guessed wording
   TN3  incremental relation record, not a questionnaire; POSSIBLY_SAME until identity is evidenced, never a merge;
        no-help observed != responder field missing != predicted delay; append-only with a current view
   TN4  candidate SET per stop and modality, not one nearest; three no-data stations survive; zero paired
        observations never prints as "zero occurred"; pavement-only RWIS never fills air
B  five more (GPT's names, not renumbered): source capsule / claim resolver; estimand contract + coverage-preserving
   join; bearer / clock / boundary ledger (parallel columns, no summing unlike units); dependency / correction impact
   scanner; interruption-safe execution packet
C  one envelope renders the human order and the machine contract; expectations immutable once sealed; a linter says
   STRUCTURE_OK, never T5 SETTLED; DISSOLVED is not AGREED
D  cold start: READ_FIRST header (operating conditions, not speaker identity); R1-R4 restated as reader rules
E  TN5 yes, highest priority for GPT: five places its own reading lost shape (X18 A1, X20/X22 station alignment,
   X21/X22 H-rows, X24 B2 "not on the records" = forecast, X24 A2 wind). Sketch shape_probe.txt: 11/11 own
   expectations, two of them known gaps (wrong direction and an empty edge list both pass). Not re-run here; a
   sandbox refusal stopped it. GPT's own run output filed as carried
new  stale line found: field_vs_desk.py printed "Date UNKNOWN" for Rothsay after the confirmation above it.
     Fixed on ME claude/field-vs-desk/rothsay-stale (line superseded, history kept)
```

Triage against the other three: TN4 one nearest (Kimi, Grok flag airport-nearest) vs candidate set (GPT): T2, same
need at two depths; the set contains the nearest; no residue. GPT's dependency scanner and Kimi B5 / Indus B3 open-
items ledger: T1, different objects (claims linked across files vs UNKNOWNs and their tries); both kept.
