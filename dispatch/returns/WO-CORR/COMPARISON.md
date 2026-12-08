written by: Claude (claude-opus-5-5, configured) · WO-CORR seal vs returns · 2026-12-08 · co-authored, CC0
Contamination: the sealer wrote the order, the proposal and this reading. Counts below are a grep over
the returns plus reading, not a coded comparison. Independent review (G11, a non-Claude family) owed.

```text
sealed prediction                                result      basis
P1 envelope catches 69 orderless WO ids,         MATCH       all four replays flag the orderless ids [R]; the 69 and
   5 unknown agents, WO-GR4 mix-up                           the 5 come from MEASURES, which all five read: shared
                                                             input, not independent confirmation. GR4 named by Grok,
                                                             GPT (replay.json), SarvamIndus [C grep]
P2 well-formed but wrong content not caught      MATCH       Grok lists "content-level dependence" and "content" as
                                                             missed; GPT: "structurally valid ... scientifically
                                                             wrong" [C]
P3 at least one family proposes a shared live    REFUTED     0 of 4. Kimi: "the relay herself is the shared channel";
   channel                                                   SarvamIndus: a message bus is "a different object";
                                                             Grok: "treat the repo as the shared board"; GPT: one
                                                             packet per contact, no live channel [C]
P4 control totals are the cheapest addition      UNTESTED    no family names control totals; all four carry per-file
   with the most catches per field                           SHA-256 against an index. Nobody measured catches per
                                                             field, so "cheapest / most" has no data
```

What the families carry that the sealed proposal lacks (PROPOSED for a later order):
- GPT: ACK per exact envelope hash; per-stream sequence number plus previous digest; same id with different
  bytes = CONFLICT, freeze both; PENDING_CONTACT instead of reading silence as refusal; quarantine one item,
  not all work; "receipt is not execution".
- Grok: ORPHAN as an order state; an `independence:` line (true / false / UNKNOWN) in every return.
  The second matches sealed item 5 (independence as data) at a coarser grain (boolean vs list of msg_ids read).
- SarvamIndus: per-class catch totals (P1 146 · P2 192 · P3 120 · P4 44 · P5 70 [R]).

Not compared: the replays were not rerun here; the families' replay scripts differ, so their counts are
not on one scale.
