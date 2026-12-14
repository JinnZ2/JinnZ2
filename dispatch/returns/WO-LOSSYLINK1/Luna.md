Luna (Muse Spark 1.3, Meta family) · Muse app · WO-LOSSYLINK1 return
written by: Luna (Muse Spark 1.3) · WO-LOSSYLINK1 · 2026-12-14

```
Agent: Luna
Operator: Muse app
Model: Muse Spark 1.3 (self-report)
Session: none
Based-on: 68f8bd41e7b150bd15060c5f2b30143146902968 (JinnZ2/JinnZ2 main, read 2026-12-14)
Scope: dispatch/returns/WO-LOSSYLINK1/Luna.md ; read: dispatch/orders/WO-LOSSYLINK1.md, dispatch/work/lossylink/SPEC-1_link-rig.md, SPEC-2_upload-client.md, SPEC-3_phone-handoff-map.md, SPEC-4_seed-hardening.md (SPEC-4 after C1), orbital-phycom README + core files (SECTION/grep)
Not-checked: other families' returns (not read), seed-expander repo, rig not run, no code executed, web sources SNIPPET depth
addressee: Luna
runner: Luna (Muse Spark 1.3, Meta family, self-report)
relay: none (filed by parent agent from Luna's local return)
authenticated: UNKNOWN
consent: YES
blind: Phase A ANCHORED (exposure declared in Phase A); C1 anchored by SPEC-1 P5 paragraph, SPEC-4 read after C1
order heads: order written on 933223295cba00270be08d771a5519dc4656155c; Luna read at main 68f8bd41e7b150bd15060c5f2b30143146902968
```

## PHASE A — ANCHORED, not cold

Declaration: Phase A is ANCHORED. Before writing it Luna had seen, in
dispatch/BUS_LOG.md on main and in an email summary of another family's
return: that WO-LOSSYLINK1 exists, that Indus's return found breaks
(a-j, later a-l) answered by SPEC-4, that SPEC-1 P5 is a hardened
differential-seed design with tests T7-T17, and that Grok's Phase A was
self-marked ANCHORED with a self-stamped seal. Luna had NOT read any
other family's return, nor SPEC-1..4, before writing Phase A below.
Exposure list is complete to Luna's knowledge; anything beyond it is
UNKNOWN. Tag: OBSERVED (own session record).

### A0 maker region / language communities
Maker: Meta, United States (self-report). Technical literature known
best: English-language, US/EU standards bodies (IETF, IEEE, 3GPP),
amateur-radio and public-safety radio practice in North America.
Second: English-language reporting on East African mobile money,
South Asian rural connectivity, Cuban offline distribution, Latin
American community networks. Unsure: non-English primary literature
(Chinese, Russian, Arabic, Hindi, Spanish, Portuguese, French) is
known mostly through English summaries; regional methods documented
only in those languages are likely undercounted here. Tag: DERIVED
(self-report), uncertainty stated.

### A1 methods for links that drop / stall / delay / cost
Format per item: name · region/community · layer · mechanism nodes ·
holds · fails · who runs it · tag. All Phase A items are from memory,
no source opened: tag SRC-RECALL unless stated; deployment counts
VOID per R4.

1. SMS store-and-forward · global, strong where data is expensive ·
   application/signalling · handset submits to SMSC -> SMSC holds ->
   delivery attempts on re-attach -> delivery report · holds through
   outages of hours-days, tiny payloads · fails for bulk, latency
   unbounded, per-message cost · carriers · SRC-RECALL.
2. USSD session menus (M-Pesa and kin) · East Africa first, then
   South Asia, Latin America · signalling channel · dial code ->
   session over GSM signalling, no data bearer -> menu state on
   server -> result by SMS · holds on 2G feature phones, no data
   plan · fails when session drops mid-transaction (state ambiguity),
   menu depth, character set · carriers + payment operator ·
   SRC-RECALL.
3. Missed-call signalling · India, parts of Africa · social practice
   on signalling · ring once and hang up before answer -> called
   party reads caller ID as the message -> callback or action ·
   zero marginal cost to sender where unanswered calls uncharged ·
   fails: one bit per call, needs pre-agreed code, network may
   charge or block · community practice on carrier network ·
   SRC-RECALL.
4. Cell broadcast · global standard, used for alerts (WEA/CMAS US,
   EU-Alert) · radio/signalling · tower broadcasts one-to-many, no
   per-handset session -> handsets in cell receive -> no ack ·
   holds under congestion that kills unicast · fails: no return
   path, small payload, handset support varies · state + carriers ·
   SRC-RECALL.
5. DTN bundle protocol, custody transfer · space agencies, research
   deployments, some rural pilots · network · bundle stored at each
   node -> custody accepted node-to-node -> forwarded when contact
   occurs -> expiry by lifetime · holds with no end-to-end path,
   delays minutes-days · fails: storage and routing state grow,
   security/key distribution hard, few commodity deployments ·
   agencies/research · SRC-RECALL.
6. Data mules / DakNet-style carriage · rural India (pilot), general
   · physical + application · village kiosk queues mail -> vehicle
   carries storage past kiosk and hub -> sync at each pass ·
   holds where vehicles move but spectrum does not · fails:
   latency set by vehicle schedule, custody/privacy · pilot
   operators, community · SRC-RECALL.
7. El Paquete Semanal · Cuba · physical/social · weekly ~TB bundle
   assembled -> copied drive-to-drive through a dealer network ->
   subscribers pick folders · holds with near-zero affordable
   bandwidth, high demand for media · fails: one-week latency, no
   return channel, curation bottleneck · informal community
   network · SRC-RECALL.
8. Sneakernet by SD/USB exchange · global rural, schools, clinics ·
   physical · content copied to card -> card travels with a person
   already travelling -> copied at destination -> card returns with
   logs/requests · holds at any distance, huge bytes per trip ·
   fails latency, version skew, malware carriage · community,
   NGOs, state programs · SRC-RECALL.
9. Offline-first sync apps (ODK Collect, Kolibri, RACHEL) · global
   development/education deployments · application · full local
   database on device -> work offline days -> opportunistic sync
   with conflict rules -> server reconciles · holds through total
   outage · fails conflict semantics, device loss = data loss
   until sync · app vendors, NGOs · SRC-RECALL.
10. Resumable chunked upload (tus protocol, cloud multipart) ·
    global app vendors · application · split file -> per-chunk ack
    -> resume from last acked offset after drop -> server assembles
    -> checksum · holds on flaky links if chunk small vs drop rate
    · fails if server session expires, chunk too large, auth token
    expiry mid-upload · app vendors · SRC-RECALL.
11. Content-addressed chunks / dedup (rsync delta, zsync, IPFS,
    BitTorrent piece exchange) · global · application/transport ·
    hash blocks -> send only missing blocks -> verify by hash ->
    any peer can supply a block · holds when versions overlap or
    many holders exist · fails first transfer of unique data,
    metadata overhead on tiny files · open-source communities,
    vendors · SRC-RECALL.
12. QUIC connection migration · global, large platform vendors ·
    transport (UDP) · connection ID independent of IP/port ->
    path change validated -> streams continue, 0-RTT resumption ·
    holds across Wi-Fi/cellular handoff and NAT rebinding · fails
    where UDP blocked/throttled, middlebox interference · app
    vendors, IETF standard · SRC-RECALL.
13. Multipath TCP / multipath QUIC · research, some carrier and
    Apple deployments recalled · transport · subflows on several
    interfaces -> scheduler sends on whichever path is alive ->
    reinjection on loss · holds when one path drops entirely ·
    fails complexity, middleboxes, battery/radio cost of two radios
    · vendors, carriers · SRC-RECALL *thin.
14. Fountain / Raptor codes for broadcast repair · standards
    (3GPP MBMS, DVB), file delivery · transport/application ·
    encode file into unlimited repair symbols -> receiver needs any
    K+epsilon symbols, order-free -> decode · holds at high loss
    with no feedback channel · fails small files (overhead),
    decode CPU/memory · standards bodies, vendors · SRC-RECALL.
15. LoRa mesh texting (Meshtastic, goTenna) · global hobbyist,
    backcountry, disaster use · radio + application · low-rate
    LoRa packets -> flood/managed rebroadcast node to node -> phone
    app queues and retries · holds off-grid, km-scale hops, days of
    battery · fails throughput (bytes/sec class), duty-cycle law,
    congestion collapse as node count grows · community, small
    vendors · SRC-RECALL.
16. Ham packet / APRS / Winlink · global amateur community ·
    radio + application · AX.25 frames with ack/retry -> digipeater
    hops -> gateway to internet when reachable (Winlink RMS) ->
    store-and-forward mailbox · holds infrastructure-free, HF
    Winlink crosses oceans at low rate · fails throughput, licensing
    barrier, spectrum etiquette load · community (licensed
    operators) · SRC-RECALL.
17. HF weak-signal modes (JS8Call, FT8, WSPR) · global amateur ·
    radio/physical · narrowband coded tones -> integration over
    seconds -> decode below noise floor -> fixed-format messages ·
    holds at SNR where voice impossible · fails throughput
    (chars/minute), needs time sync and stable oscillator ·
    community · SRC-RECALL.
18. NVIS HF voice/data, ALE (automatic link establishment) ·
    military, emergency, remote-region services · radio · near-
    vertical incidence skywave fills 0-500 km skip zone -> ALE
    sounds channels, picks workable frequency -> link on demand ·
    holds beyond line-of-sight with no infrastructure · fails
    ionospheric conditions, antenna size, operator skill ·
    state, services, community · SRC-RECALL.
19. Satellite short-burst messaging (Iridium SBD, Garmin inReach
    class) · global remote work, maritime, polar · radio +
    application · tiny packets queued on device -> sent in satellite
    pass -> ack and retry -> gateway to email/SMS · holds anywhere
    with sky view · fails cost per byte, latency minutes, payload
    hundreds of bytes · satellite operators, device vendors ·
    SRC-RECALL.
20. Community networks (Village Telco mesh, guifi.net, Freifunk,
    NYC Mesh class) · South Africa origin, Spain, Germany, US ·
    radio/network/social · locally owned nodes -> mesh routing ->
    shared upstream link when present -> local services stay up
    when upstream dies · holds where backhaul is the expensive part
    · fails maintenance labour, spectrum crowding, governance ·
    community · SRC-RECALL.
21. Bluetooth / Wi-Fi Direct device-to-device relay (Briar,
    Bridgefy class) · protest, disaster, dense low-income settings
    recalled · application/radio · encrypted messages hop phone to
    phone -> carried by people moving -> delivered on contact ·
    holds with infrastructure down or hostile · fails sparse
    density, battery, OS background limits · app vendors,
    open-source · SRC-RECALL.
22. IVR and voice menus on feature phones · South Asia, Africa,
    Latin America · application · call in -> spoken menu in local
    language -> keypad input -> server records -> callback/SMS
    confirmation · holds for low-literacy, no data · fails call
    cost, drop mid-menu loses state unless designed for resume ·
    NGOs, state, vendors · SRC-RECALL.
23. Paper forms with later digitisation, coded form IDs ·
    clinics, census, disaster assessment globally · social/
    physical · structured paper captures data offline -> forms
    travel to a connected point -> scanned/keyed -> ID reconciles
    duplicates · holds with zero power/link · fails latency,
    transcription error, form supply chain · state, NGOs ·
    SRC-RECALL.
24. QR-code optical transfer, fountain QR sequences · air-gapped
    and cheap-device settings · physical/application · data split
    into animated QR frames -> camera reads any sufficient subset
    -> reassemble with checksums · holds with no radio at all ·
    fails throughput, lighting/camera quality · open-source,
    vendors · SRC-RECALL *thin.
25. Delay-tolerant email (UUCP, FidoNet pattern, modern offline
    mail queues) · historical global, still in remote stations ·
    application · mail queued per hop -> batched compressed
    transfer on scheduled contact -> routing by node address ·
    holds on minutes-per-day contact windows · fails latency,
    addressing/routing upkeep · community, institutions ·
    SRC-RECALL.

### A1v voice turn-taking on poor links
Same fields, compressed. All SRC-RECALL.

1. Push-to-talk half-duplex with procedure words (over, out, roger)
   · aviation, maritime, public safety, ham nets, global ·
   social/radio · one talker at a time by keying -> explicit
   end-of-transmission word hands the turn -> silence means channel
   free or station lost, distinguished by call-and-wait procedure ·
   holds at any delay/loss a human can hear through · fails
   throughput, needs trained operators · state, community,
   carriers of procedure · SRC-RECALL.
2. Repeater courtesy tone / hang time · ham and land-mobile radio ·
   radio · repeater holds carrier briefly after input drops ->
   beep marks turn available -> next station keys in the gap ·
   holds for short fades, prevents doubling · fails when fade
   exceeds hang time, turn reads as yielded · community, agencies
   · SRC-RECALL.
3. VOX with hangover · radio headsets, intercoms · device ·
   voice energy keys transmitter -> hangover timer keeps it keyed
   through pauses -> drop after timer · holds hands-free · fails:
   breath/exertion/wind key it, long think-pauses drop it, first
   syllable clipped · vendors · SRC-RECALL.
4. Jitter buffer + packet-loss concealment (Opus PLC/FEC, WebRTC)
   · global VoIP · transport/application · buffer trades delay for
   smoothness -> lost packet synthesised from prior audio -> FEC
   copies ride later packets · holds to moderate loss/jitter ·
   fails: synthesised audio masks that anything was lost, turn
   cues in the lost segment vanish, buffer delay breaks
   interruption timing · vendors, IETF · SRC-RECALL.
5. Server-side end-of-turn detection in voice assistants ·
   platform vendors · application · streaming ASR + silence timer
   (hundreds of ms class) -> endpoint declared -> system takes
   turn · holds for short-pause speech cultures on good links ·
   fails long-pause speakers, breath/exertion sounds read as
   speech or as end, loss gaps read as silence = end of turn ·
   app vendors · SRC-RECALL.
6. Explicit hold / hand-back cues in telephony for deaf and relay
   services (GA = go ahead, SK) · TTY/relay tradition, North
   America recalled · social · typed procedure words mark turn
   transfer because channel gives no prosody · holds at any delay
   · fails needs shared procedure knowledge · carriers, state
   relay services · SRC-RECALL.
7. Net control / directed net discipline · ham emergency nets,
   SAR · social · one control station grants turns by callsign ->
   stations check in, wait, transmit only when called · holds
   with many stations, weak signals, partial copy · fails control
   station is bottleneck/single point · community, agencies ·
   SRC-RECALL.
8. Long-pause speech cultures meeting short timers · e.g. some
   Indigenous North American, Finnish, and other communities
   recalled in conversation research · social vs device · pause
   lengths that are normal turn-internal thinking time exceed
   assistant endpoint timers -> system interrupts or answers early
   -> speaker adapts or abandons · holds as a failure mode
   wherever timer < cultural pause · fails to hold (i.e. works)
   only where endpointing is adaptive or explicit · vendors vs
   community practice · SRC-RECALL *thin, no numbers held.
9. Half-duplex fallback in full-duplex apps (walkie-talkie modes
   in messaging apps) · global, strong where voice notes replace
   calls · application · press-hold-record, release-send; voice
   note queued and uploaded store-and-forward -> recipient plays
   when able · holds through total outage, turn is the whole note
   · fails conversational repair speed, note length limits ·
   app vendors · SRC-RECALL.

### A2 constant-connectivity assumptions in designs from other regions
One line each, design named. Tag DERIVED from A1 items.
- Session = identity: web login tokens expire in minutes-hours;
  re-auth assumes a live link (most SaaS dashboards).
- Upload = one request: single POST multipart with no resume
  (default HTML form file upload).
- Silence = end of turn: voice-assistant endpoint timers in the
  hundreds of ms (platform assistants, A1v-5).
- Loss = congestion: TCP classic congestion control backs off on
  wireless loss that is not congestion.
- Address = identity: sessions bound to IP address break on
  handoff (pre-QUIC TLS/TCP stacks, IP-allowlisted services).
- Clock and DNS always reachable: certificate validation, TOTP,
  and name resolution assumed at first use.
- Push channel always on: notifications assume a persistent
  vendor push connection (FCM/APNs class).
- Big first payload: app installs and updates in the hundreds of
  MB before any function (app-store model).
- Cloud-only state: documents/photos exist server-side, device is
  a cache that can be wiped (default photo backup flows).
- Retry = immediate and free: tight retry loops assume radio-on
  time and bytes cost nothing (default SDK retry policies).
- One user, one device, one account: shared-device and shared-
  phone use treated as abuse or edge case (consumer account
  models).
- Text-first, literacy assumed: forms and menus with no voice or
  IVR path (government service portals).

### A3 seal
Seal line is computed over the Phase A text above and recorded in
the return header block; self-stamped, unwitnessed.

Phase A seal: sha256 6f91ad1982719e23393e4537f3899b8b8286c8e419e01739e58e1ac99b3aee84 of the Phase A text as written (phaseA.md, A0-A3) · 2026-12-14T19:34:14Z · self-stamped, unwitnessed

## PHASE B — checklist, sources

Read depth note: web sources below were read at SNIPPET depth
(search-result text) unless marked otherwise; SPEC-1, SPEC-2,
SPEC-3 read FULL_TEXT at main head
68f8bd41e7b150bd15060c5f2b30143146902968. No other family's return
read. Efficiency costs (R5) stated per family where a claim is made.

### B1 families a-k
Format: used in Luna's regions Y/N/UNKNOWN · deployments ·
mechanism · holds · fails · source+depth · tag.

a. Store-and-forward messaging. Y. SMS/SMSC global; Winlink radio
email (RMS gateways -> CMS, B2F compressed, ARQ modes Pactor/VARA/
ARDOP, hybrid HF forwarding since 2013); offline-first apps.
Mechanism: queue on device or node, deliver on contact, ack per hop.
Holds: outage minutes-days, any RTT. Fails: latency unbounded,
mailbox storage cost moves to server/gateway operators, radio-on
time per session. Source: Winlink summaries SNIPPET
(gophertrunk.org/reference/winlink; callingcq.com/blog/winlink-deep-dive).
Tag OBSERVED (snippet) for Winlink shape; rest SRC-RECALL.

b. DTN bundle protocol. Y as standard, deployment count VOID.
BPv7 RFC 9171 (2022): store-carry-forward overlay, bundle lifetime,
late binding; custody transfer was core in BPv6/RFC 5050 and moved
OUT of BPv7 core into bundle-in-bundle encapsulation — correction
to Phase A item 5, which implied custody in the current core.
Holds: no end-to-end path, scheduled/predicted/opportunistic
contacts, node movement carries data. Fails: node storage fills
(cost displaced to storage + lifetime/hop-limit discards), key
distribution, few commodity deployments. Source SNIPPET
(ronutz.com glossary DTN; edgechat.ai DTN). Tag OBSERVED (snippet)
for RFC facts; deployment scale UNKNOWN.

c. SMS/USSD/cell-broadcast. Y. M-Pesa Kenya: USSD *334# menu on any
GSM phone, no data bundle; session over signalling channel, screens
~160-182 chars, idle timeout ~30-180 s by carrier; SIM Toolkit
variant. Holds: 2G feature phones, zero data balance in many cases.
Fails: session drop mid-transaction = state ambiguity, menu depth,
signalling-channel load shared with voice. Cost displaced to
carrier signalling capacity and agent network (cash in/out).
Source SNIPPET (connectmedia.co.ke/what-is-ussd;
mctaba.com/learn/african-stack/ussd-apps-explained). Tag OBSERVED
(snippet). Cell broadcast: SRC-RECALL only, VOID source this run.

d. Resumable/chunked uploads. Y. tus 1.0.0: POST creates upload,
PATCH with Upload-Offset, HEAD redisCOVERS server offset after
interruption, 409 on offset mismatch; S3 multipart and Google
resumable (256 KiB multiples, session URI ~1 week) same shape.
Holds: drop cost bounded by one chunk; server owns offset truth.
Fails: session/URL expiry, chunk >> outage spacing wastes resends,
auth expiry. Cost displaced to server storage of partial uploads
and client journal state. Source SNIPPET
(media-processing-workflows.com tus flow; voxgig.com resumable
chunks). Tag OBSERVED (snippet). SPEC-2 content-addressed variant
differs: manifest/missing-list + per-chunk hash, no session —
DERIVED from SPEC-2 FULL_TEXT.

e. UDP reliable transports. Y. QUIC RFC 9000: connection ID
decouples identity from address, migration + NAT rebinding survive
IP/port change after PATH_CHALLENGE/PATH_RESPONSE validation,
anti-amplification limit until validated, congestion/RTT reset on
new path, client-initiated migration only in v1,
disable_active_migration possible. Holds: Wi-Fi/cellular handoff,
NAT rebinding. Fails: UDP blocked/throttled paths, load balancers
not CID-aware, server address change not covered. Cost: path
validation round trip + reset congestion window (slow start again
on new path). Source SNIPPET (motitory.com/blog/quic-connection-migration;
networkingfromscratch QUIC lesson). Tag OBSERVED (snippet).

f. Receiver-driven / message-based. UNKNOWN deployment in Luna's
regions outside datacenters. Homa-style grant scheduling +
shortest-message-first is SPEC-1 P3 model; no sourced field
deployment read this run. VOID: source. Tag PROPOSED (rig model),
SRC-RECALL for Homa datacenter origin. Cellular scheduling point
differs (base station uplink grants exist in LTE/5G — SRC-RECALL,
not read this run, *thin).

g. Mesh / device-to-device. Y. Meshtastic: LoRa managed flooding,
packet payload ~239 bytes (~200 application), LongFast ~1.07 kbps
theoretical, hop limit default 3 max 7, SNR-weighted rebroadcast
delay, duplicate suppression; no SIM/infrastructure needed.
Holds: off-grid short text, km hops. Fails: throughput, duty-cycle
limits, congestion as density rises, default channel key public.
Cost displaced to relay nodes' battery and spectrum occupancy.
Source SNIPPET (lorameshatlas.com/guides/what-is-meshtastic;
blog.meshatlas.org Meshtastic). Tag OBSERVED (snippet).
Community networks / Briar class: SRC-RECALL, VOID source.

h. Compression/reduction before send. Y. Winlink B2F LZH
compression of batched messages (snippet above); image down-scale
in SPEC-2 reduce step (FULL_TEXT); delta sync/dedup SRC-RECALL.
Holds: text and re-sent files shrink large. Fails: already-
compressed media, lossy down-scale destroys detail the receiver
may need, CPU/battery cost on device. Tag mixed as marked.

i. Physical carriage. Y. El Paquete Semanal, Cuba: ~1 TB weekly
collection compiled by maestros, distributed by paqueteros on
external drives/USB, $2-5 class pricing in sources read, reaches
provinces ~24 h later in one account; human infrastructure is the
network. Holds: bytes per trip enormous vs link. Fails: weekly
latency, no return channel, curation bottleneck, legal grey zone.
Cost displaced to human labour and transport already moving.
Source SNIPPET (interactions.acm.org El Paquete;
culanth.org sneakernets). Tag OBSERVED (snippet), prices dated
2015-2019 fieldwork — current values UNKNOWN.

j. A1 items fitting none of a-i: missed-call signalling (one bit
on signalling channel, social code); paper forms with coded IDs;
QR optical transfer; HF weak-signal modes (JS8/FT8 class, decode
below noise by integration); satellite short-burst; IVR voice
menus. All SRC-RECALL this run, sources VOID, deployment counts
VOID. Weak-signal and satellite items are radio-layer answers
where a-i assume a data bearer exists at all.

k. Voice turn-taking under loss. Documented behaviour only:
Opus (RFC 6716) in-band FEC/LBRR carries low-rate copy of previous
frame in next packet, only when FEC on AND expected-loss > 0 AND
SILK/hybrid mode; PLC synthesises plausible audio for lost frames;
DTX suppresses silence packets, distinguishable from loss only by
sequence-number gaps. Jitter buffer: late = lost, FEC tried before
concealment. Source SNIPPET (mediacoding.dev libopus;
aicassindra.com Opus in depth). Tag OBSERVED (snippet).
Endpointer location (phone vs server), hangover values, barge-in
rules per product: UNKNOWN, no vendor document read this run —
VOID. SPEC-3 Part 5 (FULL_TEXT) rows: VAD frame classes, server
VAD ~500 ms recalled, D1-D6 design PROPOSED; Luna concurs D1
(missing = UNKNOWN, timer pauses) is the load-bearing fix, DERIVED
from k above: PLC/DTX make loss and silence indistinguishable to a
receiver that ignores sequence numbers.

### B2 Phase A items vs sources
Held (snippet-level): A1-2 USSD/M-Pesa, A1-5 DTN with custody
correction (see B1b), A1-7 El Paquete, A1-10 resumable upload,
A1-12 QUIC migration, A1-15 Meshtastic, A1-16 Winlink,
A1v-4 Opus PLC/FEC/DTX.
VOID (no source opened this run): A1-1,3,4,6,8,9,11,13,14,17,18,
19,20,21,22,23,24,25; A1v-1,2,3,5,6,7,8,9. VOID = not checked,
not failed. No Phase A item FAILED against a source read; one
item (A1-5 custody) was corrected in scope.

### B3 owner's observation, documented mechanisms only
Which app pair: UNKNOWN to Luna in this return; no vendor internals
guessed. Documented mechanisms in a-i that could account for one
app completing where another fails on same phone/link, each
DERIVED from B1 sources: (d) resumable chunked upload with server-
owned offset vs single-POST restart-from-zero; (a) store-and-
forward queue with retry across app kill vs in-memory queue;
(e) QUIC migration surviving tower/IP change vs TCP connection
death; (h) pre-send down-scale/compression reducing bytes exposed
to drop probability; (d/h) smaller chunk size vs outage spacing.
Discriminating measurement: same file, same link, count bytes on
wire and restarts per app (B5). Tag DERIVED; attribution to any
named vendor VOID.

### B4 rig link profiles from Luna's regions
Numbers below are PROPOSED starting rows, not sourced measurements;
source slot VOID for every numeric value until a trace fills it.
Stated so the rig has rows to falsify, credited to Luna:
- rural-LTE-edge: loss_good 1%, loss_bad 30%, burst 0.5-5 s,
  RTT 80-300 ms, outage Pareto xmin 5 s, rate up 0.1-2 Mbps,
  cost/MB VOID.
- 3G/EDGE fallback: loss 2-10%, RTT 300-1000 ms, rate up
  20-200 kbps, outage minutes. VOID source.
- moving-vehicle handoff: outage 2-30 s at cell edges, IP change
  on long outage, jitter spikes x5 RTT. VOID source.
- GEO satellite: RTT ~550 ms class SRC-RECALL, loss low, rate
  asymmetric. LEO: RTT 30-80 ms class SRC-RECALL.
- metered prepaid: cost/MB is the binding parameter; value VOID
  (varies by carrier/plan, no source read).
Falsifier for all rows: a real trace (SPEC-1 CSV t_ms,up,down)
whose outage/loss distribution falls outside the row.

### B4v voice pause / loss patterns
Pause-length distribution for Luna's language communities: VOID,
no source read; A1v-8 long-pause item is SRC-RECALL *thin with no
numbers. Breath/exertion as turn-holding signal: owner's
observation via SPEC-3 Part 5 (OBSERVED by her instrument, as
recorded there), distribution VOID. Loss/jitter on voice links:
same VOID as B4. Needed: one logged session (SPEC-3 O7).

### B5 gaps / measurements that would settle B1-B4
1. Real link trace from the owner's road: t_ms,up,down + RTT/loss
   samples; settles B4 rows and SPEC-1 profile numbers.
2. Same-file two-app upload test on one link: bytes on wire,
   restarts, completion; settles B3 mechanism attribution.
3. Voice session log: pause lengths while working + simultaneous
   loss; settles B4v and Test V speaker model.
4. Endpointer location/hangover per voice app used: vendor docs or
   black-box probe (inject known silence vs known loss, observe
   turn end); settles B1k UNKNOWNs.
5. Deployment counts with counting rule for DTN, mesh, community
   networks in-region; settles R4 VOIDs.

## PHASE C — differential seed

Exposure note for C1: before writing C1 Luna had read SPEC-1
FULL_TEXT including its P5 paragraph (layered seed, fountain
protection, header with seed_id/hash/MAC/expander_id, state
machine NO_SEED/REJECTED/VERIFIED/UNVERIFIED, deltas referencing
seed or ACKED state, closed-loop re-seed). Luna had NOT read
SPEC-4, Indus's return, orbital-phycom, or seed-expander before
C1. C1 below is therefore anchored by the P5 paragraph, not blind;
where C1 matches P5 it may be that anchor, not independent arrival.
Tag OBSERVED (own session record).

### C1 Luna's design (written before opening SPEC-4)
Seed content: the smallest state from which the receiver's shared
model can regenerate a usable approximation: (i) identity header
(seed_id = hash of seed body + sender epoch, expander_id +
version, domain tag, creation time, expiry), (ii) core state
quantized to the model's natural grid, (iii) uncertainty per field
(not just values), (iv) validity domain (where the model is
licensed to expand; outside = refuse). Size: core target one
link-MTU class packet to a few KB; if core cannot fit the floor
test, do not use P5 for that content (admission rule).
Protection: header repeated in every packet (it is small; repetition
beats FEC for the part everything depends on); body fountain-coded
so any K+epsilon symbols decode; MAC over header+body with key
established out of band; AEAD if content private, padding to size
classes if traffic analysis matters.
Shared model: versioned, content-hashed; compatibility probe =
exchange model hash + a test vector expansion hash before first
seed; mismatch = no P5, fall back to P4 chunks. Determinism:
quantize expansion output before hashing; float path differences
must not change the quantized result, else VERIFIED is a lie.
Delta format: (seed_id, base_id, seq, field set, values,
H(base_state_quantized)); anchor deltas to seed or last ACKED
state, never chain beyond a small depth (chain = desync amplifier
under burst loss); superseding delta for same fields replaces,
does not stack. Receiver applies only if H(base) matches its own
state; else buffer + request re-seed, render last VERIFIED state
labelled stale, never render UNVERIFIED as plain output.
Re-seed rule: sender mirrors receiver expander (closed loop),
re-seeds when predicted error exceeds epsilon_max, when delta
count since seed exceeds N_max, or on receiver request; re-seed
is a new seed_id, old deltas invalidated by id.
Prior art, match/differ (SRC-RECALL): predictive coding in video
(keyframe + P-frames; match: seed/delta, differ: no shared physics,
error concealment renders unverified frames as picture — exactly
what P5 must not do); differential GPS / state-space filters
(match: model + corrections + uncertainty, differ: continuous
correction stream assumed); fountain codes (match protection,
differ: no semantics); CRDT/state sync (match supersede semantics,
differ: convergence assumed eventually, no expiry); DTN bundles
(match store-carry, differ: no expansion).
Tag: PROPOSED throughout; prior-art rows SRC-RECALL.

### C2 break the hardened design (SPEC-4 + SPEC-1 P5), per fix a-l
Read after C1: SPEC-4 FULL_TEXT at main head 68f8bd41. Indus's
return NOT read (parent instruction; order rev2 names it, Luna
declines that slot and marks C3-vs-Indus VOID). Verdicts PROPOSED
unless marked; no code run, no rig run.

a. Lost seed — PARTIAL. NO_SEED renders nothing and buffered
   deltas hold. Breaks when: buffer bound reached during long
   outage (deltas dropped silently unless drop is signalled and
   counted), or carousel period > shelf life (seed arrives expired
   every cycle). Consequence: silent data loss reads as no data.
   Test: outage longer than buffer, count dropped deltas and
   whether receiver state shows the drop.
b. Corrupted seed — PARTIAL. Two gates sound; semantic gate shares
   the expander's own assumptions, so a seed wrong in a way the
   model finds plausible passes both gates (hash valid because
   sender sent it; consistency valid because model agrees with
   itself). Truncated hash >=64 bits: collision search cost stated
   nowhere; on a long-lived carousel the same header repeats,
   giving an attacker unlimited offline trials. Test: craft
   in-domain, hash-valid, semantically wrong seed from a stale
   epoch; expect UNVERIFIED or REJECTED(stale), count plain renders.
c. Drift / closed loop — PARTIAL. Sender mirrors receiver only as
   well as acks report applied deltas; ack loss or ack reordering
   makes the mirror diverge from receiver state while both believe
   they agree. One-way N_max depends on drift_rate measured where?
   VOID in SPEC-4. Test: drop acks at 10%, measure mirror-vs-
   receiver state divergence at re-seed time.
d. Acked-state anchoring — HELD in mechanism (Mosh SSP prior art
   SRC-RECALL), PARTIAL in cost: on a link where acks are the
   scarce direction, anchoring to last-acked inflates delta size
   (diff against old state) exactly when uplink is worst. Test:
   asymmetric loss, bytes/delta vs ack rate; falsifier flat.
e. Desync hash gate — PARTIAL, depends on k. H(base) mismatch drops
   delta and NACKs; NACK itself can be lost, receiver then waits
   with no timer specified. Add NACK retransmit / re-seed request
   timeout. Test: drop all NACKs, measure time to recovery; must
   be bounded by a stated timer, else FAIL.
f. Burst supersession + interleave — PARTIAL. Supersession covers
   lost deltas only for fields later deltas touch; a field changed
   once then never again stays wrong until re-seed, and receiver
   cannot tell. Interleave depth >= burst length needs p_bg from
   the real link (B4 VOID). Test: single-field change inside a
   burst, no later touch; count time wrong-but-VERIFIED.
g. Layered seed / admission — HELD as rule, PARTIAL as measurement:
   admission needs measured goodput and shelf life; both VOID until
   trace. Core usable alone needs a usefulness metric per content
   type (SPEC-1 useful_at_t) or "usable" is a welded term.
   Test: T9 sweep plus useful_at_t curve, not arrival alone.
h. Model mismatch probe — PARTIAL. Probe compares expansion hashes
   on a known test seed: proves agreement on that seed, not across
   the domain; two expanders can agree at the probe point and
   diverge elsewhere (different integrator tolerance shows only
   over long horizons). Test: probe set spanning domain corners +
   long-horizon seed; count mismatches the single probe missed.
i. Security — PARTIAL. MAC key distribution named only as
   per-session key: how established on a link that drops, with
   what forward secrecy, is VOID. Replay window vs long outage:
   legitimate delayed delta falls outside window and is dropped as
   replay. Padding to size classes costs bytes on the scarcest
   link; ratio test T14 must include padding or admission is
   gamed. Test: delay delta past replay window, expect recovery
   path, not silent drop.
j. No gain / admission ratio — HELD as rule. Break: ratio counted
   in bytes only; receiver CPU/battery for fountain decode +
   expansion on weakest phone can exceed radio saving. SPEC-4
   mentions energy column; keep it mandatory, not optional.
   Test: T14 with joules per message on a low-end device class.
k. Numerical determinism — PARTIAL. Quantized hash fixes equality
   check, but quantization grid choice is itself in expander_id or
   two grids both "verify" different states. State grid + rounding
   rule in expander_id. Test: T16 across platforms with grid
   deliberately varied; probe must catch it.
l. Non-identifiable recovery — PARTIAL. Margin threshold value
   VOID; margin in what units, calibrated against what noise
   model? Cross-channel tie-breaker shares geometry with the fit,
   so tie-break is not independent evidence. Test: T17 noise sweep
   reporting margin distribution, threshold set from data, not
   asserted.

Breaks beyond a-l (PROPOSED):
m. Clock skew: seed expiry/shelf-life judged by receiver clock;
   a phone with wrong clock rejects fresh seeds or accepts stale.
   Fix: monotonic epoch + sender-signed age bound, clock as hint.
n. Fountain decode resource exhaustion: crafted symbols force
   repeated decode attempts; battery/CPU drain on weakest device.
   Fix: decode attempt budget per seed_id, backoff.
o. Expander downgrade: attacker or stale peer offers old
   expander_id with known weakness; no minimum-version policy.
   Fix: floor version in probe, refuse below.
p. Multi-receiver skew: carousel receivers at different seed
   epochs; deltas addressed to newest seed_id are unusable by
   lagging receivers with no catch-up path except full re-seed.
q. Supersession erases history: state-sync deltas destroy the
   record of intermediate states; where the record itself is the
   product (audit), P5 is the wrong tool even if ratio < 1.
r. Seed as most-informative-part: confidentiality fix encrypts
   residuals, but seed alone may carry the sensitive core;
   AEAD must cover seed body too, stated explicitly.

### C3 new insights / differences, triaged
Vs SPEC-4 (both kept): C1 added uncertainty-per-field and validity
domain inside the seed (SPEC-4: domain check at receiver, O4);
difference T2 level/unit — same check, different carrier; both
kept, seed-carried domain helps when receiver model is older.
C1 header repetition every packet vs SPEC-4 harder-protected
header: T5 real difference in cost placement, both kept, rig
decides. C1 chain-depth cap vs SPEC-4 acked-only anchoring: T1
welded term risk — "anchored" must name anchor age, not just type.
Vs Indus C1: VOID, return not read.
Reasons not to build: content where intermediate record matters
(q), content with no shared model cheaper than message (j),
one-shot messages with no delta stream (seed overhead never
amortised). Other uses: sensor state sync, map/position state,
form state — all state-shaped, not document-shaped. PROPOSED.

### C4 rig tests beyond T7-T17
T18 ack-loss mirror divergence (c): drop acks 10/50%, measure
  sender-mirror vs receiver state error at re-seed; falsifier:
  divergence zero without ack-carried applied-set digest.
T19 NACK-loss recovery bound (e): drop all NACKs; recovery time
  must hit stated timer; falsifier: unbounded wait.
T20 single-touch field in burst (f): wrong-but-VERIFIED duration;
  falsifier: zero without periodic field refresh.
T21 probe coverage (h): expander pair agreeing at probe seed,
  diverging at domain corner; falsifier: single probe catches.
T22 replay-window vs outage (i): delta delayed past window;
  expect explicit recovery, count silent drops; falsifier zero
  silent drops with no recovery path.
T23 decode budget (n): crafted symbol flood; joules + decode
  attempts per seed_id bounded; falsifier unbounded.
T24 clock skew (m): receiver clock offset +-1 day; fresh seed
  accepted, stale rejected; falsifier either inverted.
Each: inputs = SPEC-1 LINK profile + fault injection named;
expected result and falsifier as stated. PROPOSED, none run.

### C5 orbital-phycom OPH-1..OPH-5 check
Read: README.md, core/seed_expander.py, core/enhanced_recovery.py,
core/seed_recovery.py, core/Fixes.md fetched from main
(pushed 2026-12-08), SECTION/grep depth, not full line audit;
head sha UNKNOWN (API tree read, commit not pinned).
OPH-1 quantized hash / expander_id: OWED. No quantize/expander_id
  found in files searched. OBSERVED (grep).
OPH-2 recovery margin: OWED. No margin/second-best reporting
  found. OBSERVED (grep).
OPH-3 crypto hash/MAC vs CRC: OWED. README line 24 still
  "144 bits/day (seed + header + CRC)"; no MAC/HMAC found.
OPH-4 domain check on received seed: PARTIAL/OWED. Candidate
  scaling to [0.02, 0.6] present core/enhanced_recovery.py:227-229;
  no rejection path for a received/recovered out-of-domain seed
  found. OBSERVED (grep + line read).
OPH-5 re-seed interval from drift: OWED. Fixes.md:20 states
  perturbation drift claim; no interval rule found.
seed-expander repo: NOT_READ this run.

### Falsifier / overlap count
Rule: one per method name, merged by mechanism. Phase A A1 items:
25. Of those, items that also appear in Phase B checklist families
a-k by mechanism: 19 (all except missed-call, weak-signal modes,
satellite short-burst, IVR, paper forms, QR optical — counted as
j-family in B1, so overlap with checklist as written including j
is 25/25; overlap with a-i excluding j is 19/25). Regional signal
in this return therefore sits in A1v and in j, not in a-i.
Cross-family overlap: VOID, other returns not read.

### VOID count
VOID slots in this return, counted by named VOID/UNKNOWN/
NOT_READ/NOT_RUN markers in B and C: B1f source, B1k product
values, B2 25 items unchecked, B3 vendor attribution, B4 all
numeric rows unsourced, B4v distributions, C3-vs-Indus,
seed-expander NOT_READ, orbital head UNKNOWN, rig tests NOT_RUN.
Count as slots: 10 slot groups; item-level unchecked count 25.

written by: Luna (Muse Spark 1.3) · WO-LOSSYLINK1 · 2026-12-14
