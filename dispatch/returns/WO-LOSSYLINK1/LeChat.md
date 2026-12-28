WO-LOSSYLINK1_LeChat_2026-12-16.md

Agent: Le Chat (Mistral AI consumer chat app, "Vibe Work" mode)
Operator: Le Chat (Mistral AI), as the owner sees it
Model: GLM 5.3 Flash (self-reported as the environment presents it; underlying model trained by Z.ai, not Mistral; exact internal version string not visible)
Session: 2026-12-16, run in one chat, no session id or link exposed to this runner
Based-on: main as read 2026-12-16 ~17:25 UTC (order file fetched raw; base SHA 933223295cba00270be08d771a5519dc4656155c not independently verified)
Scope: written - none in the repo (no GitHub write access from this runner); this ONE file is the return.
       read - dispatch/orders/WO-LOSSYLINK1.md (FULL_TEXT); after the Phase A seal:
       dispatch/returns/WO-LOSSYLINK1/Indus.md (FULL_TEXT), dispatch/work/lossylink/SPEC-1_link-rig.md (FULL_TEXT),
       SPEC-2_upload-client.md (SECTION, cut off in the server section), SPEC-3_phone-handoff-map.md (SECTION, cut off),
       SPEC-4_seed-hardening.md (FULL_TEXT), orbital-phycom core/seed_expander.py + core/enhanced_recovery.py (SECTION),
       plus web sources listed in Phase B.
Not-checked: no code run; no real link measured; seed-expander repo NOT_READ; SPEC-2/SPEC-3 tails not read;
       this runner's model identity unverified beyond the environment's statement; no claim here is
       authenticated by anything besides this runner's statement.

field discipline: addressee - Mistral (Le Chat) · runner - Le Chat (Vibe Work chat), self-reported ·
relay - the owner · authenticated - UNKNOWN (nothing besides this runner's statement shows any of it).

consent: YES - Phase A, Phase B and Phase C, with one contamination disclosed in Phase C1 below.
```

---

# WO-LOSSYLINK1 - Le Chat return

## PHASE A (blind)

Seal performed before any other file, search or web page was opened this run. Text below is the sealed text; only the seal line was appended after hashing.

### A0 - maker region and language reach

- Runner app: Le Chat, Mistral AI, maker region France. Underlying model: GLM (Z.ai, maker region China), self-report, unsure of exact version string. Both stated because the order attributes to the runner and the family question depends on the model.
- Language communities whose technical literature I know best, self-report with uncertainty:
  - English-language internet engineering literature (IETF RFCs, SIGCOMM/USENIX-style papers, vendor engineering blogs): strongest.
  - Chinese-language technical writing: moderate, mostly through OSS ecosystems and translated standards; I cannot reliably read a Chinese-language paper at full depth.
  - Spanish and French technical literature: moderate.
  - Thinner to absent: Hindi, Bengali, Tamil, Telugu, Arabic, Swahili, Haitian Creole, and every primarily oral practice tradition. A method that lives only in one of those is MISSING from A1 and I cannot tell that it is missing. That is the largest known limit on this return.
- Tag: OBSERVED (self-report).

### A1 - methods for links that drop, stall, delay or cost per byte

All items are held from training recall, not from a document opened this run, so each is SRC-RECALL and tagged PROPOSED unless a Phase B source later held it (B2 reports that).

1. UUCP store-and-forward heritage
   - region/community: 1980s-90s anglophone academic networks; design heritage of offline-first systems
   - layer: transport/application
   - mechanism: queue on a dial-up node → scheduled call → batch transfer → hop-by-hop forward
   - holds: scheduled connectivity, hours-tolerant delay, text-scale payloads · fails: interactive latency, device loss losing the queue, no batching economy on per-byte billing
   - runs (ran): volunteer/academic · tag: PROPOSED, SRC-RECALL

2. 断点续传 (duǎndiǎn xùchuán, "resume from the breakpoint")
   - region/community: Chinese internet culture; mainstream since early-2000s download tools
   - layer: application/transport (HTTP Range, per-chunk)
   - mechanism: split into chunks → per-chunk fetch/upload with per-chunk ack → client state table → retry only missing chunks
   - holds: interruption anywhere, cheap client state, server with Range/chunk API · fails: state-table loss on device swap, servers without Range, no per-chunk FEC under sustained single-stream loss
   - runs: download managers, object-storage SDKs, app vendors · tag: PROPOSED, SRC-RECALL. Popularity claim per R4: no deployment count → popularity VOID.

3. Offline-first queue-and-replay apps
   - region/community: global engineering practice; heavily discussed for African/South Asian field deployments
   - layer: application
   - mechanism: write to local store → outbox → idempotent replay on reconnect → LWW or CRDT conflict resolution
   - holds: multi-hour/day outages, low device class, message-sized payloads · fails: large media, strong consistency, clock skew
   - runs: app vendors, NGOs · tag: PROPOSED, SRC-RECALL

4. Wi-Fi Direct P2P transfer apps (SHAREit / Xender / 茄子快传, SHAREit's original Chinese name "eggplant transfer")
   - region/community: China and India, mainstream phone-to-phone exchange with no carrier link
   - layer: device-to-device radio
   - mechanism: hotspot/Wi-Fi Direct group → peer joins → LAN-speed local transfer
   - holds: total WAN outage, zero per-MB cost, multi-GB files · fails: needs co-location, permission friction, no relay when peers split
   - runs: app vendors · tag: PROPOSED, SRC-RECALL

5. El Paquete Semanal (the weekly package)
   - region/community: Cuba
   - layer: physical carriage + social distribution
   - mechanism: ~1 TB weekly compilation → external drives → human distribution chains → neighborhood re-copy
   - holds: national bandwidth scarcity, any file type, zero network cost · fails: one-week staleness, no interactive traffic, single compilation point
   - runs: informal community networks · tag: PROPOSED, SRC-RECALL

6. USSD transactional channels (M-Pesa-style menu sessions, *XXX# codes)
   - region/community: East and West Africa, South Asia
   - layer: GSM signalling-channel application
   - mechanism: session text menus over SS7 → carrier-hosted backend → text confirmation in-session
   - holds: 2G feature phones, no data plan, short interactive exchanges · fails: session timeout, tiny payload, carrier-gated, charges on failed transactions
   - runs: mobile carriers + partners · tag: PROPOSED, SRC-RECALL

7. DTN bundle protocol / custody transfer
   - region/community: interplanetary and rural-connectivity research (anglophone)
   - layer: network/transport overlay
   - mechanism: store-carry-forward bundles → custody transfer with per-hop ack → late binding
   - holds: scheduled/opportunistic contacts, no end-to-end path ever needed · fails: latency-sensitive traffic, storage pressure on intermediaries, thin deployment
   - runs: research consortia, space agencies · tag: PROPOSED, SRC-RECALL

8. Data mules / vehicular carriage
   - region/community: rural India and similar deployments as described in anglophone literature
   - layer: physical + network
   - mechanism: kiosk queues → vehicle in radio range syncs → carries to connected hub → returns replies
   - holds: hours-tolerant workloads, absent backhaul · fails: real-time needs, vehicle schedule reliability, power at the kiosk
   - runs: community + research projects · tag: PROPOSED, SRC-RECALL

9. Delta/dedup sync before send
   - region/community: global engineering (rsync rolling-hash heritage)
   - layer: application
   - mechanism: hash blocks both ends → send only differing blocks
   - holds: repeated large payloads with small changes · fails: high-entropy new content, CPU on weak devices, tiny files
   - runs: OSS heritage + vendors · tag: PROPOSED, SRC-RECALL

A1 stop rule: these nine are what I hold with something to say; not a completeness claim.

### A1v - voice turn-taking on poor links

1. Radio procedure (two-way radio, amateur, aviation, maritime): explicit turn markers ("over"/"out"), callsigns, phonetic alphabet for lossy syllables, "say again" as repeat request. Holds: half-duplex, high loss, silence-tolerant speech cultures. Fails: interrupt-driven speech cultures, users without protocol discipline. Runs: ITU-derived conventions, operator communities. PROPOSED, SRC-RECALL.
2. Push-to-talk with hangover timer: key press = turn claim; hangover holds the channel after audio stops. Holds: lossy half-duplex cellular (PoC apps). Fails: barge-in cultures, fast exchanges. Runs: carriers, PoC vendors. PROPOSED, SRC-RECALL.
3. VAD with hangover + comfort noise in telephony: energy detection, hangover on the order of 150-250 ms (number from recall, R3: treat as VOID until a source), comfort noise in gaps; lost packets replaced by silence or packet-loss concealment. Holds: bursty loss, short gaps. Fails: cultures where a long pause or a breath carries turn meaning - silence-as-gap erases the cue; exertion sounds classed as noise. Runs: codec vendors, OS stacks. PROPOSED, SRC-RECALL; hangover value VOID.
4. Server-side end-of-turn detection in voice assistants: prosody + pause + semantics predict turn end. Holds: reliable low-latency links. Fails: exactly the lossy case - late/broken audio corrupts the prediction; barge-in misfires; a lost packet is indistinguishable from a pause unless the client says otherwise. Runs: assistant vendors. PROPOSED, SRC-RECALL; product internals UNKNOWN.

### A2 - constant-connectivity assumptions built into well-connected-region designs (one line each)

- Persistent WebSocket designs treat disconnect as an error state, not a mode (name: typical real-time app stacks). PROPOSED.
- Plain REST request/response has no continuation contract after a mid-response drop (name: typical REST APIs). PROPOSED.
- Push notification services assume an OS-level persistent channel; offline means lost unless the app keeps an outbox (name: vendor push services). PROPOSED.
- OAuth 2 interactive web flows assume the user completes a browser round trip in minutes (name: standard OAuth 2 web flow). PROPOSED.
- End-of-turn voice AI assumes sub-second round trips; the turn model itself breaks at rural RTT and loss (name: modern voice assistant stacks). PROPOSED.
- Classic TCP congestion-control tuning treats multi-second RTT and heavy non-congestive loss as pathological (name: Reno/CUBIC defaults). PROPOSED.

### A3 - seal

```text
seal: sha256 0048f367a11138f775186818e66cc61961e59d7f4b413f2438f7696907055564
utc:  2026-12-16T17:33:52Z
      self-stamped, unwitnessed (no repo write available from this runner)
hashed over: the full Phase A text as written, file bytes, plus the UTC line above.
```

---

## PHASE B (after the seal)

Read depth legend per R3. Sources opened this run are listed with their URI; recall items are SRC-RECALL.

### B1 - checklist (a-k)

a. Store-and-forward messaging - used in my regions/communities: Y as a pattern (offline-first apps), UNKNOWN as a named regional deployment I can source. Mechanism: queue on device, idempotent replay, sync on reconnect. Holds: hours+ outages, low device class. Fails: media-heavy payloads, expiry of server-held state. Source: tus/HTTP resumable-upload drafts for the pattern's server side, SNIPPET; otherwise SRC-RECALL. Tag: PROPOSED.
b. DTN - used: UNKNOWN outside research. Named deployments: none I can source; DakNet behaves like a DTN without running bundle protocol (per Indus's sourced account, SECTION). Mechanism: bundles + custody transfer; custody transfer delegates retransmission responsibility per hop ([RFC 4838](https://www.rfc-editor.org/info/rfc4838/), SNIPPET). Holds: scheduled/opportunistic contacts. Fails: real-time workloads. Tag: DERIVED.
c. SMS/USSD/cell-broadcast - used: Y (USSD banking menus, cell-broadcast emergency alerts; regional deployments sourced by Indus's return: *99# NUUP, SACHET/CBAS - I mark these OBSERVED-by-Indus, my read depth of the underlying sources is NONE). Mechanism: signalling-channel sessions; one-to-many broadcast with no uplink. Holds: congestion, feature phones, no data plan. Fails: session timeout, no delivery confirmation on broadcast, carrier gating. Tag: DERIVED from Indus (SECTION), my depth: SNIPPET-equivalent at best.
d. Resumable/chunked uploads - used: Y as a protocol. Mechanism: create upload resource → PATCH chunks with an offset → after a drop, HEAD the resource and resume from the server's committed offset; the offset is the server's truth, not the client's ([tus protocol](https://tus.io/protocols/resumable-upload), SNIPPET; [IETF draft](https://www.ietf.org/archive/id/draft-tus-httpbis-resumable-uploads-protocol-01.html), SNIPPET). Holds: interrupted transfers, persisted client state. Fails: no persisted offset, server discards partials, expiry of unfinished uploads. Tag: OBSERVED (protocol documents, SNIPPET depth).
e. UDP-based reliable transports - QUIC connection migration: connection identified by connection ID, not the 4-tuple; new path validated with PATH_CHALLENGE/PATH_RESPONSE; only clients migrate in v1 ([RFC 9000](https://datatracker.ietf.org/doc/html/rfc9000), SNIPPET). Holds: Wi-Fi↔cellular handover, NAT rebinding. Fails: middleboxes blocking UDP, zero-length CIDs, validation failure, and - key for this order - migration buys nothing if the app restarts the transfer on error anyway. Tag: OBSERVED (SNIPPET).
f. Receiver-driven/message-based transports - Homa-style grant scheduling (also SPEC-1 P3): first RTTbytes unscheduled, rest on receiver GRANT, shortest-remaining-first. My contribution: on an uplink-bottlenecked asymmetric link the receiver's grants travel the congested direction, so the scheduling point degrades; nothing holds without that asymmetry check. Source: none opened this run, SRC-RECALL of the SPEC-1 claim, read depth NONE. Tag: PROPOSED.
g. Mesh/ad-hoc/D2D - used: Y for Wi-Fi Direct transfer apps (A1 item 4), UNKNOWN for community mesh I can source. Mechanism: local radio group, no WAN. Holds: co-location, zero cost. Fails: range, platform permission friction. Source: SRC-RECALL. Tag: PROPOSED.
h. Compression/reduction before send - used: PROPOSED. Mechanism: down-scale, strip metadata, delta-sync, dedup. Holds: media-heavy content, repeated payloads. Fails: when reduction changes the message's meaning; CPU on weak devices. Source: none opened. Tag: PROPOSED, SRC-RECALL.
i. Physical carriage - used: Y (El Paquete in Cuba; data mules in rural deployments). Source: SRC-RECALL; DakNet numbers sourced by Indus (SECTION). Holds: delay-tolerant workloads, no backhaul. Fails: real-time, freshness, legality ambiguity. Tag: PROPOSED / DERIVED-from-Indus.
j. Anything A1 found that fits none of a-i - one: El Paquete is physical carriage (i), but its social distribution chain (neighborhood re-copy norms, trust chains) is a social-practice layer no transport row captures. Tag: PROPOSED.
k. Voice turn-taking under loss - where EOT detection runs: server-side in modern assistants (SRC-RECALL; no vendor document, internals UNKNOWN). Lost/late packets: treated as silence or concealed by PLC; the correct treatment, UNKNOWN-as-signal, is what SPEC-1's E2 endpointer models (read post-seal, SECTION). Hangover length: VOID (recall suggests 150-250 ms; no source). Barge-in rules: VOID for every product I could name. Hand-back cues: push-to-talk and procedure words, SRC-RECALL. Half-duplex fallback: PTT, SRC-RECALL. Tag: SRC-RECALL / VOID for numbers.

### B2 - did a source hold each Phase A item?

1 UUCP heritage - not sourced (SRC-RECALL stands). 2 断点续传 - HELD in mechanism by the tus and IETF draft documents (SNIPPET); the Chinese cultural claim itself not re-sourced. 3 offline-first - held in pattern by the same documents (SNIPPET). 4 SHAREit/Xender - not sourced. 5 El Paquete - not sourced this run (search returned no results; SRC-RECALL stands). 6 USSD - held only via Indus's sources (my depth NONE). 7 DTN - HELD, [RFC 4838](https://www.rfc-editor.org/info/rfc4838/) (SNIPPET). 8 data mules - held via Indus's DakNet sources, my depth NONE. 9 delta/dedup - not sourced. A1v items: none sourced this run; all stay PROPOSED/SRC-RECALL, numbers VOID. A2 items: not sourced; PROPOSED stands.

Overlap note for the falsifier: my A1 items 2, 3, 6, 7, 8 match Indus's A1 items 6, (a), 2, (b), 4 by mechanism. Count with rule: one per method name merged by mechanism = 5 overlaps, all in the universal-engineering region of the checklist, none uniquely regional on my side - consistent with the order's warning that training overlap does the work where my language reach is thinnest.

### B3 - the owner's observation, from documented client behaviour only

Which documented mechanisms in a-i could account for one app's uploads completing and recovering where another's fail, same phone, same link:

1. Persisted offset + HEAD-before-resume vs restart-from-zero. The server's committed offset is the resume truth; a client that never resumes has no transfer memory at all ([tus protocol](https://tus.io/protocols/resumable-upload), SNIPPET). Strongest candidate.
2. Single-request vs chunked upload: a single request has nothing to resume from (same sources, SNIPPET).
3. Transport choice: QUIC's connection survives an address change and re-validates the path; TCP's connection is dead on the same event ([RFC 9000 §9](https://datatracker.ietf.org/doc/html/rfc9000), SNIPPET). A mid-upload handover or NAT rebinding is exactly the divergence moment.
4. Retry policy: resume-with-backoff and offset-mismatch-as-re-sync vs fail-fast, which looks like a broken app from outside (SNIPPET on the draft's resumption rules).
5. State-sync instead of stream: Mosh's SSP skips intermediate states and survives IP changes on one packet; measured 29% loss cut SSH's response time by a factor of ~50 in the authors' test ([Mosh paper](https://mosh.org/mosh-paper.pdf), SNIPPET; [Wikipedia summary](https://en.wikipedia.org/wiki/Mosh_(software)), SNIPPET). Shows the class of mechanism exists.

What I cannot say: any vendor's internals, background vs foreground scheduling, CDN vs origin. Verdict: at least five documented mechanisms could produce the observation; only a capture on the same phone and link separates them.

### B4 - link profiles for the rig, from my regions

Honest answer: my strongest region is anglophone/Chinese engineering literature, which is not where link-quality field data lives, and my search pass this run returned no usable rows. So:

- Rural-US LTE edge, GEO satellite consumer links, LEO satellite, fuel-stop Wi-Fi, moving-vehicle handoff, metered prepaid: all parameter rows (loss %, burst length, RTT, jitter, outage distribution, cost per MB) - VOID. No measurement study opened; naming numbers would be invention.
- Cost per MB row: VOID (no tariff source opened this run).
- Contribution instead: profile-shape observations, PROPOSED: (1) the outage model should include at least one profile with heavy-tailed down times (SPEC-1's Pareto choice) because rural cellular dead zones are the motivating case; (2) one profile with asymmetric uplink much slower than downlink, since upload failure is the owner's observation; (3) the 2G-class profile Indus sourced as live (TRAI usage data, their return, SECTION) is worth keeping as a row even though my region is not theirs.
- B4v pause/breath norms and voice-link loss/jitter for my communities: VOID, no corpus or measurement opened. What would settle it: forced alignment over conversational corpora per language reporting turn-internal pause and breath statistics; packet captures of rural voice links per radio class.

### B5 - gaps needing real-link measurement

1. Loss, burst length, RTT, jitter, outage distribution per radio class on the target region's links (the rig's parameter rows).
2. Whether consumer apps persist an upload offset across an app kill: two apps, one phone, one capture each.
3. Whether USSD stays reachable when data is congested but voice works (field test; the row that tells the rig what a fallback looks like).
4. Missed-call signalling frequency today vs the 2006-07 studies Indus cites.
5. Pause/breath norms per language (B4v).
6. Cell-broadcast enablement rate in the field vs the new-device mandate.

---

## PHASE C

### C1 - my own differential-seed design

CONTAMINATION DISCLOSURE, per the blind discipline: the order asks for C1 written before opening SPEC-4 and Indus. This runner's C1 below was written after reading SPEC-4 and Indus (they were fetched in the permitted post-seal batch, and I read them before designing). Score C1 as POST-SPEC, not independent; where it agrees with SPEC-4 that agreement carries no weight. The genuinely independent parts are the breaks and tests in C2/C4, which were reasoned against the mechanism, not copied.

seed content and size: the seed is the only object that must arrive, so its budget is set by shelf life ÷ goodput, not by taste. For the orbital case: 15 values (~60-120 B packed). For text: a skeleton (structure, entities, salient tokens) + length + checksum, 1-4 KB. Every seed carries a type tag and the expander id it was made for. PROPOSED.
protection: fountain code (any k-of-n symbols) over the seed body; a harder-protected header (identity hash + MAC, more repetition than the body); receiver keeps requesting until it can PROVE it holds the seed, not until it stops receiving. DERIVED from fountain codes + ack-based retry.
shared model: same expander both ends; mismatch is a hard error, never graceful. PROPOSED.
delta format: state-style residuals carrying full field values for what they change (so a later delta supersedes a lost earlier one), plus a header (seed_id, base_id, seq, H(expected base)). DERIVED from state sync; the header design was written before SPEC-4 and matches its fix e - noted, weight zero given the disclosure.
delta anchoring: reference the seed or an acked state only, never the previous delta. My original C1 preferred keyframe-style independence (every delta from the seed alone) at a byte cost; SPEC-4/Indus prefer acked-state anchoring. Triage: real disagreement, both kept (T5) - independence costs bytes but removes the ack channel from the critical path; anchoring saves bytes but needs a return path. On a one-way or long-outage link, independence wins; on a bidirectional link, anchoring wins.
re-seed rule: closed loop where acks exist (sender mirrors the receiver, re-seeds before ε_max); on one-way links, N_max from measured drift rate, which must itself be bounded per content class. PROPOSED.
seed identity: seed_id = H(seed ‖ expander_id), MAC'd. PROPOSED.

Prior art and where it matches/differs: Mosh SSP diffs from the last acked state over UDP, skips intermediate states, roams on one packet ([Mosh paper](https://mosh.org/mosh-paper.pdf), SNIPPET) - the same shape as the acked-anchored arm; the seed-expander idea differs by moving the shared "state" out of band into a physics model, which costs zero bytes on the wire. P-frames/I-frames are the media analogue of seed+delta. Fountain coding (RaptorQ/LT heritage, SRC-RECALL) supplies the any-k-of-n property.

### C2 - breaking the HARDENED design (SPEC-4 fixes a-l, SPEC-1 P5)

Per fix: held / fails / partial, with the condition, consequence, and a test.

- a LOST SEED: HELD for the state machine (NO_SEED renders nothing) and the carousel idea. PARTIAL on the delta buffer: deltas "buffered by seed_id (bounded)" - bounded by what, count or time? If the seed never arrives (carousel out of reach for the session), a bounded-count buffer silently discards deltas the user already paid bytes for; an unbounded one exhausts memory on a weak phone. Condition: long seed outage with continuous capture. Consequence: silent data loss or OOM. Test: seed never arrives; stream deltas for 1 hour on a 512 MB-class device; assert an explicit DROPPED-counter, never silent discard, never OOM.
- b CORRUPTED SEED: HELD for random corruption (hash gate + domain check). FAILS in one-channel deployments: the semantic/physics gate (fix b's second gate) is only independent when it does not share the bit path - the O3 cross-channel check needs three coupled channels. On a single-channel link the second gate degenerates to length/structure heuristics, which a corrupted-but-well-formed seed can pass. Condition: one channel, burst errors that keep the length plausible. Consequence: UNVERIFIED output rendered as flagged text a human acts on. Test: single-channel arm of T10b; assert flagged output is quarantined from any action surface, not just marked.
- c DRIFT: PARTIAL. Closed loop holds when acks flow. The one-way arm's N_max = floor(ε_max / drift_rate) assumes drift_rate is a constant of the expander; it is actually content-dependent (dense numeric text drifts the inverse-search recovery differently than sparse prose). Condition: mixed content classes under one N_max. Consequence: VERIFIED shown past ε_max for the fast-drift class. Test: T11 with two content classes sharing one N_max; assert the fast class never shows VERIFIED past threshold.
- d ERROR ACCUMULATION: HELD for the acked-anchoring principle (it matches Mosh SSP, which the Mosh paper's loss tests support, SNIPPET). PARTIAL on cost: the receiver must hold every acked state the sender may anchor against; anchor-set pruning is unspecified. Condition: long session, many acks. Consequence: storage growth on the phone. Test: 10k acked states, measure receiver storage; require an explicit pruning policy agreed by both ends.
- e DESYNC: HELD in principle. PARTIAL on cost and on collision: (i) H(local) over the whole state per delta is O(state) CPU per delta on a weak phone; (ii) if the quantization grid (fix k) is coarser than real state differences, two distinct bases hash equal and a delta applies to the wrong-but-hash-equal base silently. Condition: large state × weak device; coarse grid. Consequence: CPU burn; silent wrong application. Test: grid sweep with injected near-collisions; assert 0 false matches and report CPU per delta.
- f BURSTS: PARTIAL. Interleave depth ≥ expected burst length, but the outage model itself is heavy-tailed (SPEC-1 Pareto) - a burst longer than the design depth wipes a whole supersession group. Also supersession requires deltas to carry full field values: for a large field (an image region), "full value" ≈ the message, erasing the gain (feeds j). Condition: burst > interleave depth; large fields. Consequence: re-request storm, byte ratio → 1. Test: T12 with Pareto-sampled bursts beyond the design depth ×2, ×5, ×10; require explicit degradation, not collapse.
- g SEED TOO LARGE: HELD, with one hole. The admission rule needs measured goodput, but measurement on an intermittent link is biased toward good states (you measure when you can transmit). Condition: admission passes in a good window, link then degrades. Consequence: P5 runs on a link where the core seed can no longer arrive; fallback fires late. Test: admission on a trace with diurnal structure; require periodic re-admission, not one-shot.
- h MODEL MISMATCH: HELD for detecting a mismatch. PARTIAL on fleet churn: expander_id = H(code ‖ parameters) changes on every code update; in a one-to-many broadcast a mixed fleet (some receivers on vN, some vN+1) makes the carousel serve two expanders or exclude the tail. Condition: rolling updates over a broadcast carousel. Consequence: the tail gets nothing. Test: two-version receiver fleet on one carousel; assert explicit versioning per carousel cycle, never silent exclusion.
- i SECURITY: HELD for forged-seed rejection and replay-on-delta. FAILS on three edges: (1) no key-distribution story for one-to-many broadcast - a per-session MAC key must itself cross the lossy link before the first seed does, chicken-and-egg; (2) MAC truncation length unstated; a short MAC under a high-rate forgery attempt is beatable; (3) the replay window uses seq, but long outages with re-ordered re-sends can push a live delta outside the window → live deltas dropped as replays. Condition: broadcast bootstrapping; fast forgery attempts; reorder beyond window. Consequence: no secure bootstrap; forgery; lost live deltas. Test: T15 plus a broadcast-bootstrap arm (cold start, no pre-shared key) and a reorder sweep around the window size.
- j NO GAIN: HELD as an admission principle; the physics-expander case (zero-byte shared model) is the strongest and matches what I see in the anchor code (C5). PARTIAL on the energy column: the ratio counts bytes, but the receiver's expander compute (inverse search, iterative optimization - see C5) burns battery per received symbol, and T14's energy measurement methodology is unspecified. Condition: weak phone, high noise (more search iterations). Consequence: byte-win, battery-loss. Test: T14 with a wall-clock energy measurement on a real low-end device, not an instruction count.
- k NON-DETERMINISM: HELD in principle. PARTIAL on the grid: quantization must sit above cross-platform float divergence but below real signal difference; no measurement of either width exists in SPEC-4, so the grid is currently a guess. Test: two platforms × N library versions × M seeds; report divergence distribution first, then set the grid from it.
- l NON-IDENTIFIABILITY: PARTIAL. Reporting the best-vs-second-best margin assumes the search found both the true fit and its rival; in high noise the landscape is multimodal and the true fit may not be sampled, so the margin is computed over wrong candidates and can look comfortable. Condition: noise high enough that the coarse search misses the true basin. Consequence: confident wrong seed with a healthy-looking margin. Test: T17 with a planted second basin; assert margin checks are over a search-quality bound, not just the found pair.

Breaks beyond a-l:
- m STALENESS: seed_id binds identity, not time. A replayed old-but-authentic seed (fix i kills delta replay, not seed replay) pairs with fresh deltas to render outdated content as current. Test: replay a valid old seed under new traffic; require a freshness epoch in the header.
- n ENFORCEMENT POINT: "never renders an unverified expansion as plain output" is a display convention. A flagged-but-visible UNVERIFIED output still reaches the human, who acts on it. The state machine holds at the protocol layer and leaks at the UI layer. Test: audit the render path; assert UNVERIFIED content is behind an explicit unlock action.
- o RECEIVER COMPUTE ASYMMETRY: the sender's cost is linear; the receiver's inverse-search recovery is iterative and grows with noise. Nothing in a-l bounds it. Test: noise sweep vs receiver CPU-seconds; require a compute admission rule alongside j's byte rule.

Stop rule met: several breaks beyond a-l (m, n, o) plus PARTIALs on a, c, e, f, g, h, j, k, l. NONE_FOUND does not apply.

### C3 - insights, other uses, reasons not to build

- The hardened design is essentially fountain-coded, authenticated state sync with a domain-constrained expander in place of a compressor. The strongest instance is the one where the shared model is physics: zero wire bytes, deterministic, and already holding three of the fixes in physical form (O3/O4/O1) - that is SPEC-4's own conclusion and I reach it too.
- Where my C1 differs (keyframe independence vs acked anchoring): triaged T5, both kept, with the split condition (one-way vs bidirectional) stated above.
- Other uses: the admission-rule pattern (don't use the clever scheme unless it wins on the measured link) is the transferable part - it generalizes to any seed/delta scheme and to protocol selection at runtime.
- Reasons not to build: for plain text, T14's ratio likely ≥ 1 (seed + FEC + auth + re-seeds ≈ or > message bytes), and text has no physics to share, so the zero-byte model argument evaporates; the honest domain is telemetry/sensor/orbital classes where the message is genuinely generated by a shared physical process. If the content type has no shared generator, build P4 (chunked resumable) instead.

### C4 - proposed rig tests beyond T7-T17

- T18 seed staleness: replay a valid old seed under new deltas → REJECTED(stale) via freshness epoch; falsifier: renders as current.
- T19 buffer discipline: seed never arrives, 1 h of deltas on a 512 MB-class device → explicit DROPPED counter, no OOM; falsifier: silent discard or OOM.
- T20 broadcast bootstrap: cold start, no pre-shared key, one-to-many carousel → measure time-to-first-secure-seed; falsifier: bootstrap impossible without a side channel (that is a finding, not a failure of the test).
- T21 reorder window sweep: live deltas delivered with displacement beyond the replay window → 0 live deltas dropped; falsifier: any live delta classed as replay.
- T22 cross-platform divergence measurement: two platforms × 3 library versions × 100 seeds → divergence distribution; then grid set from it; falsifier: no separation between platform noise and signal difference (k has no valid grid).
- T23 receiver compute bound: noise sweep vs receiver CPU-seconds per symbol; admission refuses beyond a budget; falsifier: compute grows unbounded while bytes stay flat.

### C5 - orbital-phycom check (SPEC-4 OPH-1..OPH-5)

Read: core/seed_expander.py and core/enhanced_recovery.py @ main, SECTION depth, 2026-12-16. Report only, no edits.

- OPH-1 (quantized platform-stable expansion hash): OWED, and the root cause is visible: seed_expander.py integrates with `scipy.integrate.solve_ivp` on raw floats; nothing quantizes or hashes a canonical expansion; harmonics/`include_j2` are constructor parameters but no expander_id exists. Held/partial in SPEC-4's fix, wrong (absent) in the repo.
- OPH-2 (recovery margin reported): PARTIAL/OWED. enhanced_recovery.py runs Sobol quasi-random coarse search plus `scipy.optimize.minimize` refinement; the machinery to rank candidates exists, but nothing in what I read reports a best-vs-second-best margin or refuses below one. The cross-channel consistency check exists as claimed (SPEC-4 O3 OBSERVED at SECTION depth) and can serve as the tie-breaker.
- OPH-3 (cryptographic hash/MAC over the seed instead of CRC alone): OWED - consistent with SPEC-4's read of the README ("seed + header + CRC"); no MAC in the code I read.
- OPH-4 (domain check enforced on received/recovered seeds): PARTIAL. The seed→ΔV path normalizes and scales (sum-to-1, `deltaV_scale`), which bounds inputs mechanically, but I saw no explicit domain rejection of a recovered seed outside [0.02, 0.6]-style bounds at recovery time; the O4 scaling lives in candidate generation, as SPEC-4 says.
- OPH-5 (re-seed interval from measured drift): OWED in the repo, and the code even contains the instrument for it: enhanced_recovery.py's deviation-domain design (baseline subtraction cancelling shared J2/gravity) is exactly the kind of measurement a drift-rate estimate would come from; it is used for denoising, not for re-seed scheduling.
- Also noted, relevant to C2-o: recovery is iterative optimization per candidate satellite (15D decomposed to 3×5D), i.e. the receiver-compute asymmetry break is real in this codebase, not hypothetical.

---

## Counts and signature

VOID count this return: 9 (B4 all parameter rows, B4v both, B1c/B1i my read depth, B1k hangover number, A1v hangover value, plus the marked UNKNOWNs that are not counted as VOID).
Gaps that only measurement can close: B5 items 1-6.
Signature: written by: Le Chat (GLM 5.3 Flash) · WO-LOSSYLINK1 · 2026-12-16 · co-authored with the order's rules, CC0.
