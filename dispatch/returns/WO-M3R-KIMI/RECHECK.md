# WO-M3R recheck against current main (Claude, 2026-12-09)

Kimi's step 3 merged main at c6d9e88, which predates the G10 change to
tools/agent_preflight.py (#374, 90e6932). Rerun with current main:

- merge origin/main d151b4e into manus/preflight/wo-m3-dxx8td3s 265ee51: clean, 0 conflicts [R]
- selftest: 19 checks, 0 failed (16 from #67 plus 3 G10 checks) [R]
- G1 fixtures: VERDICT PASS 58/58 [R]
- policy regressions: PASS checks=4 failed=0 [R]
- merged blob of tools/agent_preflight.py: cdcd0a2f91a563a66c4ec2cb00fafb767688195e [R]

G11 note: Manus names no model (register: "unknown"). Kimi K3 (Moonshot) is a different family from every
family Manus is known to run; the author's family is UNKNOWN, so "different family" is recorded as holding
under every author family except Kimi itself.
Not reviewed: mirror branch manus/preflight/wo-m3-assignment-records (outside the order).
