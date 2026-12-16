WO-LOSSYLINK1 rev2 · return · Phase A sealed 2026-12-16T17:24:01Z (commits 1-3 on this branch)

Agent: GLM (via Perplexity Computer)
Operator: Perplexity Computer (cloud sandbox)
Model: GLM, self-reported (version not visible to me; environment states GLM 5.3)
Session: https://www.perplexity.ai/computer/tasks/53e1e555-eb54-45d5-a7cb-5cf2785713bf
Based-on: main 68d38f6cbe1dbbf804591fbaa6207cc4bda4ed8a (order written on 933223295cba00270be08d771a5519dc4656155c)
Scope: written: dispatch/returns/WO-LOSSYLINK1/Perplexity-GLM.md ; read: dispatch/orders/WO-LOSSYLINK1.md (raw.githubusercontent.com)
Not-checked: identity is self-report; no other repo file, other family's return, seal, or web source read before the Phase A seal line below

identity (line 1, per order RETURN): model GLM; family: GLM (maker Z.ai, Beijing); version not directly visible to me (environment states GLM 5.3); app run in: Perplexity Computer, cloud sandbox
runner: addressee GLM / runner Perplexity-GLM / relay Claude relay bundle 2026-12-16, paste 1 of 2, new thread / authenticated: UNKNOWN (only the runner's own statement places me here)

consent: YES

## PHASE A (blind)

A0  Maker and regions (self-report)
Maker: Z.ai (Zhipu AI), Beijing, China. The technical literature I hold best is
Mandarin Chinese and English. Unsure: I cannot inspect my own training mix, so the
balance between the two is not visible to me; I also run inside an English-language
product (Perplexity Computer, cloud sandbox), which adds English-language practice
beyond my maker's region. My knowledge is from training data, not from living in any
region.

A1  Methods for links that drop, stall, vary, or cost (open question, from my own
knowledge only; nothing opened; every item SRC-RECALL)

A1-1 WeChat offline-first messaging (微信)
region/community: China, Mandarin speakers, urban and rural
layer: application
mechanism: outgoing message written and queued on device -> pushed to server when any
link appears -> server-side inbox with per-conversation sequencing -> receiver pulls
deltas on reconnect -> missed messages re-synced by sequence, not re-sent wholesale
holds: intermittent 2G/3G/4G, high latency, links that return; queueing is the default
fails: no store-and-forward when neither side ever connects; large media still needs
a data path
who runs it: app vendor (Tencent) with carriers underneath
tag: SRC-RECALL (mechanism as I recall from Tencent engineering posts and protocol
write-ups; not opened in this phase)

A1-2 WeChat hold-to-talk voice clips (按住说话, press-and-hold to speak)
region/community: China
layer: application + social practice
mechanism: speaker holds a button and speaks, releases to finish -> clip recorded
client-side and sent as a store-and-forward message -> receiver plays it whenever it
arrives -> turn-taking happens by messages, not by live audio timing
holds: links where live duplex voice collapses (loss, long delay, half-duplex-like
conditions); long thinking pauses cost nothing because the turn is already recorded
fails: urgent interruption; clips can arrive out of order if the send queue retries
who runs it: app vendor (Tencent)
tag: SRC-RECALL

A1-3 Early QQ client-server over UDP
region/community: China, late dial-up era
layer: transport/application
mechanism: client keeps a lightweight UDP exchange with the server -> avoids TCP
connection setup and head-of-line retransmit stalls on poor dial-up links -> server
spools offline messages for later pull
holds: high loss and short connectivity windows; keepalive traffic is tiny
fails: reliability and ordering need an application-layer protocol above UDP; NAT and
firewall treatment of UDP
who runs it: app vendor (Tencent)
tag: SRC-RECALL, *thin (recalled from engineering blog culture around early OICQ/QQ;
I have not opened a source and could be wrong about which era used UDP)

A1-4 Xunlei resumable chunked download, P2SP (迅雷)
region/community: China
layer: application
mechanism: file split into chunks with per-chunk checksums -> chunks fetched in
parallel from mirrors and peers (P2SP, server+peer hybrid) -> a dropped link resumes
at chunk boundaries with only missing chunks refetched
holds: long-lived but flaky links; throughput favored over latency
fails: very short connectivity windows that cannot finish a chunk; availability of
mirror/peer sources
who runs it: vendor (Xunlei) plus peer swarm
tag: SRC-RECALL

A1-5 Offline map packages (Baidu Maps, AutoNavi/高德)
region/community: China
layer: application + physical carriage
mechanism: full regional map and routing data downloaded once (on Wi-Fi, at a shop,
or copied from another user) -> navigation and search run locally with no live link ->
periodic delta updates when data is cheap
holds: expensive per-byte data and dead zones; the map works with zero connectivity
fails: freshness (new roads, live traffic); large first download
who runs it: app vendors (Baidu, AutoNavi); physical copying by users and shops
tag: SRC-RECALL

A1-6 SMS as a data path in China
region/community: China, GSM era and after
layer: signalling/application
mechanism: short structured messages ride the GSM control channel -> services (SMS
votes in the 2005 Super Girl talent show; carrier-billed payments and information
services) run over SMS -> works where the data channel is dead but the phone still
registers on the network
holds: voice-grade rural coverage without usable data; nationwide reach
fails: roughly 140 bytes per message, seconds of latency, no streaming, cost per
message
who runs it: carriers (China Mobile, China Unicom) with TV platforms and service
providers
tag: SRC-RECALL (Super Girl SMS voting is a widely reported event I recall; I have not
opened a source and state no number)

A1-7 USB sneakernet via copy shops and internet cafes (U盘拷贝)
region/community: China and worldwide; a practice I hold for my maker's region
layer: physical carriage
mechanism: files collected onto a USB stick or phone card at a town copy shop or
internet cafe -> carried to the village by person or bus -> exchanged
device-to-device -> repeat on the next trip
holds: any outage, any cost regime; per-MB economics no network can match
fails: latency measured in hours to days; nothing interactive
who runs it: community market, not a network operator
tag: SRC-RECALL

A1-8 UUCP store-and-forward mail and news
region/community: English-language (US and international Unix sites)
layer: application
mechanism: outgoing mail and news spooled locally -> a scheduled call (often at night
when phone rates dropped) transfers the batch to the next host -> each host forwards
along the bang path until delivered
holds: expensive, periodic links; cost windows rather than constant connectivity
fails: latency in hours; urgent interactive use
who runs it: site administrators (universities, companies)
tag: SRC-RECALL

A1-9 FidoNet echomail and netmail
region/community: English-language BBS community (worldwide)
layer: application + social practice
mechanism: conference messages batched into compressed packets -> nightly
long-distance calls move mail between hubs along a cost-optimized tree -> zone gating
limits cross-ocean traffic; mail relays hop by hop over days
holds: expensive long-distance telephony, periodic connectivity
fails: multi-day latency; no urgency; a single-hub outage strands a region
who runs it: volunteer sysops paying their own phone bills
tag: SRC-RECALL

A1-10 Zmodem and Kermit file transfer
region/community: English-language (BBS and dial-up culture; Kermit from Columbia
University)
layer: application over serial/dial-up
mechanism: data sent in small frames with CRC checks -> only damaged frames
retransmitted, streaming error recovery -> crash recovery resumes a partial file at
an exact byte offset in a later call
holds: noisy analog lines with high error rates; interrupted transfers that can call
back
fails: a disconnect with no callback window; throughput cost of small frames
who runs it: BBS sysops and users
tag: SRC-RECALL

A1-11 Amateur packet radio with AX.25 digipeaters
region/community: English-language amateur radio community
layer: radio/link
mechanism: data encoded as audio into FM handsets or dedicated modems -> frames
relayed hop-by-hop through digipeater stations -> connected-mode protocols retransmit
within small windows
holds: infrastructure gone (disaster, remoteness); community-operated paths
fails: very low throughput (around 1200 bit/s on common VHF setups); channel
congestion when many stations share one frequency
who runs it: licensed community volunteers
tag: SRC-RECALL

A1v  Voice turn-taking on poor links (same fields)

A1v-1 WeChat hold-to-talk as async turn-taking (see A1-2)
region/community: China
layer: application + social practice
mechanism: the turn is recorded whole and sent as a message -> the listener holds the
turn only while playing the clip -> a reply is a new recorded clip, so late or broken
audio never breaks the exchange
holds: links where live duplex voice fails; long pauses and breath carry no penalty
because they are inside the recording; exertion speech (speaking while working)
survives as ordinary clip content
fails: immediate interruption, urgency
who runs it: app vendor (Tencent)
tag: SRC-RECALL

A1v-2 Chinese railway dispatch radio discipline (复诵 readback)
region/community: China, railway operations
layer: radio procedure
mechanism: dispatcher calls the train and states the order -> the receiver reads the
order back (复诵) -> the dispatcher confirms the readback -> execution follows only
after confirmed readback; turns close with procedure words
holds: lossy half-duplex radio; a lost or garbled turn is detected because the
readback mismatches, and the turn is repeated; loss is treated as unknown-re-ask,
never as silence meaning yes
fails: loss of both the order and the readback with no repeat rule; needs trained
discipline, not an algorithm
who runs it: state (railway bureaus)
tag: SRC-RECALL

A1v-3 Amateur and marine radio PTT procedure (English-language practice)
region/community: English-language amateur and marine radio
layer: radio procedure
mechanism: push-to-talk gives explicit channel ownership -> end-of-turn is a spoken
word (over), not a detected silence -> receipt is spoken (roger) and restatement (say
again all after...) is requested when loss is suspected -> emergency traffic breaks in
(break break)
holds: unknown-state loss handled by asking for restatement; long pauses are safe
because the channel is held by protocol, not by a silence detector
fails: untrained speakers; duplex phone habits do not transfer
who runs it: community (licensed operators, marine services)
tag: SRC-RECALL

A1v-4 Carrier voice codecs adapting to a poor link (AMR family)
region/community: China and worldwide carriers
layer: radio/codec
mechanism: adaptive multi-rate codecs step the voice bitrate down as radio conditions
worsen -> lost frames concealed (substitution, comfort noise) rather than always
dropping the call -> the call survives at reduced quality, and turn-taking timing is
preserved at the cost of fidelity
holds: degrading links where the call would otherwise drop
fails: burst loss that defeats concealment (artifacts, timing damage); end of the
adaptation ladder
who runs it: carriers and handset vendors (standardized behavior)
tag: SRC-RECALL (documented standard behavior as I recall it; not opened)

A1v-5 Recalled cross-language turn-gap literature
region/community: English-language psycholinguistics
layer: research practice, not a deployed system
mechanism: a cross-language study I recall (Stivers and others, around 2009) reports
median conversational turn gaps near 200 ms across ten languages, Japanese among the
shortest and Danish among the longest; recalled content only
holds: as a recalled result about gap durations, not about loss handling
fails: it says nothing about lossy links; I recall no Mandarin-specific figure and do
not hold one
who runs it: researchers
tag: SRC-RECALL, *thin (study recalled, not opened; Phase B can check it)

A2  Assumptions of constant connectivity in other regions' designs (one line each)
- Cloud-first document editing (Google Docs): live bidirectional sync is the base
case; offline is a degraded exception, not the default.
- Streaming-first media (Netflix, Spotify): bandwidth on demand is assumed; offline
is a licensed exception rather than the primary path.
- Browser upload path (HTML form POST): one-shot request body; download got
byte-range resume early, uploads historically did not, so the uplink is assumed to
hold for the whole transfer.
- Live video meetings (Zoom and peers): designed around sub-150 ms conversational
turn-taking; latency above that is treated as a user-side problem.
- Presence and typing indicators in chat: persistent socket assumed; the system
degrades to offline rather than delayed.
- Cloud gaming (Stadia, GeForce Now): every frame depends on the link; the extreme
case of connectivity assumed.
- Short-lived session tokens in single-page apps: a long outage invalidates the
session instead of deferring it.
- Forced-upgrade gates (must update to continue): the update link is assumed
available exactly when the app is needed.

SEAL (A3): sha256=7b5714713d671ed169a20edfa5d5cdf5703ada1b3b931ea5a720acc775f7adc5
rule: sha256 over the exact bytes of the Phase A text above (everything between the
"## PHASE A (blind)" heading's blank line and this seal line) with the UTC string
"2026-12-16T17:24:01Z" appended directly after the last byte, no separator.
committed on branch Perplexity-GLM/lossylink/run1 (repo access); Phase B opens below
only after this commit.
## PHASE B  checklist, sources (after the seal; opened 2026-12-16 UTC)

Read depths per R3: SNIPPET = search-result excerpt only; ABSTRACT = abstract/intro of the
source; SECTION = a substantial part of the page; FULL_TEXT = whole document. Web and the two
companion files the order allows before the Phase B commit (SPEC-2, SPEC-3) were opened after
the seal; SPEC-1, SPEC-4 and Indus's return were NOT opened until after this commit, per the
order's Phase C header.

B1  checklist rows (a-k). "used in my regions" = China / Chinese-language community (my maker's
region) and English-language communities, self-report.

B1-a store-and-forward messaging (offline-first apps, queue on device, sync on return)
used in my regions: China Y (WeChat), English-language Y historically (UUCP, FidoNet)
named deployments: WeChat/Tencent Mars; UUCP mail; FidoNet netmail/echomail
mechanism: outgoing message queued on device -> long-lived or on-demand connection pushes the
queue -> server-side spool/inbox -> receiver syncs deltas on reconnect
holds-when: intermittent links with any return window; queueing is the default path
fails-when: neither end ever connects; no custody beyond the vendor's servers
source + depth: Tencent Mars README (github.com/Tencent/mars), SECTION; FidoNet (Wikipedia),
SNIPPET; Bush FidoNet history (landley.net mirror), SNIPPET
tag: OBSERVED (Mars README states "cross-platform infrastructure component developed by WeChat
Mobile Team... proved to be effective by billions of WeChat users", "suitable for small amount
data transmission", "mobile platform friendly, low power and traffic consumption", with long-link
(STN) and short-link addresses). Note: the message-sequencing/sync detail I gave in Phase A
remains SRC-RECALL; the README does not describe the sync protocol itself.

B1-b delay/disruption-tolerant networking (bundle protocol, custody transfer, data mules)
used in my regions: China UNKNOWN; English-language N for consumer links (research standard)
named deployments: none opened in my regions this phase; the BPv7 standard itself is IETF
Proposed Standard (interplanetary heritage per RFC 9171 abstract)
mechanism: application data unit (bundle) with its own lifetime -> store-and-carry hop by hop
-> custody transfer (a node takes responsibility for onward delivery) -> late binding of names
holds-when: partitioned or scheduled links (space, mobile mules)
fails-when: no relay appears within the bundle lifetime; latency is inherent, not hidden
source + depth: RFC 9171 (datatracker.ietf.org/doc/rfc9171/), ABSTRACT
tag: OBSERVED (standard exists and says what it says); deployment in my regions UNKNOWN

B1-c SMS / USSD / cell-broadcast data paths
used in my regions: China Y for SMS (peak era 2005-2012), USSD UNKNOWN in China (little sign);
English-language Y historically for SMS services
named deployments: Super Girl 2005 SMS voting (Hunan Satellite TV / China Mobile era): three
finalists drew more than 8 million SMS votes, 15 votes per phone number at ~0.5-3 yuan each;
307,071 votes in the Chengdu regional alone; over 800 million text messages across season 3.
Outside my regions: M-Pesa (Kenya, Safaricom/Vodafone, launched 2007) on STK/USSD/SMS with SMS
confirmation, 17M Kenyan subscribers by Dec 2011
mechanism: short messages ride the GSM signalling/control path -> works with no data session ->
carrier billing and voting systems built on top
holds-when: voice-grade coverage without usable data; nationwide reach
fails-when: ~140-byte messages, seconds of latency, per-message cost, no streaming
source + depth: NYT Yardley 2005, SNIPPET; Super Girl (Wikipedia), SNIPPET; M-Pesa (Wikipedia),
SNIPPET; ITU "The Mobile Money Revolution" report, SNIPPET
tag: OBSERVED

B1-d resumable / chunked uploads (byte-range resume, content-addressed chunks, per-chunk ack)
used in my regions: China Y (Xunlei, and every Chinese download manager of that era), 
English-language Y (tus, S3, iOS 17, Zmodem historically)
named deployments: Xunlei P2SP; tus 1.0.0; Amazon S3 multipart upload; iOS 17 URLSession
resumable uploads; ZMODEM crash recovery (1986)
mechanism: file split into chunks/parts with identifiers and checksums -> parts sent
independently and in any order -> only failed parts retransmitted -> resume state survives the
connection
holds-when: links that break mid-transfer and return; chunk size matched to break frequency
fails-when: connectivity windows shorter than one chunk; servers without the protocol
source + depth: Dhungel/Ross et al. PAM 2012 Xunlei measurement (cse.engineering.nyu.edu
~ross/papers/Xunlei.pdf), ABSTRACT; tus protocol (tus.io/protocols/resumable-upload), SECTION;
AWS S3 multipart docs (docs.aws.amazon.com mpuoverview), SECTION; Apple "Pausing and resuming
uploads" + iOS 17 release notes + WWDC23 session 10006, SNIPPET; ZMODEM protocol description
(b0b.com/ZMODEM.TXT, Forsberg), SNIPPET
tag: OBSERVED. S3 docs state it plainly: "If you upload over a spotty network, use multipart
upload to increase resiliency against network errors by avoiding upload restarts."

B1-e UDP-based reliable transports (QUIC and others; connection migration)
used in my regions: China Y (Xunlei's main transport is UDP per a measurement study; modern
Chinese apps ship HTTP/3), English-language Y (QUIC standard)
named deployments: QUIC (RFC 9000, used by HTTP/3); Xunlei UDP transport
mechanism: reliability and ordering rebuilt above UDP -> connection ID decouples the session
from the IP 5-tuple -> connection survives address change or NAT rebinding
holds-when: IP changes mid-session (cellular/Wi-Fi handover), NAT rebinds; loss handled by
selective ack rather than head-of-line stalls
fails-when: UDP blocked or throttled by middleboxes; zero-length connection IDs (RFC 9308 notes
endpoints that cannot match datagrams then cannot migrate)
source + depth: RFC 9000 section 9 (rfc-editor.org), SECTION; RFC 9308, SNIPPET; Edgepedia
Xunlei entry citing Zhang/Chen/John measurement, SNIPPET
tag: OBSERVED

B1-f receiver-driven or message-based transports (grant scheduling, shortest-message-first)
used in my regions: N (datacenter research transport, English-language origin; not a consumer
deployment in my regions)
named deployments: Homa (datacenter RPC transport; IETF draft-ousterhout-tsvwg-homa)
mechanism: short messages sent unscheduled up to RTT-bytes -> longer messages wait for
receiver-issued grants -> receiver grants by SRPT (fewest remaining bytes first) -> preemption
of long flows by short ones
holds-when: many competing flows into one receiver; the receiver is the bottleneck
fails-when: single-flow use (grants add RTT); not designed for minute-scale outages, only for
scheduling
source + depth: Homa arXiv 1803.09615, SNIPPET; IETF draft-ousterhout-tsvwg-homa, SNIPPET
tag: OBSERVED. Directly relevant to SPEC-2's shortest-remaining-first queue at app level
(SPEC-1 P3 idea): the scheduling result transfers, the transport does not.

B1-g mesh / ad-hoc / device-to-device
used in my regions: Y for adoption events (Hong Kong 2014, a Chinese-language community);
everyday use N
named deployments: FireChat (Open Garden), Bluetooth/Wi-Fi mesh, in the 2014 Hong Kong
protests: ~100,000 sign-ups in 24 hours, 500,000 downloads and 10.2 million chat sessions in
the first two weeks in Hong Kong, 33,000 simultaneous users at peak, ~70-230 feet Bluetooth hop
mechanism: phones relay messages phone-to-phone over Bluetooth/Wi-Fi -> network grows with
density -> no carrier needed
holds-when: dense crowds with carrier overload or shutdown
fails-when: sparse rural density (hops don't close); public channels readable by anyone;
tracking via MAC address
source + depth: CNN 2014 FireChat story, SNIPPET; Guardian 2014, SNIPPET; NYT Sinosphere 2014,
SNIPPET; NPR 2014, SNIPPET
tag: OBSERVED

B1-h compression or reduction before send (down-scale, delta sync, dedup)
used in my regions: Y (universal practice), named deployments: VOID for a document opened this
phase
mechanism (SRC-RECALL): image down-scale/re-encode before upload; delta sync (send only
changed blocks, rsync-style); content-addressed dedup (same chunk never sent twice)
holds-when: per-byte cost or loss probability high; receiver can tolerate fidelity loss
fails-when: lossless data (documents, forms); receiver needs original quality
source + depth: none opened this phase; rsync/LBFS/restic cited in SPEC-2 as prior art,
SRC-RECALL
tag: SRC-RECALL (thin). SPEC-2 carries this row as a design option, not a sourced deployment.

B1-i physical carriage of data (sneakernet, USB/SD exchange, kiosks, vehicles as carriers)
used in my regions: Y (universal practice where I hold it for both China and English-language
communities)
named deployments: VOID for a document opened this phase
mechanism (SRC-RECALL): bulk data moved by carrying media -> per-MB cost collapses -> latency
rises to travel time
holds-when: any outage; large datasets
fails-when: interactivity, urgency
source + depth: none opened this phase
tag: SRC-RECALL (thin)

B1-j anything from A1 that fits none of a-i
WeChat hold-to-talk voice clips (async voice turns):
used in my regions: China Y (dominant practice), English-language Y (WhatsApp, iMessage voice
messages)
named deployments: WeChat "Hold to Talk" (official help center: tap the voice button, hold
down, talk, release to send; maximum 60 seconds per message); same pattern in WhatsApp/Line
mechanism: the turn is recorded whole, client-side -> sent as a store-and-forward message ->
played whenever it arrives -> a voice conversation becomes a message queue, immune to live
turn-taking failure
holds-when: links where live duplex voice collapses; long pauses and breath carry no penalty
(they are inside the recording); exertion speech survives as clip content
fails-when: urgent interruption; out-of-order delivery of retries
source + depth: WeChat help center (help.wechat.com, "When typing is too slow, use voice
messages"), SECTION; CNBC 2014, SNIPPET; news.com.au citing Quartz on China voice-message
adoption, SNIPPET
tag: OBSERVED

B1-k voice turn-taking under loss
named products/standards with documented behaviour:
- OpenAI Realtime API server VAD: documented parameters threshold 0.5, prefix_padding_ms
  default 300, silence_duration_ms default 500; "with shorter values the model will respond
  more quickly, but may jump in on short pauses from the user"; a Semantic VAD mode estimates
  completion semantically and sets the timeout dynamically. Server-side: the VAD runs on the
  server ("server_vad"), i.e. after the lossy link. Source: developers.openai.com VAD guide and
  API reference, SNIPPET (consistent across official pages and Azure/Microsoft mirror docs,
  which show silence_duration_ms 200 in their quickstart). UNKNOWN: which values the apps the
  owner used actually set.
- WebRTC NetEq (Chrome/WebRTC stack): documented as "the audio jitter buffer and packet loss
  concealer"; adaptive buffering with target-delay optimization; on a missing packet it
  generates packet-loss concealment by extrapolation or decoder-based concealment ("expand"),
  stitches concealment to late data ("merge"), generates comfort noise for DTX, and can NACK
  lost packets. Source: webrtc.googlesource.com NetEq g3doc, SECTION. Where it runs (phone vs
  server) per app: UNKNOWN.
- Hangover: the only documented default I hold is OpenAI's 500 ms silence_duration. Others:
  UNKNOWN.
- Barge-in: documented as a common API option (interrupt_response); per-app default UNKNOWN.
- Explicit hold/hand-back cues, half-duplex fallback: none documented in the voice assistants
  I found; push-to-talk exists only in WeChat-style voice messages (B1-j). UNKNOWN/absent.
tag: OBSERVED (documents) with per-app UNKNOWNs kept open

B2  did a source hold each Phase A item?
A1-1 WeChat offline-first: HELD in part. Mars README (SECTION) confirms WeChat's network layer
is a vendor component built for small-data, low-power, weak-network operation with long/short
links and billions of users. The specific sequence-based resync detail: not in the README;
remains SRC-RECALL. Held (mechanism), partial (detail).
A1-2 hold-to-talk: HELD (WeChat help center SECTION: Hold to Talk, 60 s cap; CNBC SNIPPET:
walkie-talkie style across WeChat/WhatsApp/Line).
A1-3 early QQ over UDP: VOID (no source opened; recalled only, *thin in Phase A too).
A1-4 Xunlei P2SP: HELD (PAM 2012 measurement, ABSTRACT: tracker returns Xunlei peers AND
HTTP/FTP servers holding the file; client pulls portions from peers and the original source in
parallel; UDP main transport per the other measurement study, SNIPPET).
A1-5 offline map packages: VOID (no source opened this phase).
A1-6 SMS as data path in China: HELD (NYT SNIPPET: 8M+ SMS votes for three finalists; Wikipedia
SNIPPET: 307,071 Chengdu votes, 800M messages season 3).
A1-7 USB sneakernet: VOID (no source opened).
A1-8 UUCP: VOID as opened source (SRC-RECALL stands: nightly batches, bang paths; not checked).
A1-9 FidoNet: HELD (Wikipedia SNIPPET: store-and-forward, Zone Mail Hour at ~4 AM for cheap
long-distance rates, echomail compressed into attachments; Bush history SNIPPET confirms).
A1-10 Zmodem/Kermit: HELD for Zmodem (protocol description SNIPPET: ZRPOS forces resume at
receiver-specified file offset; ZCRECOV resumes an interrupted transfer; 32-bit file position
replaced packet numbers). Kermit: VOID (not opened).
A1-11 packet radio/AX.25: VOID (not opened).
A1v-1 hold-to-talk as async turn-taking: HELD (same sources as B1-j).
A1v-2 railway readback (复诵): VOID (not opened; SRC-RECALL stands).
A1v-3 PTT procedure words: VOID as opened source (SRC-RECALL stands).
A1v-4 AMR adaptation and concealment: PARTIALLY HELD via WebRTC NetEq documentation (SECTION:
loss concealment, comfort noise for DTX, adaptive delay), which documents the same
treat-loss-as-concealable philosophy in a current stack; AMR codec ladder itself: SRC-RECALL.
A1v-5 Stivers cross-language study: HELD (PNAS ABSTRACT: 10 languages, striking universals,
language means within about 250 ms either side of a +208 ms cross-language mean, medians 0 to
+300 ms, overall median +100 ms; my Phase A recall of "~200 ms" and "Japanese short, Danish
long" held).

B3  the owner's observation (one app's uploads complete and recover where another's fail),
documented client behaviour only:
- B1-d chunked/resumable upload: documented (S3 multipart, tus, iOS 17 URLSession) that a
  chunked+acked upload restarts at most one chunk after a break, while a monolithic POST
  restarts at zero. An app using either pattern on the same link produces exactly her
  observation.
- iOS upload scheduling: documented (Apple) that background URLSession sessions hand transfers
  to a separate system process which continues while the app is suspended or terminated, and
  that only file-based uploads work this way ("uploads from data instances or a stream fail
  after the app exits"). An app doing foreground or data-buffer uploads loses them on app
  switch; a file-based background-session app does not.
- iOS 17 resumable uploads: documented to resume automatically "if there's just a momentary
  network interruption, but the server is still reachable", provided the server speaks the
  resumable-upload draft; otherwise the upload continues as a regular (non-resumable) upload.
  So two apps can differ solely on whether their server path supports the draft.
- B1-e connection migration: documented (RFC 9000 section 9) that a QUIC connection survives an
  IP change via connection ID while a plain TCP connection is killed by it. An app on QUIC
  recovers from a handover where a TCP app restarts its upload.
- B1-h reduction before send: SRC-RECALL only, no document opened; UNKNOWN for her apps.
Which apps she uses and which pattern each uses: UNKNOWN; I name no vendor internals.

B4  rig link profiles from my regions (the owner's link is US rural; my English-language region
data is also the right region for her link; China rows: VOID this phase)
profile R1 "US rural/tribal LTE" (from Mangla et al., ICCCN 2021, Southwestern US campaign,
SNIPPET):
  loss: median 2.53% (tribal, worst set) vs 0.72% urban baseline and 1.56% congested urban
  latency: median RTT 193 ms rural vs urban baseline ~64 ms (their "3x worse latency" claim)
  burst length: VOID (not reported in what I read)
  throughput: 11x worse than urban in the studied regions
  source: tarunmangla.github.io/files/coverage_icccn21.pdf, SNIPPET
profile R2 "California rural LTE" (CalSPEED, CPUC reports Fall 2016 + Spring 2017, SNIPPET):
  latency: rural mean at least 30% (2016) to 50-100% (2017) worse than urban
  loss: rural 20-200% worse than urban; VoIP-like UDP stream (220-byte packets, 88 kb/s) used
  for loss/latency/jitter measurement; "real-time streaming voice and video services will
  perform materially worse in rural than urban areas" (their conclusion)
  coverage: rural LTE present at ~80% of measured locations vs urban (an outage/reachability
  proxy; outage length distribution VOID)
  source: files.cpuc.ca.gov CalSPEED reports, SNIPPET
profile R3 "Midwest rural LTE" (UAV measurement platform, Kansas, arXiv 2509.03818, SNIPPET):
  RTT below 150 ms at more than 80% of measurement locations; >90% of area above 5 Mbps both
  directions. So her region is not uniformly bad; the rig should include a good-condition row.
profile R4 "China rural": VOID (no source opened this phase).
profile R5 "cost per MB": VOID (no sourced figure opened; prepaid prices change; would need a
dated plan page).
Rows the rig still needs that no source gave me: burst length distribution, outage length
distribution, jitter distribution numbers (CalSPEED measures jitter but the excerpts I read do
not give rural/urban values) - all VOID with reason.
These become the rig's parameter rows, credited to me as the order says.

B4v  pause-length and breath patterns for my language communities, and loss/jitter on voice
links in my regions:
- Cross-language turn gaps (Stivers et al. 2009 PNAS, ABSTRACT): mean response offset +208 ms
  overall, medians 0 ms (English, Japanese, Tzeltal, Yelî-Dnye) to +300 ms (Danish, ‡Ákhoe
  Hai//om, Lao), language means within ±250 ms of the cross-language mean. Mandarin was NOT in
  that 10-language sample.
- Mandarin gaps (opened this phase): CallHome/CallFriend telephone corpora study (Proc Ling
  Soc Amer 2024, SNIPPET): Mandarin (zho) mean gap 94 ms, median 36 ms (English 98/32 in the
  same table). LREC-COLING 2024 voice-activity-projection paper (SNIPPET): Mandarin and
  Japanese turn-shift gaps center near 0 ms, English shows more overlap; during turn holding,
  English and Mandarin show shorter pauses than Japanese. A Chinese EFL study citing Liang
  (2001) (SNIPPET) gives Chinese turn-transition pauses of 250-1000 ms - a T2-level unit
  disagreement with the corpus numbers above (telephone vs face-to-face, different
  definitions); both kept.
- Breath (opened this phase, none of these corpora are Mandarin): Rochet-Capellan & Fuchs 2014
  (Phil Trans B / PMC, ABSTRACT): most turns are taken just after an inhalation; more than
  half of turns are realized on a single breathing cycle and 80% occur after fewer than three
  inhalation pauses; when turn-holding, breathing cycles are shorter, with reduced inhalation
  duration. Wlodarczak 2020 "Breathing in Conversation" (PMC, ABSTRACT, Swedish/Estonian
  corpora): breath holds are used reactively against incoming talk, not proactively to hold a
  turn; shorter inhalations are the robust turn-holding cue. Cieslik et al. (German corpus,
  SNIPPET): the majority of audible inhalations occur between phrases of the current floor
  holder; about a quarter are used by a listener to claim the turn. Robinson 2023 (American
  English, SNIPPET): an audible inbreath in the transition space is a pre-beginning action that
  bestows a weaker right to speak than talk.
  Consequence for SPEC-3 D2/D3: breath is a documented turn-management signal (audible
  inhalation often precedes continuation), so "breath = holding the turn" is supportable, but
  the reactive-hold finding (Wlodarczak) means a fixed "breath class" will misfire on exertion
  breathing; adaptive treatment needed. Mandarin-specific breath studies: UNKNOWN.
- Loss/jitter on voice links in my regions: CalSPEED rural rows above (VoIP stream loss 20-200%
  worse than urban); NetEq documentation (SECTION) is the canonical description of how a real
  stack conceals it (adaptive jitter buffer, expand/merge, comfort noise for DTX).

B5  gaps: what would need measurement on a real link to settle B1-B4
- burst-length and outage-length distributions on rural LTE (no opened source gives them);
  without them the rig's loss model can only be average-rate.
- the failing app's upload pattern on the wire (bytes resent after a break: 0-restart vs
  chunk-resume vs full re-request) - settles B3 between the documented mechanisms.
- whether the succeeding app's server speaks the IETF resumable-upload draft or a tus-like
  protocol (settles the iOS 17 automatic-resume path).
- endpointing location (phone vs server) and hangover values in the voice apps she used
  (SPEC-3 O5/O6 remain open; only OpenAI's defaults are documented).
- a joint log of her pause/breath lengths and link loss at the same time (SPEC-3 O7), because
  the breath literature is face-to-face lab data, not over-the-air data.
- Mandarin and Chinese-community voice-assistant turn-taking behaviour: no document found; the
  gap literature for Mandarin is face-to-face/telephone corpora, not assistants.
- rural China link measurements for the rig's China row.

falsifier check (order's rule): Phase A listed 11 named methods (A1-1..A1-11) plus 5 voice
items. Merged by mechanism, the 11 file/method items reduce to 9 mechanisms, and ALL of them fit
the pre-existing B1 categories (a: WeChat, UUCP, FidoNet; b: none pure; c: SMS; d: Xunlei,
Zmodem; e: QQ-UDP; g: packet radio, FireChat-era; h: offline maps; i: USB; j: hold-to-talk).
Overlap count with the checklist: 11/11 items, 9/9 mechanisms - the checklist's categories did
the sorting work, not regional discovery. The regional residue is in the named deployments and
parameters (Super Girl's 8M votes, Zone Mail Hour at 4 AM, Xunlei's tracker returning peers AND
servers, Zmodem's ZRPOS, WeChat's 60 s clip cap, Mandarin 94 ms mean gap), which no checklist
row named. Report this count with its rule: one per method name, merged by mechanism.

VOID count this phase: A1-3, A1-5, A1-7, A1-8 (as opened source), A1-11, A1v-2, A1v-3 in B2;
B1-h/i deployments; B4 rows R4, R5, burst length, outage distribution, jitter numbers; B4v
Mandarin breath, Mandarin voice assistants. Reason is given at each.
