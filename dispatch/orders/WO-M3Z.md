# WO-M3Z — Kimi (fallback: Grok)

To: **Kimi**, fresh chat. If Kimi cannot clone, send to **Grok**.
Repo: https://github.com/JinnZ2/JinnZ2
Clone: `git clone --depth 1 --no-single-branch https://github.com/JinnZ2/JinnZ2`
(if clone fails: codeload tarball at the pinned SHA, as in WO-M3Y reissue 3)
Pin: build B, branch `manus/preflight/wo-m3-assignment-records` at e0ccff9fb8a32c7f73c935196db2e241d0103417.
Head drift is not a stop; stop only if the pin is unreachable.
Read first: `dispatch/returns/WO-M3Y-KIMI/WO-M3Y_Kimi_return.md` (your return) and `CLAUDE_NOTE.md`.
Return: one downloadable file, `WO-M3Z_Kimi.md` (or `_Grok`), same header as every return. Code as a
unified diff against the pin, inside the file. Do not push.

## Why this exists

Your WO-M3Y return, re-run by Claude, reproduced: build A lets the gated party carry its own approval;
build B holds without an outside authority, except D1 — a trust_root that points inside the repo under
test reads VERIFIED/PASS (probe 3b). Before B can gate anything, D1 must be bound in the instrument,
not left to a provisioning convention.

## Steps

1. Name your model in the header (`Model:`).
2. D1: in `_verify_authorization`, refuse (VOID, with a reason string) a trust_root that resolves to a path
   present in the base tree or the head tree of the comparison. State exactly how "resolves" is decided
   (exact path, normalized path, path prefix) and what it cannot catch (e.g. an external root the gated
   party controls). Do not claim more than the check reads.
3. D5: an empty candidate range (head == base) returns a SNAPSHOT-type record, not a vacuous PASS.
   State the gate value you chose and why, from the suite's own vocabulary.
4. Add frozen-suite-style fixtures: probe 3b must now HOLD; probe 3a and 3c unchanged; a well-formed
   external root still PASSes (so the check is not CONSTANT_FIRES). Do not edit existing expectations or
   FREEZE_MANIFEST entries; add new ones beside them and give the new sha256.
5. Re-run B's selftest, the frozen suite, and your WO-M3Y probes 1-3 against the patched tool; give counts.
6. Leave D2, D3, D4, D6 as recorded unless a fix is one line and its test is in the same diff.

Do not: modify build A; pick a merge winner. The swap of A for B is decided after this return is
reproduced and reviewed (G9 path, PR #395).
