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
