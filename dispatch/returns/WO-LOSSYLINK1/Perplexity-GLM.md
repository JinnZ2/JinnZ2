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
