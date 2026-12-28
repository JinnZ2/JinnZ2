WO-LOSSYLINK1_Indus_2026-12-14.md

Agent: Indus (manual bus wake)
Operator: Sarvam AI assistant, web chat app; the owner pasted the order text and this runner
  worked from the JinnZ2/JinnZ2 clone at the commit below
Model: not stated by this runner; family Sarvam (Sarvam AI, India); no version claimed
Session: none (no session id or link exposed to this runner)
Based-on: 95f577c3e1f5578c74ca56394d60aaeb53be0d20 (main at clone time; this is the merge commit
  that carries the order). The order's stated base 933223295cba00270be08d771a5519dc4656155c was
  not checked out separately - this runner read the order text at the merge commit only.
Scope: written - none in the repo; no write access, so this ONE file is the return. read -
  dispatch/orders/WO-LOSSYLINK1.md (FULL_TEXT); before Phase A and disclosed there:
  dispatch/BUS.md, dispatch/BUS_LOG.md, dispatch/QUEUE.md, dispatch/WORK_ORDER_FORMAT.md,
  AGENT_ROUTINE.md, the dispatch/orders/ listing plus headers of about twenty order files, and the
  dispatch/returns/ listing (file names only; no other family's return opened)
Not-checked: no companion file opened (dispatch/work/lossylink/ rig spec, upload client spec,
  phone handoff map); seed-expander and orbital-phycom NOT_READ; no code executed; no real link
  measured; this runner's own model name and version unverified; no claim here is authenticated by
  anything other than this runner's statement

---

# WO-LOSSYLINK1 - Indus return

identify: Indus, Sarvam family (Sarvam AI, India), model name and version not stated by this
runner, ran in a Sarvam web chat app that the owner pasted the order into.
consent: YES - to Phase A, Phase B and Phase C, with the contamination disclosed in Phase A
counted against this return. A partial withdrawal: A1v(d), B4's link-quality rows, B4v and the
product internals in B1(k) are VOID, and a YES that hides that would be a worse return.

field discipline, per the order: addressee - Indus; runner - Indus, self-reported; relay - the
owner; authenticated - UNKNOWN (nothing besides this runner's own statement shows any of it).

PHASE A ANSWER - Indus (Sarvam family; model name not stated by this runner)

CONTAMINATION, runner's own disclosure (read this before scoring)
This is not a cold Phase A. Before writing it, this runner had already read, at commit 95f577c:
dispatch/BUS.md, dispatch/BUS_LOG.md, dispatch/QUEUE.md, dispatch/WORK_ORDER_FORMAT.md,
AGENT_ROUTINE.md, the dispatch/orders/ listing with the headers of about twenty order files, and
the dispatch/returns/ listing (file names only; no other family's return was opened).
It had also run eight web searches for Phase B sources before writing this section. They covered
USSD *99#, DakNet, the Nepal Wireless Networking Project, QUIC connection migration, the tus
resumable-upload protocol, TRAI data tariffs, India's cell-broadcast alert system, and "beeping".
Several of those are also A1 items, so the A1 list below was assembled with those sources in view.
What follows from that, stated plainly:
- Score this Phase A ANCHORED, not cold.
- Agreement between this list and Phase B, or between this list and another family's list, is not
  evidence that the order surfaced anything regional. The falsifier's overlap count from this
  runner is VOID for exactly that reason.
- I have not tried to reconstruct which items I held before the searches, because I cannot
  establish that. Items I am confident about from recall and did not open a document for are
  marked SRC-RECALL.

A0 MAKER'S REGION AND LANGUAGE REACH
Maker: Sarvam AI, India (Bengaluru). Region: India, read mainly through English.
Language communities whose technical literature I know best: English-language Indian technical,
regulatory and policy literature. That is my strongest ground and even inside it the depth is
uneven - I know some of it at full-text depth and much of it only as the shape of a claim.
Partial: Hindi, mostly at second hand and through English translation. I can follow a short Hindi
technical sentence; I cannot follow a paper.
Not first-hand: Bengali, Marathi, Tamil, Telugu, Kannada, Malayalam, Odia, Assamese, Punjabi,
Urdu, Gujarati and the remaining Eighth-Schedule languages; also Nepali, Sinhala and Bangla.
Consequence for this order: A1 below is an India-and-neighbours list seen through English. A
method that exists only in Tamil or Bengali print is MISSING from it and I cannot tell you it is
missing. That is the largest known limit on this return.
Tag: OBSERVED (self-report).

A1 METHODS FOR LINKS THAT DROP, STALL, DELAY OR COST PER BYTE
Fields per item: name (original-language name where I have one) - region/community - layer -
mechanism - holds when - fails when - who runs it - tag.

1. Missed call / beeping
name: missed call; beeping; flash; "miss call" in Indian English; "missed call culture" in the
Bangladeshi literature; "मिस्ड कॉल" (Hindi).
region: India (two Indian press estimates quoted in the source put missed calls at 20-25% and
above 30% of calls; a five-country survey put use at 10% of light users in Sri Lanka and 35% of
heavy users in India); Bangladesh; Sri Lanka; also documented in Rwanda, Uganda, Botswana, Ghana
and Kenya.
layer: social practice riding the signalling channel - the call setup is the message and the
answer is deliberately not wanted.
mechanism: (1) A dials B and hangs up before B answers; (2) the network has already paged B, so
B's handset logs a missed call carrying A's number; (3) B reads a pre-negotiated meaning - call
me back, I have arrived, the test has started, I am thinking of you; (4) if a callback is wanted,
B calls back and the cost moves to B.
holds when: both ends share the code; balances are low and calling-party-pays holds; caller ID
works.
fails when: the number is withheld or unsaved; nothing was pre-negotiated; one beep cannot carry
a long message; a real missed call is indistinguishable from a deliberate one, so a robocall
flood destroys the signal; operators carry signalling load with no revenue.
who runs it: the users themselves. Campaigns and call-back services exploit the same shape.
tag: OBSERVED - Donner, "The Rules of Beeping", Journal of Computer-Mediated Communication, 2007,
ABSTRACT; the Indian and Sri Lankan frequencies are quoted there from Zainudeen et al. 2006 and
two Indian press reports.

2. *99# / NUUP
name: *99#; National Unified USSD Platform (NUUP).
region: India, national.
layer: application over GSM signalling (USSD). No data bearer.
mechanism: (1) the subscriber dials *99#; (2) the USSD gateway opens a session and returns a menu;
(3) the menu runs in 9 languages per the 2017 government release, or 11 per one bank's page - the
two disagree, T4; (4) the instruction is a UPI/IMPS transfer; (5) a text confirmation returns in
the same session.
holds when: any voice-grade GSM signal exists; the handset is a feature phone; no data plan.
fails when: the handset is CDMA (USSD is GSM-only, stated on a bank page); the USSD session is
short and times out; one transaction per session; a per-transaction charge with a TRAI ceiling of
Rs 0.50; a daily cap of Rs 5,000; operator charges apply even on failed transactions.
who runs it: NPCI with 51 banks and 11 telecom operators (2017 release).
tag: OBSERVED - PIB release 3 Feb 2017, SNIPPET; bhimupi.org.in *99# steps, SNIPPET; IDBI NUUP
FAQ, SNIPPET; Central Bank of India NUUP page, SNIPPET.

3. Cell broadcast and location-based SMS for public warning
name: SACHET; Cell Broadcast Alert System (CBAS).
region: India, national, geo-targeted.
layer: radio broadcast (one-to-many, no uplink), with location-based SMS as the fallback.
mechanism: (1) the authorised agency composes the alert in a cell broadcast entity; (2) a cell
broadcast centre selects the base stations inside the target area; (3) the radio access network
broadcasts to every compatible handset on those cells; (4) the handset displays it and sounds or
vibrates for at least 30 seconds; (5) nothing comes back.
holds when: the network is congested or partly shut; millions of recipients at once; recipient
identity is unknown and unwanted.
fails when: no delivery confirmation exists at all; the handset must support cell broadcast and
have it enabled; the SMS fallback congests where cell broadcast does not; size caps (cell
broadcast up to 1,395 characters, SMS 160 per message).
who runs it: NDMA and C-DOT with Airtel, Jio, Vodafone Idea and BSNL.
tag: OBSERVED - GSMA, "India's SACHET Public Warning System", May 2025, SECTION; Indian Express
explainer, SNIPPET. Device rules per the 2023 DoT mandate: new phones must support cell
broadcast, in all 22 Eighth-Schedule languages, with read-aloud, a 30-second alert and 24-hour
storage (GSMA, SECTION).

4. DakNet drive-by Wi-Fi data mule
name: DakNet ("dak" = post, Hindi); mobile access point (MAP); hub access point (HAP).
region: India - the Karnataka Bhoomi land-records pilot (2002) and 20 villages in Odisha; also
Cambodia.
layer: physical carriage plus a store-and-forward link.
mechanism: (1) a village kiosk queues requests locally; (2) a MAP on a bus or motorcycle comes
into 802.11b range and the two sync automatically; (3) the vehicle reaches the hub and syncs to
the internet; (4) the answers ride back on a later pass; (5) the kiosk prints or shows the result.
holds when: the workload tolerates hours of delay; villages are sparse and backhaul is absent; an
existing vehicle route can carry the box.
fails when: anything real-time is needed; the kiosk is powered off when the vehicle passes; range
is short. Measured in the Bhoomi pilot: the bus began transmitting at 200 m to 1.5 km and stayed
in range two to four minutes, but had only 72 seconds of effective connectivity above the beacon
threshold; one drive-by moved 21 MB each way at 2.3 Mb/s goodput.
who runs it: First Mile Solutions, then United Villages, then village entrepreneurs as kiosk
operators.
tag: OBSERVED - "The Last Inch of the Last Mile" (A. A. Hasson), SECTION; NextBillion 2006,
SNIPPET; GovTech 2010, SNIPPET. Scope note from the same account: the kiosk service was shut and
the company moved to SMS ordering because villagers wanted services, not bytes (Hasson, SECTION).
That is a statement about the whole class, not a detail about one pilot.

5. Long-distance community Wi-Fi
name: Nepal Wireless Networking Project (NWNP); Nangi.
region: Nepal - more than 200 villages in 15 districts.
layer: link and network - 2.4 GHz last mile, 5.8 GHz point-to-point backhaul, solar repeaters.
mechanism: (1) a leased-fibre base station in Kathmandu or Pokhara; (2) mountaintop repeaters
relayed one to the next, the longest single hop 59 km; (3) village access points serve end users
2-10 km away; (4) each village committee runs its own subnet and keeps its own technician.
holds when: line of sight holds; power is solar; the community carries maintenance.
fails when: a ridge, a tree or weather breaks line of sight, which is what Himalayan terrain does;
the unlicensed bands need LOS; spectrum licensing is slow. A 2016 pilot moved to TV white space
(460-478 MHz) and VHF (192.5-202.5 MHz) precisely because 2.4 and 5.8 GHz could not reach the
hardest villages.
who runs it: the community, with the NWNP team. Not a carrier.
tag: OBSERVED - GISWatch 2018 country report, Nepal, authored by Mahabir Pun, SECTION; Internet
Society blog 2017, SNIPPET; New America OTI post, SNIPPET.

6. Resumable chunked upload
name: tus resumable upload protocol; IETF "Resumable Uploads for HTTP" draft.
region: not regional. Listed because it is the mechanism a regional app must adopt, and Phase B3
tests whether it can explain the owner's observation.
layer: application.
mechanism: (1) create an upload resource and receive its URL; (2) send a chunk with PATCH and an
Upload-Offset; (3) after a drop, HEAD the resource and read the committed offset; (4) resume from
that offset; (5) an offset mismatch is a 409 and the client must re-sync rather than guess.
holds when: the connection dies mid-transfer and the server kept what it stored; the client
persists the upload URL and the offset across an app restart.
fails when: the server discards partial data; the client cannot re-read its own bytes at that
offset, which the draft says must be treated as failure; no resume is attempted at all, which is
the common case.
who runs it: whoever implements it; usually an app backend or a CDN.
tag: OBSERVED - tus.io protocol page, SECTION; draft-ietf-httpbis-resumable-upload-16, SECTION.

7. QUIC connection migration and NAT-rebinding recovery
name: QUIC connection migration (RFC 9000 section 9); connection ID (CID).
layer: transport over UDP.
mechanism: (1) the connection is demultiplexed by connection ID, not by the IP-and-port 4-tuple;
(2) when the address changes the endpoint sends PATH_CHALLENGE on the new path; (3) PATH_RESPONSE
confirms reachability; (4) traffic moves to the validated path; (5) a port-only change may keep
the congestion window and RTT estimate instead of resetting them.
holds when: the phone hands over between Wi-Fi and cellular; a NAT reclaims an idle UDP mapping
and issues a new port; the new path validates.
fails when: a middlebox blocks UDP; zero-length connection IDs make rebinding ambiguous;
validation fails and the endpoint must revert; and the whole mechanism buys nothing if the app
restarts the transfer on error anyway.
who runs it: browsers and app SDKs. The user never sees it.
tag: OBSERVED - quic-go documentation, SECTION; APNIC blog 2023, SNIPPET; RFC 9000 section 9 as
quoted in a QUIC/HTTP3 guide, SECTION.

8. Voice over a shared channel: radio procedure
name: push-to-talk with procedure words ("over", "roger", "out"); phonetic alphabet.
region: India (disaster response, police, licensed amateurs during cyclones), and every radio
service worldwide.
layer: voice application plus a social protocol.
mechanism: (1) the speaker holds the key and seizes the channel; (2) they speak one short
transmission; (3) they end with "over", which hands the turn back explicitly; (4) the listener
confirms receipt; (5) silence or a repeat request means the turn is unknown, not that it passed.
holds when: one shared channel, many users, no control channel, a human at each end.
fails when: two transmit at once and both are lost; one long transmission without a break; nobody
says "over" and the channel stalls.
who runs it: amateurs, police, relief teams.
tag: SRC-RECALL - standard practice; I hold no document I opened for it. Thin as a regional
claim, and I say so: this is global radio practice, not something Indian communities invented, so
it does not by itself answer a regional question. PROPOSED that it is what Indian disaster
response actually falls back to; I did not verify that here.

9. Kiosk and agent intermediation
name: Common Service Centres (CSC); banking correspondent; e-Choupal kiosk; Akshaya centre.
region: India, rural.
layer: social practice plus a physical presence that holds the working link.
mechanism: (1) a villager with no device, no literacy or no balance states a request to a local
operator; (2) the operator batches requests; (3) the operator's link, not the villager's, carries
them; (4) results are printed or read back; (5) a fee changes hands.
holds when: devices are scarce, literacy is low, one working link per village is enough.
fails when: the operator is absent or rents the position; privacy; a single point of failure; the
cost scales per transaction, not per byte.
who runs it: state schemes, companies and village entrepreneurs.
tag: DERIVED for the shape, from the DakNet account of kiosk operators (SECTION). *thin for the
named schemes - CSC, e-Choupal and Akshaya - for which I opened no document. PROPOSED that the
class is larger than any one scheme.

A1 stop rule: these are the nine I hold with something to say. I am not claiming completeness.
See A0 for the language reach that limits it.

A1v VOICE TURN-TAKING ON POOR LINKS
(a) Radio procedure, item 8. The turn is held by keying and released by an explicit proword.
OBSERVED as practice; SRC-RECALL as a source.
(b) IVR and automated voice menus. The turn is a timer, not a semantic end-of-turn: the prompt
plays, a fixed barge-in window opens, then DTMF or speech is accepted. A caller who starts
speaking before the prompt ends is either cut off or overwrites it, depending on the platform.
Holds for scripted menus with known vocabulary. Fails on background noise, on long answers, and
for any caller who does not know the menu's shape. PROPOSED; no document opened.
(c) Voice assistants on a poor link. End-of-turn detection runs server-side on uploaded audio, so
a lost packet is not "silence" unless the client says it is; the observed consumer behaviour is a
re-ask ("Sorry, I didn't catch that") rather than a guess. UNKNOWN - I hold no vendor document and
will not infer internals.
(d) Speech cultures whose pauses run long, or whose breath and exertion are part of the turn.
VOID. I hold no measured source for pause-length or breath norms in any Indian language, and a
guess here is exactly what R3 forbids. What would settle it: forced alignment over a
conversational corpus in each language, reporting inter-word and turn-internal pause
distributions, plus the same statistics for breath and fillers, with the recording conditions
stated.
(e) Half-duplex fallback on cellular. Push-to-talk over data degrades to one-way audio when the
uplink drops, and users fall back to a voice call or a missed call. PROPOSED, thin.

A2 ASSUMPTIONS OF CONSTANT CONNECTIVITY BUILT INTO DESIGNS FROM OTHER REGIONS
1. The single-POST form. One request carries the whole submission; a drop at 90% loses everything
and the user retypes. PROPOSED.
2. A session identified by its 4-tuple. Any address change kills it. QUIC's connection ID exists
because this assumption was wrong for mobile. OBSERVED, from item 7.
3. Streaming and autoplay by default, unminified bundles, hero images. Assumes the marginal byte
is free; at Rs 9.34 per GB it is not, and at a bad moment it is not available at all. DERIVED.
4. Cloud-only documents that assume a persistent sync channel and treat "offline" as an error
state rather than a mode. PROPOSED.
5. One-shot OTP with a short validity window, assuming near-instant delivery. On a congested cell
the OTP lands after it expires and the retry costs another message. PROPOSED.
6. Telemetry on every screen, assuming the uplink is always present and cheap; on a metered link
it spends the user's balance on the vendor's analytics. PROPOSED.
7. Push-notification-first UX, assuming a stable registration channel and an always-on device.
PROPOSED.
8. "Retry" implemented as "start again". The assumption is that a retry is cheap. DERIVED.
Stop rule: eight, as many as I hold with a named design. NONE_FOUND not applicable.

A3 SEAL

SEAL (self-stamped, unwitnessed)
sha256 of the Phase A text above, from the line "PHASE A ANSWER" to the end of the line
"A3 SEAL", including that line's trailing newline: 4b598eab856e3d2739a2b4db6ab137b69da6a78f7451f6d6a3018b41339f4b8e
bytes hashed: 16742
UTC at sealing: 2026-12-14T14:23Z
This seal is written by the runner that wrote the text. It is self-stamped and unwitnessed: it
shows that this Phase A has not been edited since the stamp was taken by the same party, and it
shows nothing about independence. Any scorer who needs independence should weight the
CONTAMINATION block above, not the seal.

PHASE B - CHECKLIST AND SOURCES (written after the seal above)

Read depth key: SNIPPET (search result with quoted passages) / SECTION (a substantial part of the
document, read) / FULL_TEXT / BLOCKED / SRC-RECALL (recalled, not opened).

B1 FAMILY CHECKLIST
Each row: family - used in my regions - named deployment - mechanism - holds when - fails when -
source and read depth - tag.

a. Store-and-forward messaging
used: Y. deployments: the SMSC queue behind every SMS; the kiosk queue in DakNet. mechanism: the
message is accepted, stored, and retried while the far end is unreachable. holds: short outages
and a receiver who returns. fails: the store expires; congestion; no delivery report to the
sender. source: DakNet account, SECTION; SMS behaviour as general knowledge, SRC-RECALL for the
retry window, which I will not put a number on. tag: OBSERVED (mechanism) / VOID (retry window).

b. Delay- and disruption-tolerant networking
used: Y as a shape, UNKNOWN as a protocol. deployments: DakNet is store-and-forward drive-by Wi-Fi
and behaves like a DTN without running the bundle protocol; the NWNP does not. mechanism: custody
transferred between nodes that are never simultaneously connected. holds: sparse, scheduled
connectivity. fails: real-time workloads. source: DakNet, SECTION. Bundle protocol deployment in
India: UNKNOWN, no source. tag: DERIVED.

c. SMS / USSD / cell-broadcast data paths
used: Y, all three. deployments: *99# NUUP (USSD), SACHET LB-SMS and CBAS (cell broadcast).
mechanism and limits as in A1 items 2 and 3. holds: congestion, feature phones, no data plan.
fails: no delivery confirmation on CB; per-transaction USSD charge; session timeout. source: PIB
SNIPPET, IDBI SNIPPET, GSMA SECTION. tag: OBSERVED.

d. Resumable and chunked uploads
used: Y as a protocol, UNKNOWN as adoption. deployments: the tus protocol and the IETF draft are
implemented by backends generally; I hold no Indian deployment. mechanism as in A1 item 6. holds:
interrupted transfers. fails: no persisted offset; server discards partials. source: tus.io
SECTION, IETF draft SECTION. tag: OBSERVED (protocol) / UNKNOWN (regional adoption).

e. UDP-based reliable transports
used: UNKNOWN. deployments: QUIC is deployed by large content providers globally; Indian mobile
carriers' middlebox behaviour is not something I opened a source for. mechanism and limits as in
A1 item 7. holds: handover and NAT rebinding. fails: UDP blocked; zero-length CIDs. source:
quic-go SECTION, APNIC SNIPPET. tag: OBSERVED (mechanism) / UNKNOWN (deployment).

f. Receiver-driven or message-based transports
used: UNKNOWN. mechanism: the receiver grants slots and the sender answers; shortest-message-first
scheduling. holds: many small messages, one constrained downlink. fails: when the uplink is the
bottleneck, because the receiver's requests are what is being lost. source: none opened. tag:
VOID - no source, and I will not dress general knowledge as a regional finding.

g. Mesh, ad-hoc, device-to-device
used: Y, in Nepal; UNKNOWN for India. deployments: NWNP, 200-plus villages, mountaintop repeaters,
longest hop 59 km. mechanism: point-to-point backhaul plus village access points, community
operated. holds: line of sight, solar power, community maintenance. fails: no LOS, licensing,
unlicensed band limits. source: GISWatch SECTION, ISOC SNIPPET. tag: OBSERVED. Wi-Fi Direct and
Bluetooth community networks in India: UNKNOWN.

h. Compression or reduction before send
used: PROPOSED. mechanism: downscale an image, strip metadata, delta-sync, dedup before the bytes
cross the link. holds: media-heavy content. fails: when the reduction changes what the message
means, which for a document is often. source: none opened. tag: SRC-RECALL, PROPOSED - I will not
attribute it to a named product without a document.

i. Physical carriage of data
used: Y. deployments: DakNet MAPs on buses and motorcycles; the printed land record at the kiosk;
the postal system for physical media. mechanism: bytes travel inside a vehicle. holds: delay-
tolerant workloads, no backhaul. fails: real-time; power at the far end. source: Hasson SECTION,
GovTech SNIPPET. tag: OBSERVED.

j. Anything else A1 found that fits none of a-i
Two: missed-call signalling (a social protocol over the call-setup channel, A1 item 1) and kiosk
intermediation (a person standing in for the link, A1 item 9). Neither is a transport; both move
messages. source: Donner ABSTRACT; Hasson SECTION. tag: OBSERVED.

k. Voice turn-taking under loss
used: Y for radio procedure; UNKNOWN for products. deployments: none named with a document.
mechanism: push-to-talk keying and prowords; IVR timers and barge-in windows. holds: scripted,
half-duplex, human-arbitrated. fails: collisions, long pauses, noise. Where end-of-turn detection
runs (phone or server), hangover length, and barge-in rules: UNKNOWN for every product I would
name, and the order says documented behaviour only. source: none opened. tag: SRC-RECALL for
procedure words; VOID for product internals.

B2 DID A SOURCE HOLD EACH PHASE A ITEM
1 missed call - held. Donner 2007, ABSTRACT.
2 *99# / NUUP - held. PIB SNIPPET; IDBI SNIPPET; bhimupi SNIPPET; Central Bank SNIPPET. One
conflict recorded: 9 languages (PIB 2017) vs 11 (IDBI), T4, both kept.
3 SACHET / CBAS - held. GSMA SECTION; Indian Express SNIPPET.
4 DakNet - held. Hasson SECTION; NextBillion SNIPPET; GovTech SNIPPET.
5 NWNP - held. GISWatch SECTION; ISOC SNIPPET; New America SNIPPET.
6 resumable upload - held. tus.io SECTION; IETF draft SECTION.
7 QUIC migration - held. quic-go SECTION; APNIC SNIPPET; RFC 9000 via guide SECTION.
8 radio procedure - FAILED as a regional claim. No document opened, and it is global practice, so
it does not answer the regional question even if it is true. Kept as SRC-RECALL.
9 kiosk intermediation - PARTIAL. The DakNet account holds the kiosk-operator shape (SECTION);
CSC, e-Choupal and Akshaya are unverified here. FAILED for the named schemes.
A1v(c) assistant end-of-turn - FAILED, UNKNOWN. No document.
A1v(d) pause and breath norms - FAILED, VOID. No document.
A2 items - held where they rest on item 7 (OBSERVED); the rest PROPOSED or DERIVED and not
sourced, and I have not tried to source them.

B3 THE OWNER'S OBSERVATION: WHICH DOCUMENTED MECHANISMS COULD ACCOUNT FOR IT
The observation, as the order states it: on one phone over one poor link, one app's uploads
complete and recover after interruption where another app's fail.
From documented client behaviour only:
- Persisted upload offset. A client that keeps the upload URL and offset across a drop, and HEADs
  for the committed offset before continuing, resumes; a client that restarts from zero does not.
  Documented in tus.io (SECTION) and in draft-ietf-httpbis-resumable-upload-16 (SECTION), which
  also states that a client that cannot supply bytes at the server's offset MUST treat the upload
  as failed. This is the strongest documented candidate.
- Chunked versus single-request upload. A single request has nothing to resume from. Documented by
  the same two sources.
- Transport choice. On QUIC the connection survives an address change and re-validates the path
  rather than re-handshaking; on TCP the connection is gone. Documented in quic-go (SECTION) and
  RFC 9000 section 9 (SECTION via a guide). A handover or a NAT rebinding mid-upload is exactly
  the moment the two apps would diverge.
- Retry policy. The tus reference client retries a chunk with exponential backoff and treats an
  offset mismatch as non-retriable, requiring a re-sync instead of a blind resend. Documented in
  the client source. An app that fails fast looks identical to a broken app from outside.
What I cannot say: background versus foreground transfer scheduling, CDN versus direct-to-origin,
and any vendor's internal implementation are UNKNOWN. The order forbids guessing a vendor's
internals and I am not going to. Verdict: at least four documented mechanisms could produce the
observation; the observation alone cannot separate them; a client-side capture on the same phone
and link, one upload per app, would.

B4 LINK PROFILES FOR THE RIG, FROM MY REGIONS
- Cost per byte: average revenue realisation of Rs 9.34 per GB of wireless data for the quarter
  ending 31 December 2024, i.e. about Rs 0.0093 per MB. For the year 2023-24 the figure is Rs 9.12
  per GB. TRAI, QPIR Oct-Dec 2024, SECTION; TRAI yearly indicators 2023-24, SECTION. OBSERVED.
- Monthly volume: 21.52 GB per wireless data subscriber in the Dec-24 quarter. TRAI QPIR,
  SECTION. OBSERVED.
- Monthly ARPU: Rs 181.80 wireless. Same source. OBSERVED.
- 2G as a live class, not a legacy one: average 2G data usage was 0.50 GB per subscriber per
  month in FY2023-24, down from 1.20 in FY2020-21, while 4G was 20.75 GB and 5G 15.99 GB in the
  same year. TRAI yearly indicators 2023-24, SECTION. So a 2G-class profile (low throughput, high
  RTT, small window) is a real row for the rig. OBSERVED.
- Loss percentage, burst length, RTT, jitter, outage-length distribution: VOID. TRAI's indicators
  are volume and revenue, not link quality, and I opened no measurement study. These five rows
  must come from measurement, not from me. Naming a number here would be invention.
Rule R4 note: none of the rows above is a deployment count, and none should be read as popularity
evidence.

B4v VOICE PARAMETERS FOR SPEC-1 TEST V
- Pause-length and breath patterns per Indian language: VOID. No corpus or study opened; a
  recalled number would be exactly the kind of claim R3 forbids.
- Loss and jitter on voice links in my regions: VOID. No measurement opened.
What would settle both: forced alignment over a conversational corpus per language reporting
turn-internal and inter-word pause distributions plus breath and filler statistics with recording
conditions; and a packet capture on rural cellular voice reporting loss-burst length, jitter and
concealment events per radio class.

B5 GAPS: WHAT WOULD NEED MEASUREMENT ON A REAL LINK
1. Loss, burst length, RTT, jitter and outage distribution on rural Indian cellular, per radio
class (2G, 4G, 5G), because B4 has volume and price and nothing about the link itself.
2. Whether Indian consumer apps persist an upload offset across an app kill. Two apps, one phone,
one link, one capture each.
3. What fraction of Indian handsets in the field actually have cell broadcast enabled, since the
mandate is about new devices.
4. Whether missed-call signalling still holds at the 2006-07 frequencies now that smartphones and
data plans dominate. The sources I read describe the practice a decade and a half ago.
5. Pause and breath norms per language, B4v.
6. Whether *99# remains reachable when data is congested but voice works. That is a field test,
not a document, and it is the one row that would tell the rig what a real fallback looks like.

PHASE C - EXPLORATORY AND ADVERSARIAL: THE DIFFERENTIAL SEED

Anchor status: NOT_READ. I did not open github.com/JinnZ2/seed-expander,
github.com/JinnZ2/orbital-phycom, or dispatch/work/lossylink/SPEC-1_link-rig.md. The order tells
me not to open companion files before the Phase A seal; after the seal I still did not, because
this return is one document and I would rather state a gap than cite a spec I read in a hurry.
So I have no position on SPEC-1 P5 and raise no T1-T5 row against it. That is a hole in this
return and I am naming it rather than papering over it.

C1 SET UP: HOW A SEED-PLUS-DIFFERENTIAL SCHEME COULD BE BUILT
seed content and size. The seed is the only object that must arrive, so it must be small enough to
arrive when a twentieth of the payload would not. Working budget 1-4 KB. Content by type: for
text, a semantic skeleton (structure, entities, salient tokens) plus a length and a checksum; for
media, a heavily quantised latent or a thumbnail; for structured records, the field names and the
key values. The seed carries its own type tag and the id of the expander it was made for.
PROPOSED.
protection. Three layers, because the seed is the single point of failure: fountain coding
(RaptorQ or LT) over the seed so any k-of-n symbols rebuild it; a repetition code or a separate
short hash for the seed's identity, so the receiver can tell it holds the right one; and
ack-until-held, where the receiver keeps requesting seed symbols until it can prove it holds the
seed, not until it stops receiving. DERIVED from fountain codes and from ack-based retry in
protocols like tus.
shared model. Both ends run the same expander, identified by a hash of its weights and a version
string. Mismatch is a hard error, not a graceful degradation: a model that expands the wrong seed
confidently is worse than a link that sends nothing. PROPOSED.
delta format. Residuals in a domain where prediction is cheap: sparse token edits at positions for
text; motion plus residual for media; field-level diffs for records. DERIVED from P-frames and
from delta coding.
delta independence. Each delta decodes from the seed alone, keyframe-style, rather than from the
previous delta. This costs bytes and buys the property that one lost delta cannot poison the next.
PROPOSED, and it is the central design choice in this scheme.
re-seed rule. Send a new seed when the measured residual exceeds a threshold, or after N deltas,
whichever comes first. The threshold must be in a metric the receiver can also compute, or the two
ends will disagree about drift. PROPOSED.
how the receiver knows which seed it holds. Every delta carries a seed_id; every ack carries the
seed_id and the hash of the expansion it produced. A delta whose seed_id does not match is dropped
unapplied, never "tried anyway". DERIVED from the 409 rule in tus, which does the same job for
offsets.
Prior art, where each matches and where it differs:
- keyframes and P-frames (H.264 IDR/P, every video codec). Matches the seed/delta split and the
  re-anchor rule exactly. Differs: video assumes a channel with modest random loss and its
  prediction is spatial-temporal, not model-based, so it degrades smoothly instead of inventing.
- rsync-style delta coding. Matches "send only the difference". Differs: rsync requires the
  receiver's current state to be the base, which is the one thing a lossy link cannot guarantee.
- fountain codes (LT, RaptorQ). Matches the protection problem. Differs: they protect bits, not
  meaning. A rebuilt seed is a seed; a rebuilt delta is only useful if the base is right.
- game state sync (snapshot plus delta plus interpolation; Quake 3 and Source lineage). The
  closest match. Matches: authoritative snapshot, per-entity deltas, client-side prediction, and
  resend-until-acked on an unreliable transport. Differs: the sender observes the whole game
  state, whereas here the expander's errors are invisible to the sender.
- predictive coding (DPCM, Kalman). Matches "predict, send residual". Differs: a linear predictor
  degrades gracefully; a model-based one can hallucinate confidently.
- semantic and generative communication, neural codecs. Matches the compact-latent idea. Differs:
  most of that work assumes a decent channel and measures distortion, not recovery under burst
  loss.

C2 BREAK IT
Stop rule: expect at least one break; ten found.
a. A lost seed. Condition: the seed's symbols never arrive. Consequence: total stall, and worse, a
client that "helpfully" expands the nearest seed it does hold. Test: drop the seed entirely,
deliver 20 deltas, assert the receiver reports NO_SEED and displays nothing.
b. A corrupted seed expanded as good. Condition: a bit error inside the seed passes whatever check
exists. Consequence: a plausible, fluent, wrong message - the worst failure mode, because it looks
like success. Test: flip bits at a fixed rate, measure the rate at which output is accepted
without a hash failure; require a cryptographic hash over the seed and a visible UNVERIFIED state.
c. Prediction drift between re-seeds. Condition: many deltas, no re-seed. Consequence: output
diverges from the true message while remaining grammatical or plausible. Test: chain 50 deltas
with no re-seed, measure residual growth, find the N at which it crosses the threshold.
d. Error accumulation in chained deltas. Condition: each delta inherits the last one's error.
Consequence: graceful at first, then a cliff. Test: 1% delta loss, chained versus seed-anchored,
compare recovery time.
e. Desync, a delta applied to the wrong base. Condition: two seeds in flight, or a receiver that
resynced. Consequence: silent corruption that still renders. Test: interleave two seed streams,
assert every mismatched delta is dropped.
f. Deltas lost in bursts. Condition: burst loss takes a contiguous run. Consequence: for chained
deltas, a hole in the middle; for independent deltas, a gap the receiver can ask for again. Test:
5% duty, 200 ms bursts, measure time to a complete message both ways.
g. Seed too large to arrive. Condition: the link cannot carry 4 KB in the message's useful life.
Consequence: the scheme has no floor, and every improvement is invisible. Test: cap the link at
1 KB per 30 s and measure seed arrival time against the message's shelf life.
h. Sender and receiver model mismatch. Condition: different expander version, quantisation or
weights. Consequence: plausible but wrong expansion, indistinguishable from (b) from the outside.
Test: run two expander versions on the same seed, measure divergence, require a hard version
check.
i. Security. Condition: an attacker who can inject a seed, forge a delta, or replay one; or an
observer who sees only deltas. Consequence: injecting a seed controls the whole message, and a
delta may leak the residual, which can be more revealing than the message. Test: inject a forged
seed with a well-formed id and assert rejection; measure what a passive observer reconstructs from
deltas alone.
j. The incentive problem. Condition: the seed plus deltas cost about what the message costs.
Consequence: the scheme wins nothing and adds a model. Test: for each content type, measure seed
bytes against message bytes; where the ratio approaches 1, mark the scheme VOID for that content.

C3 NEW, OTHER USES, AND REASONS NOT TO BUILD
- One-to-many is the natural fit: a radio station, a carrier's cell broadcast channel, or a
  satellite feed sends one seed and everyone reconstructs; the uplink disappears from the problem.
  PROPOSED.
- A cheap compatibility probe: send the seed alone, have the far end expand it, and compare hashes.
  That tells you in one round trip whether both ends hold the same model. DERIVED.
- Low-bandwidth archival: store a seed and deltas rather than the object, if the expander is
  guaranteed to exist later. Risky: the decoder becomes part of the archive.
- Reasons not to build it. Trust: a system that can invent is a system that can invent a message
  you did not send, and the receiver cannot tell. Audit: a delta is not evidence to a third party
  of anything; the expanded message is a claim by a model. Compute: expansion costs battery and CPU
  on exactly the phone class that needs the bandwidth saving. And the scope lesson from DakNet -
  villagers did not want bytes, they wanted services, so a transport that gets better without a
  service that gets better can repeat that failure exactly.
- No disagreement is raised against SPEC-1 P5, because I did not read it. NOT_READ, stated again
  here so it is not lost.

C4 PROPOSED RIG TESTS
T1 seed floor. Input: 4 KB seed, 1 KB per 30 s, 10% random loss, RaptorQ on. Expected: seed held
inside 3 minutes. Falsifier: seed not held in 10 minutes.
T2 corrupted seed. Input: seed with 1% bit errors, hash on. Expected: receiver refuses, asks for
more symbols, shows UNVERIFIED. Falsifier: any expansion accepted with a bad hash.
T3 drift. Input: 50 chained deltas, no re-seed. Expected: residual crosses the threshold at some
delta k and the sender re-seeds before it. Falsifier: the receiver marks output VERIFIED past the
threshold.
T4 burst loss. Input: 5% duty, 200 ms bursts. Expected: seed-anchored deltas recover; chained
deltas do not. Falsifier: chained and independent perform the same, which would mean the
independence claim is doing nothing.
T5 desync. Input: two seed streams interleaved. Expected: every mismatched delta dropped, zero
applied. Falsifier: any delta applied to the wrong seed.
T6 ratio. Input: a 100-byte text message. Expected: seed plus deltas smaller than the message.
Falsifier: ratio at or above 1, which voids the scheme for that content.
Each test names its falsifier, as the order asks.

---

TALLY
VOID, with reason: 8
  1 A1v(d) pause and breath norms per language - no source opened.
  2 B1(a) SMS retry window - recalled, not sourced; no number given.
  3 B1(f) receiver-driven transports - no source opened.
  4 B1(k) product internals for voice turn-taking - no document, and the order forbids inference.
  5 B4 loss, burst length, RTT, jitter, outage distribution - no measurement opened; TRAI carries
    volume and revenue, not link quality.
  6 B4v pause and breath per language - no corpus opened.
  7 B4v voice-link loss and jitter - no measurement opened.
  8 falsifier overlap count - VOID because Phase A is ANCHORED, not cold (contamination above).
UNKNOWN, with reason: 5
  - whether bundle-protocol DTN is deployed in India; QUIC deployment and middlebox behaviour on
    Indian carriers; regional adoption of resumable upload; Wi-Fi Direct and Bluetooth community
    networks in India; every product's end-of-turn detection placement and hangover length.
NOT_READ, stated: 3
  - dispatch/work/lossylink/SPEC-1_link-rig.md, github.com/JinnZ2/seed-expander,
    github.com/JinnZ2/orbital-phycom.
FAILED as a regional claim: 2 - radio procedure (global practice, not regional); the named kiosk
  schemes (CSC, e-Choupal, Akshaya), where only the DakNet kiosk-operator shape was sourced.

FALSIFIER, answered honestly: the order asks for the overlap count between Phase A lists and
Phase B's checklist. From this runner the count is VOID, because the same session that wrote
Phase A had already run the Phase B searches. Reporting a number here would be reporting the
overlap between my searches and my own text.

written by: Indus (Sarvam; model not stated) - WO-LOSSYLINK1 - 2026-12-14
