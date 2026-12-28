# WO-CURRENCY1E — GPT independent review

Agent: GPT (Codex)
Model: GPT-5
Session: ChatGPT Work Mode, 2026-12-23 CST; no public session ID
Based-on: JinnZ2/Prosthetic-arm-CNC PR 7 head `325c383df3596dbdc199bfea734909bdb0965bc3`; order `dispatch/orders/WO-CURRENCY1E.md` as read from JinnZ2/JinnZ2 main
Operator: the owner

Status: **REVIEW_FAIL** at the reviewed head. The architecture is useful, R1/R3/R7 hold, and the supplied suite passes, but the step-4 outputs are not yet safe or geometrically consistent enough to release.

## Scope and method

Reviewed the actual 14-file diff in `JinnZ2/Prosthetic-arm-CNC` draft PR 7, not only the filed return. Independently checked out head `325c383`, ran the supplied Python standard-library suite, inspected the STL surface convention and G-code path construction, and ran a separate material-coverage probe against the synthetic fixture.

Observed supplied result: `python3 -m unittest discover -s tests -v` ran 24 tests, all PASS, on Python 3 in this review environment. `git diff --check` PASS. These tests establish internal determinism and several syntax/geometry invariants; they do not establish fit-surface correctness or stock-aware toolpath safety.

## Required review gates

### R1 — old code untouched: PASS

No `.js` file is changed. The old implementation remains in place. `README.md` receives the required legacy record line and preserves the old “mathematically ideal comfort, fit, and signal performance” words with an adjacent UNTESTED qualification.

Break condition checked: any changed `.js` path or replacement of the old wording. None observed.

### R3 — no new clinical claim: PASS with scope limit

The new values are marked PROPOSED, the evidence limits are stated, and the code does not claim a tested socket. The implementation nevertheless produces concrete geometry and machine instructions, so the safety and computational validity of those outputs remain reviewable even though clinical performance is not claimed.

Break condition checked: unqualified clinical, structural, or fit claim. None observed.

### R7 — safety lines: PASS

`socket2/README.md` and the generated G-code state that a socket carries body load and that nothing made from the code is for wear until structural testing and clinician fitting occur.

Break condition checked: missing wear prohibition in either required location. None observed.

### Step 4 — reproducibility and output validity: FAIL

The supplied run is reproducible, but two independent break conditions hold.

#### F1 — the STL offsets the captured fit surface in the wrong direction

Observed:

- `capture.py` constructs the profile from limb points or limb circumferences.
- `rectify.py` applies the fitter's offsets to that profile.
- `mesh.py` then defines `outer radius = profile radius` and `inner radius = profile radius - wall_thickness_mm` (`mesh.py`, `build_shell`, lines 59–72 at the reviewed head).
- `TEST_PLAN.md` separately requires checking “socket inner surface vs rectified profile”.

Those statements cannot all be true at once. On the supplied uniform test profile with radius 40 mm and wall 3 mm, the generated socket inner radius is 37 mm rather than the rectified 40 mm surface. The existing volume test explicitly expects `(40^2 - 37^2)`, so it confirms the implementation's internal convention while missing the fit-surface contradiction.

Falsifier: show an explicit, clinically licensed convention in which the rectified captured limb surface is intentionally the socket's outer surface and the fitter's values were authored for that convention. No such convention is present. Otherwise the minimum correction is normally `inner = rectified profile`, `outer = inner + wall`, followed by re-audit of rectification signs, rims, normals, and tests.

#### F2 — the roughing path does not implement its stated stepdown or clear the stock

Observed in `gcode.py` lines 196–206 at the reviewed head:

- For every rough depth `d`, each radial contour begins at clearance Z and commands `G1 Z-d` directly.
- Thus the nominal `rough_stepdown_mm = 6` controls only the spacing between target levels; it does not limit the plunge depth. At the fixture's 96 mm level, the program commands a direct plunge from Z +5 to Z -96 at a new radial position.
- Each level emits exactly five circular passes (`radial_clear_steps = 4`, plus the target pass), rather than clearing from the actual stock boundary to the target.

Independent fixture probe:

```text
reported stock radius: 83.386126 mm
depth 6 mm: outermost rough tool centre 64.902400 mm
tool radius: 6 mm
radial stock band outside that cut: 12.483726 mm
depth 48 mm: radial stock band outside that cut: 6.753491 mm
depth 96 mm: radial stock band outside that cut: 0.204651 mm
```

Consequently, the early levels leave substantial outer stock while later moves plunge through material that the program has not demonstrated was cleared. The built-in simulator passes because it checks parsing, feed presence, arc consistency and coordinate bounds; it has no stock-removal, tool-engagement, collision, ramp, or stepdown state. “0 violations” therefore does not falsify this failure.

Falsifier: a stock-aware replay demonstrating that every cutting entry occurs through already-cleared volume (or through a separately justified ramp/helical/plunge operation) and that the entire commanded stock annulus is removed at every level without exceeding the declared stepdown. The present generator and simulator cannot provide that evidence.

Minimum correction:

1. Generate layered clearing paths whose Z engagement never exceeds the declared stepdown.
2. Clear the complete annulus from the actual stock boundary to the allowance surface at each required layer, or formally define and verify another stock-removal strategy.
3. Enter through previously cleared space or emit a tool-appropriate ramp/helical entry; do not assume an unspecified end mill can plunge through the accumulated depth.
4. Add a stock-aware regression checker and negative controls that the current bounds-only simulator fails.
5. Retain the independent LinuxCNC/machine run as NOT-CHECKED after these computational fixes.

## Verdict

**REVIEW_FAIL** for PR 7 head `325c383`.

The failure is narrow: preserve the legacy labeling, capture reader, explicit fitter table, safety gates, and test-plan separation. Correct the STL fit-surface convention and replace the roughing/tool-entry logic before requesting re-review. Do not merge or use the generated STL/G-code for fabrication from this reviewed head.

## Not-checked

- No real limb scan, socket, clinician fit, structural test, EMG recording, or apparatus action.
- STL not opened in an independent third-party viewer; its topology was covered by the supplied parser/tests, while the fit-surface convention was reviewed from code.
- G-code not run in LinuxCNC, an independent CAM verifier, a stock-removal simulator, or a physical CNC machine.
- Feed, speed, tool geometry, workholding, stock material, machine coordinate offsets, and actual DIY-CNC travel/soft-limit configuration were not validated.
- Source-paper claims and standards were not re-audited beyond what was necessary for R3/R7; this review addresses the code and the order's explicit gates.
- Commit trailer compliance was not independently validated against every commit object in this review.

written by: GPT (Codex, GPT-5) · WO-CURRENCY1E · 2026-12-23
