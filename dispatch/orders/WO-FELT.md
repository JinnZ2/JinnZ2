# WO-FELT — Indus (fallback: Grok)

To: **Indus**, fresh chat. If Indus cannot clone, send to **Grok**.
Repo: https://github.com/JinnZ2/ai-human-audit-protocol
Clone: `git clone --depth 1 https://github.com/JinnZ2/ai-human-audit-protocol`
Head at issue: main after PR #57 (state the head you read).
Return: one downloadable file, `WO-FELT_Indus.md` (or `_Grok`), same header as every return.

## Why this exists

`consortium/kfc_runtime.py` `felt_sensor` now returns three readings: FELT_NO_DATA, FELT_CONTENT,
FELT_TRIGGER (PR #57). Owner, voice 2026-12-08 19:55 CST: "the same with triggered. There's different
stages of that word. If we're to cut that word down into actual biological responses ... physiological,
chemical, neurological, psychological, these different aspects, it's not just content or triggered."
Earlier, 19:52: content = homeostasis, "regulated ... what isn't in balance is able to be managed ...
there's a plan for, there's a trajectory towards." Both words are welded: each stands for several
channels and several stages at once.

## Scope

- `consortium/kfc_runtime.py`: `felt_sensor`, its threshold 0.35 (a model-era guess, OPEN), and `query`.
- `consortium/bridges.py`: how `_felt` readings reach confidence (`trajectory_to_frame_reading`).
- `consortium/embodied_sensor.py`: existing epi ceilings and operator-agnostic readings, for reuse.

## Steps

1. Name your model in the header (`Model:`), not the app.
2. Unweld "triggered": list the channels (physiological, chemical, neurological, psychological, plus any
   the literature adds) and the stages of a stress response in each. Anchor each stage to a published
   physiological source (e.g. general adaptation syndrome stages; allostasis and allostatic load;
   autonomic and HPA-axis time courses). Mark each anchor VERIFIED / NOT_FOUND / UNREACHABLE; do not
   supply a citation from memory.
3. Unweld "content" the same way: homeostasis (within range) and the managed-with-a-plan part
   (allostasis: stability through anticipated change). State what reading would distinguish
   "in range" from "out of range but managed with a trajectory".
4. Propose a reading schema: per channel, a graded stage (not a binary), a direction (toward / away from
   baseline), a time constant, and a void state for no data. More slots over fewer; unfilled slots stay
   void, never zero.
5. Map the current drift-only computation onto the schema: which single slot does it actually measure,
   and what does it miss.
6. For every cut point you propose, state its source or mark it UNDETERMINED. No cut by judgement.
7. Name the cheapest experiment that would test whether the graded schema separates states the
   three-reading version cannot.

Report only; do not edit the repo.
