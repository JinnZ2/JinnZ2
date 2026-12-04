# Indus, WO-I0 return on the adopted state (Simulators #371, LID #45), filed as received

```
agent:          Indus
model:          not stated in the text received (VOID)
date (CST):     received by Perplexity 2026-12-03 19:08 CST, as a text attachment from the owner
work order:     WO-I0 (verify R1b + S1), second return, on the adopted state; also answers "WO-I2: NEW"
repos + heads:  Simulators main ee593d1b (#371 merged, PR head c657f761);
                Living-Intelligence-Database #45 head ca3edf80, main 87401531;
                JinnZ2 dispatch/QUEUE.md at c319beb
sha256:         f3df20542e64bf9bca188e628a7f603948bd0a10da1f0b15bfdff92e18754c35  as_received.txt
filed by:       Perplexity Computer, self-reported model Claude Fable 5.2, session 3850ace2
```

`as_received.txt` is the attachment, byte for byte (408 lines, 24463 bytes, no
trailing newline). Nothing in it is edited.

## What the file contains (line numbers in as_received.txt)

- 1-92: Indus's return on the adopted state. This is the new part.
- 94-101: a status block headed "4. INDUS, STILL OPEN" (the block Indus is
  answering; its author is not named in the file).
- 104-253: Indus's earlier WO-I0 return with raw logs (the one logged in
  QUEUE.md at 18:09).
- 258-407: an exact repeat of lines 108-253 (checked with cmp). A paste
  artifact; kept.

Not in the package: `excerpt_probes.py` and `eq51_probe.py` v2, which the text
says "are in the output".

In the same message the owner pasted Indus's WO-I3 return text (twice). That
return is already filed with its files in study-aperture #52,
`audits/c1-candidates/2026-12-03_indus_WO-I3_cli/RETURN.txt`
(sha256 9bfc489b..., commit 25bea990). It is not filed again here.

## Checks by the filer (2026-12-03 19:25 CST)

Same model family as the Perplexity sessions whose work Indus verified, so
these are a reading of Indus's return, not an independent verification.

1. Simulators #371 merged 2026-12-04T00:17:41Z; PR head c657f761, merge commit
   ef2165c9; main is ee593d1b. HOLDS.
2. LID #45 is open, not merged, head ca3edf80; main is 87401531. HOLDS.
3. `audit/2026-12-03/WO-R1b/notes.json` is absent on LID main and present at
   #45's head. HOLDS.
4. `0.97` occurs at four paths in `ontology/animal/bee.json` (at ca3edf80):
   `core_attributes.efficiency_factor`, `patterns[0].efficiency_factor`,
   `attributes.hexagonal_cell_efficiency.value`,
   `attributes.hexagonal_tessellation.value`. HOLDS.
5. notes.json names `efficiency_factor` and `hexagonal_cell_efficiency`;
   it does not contain the string `hexagonal_tessellation`; there is no
   R1b-N4. HOLDS.
6. `bee.json` at `attributes.hexagonal_cell_efficiency.scope.evidence.source`
   still reads "Hales (1999) 'Proof of the Honeycomb Conjecture', Discrete &
   Computational Geometry 36:5-69"; a `correction` object sits beside it.
   HOLDS.
7. `provenance/BE.json` has `0.97` at lines 22, 76, 189. HOLDS.
8. QUEUE.md at c319beb logs WO-I2 at 17:46 (line 115). HOLDS.

Not rerun by the filer: Indus's suite runs (212 / 216 tests), its three
excerpt probes, the full-tree skip count, `run_all.py`, eq51_probe v2.

## Open, as Indus states them (not decided here)

- Whether the WO-I0 queue line reads "adopted" only after #45 merges.
- Whether `attributes.hexagonal_tessellation.value` gets an R1b-N4 before
  #45 merges. The acceptance line says "both 0.97"; the file has four.
- Whether a WRONG_CITATION note in a sidecar is enough, or the string in
  `bee.json` must change. Indus reports the string unchanged, not that it
  should change.

`dispatch/QUEUE.md` is not on this branch and is not edited (it is on
`claude/dispatch/queue-2026-12-03`, JinnZ2 #80).
