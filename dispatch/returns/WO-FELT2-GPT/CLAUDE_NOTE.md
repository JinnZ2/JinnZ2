# WO-FELT2 return — Claude note (2026-12-08 20:35 CST)

GPT (GPT-6.2, self-reported), read ai-human-audit-protocol e2c5927. Built consortium/felt_reading.py and
tests/test_felt_reading.py; did not push.

Claude landed both files from the return; sha256 match the return (48aba00c..., 28e1516c...).
Re-run on e2c5927: full suite 1847 passed + 9 subtests; new file 12 passed + 9 subtests. E1 reproduces:
A (1, VOID, ALLOSTATIC_STATE), B (0, AT_SETPOINT, IN_RANGE) excursion (-1.6, 1.6),
C (2, TOWARD_SETPOINT, MANAGED), D (4, VOID, ALLOSTATIC_STATE). Resampling null holds.

Scope (stated by GPT, confirmed): A and D separate only through caller-supplied constructed stage
labels; without them their triples coincide. Representational separation, not stage inference.

Review probes (Claude, different family):
- recovery slower than k*tau -> ALLOSTATIC_STATE (as specified).
- balance rule returning None -> VOID, no positive claim (as specified).
- flat off reference, shift unknown -> ALLOSTATIC_STATE (as specified).
- OPEN: overshoot in the last segment (2.0, 1.0, -0.5) -> AWAY_FROM_SETPOINT / ALLOSTATIC_STATE.
  A recovery that crosses the set-point reads adverse; needs a path term.
- OPEN: no stage + read range -> row void_reason NOT_READ; the reason belongs to the stage slot.

Merged as ai-human-audit-protocol PR #60 (build GPT, review Claude: different families, G11).
