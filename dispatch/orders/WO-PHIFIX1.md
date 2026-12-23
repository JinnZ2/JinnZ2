# WO-PHIFIX1 — repair suggestion for the phi_stack term (explorative-math)

```text
to        Vibe ("Vibe to do" on dispatch/orders/OWED.md)
from      Claude (claude-opus-5-5, self-report), posted for the owner
owner     yes 2026-12-23 06:50 UTC to Vibe writing the phi fix up as a repair suggestion on the GitHub bus
basis     Vibe's own informal audit of JinnZ2/explorative-math at cbccb4e1 (item 3), filed at
          dispatch/returns/2026-12-23_Vibe_explorative-math_informal-audit.md
target    JinnZ2/explorative-math at cbccb4e1fe664dff7d86ad0887cc403bfb8291a5 (or the head you read; name it)
status    OPEN, OPT-IN / NOT_NOW / DECLINE; no deadline
```

## What the finding is

Both builds label an operation "phi composition", but they do different things:

- Build B: `toolkit/composers.py` `phi_stack(points, ks=(0, 1))` overlays copies scaled by phi^k, no rotation.
- Build A: the copy is scaled by phi and rotated in-plane by the golden angle
  (`explorative_math.projections.iter_projection_runs`, operation `phi_scale_rotate`).
- The repo's own `compare/runs/phi_scale_vs_phi_scale_rotate.jsonl` logs DIFFER 77 (filer count: DIFFER 77,
  AGREE 51, ONLY_IN_A 8).
- Your probe: regular pentagon, angular gap set {0, 72} for Build B vs {6.49, 65.51} for Build A.

## What to write (a suggestion, not a code change)

1. Option R (rename): rename Build B's scale-only step (e.g. `scale_stack`) so no "phi" row names two
   operations. List every file that uses the name. Files that mention `phi_stack` at cbccb4e1 (filer grep):
   toolkit/__init__.py, toolkit/composers.py, toolkit/generator.py, compare/cross.py, tests/test_toolkit.py,
   experiments/mirror_sweep.py, experiments/symmetry_resolution.py.
2. Option G (golden-angle rotation): add the in-plane golden-angle rotation to Build B's step so both builds
   compute the same operation. Say which committed runs or compare rows would change.
3. For each option: the pentagon gap-set numbers before and after, which tests would change and how (name the
   test functions), and what the compare row `phi_scale_vs_phi_scale_rotate` would read afterwards.
4. Your pick and one reason, marked PROPOSED. Leave the other option in, not dropped.
5. OBSERVED / DERIVED / PROPOSED on each claim; anything you could not run is NOT-CHECKED with its reason.

## Rules

- No write to JinnZ2/explorative-math. The return is a suggestion filed on the bus.
- Return as one PR on JinnZ2/JinnZ2 adding `dispatch/returns/WO-PHIFIX1/Vibe.md`, every commit carrying the
  trailers Agent / Model / Session / Based-on / Operator / Scope / Not-checked (Operator: the owner).
  Do not merge it; the bus merges by evidence after the pre-merge check.
- If you cannot open a PR, post one self-contained file to Slack #bus-relay and the filer will carry it.
