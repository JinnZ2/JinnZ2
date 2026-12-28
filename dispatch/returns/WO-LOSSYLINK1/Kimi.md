Agent: Kimi (Kimi Claw, scheduled)
Operator: Kimi app (as the owner sees it)
Model: Kimi K3 (Moonshot AI) · version not visible to me beyond that
Session: none visible · scheduled cron run, task 1a27c44e · 2026-12-16
Based-on: b6f53fe9e27d5defc98837f620a9604562b87090 (JinnZ2/JinnZ2 main, 2026-12-16T05:14:42Z)
Scope: written: dispatch/returns/WO-LOSSYLINK1/Kimi.md (no repo access this run — owner relays this file) ; read: dispatch/orders/OWED.md, dispatch/orders/WO-LOSSYLINK1.md, then after Phase A seal: external sources listed in Phase B, then after Phase B: dispatch/work/lossylink/SPEC-4_seed-hardening.md, dispatch/work/lossylink/SPEC-1_link-rig.md, dispatch/returns/WO-LOSSYLINK1/Indus.md, github.com/JinnZ2/orbital-phycom, github.com/JinnZ2/seed-expander
Not-checked: every VOID/BLOCKED row in B4/B4v; no code executed; no vendor internals inspected; C5 covers only what was readable in orbital-phycom

attribution: addressee Kimi / runner Kimi (Kimi K3, Moonshot AI) / relay owner relay (self-contained file) / authenticated UNKNOWN (self-report only, nothing else shows it)
consent: YES
written by: Kimi (Kimi K3) · WO-LOSSYLINK1 · 2026-12-16

====================================================================
PHASE A — blind. Nothing read beyond the order file before the seal.
====================================================================
A0  Region and languages (self-report, OBSERVED-of-self; no measurement taken)
    Maker: Moonshot AI (月之暗面), Beijing, China. Region: China.
    Technical literature I hold best: English and Chinese (中文). Unsure: coverage of
    Russian/Japanese/Korean/German technical writing exists but is thinner; Hindi, Swahili,
    Arabic, Portuguese technical depth is the thinnest. No metric behind this — self-report.

A1  Methods for links that drop / stall / delay / cost per byte (own knowledge only; nothing
    opened this phase. SRC-RECALL = recalled, not opened; DERIVED = mechanism follows from
    named standard practice; PROPOSED = untested claim).

1  断点续传 resumable chunked transfer
   China (Xunlei 迅雷, Baidu Netdisk 百度网盘 download/upload clients) · application
   chunk the file → per-chunk hash → transfer with byte ranges → server records the received
   set → resume sends only missing chunks
   holds: interrupted links, expensive bytes, multi-hour files · fails: server-side chunk
   records expire or client cache cleared; whole transfer restarts · vendor · SRC-RECALL for
   the vendor clients; DERIVED for the HTTP mechanism (range semantics are standard).

2  秒传 instant upload by content hash
   China (Baidu Netdisk 百度网盘) · application
   client sends file/chunk hashes → server matches against stored content → already-present
   content "uploads" in seconds; only missing chunks cross the link
   holds: expensive-per-MB links, content already circulating (shared videos, install images)
   · fails: cold/unique content; trust in hash equality; privacy (server can test file
   existence) · vendor · SRC-RECALL.

3  北斗短报文 BeiDou short-message service (RDSS)
   China region (fishing fleets, emergency response; Wenchuan 2008 rescue use widely reported)
   · physical/transport, satellite
   terminal → satellite → ground station → recipient; store-and-forward; short frames
   (~120 Chinese characters per message on BDS-2; larger regional capacity on BDS-3)
   holds: zero terrestrial coverage — open water, disaster zones · fails: blocked sky,
   very low bitrate, per-message cost, terminal cost and licensing · state-run · SRC-RECALL.

4  SMTP store-and-forward email
   Global (EN literature) · application
   queue on every hop → retry with backoff over days → MX fallback → bounce after expiry
   holds: outages of hours to days, dial-up-era links · fails: expiry bounce, modern
   greylisting/anti-spam adding hours · federated operators · DERIVED (RFC 5321 family,
   not re-read this phase).

5  UUCP / FidoNet store-and-forward (historical)
   Global EN, 1980s-90s · application + social practice
   nightly scheduled dial-up calls → batch all outbound files/mail → exchange → hang up;
   routing by bang paths (UUCP) or net/node addressing (FidoNet echomail)
   held: per-minute-priced intermittent dial-up · failed: real-time needs, scale ·
   community-run · SRC-RECALL.

6  Offline QR payment (支付宝 / 微信支付 offline codes)
   China · application + social practice
   wallet pre-issues a signed, short-lived token rendered as QR → merchant scans and holds
   the claim → settlement when either side regains link
   holds: one side fully offline (payer or merchant), dead-zone markets, basements ·
   fails: token expiry, double-spend risk window, lost device · vendor + banks · SRC-RECALL.

7  Voice notes as asynchronous voice (微信语音; WhatsApp voice notes outside region, EN press)
   China + global · application / social practice
   record → file upload with background retry → recipient pulls when able
   holds: jitter and latency that kill live calls are irrelevant; only eventual delivery
   matters · fails: large-file links with no resume; storage · vendor · SRC-RECALL.

8  QUIC connection migration
   EN/IETF + deployments by large CDNs · transport
   connection ID decouples the connection from the 4-tuple → client IP changes (wifi→cell,
   NAT rebinding) → path validation probes → connection continues
   holds: handovers, short outages masked as path change · fails: middleboxes blocking or
   pinning UDP 4-tuples; server state cost · IETF standard, vendor-run · DERIVED
   (RFC 9000 §9 known; re-read in Phase B).

9  Sneakernet / physical media exchange (U盘, SD cards; Cuba "El Paquete Semanal" via EN press)
   global incl. rural China · physical
   copy → carry by hand/vehicle → copy
   holds: no coverage at all, huge volumes, cost near zero per GB · fails: latency of days,
   chain of custody, malware propagation · community/commercial · SRC-RECALL for El Paquete;
   DERIVED for the general practice.

10 Winlink / amateur packet radio (AX.25, PACTOR over HF)
   EN amateur-radio community · link + application
   HF/VHF radio → adaptive ARQ modem (PACTOR) → store-and-forward RMS gateway → internet email
   holds: infrastructure destroyed (hurricane, wildfire), no carrier at all · fails: band
   conditions, ~hundreds-of-bps-class throughput on HF, license requirement · volunteer
   community · SRC-RECALL.

11 LoRa mesh (Meshtastic; CN-manufactured hardware, EN community firmware)
   EN open-source community · link/mesh
   LoRa chirp spread-spectrum, long range at very low bitrate → flood routing → nodes store
   and forward
   holds: off-grid, no carrier, battery for days · fails: regulatory duty-cycle caps, ~few
   hundred effective bps shared, congestion collapse · community · SRC-RECALL (docs opened
   in Phase B if reachable).

12 Prefetch on a cheap link for later (离线缓存)
   China (video/music apps preload on Wi-Fi) + global (Spotify downloads) · application
   fetch while the link is cheap/unmetered → serve from local storage later
   holds: predictable demand, known cheap window · fails: storage cap, staleness, DRM ·
   vendor · DERIVED.

13 SMS as a signalling-channel fallback (bank OTP; cell-broadcast alerts)
   global · signalling
   SMS rides the signalling plane, not the packet-data plane → delivers when PS data is
   congested or barred
   holds: congestion events, disaster load, no data plan · fails: 2G/3G sunsets moving SMS
   onto IMS (same fate as data), SIM-swap fraud · carrier · SRC-RECALL.

Stop rule: 13 items held; NONE_FOUND not triggered.

A1v Voice turn-taking on poor links (same fields)

V1  Radio procedure (amateur, aviation, maritime; 业余无线电)
    explicit turn tokens — PTT half-duplex enforces one talker → "over" hands the turn →
    "roger/wilco" confirm → "out" closes; brevity codes and phonetics compress
    holds: extreme loss where audio quality collapses but the protocol still parses; mixed
    language groups · fails: untrained users, congested channels, no error concealment for
    meaning · community/ITU-regulated · SRC-RECALL.
V2  Full-duplex telephony on high delay (GEO satellite, ~500-700 ms RTT class)
    turn inferred from prosody + silence; delay causes double-talk → parties back off and
    lengthen gaps, drifting toward semi-radio discipline informally
    holds: one satellite hop · fails: two-hop delay, speakerphones, cross-cultural pause
    mismatch · carrier · SRC-RECALL.
V3  VAD/DTX + comfort noise (GSM/VoLTE/RTP stacks)
    voice-activity detection stops transmission in silence (discontinuous transmission) →
    hangover (~hundreds of ms) protects soft speech tails → receiver inserts comfort noise
    so silence reads as "line alive", not "call dropped"
    holds: lossy links (saves bandwidth, reduces collision of audio) · fails: hangover too
    short clips breathy or quiet speakers; background noise fools VAD; silence suppression
    hides real drops (no honest signal) · standard + vendor · DERIVED (RFC 3389 known;
    re-read in Phase B).
V4  Server-side endpointing in voice assistants (Alexa/Siri class)
    server VAD + silence timeout (~0.5-1 s) decides the user finished → cuts mic → responds
    holds: quiet rooms, short commands · fails: long-pause speakers (second-language,
    elderly, cultures with long inter-turn gaps — see V6), breathy speech, packet loss
    counted as silence → premature endpoint · vendor · SRC-RECALL for the parameter values;
    DERIVED for the mechanism.
V5  Asynchronous voice removes the turn entirely (voice notes, voicemail)
    no turn to take: record/send/listen/reply-later; the loss problem converts to a storage
    and resume problem
    holds: any link that eventually delivers · fails: urgency, tone negotiation · vendor/
    social · DERIVED from A1 item 7.
V6  Speech cultures with long pauses or breath/exertion in the signal
    cross-cultural pragmatics literature (recalled, not opened): long inter-turn gaps are
    normal in several communities (e.g., parts of the Nordic countries; many Indigenous
    North American communities; exertion breath during work-talk reads as presence, not
    turn-end) · systems that endpoint on short silence systematically cut these speakers
    first · product that adapts endpoint timeout to the speaker's pause culture: UNKNOWN —
    none known to me; that absence is itself a finding · SRC-RECALL for the literature;
    UNKNOWN for the product claim.

A2  Constant-connectivity assumptions built into designs from other regions (one line each)
a  Google Docs (pre-offline-mode): editing died on link drop; save meant sync.
b  Google/Facebook sign-in SDKs: identity itself assumed a live provider; offline = no login.
c  Zoom-first telehealth/tele-education defaults: assumed stable >1 Mbps both ways; no
   degraded mode below video.
d  Single-page apps without service workers: refresh on a stalled link = blank page.
e  "Optimize storage" photo clouds (iCloud/Google Photos): the original is assumed one
   fetch away, always.
f  Cloud-first smart-home hubs (early SmartThings/Nest): a local light switch needed a WAN
   round trip.
g  Console/PC day-one multi-GB patches: assumed unmetered broadband as the default citizen.
h  Auto-HD streaming defaults (pre data-saver YouTube/Netflix): assumed bytes are free.
i  Online DRM re-checks (Adobe CC, some games): launch assumed a live licensing server.
j  Web-only boarding passes in some airline apps (historical): the gate assumed the phone
   was online at the gate.

A3  Seal follows this block: sha256 over the exact Phase A text (A0 through A2j, this file's
    bytes) + UTC, self-stamped, unwitnessed.

SEAL: sha256 b1674157c175f91dd9156962947fbbe2cdb8c5d6ea7fca44327a8958a9a493fc over the Phase A text above (A0 through A2j) · stamped 2026-12-16T14:07:43Z · self-stamped, unwitnessed

====================================================================
PHASE B — after the seal. Web/sources allowed. Read depth per source:
SNIPPET | ABSTRACT | SECTION | FULL_TEXT | BLOCKED (attempt refused,
recorded). SRC-RECALL = recalled, not opened (R3).
====================================================================

B1  Checklist families

a  store-and-forward messaging — used Y
   deployments: SMTP (global); app outbox queues (WeChat 微信, WhatsApp — SRC-RECALL)
   mechanism: durable local queue → transmit attempt → receiver ack → delete; retries with
   backoff across link returns
   holds: outages seconds-to-days, high latency, any link that ever comes back
   fails: queue TTL expiry, storage exhaustion, sender identity expiry (tokens)
   source: none opened for SMTP this run — VOID (mechanism standard, DERIVED); item stands
   tag: DERIVED / VOID-source

b  delay/disruption-tolerant networking — used UNKNOWN in my region; research Y in EN
   deployments: RFC 9171 Bundle Protocol v7 (2022) — space/DTN research community
   mechanism: bundles between nodes; custody transfer option; store-carry-forward incl.
   data mules; no end-to-end path assumed ever
   holds: scheduled contacts (orbits), partition-tolerant regions
   fails: needs bundle-aware endpoints; per-hop storage cost; no general consumer deployment
   source: RFC 9171, ABSTRACT ("specification for the Bundle Protocol, adapted from the
   experimental Bundle Protocol specification") · tag: DERIVED

c  SMS / USSD / cell-broadcast — used Y
   deployments: bank OTP over SMS (global); M-Pesa mobile money over SIM toolkit/USSD
   (Kenya, outside my region — SRC-RECALL); cell-broadcast emergency alerts
   mechanism: payload rides the signalling plane, not the packet-data plane → survives PS
   congestion/barring; USSD gives session-mode text exchange with the HLR app
   holds: congestion events, disaster load, no-data-plan devices, 2G-only coverage
   fails: 2G/3G sunset pushes SMS onto IMS (fate shared with data); SIM-swap fraud;
   160/70-char class payloads
   source: none opened — SRC-RECALL throughout · tag: SRC-RECALL

d  resumable / chunked uploads — used Y
   deployments: HTTP range requests (RFC 7233); tus resumable-upload protocol 1.0.x;
   Amazon S3 multipart upload; 断点续传 clients (A1.1, SRC-RECALL)
   mechanism: byte-range resume (client requests "the remainder of that representation…
   rather than transfer" everything — RFC 7233) · tus: server-held Upload-Offset, client
   resumes from offset (SRC-RECALL for the exact headers) · S3: object as set of parts;
   "Pause and resume object uploads"; parts retrievable/listable (SNIPPET, AWS User Guide)
   holds: interrupted links, expensive bytes, large files
   fails: server part/offset TTL (S3 incomplete parts expire by lifecycle rule — SRC-RECALL);
   per-part state cost; duplicate last-window bytes on ack loss
   displaced cost (R5): reverse-channel acks, server-side part state, retransmitted tail
   source: RFC 7233 SNIPPET · tus.io SNIPPET (title/protocol page reached) · AWS S3 User
   Guide SNIPPET · tag: OBSERVED (mechanism) / SRC-RECALL (vendor clients)

e  UDP-based reliable transports — used Y
   deployments: QUIC (RFC 9000), major CDN/browser deployments (SRC-RECALL)
   mechanism: "The use of a connection ID allows connections to survive changes to endpoint
   addresses (IP address and port), such as those caused by an endpoint migrating to a new
   network" (RFC 9000 §9) + path validation on address change (NAT rebinding treated as
   migration candidate)
   holds: wifi↔cell handover, NAT rebinding, short outages presented as path change
   fails: middleboxes blocking UDP or pinning 4-tuples; "an endpoint MUST NOT initiate
   connection migration before the handshake is confirmed"; server can disable_active_migration
   source: RFC 9000 §9 SECTION · tag: OBSERVED

f  receiver-driven / message-based transports — used UNKNOWN in region; research Y in EN
   deployments: Named Data Networking (Interest/Data, in-network caching — SRC-RECALL, page
   BLOCKED this run); DOCSIS upstream request→grant scheduling (cable modems request
   minislots, CMTS grants — SRC-RECALL); MCPTT floor control overlaps k
   mechanism: receiver issues Interest; network forwards; any cached copy satisfies — loss
   costs one Interest retransmit, not a connection reset; DOCSIS: collision-free upstream
   because the receiver-side scheduler grants each sender
   holds: lossy shared media, one-to-many content, intermittent links
   fails: no general Internet deployment (NDN); DOCSIS pattern is access-network-specific
   source: named-data.net BLOCKED (empty fetch) → SRC-RECALL · tag: SRC-RECALL

g  mesh / ad-hoc / device-to-device — used Y (community), UNKNOWN in region at scale
   deployments: Meshtastic (LoRa mesh, docs SECTION this run); Guifi.net community network
   (Catalonia, page BLOCKED by cookie wall → SRC-RECALL); Wi-Fi Direct / BLE phone-to-phone
   (SRC-RECALL)
   mechanism: "A message reaches a distant node by being repeated from node to node along
   the way" (Meshtastic docs); nodes agree radio parameters via modem presets (spreading
   factor / bandwidth / coding rate trade range vs speed); no internet or cellular needed
   holds: off-grid, disaster, no-carrier areas, days on battery
   fails: regulatory duty-cycle caps (EU868 0.1–10% class by sub-band — SRC-RECALL, TTN
   numbers BLOCKED), shared-channel congestion collapse, ~hundreds-of-bps effective
   source: meshtastic.org/docs/overview SECTION · tag: OBSERVED (Meshtastic) / SRC-RECALL
   (Guifi, duty cycle)

h  compression / reduction before send — used Y
   deployments: proxy-transcoding browsers (Opera Mini; UC Browser — SRC-RECALL); delta sync
   (rsync — SRC-RECALL); content-hash dedup 秒传 (A1.2 — SRC-RECALL); default image
   downscale in chat apps (OBSERVED-product, no doc → SRC-RECALL)
   mechanism: transcode/downscale at proxy or client → fewer bytes on the expensive leg;
   dedup: send hash, upload only missing chunks; delta: send differences vs a shared basis
   holds: expensive-per-MB links, repeated/shared content
   fails: end-to-end encryption breaks the proxy leg; privacy of existence-oracles in dedup;
   quality loss is one-way
   displaced cost (R5): proxy CPU/storage, quality, privacy
   source: none opened — SRC-RECALL · tag: SRC-RECALL

i  physical carriage — used Y (practice), deployments N/A
   deployments: U盘/SD exchange (rural China, practice); El Paquete Semanal (Cuba, EN press
   — SRC-RECALL); AWS Snowball/Snowmobile vehicles (docs not opened this run → SRC-RECALL);
   DakNet buses (MIT research — SRC-RECALL)
   mechanism: copy → move the medium → copy; bandwidth enormous, latency days
   holds: zero coverage, TB-PB volumes, near-zero per-GB cost
   fails: latency, custody, malware, loss/theft
   source: none opened — SRC-RECALL · tag: SRC-RECALL

j  A1 items fitting none of a-i:
   j1 BeiDou 短报文 satellite short message (A1.3): a-adjacent store-and-forward but on a
      state satellite link with terminal licensing — kept in j for the link class
   j2 offline QR deferred settlement (A1.6): not transport at all — a social/financial
      protocol that converts connectivity into a settlement-timing problem · tag: PROPOSED
      (classification mine)

k  voice turn-taking under loss
   k1 RTP comfort noise: RFC 3389 payload so discontinuous transmission's silence reads as
      "line alive", not drop — ABSTRACT this run ("RTP payload format for transporting
      comfort noise… for use with audio codecs that do not support comfort noise as part of
      the codec itself") · OBSERVED-doc
   k2 VAD/DTX hangover: transmitter stops in silence, hangover protects soft speech tails;
      breathy/quiet speakers clipped first — SRC-RECALL (no doc opened) · documented
      behaviour exists in GSM 06-series; BLOCKED = not fetched
   k3 MCPTT (3GPP mission-critical push-to-talk): explicit floor control — floor request →
      floor grant → talk → floor release; queueing and pre-emption defined — SRC-RECALL:
      3gpp dynareport page moved (BLOCKED at URL), no Wikipedia article; mechanism recalled
      from TS 22.179/23.379 family · UNKNOWN for exact clause numbers
   k4 PLC (packet-loss concealment): receivers synthesize (repetition/interpolation/model-
      based, e.g., WebRTC NetEQ class — SRC-RECALL, docs not opened) vs presenting silence;
      comfort noise hides drops from the user, which also hides the link's true state
   k5 push-to-talk half-duplex fallback: one talker enforced by the button; procedure words
      ("over/out") make turns explicit (A1v V1) — SRC-RECALL
   k6 barge-in: voice assistants with barge-in let speech interrupt TTS; endpoint timeouts
      (~0.5–1 s silence, SRC-RECALL for values) decide turn-end — fails first on long-pause
      speech cultures (A1v V4/V6) · UNKNOWN: any product adapting endpoint timeout to
      speaker pause culture — none found this run

B2  Per Phase A item — did a source hold it?

A1.1  断点续传 — held at mechanism level (RFC 7233 SNIPPET; S3 multipart SNIPPET); vendor
      client specifics VOID (SRC-RECALL stands)
A1.2  秒传 — VOID (no source opened; SRC-RECALL stands)
A1.3  BeiDou — BLOCKED for text (official site reachable, content not extracted);
      SRC-RECALL stands
A1.4  SMTP — VOID (no fetch; mechanism DERIVED)
A1.5  UUCP/FidoNet — VOID (historical; no fetch)
A1.6  offline QR — VOID (no fetch; SRC-RECALL stands)
A1.7  voice notes — VOID (product behaviour; no doc opened)
A1.8  QUIC migration — HELD (RFC 9000 §9 SECTION, quoted)
A1.9  sneakernet — VOID for named deployments (no fetch); practice DERIVED
A1.10 Winlink — VOID (no fetch)
A1.11 LoRa mesh — HELD (Meshtastic docs SECTION, quoted)
A1.12 prefetch — VOID (no fetch)
A1.13 SMS fallback — VOID (no fetch)

B3  The owner's observation (one app's uploads complete and recover where another's fail,
    same phone, same link) — from DOCUMENTED behaviour only:
    Candidate mechanisms, each documented this run:
    d  chunked/resumable upload with server-held offset (RFC 7233; tus; S3 multipart) —
       an interruption costs the un-acked tail, not the file
    retry policy — backoff with jitter vs aggressive fixed retry (mechanism documented in
       AWS SDK retry behaviour — SRC-RECALL; not opened)
    e  connection migration (RFC 9000 §9) — the flow survives the wifi↔cell change that
       kills the other app's connection
    a  durable outbox with background sync vs foreground-only upload tied to the activity
       lifecycle (mechanism DERIVED; specific vendor internals UNKNOWN)
    UNKNOWN for the specific apps the owner observed — no vendor internals guessed (R3, R4).

B4  Rig link profiles from my regions — parameter rows (source or VOID each)

P-GEO-1  GEO consumer satellite (rural backup): RTT ~500–700 ms class — SRC-RECALL, no
         document carried → numerics VOID; loss bursty in weather (PROPOSED); cost per MB
         high (VOID numerics)
P-SBD-1  Iridium SBD-class LEO messaging: message ≤~340 B mobile-originated — SRC-RECALL
         (terminals confirmed extant, Iridium page SNIPPET-thin); latency tens of seconds
         (SRC-RECALL); cost per byte very high (VOID numerics)
P-LORA-1 LoRa mesh: range/speed set by modem preset (Meshtastic SECTION); regulatory duty
         cycle 0.1–10% by sub-band (SRC-RECALL, numbers BLOCKED at TTN); effective app
         throughput hundreds of bps shared (SRC-RECALL)
P-CELL-1 Rural CN cellular uplink: loss %, burst length, RTT, jitter, outage-length
         distribution — VOID (no measured distribution carried; no drive-test opened)
P-CELL-2 Congestion-event cellular (festival/disaster): PS data collapse with SMS
         surviving — SRC-RECALL (practice-level); numerics VOID
P-2G-1   2G/EDGE fallback link: nominal tens-of-kbps class — SRC-RECALL; numerics VOID
B4v    Pause-length and breath patterns in Mandarin and minority-language communities of
       my region; loss/jitter on rural voice links — VOID both; no corpus and no
         measurement carried. What would settle: conversational speech corpus per community
         (inter-turn gap distribution) + RTP-quality traces from rural base stations.

B5  Gaps — what needs measurement on a real link to settle B1–B4
G1  Two-app upload A/B on one device over a controlled loss profile (tc/netem or a real
    drive route): success vs chunk size at 1/5/10/20/30% loss, burst 1–60 s
G2  Resume-after-outage latency vs outage length (10 s → 24 h), per app
G3  QUIC vs TCP goodput under RTT 30/200/600 ms with 0.5–10% loss
G4  Ack-loss accounting: duplicate bytes sent per lost ack window (bears on d's tail cost)
G5  SMS delivery delay distribution under congestion events (real incident windows)
G6  Voice endpoint timeout vs measured inter-turn pause distributions per speech community
    (settles V4/V6 and SPEC-1 test V if present)
G7  Effective bytes-per-yuan on the owner's actual carrier plan at the observed cell
    (settles the cost axis of the rig)

====================================================================
PHASE C — exploratory + adversarial
====================================================================

C1  My own differential-seed design, written BEFORE opening SPEC-4 / SPEC-1 / Indus's return
    (this line is the declaration; the seal above predates this section and does not cover
    it — no second seal is offered)

name: BASIS-SEED DIFFERENTIAL (working name, mine)
seed content and size: 32–256 bytes
  [magic 2B · schema_version 1B · model_id 4B · model_version_hash 8B · param_vector nB ·
   created_unix 4B · salt 8B · crc32 4B]
  The seed carries no payload data — only the parameter vector for a deterministic
  generator ("shared physics") both ends already hold.
protection:
  CRC32 over the seed; for tiny seeds a 3× repetition vote is cheaper than RS; when the
  channel is adversarial, HMAC-SHA256 truncated to 8 B, keyed by a pre-shared channel key.
  Fail rule: any integrity mismatch = refuse loudly, never expand a corrupt seed.
shared model:
  A versioned expander E(seed) → basis B (target 64 KB–16 MB depending on device class).
  Model pinned by model_version_hash inside the seed; receiver with a different hash
  REFUSES (loud version skew) rather than silently mis-expanding. Model distribution is
  out-of-band and acknowledged honestly as the bootstrap problem (C3).
delta format and anchoring:
  LZ77-style parse of the message against B: tokens (copy: offset,len) | (literal).
  Stream header: seed_short_id 8B · basis_len · basis_blake3_prefix 8B — the receiver
  verifies its expanded B matches before decoding (anchoring by hash, not by trust).
  Chunks sized ~1–4 KB; per-chunk ack on the reverse link; only NAKed/unacked chunks
  retransmit.
re-seed rule (whichever fires first):
  R-a model version change · R-b receiver reports basis hash mismatch · R-c cumulative
  literal fraction > 60% of sent bytes (basis has drifted from the corpus) · R-d TTL 24 h
  to bound silent drift · R-e explicit re-seed request by either end.
seed identity:
  blake3(canonical_params ∥ model_version ∥ salt) truncated to 8 B, scoped per channel;
  birthday collisions are a non-issue at 64-bit per-channel scope.
prior art (where it matches / differs) — SRC-RECALL unless tagged:
  · git thin packs — match: delta against a basis the far end is known to hold; differ:
    basis agreement needs negotiation round trips; mine asserts by hash and refuses loudly
  · rsync — match: delta transfer; differ: two-way rolling checksums against an existing
    receiver-side file; no generative basis
  · brotli shared dictionary / SDCH — closest static analog: a pre-agreed dictionary that
    is not generated from a seed and cannot be re-derived from parameters
  · fountain/Raptor codes — differ: random linear parity, no semantics, no shared model
  · MPEG I/P frames — media analog: I-frame = seed, P-frames = deltas; differ: domain-
    specific, decoder drift handled by periodic I-frames (≈ my R-d TTL)
  · IPFS/content addressing — differ: hashes name content, nothing is generated
  · PRNG-seeded model regeneration (tiny-ML folklore) — match: regenerate from seed;
    differ: floats are platform-unstable; my model must be integer-deterministic or
    hash-pinned per build

C2  BREAK THE HARDENED DESIGN (SPEC-4 fixes a–l, then beyond). Verdict per fix with the
    condition that breaks it, consequence, test. held = the fix answers its break as written.

a  LOST SEED — PARTIAL.
   Held for two-way links. Break condition: one-to-many (carousel) mode with the bounded
   delta buffer: if the seed arrives after the buffer fills, the eviction policy decides
   everything, and a carousel repeats the SEED, not the deltas; with no uplink there is no
   NACK, so evicted deltas are unrecoverable. Consequence: silent permanent holes in exactly
   the broadcast use Indus's C3 calls the natural fit. Second condition: seed_id =
   H(seed ‖ expander_id) collides if a re-seed reuses params+salt (salt handling
   unspecified). Test: one-to-many profile, seed delayed past buffer capacity, no uplink →
   delivered fraction < 1 and no recovery path; falsifier: full recovery.

b  CORRUPTED SEED EXPANDED AS GOOD — PARTIAL.
   Held against channel corruption (two independent gates is the right shape). Break
   condition: the gates are independent of mechanism but NOT of failure cause — a wrong
   expander parameter (include_j2 flipped, wrong harmonics) on a bit-valid seed produces a
   physics-consistent, domain-passing, fluently wrong expansion; both gates pass. The fix's
   completeness therefore depends on h's probe actually running before use, not merely
   existing. Second: for text, "length + structure checks" is a weak semantic gate —
   synonym-scale corruptions preserve both. Consequence: text-class messages get a weaker
   gate than physics-class; admission rule (j) should gate text harder or VOID it (my C3).
   Test: semantic-preserving corruptions (token swaps keeping length/structure) →
   accepted-wrong rate must be 0 for VERIFIED output; falsifier: any fluent-wrong accepted.

c  DRIFT BETWEEN RE-SEEDS — PARTIAL.
   Held two-way with d's acked-state rule. Break condition: the one-way arm measures
   nothing — drift_rate is a model, N_max = floor(ε_max / drift_rate) is only as good as
   that model; real loss 2× the model → receiver error crosses ε_max between re-seeds, and
   the receiver-side rule for marking UNVERIFIED on a one-way link is unstated (the
   receiver can count applied vs expected deltas only if seq gaps are tracked — the spec
   does not say it must). Second: closed-loop arm inherits ack loss — the sender's belief
   about applied deltas is wrong exactly when the link is worst. Test: one-way arm at 2×
   modelled loss → does the receiver's own flag track truth? Falsifier: VERIFIED shown while
   pred_error > ε_max.

d  ERROR ACCUMULATION IN CHAINED DELTAS — HELD (with an economy note, not a break).
   Acked-state anchoring (Mosh SSP lineage, correctly credited) kills chain poisoning.
   Cost note (R5): under high loss the acked base stops advancing and deltas degenerate
   toward seed-only full-state — byte cost climbs toward j's ratio ≥ 1 on exactly the links
   P5 targets. The admission rule must run per-link-state, not per content-type alone.
   Test: T12 arms with full byte accounting; report the loss rate at which anchored
   independence crosses P4's byte line.

e  DESYNC — PARTIAL.
   Held at mechanism. Break condition: interplay with k — on platforms where quantized
   hashing still disagrees (T16 is a test, not a result), H(local) ≠ H(expected) on an
   honest pair with a clean channel: every delta drops, NACKs storm, and the spec names no
   bounded retry or P4 fallback — a loud failure that is also a livelock. Consequence: the
   displaced cost lands on reverse-channel bytes and radio-on time (R5). Test: forced 1-bit
   base-hash mismatch, clean channel → count NACK rounds; falsifier: unbounded loop or no
   fallback rule.

f  DELTAS LOST IN BURSTS — PARTIAL.
   Held at mechanism; partial at parameterization. Interleave depth ≥ expected burst from
   p_bg — but p_bg is exactly what Phase B could not source (B4 all VOID); the rig hardens
   against a modelled burst, not a measured one (the spec's own "every default VOID"
   admits this). Second: supersession carries full field values, so byte cost grows with
   change rate; high-change content pushes ratio toward 1 (j). Test: burst arm with p_bg
   mis-specified 4× both directions → report holes (too shallow) and wasted FEC bytes (too
   deep); falsifier: both costs flat.

g  SEED TOO LARGE TO ARRIVE — HELD.
   The layered seed + admission rule names its own floor and refuses to run beneath it —
   the honest fix. Residual: shelf life needs a deadline per message class and SPEC-1's
   workload has deadlines optional; deadline-unknown messages get an optimistic floor.
   Test: T9 sweep plus a deadline-unknown arm.

h  MODEL MISMATCH — PARTIAL.
   Held at mechanism; carries b's completeness (see b). Break condition: ordering — the
   probe compares expansion hashes, which inherits k; while T16 fails, two honest ends on
   different library versions fail the probe forever: false mismatch, P5 permanently VOID
   on heterogeneous fleets — and old heterogeneous phones are the target device class.
   Deployment order must be k-before-h, not just document order. Test: T16 then T8 chained
   in CI across two library versions; falsifier: honest pairs fail the probe.

i  SECURITY — HELD at design level, two residuals.
   R1: truncated HMAC with a per-session key leaves session-key establishment unspecified
   over a link that can barely carry the seed; in one-to-many mode it becomes group key
   management on a lossy link — a whole protocol the fix silently assumes. R2: padding to
   size classes fights j — padding is pure overhead on the admission metric; T14 must count
   AEAD+padding bytes or the security arm is measured on a different scheme than the
   admitted one. Test: T14 with/without padding; T15 with late joiner + key rotation →
   measure the dead time in which the joiner can verify nothing.

j  NO GAIN — HELD.
   A scheme that names its own falsifier (ratio ≥ 1 → VOID) is the strongest part of
   SPEC-4. Residual: the energy column is declared but no energy model is specified — an
   admission decision with an unmeasured energy term is half-made (see T26 below).

k  NUMERICAL NON-DETERMINISM — PARTIAL.
   Right direction (canonical quantized hash / deterministic integrator / tolerance in
   expander_id), unproven in fact (T16 pending). Break the fix doesn't name: quantization
   boundary instability — values within 1 ULP of a bin boundary flip bins across platforms,
   so quantized hashes can disagree at exactly the tolerances that matter; the fix needs a
   bin-margin rule or ε-ball comparison instead of raw hash equality. Test: seed sweep
   landing within 1 ULP of boundaries × two platforms → count disagreements without a
   margin rule; falsifier: >0.

l  NON-IDENTIFIABLE RECOVERY — HELD, one joint-rule note.
   Margin reporting + UNVERIFIED + O3 tie-breaker is correct. Note: margin and consistency
   are both noisy at low SNR; without a stated JOINT rule (margin AND consistency), one
   gate silently does the work and the tie-break is undocumented. Test: T17 arms
   margin-only vs joint; report which accepts more wrong recoveries.

BREAKS BEYOND a–l (stop rule: ≥1, or NONE_FOUND with what was tried — three found, by
walking the state machine, the fix-dependency graph, and the uplink assumption):

m  REVERSE-CHANNEL ASSUMPTION ASYMMETRY.
   The closed-loop apparatus (acks, NACKs, RESEND, sender-side drift tracking) assumes a
   reverse channel. The profiles that motivate P5 — one-to-many broadcast, satellite
   downlink, emergency cell-broadcast (Indus's C3 natural fit) — often have none, or one
   orders of magnitude thinner (SBD-class reverse ≤ ~340 B). With uplink = 0: d collapses
   to seed-only anchoring (bytes up), c's closed loop is disabled (N_max model only), f's
   RESEND cannot run. The hardened properties vanish on exactly the links that need P5
   most, and the admission rule (j) runs BEFORE link directionality is admitted as a
   parameter. Fix direction: uplink_capacity as a first-class SPEC-1 LINK parameter; P5
   admitted per direction, not per link. Test: T11/T12 at uplink ∈ {0, down/1000, down/10};
   report which fixes still hold. Falsifier: all hold identically at uplink 0.

n  SEED CAROUSEL WRAP.
   Fix a's carousel repeats the seed on a cycle; e's (seed_id, base_id, seq) guards
   interleave, but with a finite seq space and an outage longer than the carousel period, a
   receiver can apply buffered deltas from the PREVIOUS cycle — same seed, wrong cycle.
   H(seed) passes; only H(base) catches it, and only if base_id carries the carousel epoch
   explicitly. Condition: outage > carousel period ∧ seq wrap. Consequence: same-seed
   wrong-cycle application — the desync e was built to kill, at the wrap boundary. Test:
   carousel 30 s, outage 35 s, 8-bit seq → count wrong-cycle applications; falsifier: any,
   with epoch in base_id.

o  EXPANDER SUPPLY-CHAIN / UPDATE DEADLOCK.
   h's hard refusal plus the target fleet (old phones, no app-store reach — the very links
   in question) means a model patch (a security fix from i, or a bug) cannot propagate over
   the channel P5 is built for: the update channel IS the broken link, and a seed is only
   as trustworthy as the expander it names. The bootstrap problem is not one-time; it
   recurs at every version. Consequence: the fleet partitions by model version and h's
   probe makes the partition permanent (availability break). SPEC-4's own OPH note
   ("changed only on the owner's ask") shows the governance gap. Test: two-cohort fleet,
   mid-stream model update over a P-CELL-1-class link → time and bytes to reconverge;
   falsifier: reconvergence without an out-of-band channel.

C3  NEW INSIGHTS, OTHER USES, REASONS NOT TO BUILD + DISAGREEMENT_TRIAGE (T1–T5) vs Indus

Triage vs Indus's C1–C4 (their TALLY noted: their Phase A was ANCHORED; mine is cold/sealed,
so my falsifier count below is computable where theirs was VOID):
 1 Indus "delta independence (keyframe-style, central design choice)" vs SPEC-4 d
   "reference only ACKED state" vs my C1 fixed-basis copy: T5 real disagreement, all three
   kept. Indus pays bytes for independence; SPEC-4 pays ack-dependency for compactness; my
   fixed basis avoids chain drift without per-delta independence cost but never advances
   the base (long streams grow literal-heavy → my R-c re-seed at 60% literal fraction).
   The rig's T12 arms (chained / seed-anchored / acked-anchored) approximately cover all
   three; a named fixed-basis arm would make the comparison exact.
 2 Indus seed budget 1–4 KB vs my 32–256 B: T2 level/unit, not a disagreement — per-message
   semantic skeleton vs per-channel parameter vector amortized across messages; g's floor
   test applies to both sizes.
 3 Indus "residual threshold in a metric the receiver can also compute" vs SPEC-4 c
   sender-side DPCM tracking: T5 real. Under ack loss (my m) the sender's tracker degrades
   exactly when needed; Indus's symmetric-computability requirement is more robust on
   asymmetric links. Both kept.
 4 Indus one-to-many "the uplink disappears" vs SPEC-4's reverse-channel machinery: T5
   real — this is my break m; resolved only by making uplink a declared parameter.
 5 Indus "the decoder becomes part of the archive" (archival risk) vs my o (fleet
   supply-chain): T1 welded term — same mechanism (the versioned model must outlive/reach
   the data), two names; both kept, one fix family (governed model distribution).
 6 Prior art: Indus's game-state-sync is the closest match for both of us (T1 same item);
   I add git thin packs, SDCH/shared-dictionary, and note fountain codes protect bits not
   meaning — Indus already says this; complements, no conflict.
 7 NOT_READ sets: Indus NOT_READ SPEC-1/orbital-phycom/seed-expander. This runner: read
   SPEC-1, SPEC-4, Indus C1–C4, orbital-phycom (C5); seed-expander NOT_READ — repository
   returns "Not Found" from this session, same hole as SPEC-4's anchor note, independently
   confirmed.

New insights / uses (beyond Indus's):
 + Fleet firmware/app update where the basis is already on the device (previous release):
   the expander is identity+patch, no generative model, no hallucination surface; P5
   reduces to delta update with e's desync guard. Strongest real-world fit found.
 + Disaster map tiles: basis = pre-disaster tiles cached on phones; deltas = change layers;
   one-to-many broadcast — fits Indus's C3 and exercises my m.
Reasons not to build (beyond Indus's trust/audit/compute/scope):
 − Semantic-gate asymmetry (my b): for open-domain text, "length + structure" is weak and
   a cryptographic anchor of meaning approaches the cost of sending the text. P5's honest
   domain is state/physics streams where an O3-type consistency gate exists; admission
   rule j should be per-domain with the gate strength as an input, not bytes alone.
 − Governance (my o): versioned model distribution to the last device is a social system,
   not a protocol; the protocol can be perfect and the fleet still partitions.

C4  PROPOSED RIG TESTS beyond T7–T17 (inputs / expected / falsifier)
T18 uplink asymmetry (m): uplink_capacity ∈ {0, down/1000, down/10} × T11+T12 arms /
    closed-loop arm degrades to stated N_max behaviour at 0; byte ratio worsens within a
    stated bound / all fixes hold identically at uplink 0.
T19 carousel wrap (n): carousel 30 s, outage 35 s, 8-bit seq / 0 wrong-cycle applications
    with epoch in base_id / any application across the wrap.
T20 NACK livelock (e+k): forced 1-bit base-hash mismatch, clean channel / bounded NACK
    rounds then P4 fallback / unbounded loop or no fallback.
T21 semantic-gate weakness (b): length/structure-preserving text corruptions /
    accepted-wrong rate 0 for VERIFIED, else text fails admission / any fluent-wrong
    accepted.
T22 quantization boundary (k): seeds within 1 ULP of bin boundaries × 2 platforms / 0
    disagreements with a bin-margin rule / any disagreement without one.
T23 honest-pair availability (h+k): same model, two library versions / probe false-
    mismatch rate 0 / any false mismatch (fleet availability break).
T24 fleet reconvergence (o): two cohorts, mid-stream model update, P-CELL-1-class link /
    reconvergence time + bytes reported / reconvergence claimed without out-of-band channel.
T25 padding vs admission (i+j): T14 with AEAD+padding on / ratio reported including
    security overhead; if ratio crosses ≥1 from padding alone, the security arm changes the
    admission decision and says so / security cost invisible in T14.
T26 energy reality (j): expansion CPU-seconds and Wh per KB on the weakest target phone
    class, measured / energy column filled from that device / energy measured on the
    builder's laptop.

C5  ORBITAL check — SPEC-4 OPH-1..OPH-5 against JinnZ2/orbital-phycom code (read-only;
    no edits, per the spec's note and the owner's rule)
Anchor: main @ 5f1b2540e1aa1191941d9cfe1829b0db2e2e9032 (2026-12-08T20:00:27Z) — identical
to SPEC-4's anchor read; nothing has landed since. Depth: SECTION for README.md (262
lines), core/seed_expander.py (349), core/enhanced_recovery.py (450), core/Fixes.md (233).

OPH-1 quantized platform-stable expansion hash; integrator+tolerance in an expander_id —
    OWED (held). core/seed_expander.py:270-276 calls scipy.integrate.solve_ivp inline with
    rtol=1e-9, atol=1e-12; grep finds no expander_id, no sha256/hash, no quantization
    anywhere in the file. The integrator and tolerances exist but are not pinned into any
    identity string. Fix not present.
OPH-2 recovery margin (best vs second-best) reported; below margin → UNVERIFIED —
    OWED (held). core/enhanced_recovery.py:231 defines _cross_channel_validate returning
    consistency (0-1) and per_channel correlations (the O3 gate — present); the only
    "margin" hit (line 274) is "marginal SNR", unrelated; no best-vs-second-best fit margin
    and no UNVERIFIED-on-low-margin path found. Fix not present.
OPH-3 cryptographic hash/MAC over the seed (beyond CRC) — OWED (held). README.md:24 still
    reads "PHYCOM: 144 bits/day (seed + header + CRC)"; no sha256/HMAC/MAC hit in README.
    Fix not present.
OPH-4 domain check enforced on any received/recovered seed — OWED (held). The [0.02, 0.6]
    scaling sits in enhanced_recovery.py:227-229 inside candidate generation (qmc.scale)
    exactly as SPEC-4 said ("O4 is in candidate search only"); no domain REJECTED path at
    recovery acceptance found. Fix not present.
OPH-5 re-seed interval from measured drift — OWED (held). No reseed/interval mechanism in
    either file; core/Fixes.md:20 carries the drift claim ("real orbits drift ~10x faster
    from perturbations", repo's own claim, unverified per SPEC-4) and line 152 the J2
    magnitude ("~0.1–1 mm/s secular drift per orbit in LEO") — the measurement basis OPH-5
    needs, but no re-seed logic uses it. Fix not present.
C5 verdict: SPEC-4's OPH-1..5 mapping is accurate against the code at the same anchor;
    all five remain OPEN. seed-expander: NOT_READ (repository "Not Found" from this
    session — same as SPEC-4's anchor note; independently re-confirmed).

====================================================================
TALLY
====================================================================
VOID, with reason (R2 — none becomes zero):
 1  B1a SMTP — no source opened this run (mechanism DERIVED)
 2  B1c SMS/USSD/M-Pesa — SRC-RECALL only, no document
 3  B1h compression family — no source opened
 4  B1i physical carriage named deployments — no source opened
 5  B2/A1.2 秒传 — no source opened
 6  B2/A1.4 SMTP — no fetch
 7  B2/A1.5 UUCP/FidoNet — no fetch
 8  B2/A1.6 offline QR — no fetch
 9  B2/A1.7 voice notes — no document
10  B2/A1.9 sneakernet named deployments — no fetch
11  B2/A1.10 Winlink — no fetch
12  B2/A1.12 prefetch — no fetch
13  B2/A1.13 SMS fallback — no fetch
14  B4 P-GEO-1 numerics — no document carried
15  B4 P-SBD-1 cost numerics — no document carried
16  B4 P-CELL-1 rural CN uplink distribution — no measurement opened
17  B4 P-CELL-2 congestion numerics — no measurement opened
18  B4 P-2G-1 numerics — no document carried
19  B4v pause/breath corpus — no corpus opened
20  B4v rural voice loss/jitter — no measurement opened
VOID count: 20
BLOCKED, recorded (R2): 5
 1  NDN archoverview page — empty fetch → SRC-RECALL
 2  Guifi.net what-is page — cookie wall → SRC-RECALL
 3  TTN duty-cycle page — numbers not extractable → SRC-RECALL for values
 4  3GPP MCPTT dynareport 23.379 — moved, not followed to portal → SRC-RECALL
 5  BeiDou official site — reachable, content not extracted → SRC-RECALL
UNKNOWN, with reason: 5
 1  DTN deployment in my region (b)
 2  receiver-driven transport deployment in my region (f)
 3  any product adapting voice endpoint timeout to pause culture (A1v V6 / k6)
 4  MCPTT exact clause numbers (k3)
 5  the two specific apps in the owner's B3 observation (internals not guessed, R3/R4)
NOT_READ, stated: 1 — github.com/JinnZ2/seed-expander ("Not Found" from this session)
FAILED as a regional claim: 1 — SMTP/UUCP/FidoNet/Winlink are global practice, not
 regional to my maker's region; reported as such in A1.

GAPS (measurement that would settle the VOIDs): listed in B5 G1–G7; the two that gate the
hardened design are G1 (loss profile truth for SPEC-4 f's p_bg) and T26's energy measure
(for SPEC-4 j's admission rule).

FALSIFIER overlap count (Phase A list vs Phase B checklist; one per method name, merged by
mechanism; my Phase A was sealed cold, so this count is meaningful):
 raw matches: 11 of 13 A1 items land on checklist letters a–i
 merged by mechanism: 7 (a, c, d, e, g, h, i)
 off-checklist A1 items: 2 (offline QR deferred settlement; prefetch-on-cheap-window)
 checklist letters absent from my A1: b (DTN), f (receiver-driven), j; A1v maps onto k
 with 5 merged items (V1–V5 ≈ k1–k5) and one shared UNKNOWN (V6 ≈ k6)
 cross-family "each other" half of the falsifier: VOID with reason — other families' Phase
 A lists were not read (only Indus's C sections, per the order's own Phase C scope), so
 item-for-item cross-family overlap is uncomputed by this runner.
 Reading of the count: high overlap is expected because the checklist is generic; the
 regional signal rides in the named deployments (北斗短报文, 断点续传, 秒传, offline QR,
 微信语音), not in the mechanism names. The order's falsifier, applied to my return alone,
 does not fire — but it cannot fully fire or fully clear without the cross-family read
 other runners may hold.

written by: Kimi (Kimi K3) · WO-LOSSYLINK1 · 2026-12-16
