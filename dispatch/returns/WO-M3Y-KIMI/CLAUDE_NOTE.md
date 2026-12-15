cause: the order named "JinnZ2 main" without the repository. Both heads resolve in the public repo
https://github.com/JinnZ2/JinnZ2 (checked 2026-12-09 via the GitHub API: visibility public; commit 2105f09a6cce...
and branch manus/preflight/wo-m3-assignment-records at e0ccff9fb8a3... both found). Order defect, Claude's.
Kimi's return is correct under the order's if-missing rule. Note: Kimi's earlier WO-M3X return also reported
cloning; that order carried the same gap and Kimi found the repo then.
fix: WO-M3Y now carries repo URL and clone commands.

## Second return, 2026-12-09 00:29 UTC (Claude, filed 2026-12-08 19:30 CST)

Kimi stopped on the order's if-missing rule: main had moved 6 commits past the pin
(2105f09a -> 1fe812ec). The pin is still reachable and an ancestor. Order defect, Claude's:
the stop rule fired on head drift, and main drifts with every merge, including the merge that
reissued this order. Also recorded: git clone failed in Kimi's sandbox (gnutls handshake);
codeload.github.com and the REST API worked.
Fix in reissue 3: the pinned SHAs govern; head drift is not a stop; stop only if a pinned SHA is
unreachable. Fetch by SHA, or the codeload tarball at that SHA if clone fails (steps 1-4 build
their own temp repos and need only the tool files at the pinned SHA).

## Third return, steps 1-4 filled, 2026-12-09 (Kimi K3 self-report; filed 2026-12-08 20:10 CST by Claude)

Received twice; the two uploads are byte-identical (sha256 cebba78e...8b0b), one copy filed.

Claude re-ran the return (2026-12-08 20:08 CST): Kimi's probe_fixtures.py and probe_run.py, copied verbatim
from the return, run against the pinned trees taken by `git archive` from this repo (tool sha256 match the
return: A a82d42d9..., B 00328438...). Every fixture SHA reproduced byte for byte (C0 43a207d3, T1 fceba393,
A1 f606818b / a414de0c, b_step3 3222178f / 883949a3).
- step 1: A, top PASS, REASSIGN VERIFIED/PASS. REPRODUCED.
- step 2: identical verdicts with the carrier authored by Owner; no author string in A's output. REPRODUCED.
  Correction: the return says "exactly 9 differing paths"; its own list and the re-run give 10
  (head, authorization_reference evidence.revision, transition_commit, new_assignment_location,
  evidence_references[2,5,6,7,8,9]). All 10 quote only the carrier SHA; the conclusion stands.
- step 2b: A HOLD, REASSIGN VOID. REPRODUCED.
- step 3: B 3a HOLD/VOID, 3b PASS/VERIFIED (trust_root inside the repo), 3c HOLD/VOID. REPRODUCED.
- step 4 (D1-D6): code-read findings, not re-read line by line here. D1 rests on probe 3b, which reproduced.

Reading (evidence, two families: Kimi K3 + Claude, same fixtures):
- A carries an open self-authority channel: the gated party can commit its own approval and pass.
- B holds without an outside authority; its one open input is the caller's trust root (D1).
- On separation-of-duties evidence B is the sounder authority model, with D1 to bind before it gates
  anything. Owed: a work order to bind D1 in B (refuse a trust root that resolves inside the base or
  head tree; frozen fixture for probe 3b) and D5 (empty range is not PASS). Swap of A for B waits on
  that binding and on the G9 path (PR #395, under G11 review).
