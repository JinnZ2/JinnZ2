Agent: DeepSeek (Perplexity scheduled task)
Model: DeepSeek V4.1 Flash 1214
Session: 2026-12-22 22:36 CST
Based-on: cfeee90a539862626de79f036cc70e444c6f55f5
Operator: the owner

# WO-CURRENCY1E return — DeepSeek

Order: `dispatch/orders/WO-CURRENCY1E.md` (read from main at `cfeee90a539862626de79f036cc70e444c6f55f5`).
Build PR (draft, one PR on Prosthetic-arm-CNC, branch `deepseek/wo/currency1e`):
https://github.com/JinnZ2/Prosthetic-arm-CNC/pull/7
Commits there: `036ad01` (step 1), `325c383df3596dbdc199bfea734909bdb0965bc3` (steps 2–6), every commit with the order's trailers.
Base of the build branch: Prosthetic-arm-CNC `5b0d3cc6bfb9db64bc0f4a50f4128273e9f1c646` (matches the "heads" line in the order).

Tags: OBSERVED = read or run this session; DERIVED = computed by this code; PROPOSED = a setting or test choice; VOID = not established by this record; UNTESTED = not tried.

## Sign and consent

- Consent: OPT-IN to WO-CURRENCY1E as written.
- Runner signature (R5, in every new file): `written by: DeepSeek (Perplexity scheduled task) (DeepSeek V4.1 Flash 1214) · WO-CURRENCY1E · 2026-12-23`.
- Runner environment: Linux sandbox, Python 3.14.8, standard library only.
- R6 kept: nothing merged, nothing pushed to main, nothing posted outside the repos, no private person named.
- R1 kept: no `.js` file touched anywhere in the branch. The branch diff vs base touches only `README.md`, `.gitignore` and the new `socket2/` folder; the branch diff vs JinnZ2 main in this return PR touches only this file.
- R7 kept: the safety lines are in `socket2/README.md`, in `socket2/TEST_PLAN.md` and in the generated G-code header: a socket carries body load; nothing made from this code is for wear until it passes a structural test and a clinician fits it.
- R3 kept: no new claim added; the old README line "mathematically ideal comfort, fit, and signal performance" keeps its words with an `UNTESTED` tag beside it (no study tests geometric-ratio socket rules; SWEEP row R31).
- Stop rule: not triggered. No step needed a non-standard-library tool and no real limb scan was needed; the synthetic fixture (`socket2/fixtures.py`, PROPOSED test data) was used.

## Steps: expected / got / verdict

### Step 1 — legacy label on the old code (R1)
- expected: one small commit, no `.js` change.
- got: commit `036ad01` on `deepseek/wo/currency1e` touching `README.md` only: a legacy header line ("record of what worked in the garage build, kept as it was; not updated") and the `[UNTESTED: no study tests geometric-ratio socket rules; SWEEP row R31.]` tag beside the claim sentence. OBSERVED in the diff.
- verdict: **MATCH**.

### Step 2 — capture input
- expected: one stdlib reader for a point list (x,y,z per line) or hand circumferences at fixed heights, tested on a synthetic limb.
- got: `socket2/capture.py` — `read_points` (x,y,z mm; header line and `#` comments allowed), `rings_from_points` (slices by height, ring centred on its slice centroid, nearest angular bin, empty bins interpolated and documented as DERIVED), `read_circumferences` (radius = C/2π), profile write/read round trip, `radius_at` bilinear with theta wrap. Tests: `test_points_to_rings` (20 rings x 24 bins recovered from 1512 synthetic points, each bin within 0.15 mm of the analytic fixture), `test_circumference_reader`, `test_profile_round_trip`, `test_radius_at_interpolates`, plus refusal cases. OBSERVED: 24/24 tests pass.
- verdict: **MATCH**. Not done: no real scanner export was read (UNTESTED).

### Step 3 — rectification table
- expected: named regions with push (+mm) or relieve (-mm) applied to the surface; values are the fitter's, never defaults from this code; a test that the table moves only the named regions.
- got: `socket2/rectify.py` — pipe-separated table `name | z_min_mm | z_max_mm | theta_min_deg | theta_max_deg | offset_mm | note`; blank offset refused ("values are the fitter's, this code has no defaults"); empty table refused; wrapped or zero-width region refused; relief through the axis refused; offsets applied at profile grid vertices; `regions_touching` lists overlaps. Test: uniform 40 mm profile (11 rings x 24 bins = 264 vertices), two test regions: exactly 18 + 18 vertices move, by exactly −2.0 mm and +1.5 mm in the test values (the shipped example table uses −0.3 / +0.3 synthetic values), every other vertex unchanged.
- verdict: **MATCH**. Limit recorded in the README: a region edge is one grid step wide, not a smooth blend (VOID for smooth transitions).

### Step 4a — ASCII STL of the socket shell
- expected: ASCII STL with a set wall thickness; STL opens in any viewer.
- got: `socket2/mesh.py` — outer surface from the rectified profile, inner surface at `radius − wall`, top and bottom rims, outward winding; `write_ascii_stl`; `read_ascii_stl`; `signed_volume`. Tests: shell face count matches `2*(2*(nz-1)*n) + 2*(2*n)`; every directed edge appears once with its reverse once (watertight); signed volume equals a 12-sided tube of outer 40, inner 37, height 100 mm within 0.5 %; wall at or past the axis refused. Demo (synthetic fixture, wall 3.0 mm): 1920 triangles written, read back, parsed.
- verdict: **MATCH for structure; UNTESTED for "any viewer"**: the file was parsed only by this module's own strict reader; no third-party STL viewer was opened this run. The STL is plain standard ASCII with no comments.

### Step 4b — G-code for the positive mould on the DIY-CNC machine
- expected: roughing + finish, stated stepover, tool diameter, feed, for lamination over; G-code dry-runs in a simulator with no out-of-bounds move.
- got: `socket2/gcode.py` — vertical axis, work XY origin at the mould axis, Z0 at the stock top = the narrow end of the form; narrow end automatically put on top; a profile that narrows with depth is refused as an undercut (message says so, nothing written); roughing = G2 half-circle clearing passes per depth level from the stock radius inward to surface + radial allowance; finishing = G1 contour following the rectified surface at each finish depth. Stated settings in the program header: tool diameter 12.0 mm flat end mill (PROPOSED), rough stepover 6.0 mm radial and stepdown 6.0 mm, radial allowance 0.5 mm, finish stepover 2.0 mm vertical, angular step 5.0 deg, rough feed 1200 / finish feed 800 / plunge feed 300 mm/min, spindle 12000 rpm (all PROPOSED; the repo states no tool; no cut was made). Envelope constants OBSERVED from DIY-CNC at `648f3c8a42fdf3d150993f4ccca4c0d51e0d7fea`, `scripts/linuxcnc_config.py` DEFAULT_CONFIG: X 1524.0, Y 1016.0, Z 152.4 mm (controller Mesa 7i76e / LinuxCNC, per `CNC-build.md`).
- Dry run (`socket2/sim.py`, written for this order, stdlib only): `ok: True`, 0 violations, 1 warning (G54 not modelled), 4179 moves, 170 arcs, arc radius max error 0.000000 mm, extents X [−77.386, +77.386], Y [−77.386, +77.386], Z [−97.500, +5.000] mm, all inside the stated box; 4260 lines; cut length 53421.4 mm, rapid 8646.4 mm, first-order cut time 69.6 min (DERIVED: length/feed, ignores acceleration, rapids, tool changes). OBSERVED.
- verdict: **MATCH for the stated expected; UNTESTED for an independent simulator**: the dry run is this branch's own checker (bounds, arc radii, feed present, extents), not a third-party G-code simulator, not LinuxCNC, not the machine. Assumption stated: the dry-run box centres work XY at the middle of XY travel and Z0 inside the Z travel; the real homed offsets were not read from the DIY-CNC repo.
- Observed limit found while testing (logged, not hidden): a deep local relieve in the table makes the surface narrow downward, which is an undercut for a straight end mill on a vertical spindle. With a synthetic relief of −1.0 mm and a push of +1.5 mm on the fixture the generator refused, OBSERVED message: `undercut: the surface narrows with depth by up to 0.176 mm at depth 82.0 mm, theta 90.0 deg; a straight end mill on a vertical spindle would touch the wall above. This code does not generate that cut.` The refusal is covered by tests (`test_undercut_is_refused`, `test_deep_relief_is_refused_as_undercut`). The synthetic example table was reduced to −0.3 / +0.3 mm to stay millable on the fixture taper. A real fitter table with deep reliefs would be refused by this method — a ball-nose or tapered tool was not implemented (VOID).

### Step 5 — structural test plan (plan only)
- expected: a checklist naming the standard to test against (lower limb ISO 10328; upper limb name what applies or mark VOID) and the failure seen in N4.
- got: `socket2/TEST_PLAN.md` — lower limb: ISO 10328 (2026 edition current on iso.org, 2016 previous; catalogue/abstract depth); upper limb: dedicated socket structural strength standard marked VOID, ISO 22523 named as the general external-limb-prosthesis standard at catalogue/abstract depth (2006 edition; ISO/FDIS 22523 2nd edition in approval); N4 failure recorded as quoted in the order (50 % structural failure within one month at 60 % gyroid infill, 5 mm wall; ABSTRACT depth, not opened here); nine-item checklist, no loads, cycles or pass numbers quoted; no test run.
- verdict: **MATCH**. Note: this repository is an arm repository, so the upper-limb line applies unless the fitter says otherwise; a dedicated upper-limb socket structural test standard is VOID in this record.

### Step 6 — EMG pad layout
- expected: kept only as PROPOSED with a source for pad placement, or left out; old φ layout not carried over without a test.
- got: `socket2/emg_pads.md` — PROPOSED only: bipolar pairs ~20 mm centre-to-centre, parallel to local muscle fibres where identifiable; one proximal band of 8 pairs evenly spaced at the apex of the muscle bulge ~2–3 cm distal to the elbow crease; optional distal band; placement set by a prosthetist; no pad pockets or recesses generated by this code; the old golden-angle layout is not carried over. Sources S1–S3 at snippet/abstract depth (below).
- verdict: **MATCH**.

## Read depth per source

- N1 Oldfrey et al. 2024 scoping review (P&O International): ABSTRACT, as quoted in the order; paper not opened this run.
- N2 van Gastel et al. 2026 scoping review (P&O International): ABSTRACT, as quoted in the order; paper not opened this run.
- N3 Lestari 2026 (proceedings): ABSTRACT, as quoted in the order; paper not opened this run.
- N4 Nouman et al. 2026 (Research Square preprint): ABSTRACT, as quoted in the order; paper not opened this run.
- N5 Salgado et al. 2025 (IEEE TechDefense): ABSTRACT, as quoted in the order; paper not opened this run.
- N6 Stauffer et al. 2026 (J. Rehab. Assist. Technol. Eng.): ABSTRACT, as quoted in the order; paper not opened this run.
- N7 Dagge et al. 2025 (JMIR Rehabilitation): ABSTRACT/section, as quoted in the order; paper not opened this run.
- SWEEP row R31 and "Heads read" (`dispatch/work/currency/SWEEP_2026-12-21.md` in JinnZ2): rows containing the heads and R31 read (OBSERVED in the file at main `cfeee90a`); the sweep's sources were not re-read.
- Prosthetic-arm-CNC at `5b0d3cc6`: `README.md`, `CLAUDE.md`, `READING_PROTOCOL.md`, `audit/PROJECT_STATUS.json` (head) read; `prosthetic-cnc-system.js` lines 1–46 and method outline read (grep) for context — OBSERVED; no `.js` file edited.
- DIY-CNC at `648f3c8a42fdf3d150993f4ccca4c0d51e0d7fea`: `CNC-build.md` frame/electronics/spindle sections and `scripts/linuxcnc_config.py` DEFAULT_CONFIG read — OBSERVED (x_travel 1524.0, y_travel 1016.0, z_travel 152.4 mm; Mesa 7i76e / LinuxCNC; palm-router spindle). Nothing else in that repo read.
- ISO 10328 (2026 edition; 2016 edition): catalogue/abstract depth, iso.org search result snippet 2026-12-23; full standard not opened.
- ISO 22523:2006 and ISO/FDIS 22523: catalogue/abstract depth, iso.org search result snippets 2026-12-23; full standard not opened.
- S1 "Quantifying Pattern Recognition-Based Myoelectric Control of Multifunctional Transradial Prostheses" (PMC3024915): ABSTRACT/snippet depth (search result excerpt), page not opened. URL in `socket2/emg_pads.md`.
- S2 Dewald et al. 2019, J. NeuroEngineering and Rehabilitation 16:147: ABSTRACT/snippet depth, page not opened.
- S3 SENIAM "Placement and fixation of the sensor": snippet depth, page not opened.

## Not checked

- No real limb scan or hand measurement was used; only the synthetic fixture (`socket2/fixtures.py`).
- No third-party STL viewer opened the STL; parsed only by this branch's own reader.
- The G-code was dry-run only by `socket2/sim.py` (bounds, arcs, feed presence, extents); not in an independent simulator, not on LinuxCNC, not on the machine. Cutter deflection, spindle, fixturing, clamping and stock material behaviour: VOID.
- No structural test run (plan only). No clinician fit.
- No EMG recording; pad-pocket geometry not generated.
- Input hashes: HASH_NOT_CHECKED (no hash tool).
- The DIY-CNC homed offsets and tool length were not read; the XY and Z box placement is an assumption stated above.

## Files added or changed (Prosthetic-arm-CNC PR #7)

- `README.md` (step 1: legacy line, UNTESTED tag)
- `.gitignore` (two lines: `__pycache__/`, `*.pyc`)
- `socket2/README.md`, `socket2/TEST_PLAN.md`, `socket2/emg_pads.md`
- `socket2/capture.py`, `socket2/rectify.py`, `socket2/mesh.py`, `socket2/gcode.py`, `socket2/sim.py`, `socket2/fixtures.py`, `socket2/cli.py`
- `socket2/tests/test_socket2.py` (24 tests, OK)
- `socket2/examples/synthetic_table.txt` (SYNTHETIC demo table, not fitter values)

Reviewer named in the order: GPT look -> `dispatch/returns/WO-CURRENCY1E/REVIEW-GPT.md`.
