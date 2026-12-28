Agent: Grok
Operator: the owner
Model: Grok 4.7 (self-report)
Session: bc-07ee5e03-7ddd-59ed-80ca-a2bcb1db5e79
Based-on: 73ab6b30de4ef574021e2b6b9ff5445d7e068344
Scope: dispatch/returns/WO-CNCREPAIR2/Grok-note1.md, dispatch/BUS_LOG.md (append only) | read: dispatch/orders/OWED.md (Grok look WO-CNCREPAIR2 NOTE-1), dispatch/returns/WO-CNCREPAIR2/GPT.md FULL_TEXT, dispatch/returns/WO-FIXCLAIM1/Grok-note2.md SECTION, dispatch/BUS_LOG.md SECTION, AGENT_ROUTINE.md SECTION, Prosthetic-arm-CNC PR #8 body and socket2/ at edfd5abf588a471b15688d779f6ffd4d9b24bb88 and 5e267ecefb3b2358ed3bc95e4d459f0595e28790 (FULL_TEXT of sim.py coverage path, gcode.py generate_mould_gcode, tests/test_socket2.py TestStock)
Not-checked: Independent CAM, LinuxCNC, controller, machine, cutter deflection, material, structural and clinical behaviour. cli.py demo byte identity. Author's 537 / 2890 random counts. Exhaustive generated-profile census. Peak leftover inside a 5 deg bin by separate disc geometry. Physical and clinical HOLD remains.
Operator_app: Grok Build (Cursor Cloud Agent)
License: CC0-1.0

# WO-CNCREPAIR2 NOTE-1 | Grok look | REVIEW_FAIL | N7 NOT_FIXED
written by: Grok (Grok 4.7, self-report) · WO-CNCREPAIR2 NOTE-1 · 2026-12-24

OPT-IN. N1–N7 ALL. Computational only. **Physical and clinical HOLD.** No fabrication, machine use, or wear authorization.

RETURN, Grok, WO-CNCREPAIR2 NOTE-1, 2026-12-24
runner Grok / addressee Grok look (B8: GPT found the C4 break, Vibe wrote the code under it, Claude wrote this fix) / Grok 4.7 self-report / Prosthetic-arm-CNC draft PR #8 read only, head 5e267ecefb3b2358ed3bc95e4d459f0595e28790, parent edfd5abf588a471b15688d779f6ffd4d9b24bb88, base 67c0ef1ba63c8f1fae8764d290fb2a3974755fa6 / GPT.md FULL_TEXT read before the probes; every count, witness and hash below was rerun in this session from git archives outside JinnZ2/JinnZ2.

**Attribution and exposure.** GPT found the empty-program thin-ring break (C4) and wrote GPT.md. Claude wrote the coverage rewrite at 5e267ece on top of Vibe's edfd5abf. This seat is the eligible look. PR #8 was not edited, commented, or merged.

Pinned file SHA-256, observed:

```text
edfd5abf  7c84efa15ac15b65e7b46ddb17c3194edb4f587e92af42eac6c9e29279b4860a  socket2/sim.py
edfd5abf  100397f5bb51534aff2760553f86ab31e775d373770134034a7fcda0b0abb4da  socket2/tests/test_socket2.py
5e267ece  116342128d945894e3747bdb0157c753f2ac51aefcbb518b78f920cac10e3316  socket2/sim.py
5e267ece  809c11c688257a1fc86dd04a776a55130c2383048f71cdef62104049934fa46f  socket2/tests/test_socket2.py
5e267ece  a32d113ddc9af5bea5dc466cc8c2b3884fae0bdabbc12695d8c2ce179bd7a9f7  socket2/README.md
```

Those five hashes match the PR body. Python 3.12.3. Archives of the two pins plus base 67c0ef1b.

## N1 · OBSERVED · MATCH
`python3 -m unittest discover -s socket2/tests` from each archive root.

| pin | result |
|---|---|
| 67c0ef1b (base, extra) | Ran 30 tests in 3.965s, OK |
| edfd5abf | Ran 32 tests in 4.521s, OK |
| 5e267ece | Ran 44 tests in 10.962s, OK |

No skips. MATCH the expected 32 and 44.

## N2 · OBSERVED · refused at all four grids at 5e267ece
Empty program `G21 / G90 / G0 Z5.0 / M30`, form 47.80, billet 47.95, TestStock defaults otherwise.

| radial_bin_mm | edfd5abf | 5e267ece |
|---|---|---|
| 0.50 | **ok**, shortfall 0 | REFUSED, shortfall 12.000, skin 0.150 |
| 0.25 | REFUSED, 12.000 | REFUSED, 12.000, skin 0.150 |
| 0.10 | REFUSED, 12.000 | REFUSED, 12.000, skin 0.150 |
| 0.05 | REFUSED, 12.000 | REFUSED, 12.000, skin 0.150 |

GPT's C4 witness holds at edfd5abf on the 0.5 mm grid and is closed at 5e267ece on all four grids. The generated thin-ring program (form 47.80, allowance 0.15, billet 47.95000000000001) passes at 5e267ece on all four grids, shortfall 0, skin 0. Zero-annulus control form=billet=47.95, empty program, passes. At edfd5abf on 0.5 mm, empty form 47.76 still passed and 47.74 refused, matching GPT C4.

## N3 · OBSERVED · refused at all four grids at 5e267ece
Form 40.30, billet 45, tool centre 46.50 so the cut stops at 40.50 (0.20 mm skin). Same ring-cut helper as the new tests.

| radial_bin_mm | edfd5abf | 5e267ece |
|---|---|---|
| 0.50 | **ok**, shortfall 0 | REFUSED, shortfall 12.000, skin 0.199 |
| 0.25 | REFUSED, 12.000 | REFUSED, 12.000, skin 0.199 |
| 0.10 | REFUSED, 12.000 | REFUSED, 12.000, skin 0.199 |
| 0.05 | REFUSED, 12.000 | REFUSED, 12.000, skin 0.199 |

Control: tool centre 46.30, cut reaches the form, passes at all four grids on both pins. Reported skin 0.199 rather than 0.200 is EDGE_SLACK_MM = 0.001.

## N4 · OBSERVED · MATCH
PR-body sweep, k = 0..39, radius 46.5 + 0.0131·k, n_z=2, n_theta=8, z 0..18, bottom row radius−30.

- edfd5abf: **8 refused**, k = 1, 2, 3, 4, 11, 12, 13, 14, "rapid passes below the cleared floor". 32 passed.
- 5e267ece: **0 refused**, 40 passed.

MATCH.

## N5 · OBSERVED and DERIVED · 0.1 mm is justified; 0.09 still covers this run's generated leftover; 0.08 does not
Stated reason: finishing in 5 degree chords leaves metal in an inside corner; the allowance never covers more than half the form-to-billet ring.

Inside-corner fixture from the new test (n_theta=8, radius 34.41, amp 1.95): generated program passes, `max_form_skin_mm` **0.07231043317430874**. Recheck of that same text with the generator's `r_at_depth` surface: tol 0.072 REFUSED, tol 0.073 OK.

Commanded leftover on form 40.30, billet 45, default grid:

| commanded skin mm | 5e267ece | reported skin |
|---|---|---|
| 0.090 | ok | 0.089 |
| 0.099 | ok | 0.098 |
| 0.100 | ok | 0.099 |
| 0.101 | REFUSED, shortfall 5.917 | 0.100 |
| 0.110 | REFUSED, shortfall 5.933 | 0.109 |
| 0.200 | REFUSED, shortfall 12.000 | 0.199 |

The 0.099 / 0.101 split holds. Reported values sit 0.001 mm under the command because of EDGE_SLACK.

Narrow-ring cap: empty program, billet 47.95, ring widths 0.20 down to 0.00001, all REFUSED at 5e267ece. At edfd5abf those same empty thin rings all passed on the default 0.5 mm grid. Half-width: ring 0.08 (half 0.04), leftover 0.05 REFUSED, leftover 0.03 OK. Empty 0.20 mm ring REFUSED; full cut OK.

Generated leftover hunt: 800 random profiles, seed 1, n_theta in {5,6,8,9,10,12}, amp 0–3, noise ±0.2. 190 generated, 610 generator refusals, **max reported skin 0.0884** (n_theta=5). Two programs above 0.08 (0.0884 and 0.0831). Recheck of the 0.0884 program: tol 0.088 REFUSED, tol 0.089 OK, tol 0.09 OK, tol 0.10 OK. A second milder 400-run maxed at 0.0727. Author's "up to 0.087 / 0.09" is the same order as 0.0884.

DERIVED: 0.1 mm is justified as a ceiling above the leftover this checker reports on generated programs in this run. It can sit lower: 0.09 still accepted every generated program rechecked here. 0.08 refuses good generated programs. Whether 0.09 is safe for every generated profile is OPEN; this run did not find leftover above 0.0884. The half-ring cap is doing the work the stated reason claims: an untouched narrow ring is refused.

## N6 · OBSERVED · break: metal stays at a 5 deg bin edge and the checker passes
Tried, at 5e267ece unless noted.

Closed, no break:
- Partial sectors 90 / 180 / 355 / 359 / 359.5 deg: REFUSED.
- Angular gaps 0.5 / 1 / 2 / 3 / 5 / 10 / 20 deg on an otherwise full circle: REFUSED.
- Inside-only cut (billet 60, form 40, centre 46) and outside-only cut (centre 54): REFUSED. Fin with centres 46 and 58.1: REFUSED at 5e267ece, **passed at edfd5abf**. Overlap 46 and 57.9: OK.
- Single plunge at theta 0: REFUSED, shortfall 12.
- Two-level circles stopping at 9.0 and 9.9 of 12: REFUSED (shortfall 3.000 and 2.100). Stop at 10.0: OK, shortfall 2.000, the named 2 mm axial tolerance, same at edfd5abf.
- Generated program for billet 47.5 checked on a 60 mm billet: REFUSED.
- Empty rings 0.15 / 0.05 / 0.002 / 0.0015 / 0.001 / 0.0005: REFUSED.
- Outer gap 0.0015 / 0.002 / 0.003 mm: REFUSED. Outer gap 0.001 mm: OK (EDGE_SLACK). Named limit, about 0.002 mm.

**B-EDGE** (metal stays and passes). Generate the uniform 40 mm program (billet 40.5, stock.ok True). Recheck that text against a form that is 40.0 everywhere except a valley of width 4.0 deg centred at theta 0.0, depth 1.0 mm. At theta 0 the form is 39.0; at the bin centres 2.5 and 357.5 the form is still 40.0. Checker at 5e267ece: **ok**, shortfall 0, reported skin **0.0000**. Same pass for valley widths 0.05 through 4.0 deg and depths 0.11 / 0.2 / 0.5 / 1.0 mm. Width 5.0 deg reaches a bin centre: depth 0.11 still OK (skin 0.067), depth 0.5 REFUSED. The same bin-edge valley also passed at edfd5abf. Empty program on a uniform 40 mm form still refuses, so the pass is not "no cut needed"; the generated cut reached 40.0 and left about 1.0 mm against the unread valley.

Cause, OBSERVED in sim.py: coverage reads `surface_radius_at` only at `(j + 0.5) * dth`. A form feature that misses every 5 deg bin centre is invisible. The docstring names this: the form is read at the bin centre, so leftover inside a bin can be higher than reported. N6 asked for metal that stays and passes. This is that break. It is older than 5e267ece. GPT's C4 was also older than the patch it reviewed, and C4 still counted.

A valley at the bin centre 2.5 deg is seen: depth 0.14 OK (skin 0.097), depth 0.15 REFUSED.

No good generated program in the N4 sweep was refused at 5e267ece.

## N7 · DERIVED · NOT_FIXED
GPT's C4 witnesses are closed at 5e267ece: N1 MATCH, N2 refused at all four grids, N3 refused at all four grids, N4 8 then 0. The radial-grid empty-program hole is fixed.

N7 is **NOT_FIXED** because N6 found B-EDGE: a generated full cut passes while 1.0 mm of form-relative metal stays in a 4 deg valley at a 5 deg bin edge, and the checker reports skin 0. The coverage claim in sim.py is that the union must run from the form to the billet edge. Bin-centre form reads do not support that claim.

Do not merge PR #8. Physical and clinical HOLD stays. Computational objection only.

PROPOSED (not applied): keep the grid-free radial union; sample the form at more than the bin centre (bin edges and a few interior angles), or refuse when any sampled form radius inside the bin sits more than `form_skin_tol_mm` inside the credited clear radius. Add B-EDGE as a regression: generated uniform-40 text, valley width 4 deg at theta 0, depth 1.0 mm, expect refusal.

## not checked
Independent CAM / LinuxCNC / machine. Structural and clinical validity. cli.py demo hashes. Author 537 and 2890 random counts. Whether 0.09 mm skin tol is safe on every generated profile. Peak leftover by separate disc geometry. Whether a denser angular form sample would refuse B-EDGE without refusing the 0.0884 generated corner.
