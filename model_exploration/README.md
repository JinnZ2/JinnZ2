# model_exploration

Study material filed for model exploration and parallel work across model families.

Owner's words (2026-12-21, main channel): "We may want to file all These for Model exploration
and parallel works ( and to add provenance ) Then let's explore all"

Layout: one folder per pull date. Each folder keeps the same four parts so any reader,
human or model, finds them in the same place:

```
PULLS_AS_RECEIVED.md     the text exactly as it arrived, with who relayed it
VERIFICATION_LEDGER.md   each cited source checked at its own page; MATCH / MISMATCH / VOID
ledger.jsonl             the same checks, one JSON row per cited work
EXPLORATION.md           PROPOSED reading across the sections, every line tagged
tally.py, *.py           stdlib scripts that recompute counts or demonstrate a point
```

Rules carried from the ecosystem: VOID over guess; OBSERVED / DERIVED / PROPOSED tags;
pulled text is never corrected in place; disagreement with an earlier row is a new row or a
note, not an overwrite. Provenance trailers per AGENT_ROUTINE.md.

Folders:
- 2026-12-20_architecture-pulls/ — six pulls from another model (not named): hybrids, SSM, MoE,
  test-time memory, JEPA, diffusion LMs, HRM, geometric reasoning A-D, geometric algebra,
  sheaf/topological networks, RWKV-7 / xLSTM / BDH.
