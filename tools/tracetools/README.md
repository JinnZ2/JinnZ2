Status: TN29 record-deviation trace (record_trace.py) built and tested 2026-12-14, ten breaks fixed 2026-12-30 (59 tests, stdlib unittest; run on
two worked cases: the Cloquet match mill, reproduced node for node, and the Midwest diesel 2026 trace, which added the
measurand, corrections, stock-as-flow and field-sensor blocks). Not established: use by another family. PROPOSED until a second family has audited it and run it on a case of its own
(dispatch/orders/WO-RECTRACE1.md).
written by: Claude (claude-opus-5-5) · tracetools · 2026-12-14 · co-authored, CC0

# tracetools

Spec: `dispatch/TOOL_NEEDS.md` TN29 (owner, voice 2026-12-14). Worked case: `projects/field-notes/cloquet-match-mill-worked-case.md`.
Python 3 stdlib only, no network; runs on a phone.

```text
WHAT IT IS FOR
  a field account (worker, operator, field observer) departs from what the documented record says, or from what a
  reader assumes it says ("white phosphorus ended in 1912")
  -> trace the deviation through a fixed set of record layers
  -> every layer filled with provenance, or left open with who could fill it
  -> the account is never discounted because a record is missing

FLOW
  observed deviation + channel + conditions + scope (facility | industry | place | time)
     |
     v
  8 layers, fixed order, all printed (empty = VOID slot with where to look + who could fill)
     statute -> regulatory -> trade -> ownership -> labor -> press_community -> practice_knowledge -> logistics
     |
     v
  chain nodes (the case's own steps), each entry tagged
     OBSERVED   channel + observer role (never a name)
     DOCUMENTED source (statute layer: the act's own text, split banned / taxed / registered / authorizes /
                not_prohibited)
     DERIVED    from: [entry ids]
     GAP        searched: [...] + fill_by: [...]
     VOID       unfilled, kept
     |
     v
  default-claim correction   claim's asserted items vs the act's buckets -> CLAIM_EXCEEDS_STATUTE | MATCHES |
                              NOT_EVALUABLE (no act read, or the key is both banned and not)
  logistics check             great-circle distance site -> each documented producer; transport rules beside it
  measurand (optional)        what is counted, and what is NOT the measure (price, futures, crude ...)
  stock as flow (optional)    perishable stored stock is cycled: draw/yr = stored volume / turnover time;
                              volume VOID -> the draw stands in tank-volumes per year
  corrections (optional)      reader errors and figure checks kept beside the trace, each on an entry
                              (a reader default rests on an OBSERVED or DOCUMENTED entry, never on a GAP)
  field sensors (optional)    who stands closest to the physical event and sees it before a report or a price
                              does; a role, never a name; GAP until a direct reading comes in
                              a list, ranked by closeness (1 = closest) with the event each stands closest to
                              (diesel: 1 drivers who load at the rack and deliver, 2 refinery and independent
                              fuel-testing labs; Cloquet: comp-room, QC and maintenance workforce)
                              reads: drift against the sensor's own past (baseline vs now), not one-off events;
                              a widened tolerance beside a rising off-spec rate -> DRIFT_HIDDEN_BY_TOLERANCE
  account status              CORROBORATED | CONSISTENT | NOT_CONTRADICTED | CONTRADICTED_BY_RECORD |
                              MIXED | ACCOUNTS_DIFFER
                              GAP and VOID never count either way

COMMANDS
  record_trace.py new --observed TEXT --channel worker|operator|field --observer ROLE [--conditions ...]
                      [--facility F --industry I --place P --time T] [--id CASE-x] [--out CASE.json]
      scaffold: the account as one OBSERVED entry + one VOID slot per layer; refuses to overwrite
  record_trace.py check CASE.json
      exit 0 OK / 1 problems: ABSENCE_AS_DISPROOF, ABSENCE_AS_SUPPORT, NO_SOURCE, NO_CHANNEL, NO_OBSERVER,
      NO_BASIS, BASIS_NOT_FOUND, NO_FILLER, NO_SEARCH, STATUTE_SUMMARY, STATUTE_UNSPLIT, DROPPED_LAYER,
      UNKNOWN_LAYER, BAD_TAG, BAD_RELATION, DUPLICATE_ID, SCOPE missing, DEFAULT_CLAIM, LOGISTICS,
      MEASURAND_UNPINNED, CORRECTION_NO_BASIS, CORRECTION (field missing), STOCK_NO_TURNOVER,
      STOCK_BAD_TURNOVER, STOCK_UNTAGGED, STOCK_NO_BASIS, SENSOR_INCOMPLETE, SENSOR_BAD_TAG,
      SENSOR_NO_FILLER, SENSOR_NO_READING, SENSOR_NO_ORDER,
      SENSOR_READ_INCOMPLETE, DERIVED_CYCLE, DERIVED_FROM_ABSENCE, DEFAULT_CLAIM_KEY_UNREAD,
      NO_ID, STATUTE_KEY_CONFLICT, DEFAULT_CLAIM_NO_STATUTE, LOGISTICS_BAD_COORDS
      a DERIVED entry that rests on itself or on a GAP/VOID slot (directly or through other DERIVED entries)
      is flagged and never counted toward a status; a default-claim key not read in the statute is flagged,
      with a near-match hint, instead of silently counting as NOT_IN_ACT (WO-RECTRACE1, Luna return B4 B5 B7)
  record_trace.py trace CASE.json [--json]
      the scaffold readout: deviation, status, default-claim correction, logistics, layers, chain, check

WORKED
  examples/cloquet_match_mill_case.json   the worked case encoded (no names, no personal details)
  examples/cloquet_match_mill_trace.txt   its trace: 1912 claim -> CLAIM_EXCEEDS_STATUTE (manufacture TAXED;
                                          the substance and industrial use NOT_PROHIBITED); chain 0-8 tags as in
                                          the worked case; nearest documented producer 1,315 km great-circle;
                                          7 GAPs, none counted against the account
  examples/midwest_diesel_2026_case.json  second case (owner, voice 2026-12-14): six nodes L1-L6
                                          L1 measurand (physical barrels; price is not the measure; a squeeze
                                             shows first as allocation, lifting caps, truck waits)
                                          L2 the Sept 13 outage (6.2% of PADD 2 capacity) against June-July
                                             utilization above 100%
                                          L3 restart and spare-capacity limits (turnarounds deferred to 2027)
                                          L4 edge flows (imports peak 23 kb/d = 8.7% of the loss)
                                          L5 demand that cannot switch (owner field reading)
                                          L6 stored stock is a hidden flow (owner field reading + shelf life)
  examples/midwest_diesel_2026_trace.txt  its trace: stocks drew 1,590 and 1,263 kbbl in the two weeks after
                                          the outage; untreated stored diesel draws 1 to about 6 tank-volumes a
                                          year, plus refills after events that hit many sites at once; two
                                          reader errors and four figure checks kept as corrections; field
                                          sensors: rack and delivery drivers, then QC and fuel-testing labs
                                          (both GAP, no direct reading yet); the labs read tolerance widening
                                          and off-spec rate, baseline vs now, all VOID

TESTS
  cd tools/tracetools && python3 -m unittest test_tracetools
  includes a test that reads the worked case's markdown and compares its tags node by node with the fixture
```

```text
CHOICES THIS BUILD MADE (open to the audit, WO-RECTRACE1)
  - relation per entry: supports | consistent | contradicts | context. An OBSERVED entry never corroborates the
    account it is part of; only record entries (DOCUMENTED, DERIVED) move the status
  - CONTRADICTED_BY_RECORD shows both sides; it does not rank the record over the instrument (AGENT_ROUTINE G9
    note: a reader without the channel does not override the instrument that has it)
  - default-claim keys are matched by exact key (hyphens, case and spaces folded), not by meaning: the case author
    writes the act's buckets and the claim's asserted items as keys
  - distances are great-circle from town-centre coordinates; road distance VOID; no threshold, no cause asserted
  - a GAP needs what was searched: unsearched is VOID, not GAP
  - corrections stay in the case file, so a later reader sees the default it is likely to fall into, the
    correction, and the entry it rests on
  - stock as flow uses the shelf-life range as the turnover range; no threshold, no stored-volume guess
  - records that support and records that are only consistent aren't the same: a contrary record beside supporting ones
    is MIXED, beside consistent ones it stays CONTRADICTED_BY_RECORD
  - banned together with any other bucket is a conflict; taxed together with registered is not, both hold at once
  - "authorizes" is the one verb added, because a real case needed it (WO-RECTRACE1, GPT's Jackson case). requires,
    exempts and repeals have no bucket yet
NOT DONE
  - names in the observer field, a summary labelled as primary text, and "no record, so it is false" written into an
    entry's prose all still pass (WO-RECTRACE1, Luna B1 to B3, GLM B1): the tool can't read those from the shape
  - fetching records (FOIA, trade data, TRI): the tool holds and checks what a runner brings; pulls are a separate step
  - layers beyond the eight: the audit order asks the families what is missing
```
