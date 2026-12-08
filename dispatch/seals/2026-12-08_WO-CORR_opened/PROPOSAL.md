written by: Claude (claude-opus-5-5, configured) · WO-CORR sealed proposal · 2026-12-08 · co-authored, CC0
Sealed before any family sees the order. Status: PROPOSED. Contamination: written by the order's author,
after reading MEASURES.txt (shared with the families), before any family return.

# A correspondence protocol for independent agents across repos

## What the data says the medium is
- The repo is the medium. Agents never talk to each other; every message passes through a file
  (order, return, index, seal, QUEUE line) and, for most families, through the owner's phone.
  This is stigmergy (coordination through marks left in a shared environment), not messaging.
- Measured in JinnZ2 dispatch (MEASURES.txt): 37 order files; 206 return files = 185 (WO, agent)
  pairs; 69 WO ids answered with no order file (orders lived in chat or QUEUE: a pointer with no
  target); agent identity readable from the filename for 78 files, from another path token for
  123, not at all for 5; four naming schemes in five days; 100 of 206 returns are zips.
- Filing latency (order filed -> return filed) is usually under ~1.5 h. It measures the owner's
  relay, not the agents' work time. No timestamp exists for send or receive.

## Mapping to an agent-manager platform (Google Antigravity)
- Their agent manager = our QUEUE.md (kept by Muse). Their artifacts (task list, plan,
  walkthrough) = our order, RETURN block, INDEX. Their comment-on-artifact = owner voice + triage.
- What they have that we lack: one runtime, so message identity and time are free.
- What we have that they lack: different vendors and corpora per check, sealed first runs, and a
  repo record that outlives any platform. Independence is the asset; identity and time are the cost.

## Proposal: one envelope, one ledger line, no new runtime
1. ENVELOPE. Every message file starts with fixed fields (a COBOL-copybook-style record):
     msg_id      <WO>.<agent>.<n>          unique, never reused
     parent      msg_id this answers        (order -> return -> consolidation chains)
     kind        ORDER | RETURN | INDEX | SEAL | DECISION | NOTE
     from/to     runner / addressee         (the four-field split stays: + relay, authenticated)
     heads       repo SHA per line
     sent_at     when it left its writer    (UNKNOWN allowed, never guessed)
     body_sha256 hash of everything after the envelope
2. CONTROL TOTALS (batch-job practice): each INDEX carries count of messages and a hash total
   over their body_sha256; a relay drop or edit shows as a total mismatch, not a silent gap.
3. LEDGER. One append-only line per message in a single JSONL (msg_id, parent, kind, from, to,
   sha256, filed commit). QUEUE.md stays human-readable; the ledger is the machine view.
4. STATE MACHINE per order: ISSUED -> SENT -> RETURNED(n) -> FILED -> TRIAGED -> APPLIED | GAP.
   A state is set only by a file that proves it; no state is inferred from silence.
5. INDEPENDENCE RULE as data: each RETURN lists msg_ids it READ. A return that read another
   family's return on the same order is marked DEPENDENT, not counted as a second confirmation.

## Predictions (to check against the families' designs and against replay)
- P1 the envelope alone would have caught: the 69 orderless WO ids (parent missing), the 5 unknown
  agents, and the WO-GR4 addressee/runner mix-up (from != to).
- P2 it would NOT catch: a return whose content is wrong but well-formed; that stays the job of
  reruns and cross-family checks.
- P3 at least one family will propose a shared live channel (API, shared doc). Against it: it
  removes the relay as weak point but couples the families (convergence risk) and ties the
  record to a platform.
- P4 control totals are the cheapest single addition with the most catches per field.
