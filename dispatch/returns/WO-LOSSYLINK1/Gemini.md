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

---

## PHASE B — Sourced Checklist & Verification (committed prior to opening Phase C specs/returns)

### B1  Checklist families (a–k)

#### a. Store-and-forward messaging (offline-first queue on device, sync when link returns)
- **Used in regions/communities:** Y (North America, Latin America/Amazonia, Europe, China, post-Soviet/CIS, maritime/off-grid).
- **Named deployments:** Winlink Global Radio Email (`B2F` over HF/VHF/Iridium); Rhizomatica `HERMES` (**nearly 90 radios** serving Waorani communities in Ecuadorian Amazon + 3 networks built in Brazil/Ecuador 2021–2022 + deployments in Bangladesh fishing communities and Central African Republic — deployment rule: installed radio units reported in Zeli/ARDC 2026-11-17 & CN Learning 2023; global Winlink user count `VOID: not read from primary registry`); FidoNet `FTN` (`Binkp` FTS-1026); Tencent WeChat (`Mars` client local queue); `Briar` (offline Bluetooth/Wi-Fi/SD sync; maintenance mode announced 2026-07-09, node count `VOID: unpublished by design, decentralized`).
- **Mechanism & displaced cost (R5):** Client writes outbound messages/attachments to durable local storage (`B2F` outbox, FTN `.pkt` spool, or SQLite outbox), compresses, and transmits asynchronously when link opens; intermediate gateways hold custody. Displaced cost moves to endpoint/gateway flash storage, hours-to-days delivery latency, and periodic poll/beacon energy.
- **Holds when / fails when (R6):** Holds across 99% downtime, multi-day outages, RTTs of seconds to hours, and 50 bps–10 Mbps links. Fails when synchronous request-response state is required within seconds, or when gateway spool TTL expires before recipient polls.
- **Source + read depth:** `https://winlink.org/B2F` (`FULL_TEXT`); `https://zeli.app/story/50452037` & `https://www.arrl.org/arrlletterissue?issue=2026-11-19` (`SNIPPET`/`SECTION`); `https://brainpatchworkdx.com/viewtopic.php?t=12` FTS-1026 (`SECTION`); `https://getuncabled.com/networks/briar` (`SECTION`).
- **Tag:** OBSERVED.

#### b. Delay/disruption-tolerant networking (Bundle Protocol, custody transfer, data mules)
- **Used in regions/communities:** Y (US/EU/Japan space & disaster research, rural India & Cambodia `DakNet`, Amazonia riverboat/telemedicine mules).
- **Named deployments:** IETF Bundle Protocol v7 (`RFC 9171`, replacing `RFC 5050`); `DakNet` **Bhoomi** land-records bus network in Doddaballapur, Karnataka, India (~10 villages per public bus up to 40 km radius, `$243`/village equipment cost) and **15 solar-powered village schools, telemedicine clinics, and governor's office** in northern Cambodia via Honda motorcycles and an ox cart to a `256 KB/s` satellite hub in Ban Lung (deployment count rule: villages/sites explicitly enumerated in Pentland, Fletcher & Hasson 2004 MIT TR-565).
- **Mechanism & displaced cost (R5):** Application Data Units are wrapped in immutable primary blocks + optional CRC (`RFC 9171`; custody transfer migrated from `RFC 5050` flags to bundle-in-bundle encapsulation `BIBE`) and carried hop-by-hop across intermittent contacts or physical vehicles (`DakNet` MAP: Linux PC + `802.11b` + 100 mW amp + `512 MB` CF card, transferring **20.9 MB unidirectional / up to ~41.8 MB bidirectional** in an average **2 min 34 s** drive-by contact at **2.47 Mbps** goodput). Displaced cost: multi-hour/day bus-schedule RTT, custodian flash storage (`512 MB`+ per mule), and bundle header/encapsulation overhead.
- **Holds when / fails when (R6):** Holds under 100% wide-area RF absence, multi-hour/day outages, and $0/MB carrier fees. Fails when drive-by contact duration × WLAN goodput (`~20.9 MB` per pass in 802.11b `DakNet`) is smaller than queued volume, or when physical vehicle route stops.
- **Source + read depth:** `https://hd.media.mit.edu/tech-reports/TR-565.pdf` (`FULL_TEXT`); `https://www.rfc-editor.org/info/rfc9171/` (`SECTION`).
- **Tag:** OBSERVED.

#### c. SMS / USSD / cell-broadcast data paths (signalling-channel transport)
- **Used in regions/communities:** Y (East/West Africa, South Asia, global GSM/LTE edge; China satellite short-message counterpart under `j`).
- **Named deployments:** `3GPP TS 23.090` / `TS 23.038` USSD (`M-Pesa` Kenya, India NPCI `*99#` — subscriber deployment counts `VOID: primary regulator statistical bulletin not opened in this run`).
- **Mechanism & displaced cost (R5):** Packs `160 octets` into **182 7-bit GSM default-alphabet characters** (`(160 * 8) / 7 = 182.8`) over cellular NAS/MAP signalling channels; 8-bit binary TP-UD carries up to `140 octets` (`3GPP TS 23.038` V19.0.0). Requires no IP PDN bearer attachment. Displaced cost: hard `140–160 octet` payload ceiling, carrier MSC/HLR signalling load, and server session-timer drop (~60–180 s) if user pauses too long.
- **Holds when / fails when (R6):** Holds on 2G/edge voice-only coverage (~-105 dBm) with zero packet-data bearer and zero smartphone RAM. Fails for any file/photo/audio upload (>160 bytes) or outages > session timer.
- **Source + read depth:** `https://www.etsi.org/deliver/etsi_ts/123000_123099/123038/19.00.00_60/ts_123038v190000p.pdf` (`SECTION`).
- **Tag:** OBSERVED.

#### d. Resumable / chunked uploads (byte-range resume, content-addressed chunks, per-chunk ACK)
- **Used in regions/communities:** Y (US/EU/global web & mobile cloud infrastructure).
- **Named deployments:** `tus` v1.0.0 (`tusd`, Transloadit, Vimeo, Supabase Storage, Plone, Altinn Norway broker; exact active endpoint count `VOID: no central registry`); IETF `draft-ietf-httpbis-resumable-upload`; Google Cloud Storage / Drive / YouTube resumable upload protocol (`308 Resume Incomplete`); FidoNet `Binkp` (`M_FILE` / `M_GET` offset).
- **Mechanism & displaced cost (R5):**
  - `tus 1.0.0`: `POST` creates resource (`201 Created` + `Location`); `PATCH` streams `application/offset+octet-stream` at `Upload-Offset`; server **SHOULD store as much received data as possible** even if cut mid-stream; after drop, `HEAD` (`Cache-Control: no-store`) returns exact persisted `Upload-Offset`, and next `PATCH` continues there (`409 Conflict` on offset mismatch; optional `Upload-Checksum` returns `460 Checksum Mismatch` without advancing offset; `Upload-Concat: partial|final` enables parallel chunks).
  - `GCS Resumable Upload`: Session URI valid **7 days**; chunks must be multiples of **256 KiB** (docs recommend **≥8 MiB**); after drop, empty `PUT` with `Content-Range: bytes */OBJECT_SIZE` returns `308 Resume Incomplete` + `Range: bytes=0-<last_persisted>` (or **no `Range` header** if 0 bytes persisted yet), resuming at `upper + 1`.
  - Displaced cost: 1 status-check RTT (`HEAD` or empty `PUT`) per drop, server partial-file retention (up to 7 days on GCS) + GC, and wasted wire bytes up to uncommitted chunk granularity (`<= 8 MiB` if using GCS recommended chunk size!).
- **Holds when / fails when (R6):** `tus` byte-stream persistence holds even when links drop every 2–5 s (any bytes reaching the socket advance `Upload-Offset`); fixed-chunk protocols fail when `chunk_size / uplink_goodput > mean_time_between_drops` (e.g., 8 MiB chunk on 256 kbps link needing 256 s unbroken window) or when outage exceeds 7-day session TTL.
- **Source + read depth:** `https://tus.io/protocols/resumable-upload` (`FULL_TEXT`); `https://docs.cloud.google.com/storage/docs/performing-resumable-uploads` (`FULL_TEXT`).
- **Tag:** OBSERVED.

#### e. UDP-based reliable transports (QUIC connection migration, fountain/normative UDP, state-sync)
- **Used in regions/communities:** Y (Global HTTP/3 mobile clients, satellite/tactical multicast, mobile SSH replacement).
- **Named deployments:** IETF `QUIC` v1 (`RFC 9000`); `RaptorQ` (`RFC 6330`) + `NORM` (`RFC 5740`); `Mosh` SSP; Tencent `Mars` hybrid stack (`Tencent/mars` for WeChat — user count `VOID: primary filing not opened`).
- **Mechanism & displaced cost (R5):** `QUIC` (`RFC 9000`) decouples transport streams (removing cross-stream TCP head-of-line blocking) and uses Connection IDs so clients migrate across IP/port changes (Wi-Fi -> cellular or NAT rebind) without a new TLS/TCP handshake. Displaced cost: per-packet AEAD CPU, UDP path validation (`PATH_CHALLENGE`/`PATH_RESPONSE`), and middlebox UDP throttling/blocking fallback to TCP.
- **Holds when / fails when (R6):** Holds across brief NAT/IP transitions and moderate multi-stream packet loss (1–10%). Fails across multi-minute blackouts (idle timeout closes QUIC connection, requiring application-layer byte-offset resume like `tus` anyway!) and under non-congestive high RF loss where QUIC congestion control still throttles `cwnd`.
- **Source + read depth:** `https://www.rfc-editor.org/rfc/rfc9000.html` (`SECTION`); `https://github.com/Tencent/mars` (`SECTION`).
- **Tag:** OBSERVED.

#### f. Receiver-driven or message-based transports (grant scheduling, shortest-message-first)
- **Used in regions/communities:** Y in US/EU low-RTT datacenter fabrics; **N / UNKNOWN on wide-area lossy rural radio links** (documented scope mismatch!).
- **Named deployments:** `Homa` (`Montazeri et al., ACM SIGCOMM 2018`, Linux kernel module & `draft-ousterhout-tsvwg-homa-00`), `pFabric` (`SIGCOMM 2013`), `NDP` (`SIGCOMM 2017`) — production WAN deployment count `VOID: datacenter-scoped literature`.
- **Mechanism & displaced cost (R5):** Sender transmits first `RTTbytes` ("unscheduled bytes") blindly; receiver schedules remaining bytes via explicit per-packet `GRANT` packets implementing Shortest Remaining Processing Time (`SRPT`) across switch priority queues, sustaining 2–33% higher load than `pFabric`/`pHost`/`NDP` in datacenter simulations. Displaced cost: 1 `GRANT` control packet per scheduled `DATA` packet on the reverse path + switch priority-queue dependency.
- **Holds when / fails when (R6):** Holds in microsecond-RTT low-loss datacenter leaf-spine topologies where receiver downlink is the bottleneck. **Fails on high-RTT / asymmetric / lossy cellular or HF links**: when RTT is 100–2000 ms, `RTTbytes` either encompasses the whole short message (degenerating to blind unscheduled blast!) or stalls waiting full RTTs whenever a `GRANT` drops on the lossy reverse path.
- **Source + read depth:** `https://arxiv.org/html/1803.09615v2` (`SECTION`).
- **Tag:** OBSERVED (with DERIVED failure boundary on lossy WAN).

#### g. Mesh / ad-hoc / device-to-device (LoRa, Wi-Fi Direct, Bluetooth LE, community mesh)
- **Used in regions/communities:** Y (EU/US/ANZ/LatAm/Asia off-grid LoRa & community Wi-Fi; protest/disaster P2P).
- **Named deployments:** `Meshtastic` (LoRa P2P firmware across 30+ regional regulatory profiles in `meshtastic.org/docs`); `Briar` (Bluetooth + Wi-Fi + SD + Tor, Android/Desktop beta); `Bitchat` (BLE mesh up to 7 hops, capped at 5 in dense graphs) — active node counts `VOID: decentralized, unpublished`.
- **Mechanism & displaced cost (R5):** `Meshtastic` uses managed flooding over sub-GHz LoRa (`LONG_FAST` default SF11 / 250 kHz ~ `1.07 kbps`, ~`200-char` messages, `hop_limit` default `3`, max `7`; each relay decrements hop limit and suppresses heard packet IDs). `Briar` syncs E2EE Bramble database directly over Bluetooth (~10 m), local Wi-Fi, or SD card without central servers. Displaced cost: severe regulatory airtime caps (`EU_868` / `EU_433` **10% hourly duty cycle** = max 6 min TX/hr; `EU_866` **2.5%** for non-routers; firmware halts TX when reached), unencrypted LoRa packet headers, extra LoRa board hardware (`Meshtastic`), and Android background battery drain (`Briar`).
- **Holds when / fails when (R6):** `Meshtastic` holds over 1–30+ km line-of-sight per hop with zero infrastructure for short text/telemetry; fails on files/audio (>few kB exhausts 10% duty cycle and causes broadcast collisions above 3–7 hops). `Briar`/BLE holds at 0 $/MB in 10–80 m proximity; fails across kilometre rural gaps without human movement.
- **Source + read depth:** `https://meshtastic.org/docs/configuration/radio/lora/` (`SECTION`); `https://meshtastic.org/docs/getting-started/initial-config/` (`SECTION`); `https://getuncabled.com/compare/meshtastic-vs-bitchat-and-briar` (`SECTION`).
- **Tag:** OBSERVED.

#### h. Compression or reduction before send (LZHUF, 14-bit char packing, delta sync, low-bps codecs)
- **Used in regions/communities:** Y (universal across HF, satellite short-message, dial-up, and mobile apps).
- **Named deployments:** Winlink `B2F` (`LZHUF` batching up to **5 messages** into one compressed archive); `BDS-3` sensor/text compression (packing 16-bit `GB2312` Chinese characters into **14 bits/char** = 87.5% bit ratio to fit 1,000 chars inside the exact `14,000-bit` RSMC frame); `rsync` rolling+strong delta; `Opus`/`Codec2` voice compression.
- **Mechanism & displaced cost (R5):** Shrinks wire payload prior to link framing. Displaced cost: endpoint CPU/battery, error-propagation blast radius if outer stream is not chunked (corrupting byte 10 of a monolithic LZHUF block invalidates downstream decompression unless resumed identically), and lossy perceptual degradation (when down-scaling images/audio).
- **Holds when / fails when (R6):** Holds whenever payload has redundancy (text/JSON/uncompressed bitmaps shrink 2–10×). Fails on already-compressed media (JPEG/MP4/Opus/encrypted blobs yield ~0% gain while burning CPU) or when sender re-compresses non-deterministically before resume (invalidating byte offsets!).
- **Source + read depth:** `https://winlink.org/B2F` (`FULL_TEXT`); `https://dl.acm.org/doi/10.1145/3776865.3776900` (`SECTION`).
- **Tag:** OBSERVED.

#### i. Physical carriage of data (sneakernet, USB/SD exchange, vehicular data mules)
- **Used in regions/communities:** Y (Rural India, Cambodia, Cuba, Amazonia, polar/oceanographic stations, `Briar` memory-card transport).
- **Named deployments:** `DakNet` (Karnataka Bhoomi buses + 15 Cambodia sites); `Briar` SD-card sync; Cuban `El Paquete Semanal` (`VOID` on exact courier count: primary fieldwork paper not opened in Phase B).
- **Mechanism & displaced cost (R5):** Flash/disk media rides existing physical transport; see `B1.b` (`20.9 MB` per 154 s bus stopover in 2003 802.11b `DakNet`, scaling to multi-GB/TB on modern USB3/Wi-Fi 6). Displaced cost: latency lower-bounded by vehicle schedule, physical loss/seizure exposure requiring authenticated encryption at rest.
- **Holds when / fails when (R6):** Holds for arbitrarily large payloads under complete RF denial. Fails for sub-hour interactive turns or impassable roads.
- **Source + read depth:** `https://hd.media.mit.edu/tech-reports/TR-565.pdf` (`FULL_TEXT`); `https://getuncabled.com/networks/briar` (`SECTION`).
- **Tag:** OBSERVED.

#### j. Methods from Phase A fitting none of a–i cleanly
1. **Navigation-Constellation RDSS Single-Burst Messaging (`BeiDou-3` RSMC / GSMC):** Uses `3 GEO` satellites (Asia-Pacific RSMC: **14,000 bits / 1,000 Chinese chars**, terminal TX **≤ 3 W**, reception sensitivity **-125 dBm** vs `-97 dBm` LTE Cat.1, max inbound `12,000,000/h`, outbound `6,000,000/h`, response time `≤ 1 s` / delivery `≤ 2 s`, service interval **30 s** to minute-level civilian cap) and `14 MEO` satellites (Global GSMC: **560 bits / 40 Chinese chars**) — single connectionless L-band burst with zero IP/TCP/PDN session setup (`http://en.beidou.gov.cn/WHATSNEWS/202008/t20200803_21013.html`, `https://files.igs.org/pub/resource/pubs/workshop/2022/TourdelIGS4_06_Zhu.pdf`, `https://dl.acm.org/doi/10.1145/3776865.3776900`, `SECTION`) [OBSERVED].
2. **Idempotent State-Synchronization Transport (`Mosh` SSP) & Rateless Fountain Erasure Coding (`RaptorQ` RFC 6330):** Replaces byte-stream order preservation with latest-object diff sync (`Mosh`) or order-agnostic symbol counting (`K + ε` symbols reconstruct block without per-packet ARQ) [OBSERVED / SRC-RECALL for Mosh ATC '12; `RFC 9000` contrasted at `SECTION`].

#### k. Voice turn-taking under loss (documented product & standard behaviour)
- **3GPP `MCPTT` (`TS 24.379` V15.13.0 / V19.5.0 & `TS 24.380` V13.13.0):** Explicit state-machine floor control (`Floor Request`, `Floor Granted`, `Floor Taken`, `Floor Idle`, `Floor Release`) run by the **Media-floor control entity** (server or off-network arbitrator). Floor request retry timer `T101` (typical `1 s`, `C101=3`); receive-side **end-of-RTP-media timer `T103` (typical `4 s`, reset on every received RTP packet)** — lost RTP packets do NOT immediately forfeit the floor until `T103` (`~4 s`) expires without `Floor Idle`! Explicit PTT press/release controls turn (`https://www.etsi.org/deliver/etsi_ts/124300_124399/124380/13.13.00_60/ts_124380v131300p.pdf`, `https://github.com/openMCX/openmcx-client/blob/main/android/docs/wire/phase2-mcptt.md`, `SECTION`) [OBSERVED].
- **Cloud Voice AI Frameworks (`LiveKit Agents`, `Silero VAD`, `Pipecat`, `OpenAI server_vad`, `Li & Shi 2026`):**
  - *Where VAD runs:* Commonly **server-side** (`OpenAI server_vad`, `LiveKit Agents` Silero plugin, `Sarvam` server VAD), after network/jitter-buffer decode; `WebRTC VAD` (10/20/30 ms GMM) or `Silero VAD` (30/32 ms ONNX) can also run client-side.
  - *Documented silence hangover defaults:* `Silero get_speech_timestamps` raw default = **`100 ms`**; `Pipecat` `stop_secs` = **`200 ms`**; `LiveKit` `min_silence_duration` floor = **`250 ms`**, Silero plugin default = **`550 ms`** (+ `min_delay` endpointing wait = **`300 ms`**); `OpenAI server_vad` documented example = **`500 ms`**; industry deployed silence-timeout range = **`500–1000 ms`** (`Skantze 2021`, cited in `arXiv:2609.04225`).
  - *How lost/late packets are treated:* In `LiveKit` architecture (`evalgent` / `LiveKit` docs), uplink network + jitter buffer sits *upstream* of `VAD` ("Not measured by the agent"), so jitter-buffer underrun / PLC mute feeds zero/quiet PCM directly into server VAD; whether commercial proprietary assistants (`ChatGPT Voice`, `Gemini Live`) gate VAD on RTP sequence gaps is **`UNKNOWN` (no public wire/server spec)**.
  - *Measured failure rate of silence-only VAD (`Li & Shi 2026, arXiv:2609.04225`, `FULL_TEXT`):* At `500 ms` timeout, `Silero VAD` commits **12.3–13.5 false fires per speech-minute** with **88–96% speaker resume-after-fire** (meaning almost every fire interrupted an unfinished speaker!). Even at `1000 ms` timeout, `Silero VAD` commits **4.4–5.5 false fires/min** (`73–85%` resume-after-fire), and conversational-only EOT models prematurely cut off a dictated 10-digit phone number **4.96 times per number**.
  - **Sources + read depth:** `https://arxiv.org/html/2609.04225` (`FULL_TEXT`); `https://docs.livekit.io/agents/logic/turns/turn-detector/` & `https://docs.livekit.io/agents/logic/turns/vad/` (`SECTION`); `https://www.cekura.ai/blogs/what-is-silero-vad` (`SECTION`).
  - **Tag:** OBSERVED.

---

### B2  Verification of Phase A items against opened sources + Overlap Count

| Phase A item | Verdict | Verification details & exact corrections from opened sources | Source & Read Depth |
|---|---|---|---|
| `A1.1` Winlink `B2F` + `HERMES` / `VARA` | **PARTIAL (held + 2 refinements)** | Store-and-forward + multi-message compression + byte-offset resume + Amazonian `HERMES` deployment **HELD** (~90 Waorani radios + Brazil/Ecuador/Bangladesh/CAR). **Refinement 1:** `winlink.org/B2F` specifies **LZH / LZHUF** (`B2Compress.exe`, up to 5 messages/bundle), *not* LZMA. **Refinement 2:** Byte-offset resume (`!offset` + `<SOH><len><title><NUL><offset><NUL>`) and **CRC-16** (2-byte LE) live in the inherited FBB B1/B2 block framing (`FS` response), not defined anew on the `B2F` web page; `HERMES` SDR is **25 W** and added open-source `Mercury` modem in May 2026. | `winlink.org/B2F` (`FULL_TEXT`), `fbb-forwarding-protocol.md` (`SECTION`), `hermes.radio` & `zeli.app` (`SECTION`) |
| `A1.2` BeiDou RDSS Short Message (`北斗短报文`) | **PARTIAL (held + power/global numbers refined)** | Connectionless L/S-band GEO burst + duty-cycle cooldown + 1,000 Chinese chars (`14,000 bits`) on BDS-3 regional **HELD**; BDS-2 `1,680 bits` (~120 chars) **HELD**. **Refinement:** BDS-3 reduced terminal TX power to **≤ 3 W** (1/10 of BDS-2, lower than Phase A's `2–10 W` range), reception sensitivity `-125 dBm`, service interval `30 s` (minute-level civilian cap), plus BDS-3 Global MEO short message at **560 bits (40 Chinese chars)**. | `TourdelIGS4_06_Zhu.pdf` (`SECTION`), `en.beidou.gov.cn` (`SECTION`), `ACM 3776865.3776900` (`SECTION`) |
| `A1.3` FidoNet `FTN` + `ZMODEM` / `Binkp` | **HELD** | `FTS-1026` (`Binkp/1.0`) explicitly specifies `M_FILE "<filename> <file_size> <unixtime> <file_offset>"` and crash recovery via receiver `M_GET "<filename> <size> <unixtime> <offset>"` forcing `seek()` without resending prior bytes. | `fts-1026.001` (`SECTION`) |
| `A1.4` GSM/3GPP `USSD` (`*xxx#`) | **HELD** | `3GPP TS 23.038` V19.0.0 confirms exact **182 7-bit characters** packed in `160 octets` (`140 octets` for 8-bit binary) referencing `3GPP TS 23.090`. | `ETSI TS 123 038 V19.0.0` (`SECTION`) |
| `A1.5` Resumable Chunked (`tus` 1.0 + `Tencent Mars`) | **HELD** | `tus 1.0.0` `POST` -> `HEAD` (`Upload-Offset`, `Cache-Control: no-store`) -> `PATCH` (`application/offset+octet-stream`, `Upload-Checksum` `460`, `Upload-Expires` `410`) and `Tencent/mars` dual `longlink`/`shortlink` mobile C++ stack both **HELD** verbatim. | `tus.io/protocols/resumable-upload` (`FULL_TEXT`), `github.com/Tencent/mars` (`SECTION`) |
| `A1.6` Vehicular Data Mules (`DakNet` / `El Paquete`) | **HELD (DakNet) / VOID (El Paquete primary)** | `DakNet` bus/motorcycle/ox-cart store-and-forward in India & Cambodia **HELD** with exact measured numbers (`20.9 MB` / `154 s` session / `2.47 Mbps` goodput). Cuban `El Paquete` kept `VOID` in Phase B (no primary ethnographic study opened). | `MIT TR-565` (`FULL_TEXT`) |
| `A1.7` Rateless UDP (`RaptorQ`/`NORM`) & `Mosh` | **PARTIAL (QUIC opened; RaptorQ/NORM/Mosh un-fetched)** | UDP path-migration concept verified in `RFC 9000` (`SECTION`); exact `RFC 6330` / `RFC 5740` / `Mosh ATC '12` texts not fetched in full during Phase B -> kept `SRC-RECALL / VOID full-text recheck`. | `RFC 9000` (`SECTION`) |
| `A1v.1` Half-Duplex `PTT` + `MCPTT` Floor Control | **HELD** | `3GPP TS 24.379` & `TS 24.380` confirm explicit `Media-floor control entity` (`Floor Taken`/`Floor Idle`) and timer `T103` (`4 s` end-of-RTP-media tolerance). | `ETSI TS 124 379` & `TS 124 380` (`SECTION`) |
| `A1v.2` Cellular `DTX` + `SID` + `BFI` | **VOID (primary TS 26.093 PDF not fetched)** | Mechanism standard in 3GPP AMR/EVS, but primary `TS 26.092/26.093` document was not opened in Phase B -> marked `VOID (unopened in Phase B)` per R2/R3 rather than assumed. | `VOID` (unopened) |
| `A1v.3` Cloud AI Voice Fixed-Hangover VAD Failure | **HELD (strongly quantified)** | Fixed `500–1000 ms` VAD hangover, intra-turn pauses exceeding inter-turn gaps, `12.3–13.5` false fires/min at `500 ms` (`arXiv:2609.04225`), Athabaskan `1.5 s` vs Anglo `1.0 s` tolerance (`Scollon & Scollon 1981` via `Mushin & Gardner 2009`), and spontaneous breath inhalations averaging `676 ms` (`Rochet-Capellan & Fuchs 2013`) all **HELD**. | `arXiv:2609.04225` (`FULL_TEXT`), `hal-00871600` (`FULL_TEXT`), `Mushin & Gardner 2009` (`SECTION`) |
| `A1v.4` Async Voice Notes (WeChat / WhatsApp) | **VOID (vendor wire spec unopened)** | User-level offline queue behaviour well known, but no primary WhatsApp/WeChat audio-upload whitepaper was opened -> marked `VOID (no vendor doc opened)` per B3/R3. | `VOID` (unopened) |

- **Falsifier Overlap Count (rule: one count per method name in `A1` + `A1v`, merged by underlying mechanism, mapped against `B1 a–k`):**
  - Total distinct Phase A mechanisms = **11** (`A1.1`..`A1.7` = 7 data/upload methods; `A1v.1`..`A1v.4` = 4 voice turn-taking methods).
  - Overlap with `B1` generic categories `a–i, k`: **9 of 11** map onto a `B1` bucket (`A1.1` & `A1.3` -> `a/d/h`; `A1.4` -> `c`; `A1.5` -> `d/e`; `A1.6` -> `b/i`; `A1v.1`–`A1v.4` -> `k`), **2 of 11** (`A1.2` BeiDou RDSS navigation-satellite L-band short-message burst; `A1.7` rateless fountain repair / state-replacement `Mosh` SSP) sit outside `a–i` (`B1.j`), while **2 `B1` categories** (`B1.f` receiver-driven grant transport like `Homa`, and `B1.g` short-range LoRa/BLE flooding mesh like `Meshtastic`) were **absent from Phase A** (0/11). Furthermore, specific regional deployments (`Sistema Hermes` Amazonia, `BeiDou-3` 14,000-bit GEO burst, `Tencent Mars` dual-link, `FidoNet ru.* Binkp`, Athabaskan/Finnish pause mismatch) were concrete regional instantiations rather than generic `B1` labels [DERIVED].

---

### B3  Documented Client Behaviours Accounting for the Owner's Observation

From **documented protocol and client specifications only** (zero guessing about closed apps' internals), four documented mechanisms in `a–i` fully account for why App 1 completes and recovers rapidly after rural cellular drops on the exact same phone and link where App 2 repeatedly fails:

1. **Byte-Stream Offset Persistence vs Multi-Megabyte Minimum Chunk Granularity (`B1.d`):**
   - *Documented behaviour:* Under `tus 1.0.0` (`tus.io/protocols/resumable-upload`, `FULL_TEXT`), *"The Server SHOULD attempt to store as much of the received data as possible"* on an interrupted `PATCH`; `HEAD` returns the exact byte `Upload-Offset` persisted prior to socket reset, so even a **3-second rural coverage crest at 200 kbps (~75 KB)** permanently advances the offset by 75 KB (`ratchet progress`). By contrast, `Google Cloud Storage` resumable uploads (`performing-resumable-uploads`, `FULL_TEXT`) require `256 KiB` chunk multiples, **recommend ≥ 8 MiB chunks**, and explicitly warn: *"If Cloud Storage has not yet persisted any bytes, the `308` response has no `Range` header; start the upload from the beginning."* Even worse, monolithic HTTP `POST / multipart/form-data` (`RFC 7578`) has **zero offset recovery**.
   - *Result on a link that drops every 20–40 s at 250 kbps (~600 KB–1.2 MB per window):* `tus` or `256 KiB`-chunk clients advance every window and finish; an `8 MiB`-chunk or monolithic-`POST` client resets to `0` on every drop and **never finishes** [DERIVED from `FULL_TEXT` specs].
2. **Local Durable Outbox (`B1.a`) vs Foreground-Socket Lifecycle:**
   - *Documented behaviour:* Clients like `Tencent Mars` (`github.com/Tencent/mars`, `SECTION`) and `Winlink B2F` persist outbound payloads to disk/outbox immediately and drive retry via a background network state listener (`longlink` + `shortlink` fallback + cached DNS IPs), whereas browser `fetch`/`XHR` uploads bind transfer state to an active foreground socket + fresh UDP DNS + TLS handshake per retry [OBSERVED / DERIVED].
3. **Pre-Send Reduction / Compression (`B1.h`):**
   - *Documented behaviour:* Down-scaling a `12 MB` camera JPEG or raw audio to a `150 KB` compressed asset or `12 kbps` Opus voice note before enqueue reduces required air-time by **80×**, fitting inside a single 5-second cell crest without needing a resume cycle at all [DERIVED].
4. **Connection Migration Across IP/NAT Rebinds (`B1.e`):**
   - *Documented behaviour:* `QUIC` (`RFC 9000`, `SECTION`) survives NAT port rebinding or cell-sector IP changes via Connection ID without aborting in-flight streams, whereas TCP sockets reset (`RST` / timeout) whenever carrier NAT drops state during a brief fade [OBSERVED].
- **Closed commercial mobile AI/messaging apps' undocumented internal upload stacks:** `UNKNOWN` (not guessed per B3 rule).

---

### B4  Regional Link Profiles for the Companion Rig (Sourced Parameters)

| Profile ID & Region | Loss % | Burst / Outage Length Distribution | RTT (ms) | Jitter / Std Dev | Uplink / Downlink Goodput | Cost per MB | Source & Read Depth |
|---|---|---|---|---|---|---|---|
| **LP-GEMINI-1: US Rural Driving Commercial Cellular (3-MNO LTE/5G highway/rural)** | Service-outage discard (>2 s RTT): `0.008%–1.1%` (`arXiv:2411.06979v1`); sub-2s frame loss % `VOID (not tabulated in snippet)` | Continuous RRC attachment (`0%` "No Service" banner on tested US highway route in `IMC '25`), but application stalls during LTE/5G technology handovers | Verizon `49/59/78` ms (p25/p50/p75); T-Mobile `64/76/88` ms; AT&T `53/67/99` ms (`IMC '25`); EU rural MNO A median `44.8 ms`, mean `130.2 ms`, p99 `>2000 ms` (`arXiv:2411.06979v1`); Stuttgart vehicular LTE median `330–480 ms` (`arXiv:2508.03287`) | Std dev `219.2–295.3 ms` on rural MNOs (`arXiv:2411.06979v1`) | Rural UL p25/p50/p75: AT&T `6/16/33` Mbps, Verizon `7/20/44` Mbps, T-Mobile `10/31/62` Mbps (`IMC '25` highway; remote valley cell-edge `<0.5 Mbps` `VOID in IMC '25`) | `VOID` (carrier plan-dependent; primary tariff table not opened) | `IMC '25` replication of `Ghoshal et al. IMC '23` (`SECTION`), `arXiv:2411.06979v1` (`SECTION`), `arXiv:2508.03287` (`SECTION`) [OBSERVED] |
| **LP-GEMINI-2: Rural Driving LEO Satellite (`Starlink` in-motion)** | `2.03%` route outage (`IMC '25`); stationary rural service-outage (>2 s) `0.009%` (`arXiv:2411.06979v1`) | `2.03%` of driving time in complete outage (foliage/terrain obstruction bursts; exact burst-duration CDF `VOID` in snippet) | Driving `46/55/72` ms (`IMC '25`); rural IoT `68.8` min / `90.8` med / `161` p99 / `508` p99.9 / `1971` max ms (`arXiv:2411.06979v1`) | Std dev `41.1 ms` (`arXiv:2411.06979v1`) | Driving UL `5/8/12` Mbps (p25/p50/p75), DL `95/152/203` Mbps (`IMC '25`) | `VOID` (subscription/roam tier not opened) | `IMC '25` (`SECTION`), `arXiv:2411.06979v1` (`SECTION`) [OBSERVED] |
| **LP-GEMINI-3: Amazonia / Remote HF Skywave (`HERMES` / `Winlink` 3–30 MHz, 25 W SDR)** | Single-frame ARQ retry under ionospheric multipath `VOID` (channel-dependent; `b2trace` schema instruments exact `ptt`, `gap_ms`, `errors`) | Scheduled/propagation outages of **minutes to hours**; half-duplex turnaround `gap_ms` per ARQ block | `~200–2000+ ms` effective ARQ turnaround (`VOID` exact median: depends on modem symbol rate & hop) | `VOID` (ionospheric Doppler/multipath spread not read from ITU-R F.1487 in this run) | Narrowband HF (`500–2300 Hz` SSB channel, ~`0.1–5 kbps` net B2F payload) | `$0 / MB` marginal RF airtime; `$500` one-time endpoint hardware excl. solar/battery (`splintercon.net`) | `hermes.radio`, `splintercon.net/project/hermes`, `github.com/Londopy/b2trace` (`SECTION`) [OBSERVED] |
| **LP-GEMINI-4: Asia-Pacific `BDS-3` Regional Short-Message (`3 GEO`, L/S-band)** | Single-burst failure rate `< 0.4%` regional (`>99.6%` success), **`3.54%` loss** global MEO (`96.46%` success, `CN115767475A`) | Mandatory inter-message duty-cycle lockout: **30 s** system spec (`TourdelIGS4_06_Zhu.pdf`) to **minute-level** civilian card limit (`CN115767475A`) | `≤ 1000 ms` response / `≤ 2000 ms` delivery (`IOP 2999 012051`, `Springer SatNav 2020`) | `VOID` (single-burst service, jitter N/A within burst) | Max **14,000 bits (1,750 B)** per regional burst; **560 bits (70 B)** per global burst | "Relatively high per-message cost" (`CN115767475A`); exact RMB/message tariff `VOID` | `TourdelIGS4_06_Zhu.pdf`, `Springer SatNav 2020`, `CN115767475A` (`SECTION`) [OBSERVED] |
| **LP-GEMINI-5: Rural Village Bus Mule (`DakNet` 802.11b drive-by)** | Intermittent connection drop during **154 s** pass absorbed into `2.47 Mbps` session goodput; raw MAC frame loss % `VOID` | **Hours to 24 h** complete disconnection between bus passes; **2 min 34 s** active contact window | **Route period** (hours; 40 km bus loop to Doddaballapur) | Bus arrival schedule variance (`VOID` in TR-565) | **20.9 MB** unidirectional / **~41.8 MB** bidirectional per bus pass (`2.47 Mbps` during contact) | Capital `$243`/village (`$580` bus MAP / 10 + `$185` kiosk); `$0/MB` carrier fee | `MIT TR-565` (`FULL_TEXT`) [OBSERVED] |
| **LP-GEMINI-6: EU / Off-Grid Sub-GHz LoRa Mesh (`Meshtastic` `EU_868` `LONG_FAST`)** | Unacknowledged flood collisions scale with node count (`VOID` exact % without density) | **54 min/hour enforced TX silence** if node hits **10% hourly duty cycle** (`EU_868`/`EU_433`; `97.5%` silence on `2.5%` `EU_866`) | Multi-hop airtime: ~`0.5–2 s` per hop × up to `3` default (`7` max) hops | Random CSMA/flooding backoff per relay hop (`VOID` exact ms) | `1.07 kbps` raw (`SF11`, `250 kHz`), ~`200 chars`/packet | `$0 / MB` unlicensed SRD spectrum | `meshtastic.org/docs/getting-started/initial-config/`, `bluegrays.com` (`SECTION`) [OBSERVED] |

---

### B4v  Speech Pause, Breath Kinematics, and Voice-Link Loss/Jitter Parameters (`SPEC-1` Test V)

1. **Cross-Linguistic Inter-Turn Gaps vs Intra-Turn Pauses:**
   - **10-language baseline (`Stivers et al. 2009, PNAS 106(26):10587–10592`):** Across 10 languages (indigenous traditional to major world languages), polar-question response offsets have overall **mode `0–200 ms`, median `100 ms`, mean `+208 ms`**, ranging from **`+7 ms` (Japanese)** to **`+469 ms` (Danish)** (`ABSTRACT` + secondary exact-quote extracts).
   - **Intra-turn pauses exceed inter-turn gaps (`Li & Shi 2026, arXiv:2609.04225`, citing `Raux & Eskenazi 2008`, `Skantze 2021`, `FULL_TEXT`):** Within-turn pauses overlap and average *longer* than between-turn gaps; concrete held mid-sentence pause = **`1,400 ms` (`1.4 s`)**; continuation pauses span **`300–2,000 ms`**, turn-final benchmark threshold **`≥ 2,000 ms`**.
   - **Long-pause speech communities:**
     - **Athabaskan vs Anglo-Canadian/American English (`Scollon & Scollon 1981:25`, reported in `Mushin & Gardner 2009, J. Pragmatics`, `SECTION` & `ERIC ED292303`, `SNIPPET`):** Athabaskan switching-pause tolerance ~**`1,500 ms` (`1.5 s`)** vs Anglo ~**`1,000 ms` (`1.0 s`)** — a `500 ms` systematic offset causing Anglo speakers (and Anglo-tuned VADs!) to seize the floor before an Athabaskan speaker finishes or takes a turn.
     - **Finnish ("Silent Finn", `Lehtonen & Sajavaara 1985 / 1997`) & Indigenous Algonquian/Apache (`Basso 1979`, `Philips 1976`):** Documented qualitative tolerance for multi-second conversational silence; **exact millisecond distribution = `VOID`** (explicitly noted as unquantified in `Mushin & Gardner 2009`: *"no metric is placed on the amount of silence that Finnish conversationalists will tolerate"*).
2. **Spontaneous Speech Respiratory / Inhalation Pause Kinematics:**
   - **German spontaneous speech plethysmography (`Rochet-Capellan & Fuchs 2013, HAL-00871600 / Interspeech 2013`, `FULL_TEXT`, N=26):** Mean breath-group duration = **`3.52 s`** (range `0.17–12.1 s`, `15.9` syllables); **mean inhalation duration = `676 ms` (`±8.5 ms`)**, lengthening by **`+41 ms` (`~717 ms`)** with hesitation and **`+197 ms`** before a matrix clause!
   - **Audible inbreath noise duration (`Trouvain et al. 2020 Speech Prosody` & `Niculescu 2024`, `SECTION`):** Typically **`200–600 ms`** (`Trouvain 2020`), spanning **`150–1,265 ms` (mean `503 ms`, SD `221 ms`; `600 ms` with longer edge pauses)** (`Niculescu 2024`).
   - **Spontaneous syntactic vs non-syntactic breath pauses (`Charuau et al. 2023 Interspeech`, `SECTION`):** Minor syntactic boundary pause = **`808 ms`**, major syntactic boundary = **`1,134 ms`**, non-syntactic breath pause = **`1,239 ms`**.
   - **Heavy physical exertion / cold-air labor speech breathing:** **`VOID`** (no primary spirometric speech-under-physical-load dataset opened in Phase B; physiological direction is deeper/more frequent inhalations > `700–1,200 ms`, marked `PROPOSED *thin` until measured).
3. **Voice-Link Network Delay, Jitter, and Endpointing Failure Coupling:**
   - **LiveKit WebRTC vs SIP/PSTN uplink assumptions (`evalgent 2026` / `LiveKit` docs, `SECTION`):** Assumed one-way uplink + jitter buffer = **`60 ms` (WebRTC)** / **`150 ms` (SIP/PSTN)**, whereas **measured rural vehicular LTE RTT (`arXiv:2411.06979v1`, `arXiv:2508.03287`) hits `130–480 ms` median/mean with `219–295 ms` std dev and `>2,000 ms` tail spikes**! When a `550 ms` rural jitter/fade spike hits a `500–550 ms` server VAD (`OpenAI` / `LiveKit Silero`), packet delay alone exceeds `min_silence_duration` even if the human paused `0 ms` [DERIVED from `OBSERVED` numbers].

---

### B5  Real-Link Measurement Gaps Needed to Settle B1–B4
1. **Rural cell-edge valley / forest-road sub-second outage & goodput CDF (`VOID` in `IMC '25`):** `IMC '25` drove interstate/state highways (`0%` "No Service", `16–31 Mbps` median UL). Settling `B3`/`B4` requires logging socket-level `TCP_INFO` (`snd_cwnd`, `rto`, retransmits), `RSRP`/`SINR`, and persisted bytes/sec across dead-zone county/forest roads (`-110 to -125 dBm`, `<100 kbps` UL, 5–180 s dropouts).
2. **Server-side AI Voice RTP-loss vs acoustic-silence test:** Inject controlled `300 ms`, `600 ms`, and `1,200 ms` UDP/RTP sequence-gap drops mid-vowel into commercial voice endpoints (`LiveKit`, `OpenAI Realtime`, `Gemini Live`, `Perplexity Voice`) to observe directly whether each server freezes its EOT timer on missing RTP sequence numbers or falsely triggers EOT.
3. **Exertion & driving speech-breathing corpus:** Record audio + PTT ground-truth turn boundaries during hands-busy driving and physical outdoor cold-weather work to measure actual intra-turn pause & inbreath distributions (`p50`, `p95`, `p99`) against the `676 ms` seated-lab baseline.
4. **Chunk-size livelock threshold curve:** Sweep upload chunk sizes (`16 KiB`, `64 KiB`, `256 KiB`, `1 MiB`, `8 MiB`) vs streaming byte-offset `tus PATCH` across controlled `(goodput, mean_time_between_drops)` pairs to verify the exact analytical livelock boundary `chunk_bytes >= goodput * T_up`.

---

## PHASE C — Exploratory + Adversarial: Differential Seed

- `c1_pre_spec4_sha256`: `61c610c2137de61c2cd2bec757fc13aa8e8d0998aff27099a1aa100ee4e163b4`
- `c1_pre_spec4_utc`: `2026-12-14T15:32:56Z` (recorded prior to opening `Indus.md`, `SPEC-4_seed-hardening.md`, `SPEC-1_link-rig.md`, `orbital-phycom`, or `seed-expander`)

=== C1 BLIND DESIGN START ===
### C1  Independent Differential-Seed Design (written prior to opening SPEC-4, SPEC-1, Indus.md, orbital-phycom, or seed-expander)

1. **Seed Content & Wire Size (`1-MTU Hard Ceiling`):**
   - **Sizing rule:** A `SEED` frame MUST fit unfragmented inside a single link payload (`64–128 B` ultra-narrow profile for `USSD`/`LoRa`/`BDS-3 Global`; `256–512 B` standard profile, hard-capped `< 1,200 B` for IPv6/QUIC/HF `B2F` blocks) so `SEED` never suffers multi-packet fragmentation cliff.
   - **Wire fields:**
     - `magic_ver` (`2 B`)
     - `model_id` (`4 B`: `uint16` domain expander ID + `uint16` fixed-point grid/table version)
     - `seed_id` (`8 B`: `BLAKE2s-64` over `model_id || canonical_seed_params`)
     - `epoch_seq` (`4 B`: sender monotonic generation counter)
     - `canonical_seed_params` (`48–256 B`: quantized initial conditions / low-order basis parameters + explicit conservation/range invariants `[min_val, max_val, total_mass_or_norm]`)
     - `residual_envelope` (`4 B`: `uint16` quantized `L2` error norm `||X - E(seed)||_2` + `uint16` `L_inf` max point residual `||X - E(seed)||_inf` — tells the receiver immediately how wrong the seed-only expansion can be!)
     - `auth_tag` (`16 B` `ChaCha20-Poly1305` / `BLAKE2s-128` MAC, or `4 B` `CRC-32C` on resource-constrained unauthenticated links).
2. **Asymmetric Seed Protection (`UEP`):**
   - Losing a delta loses one refinement; losing or silently corrupting `SEED` disables or poisons the entire epoch.
   - **Integrity before expansion:** Receiver verifies `auth_tag`/`CRC-32C` and invariant bounds *before* calling expander `E`. Any corrupt bit drops the frame (zero silent state divergence).
   - **Erasure protection without waiting 1 RTT:** Sender emits `SEED` with paced `2×` proactive micro-diversity (`t = 0` and `t = tau_burst`, e.g. `250–500 ms` apart, halted immediately if a piggybacked `last_seen_seed_id` ACK arrives first). If a channel's tiny MTU forces `SEED > 1 frame`, `SEED` is encoded with systematic `GF(2^8)` Reed-Solomon (`k <= 4, n = 2k`), never raw uncoded fragments.
3. **Shared Model (`E`) — Cross-Platform Bit-Exact Determinism:**
   - **Core rule:** IEEE-754 floating point (`sin`, `cos`, `exp`, `pow`, FMA, RK4 ODE integration) drifts across `x86_64`, `ARM64`, `RISC-V`, and `WASM` toolchains; any drift `E_tx(seed) != E_rx(seed)` corrupts residuals.
   - `E(model_id, canonical_seed_params)` MUST execute in **canonical integer / fixed-point arithmetic (`Q16.16` or `Q32.32` with specified rounding mode and polynomial lookup tables)** pinned to `model_id` and gated at build/load time by a mandatory canonical `model_self_test_sha256`.
   - Output of `E` is always a tuple `(S_0, residual_envelope)` so UI/control consumers distinguish model-regenerated structure from confirmed high-frequency detail.
4. **Delta Format & Orthogonal Direct-to-Seed Anchoring (Zero Delta-Chaining):**
   - **Prohibition on `Delta_k -> Delta_{k-1}` chains:** Chaining deltas recreates head-of-line blocking under loss. Every `DELTA` frame anchors **directly to `seed_id` (`S_0 = E(model_id, seed)`)** over **disjoint or commutative coordinates/subspaces** `Omega_i`:
     - Wire header (`16–20 B`): `flags (1 B)` | `seed_id (8 B)` | `subspace_id (2 B)` | `rank_priority (1 B)` | `new_linf_bound (2 B)` | `crc32c/mac64 (4–8 B)`.
     - Payload: Quantized residual `(X - S_0)|_{Omega_i}`, scheduled **greedy largest-error-first** (`rank_priority = 0` carries the peak anomaly / highest energy deviation from `S_0`, so `SEED + 1 DELTA` captures both global physics and the top anomaly!).
     - **Commutative & idempotent reconstruction:** For any subset `R` of arrived deltas (in any order, with duplicates), `S_R = S_0 + sum_{i in R} Proj_{Omega_i}(Delta_i)`.
   - **Bounded orphan-delta buffer:** If `Delta_i` arrives before `SEED` (reordering or `SEED` drop), receiver caches up to `B_max = 16` verified deltas (`<= 8 KiB`, `TTL = 60 s`) indexed by `seed_id`, replaying them immediately once `SEED` arrives.
5. **Re-Seed Rule (Four Trigger Conditions + Anti-Thrash Hysteresis):**
   - Sender mints `SEED'` (`epoch_seq + 1`) iff:
     1. *Payload crossover:* `bytes(next_delta_batch) >= 0.85 * bytes(SEED')` (cheaper to send a new seed than describe drift).
     2. *Model regime break:* `||X - S_0||_inf > E_max(model_id)` (step discontinuity / non-modeled maneuver).
     3. *Horizon / unconfirmed-seed cap:* `t - t_seed > T_max` (fixed-point integration horizon) OR `unacked_deltas_sent >= 8` without seeing `last_seen_seed_id == seed_id` from receiver (re-transmits `SEED` rather than streaming 20 orphan deltas into a black hole!).
     4. *Explicit `NACK_MISSING_SEED(seed_id)`* from receiver.
   - Minimum cooldown `T_reseed_min` (or 1 packet slot) prevents back-to-back seed storms during noisy spikes.
6. **Seed Identity (`seed_id`):**
   - `64-bit` content hash `BLAKE2s-64(model_id || canonical_seed_params)` + `32-bit` `epoch_seq`. Content-addressing guarantees two nodes rebooting independently across a 12-hour HF/DTN outage can never alias two different seeds onto counter `0` or `1`, and duplicate `SEED` retransmissions are trivially idempotent (`seed_id` match -> no re-expansion).
7. **Displaced Cost (`R5`) & Prior Art Comparison:**
   - **Displaced cost:** Moves wire airtime into endpoint ROM/CPU (fixed-point expander `E`), `16–20 B` per-delta anchor header, `<= 8 KiB` orphan-delta RAM, and **prior-hallucination hazard** if `residual_envelope` is omitted or ignored by a human/actuator acting on `S_0` before `rank_priority=0` anomaly delta arrives [PROPOSED].
   - **Prior art match/difference:**
     - *VP8/AV1 Golden/Altref frames vs H.264 I/P chains:* Matches Golden-Frame direct anchoring (avoiding P-to-P error propagation); differs because video keyframes cost `10–100 KB` (~10–80 packets), whereas `C1` expands a `< 512 B` parametric seed via shared deterministic physics/domain equations [DERIVED].
     - *Kalman state-innovation / Model-Predictive Control / CELP speech (`LPC + excitation`):* Matches transmitting model state + innovation residual; differs because Kalman/CELP innovations update sequential filter state (`x_k` needs `u_{k-1}`), whereas `C1` decomposes `X - E(seed)` onto **disjoint commutative subspaces** so out-of-order subset arrival holds without state divergence [DERIVED].
     - *SPIHT / Progressive JPEG2000 & `RaptorQ` (`RFC 6330`):* SPIHT bitplanes are prefix-coupled (losing packet 2 blocks packets 3..N); `RaptorQ` yields `0%` usability below `K` symbols. `C1` yields bounded-error `S_0 ± residual_envelope` on packet 1 and monotonic error reduction on arbitrary subsets of packets `2..N` [DERIVED].
=== C1 BLIND DESIGN END ===
---

### C2  Adversarial Audit of the Hardened Design (`SPEC-4` + `SPEC-1 P5`)

#### Part 1 — Per-Fix Evaluation (`a–l`)

| Fix ID (`SPEC-4`) | Verdict | Condition That Breaks It | Consequence | Proposed Test |
|---|---|---|---|---|
| **a. Lost seed** (`NO_SEED` renders nothing; deltas buffered by `seed_id`; broadcast carousel) | **PARTIAL** | Bounded pre-seed buffer (`SPEC-4:31, 38`) accepts deltas before `SEED_VERIFIED` without specifying a pre-seed per-packet MAC or priority eviction; >`B_max` legitimate deltas during a long fade (or spoofed `seed_id` frames) overflow FIFO buffer. | Early high-energy anomaly deltas get evicted before `SEED` lands (or unauthenticated flood flushes valid buffered deltas at zero cost), forcing an extra `RESEND` RTT after seed recovery [DERIVED]. | Deliver `B_max + 8` valid deltas (and in arm B, `B_max` spoofed `seed_id` frames) while `SEED` is delayed, then deliver `SEED`; assert per-frame MAC gate + largest-residual retention. |
| **b. Corrupted seed** (`>=64-bit` SHA-256 in harder-protected header + `O3` consistency & `O4` domain gate -> `UNVERIFIED` flagged) | **PARTIAL** | (1) `O4` elementwise bound `[0.02, 0.6]` (`core/enhanced_recovery.py:229`) passes `[0.5]*5` whose sum is `2.5 > 1.0`, making `s[5] = 1 - sum = -1.5` negative in `core/seed_expander.py:100`! (2) `SPEC-4:30` still **renders `UNVERIFIED` output "as flagged"** — human operators on voice/small screens or downstream parsers suffer anchoring bias from fluent wrong text/schedules. | Simplex-violating seeds pass `O4` with inverted burn sign and `>100%` ΔV overshoot; flagged-but-fluent `UNVERIFIED` expansions leak into human/automated decisions [OBSERVED / DERIVED]. | `T10c`: pass `seed = [0.5]*15` (all elements in `[0.02, 0.6]`, valid SHA-256) -> must return `REJECTED(domain_simplex)` (`sum > 1.0`), and `UNVERIFIED` must suppress body text unless user explicitly requests raw diagnostics. |
| **c. Drift between re-seeds** (closed-loop encoder via ACKs; one-way `N_max = floor(eps_max / drift_rate)`) | **PARTIAL** | Non-stationary regime shock on a one-way or ACK-starved link (e.g. geomagnetic storm multiplying LEO drag `5–10×` at step `2 << N_max`, or sudden topic/maneuver discontinuity). | Receiver displays **`VERIFIED`** for steps `2 .. N_max - 1` while true physical error exceeds `eps_max` by up to `10×`, because stationary `drift_rate` under-predicts shock drift [DERIVED]. | Inject a `10×` perturbation step at delta `#2` on one-way arm (`N_max = 20`); check whether receiver suppresses `VERIFIED` or over-claims accuracy. |
| **d. Error accumulation in chained deltas** (reference only `SEED` or an `ACKED` state) | **PARTIAL** (`SEED`-anchor **HELD**; `ACKED`-anchor **FAILS** on crash/reload) | Receiver persists `SEED` to disk, ACKs ephemeral `state_5` in RAM, then mobile OS kills background app (or node power-cycles). Receiver restarts holding only `SEED` (`S_0`), while sender sends `Delta_6..20` diffed against `state_5`. | Every post-restart delta fails base check (`fix e`), stalling for 1+ full RTTs of `NACK` recovery where pure `SEED`-anchored deltas (`Indus C1` / `Gemini C1.4`) apply with zero stall [DERIVED]. | ACK `state_5`, drop receiver volatile RAM (retaining persisted `SEED`), deliver `Delta_6`; compare `SEED`-anchored (`0` stall) vs `ACKED`-anchored (`NACK` RTT stall). |
| **e. Desync** (`delta header = (seed_id, base_id, seq, H(expected base state))`; apply iff `H(local)` matches) | **FAILS** (under out-of-order / burst loss of independent deltas) | Sender emits two independent `SEED`-anchored deltas `D1` (field A, `expected_base = S_0`) and `D2` (field B, `expected_base = S_0`). Receiver applies `D1`, mutating local state from `S_0` to `S_1` (`H(local) = H(S_1) != H(S_0)`). Next, `D2` arrives! | `H(local) != H(S_0)` causes `SPEC-4` fix `e` to **falsely drop valid independent `D2` (`NACK`)**, silently re-creating head-of-line blocking unless receiver stores snapshots of all prior `base_id`s or hashes only the immutable `S_0` + per-field sequence [DERIVED]. | `T18` (below): deliver two disjoint `S_0`-anchored deltas sequentially and out-of-order; naive `H(local) == H(expected_base)` drops the second delta `100%` of the time. |
| **f. Deltas lost in bursts** (full-field supersession + group FEC interleaved >= expected burst + receiver `RESEND`) | **PARTIAL** | (1) Interleaving FEC across `M` packets spanning rural outage bursts (`5–60 s`) adds `M`-packet decoding delay to *every* block, defeating `time_to_first_useful`; (2) Pareto outage tails (`SPEC-1:28`) exceed mean burst depth; (3) sparse deltas updating *different* fields never supersede earlier lost fields. | Either `time_to_first_useful` regresses toward `P4`, or sparse un-superseded fields remain stale until `RESEND` completes across multiple RTTs [DERIVED]. | Sweep FEC interleave depth under `Pareto(alpha=1.4, x_min=2s)` outages with disjoint-field updates; measure `time_to_first_useful` vs `P4`. |
| **g. Seed too large to arrive** (layered core + refinement seed; admission fallback to `P4` if core > shelf life) | **PARTIAL** | Non-stationary cold start / cliff entry: sender holds pre-tunnel link estimate (`10 Mbps`, `0%` loss) at `t = 0` just as vehicle enters a `1 KB / 30 s` valley, or wakes from sleep with `VOID` link estimate. | Admission rule mis-selects `P5` with large seed (stalling past shelf life) or needs a pessimistic probe that burns the very airtime the core seed could have used [DERIVED]. | Replay step-drop trace (`10 Mbps -> 250 bps` at `t = 0`) into `P5` admission controller; measure shelf-life miss rate. |
| **h. Model mismatch** (`expander_id = H(code || params || config)` + 1-RTT test-seed compatibility probe) | **PARTIAL** | (1) Hashing Python source `"code"` ignores `SciPy`/`libm`/`OpenBLAS` version differences that alter `DOP853` trajectories; (2) 1-RTT compatibility probe is impossible on one-way broadcast (`Indus C3`) and adds 1 full RTT before first useful output on HF/DTN links. | Source hashes match while float outputs diverge (`fix k`), or 1-RTT probe forfeits `P5`'s 0-RTT first-packet advantage [DERIVED]. | Compute `expander_id` via `H(canonical_test_vector_outputs)` offline at build time (0-RTT wire cost) vs 1-RTT live probe; compare `time_to_first_useful` on `2,000 ms` RTT link. |
| **i. Security** (per-session truncated HMAC; monotonic `seq + window`; AEAD over residuals; fixed size-class padding) | **PARTIAL** | (1) Pre-shared static keys on one-way/rebooting nodes allow **cross-session replay** of a captured valid `(SEED, seq=1, MAC)` from a prior day; (2) long outage (`200` lost frames) advances `seq` past sliding replay window if window is narrow; (3) fixed byte-padding does **not** hide re-seed burst cadence (`traffic analysis` of when physical maneuvers/shocks occur). | Replayed stale emergency/control seed accepted after receiver reboot; passive RF observer infers physical state-change timestamps from re-seed packet bursts [DERIVED]. | Replay valid session-1 `(SEED, MAC)` after simulated receiver power-cycle on one-way link; run timing-only detector on padded packet timestamps to classify re-seed events. |
| **j. No gain** (admission rule per content type incl. FEC/auth/re-seeds + CPU/battery accounting) | **PARTIAL** | Inverse-search recovery (`EnhancedRecoverer.recover` in `core/enhanced_recovery.py:309-356`: `200` Sobol + `5 × 300` Nelder-Mead steps = **~1,700 3-satellite `DOP853` ODE integrations per seed**) burns orders of magnitude more endpoint CPU Joules than transmitting `144` raw bits over standard RF. | Where the link is conventional RF (not propellant-stealth ΔV), `P5` inverse-search loses heavily on total device battery Joules despite winning wire bits [OBSERVED / DERIVED]. | Measure CPU seconds & Joules per `recover()` call vs `radio_on_s * P_tx` for `18-byte` raw frame in `T14`. |
| **k. Numerical non-determinism** (`"hash a canonical quantized expansion, not raw floats; or fixed-step deterministic integrator"`) | **PARTIAL (Branch 1 FAILS)** | **Quantization bin-edge cliff (`table-maker's dilemma`)**: when a true float value lands within `±5e-13` (`< atol = 1e-12`) of a quantization boundary `(k + 0.5) * Delta_q`, two IEEE-754 platforms (`x86` FMA vs `ARM64`) round to adjacent integers `k` vs `k + 1`, causing `SHA-256` avalanche mismatch! Even fixed-step float RK4 differs by 1 ULP across FMA contractions unless integer/fixed-point math (`C1.3`) is used. | `H(expected base state)` (`fix e`) and compatibility probe (`fix h`) fail intermittently on valid seeds across CPU architectures [DERIVED]. | `T20` (below): inject `±5e-13` (`< atol`) platform ULP perturbation across 1,000 expansions, quantize, and count `SHA-256` mismatches (`> 0` falsifies float+quantize). |
| **l. Non-identifiable recovery** (margin best vs 2nd-best fit -> `UNVERIFIED`; `O3` tie-breaker; more observation time) | **FAILS** (on exact forward nullspaces & local-search basin collapse) | Proven directly on `orbital-phycom` (`core/seed_expander.py:99-108, 226`): summing 6 antipodal VNB directions (`+V,-V,+N,-N,+B,-B`) collapses `R^15 -> R^9`, creating an **exact 6-D linear nullspace** (`(+c,+c,+d,+d,-(c+d))` per sat). Every point on that 6-D fiber has **identical trajectories for all `t -> inf`, `0` true cost margin, AND `O3` cross-channel correlation = `1.000000`**! | Neither `O3` nor infinite observation time can break an exact algebraic nullspace: either optimizer hides the ridge (accepting wrong 15-value seeds with `RMSE > 0.06`) or margin check sees `0` margin and permanently flags `100%` of recoveries `UNVERIFIED` [OBSERVED by code execution / DERIVED]. | `T21` (below): test `seed1` vs `seed1 + null_shift` (`||null_shift||_2 = 0.238`) in `ThreeSatelliteExpander` & `EnhancedRecoverer`. |

#### Part 2 — Breaks Beyond `a–l` Missed by `SPEC-4` + `SPEC-1 P5`

- **Break `m` — Unauthenticated Fountain-Symbol Pollution & `SEED_PARTIAL` State Exhaustion (`SPEC-4:26-27, 45-46`):**
  - *Mechanism:* `SPEC-4` fountain-codes the seed (`NO_SEED -> SEED_PARTIAL -> SEED_HELD?`) and verifies the cryptographic hash/MAC **only after fountain decode completes** (`line 46`). In `LT` / `RaptorQ` erasure decoding, **a single corrupted or spoofed fountain symbol mixed into `K` clean symbols poisons linear decoding**, causing the reconstructed `SEED_HELD?` candidate to fail whole-seed SHA-256/MAC without identifying *which* symbol was bad (`O(binom(K+m, K))` subset search blowup or complete buffer purge)! Furthermore, forged single symbols carrying random `seed_id`s allocate `SEED_PARTIAL` decoders until RAM is exhausted.
  - *Fix required:* Authenticate every individual fountain symbol with a per-symbol MAC/CRC (`HMAC(k, seed_id || esi || symbol)`) **before** `SEED_PARTIAL` admission, or enforce `1-MTU` unfragmented seeds (`C1.1`) [PROPOSED].
- **Break `n` — Semantic / Actuator "Whiplash" from Marking Coarse `SEED` Output as Plain `VERIFIED` (`SPEC-4:29`):**
  - *Mechanism:* `SPEC-4`'s state machine marks `SEED_VERIFIED -> expand -> pass O3 -> VERIFIED output`, reserving `UNVERIFIED` solely for failed `O3` checks. Yet `S_0 = E(seed)` is by construction a **lossy/prior approximation** whose true residual `X - S_0` is carried by subsequent deltas! If `S_0` omits a localized critical exception (e.g., `"bridge out at mile 42"`, negated clause, or collision-avoidance burn override) that arrives 10 s later in `Delta_1`, presenting `S_0` as `VERIFIED` induces irreversible wrong-way human/actuator action before `Delta_1` lands.
  - *Fix required:* Mandatory `residual_envelope = (L2_err, Linf_err)` inside `SEED` (`C1.1`); seed-only output renders as `PROVISIONAL (±Linf_err)`, upgrading to `VERIFIED_WITHIN(eps)` only as deltas shrink the bound below task tolerance [PROPOSED].
- **Break `o` — Half-Duplex Turnaround & Duty-Cycle Collapse of Reverse-Control Traffic (`LP-GEMINI-3/4/6`):**
  - *Mechanism:* Fixes `a, c, d, e, f, h` emit `ACK`, `NACK(base_id)`, `RESEND`, and compatibility-probe frames on the reverse path. On half-duplex HF (`HERMES`/`Winlink`, `0.5–2 s` TX/RX turnaround per frame), `Meshtastic EU_868` (`10%` hourly TX duty cycle = `360 s/hr`), or `BDS-3` (`30–60 s` TX cooldown), reverse control packets cannibalize forward airtime or block behind cooldown timers.
  - *Fix required:* Zero-ACK one-way profile combining `1-MTU` seed (`C1.1`), build-time test-vector `expander_id` (`0-RTT`), and strict `S_0`-anchored commutative deltas (`C1.4`) requiring **zero reverse frames** until full session end [PROPOSED].
- **Break `p` — In-Flight Re-Seed vs `RESEND` Bandwidth Thrash:**
  - *Mechanism:* On high-BDP / multi-second RTT links, receiver sends `RESEND(seed_1, deltas 4..9)` (`fix f`) at the same moment closed-loop sender (`fix c`) emits `SEED_2`. Retransmitted `seed_1` deltas and `SEED_2` share the bottleneck queue, delaying `SEED_2` behind obsolete `seed_1` repairs.
  - *Fix required:* `SEED_2` carries `cancels_seed_id = seed_1` and sender flushes queued `seed_1` retransmissions immediately upon minting `SEED_2` [PROPOSED].

---

### C3  New Insights, Alternative Uses, Reasons Not to Build & Disagreement Triage (`T1–T5`)

#### 1. New Insights, Other Uses, and Reasons Not to Build
- **Structural insight from comparing `Seed-physics` vs `orbital-phycom`:** Physics-based seed expansion is injective **only when the basis vectors remain linearly or dynamically independent across time/space** (`Seed-physics` octahedral shell vertices stay spatially distinct; summing antipodal thrust vectors at one instant in `orbital-phycom` collapses `R^6 -> R^3` per satellite). Every physics expander needs a **Jacobian rank test (`rank(dE/d_seed) == dim(seed)`)** before deployment [DERIVED].
- **Other high-leverage uses beyond lossy chat/files:**
  1. *Distributed rural grid / micro-weather / hydrology telemetry:* Both sensor and hub run shared diurnal thermal/hydrological ODEs; sensor transmits a `64 B` morning seed + `20 B` residual deltas only when frost/flood deviates from physics (`0` bytes during nominal evolution) [PROPOSED].
  2. *Hands-busy voice "intent-seed first" response over rural cellular:* Instead of streaming 200 KB of TTS audio that stalls mid-sentence, assistant sends a `120 B` structured seed (`verdict + 3 bullet atoms + confidence bound`) rendered locally by on-device TTS in `< 1 packet`, followed by optional detail deltas [PROPOSED].
- **Reasons NOT to build `P5` for general payloads:**
  1. *Already-high-entropy payloads (`JPEG`, `Opus`, ciphertexts, arbitrary source code/numbers):* Shared model predicts ~0 bits (`ratio >= 1.0`), so `P4` (`tus` byte-offset resume) strictly dominates `P5` in simplicity, CPU, battery, and zero hallucination risk (`Indus C3` corroborated).
  2. *Epistemic hazard on generative/LLM expanders:* When `E` is a neural text generator rather than bounded physical equations, `S_0` fabricates fluent specifics indistinguishable from truth under stress; bounded fixed-point physics/template expanders are safe where open-ended LLM expanders are hazardous [DERIVED].

#### 2. `DISAGREEMENT_TRIAGE.md` (`T1–T5`) Rows: Gemini `C1` vs `SPEC-4` (`P5`) & `Indus C1`

```text
DT-1 · where: WO-LOSSYLINK1 C1 seed wire size (Gemini.md C1.1 vs Indus.md:455-460 & SPEC-4:56, 78-81)
  side A: Gemini C1.1 — SEED hard-capped <= 1 MTU (64-512 B, max <1,200 B); never multi-packet unless tiny-MTU RS(n,k) (PROPOSED, FULL_TEXT)
  side B: Indus C1 / SPEC-4 g — working seed budget 1-4 KB protected by multi-packet fountain code, with layered core fallback (PROPOSED, FULL_TEXT)
  T1: PASSED · T2: DISSOLVED PARTLY (domain scale: 18 B orbital-phycom schedule vs 64-512 B parametric state vs 1-4 KB text/media latent) · T3: PASSED · T4: PASSED
  residue (T5): REAL DESIGN DISAGREEMENT on multi-packet fountain seeds vs 1-MTU ceiling — fountain-coding a 4 KB seed (~3-30 packets) re-introduces a k-packet all-or-nothing cliff and per-symbol pollution vulnerability (Break m). Both kept; settled by T9 + T19 across LP-GEMINI-3/4/6.
  status: OPEN · checked by: Gemini

DT-2 · where: WO-LOSSYLINK1 C1/C2 delta anchoring & base hash (Gemini.md C1.4 & Indus.md:473-475 vs SPEC-4:60-70)
  side A: Gemini C1.4 (and Indus C1:473) — deltas anchor strictly to immutable S_0 = E(seed) over disjoint commutative subspaces (PROPOSED, FULL_TEXT)
  side B: SPEC-4 d & e — deltas anchor to SEED or ACKED state, gated on exact whole-state hash H(local) == H(expected base state) (PROPOSED, FULL_TEXT)
  T1: PASSED · T2: PASSED · T3: PASSED · T4: PASSED
  residue (T5 + G7 defect note): REAL DISAGREEMENT — SPEC-4 e's whole-state H(local) check falsely drops out-of-order independent deltas once any earlier delta mutates local state (Break e), and ACKED-state bases vanish on mobile app kill/reboot (Break d); ACKED-state wins byte size only on continuous drift without re-seeding. Both kept; settled by T12 + T18.
  status: OPEN · checked by: Gemini

DT-3 · where: WO-LOSSYLINK1 C1/C2 cross-platform determinism (Gemini.md C1.3 vs SPEC-4:102-107 fix k)
  side A: Gemini C1.3 — expander E must use canonical fixed-point integer math (Q16.16/Q32.32) + build-time test-vector SHA-256 (PROPOSED, FULL_TEXT)
  side B: SPEC-4 fix k — "hash a canonical quantized expansion, not raw floats; or fixed-step deterministic integrator" (PROPOSED, FULL_TEXT)
  T1: PASSED · T2: PASSED · T3: PASSED · T4: DISSOLVED PARTLY (Gemini executed orbital-phycom DOP853 float64 code; SPEC-4 did not run code, line 131)
  residue (T5 + G7 defect in SPEC-4 k branch 1): Quantizing float ODE outputs still suffers SHA-256 cliff mismatches when platform ULP differences (< atol) straddle a quantization bin boundary (Break k). Integer fixed-point vs float+tie-hint remains open until T20 runs across x86_64 and ARM64.
  status: OPEN · checked by: Gemini

DT-4 · where: WO-LOSSYLINK1 C1/C2 receiver verification badge on seed-only expansion (Gemini.md C1.1/C1.3 vs SPEC-4:29-30)
  side A: Gemini C1.1/C1.3 — seed-only output carries mandatory residual_envelope (L2, Linf) and renders as PROVISIONAL(±bound) until deltas tighten bound (PROPOSED, FULL_TEXT)
  side B: SPEC-4 receiver state machine — SEED_VERIFIED + O3 pass renders directly as "VERIFIED output" (PROPOSED, FULL_TEXT)
  T1: DISSOLVED PARTLY ("VERIFIED" welded between bit/authenticity verification vs bounded-error payload completeness) · T2: PASSED · T3: PASSED · T4: PASSED
  residue (T5, G8): Two distinct truth conditions: bit-authentic seed != ground-truth signal when residual peak is still in-flight (Break n). Carrying both `AUTH_VERIFIED` and `residual_bound` preserves both sides; tested by T22.
  status: OPEN · checked by: Gemini
```

---

### C4  Proposed Rig Tests Beyond `T7–T17` (`T18–T22`)

1. **`T18` — Out-of-Order Disjoint Delta Commutativity (`tests Break e`):**
   - **Inputs:** `SEED` + `10` independent `S_0`-anchored deltas touching disjoint fields/subspaces, sent through `25%` random packet reordering and `10%` single-packet loss; compare Arm A (`SPEC-4 e` whole-state `H(local) == H(expected_base)`) vs Arm B (`C1.4` `seed_id` + per-subspace version/idempotent projection).
   - **Expected result:** Arm B applies all `9` surviving deltas regardless of arrival order (`0` false desync drops); Arm A drops `>= 8` valid deltas after the first delta mutates `H(local)`.
   - **Falsifier:** Arm A applies all out-of-order independent deltas without storing `O(2^N)` subset state hashes.
2. **`T19` — Fountain Symbol Pollution & `SEED_PARTIAL` DoS (`tests Break m`):**
   - **Inputs:** `4 KB` seed (`K = 16` symbols + `8` repair symbols), `10%` erasure loss + `1` bit-corrupted (or spoofed unauthenticated) symbol injected at `esi = 3`; compare whole-seed-only hash (`SPEC-4 b`) vs per-symbol MAC gate.
   - **Expected result:** Per-symbol MAC rejects corrupt `esi = 3` at ingress and completes decode on symbol `17` in `O(K)` operations; whole-seed-only hash fails assembled digest at symbol `16` and either stalls or incurs combinatorial retry cost.
   - **Falsifier:** Whole-seed-only hash isolates the poisoned symbol in `O(K)` time with zero good-symbol waste.
3. **`T20` (`T16b`) — Float-Quantization Bin-Edge Cliff Sweep (`tests Break k`):**
   - **Inputs:** `1,000` valid seeds in `ThreeSatelliteExpander` (`DOP853`, `rtol=1e-9, atol=1e-12`) with synthetic `±5e-13` cross-platform ULP jitter vs `Q32.32` fixed-point integrator, quantized at `1e-8` and `1e-6` rad/s and hashed with `SHA-256`.
   - **Expected result:** Float + quantize produces `> 0` hash mismatches on boundary-straddling samples; `Q32.32` fixed-point produces `0 / 1,000` mismatches.
   - **Falsifier:** Float + quantize achieves `0` hash mismatches even when seeds are sampled near half-LSB phase-rate boundaries.
4. **`T21` (`T17b`) — Exact Forward-Model Nullspace Identifiability (`tests Break l` & `OPH-2`):**
   - **Inputs:** `100` seed pairs `(s, s + v_null)` in `orbital-phycom` (`v_null` in the 6-D kernel `(+c,+c,+d,+d,-(c+d))` per satellite, `||v_null||_2 >= 0.15`, all coordinates in `[0.02, 0.6]`, per-sat sums `<= 1.0`) vs a 9-D signed-VNB minimal parameterization, swept across `steps in {5, 25}` and noise `{0x, 1x}`.
   - **Expected result:** 15-D antipodal-sum model yields `|cost(s) - cost(s + v_null)| == 0` and `O3 == 1.0` for both seeds (`RMSE > 0.05` unrecoverable regardless of `steps`); 9-D minimal seed recovers uniquely (`RMSE < 1e-3` at `0x` noise) with positive fit margin.
   - **Falsifier:** `EnhancedRecoverer` recovers 15-D `s` uniquely (`RMSE < 1e-3`) using `O3` + `steps = 25` without changing the 15-to-9 forward map.
5. **`T22` — Actuator / Decision Whiplash Under Delayed Anomaly Delta (`tests Break n`):**
   - **Inputs:** `200` telemetry/command messages where `20` messages contain a localized sign-reversing anomaly (`|X_peak - S_0| > threshold`) in `Delta_1`, delayed by a `5 s` Gilbert-Elliott burst after `SEED`. Compare `SPEC-4` (`SEED` labeled `VERIFIED`) vs `C1.1` (`SEED` carries `residual_envelope`, gating high-stakes actions until `Linf_bound < threshold`).
   - **Expected result:** `C1.1` commits `0 / 20` wrong-sign actions during the `5 s` burst while rendering instant preview for the `180` low-residual messages; `SPEC-4` commits `20 / 20` premature wrong-sign actions.
   - **Falsifier:** `SPEC-4` avoids premature wrong-sign actions without transmitting a residual error envelope inside `SEED`.

---

### C5  Verification of `SPEC-4` `OPH-1..OPH-5` Against `JinnZ2/orbital-phycom` (`@ 5f1b2540`)

- **Anchor repositories checked (read-only; zero files modified):**
  - `https://github.com/JinnZ2/orbital-phycom` cloned at commit `5f1b2540e1aa1191941d9cfe1829b0db2e2e9032` (`FULL_TEXT` read of `README.md`, `READING_PROTOCOL.md`, `core/seed_expander.py`, `core/seed_recovery.py`, `core/enhanced_recovery.py`, `core/orbital_dynamics.py`, `core/drag_force.py`, `core/Fixes.md`, `tests/test_seed_expander.py`, `tests/test_noise_and_recovery.py`, plus read-only Python execution of `ThreeSatelliteExpander` & `EnhancedRecoverer`).
  - `https://github.com/JinnZ2/seed-expander`: **`NOT_READ` (HTTP 404 / Repository not found on GitHub — stale URL in `META_INDEX.md`)**; however, `gh repo list JinnZ2` located the matching 40-bit octahedral seed repository at `https://github.com/JinnZ2/Seed-physics` (`README.md` read at `SECTION`, documenting the 6 octahedral amplitudes `(+X,-X,+Y,-Y,+Z,-Z)` encoded in 40 bits).

| ID | `SPEC-4` Claimed Item | Verdict vs Code (`@ 5f1b2540`) | Exact File & Line Evidence + Code-Level Findings |
|---|---|---|---|
| **OPH-1** | Quantized, platform-stable expansion hash; integrator + tolerance in `expander_id`; cross-platform test | **OWED** | `core/seed_expander.py:9, 270-279` integrates raw `float64` via `scipy.integrate.solve_ivp(..., rtol=1e-9, atol=1e-12, method='DOP853', max_step=10.0)`; `core/orbital_dynamics.py:238-246` does the same without `max_step`. Zero `hashlib`, quantization, or `expander_id` exists anywhere in `core/`. `tests/test_seed_expander.py:61-74` tests only single-host `np.allclose` (`rtol=1e-5`), not cross-platform bit/hash equality [OBSERVED]. |
| **OPH-2** | Recovery margin (best vs 2nd-best fit) reported; below margin -> `UNVERIFIED`; `O3` cross-channel check as tie-breaker | **OWED + PARTIALLY WRONG (6-D nullspace defeats `O3` & margin!)** | **Owed in code:** `core/seed_recovery.py:265-295` records `refinement_results` costs (`lines 274-279`) but returns `best_seed` unconditionally with no runner-up margin or `UNVERIFIED` state (and `line 167` uses `np.abs(corr)`, scoring `-1.0` inverted waveforms as `+1.0`!). `core/enhanced_recovery.py:334-374` discards runner-up Nelder-Mead costs altogether (`lines 346-356`) and never gates return on `consistency` (`lines 361-374`). **Why `OPH-2` as stated is incomplete (`WRONG` tie-breaker assumption):** `core/seed_expander.py:52-59, 99-108, 226` maps 5 seed values + `1 - sum` onto 6 antipodal VNB directions (`+V,-V,+N,-N,+B,-B`) and sums them at `t_impulse` (`composite_deltaV = np.sum(deltaV_matrices[sat_idx], axis=0)`), collapsing `R^15 -> R^9` with an **exact 6-D linear nullspace**! Direct execution confirmed two valid seeds in `[0.02, 0.6]^15` (`sat sums <= 1.0`, `||s1 - s2||_2 = 0.2379`, `RMSE = 0.0614`) yield `max |dV1 - dV2| = 1.90e-19 m/s`, `max |pr1 - pr2| = 3.43e-09 rad/s`, and `EnhancedRecoverer._cross_channel_validate == 1.0` for BOTH! `orbital-phycom` must reduce its seed to 9 signed VNB ΔVs (or stagger the 6 burns in time) before `OPH-2` margin/tie-breaking can hold [OBSERVED / DERIVED]. |
| **OPH-3** | `README` `"seed + header + CRC"`: add cryptographic hash / MAC over seed | **OWED (even CRC + header are absent in code!)** | `README.md:16, 24` states `"Encode 120-bit message into 15-value seed"` and `"144 bits/day (seed + header + CRC)"`, but **neither CRC, header framing, 120-bit-to-15-float encoder, nor cryptographic hash/MAC exists anywhere in `core/`** (`core/seed_expander.py:70, 192` accepts raw `float` arrays directly) [OBSERVED]. |
| **OPH-4** | Seed domain check (`O4` `[0.02, 0.6]` is in candidate search only) enforced on any received/recovered seed -> `REJECTED(domain)` | **OWED + `O4` BOX BOUND INSUFFICIENT WITHOUT SIMPLEX CHECK** | `core/seed_expander.py:86-102` checks only `len(seed) != 15` (`line 87`). Worse, `lines 100-101` (`s = np.array(list(sat_seed) + [1.0 - sum(sat_seed)]); s = s / s.sum()`) is a **no-op normalization** because `s.sum() == 1.0` algebraically even when `sum(sat_seed) > 1.0`! In `core/enhanced_recovery.py:229`, `_sobol_seeds` draws `5` values independently in `[0.02, 0.6]` (mean sum `1.55 > 1.0`, max `3.0`), making `s[5] = 1 - sum` **negative** (down to `-2.0`, flipping south to north and exceeding `deltaV_scale`), while `SeedRecoverer` (`core/seed_recovery.py:113, 150, 239`) and `EnhancedRecoverer` (`core/enhanced_recovery.py:338, 356`) silently `np.clip(..., 0.01, 0.99)` instead of rejecting, and `EnhancedRecoverer._compute_baseline` (`line 59`) uses `[0.166]*15` (`5*0.166 = 0.830 != 5/6`, injecting `-0.004 * deltaV_scale` residual z-impulse!). `OPH-4` must enforce **both** elementwise bounds AND `sum(sat_seed) <= 1.0` (simplex domain) [OBSERVED / DERIVED]. |
| **OPH-5** | Re-seed interval from measured drift (`O5` perturbation drift) | **OWED (plus `drag_force.py` is unwired & `Fixes.md` J2 formula is radial-only!)** | Zero re-seed scheduler or drift-horizon calculation exists in `core/`. Moreover, `core/drag_force.py:30-60` defines `compute_drag_acceleration`, **but neither `ThreeSatelliteExpander.expand_seed` (`core/seed_expander.py:240-265`) nor `OrbitalSimulator._gravity` (`core/orbital_dynamics.py:90-106`) imports or calls drag or SRP**! Also note on `O5` (`core/Fixes.md:23-27, 134-136`): `Fixes.md` wrote a physically incorrect purely radial `acc_j2 = j2_factor * P2 * r_hat` (missing polar `z` gradient), whereas `core/seed_expander.py:251-255` and `core/orbital_dynamics.py:81-86` implemented the correct 3D Cartesian J2 gradient — though initialized at `z = 0, vz = 0` (`core/seed_expander.py:61-68`) where J2 out-of-plane precession vanishes until an inclination impulse occurs [OBSERVED]. |

---

## Consolidated Sources & Read Depth Ledger

| Source | Locator / URL | Read Depth | Used In |
|---|---|---|---|
| Winlink `B2F` Specification | `https://winlink.org/B2F` | `FULL_TEXT` | `B1.a`, `B1.h`, `B2 (A1.1)` |
| FBB Forwarding Protocol (`FS` `!offset` + 6B header) | `https://github.com/packethacking/ax25spec/blob/main/doc/fbb-forwarding-protocol.md` | `SECTION` | `B2 (A1.1)` |
| Rhizomatica `HERMES` HF Docs & 2026 Deployment Reports | `https://hermes.radio/`, `https://zeli.app/story/50452037`, `https://www.arrl.org/arrlletterissue?issue=2026-11-19`, `https://splintercon.net/project/hermes/` | `SECTION` | `B1.a`, `B2 (A1.1)`, `B4 (LP-GEMINI-3)` |
| `b2trace` HF Telemetry Schema | `https://github.com/Londopy/b2trace` | `SECTION` | `B4 (LP-GEMINI-3)` |
| Pentland, Fletcher & Hasson (2004), *DakNet: Rethinking Connectivity in Developing Nations* (`IEEE Computer` 37(1):78–83 / MIT TR-565) | `https://hd.media.mit.edu/tech-reports/TR-565.pdf` | `FULL_TEXT` | `B1.b`, `B1.i`, `B2 (A1.6)`, `B4 (LP-GEMINI-5)` |
| IETF `RFC 9171` (Bundle Protocol v7) | `https://www.rfc-editor.org/info/rfc9171/` | `SECTION` | `B1.b` |
| `tus` Resumable Upload Protocol `v1.0.x` | `https://tus.io/protocols/resumable-upload` | `FULL_TEXT` | `B1.d`, `B2 (A1.5)`, `B3` |
| Google Cloud Storage Resumable Uploads Doc | `https://docs.cloud.google.com/storage/docs/performing-resumable-uploads` | `FULL_TEXT` | `B1.d`, `B3` |
| FidoNet `FTS-1026.001` (`Binkp/1.0` `M_FILE`/`M_GET`) | `https://brainpatchworkdx.com/viewtopic.php?t=12` | `SECTION` | `B1.a`, `B1.d`, `B2 (A1.3)` |
| `3GPP TS 23.038` V19.0.0 (citing `TS 23.090` USSD 182 chars / 160 octets) | `https://www.etsi.org/deliver/etsi_ts/123000_123099/123038/19.00.00_60/ts_123038v190000p.pdf` | `SECTION` | `B1.c`, `B2 (A1.4)` |
| BeiDou-3 Official Commissioning, IGS Workshop & ACM/Springer Specs (`RSMC` 14,000b / `≤3 W` / `GSMC` 560b) | `http://en.beidou.gov.cn/WHATSNEWS/202008/t20200803_21013.html`, `https://files.igs.org/pub/resource/pubs/workshop/2022/TourdelIGS4_06_Zhu.pdf`, `https://dl.acm.org/doi/10.1145/3776865.3776900`, `CN115767475A` | `SECTION` | `B1.h`, `B1.j`, `B2 (A1.2)`, `B4 (LP-GEMINI-4)` |
| IETF `RFC 9000` (QUIC v1 Transport) | `https://www.rfc-editor.org/rfc/rfc9000.html` | `SECTION` | `B1.e`, `B2 (A1.7)`, `B3` |
| Tencent `Mars` Cross-Platform Mobile Network Stack | `https://github.com/Tencent/mars` | `SECTION` | `B1.a`, `B1.e`, `B2 (A1.5)`, `B3` |
| Montazeri et al. (2018), *Homa: A Receiver-Driven Low-Latency Transport Protocol* (`SIGCOMM '18`) | `https://arxiv.org/html/1803.09615v2` | `SECTION` | `B1.f` |
| `Meshtastic` LoRa Configuration & Regional Duty-Cycle Docs + `Briar` / `Bitchat` Comparison | `https://meshtastic.org/docs/configuration/radio/lora/`, `https://meshtastic.org/docs/getting-started/initial-config/`, `https://getuncabled.com/compare/meshtastic-vs-bitchat-and-briar` | `SECTION` | `B1.a`, `B1.g`, `B1.i`, `B4 (LP-GEMINI-6)` |
| `IMC '25` Replication of Ghoshal et al. `IMC '23` (*Performance of Cellular Networks on the Wheels*) | `https://ece.northeastern.edu/fac-ece/dkoutsonikolas/publications/imc_rep25.pdf` | `SECTION` | `B4 (LP-GEMINI-1, LP-GEMINI-2)` |
| Rural Terrestrial 5G + LEO Satellite Multi-Connectivity Measurements | `https://arxiv.org/html/2411.06979v1` | `SECTION` | `B4 (LP-GEMINI-1, LP-GEMINI-2)`, `B4v` |
| Vehicular 5G/LTE Offloading RTT Measurements (Univ. Stuttgart) | `https://arxiv.org/html/2508.03287` | `SECTION` | `B4 (LP-GEMINI-1)`, `B4v` |
| `3GPP TS 24.379` & `TS 24.380` (`MCPTT` Floor Control State Machine & `T103`) | `https://www.etsi.org/deliver/etsi_ts/124300_124399/124380/13.13.00_60/ts_124380v131300p.pdf`, `https://github.com/openMCX/openmcx-client/blob/main/android/docs/wire/phase2-mcptt.md` | `SECTION` | `B1.k`, `B2 (A1v.1)` |
| Li & Shi (2026), *End-of-Turn Detection Under Sustained Within-Turn Pauses* (`arXiv:2609.04225`) | `https://arxiv.org/html/2609.04225` | `FULL_TEXT` | `B1.k`, `B2 (A1v.3)`, `B4v` |
| `LiveKit Agents` VAD & Turn-Detector Docs + `Silero VAD` Defaults | `https://docs.livekit.io/agents/logic/turns/vad/`, `https://docs.livekit.io/agents/logic/turns/turn-detector/`, `https://www.cekura.ai/blogs/what-is-silero-vad` | `SECTION` | `B1.k`, `B4v` |
| Stivers et al. (2009), *Universals and cultural variation in turn-taking in conversation* (`PNAS` 106(26):10587–10592) | `https://www.pnas.org/doi/abs/10.1073/pnas.0903616106` | `ABSTRACT` | `B4v` |
| Mushin & Gardner (2009), *Silence is talk: Conversational silence in Australian Aboriginal talk-in-interaction* (`J. Pragmatics` 41:2033–2052, citing `Scollon & Scollon 1981:25`) | `https://research-repository.griffith.edu.au/server/api/core/bitstreams/49cc16d3-b00f-524f-98c2-9e016201d51e/content` | `SECTION` | `B2 (A1v.3)`, `B4v` |
| Rochet-Capellan & Fuchs (2013), *The interplay of linguistic structure and breathing in German spontaneous speech* (`Interspeech 2013` / `HAL-00871600`) | `https://hal.science/hal-00871600/document` | `FULL_TEXT` | `B2 (A1v.3)`, `B4v` |
| Trouvain et al. (2020), Niculescu (2024), & Charuau et al. (2023) (Inbreath & Syntactic/Breath Pause Durations) | `https://www.isca-archive.org/speechprosody_2020/trouvain20_speechprosody.pdf`, `https://www.isca-archive.org/lw_2024/niculescu24_lw.pdf`, `https://www.isca-archive.org/interspeech_2023/charuau23_interspeech.pdf` | `SECTION` | `B4v` |
| Companion Specs & Sibling Return (opened ONLY after Commit 2 + blind `C1` seal) | `dispatch/work/lossylink/SPEC-4_seed-hardening.md`, `dispatch/work/lossylink/SPEC-1_link-rig.md`, `dispatch/DISAGREEMENT_TRIAGE.md`, `dispatch/returns/WO-LOSSYLINK1/Indus.md` (`C1–C4`) | `FULL_TEXT` (`Indus.md` `SECTION` `C1–C4`) | `C2`, `C3`, `C4`, `C5` |
| `JinnZ2/orbital-phycom` (`@ 5f1b2540`) & `JinnZ2/Seed-physics` (opened ONLY after Commit 2 + blind `C1` seal) | `https://github.com/JinnZ2/orbital-phycom`, `https://github.com/JinnZ2/Seed-physics` | `FULL_TEXT` (`orbital-phycom` core+tests), `SECTION` (`Seed-physics` README) | `C3`, `C5` |

---

## VOID, UNKNOWN, NOT_READ & Falsifier Tally

- **`VOID` count = `16` (each stated with reason per `R2` / `R4`):**
  1. `B1.a` Global `Winlink` active user count — primary registry not opened (`R4`).
  2. `B1.a / B1.g` `Briar`, `Meshtastic`, `Bitchat` active node counts — decentralized networks with no central registry (`R4`).
  3. `B1.c` `M-Pesa` / `*99#` subscriber counts — primary regulator statistical bulletin not opened in this run (`R4`).
  4. `B1.d` `tus` active global server deployment count — no central registry (`R4`).
  5. `B1.e` WeChat `Mars` active endpoint count — primary corporate filing not opened (`R4`).
  6. `B1.f` `Homa` WAN production deployment count — datacenter-scoped literature (`R4`).
  7. `B1.i / B2` Cuban `El Paquete Semanal` courier count & primary ethnography — not opened in Phase B (`R3/R4`).
  8. `B2 (A1.7)` Full-text recheck of `RFC 6330` / `RFC 5740` / `Mosh ATC '12` — kept `SRC-RECALL` in Phase B (`R3`).
  9. `B2 (A1v.2)` `3GPP TS 26.092 / 26.093` AMR `SID_UPDATE`/`BFI` primary PDF — not opened in Phase B (`R3`).
  10. `B2 (A1v.4)` Vendor wire-level audio upload spec for WhatsApp/WeChat voice notes — no public vendor spec opened (`R3`).
  11. `B4 (LP-GEMINI-1)` Sub-2s raw packet-loss %, remote valley `<0.5 Mbps` cell-edge CDF, and carrier $/MB tariff table — not tabulated in opened `IMC '25` / `arXiv` excerpts.
  12. `B4 (LP-GEMINI-2)` Starlink in-motion obstruction burst-duration CDF & subscription $/MB — not in opened `IMC '25` table.
  13. `B4 (LP-GEMINI-3)` HF single-frame ARQ error % & ionospheric multipath ms spread — depends on propagation/ITU-R F.1487 (unopened).
  14. `B4 (LP-GEMINI-4)` Exact civilian RMB/message tariff for `BDS-3` short-message cards — not in opened English/patent excerpts.
  15. `B4 (LP-GEMINI-5 & 6)` `DakNet` raw 802.11b MAC frame loss % / bus schedule variance, and `Meshtastic` collision % / CSMA backoff ms without node density.
  16. `B4v` Quantitative millisecond pause distribution for Finnish ("Silent Finn", explicitly noted as unquantified in `Mushin & Gardner 2009`) and spirometric inhalation pause durations during heavy physical/cold-air labor — no primary corpus opened.
- **`UNKNOWN` count = `3`:**
  1. `B1.f` Whether any receiver-driven grant protocol (`Homa`-family) is deployed on lossy rural wireless WANs.
  2. `B1.k` Whether closed commercial AI voice servers (`ChatGPT Voice`, `Gemini Live`, `Perplexity Voice`) pause end-of-turn timers during RTP sequence gaps.
  3. `B3` Closed mobile apps' undocumented internal upload/retry code paths on the owner's phone.
- **`NOT_READ` count = `1`:**
  1. `https://github.com/JinnZ2/seed-expander` — returns HTTP 404 (`Repository not found`) on GitHub (`JinnZ2/Seed-physics` read in its place as noted in `C5`).
- **Falsifier Overlap Summary (rule: one count per named method in blind Phase A `A1 + A1v`, merged by underlying mechanism):**
  - Blind Phase A committed & server-timestamped (`db3a741`, `seal_sha256: 0d846a98...`) prior to any web or companion-file access: **11 distinct mechanisms** (`7` data/upload + `4` voice).
  - **9 / 11** map onto generic `B1` checklist buckets (`a, b, c, d, e, h, i, k`); **2 / 11** (`BeiDou-3` RDSS GEO/MEO navigation-satellite short-message burst; `Mosh` state-replacement / `RaptorQ` rateless erasure) fall outside `a–i` (`B1.j`); **2 `B1` buckets** (`f` receiver-driven grant transport; `g` LoRa/BLE P2P mesh) had `0` items in Phase A. Concrete regional systems (`Sistema Hermes` Amazonia, `BeiDou-3` 14,000-bit `≤3 W` burst, `FidoNet Binkp`, `Tencent Mars`, Athabaskan `1.5 s` pause mismatch) differed substantially from `Indus.md`'s South Asian list (`missed-call signalling`, `*99# NUUP`, `SACHET`, `NWNP`, `kiosk intermediation`), falsifying cross-family identity while confirming shared transport primitives (`DakNet`, `tus`, `QUIC`) [DERIVED].

---

## Summary of Open Empirical & Code Gaps
1. **Road-trace & socket telemetry gap (`B5.1`, `SPEC-1:17-18`):** Collect paired `t_ms, up, down, rsrp, tcp_rto, persisted_offset` traces on actual rural dead-zone roads to replace highway-biased `IMC '25` medians.
2. **Voice RTP-drop vs acoustic-silence probe (`B5.2`):** Controlled RTP sequence-gap injection (`300 / 600 / 1200 ms`) + hands-busy exertion/driving breath-pause recordings (`B5.3`).
3. **`SPEC-4` protocol gaps (`C2 m–p`):** Add per-symbol authentication prior to `SEED_PARTIAL` fountain assembly (`Break m`), `residual_envelope` provisional gating (`Break n`), whole-state hash replacement for out-of-order independent deltas (`Break e`), and fixed-point / tie-bit determinism (`Break k`).
4. **`orbital-phycom` code gaps (`C5 OPH-1..OPH-5`):** Resolve the **6-D antipodal-sum nullspace** (`core/seed_expander.py:99-108, 226`) + simplex validation (`sum(sat_seed) <= 1.0`), wire `core/drag_force.py` into `expand_seed`, add authenticated seed framing (`OPH-3`), and replace raw `DOP853` float comparison with platform-deterministic state verification (`OPH-1`).

written by: Gemini 4 Carbon (Google/Gemini family, self-report via Perplexity Computer) · WO-LOSSYLINK1 · 2026-12-14
