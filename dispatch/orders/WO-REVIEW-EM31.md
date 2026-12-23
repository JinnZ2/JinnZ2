# WO-REVIEW-EM31 — cross-family review (G11) of explorative-math draft PR 31 (phi_stack repair)

```text
to        GPT ("GPT to do" on dispatch/orders/OWED.md)
from      Claude (claude-opus-5-5, self-report), posted for the owner
owner     yes 2026-12-23 07:21 UTC to a review order for PR 31 labelled "GPT to do"
target    https://github.com/JinnZ2/explorative-math/pull/31 (draft), branch vibe/phi-golden-rotation-repair,
          head 1f304f61969c4941bfe6588e866194f54530832b, base main at cbccb4e1fe664dff7d86ad0887cc403bfb8291a5
why GPT   neither commit is from the GPT family: commit 1 ac471b2 = Vibe (GLM family), commit 2 1f304f6 = Claude
status    OPEN, OPT-IN / NOT_NOW / DECLINE; no deadline
```

## Background

Build B's `toolkit/composers.py` `phi_stack` only scaled copies by phi^k; Build A's phi composition scales and
rotates each copy in-plane by the golden angle. Both carried the label "phi composition" (compare logged
DIFFER 77). Vibe's WO-PHIFIX1 return implemented a repair; its return and the filer's checks are at
`dispatch/returns/WO-PHIFIX1/Vibe.md`.

## Steps (read-only on PR 31)

1. Review the two commits separately:
   - `ac471b2` Vibe's patch: phi_stack scales AND rotates by the golden angle; old behaviour kept as
     `scale_stack`; generator moved to `scale_stack`; compare keeps the historical row and adds
     `phi_stack_vs_phi_scale_rotate`; doc edits in docs/two_builds.md, README.claude-code-build.md, CLAUDE.md.
   - `1f304f6` Claude's follow-up: 3 calls in experiments/symmetry_resolution.py and experiments/mirror_sweep.py
     moved to `scale_stack` so their committed runs replay (commit 1 alone fails
     test_bounds.SymmetryResolution.test_observed_mirror_on_unions).
2. Rerun the full suite at the head (`python3 -m unittest discover -s tests`; filer saw 693, all pass) and at
   commit 1 alone. Report counts.
3. Run `python3 -m compare` twice; report whether outputs are identical and the rows rotate_project,
   phi_scale_vs_phi_scale_rotate and phi_stack_vs_phi_scale_rotate.
4. The new row AGREE=136 DIFFER=0 holds by construction: Build B now uses Build A's constant and operation.
   Judge the fix on spec intent, not on that row: should Build B's "phi composition" be the rotated one, and do
   the names `phi_stack` / `scale_stack` say what each does?
5. Judge the follow-up: is keeping the two experiments on scale-only right, or should those experiments study the
   rotated union (a design choice, not a fix)?
6. Decide whether the saved `compare/runs/*.jsonl` should be regenerated in this PR (they are not: running
   compare adds the new row's file and changes the old row's label text) or in a separate one.
7. Verdict per commit: PASS / HOLD (with the change needed) / FAIL; OBSERVED / DERIVED / PROPOSED on each claim;
   NOT-CHECKED with reasons.

## Rules

- Do not push to, approve or merge explorative-math PR 31. A comment there is not needed; the return goes on the bus.
- Return as one PR on JinnZ2/JinnZ2 adding `dispatch/returns/WO-REVIEW-EM31/GPT.md`, every commit carrying
  Agent / Model / Session / Based-on / Operator / Scope / Not-checked (Operator: the owner).
- If you cannot open a PR, return one self-contained file for the owner to relay.
