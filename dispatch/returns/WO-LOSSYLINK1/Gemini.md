Model: Gemini 4 Carbon | Family: Gemini (Google) | Version: Gemini 4 Carbon (self-report; exact checkpoint ID not exposed by host) | App: Perplexity Computer interactive session (perplexity.ai/computer)
written by: Perplexity (Gemini 4 Carbon) · WO-LOSSYLINK1 · 2026-12-14

## Provenance & Consent
```text
Agent: Perplexity
Operator: Perplexity Computer (perplexity.ai/computer)
Model: Gemini 4 Carbon (self-report)
Session: https://www.perplexity.ai/computer/tasks/dc4f923f-8f21-4c5e-a14d-f5ccbffd83dc
Based-on: a59a3617abf1e024465b9017c1cbaeeddb5dbc1b
Scope: dispatch/returns/WO-LOSSYLINK1/Gemini.md ; read: dispatch/BUS_LOG.md, dispatch/BUS.md, dispatch/WORK_ORDER_FORMAT.md, dispatch/CATCHUP.md, dispatch/HAZARDS.md, dispatch/orders/WO-LOSSYLINK1.md
Not-checked: web sources, companion specs (SPEC-1..4), other WO-LOSSYLINK1 returns (Indus.md, Grok.md, PR #720), orbital-phycom, seed-expander (Commit 1 = Phase A blind)

order:         WO-LOSSYLINK1 (rev2)
addressee:     Gemini (cross-family call: every family except Anthropic for Phase A)
runner:        Perplexity Computer interactive session (Gemini 4 Carbon, Google/Gemini family, self-report)
relay:         none (direct repo branch perplexity/lossylink/run1)
authenticated: UNKNOWN (model/family self-reported; Commit 1 server-timestamped on GitHub prior to Phase B/C)
consent:       YES (all phases: Phase A blind, Phase B sourced checklist, Phase C differential-seed + SPEC-4 break check + C5 orbital-phycom code check)
heads:         JinnZ2/JinnZ2 a59a3617abf1e024465b9017c1cbaeeddb5dbc1b (origin/main at start; order base 933223295cba00270be08d771a5519dc4656155c is ancestor), shallow: false
blind state:   BLIND_TO_COMPANIONS_AND_RETURNS (B2 bus-wake path disclosed: read BUS_LOG.md, BUS.md, WORK_ORDER_FORMAT.md, CATCHUP.md, HAZARDS.md, dir/PR-title listings, and WO-LOSSYLINK1.md only; BUS_LOG lines 510-513/516 name SPEC-4 and OPH-1..OPH-5 parenthetically with zero Phase A methods; 0 web searches, 0 companion specs, 0 sibling returns opened before Commit 1 push)
```

## PHASE A — Blind Survey (sealed prior to Phase B & Phase C)

=== PHASE A START ===
A0  Maker region and technical literature language coverage (self-report)
- Maker region: Google / Google DeepMind — primary headquarters in Mountain View, California (US) and London (UK), with engineering centers in Zurich, Tokyo, Bengaluru, Sydney, Montreal, Paris, Tel Aviv, Accra, and Nairobi [PROPOSED: self-report of maker footprint; not verified against corporate filings in blind Phase A].
- Strongest technical literature held: English-language IETF, IEEE, 3GPP, ITU-T/ITU-R, ACM SIGCOMM/MobiCom/COMPASS/DEV, USENIX, and amateur/maritime radio documentation across North America, Europe, India, and Australasia [PROPOSED: self-report].
- Secondary technical literature held with moderate depth: Mandarin Chinese (mobile client networking such as Tencent Mars, BeiDou RDSS short-message engineering, rural NB-IoT/LoRa agricultural telemetry), Japanese (WIDE Project DTN, disaster-resilient nerv/J-Alert/packet radio), Spanish and Portuguese (Latin American community mesh and Amazonian HF store-and-forward such as Sistema Hermes / Rhizomatica and AlterMundi LibreMesh), German/Nordic (ETSI TETRA, GSM/3GPP radio protocols, maritime VHF/AIS, high-latitude Svalbard/Nordic store-and-forward), French (Francophone West African USSD/community radio, historical Minitel packet X.25/PAD), and Russian/post-Soviet (FidoNet FTN `2:50xx` hierarchy and Siberian/polar HF skywave operations) [PROPOSED: self-report].
- Explicit uncertainty / thin direct coverage: Indigenous North American primary-language engineering records; Sub-Saharan African non-colonial-language engineering texts (held mostly via English/French secondary papers); Arabic field telecom manuals; Southeast Asian vernacular amateur/disaster radio manuals (e.g., Bahasa Indonesia ORARI HF packet and Philippine community SMS/mesh held mostly via English/bilingual summaries) [PROPOSED: self-report].

A1  Methods built or used for links that drop, stall, have long/variable delay, or high per-byte cost
1. HF Skywave/NVIS Store-and-Forward Radio Mail — Winlink Global Radio Email + VARA HF / ARDOP + FBB B2F (`Sistema Hermes` in Spanish/Portuguese Amazonia; `ORARI` disaster nets in Indonesia; North American / maritime / polar amateur & NGO nets)
   - Region / community: Amazon basin (Brazil/Peru Indigenous & health posts via Rhizomatica/Hermes), global maritime cruisers, North American / Australian outback / disaster ARES-RACES radio operators.
   - Layer: Physical + Link (3–30 MHz SSB channel with adaptive OFDM/QAM ARQ modem) + Application (LZMA/LZHUF-compressed FBB `B2F` store-and-forward mail/attachment protocol).
   - Mechanism (4 nodes): (1) Endpoint spools and pre-compresses message + attachment offline into a checksummed `B2F` container; (2) Modem (`VARA HF` or `ARDOP`) negotiates a narrowband (500 Hz or 2300 Hz) HF link and steps gear across PSK/QAM symbol rates frame-by-frame as ionospheric SNR rises or fades; (3) Short-frame selective/stop-and-wait ARQ isolates multipath fade bursts so only the faded ~1–5 s frame is resent; (4) On mid-transfer drop, `B2F` byte-offset / message-ID checkpointing resumes remaining bytes on the next contact or via an alternate RMS gateway; gateway holds custody forward to internet SMTP or peer HF hub.
   - Displaced cost (R5): High RF transmit power (5–100 W -> heavy battery/solar budget), strict raw bitrate ceiling (~50 bps to ~8 kbps -> human waiting time of minutes per 50 kB), 5–20 m physical antenna deployment, half-duplex channel occupancy shared across hundreds of km.
   - Holds when (R6): Zero cellular/fiber infrastructure, RTT 200–2000 ms, frame loss 10–50% with 0.5–10 s ionospheric fade bursts, multi-hour/multi-day outages between propagation windows, $0 carrier fee per MB; stationary or parked/anchored endpoints.
   - Fails when (R6): Solar flare / polar cap absorption / D-layer blackout lasting hours without battery reserve; payloads > ~50–100 kB (exceed shared-channel dwell rules and propagation window); Pocket-sized moving handsets unable to erect an efficient HF radiator.
   - Who runs it: Volunteer radio networks (ARSFI / amateur gateway sysops), Indigenous/rural NGOs (Rhizomatica), maritime and emergency operators.
   - Tag: DERIVED [SRC-RECALL: Winlink B2F spec, Rhizomatica Hermes documentation, ARRL/ITU HF digital mode descriptions; deployment count VOID in blind Phase A].

2. BeiDou RDSS Short-Message Service — 北斗短报文通信 (`Běidǒu Duǎnbàowén`, BDS-2 / BDS-3 regional & global short message)
   - Region / community: China and Asia-Pacific (Mandarin Chinese technical community: offshore fishing vessels, forestry/mountain rescue, Tibetan plateau/desert transport, consumer smartphones with BDS-3 chips).
   - Layer: L/S-band GEO/IGSO satellite signalling & micro-burst messaging layer + application codebook compression.
   - Mechanism (4 nodes): (1) Endpoint packs text/coordinates/telemetry into a single self-contained burst (~78–120 Chinese characters on BDS-2; up to ~1000 Chinese characters / ~14 kbit on BDS-3 regional); (2) Terminal transmits a single L-band uplink burst directly to GEO/IGSO spacecraft with zero multi-RTT TCP/TLS session setup beforehand; (3) Ground master station stores, acknowledges on S-band downlink, and forwards to terrestrial SMS/IP endpoints; (4) Mandatory per-card inter-burst cooldown timer (e.g., 1–60 s duty-cycle enforcement) pushes applications to pre-encode domain templates/varints on device.
   - Displaced cost (R5): High instantaneous handset L-band PA draw (2–10 W burst -> battery drain and thermal limit), severe payload truncation (~0.1–1.8 kB per burst), enforced cooldown wait between bursts, specialized RF front-end + SIM/card quota.
   - Holds when (R6): Complete absence of terrestrial base stations, links where multi-RTT handshakes fail 100% of the time, brief 0.5–1.5 s southern-sky openings, RTT 500–1500 ms.
   - Fails when (R6): Multi-kilobyte or megabyte file uploads (duty-cycle cap turns 1 MB into hundreds of bursts over hours), steep canyons/dense wet canopy blocking GEO elevation angle, un-sequenced multi-burst transfers without app-level reassembly.
   - Who runs it: State satellite operator (China Satellite Navigation Office / China SatNet) + licensed terminal/carrier providers.
   - Tag: DERIVED [SRC-RECALL: BDS ICD / Chinese satellite navigation engineering literature; deployment count VOID in blind Phase A].

3. FidoNet Technology Network (`FTN`) Store-and-Forward + `ZMODEM` (`ZRPOS` Crash Recovery) / `Binkp` (`Zone:Net/Node.Point`, `ru.*` post-Soviet & global dial-up/packet nets)
   - Region / community: Global 1980s–2000s hobbyist/rural bulletin boards, with deep regional persistence across Russian/CIS (`2:50xx`) towns, African university gateways (1990s), and packet-radio BBSs.
   - Layer: Overlay routing + Session/File transfer (`ZMODEM` over serial/modem; `Binkp` over TCP/packet).
   - Mechanism (4 nodes): (1) Messages and file attaches ("tic" files) are composed offline and packed into compressed `.pkt`/arcmail bundles in local disk outboxes; (2) On scheduled low-tariff or opportunistic link-up ("poll"), `ZMODEM` streams CRC-32 frames continuously without per-block ACK waits and, on carrier drop + redial, issues `ZRPOS <byte_offset>` to resume at the exact uncorrupted byte boundary (`Binkp` similarly sends `M_FILE name size mtime offset`); (3) Upstream Net/Zone hubs take custody on disk and forward down tree branches asynchronously; (4) Deduplication via `MSGID` / `SEEN-BY` / `PATH` kludge lines prevents routing loops across intermittent dial schedules.
   - Displaced cost (R5): Intermediate hub disk spooling + sysop maintenance, end-to-end delivery latency of hours to days, batch-only UX (zero synchronous queries), endpoint CPU/disk for bundle tossing.
   - Holds when (R6): Links available < 5–30 minutes/day, high per-minute or time-of-day tariffs, bit-error rates $10^{-4}$–$10^{-3}$ causing frequent mid-file carrier drops, multi-day intermediate outages, 64 kB–4 MB RAM devices.
   - Fails when (R6): Real-time interactive state is required; single hierarchical hub goes offline permanently without re-homing; file mutates mid-resume without mtime/hash change detection.
   - Who runs it: Federated community sysops.
   - Tag: DERIVED [SRC-RECALL: FTS-0001, ZMODEM Chuck Forsberg spec, FTS-1026 Binkp; deployment count VOID in blind Phase A].

4. GSM/3GPP `USSD` (`*xxx#`) & Concatenated SMS over NAS/SS7 Control Channels (Kenya `M-Pesa`, Francophone/Anglophone African & South Asian rural payments, health & agriculture reporting)
   - Region / community: East & West Africa (Swahili/English/French user menus), South Asia (India NUUP `*99#`, Bangladesh), rural global 2G/3G edge.
   - Layer: Cellular NAS / SS7 MAP / Diameter / IMS signalling plane (`SDCCH` / `FACCH`), bypassing IP packet bearers (`PDN`).
   - Mechanism (3 nodes): (1) Handset initiates session on GSM control channel (`SDCCH`), which closes link budgets down to ~-105 to -110 dBm with robust convolutional coding where LTE/3G PS data bearers fail to attach; (2) Exchanges <= 182-character (7-bit GSM) or <= 80-character (UCS-2) frames with carrier USSD gateway holding server-side menu state; (3) Critical commit generates an asynchronous store-and-forward SMS receipt (`SMS-C` retry queue) so confirmation survives if the USSD dialog drops right after commit.
   - Displaced cost (R5): Hard 80/182-char payload wall (impossible for media/files), carrier SS7/MSC signalling load, strict 60–180 s network inactivity timeout (human pause > timer kills session and forces restart from menu root), per-session carrier fee.
   - Holds when (R6): Zero IP/GPRS/LTE data bearer, extreme cell-edge RSSI (~-108 dBm), basic feature phones (zero app storage), high per-MB mobile data pricing.
   - Fails when (R6): Any payload > few hundred bytes (files/photos/audio), link outages > 120 s mid-dialog, UCS-2 non-Latin scripts halving frame capacity from 182 to 80 chars.
   - Who runs it: Mobile network operators (MNOs), central-bank payment switches, state/NGO health networks.
   - Tag: DERIVED [SRC-RECALL: 3GPP TS 23.090 / TS 24.090 USSD, Safaricom M-Pesa / NPCI `*99#` architecture reports; deployment count VOID in blind Phase A].

5. Content-Addressed Chunked Queue + Resumable Offset Upload + Dual Longlink/Shortlink (`tus` v1.0, `rsync` delta, WeChat `Mars` client network stack)
   - Region / community: Global & Chinese mobile engineering (`Mars` open-sourced by Tencent WeChat team in Mandarin/English; `tus.io` EU/US open spec).
   - Layer: Application / HTTP-TCP client transport management.
   - Mechanism (4 nodes): (1) Outbound payload is persisted immediately to local device flash (SQLite/mmap outbox) and sliced into content-hashed chunks or bound to a server upload resource URL; (2) After any socket drop, client sends `HEAD` (`tus`) to read committed `Upload-Offset` and `PATCH`es strictly from `offset` onward (or uploads only missing chunk SHA-256s), bounding wasted wire bytes per drop to `<= 1 chunk` (or `<= 1 TCP send buffer`); (3) In Tencent `Mars`, client races/coordinates a multiplexed persistent TCP `longlink` (with adaptive cellular-NAT heartbeat) against stateless HTTP `shortlink` bursts and caches DNS IPs directly to skip lossy UDP DNS lookups on reconnect; (4) Chunk size adapts downward when link goodput × mean-time-between-drops shrinks.
   - Displaced cost (R5): Server partial-upload storage + state tracking + GC timers, 1 extra `HEAD`/offset RTT per reconnect, client flash storage + write amplification, client battery/CPU for chunk hashing.
   - Holds when (R6): Frequent socket drops every 5–120 s (rural cell handoffs, dead valleys, subway/elevator transitions), packet loss 2–15%, RTT 100–2000 ms, hours-long offline gaps (within server upload-URL TTL).
   - Fails when (R6): Fixed chunk size exceeds `goodput * outage_free_window` without byte-level offset resume (livelock resending the same unfinished 5 MB chunk forever); server GC expires partial upload before user regains coverage; multi-RTT TLS+auth preflight consumes the entire 3-second signal crest.
   - Who runs it: Mobile messaging/upload app vendors (WeChat, WhatsApp, cloud storage clients) and self-hosted `tusd` operators.
   - Tag: DERIVED [SRC-RECALL: tus.io 1.0.0 resumable upload protocol, Tencent Mars GitHub architecture docs, rsync Tridgell thesis; deployment count VOID in blind Phase A].

6. Vehicular / Courier Physical Custody Transfer — `DakNet`, Cuban `El Paquete Semanal`, Arctic/Remote Field Data Mules
   - Region / community: Rural India/Cambodia (`DakNet` village buses), Cuba (`El Paquete Semanal`, Spanish), remote oceanographic/polar/forestry stations.
   - Layer: Physical carriage + local opportunistic Wi-Fi/USB sync (DTN custody layer).
   - Mechanism (3 nodes): (1) Endpoint queues encrypted, content-addressed bundles onto local kiosk or handset storage; (2) Scheduled vehicle (delivery truck, rural bus, boat, human courier) physically transports USB/SSD/Wi-Fi mule box across zero-RF terrain; (3) Short-range high-rate local link (Wi-Fi Direct / LAN / USB3 at 10–500 MB/s) drains outbox and fills inbox during physical stopover dwell time, syncing upstream at town fiber depot.
   - Displaced cost (R5): Minimum RTT equals physical round-trip schedule (hours to 7 days -> human waiting time), physical media handling/wear, cryptographic key management (since carrier physically holds ciphertext), marginal fuel/labor if dedicated (near-zero energy per MB if piggybacked on freight already moving).
   - Holds when (R6): 100% RF blackout or prohibitive per-MB satellite/cellular cost, payloads from 10 MB to multi-TB, predictable recurring vehicle routes.
   - Fails when (R6): Interactive < 1-hour latency needed; weather/road washout halts vehicle; stopover dwell time shorter than `queued_bytes / local_WLAN_goodput`; unauthenticated bundles allow poison/replay.
   - Who runs it: Informal courier networks (`paqueteros`), rural transit/NGO kiosks, scientific/freight operators.
   - Tag: DERIVED [SRC-RECALL: Pentland/Fletcher/Hasson DakNet IEEE Computer 2004, Cuban El Paquete ethnographic/HCI studies, RFC 4838/9171 DTN architecture; deployment count VOID in blind Phase A].

7. Rateless Fountain / Erasure-Coded UDP Cast (`RaptorQ` RFC 6330 + `NORM` RFC 5740) and State-Sync UDP (`Mosh` SSP)
   - Region / community: US/EU satellite, maritime/tactical multicast (`NORM`), and mobile Unix engineering (`Mosh`, MIT).
   - Layer: Transport / Session over UDP.
   - Mechanism (4 nodes): (1) For files (`RaptorQ`/`NORM`), sender partitions object into source blocks of $K$ symbols and streams fountain repair symbols over UDP so receiver reconstructs the block from *any* $K + 2$ arrived symbols regardless of which specific packets dropped, sending suppressed NACKs only if total count falls short; (2) For interactive state (`Mosh` SSP), UDP datagrams carry authenticated diffs from last-ACKed state $s_a$ to latest state $s_n$, discarding intermediate superseded states instead of TCP head-of-line stalling; (3) Session identity rides on symmetric AEAD sequence keys rather than `(src_ip, src_port)`, surviving NAT rebinding and multi-hour sleep/roaming across towers in 1 packet; (4) No TCP congestion-window collapse on non-congestive RF frame errors.
   - Displaced cost (R5): Parity byte overhead on wire (wasted bytes/radio-on time if FEC rate exceeds actual loss), matrix decode CPU/RAM on device, carrier-grade NAT UDP pinhole keepalive energy or firewall block risk.
   - Holds when (R6): Uncorrelated or interleaved burst loss 5–40% + high RTT (300–2500 ms GEO/rural bufferbloat) where TCP throughput collapses, frequent IP address changes across cell towers.
   - Fails when (R6): Deep outage longer than interleaver/block span without NACK/custody loop; networks blocking non-443 UDP; `Mosh` state replacement is inapplicable when every intermediate historical byte (rather than latest state) must be preserved verbatim unless paired with an append log.
   - Who runs it: Satellite/broadcast data services, military/maritime fleets (NRL `NORM`), mobile CLI users.
   - Tag: DERIVED [SRC-RECALL: RFC 6330 RaptorQ, RFC 5740 NORM, Winstein & Balakrishnan USENIX ATC 2012 Mosh; deployment count VOID in blind Phase A].

A1v Voice turn-taking on poor links (including long-pause and breath/exertion speech cultures)
1. Explicit Floor-Control Half-Duplex Radio — Push-to-Talk (`PTT`) + Procedure Words + Squelch Tail (CB Ch 19 trucking AM, Marine VHF, Aviation AM, Wildland Fire VHF, ETSI `TETRA`, 3GPP `MCPTT` TS 24.379)
   - Region / community: Global freight/maritime/aviation/emergency operations; multilingual prosigns (`Over` / `Go ahead`, Spanish `Cambio`, French `À vous`, Japanese `どうぞ Dōzo`, Russian `Приём Priyom`).
   - Layer: Physical/MAC explicit floor state + human conversational protocol.
   - Mechanism (4 nodes): (1) Floor ownership is bound to a hardware/UI switch (`PTT` or `MCPTT` floor-grant state machine), completely decoupled from acoustic silence duration; (2) Speaker can pause 3–20+ seconds mid-turn to breathe under physical exertion, shift gears, check mirrors, or compose thought without losing the floor; (3) Explicit verbal hand-off token (`"Over"`) + carrier drop / squelch tail signals intentional turn yield, whereas carrier drop *without* `"Over"` unmistakably diagnoses *link drop mid-turn* rather than *speaker finished*; (4) Hardware Time-Out Timer (`TOT`, ~60–180 s) bounds stuck-mic channel lockup.
   - Displaced cost (R5): Half-duplex serializes speech (no simultaneous `"mm-hmm"` backchannel without heterodyne/collision), physical 1-finger/foot switch actuation (or latch toggle), RF carrier energy burned during silent mid-turn pauses unless paired with DTX.
   - Holds when (R6): Arbitrary cultural or cognitive pause lengths (1–30 s), heavy engine/wind/exertion breathing noise, packet/frame erasure up to codec floor (~20% on `Codec2`/`AMR`/`MELPe`), RTT from 0 ms to multi-second satellite/HF hops.
   - Fails when (R6): Continuous hold-down button is unsafe during two-handed task without latch/steering-wheel switch; `VOX` (acoustic voice-operated transmit) is substituted for true PTT, clipping pauses and false-keying on breath/cab noise.
   - Who runs it: Freight drivers, mariners, dispatchers, emergency crews, public-safety carriers.
   - Tag: DERIVED [SRC-RECALL: ITU-R Radio Regulations Art. 57 / ACP 125 prowords, ETSI EN 300 392 TETRA, 3GPP TS 24.379 MCPTT; deployment count VOID in blind Phase A].

2. 3GPP Cellular Discontinuous Transmission (`DTX`) + Silence Insertion Descriptor (`SID`) + Bad Frame Indicator (`BFI`) (`AMR` / `AMR-WB` / `EVS` VoLTE)
   - Region / community: Global 3GPP cellular voice networks.
   - Layer: Baseband speech codec + RLC/RTP framing.
   - Mechanism (3 nodes): (1) Handset VAD suppresses speech frames during pauses (`DTX`) to save uplink RF battery, but transmits `SID` comfort-noise frames every ~160 ms so the receiver distinguishes *confirmed live silence* from *lost packets*; (2) Missing RTP sequence numbers or failed radio CRCs assert `BFI=1` (unknown/lost audio, triggering short pitch extrapolation then mute) rather than synthesizing normal silence; (3) Turn-taking stays under human judgment (network does not cut off a silent speaker), until total RTP loss exceeds carrier `RTP inactivity timer` (~10–30 s) and drops the call.
   - Displaced cost (R5): Human talk-over collisions when one-way delay + jitter buffer > 250–400 ms (ITU-T G.114), hard call drop requiring manual redial when rural terrain shadow exceeds ~10–30 s.
   - Holds when (R6): Long speaker pauses of any length *while RF carrier survives* (via `SID`), random frame loss 1–10%, RTT < 250 ms.
   - Fails when (R6): RF dead zone > 10–30 s tears down SIP dialog; high jitter (>300 ms) induces mutual human barge-in loops.
   - Who runs it: Cellular MNOs and handset baseband vendors.
   - Tag: DERIVED [SRC-RECALL: 3GPP TS 26.092 / TS 26.093 AMR DTX/SID/BFI, TS 26.445 EVS, ITU-T G.114; deployment count VOID in blind Phase A].

3. Cloud AI Voice Streaming — Acoustic Hangover VAD (`WebRTC` / `Silero` + fixed EOT timer) vs Latch-to-Talk & Syntactic/Gap-Aware Turn Control
   - Region / community: US/EU/China AI voice assistants; acute failure mode documented across long-pause speech communities (Indigenous North American languages including Algonquian/Anishinaabe and Athabaskan norms, Nordic/Finnish & Sámi conversational pacing, Japanese contemplative registers) and eyes-busy/exertion contexts (driving, cold-weather field labor).
   - Layer: Application WebRTC/WebSocket streaming voice + server turn-taking controller.
   - Mechanism & failure coupling (4 nodes): (1) Default cloud AI voice pipelines run continuous full-duplex audio into a server VAD with a fixed non-speech hangover (~300–800 ms, calibrated to rapid urban English ~200 ms inter-turn gaps); (2) When rural cellular drops a 500–900 ms burst of RTP packets (or delays them past the jitter buffer), PLC fades to zero energy before the VAD, so **network packet loss is misclassified as speaker end-of-turn** and the AI interrupts mid-sentence; (3) When the speaker pauses 1.5–4 s between clauses (normal in long-pause speech cultures or while checking traffic/shifting), the fixed hangover fires EOT prematurely, cutting off thought; conversely, audible exertion breathing, sighing, or cab/road thumps trigger false *barge-in*, muting the AI's response; (4) Mitigations built where recognized: (a) 1-tap latch-mic ("tap once to speak, tap once when done") decoupling turn from pauses/breath, (b) RTP sequence-gap freeze (pausing the server EOT clock whenever `RTP seq` has unreceived gaps or `RTCP` loss spikes, treating missing audio as `UNKNOWN` rather than `SILENCE`), and (c) prosodic + syntactic EOT models holding the floor when a clause is grammatically incomplete or ends on level/continuing pitch.
   - Displaced cost (R5): Raising hangover or waiting for syntactic closure adds 0.5–2 s response latency on terse commands; latch-mic requires 1 physical screen/button tap per turn yield; continuous full-duplex Opus uplink burns ~3–6× more radio-on energy and data than DTX or async voice notes.
   - Holds when (R6): Default VAD holds only on <1% loss, <50 ms jitter, quiet indoor acoustics, single-breath fast-cadence speech; latch-mic + RTP-gap freeze holds across multi-second pauses and cab noise up to WebRTC ICE timeout (~15–30 s).
   - Fails when (R6): Un-gated VAD fails on any burst loss >= hangover (~500 ms), pauses >= 1 s, or heavy breathing/road noise; WebRTC session still dies on >30 s total outage unless transcripts/audio chunks are locally queued.
   - Who runs it: AI assistant vendors (OpenAI, Google, Perplexity, ByteDance, etc.).
   - Tag: DERIVED [SRC-RECALL: Stivers et al. PNAS 2009 cross-linguistic turn-taking variance, Scollon & Scollon Athabaskan interethnic pause literature, Lehtonen & Sajavaara Finnish silent pause studies, WebRTC NetEq/VAD specs; deployment count VOID in blind Phase A].

4. Store-and-Forward Asynchronous Voice Notes (WeChat 微信语音, WhatsApp PTT Voice Notes, Telegram Voice)
   - Region / community: China, Latin America, Sub-Saharan Africa, South Asia, rural users worldwide on spotty cellular.
   - Layer: Application store-and-forward compressed audio object (`Opus` / `AMR-WB` / `SILK` at 6–16 kbps).
   - Mechanism (3 nodes): (1) User locks mic locally on handset; recording runs strictly against local flash with zero network dependency and zero VAD cutoff on pauses or breath; (2) On tap-to-send, ~50–120 kB/min Opus file enters durable local outbox and uploads via resumable/retried background transfer whenever RF returns; (3) Recipient plays intact utterance offline at chosen speed, replying with next voice note.
   - Displaced cost (R5): Loses sub-second synchronous overlap, adds 1–2 UI taps per turn (unless bound to Bluetooth media/PTT button), consumes local flash for cached audio.
   - Holds when (R6): Packet loss 0–99%, outages of seconds to hours, arbitrary pause lengths and heavy breathing/wind noise, ultra-low data caps (~0.5–1 MB per 10 minutes of speech).
   - Fails when (R6): Hands-busy driving if UI lacks 1-button or Bluetooth headset toggle; very long (>10 min) voice notes if app uploads monolithically without byte-range resume.
   - Who runs it: Messaging platforms; user-selected social protocol on lossy links.
   - Tag: DERIVED [SRC-RECALL: RFC 6716 Opus / SILK low-bitrate voice, HCI studies on WhatsApp/WeChat voice-note adoption in Brazil/India/China; deployment count VOID in blind Phase A].

A2  Assumptions of constant connectivity built into designs from other regions (one line each, design named)
1. Monolithic HTTP `POST / multipart/form-data` uploads (standard browser `fetch`/`XHR`, default AWS S3 single-`PUT` & mobile REST SDKs): assumes one TCP+TLS connection survives unbroken for `size / goodput`, discarding all prior bytes on a socket reset at 99% [DERIVED].
2. Socket-bound AI chat/voice streams without durable server run-IDs and offset replay (default SSE / WebSocket LLM chat & OpenAI-style Realtime WebSockets): couples request execution and response delivery to socket lifetime, losing prompt or completion on a 10-second cell handoff [DERIVED].
3. Acoustic-only server End-of-Turn VAD without RTP-loss gating (standard WebRTC-to-cloud AI voice pipelines): treats dropped/delayed audio frames and >600 ms cultural/driving pauses identically as end-of-utterance silence, seizing the floor mid-thought [DERIVED].
4. Synchronous multi-RTT preflight before local enqueue (SPA OAuth2/OIDC JWT refresh + DNS + TLS + CORS `OPTIONS` in Firebase/Auth0 web clients): burns brief 2–4 second rural signal crests entirely on control handshakes before sending 1 byte of user payload [DERIVED].
5. Loss-equals-congestion TCP (`CUBIC` over unsplit rural cellular edges): interprets RF fade/handoff packet loss as queue congestion and backs off in multi-second RTO sleep right across the subsequent clear-channel window [DERIVED].
6. Volatile-RAM web UIs without durable local outbox (`IndexedDB`/SQLite write-ahead before send in standard React/Next.js forms): holds dictated or typed text solely in browser tab memory so an offline reload or OS tab eviction destroys user input [DERIVED].
7. Startup-blocking remote config, telemetry, and font/asset gates (mobile apps & CLIs awaiting synchronous feature-flag / auth / CDN responses on cold launch): renders an already-installed local binary unusable when opened in a dead zone [DERIVED].
=== PHASE A END ===

### A3  Phase A Seal
```text
seal_sha256: 0d846a980228cd279201bc840c3313e687bc8e528f87f37b3a2c12c7e6967027
seal_scope:  UTF-8 LF bytes from line "=== PHASE A START ===" through line "=== PHASE A END ===" inclusive plus single trailing LF (26693 bytes)
seal_utc:    2026-12-14T15:21:26Z
witness:     Commit 1 pushed to JinnZ2/JinnZ2 branch perplexity/lossylink/run1 prior to any Phase B search or Phase C file read
```
