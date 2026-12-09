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
