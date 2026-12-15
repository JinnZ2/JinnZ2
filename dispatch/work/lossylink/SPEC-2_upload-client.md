SPEC-2  resumable upload client + minimal server  (stdlib Python; PHP server variant optional)

written by: Claude (claude-opus-5-5, self-report) · WO-LOSSYLINK1 companion · 2026-12-14 · posted 2026-12-14 · CC0
status: PROPOSED, nothing built. Return path: PR adding dispatch/work/lossylink/upload/ with the
seven trailer lines, or one zip.

## Flow
```
file ─► CHUNK (sha256 each) ─► MANIFEST ─► POST /manifest ─► server: "missing = [h3,h7,...]"
          │                                                       │
          └── journal.json on device (survives app kill)          ▼
                                   PUT /chunk/<h>  (idempotent, body hashed by server, 409 if mismatch)
                                          │ per-chunk ACK → journal marks h done
          break (outage, app switch, IP change, kill) ─► on wake: POST /manifest again → only missing
                                          ▼
                              POST /commit/<manifest_h> ─► server assembles, checks whole-file sha256
```
- No session, no connection state: any request can be the first after a break. Restart cost ≤ one chunk.
- Content addressing → duplicate chunks (same photo re-sent, re-try after crash) cost 0 bytes.

## Client (client.py)
```
chunking     fixed size, adaptive: start S0, halve after a break mid-chunk, double after N clean chunks
             (bounds S_min..S_max; values set from SPEC-1 C3 result, VOID until then)
             option: content-defined chunking (rolling hash) for files edited and re-sent
journal      JSON: {file_sha, size, chunks:[{h,off,len,acked}], manifest_h, server, created}
             written with write-temp + os.replace (atomic) after every ACK
retry        backoff with jitter; cap; resets on any successful request; never gives up silently:
             state PENDING / SENDING / WAITING_LINK / DONE / FAILED(reason) visible to the user
reduce       optional before chunking: image down-scale / re-encode (lossy, user's choice, recorded in manifest)
queue        many files; shortest-remaining-first (SPEC-1 P3 idea at app level) so a voice note or form
             is not stuck behind a video
link probe   tiny HEAD/ping before a chunk after a break; no chunk sent into a dead link
auth         bearer token in header; token never in URL or journal in clear text beyond device
```

## Server (server.py, http.server; or server.php)
```
POST /manifest        body {file_sha,size,chunk_hashes[]} → {manifest_h, missing[]}
PUT  /chunk/<h>       store at store/<h[:2]>/<h> if sha256(body)==h; 201 / 200 already / 409 mismatch
GET  /status/<mh>     {received, missing}
POST /commit/<mh>     assemble in order, verify file_sha, 200 + final path; idempotent
storage               plain files; garbage-collect uncommitted chunks after T days
needs                 an always-on host reachable from the phone (VPS, home server, a friend's box);
                      TLS from a reverse proxy (stdlib has ssl but certs are outside stdlib scope);
                      disk ≥ largest file × 2; no database
```

## Where it runs (DOCUMENTED vs INFERRED, see SPEC-3)
```
Android (Termux / Pydroid)   full: background with wakelock/foreground notification; survives app switch.  INFERRED, test on owner's backup Android
laptop / server              full
iOS Python apps              runs while app is in foreground; suspended shortly after backgrounding
                             (DOCUMENTED: iOS suspends background apps; beginBackgroundTask gives limited time).
                             Journal makes this safe (resume on next open) but not continuous.
iOS native                   continuous transfer needs URLSession background configuration (out-of-process,
                             survives suspension; uploads must be from a file). DOCUMENTED (Apple URLSession docs,
                             SRC-RECALL). iOS 17+: built-in resumable upload support in URLSession following the
                             IETF draft "Resumable Uploads for HTTP" (Apple WWDC23 session, SRC-RECALL) — a native
                             client could use THIS server protocol only if the server also speaks that draft (OPEN).
iOS Shortcuts                can call /manifest and PUT chunks via "Get Contents of URL"; foreground only. INFERRED
```

## Prior art to compare against (SRC-RECALL, read depth none yet)
```
tus.io open resumable-upload protocol · IETF httpbis draft "Resumable Uploads for HTTP" ·
S3 multipart upload · Google resumable upload API · rsync / content-defined chunking (LBFS, restic, borg)
```
Difference proposed here: content-addressed + stateless server + journal + shortest-first queue in one
small stdlib pair. Whether that beats tus on the owner's link class is a SPEC-1 run (P4 vs P1), not a claim.

## Tests
```
U1 kill mid-chunk, restart → no chunk sent twice beyond the broken one
U2 network switch (change server IP mid-run in test) → resumes
U3 corrupted chunk → 409, re-sent, file sha matches at commit
U4 same file twice → second upload sends 0 chunks
U5 run U1-U4 through SPEC-1 LINK profiles → bytes_wasted reported
```
not checked: no code; iOS behaviour from recall of Apple docs, not re-read today.
