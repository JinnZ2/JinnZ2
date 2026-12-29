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

