# WO-FELT2 — GPT (fallback: Grok)

To: **GPT**, fresh chat. If GPT cannot clone, send to **Grok**.
Repo: https://github.com/JinnZ2/ai-human-audit-protocol
Clone: `git clone --depth 1 https://github.com/JinnZ2/ai-human-audit-protocol`
Head at issue: main after PR #59 (state the head you read).
Read first: JinnZ2/JinnZ2 `dispatch/returns/WO-FELT-INDUS/WO-FELT_Indus.md` (the schema, §4) and `CLAUDE_NOTE.md`.
Clone: `git clone --depth 1 https://github.com/JinnZ2/JinnZ2`
Return: one downloadable file, `WO-FELT2_GPT.md` (or `_Grok`), same header as every return.
The code goes in the return as full file text (new files) or a unified diff; do not push.

## Why this exists

The WO-FELT return (Indus) showed the drift-only felt_sensor gives the same reading to opposite states
(series B "out and back" and D "flat, off set-point" both read FELT_CONTENT 1.000) and ranks a clean
recovery (C) as the worst reading. Claude reproduced both on e0ab617. PR #59 fixed only the bridge
(unread no longer reads coherent; triggers per episode). The schema that separates B, C, D is not built.

## Steps

1. Name your model in the header (`Model:`), not the app.
2. Build `consortium/felt_reading.py`, stdlib only: the WO-FELT §4 records (StageLadder, ChannelReading,
   FeltReading), all six channels always present (absent channel = VOID record with a void_reason,
   never a missing row), epi and confidence ceilings taken from `consortium/embodied_sensor.py`
   (import, do not copy).
3. A reader `read_channel(series, setpoint, tau, k, ...)` that fills amplitude (signed, against the
   set-point), direction, setpoint_shift and range_state from a series. Every cut it needs that the
   return marks UNDETERMINED (k, reference intervals, cross-channel rule, overload duration) is an
   argument with no default; if not supplied, the slot is VOID with reason, not a guessed number.
4. Keep the three strings as a projection (`FeltReading.projection`, §4 last note) so every current caller
   of `felt_sensor` keeps working. Do not change `felt_sensor` itself.
5. Experiment E1 as a test file `tests/test_felt_reading.py`: the four constructed series A-D from the
   return's appendix A, one set-point (0) and the caller-supplied k stated in the test. Pass: four distinct
   (stage, direction, range_state) triples, C -> MANAGED, D -> ALLOSTATIC_STATE, B -> IN_RANGE with the
   excursion recorded. Also a null: two series the schema should NOT separate (same state, different
   sampling rate) must get the same triple.
6. Run the full suite (`python -m pytest -q tests`) and state the counts. Name anything you could not run.
7. State what E1 does not prove (the series are constructed; no organism was read).

Do not: pick the cortisol peak window; set k or any reference interval by judgement; edit the 0.35 cut.
