SPEC-3  iOS handoff map: where the system lets only one owner hold a resource, and what a user-space broker can change

written by: Claude (claude-opus-5-5, self-report) · WO-LOSSYLINK1 companion · 2026-12-14 · posted 2026-12-14 · CC0
tags: DOC = documented by Apple (SRC-RECALL: recalled from Apple developer docs/WWDC, not re-read today,
read depth NONE; a repo agent should open each and upgrade to SECTION) · INF = inferred · VOID = unknown.
status: PROPOSED map, to be checked on the device and against the docs.

## Serialization points
```
node                    who holds it                          one-owner rule                                  tag
audio session           AVAudioSession per app; system arbitrates  a non-mixable session interrupts others;   DOC
                                                              apps get interruption begin/end notices
                        phone call / CallKit                  call preempts all app audio                     DOC
                        Siri                                  Siri activation takes the audio route; app audio
                                                              ducks or pauses                                 DOC (behaviour) / INF (exact order)
voice assistant         Siri only system-wide                  no third-party hot-word listening in background;
                                                              mic use shows indicator; one Siri request at a time  DOC / INF
Siri → app              App Intents / SiriKit                 Siri routes one intent to one app; app runs it in
                                                              process or extension, may be asked to open the app;
                                                              extensions have memory/time limits                DOC / INF (limits values)
CarPlay                 CarPlay templates, entitlement by category (audio, communication, navigation, EV charging,
                        parking, food ordering, driving task, fueling)  app UI only via Apple templates;
                                                              messaging only through Siri                      DOC
                        navigation guidance                   one active guidance app at a time                 INF
foreground              the one visible app                   others suspended within seconds                   DOC
background time         beginBackgroundTask                   limited finish-up time (observed ~30 s)            DOC (limited) / INF (value)
                        BGTaskScheduler                       runs when the system decides, not on demand        DOC
network transfer        URLSession background session          out-of-process daemon keeps transfers going while
                                                              app is suspended or killed; system may defer
                                                              ("discretionary"); upload from file only          DOC
                        resumable upload (iOS 17+)            built into URLSession for servers speaking the
                                                              IETF resumable-upload draft                       DOC (WWDC23) / VOID (adoption by any given app)
network interface       default route                         one primary path; Wi-Fi Assist may move to cellular;
                                                              IP change kills plain TCP connections             DOC / INF
                        Multipath TCP                         available to apps (entitlement for some modes);
                                                              Apple uses it for Siri                            DOC
inter-app data          no shared bus across developers       only: share sheet, URL schemes / universal links,
                                                              Shortcuts, clipboard, Files/document providers;
                                                              app groups only within one developer             DOC
notifications           Focus / Driving                        system filters; apps cannot override             DOC
```

## What a user-space broker app (one app, owner-installed) could change
```
CAN   be the single entry point: target of share sheet + Shortcuts + Siri App Intent ("send this")
CAN   queue with store-and-forward; shortest-first ordering; survive kill via journal (SPEC-2)
CAN   upload continuously via its OWN URLSession background session, resumable, to a relay
      server or to a cloud store another app already reads (route: broker → resumable upload to
      a connected drive → the AI app reads it through its connector)                PROPOSED
CAN   reduce payload before send (down-scale, re-encode), record what was done
CAN   expose one Siri phrase per action so voice → broker is one hop                 DOC (App Intents) / INF (how well it holds while driving)
CANNOT change another app's network stack or upload code (one app's failing uploads stay failing inside that app)
CANNOT take the audio session or Siri routing order from the system; cannot keep mic open in background
       beyond audio background-mode rules
CANNOT add CarPlay UI outside its entitlement category
CANNOT run arbitrary code continuously in background; only system-managed transfers continue
CANNOT read another developer's app data directly
```

## Android contrast (owner's backup device runs code)
```
foreground service + wakelock keep a Python broker running            INF (Termux/Pydroid behaviour), test on device
WorkManager defers jobs to network-available                           DOC (Android docs, SRC-RECALL)
apps can register for share intents broadly; inter-app intents richer   DOC
→ the full SPEC-2 client + broker runs here first; iOS gets the native-URLSession variant later
```

## Open (measure on the device)
```
O1 which handoff fails in the owner's driving flow: Siri→app, audio interruption, or upload kill on app switch   VOID
O2 time to suspension after switching away, per app, on her iOS version                                         VOID
O3 whether the failing app's upload resumes or restarts after a break (log bytes on wire)                       VOID
O4 whether the app that succeeds compresses before upload (compare file size on wire vs original)              VOID
```
not checked: none of the DOC rows re-read today; iOS version on the owner's phone UNKNOWN.

## Part 5  voice turn-taking on a lossy link  (added 2026-12-14)
Context (owner's observation, OBSERVED by her instrument): AI voice cuts her off mid-thought when breath,
exertion or a pause reads as end-of-turn; with reception in and out, both sides talk over each other;
seen in GPT voice and Claude voice.

### How a turn gets ended
```
node                          mechanism                                                        tag
voice activity detection      frame classifier (energy / GMM e.g. WebRTC VAD, neural e.g. Silero)
                              marks each 10-30 ms frame speech / non-speech                     DOC (SRC-RECALL)
end-of-turn (endpointing)     non-speech run ≥ hangover threshold → turn ends; some APIs expose
                              silence_duration / prefix padding, e.g. OpenAI Realtime server VAD
                              (~500 ms default as recalled) and a "semantic" mode that waits on
                              unfinished sentences                                              DOC (SRC-RECALL) / VOID (values in the apps she used)
where it runs                 on the phone (before the network) or on the server (after it)    VOID per app; decides which failure she gets
packet loss concealment       Opus PLC / in-band FEC, WebRTC NetEQ fills gaps with stretched
                              or comfort-noise audio; DTX sends nothing during silence          DOC (SRC-RECALL)
barge-in                      user speech while AI talks → AI stops                              DOC (common API option) / VOID per app
```

### How loss turns into false silence (DERIVED from the rows above)
```
uplink, server-side VAD:  her frames lost/late → server sees no speech frames or concealment
                          noise → counts as silence → hangover expires → AI answers mid-thought
breath / exertion:        low-energy, noise-like → classed non-speech even with a perfect link
                          → short hangover ends the turn
downlink:                 AI audio arrives with gaps → sounds finished → she speaks → barge-in
                          stops the AI, or the late AI audio plays over her → overlap
DTX ambiguity:            "nothing received" can mean silence (DTX) or loss; a receiver that
                          does not track sequence numbers cannot tell them apart          INF
```

### Design: treat missing as UNKNOWN, not silence  (PROPOSED; tested by SPEC-1 Test V)
```
D1 sequence-aware endpointer   gap in sequence → UNKNOWN; silence timer pauses, does not run
D2 adaptive hangover           longer when jitter / loss bursts rise and for speakers with long pauses
D3 breath class                breath and exertion noise = holding the turn
D4 explicit cues               hold cue (word, tap, held button) and hand-back cue (procedure word
                               like radio "over", or release of push-to-talk); timer only as backstop
D5 half-duplex on bad link     when loss crosses a threshold, drop barge-in and run push-to-talk style
D6 audible state               short tone when the AI takes or releases the turn, so a gap is not read as an end
```

### What a broker can and cannot change here
```
CANNOT  change endpointing inside another vendor's voice app (thresholds run in their client or server)   DOC (no such API) / INF
CANNOT  hold the mic in background or take the audio route from Siri / calls (see audio rows above)       DOC
CAN     a voice front end the owner controls (own app or Android broker): records locally with sequence
        numbers, runs D1-D6, and sends finished turns as messages over SPEC-2 (store-and-forward voice:
        the turn is complete before it travels, so loss never cuts it)                                    PROPOSED
CAN     vendor APIs that expose VAD settings (e.g. silence duration, manual turn mode) let a builder set
        long hangover or push-to-talk for degraded links                                                   DOC (SRC-RECALL) / VOID per vendor
```

### Open
```
O5 where endpointing runs in the voice apps she used (phone vs server)                     VOID
O6 their hangover values and whether they track loss                                        VOID
O7 log one session: her pause lengths while working + link loss at the same time → feeds Test V    VOID
```
