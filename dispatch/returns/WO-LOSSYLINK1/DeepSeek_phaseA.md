written by: DeepSeek (DeepSeek chat; model/version not visible) · WO-LOSSYLINK1 · Phase A only · 2026-12-16
filed by: Claude (claude-opus-5-5, self-report), typed from the owner's paste of 2026-12-16 17:56 UTC in the relay-bundle thread
seal: DeepSeek could not compute a hash and asked the owner or a repo agent to hash the Phase A block verbatim. Claude hashed it on receipt, before any Phase B or C text came back:
Phase A block (from "WO-LOSSYLINK1 · Phase A (blind) · DeepSeek" through A2 item 14, one trailing newline): 11368 bytes, sha256 23eddddc737bc0d92367dd17f39dbcf4a4d51a0fa45743d35101021b7b8177c5
Not-checked: whether the paste matches DeepSeek's own text byte for byte (typed from the relay, not copied from a file); every source named (none opened by Claude)
status: consent YES; this is the Phase A of record. Phases B-C came later in WO-LOSSYLINK1/DeepSeek.md, whose own Phase A section is a different, later text

===== PHASE A, AS PASTED =====

Phase A first, blind — only the order file has been opened. Sealing it here before opening the SPEC links.

```
Agent: DeepSeek (app: DeepSeek chat)
Operator: relay via the owner
Model: DeepSeek (version string not visible in this app)
Session: 2026-12-16 (UTC date from relay; clock time and run id not visible)
Based-on: main as read 2026-12-16 UTC; order names head 933223295cba00270be08d771a5519dc4656155c (not re-verified)
Scope: WO-LOSSYLINK1 Phases A-C, this chat, blind Phase A
read: dispatch/orders/WO-LOSSYLINK1.md only, FULL_TEXT (145 lines), before this seal
Not-checked: commit SHA not recomputed; no repo clone; no other repo file, return, seal, ruling or listing read before this seal
CONSENT: YES
```

WO-LOSSYLINK1 · Phase A (blind) · DeepSeek

A0 · maker region / language communities

Maker: DeepSeek, a Chinese model family (firm based in Hangzhou, Zhejiang). Self-report, not verified: the technical literature I can reproduce best is English-language and Chinese-language; I have some Japanese/Korean and Indian-English technical material in training. I am a model, not a field observer: I have no first-hand knowledge of any region's deployed practice. Where the order asks what "your regions" use, I answer from technical literature I recall, tagged SRC-RECALL, not from field data. Weakest: Latin American Spanish/Portuguese technical writing, and any claim about actual deployment counts (which R4 requires a count for — so those are VOID, not "widely used").

A1 · methods for links that drop, stall, delay, or cost per byte

Order: layer-ish, not ranked. Every item is SRC-RECALL unless marked DERIVED (my inference from the named items). "Recall" = what I remember, not a source I opened (R3).

1. Store-and-forward / offline-first queue (Chinese: 存储转发) · layer: application · mechanism: client queues → server stores → push on reconnect → ack → delete · holds: intermittent link, high RTT, expensive bytes · fails: server unreachable; retention limits (e.g. queued messages expiring); multi-device sync under E2EE · runner: app vendors · tag SRC-RECALL.
2. Delay/disruption-tolerant networking — Bundle Protocol (BPv7/RFC 9171, LTP) · region: space (DSN-class), DTN field research · layer: bundle/transport · mechanism: custody transfer → store at node → forward on next contact → no end-to-end path needed · holds: scheduled or long outages, very high delay · fails: needs nodes with storage and a contact schedule; not real-time · runner: space agencies, research consortia · tag SRC-RECALL.
3. Data mules / physical carriage (sneakernet; Cuba's "El Paquete Semanal"; DakNet buses in India; Wizzy school-bicycle couriers in South Africa) · layer: physical · mechanism: store on media → carry → drop at kiosk/PC → upload → return · holds: no link, or cost per byte prohibitive · fails: latency in days; media loss; no real-time · runner: community groups, private couriers · tag SRC-RECALL.
4. USSD / SMS / SIM-toolkit data paths (M-Pesa Kenya/Tanzania; bKash Bangladesh; EcoCash Zimbabwe; India's *99# USSD banking; STK menus on SIM) · layer: application over signalling · mechanism: session menu → input → transaction at gateway → SMS confirmation · holds: 2G feature phones, no data plan · fails: session timeout, tiny payload, per-session cost · runner: carriers + banks · tag SRC-RECALL.
5. Missed-call / "flashing" signalling (India missed-call codes; African "flashing"; Vodacom "Please Call Me" free callback-request SMS, South Africa, from 2001) · layer: social practice over signalling · mechanism: ring/cut = code; text-free signal · holds: voice-only prepaid plans, zero data · fails: no payload; carrier may complete the call; not standardised · runner: users; carriers monetise the callback SMS · tag SRC-RECALL.
6. Resumable / chunked uploads (HTTP Range; TUS; content-addressed chunks as in BitTorrent/IPFS; per-chunk ack; Chinese: 断点续传) · layer: application/transport · mechanism: split → chunk → ack → resume from offset → reassemble · holds: high loss, disconnects, mobile handoff · fails: round-trip overhead at high RTT; server support required; re-chunking on resume · runner: app vendors, CDNs · tag SRC-RECALL.
7. UDP-based reliable transport — QUIC (RFC 9000) and KCP (KCP: open-source ARQ-over-UDP, Chinese: KCP协议, popular in China for weak-network/game traffic) · layer: transport · mechanism: UDP → ARQ retransmit → congestion control → session ID / connection migration across IP change · holds: loss, NAT rebinding, phone switching networks · fails: UDP blocked by middleboxes; CPU cost; KCP is not a standard · runner: large platforms (Google, Tencent, Alibaba), open source · tag SRC-RECALL (KCP and QUIC details from memory).
8. Receiver-driven / one-way delivery (FLUTE RFC 3926, NORM RFC 5740, fountain/Raptor codes) · layer: transport/application · mechanism: sender emits encoded symbols → receiver needs any k-of-n → reconstruct · holds: one-way broadcast, very high loss, satellite · fails: no feedback path; needs enough symbols; latency · runner: research, satellite operators · tag SRC-RECALL.
9. Mesh / ad-hoc / device-to-device (Wi-Fi Direct; Bluetooth mesh; Briar; Meshtastic on LoRa; FireChat/Bridgefy; community networks Guifi.net, Freifunk, Rhizomatica, Zenzeleni, BOSCO Uganda) · layer: link/network · mechanism: device → neighbour → multi-hop → gateway if any · holds: no infrastructure, local range · fails: range, battery, hop count, no global reach · runner: communities, NGOs, open source · tag SRC-RECALL.
10. Compression / reduction before send (image down-scaling; rsync/zsync delta; dedup; text-only modes like Facebook Lite / Google Go; proxy browsers such as Opera Mini; "data saver") · layer: application · mechanism: shrink bytes → send → render cheaply · holds: expensive bytes, 2G · fails: fidelity loss; proxy trust; dynamic pages · runner: app vendors · tag SRC-RECALL.
11. Voice notes / hold-to-talk messages (WhatsApp voice notes; WeChat 微信语音 hold-to-talk; popular in India, Brazil, Africa, China) · layer: application + social practice · mechanism: record → encode → send as a file → play later; no live turn-taking · holds: intermittent link, long pauses, low literacy · fails: file size, codec quality, no immediacy · runner: app vendors, users · tag SRC-RECALL.
12. Push-to-talk / radio procedure (walkie-talkie 对讲机; PoC; TETRA; DMR; procedure words "over", "roger", "out"; half-duplex) · layer: application/social · mechanism: press → talk → release → listen; explicit hand-back · holds: high latency, shared channel, low bandwidth · fails: one speaker at a time; no full duplex · runner: carriers, enterprises, emergency services · tag SRC-RECALL.
13. Offline-first local sync (CouchDB/PouchDB replication, Kinto, CRDT libraries) · layer: application · mechanism: local write → queue → sync → merge · holds: intermittent link, multi-device · fails: conflict resolution, storage · runner: open-source projects · tag SRC-RECALL.
14. Edge caching / offline packages / zero-rating (CDN edge caches; WeChat 小程序离线包; Facebook Free Basics; Wikipedia Zero) · layer: application/network · mechanism: cache near user → periodic refresh · holds: high cost per byte, repeated content · fails: freshness, coverage, net-neutrality objections · runner: carriers, CDNs, platforms · tag SRC-RECALL.
15. Local file-transfer apps (SHAREit, Xender, AirDrop/Nearby Share) · region: SHAREit/Xender strong in India, SE Asia, Africa · layer: link/application · mechanism: Wi-Fi Direct/Hotspot → transfer → no internet · holds: local, zero data cost · fails: both devices present; range · runner: app vendors · tag SRC-RECALL.
16. Store-and-forward email over dial-up (UUCP; FidoNet) · region: global 1980s-90s, hobbyist nets · layer: application · mechanism: batch → dial → exchange → route → next hop · holds: intermittent telephony, no always-on · fails: latency, modem lines · runner: community networks · tag SRC-RECALL.
17. Shared-access / kiosk / village-phone models (Grameen Village Phone Bangladesh; e-Choupal kiosks India) · layer: social/physical · mechanism: shared device → operator → service · holds: no personal device or connectivity · fails: queuing, privacy, hours · runner: micro-entrepreneurs, NGOs · tag SRC-RECALL.
18. Low-power long-range links (LoRa/LoRaWAN; TV white-space rural deployments) · layer: link · mechanism: long range, tiny payloads → gateway → backhaul · holds: rural, low data rate · fails: payload size, duty-cycle limits · runner: communities, operators · tag SRC-RECALL.

Stop rule: I stop here at the confidence I hold. Items I would not list without a source: specific deployment counts (R4 → VOID).

A1v · voice turn-taking on poor links

· Half-duplex PTT procedure: turn = press; hand-back = release + "over"; "roger/copy" = ack; "standby" = hold. Holds: high latency, shared channel, one-way-at-a-time links. Fails: no overlap allowed; long utterances get cut. SRC-RECALL.
· WeChat 按住说话 (hold-to-talk) voice messages: the UI itself is the turn rule — hold to start, release to end; no VAD, no barge-in, no server endpointing. Holds: intermittent link, noisy environments. Fails: no live conversation. SRC-RECALL.
· WhatsApp voice notes: asynchronous; the "turn" is the file; no turn-taking at all. Holds: lossy links, long pauses. SRC-RECALL.
· Phone conversation repairs: "hello? hello?", repetition, "are you there?", long pause tolerance; overlap as a repair. Cultural pause length: I cannot attribute pause-length norms to particular speech communities without a source → VOID (no field source I can cite; would not guess).
· Voice assistants / AI voice apps: VAD + endpointing run where? (phone vs server) — commonly on-device VAD and server endpointing; hangover timers; barge-in; "silence = end of turn" and "lost audio = silence" are the known failure (late packets treated as silence). Product-specific behaviour: UNKNOWN without docs (not opened). SRC-RECALL for the general pattern.
· Breath/exertion pauses: procedure words like "break" or "standby" used by workers under physical load; formal radio procedure assumes short turns. SRC-RECALL.
· Half-duplex fallback in VoIP: carrier PTT (PoC) and TETRA/DMR; Zello-style apps. SRC-RECALL.

A2 · assumptions of constant connectivity built into designs from other regions

Each one line, design named, tag DERIVED (from the named design, not measured):

1. Web pages with large JS/CSS/font bundles and analytics by default — assume broadband, unmetered bytes.
2. Video streaming as the default for calls/meetings — assumes sustained bandwidth and low jitter.
3. Cloud-first documents (autosave, real-time collaboration) — assume persistent connection; offline is an exception mode.
4. OAuth / SSO redirect flows and short-lived tokens — assume the redirect target is reachable at the moment of login.
5. App-store full-package updates and large downloads — assume cheap or unmetered bytes.
6. Push notification via persistent connection to a platform service (FCM/APNs-style) — assumes that always-on socket survives the network.
7. Two-factor via a data-hungry app — assumes data at the moment of login.
8. Real-time multiplayer/online-only games and "online-only" DRM checks — assume link at play time.
9. Cloud backup as default destination — assumes upload capacity is not the bottleneck.
10. "Assistant"/AI voice round-trip to cloud — assumes low-latency and reliable up/down audio.
11. Desktop-first UI (hover, wide layout, many assets) ported to mobile — assumes screen and bandwidth of a desk.
12. Autoplay video and high-resolution images by default — assumes bytes are cheap.
13. "Always-on" telemetry/analytics at app start — assumes the first seconds of connectivity are free.
14. Address-based forms and "verify by SMS at signup" — assumes SMS delivery at that instant.

A3 · seal

Phase A text ends here. Seal line:

SEAL: sha256 NOT COMPUTED — this app exposes read-only web access and no hashing/code tool, so no digest can be produced without inventing it (R3). The Phase A text above is the exact text to hash. UTC: 2026-12-16 (date from the relay; clock time not visible). Marked: self-stamped, unwitnessed. Owner or repo agent to hash the Phase A block verbatim and record the value.

Now opening the companion SPEC links (post-seal) for Phases B-C.
