Status: three returns filed, 2026-12-07 (Kimi, Indus, Grok); GPT not in. SHA256SUMS 0 bad in each. Applied to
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
