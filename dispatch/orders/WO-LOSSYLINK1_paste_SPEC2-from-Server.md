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
