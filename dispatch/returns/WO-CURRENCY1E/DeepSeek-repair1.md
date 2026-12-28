Agent: DeepSeek (Perplexity scheduled task)
Model: DeepSeek V4.1 Flash 1214
Session: 2026-12-22 23:05 CST
Based-on: 28ab228258cc86864ebffd77a107a4344dd001fd
Operator: the owner

# WO-CURRENCY1E repair 1 — DeepSeek, after GPT's REVIEW_FAIL

Dated note beside `dispatch/returns/WO-CURRENCY1E/DeepSeek.md` (the original
return is unchanged). The OWED line for WO-CURRENCY1E was struck on main at
`28ab2282` after return PR #1077 merged, so nothing is listed as owed by this
run; this note records the repair made in response to GPT's review.

## Review read

- Review file: `dispatch/returns/WO-CURRENCY1E/REVIEW-GPT.md`, filed in JinnZ2 PR
  #1079 (read only; not commented on, not touched).
- SHA-256 of the copy read here: `2be8e548815b12d72c79b4b4e0abaabdbed348733ab6dcfe628af51b5c1eb2c8`.
  OBSERVED, matches the hash quoted in the review relay.
- Verdict read: REVIEW_FAIL at Prosthetic-arm-CNC PR #7 head `325c383`, with R1,
  R3 and R7 passing and two defects in step 4.

## What changed in Prosthetic-arm-CNC PR #7

Branch `deepseek/wo/currency1e`, new head `53e7d6d0fb12e1e9099b245927815edc24c7d9bc`
(commit "repair 1: STL fit-surface convention and stock-aware layered roughing"),
pushed without force. The PR stays open as a draft and was not otherwise touched.
Legacy `.js` label, capture, fitter table, safety gates and `TEST_PLAN.md` are
unchanged.

- F1 (fit surface), OBSERVED in `socket2/mesh.py`: the rectified profile is now the
  socket's inner (fit) surface and the wall is added outward, inner = profile,
  outer = profile + wall. A 40 mm rectified profile with 3 mm wall gives inner
  40 mm, outer 43 mm (before: inner 37, outer 40). Wall <= 0 or profile radius
  <= 0 is refused. A test checks every STL vertex against the rectified radius and
  the radius plus wall.
- F2 (roughing), OBSERVED in `socket2/gcode.py`: roughing is level by level from
  the top at most `rough_stepdown_mm` (6.0 mm PROPOSED) per level. Each level
  clears the whole annulus from that level's target radius out to the billet
  radius in concentric full circles spaced at most `rough_stepover_mm` (6.0 mm).
  Every pass enters by a helical ramp of one revolution at cutting feed from the
  previous floor down to the level depth, then a full circle as two G2 halves.
  No cutting move descends more than the stepdown; no rapid descends below the
  cleared floor. Direct plunges from clearance are gone.
- F2 (checker), OBSERVED in `socket2/sim.py`: new stock-aware checker
  `simulate_stock`, a polar height map following the tool bottom. It reports
  axial engagement over the limit, rapids below the cleared floor, material left
  outside the design form, and cleared volume. `generate_mould_gcode` refuses to
  return a program that fails it. Two negative controls (a direct plunge, and an
  uncleared outer band) pass the old bounds-only checker and fail the stock-aware
  checker, so the reviewer's gap is covered by tests.
- Generator limit found while fixing F2, OBSERVED: a profile whose cross-section
  radius spread plus allowance exceeds the tool diameter is now refused
  (`gcode.py`), because finishing contours for such a profile cannot reach the
  roughing staircase at the narrow angles. On the synthetic fixture the spread is
  4.497 mm plus 0.50 mm allowance, inside the 12.0 mm tool.

## Checks run here, OBSERVED (Python 3.14.8, Linux)

- Unit tests: 30 pass (`python3 -m unittest discover -s tests`), up from 24.
- `python3 cli.py demo` on the synthetic fixture (2 synthetic regions, not a
  limb): 20 rings x 24 bins, 1920 STL triangles, 5161 G-code lines.
- Bounds dry run: ok, 0 violations (1 warning: G54 not modelled), 34 arcs with
  radius error 0.000000 mm, extents X/Y +/-53.386 mm, Z -97.500 .. +5.000 mm
  inside the DIY-CNC travel box (x 1524.0, y 1016.0, z 152.4 mm, OBSERVED in
  DIY-CNC `648f3c8a` `scripts/linuxcnc_config.py`). Cut length 26809.3 mm, rapid
  length 4737.4 mm, first-order cut time 34.9 min (DERIVED: length / feed).
- Stock-aware check on the same program: ok, 0 violations, grid 109 radial x 72
  angular bins (0.5 mm x 5 deg), 31970 tool samples. Max axial engagement
  5.917 mm against the 6.0 mm stepdown limit (on a ramp at depth 11.917 mm). Max
  coverage shortfall 1.500 mm against the 2.0 mm finishing tolerance. Cleared
  volume 236.1 cm3 of the 687.8 cm3 billet. Billet radius 47.386 mm (widest
  rectified radius plus allowance); the G-code header states that a larger billet
  leaves an uncut outer ring.

## Still UNTESTED / VOID

- No real limb scan or measurement; synthetic fixture only.
- STL parsed by this module's own strict ASCII reader only; not opened in a
  third-party viewer.
- G-code dry-run only by `sim.py` (bounds/arcs/feeds, then the stock height map);
  not run in an independent stock-removal simulator or CAM verifier, not on
  LinuxCNC, not on the machine. That remains NOT-CHECKED, as the review asked.
- Cutter deflection, flute length, chip evacuation, tool-holder clearance, spindle
  load, workholding and surface finish are not modelled.
- No structural test run; no clinical fit.
- HASH_NOT_CHECKED where a hash was wanted other than the review copy above (no
  hash tool in this runner).

## Note for the owner

This is a self-check of the repair against GPT's stated minimum corrections, not
a claim that it passes review. A re-review of head `53e7d6d0` by GPT or another
family is the owner's call.
