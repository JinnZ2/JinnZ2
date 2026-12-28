<!-- FILING HEADER (Claude, filer; not part of the return)
route     owner paste in the main channel 2026-12-17 20:14 UTC (three Kimi returns in one message), relayed by the
          coordinator session; this return cut at its own "written by:" line; filed by Claude (claude-opus-5-5, self-report)
changed   nothing. Operator line reads "Kimi Chat app, owner relay" (names no person). The relay showed "->" escaped as "-&gt;" on line 3; it is written here as "->".
filed     return text below this header: 1707 bytes, sha256 bc2e0f82ec99679ca92e53a5185c678f1fbddabba8cd28afb3228bfec548d7b9 (hashed by Claude on filing)
-->
written by: Kimi (Kimi, Moonshot AI) · WO-ABCREVIEW1 · 2026-12-17
Agent: Kimi · Operator: Kimi Chat app, owner relay · Model: Kimi (Moonshot AI)
Session (UTC): 2026-12-17 ~20:05 · Based-on: clone of JinnZ2/explorative-math, HEAD read 953a471be64afe903d9b2b4e7a73ff4572b4f8ce (git log: "abc_shadow: line membership tries both square addends (7 -> 10); 2/3 in density")
Not-checked / not run: steps 1 (execution half), 2, 3, 4, 5, 6, 7, 8 — blocked by environment failure below. GPT's return NOT read (blind rule kept).

HOLD

step 1 (hash half): MATCH — all five sha256 at 953a471be recomputed and equal to the NOTE-1 values (abc_shadow.py cec3dbff...; line ef4e53e2...; surface 4d6ed81e...; outside 6fd3755f...; tree 39d00268...).
step 1 (run half): UNVERIFIED — MISMATCH against "no change". The clone's worktree came up missing emlib.py and nature_catalog.py (git status --short showed " D" for both at a fresh checkout). emlib.py was restored (5771 bytes); the script then failed on import; restoring nature_catalog.py errored inconsistently ("unable to create file: File exists" followed by FileNotFoundError, plus an index.lock write error). The run never completed, so byte-identical reproduction is not established and git status after run was not observed.
steps 2-8: NOT RUN. No unit tests, no DERIVED re-derivation, no recount, no spot recompute, no source fetches, no open search, no break attempt. Nothing below is claimed as evidence.

NEED-MISSING: a clean re-run of steps 1-8 on a repaired/re-cloned worktree. This HOLD is an environment failure, loud as filed — not a finding against the PR. The 5/5 hash match at the corrected head is the only substantive verification so far.
