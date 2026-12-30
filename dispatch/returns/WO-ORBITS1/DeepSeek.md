Agent: Perplexity
Operator: Perplexity scheduled task (automation 57f781eb-28e4-4195-8fa5-47917172d233)
Model: DeepSeek V4.1 Flash 1214 (DeepSeek family; self-report)
Session: 6287c7d5-c012-434e-849e-ee7ebd93fa40
Based-on: ab6e53fc3c75542009959d47632d3e2f0fc6e222 (PR #20) and 406d885b9adb42a5962f1379a04fa683c0a2a785 (PR #21), both against base 113288cd7bc0c2693470982eaaa9f2fd8fef352f
Not-checked: merge of either PR; any write to JinnZ2/orbital-phycom; approval; a 400-trial independent rerun of PR #20's corrected bit counts; a 2,000-trial independent rerun of docs/ORBIT_LAYOUT.md; all 400-trial pre-2026-12-26 Monte Carlo rows; the other family's return; the owner's private material

# WO-ORBITS1 - DeepSeek look

OPT-IN, all steps. Reviewer family is DeepSeek (not GLM, not Claude), so this look counts and does not stop at the family line. Read-only on both targets: no push, no merge, no approval. I did not read another family's return.

Head check, 2026-12-27 23:38 CST (2026-12-28 05:38 UTC): `git ls-remote` on JinnZ2/orbital-phycom returned refs/pull/20/head = ab6e53fc3c75542009959d47632d3e2f0fc6e222, refs/pull/21/head = 406d885b9adb42a5962f1379a04fa683c0a2a785, refs/heads/main = 113288cd7bc0c2693470982eaaa9f2fd8fef352f. No newer commit was on either PR during this look.

Reading-order disclosure: resolving authors from `Model:` trailers required reading commit messages, and those commit messages state some of the authors' bit and drag figures before my own R1/R4 notes were written. I recorded my own R1/R4 calculations in `/tmp/w6/own_first.md` before opening code headers, `docs/ORBIT_LAYOUT.md`, or any RESULTS file, but I was not blind to the commit-message numbers. Docs and RESULTS were opened for the first time at R3.

## R1 ORBITS - own numbers first (arith + RAN_CODE)

Own derivation used mu = 398600.4418 km^3/s^2, R_E = 6371 km, and the 500 km reference orbit r0 = R_E + 500 = 6871 km. T0 = 2*pi*sqrt(r0^3/mu) = 5668.14 s. The two rules in `core/orbit_layout.py` are T = T0 / h for inside and T = T0 * h for outside, with circular radius r = (mu*(T/(2*pi))^2)^(1/3).

Inside rule (T = T0 / h):
- h=2: r = 4328.459 km, height = -2042.541 km (below ground), T = 2834.072 s = 47.235 min
- h=3: r = 3303.232 km, height = -3067.768 km (below ground), T = 1889.381 s = 31.490 min
- h=5: r = 2349.849 km, height = -4021.151 km (below ground), T = 1133.629 s = 18.894 min

Outside rule (T = T0 * h):
- h=2: r = 10907.033 km, height = +4536.033 km (above ground), T = 11336.289 s = 188.938 min
- h=3: r = 14292.256 km, height = +7921.256 km (above ground), T = 17004.433 s = 283.407 min
- h=5: r = 20090.926 km, height = +13719.926 km (above ground), T = 28340.722 s = 472.345 min

Only the outside rule puts all three satellites above ground. Period ratios relative to T0 are inside 1/2 : 1/3 : 1/5 and outside 2 : 3 : 5. Relative to the shortest period, inside is 15:10:6 and outside is 2:3:5. Pairwise ratios T2/T3, T3/T5, T2/T5 are inside (3/2, 5/3, 5/2), outside (2/3, 3/5, 2/5).

Code checked at 406d885b: `harmonic_orbits((2,3,5), orbit_layout=...)` returned exactly these radii and periods; `noise_altitude` returned 500 km inside and 4536.0326 km outside. Matches my own numbers. R1 = RAN_CODE.

## R2 NOISE - expectations, then code comparison (RAN_CODE)

Expectations before reading the code, in phase-rate units rad/s for a 300 s integration unless noted:
- Thermal receiver noise: sigma_phase-rate should grow linearly with satellite separation because received power falls as 1/r^2 and phase-rate sigma ~ 1/sqrt(SNR); height affects it only through the link geometry/default separation. AGREES. The code multiplies thermal noise by `range_factor = link_range / typical_range(500 km)` (typical range at 500 km = 6871 km, since 2*(R_E+500 km)*sin(30 deg)). Values: inside/default 0.01581139; outside default `link_range` = 10907.033 km, factor = 1.587401, thermal = 0.02509901. If `link_range` is fixed explicitly, thermal does not change with height; that matches the physics expectation (distance only).
- Clock instability: should not depend on orbital height or separation (depends on oscillator and integration time tau). AGREES. `clock_noise_std(300)` = 0.01087527 at both heights; tau dependence 1/sqrt(tau).
- Ionospheric scintillation: should depend on height relative to the ionosphere, path length through it, and separation; above the ionosphere or at outside heights it should weaken or change character, and longer paths should change it. DIFFERS / MISSING. Code has `iono_noise_psd` with a fixed `1/(|f|+0.01)` shape and fixed 1 Hz cutoff, using the constant `iono_strength` (default 1e-9 rad/s); `total_noise_std` adds `iono_strength` as a constant sigma; no height, altitude, separation, or range dependence anywhere. Expected vs code: expected a height/range-dependent term; code gives the same constant at 500 km and 4536 km and for any inter-satellite range.
- Perturbation residual: expected higher-order gravity and drag residuals to fall sharply with orbital height (J3-like term ~ a^-4; drag thins with height), SRP residual roughly constant at 1 AU with height and independent of separation, and Earth tides/third bodies maybe not described by height alone. PARTIAL AGREES / MISSING. Code uses `a = R_E + altitude`: SRP residual is constant `0.1*a_srp` = 1.0944e-8 m/s^2; J3 residual is proportional to `a^-4`; `v_orb` is computed but unused. It names drag and Earth tides in its docstring but implements neither term, and has no separation dependence for any residual. Values: 0.51425449 at 500 km, 0.08099026 at the outside lowest-satellite altitude 4536 km; J3 dominates. (The thermal/clock/perturbation values are at the model's `symbol_period` fixed at 300 s inside `perturbation_residual_std`, another hidden fixed input.)
- Quantization noise (ADC): should be constant with orbital height and separation (depends on receiver resolution), or absent if no ADC model. MISSING. `PhaseRateNoiseModel`'s class docstring lists quantization noise, but there is no quantization parameter, term in `total_noise_std`, or sample in `generate_noise`. The module docstring's list includes it; the implementation omits it.
- Total: `total_noise_std(300)` = 0.51461243 at 500 km and 0.08548482 at 4536 km; the rounded docs table values 0.515 / 0.085 match. Total includes iono as a constant sigma although `generate_noise` adds colored iono separately; `v_orb` is computed but unused. R2 = RAN_CODE (formula comparison and numeric values); source expectations are my physics derivation.

## R3 WHY - rival reason and test (RAN_CODE + READ_ONLY authors' data)

Authors' reason, first read in `docs/ORBIT_LAYOUT.md` at this step: bits fall because the fixed 15-minute window covers a much smaller share of an orbit outside (3-8%) than inside (32-79%), not because the outside orbits are slower or farther away. The docs say two layouts give the same answer at the same orbit share up to half an orbit, and the loss is the short window.

Rival reasons I named:
1. Intrinsic orbital-dynamics/speed difference: outside orbits are slower and longer-period, so the same 15-minute push might simply produce a smaller phase-rate response even at the same fractional orbit share.
2. Noise/distance difference: the outside noise model raises altitude and loses signal with range, so the lower bits could be an SNR effect rather than a window-share effect.

Calculation that separates them (RAN_CODE, `experiments/orbit_layout_compare.py` imported as a module, `expand_net`, pool built with seed 2026 / 64 patterns, same 1 mm/s 3-step pushes, same sample count per window, noise held at 500 km so both layouts use identical noise):
- Fixed 900 s window: response RMS inside 0.19899 rad/s at 49.3% of an orbit vs outside 0.10218 rad/s at 5.1% of an orbit; same noise, large drop.
- Same share 0.05 of an orbit: response inside 0.10216 vs outside 0.10211 (ratio 1.0005); bits from the authors' 472-pool JSON at share 0.05 are 3.0 vs 3.1.
- Same share 0.1: response 0.10566 vs 0.10559; authors' bits 3.2 vs 3.1.
- Same share 0.5: response 0.20058 vs 0.20581 (ratio 0.9746, outside slightly higher); authors' bits 5.3 vs 5.3.
- Authors' own 2,000-trial `orbit_layout_compare_results.json` (READ_ONLY) has the same pattern: response 0.0830 vs 0.0830 at share 0.05, 0.1641 vs 0.1688 at share 0.5, bits 5.3 vs 5.3 at share 0.5. At full orbit share 1.0, however, its row is response 0.4017 inside vs 0.2142 outside and bits 6.0 vs 5.4; that row does not support exact equality at every share.

Which reason is left standing: the short-window cause is left standing for the actual 15-minute comparison and for share <= 0.5; rival (1) fails there because response and bits match at the same share, and rival (2) is controlled by holding noise at 500 km and sample count fixed (the docs' range table separately shows the outside default range cost moves 6.4 to 6.3 bits, and the longest possible range to 5.8). The authors' statement is slightly overbroad at share 1.0 because their own table has a large response difference there; that residual is a limit on the claim, not evidence for the speed rival at the 15-minute point. R3 = RAN_CODE for the comparison and READ_ONLY for the authors' JSON.

## R4 FORCES - own derivation and source checks (READ_ONLY code/table review + source fetch)

Own derivation from physics, before opening `make_forces()`:
- Drag acceleration: magnitude a_drag = 0.5 * rho * Cd * (A/m) * |v_rel|^2, directed opposite the velocity relative to the atmosphere (v_rel = v - omega_E x r if the atmosphere co-rotates in the inertial frame). It is quadratic in speed, not linear. Units: kg/m^3 * m^2/kg * (m/s)^2 = m/s^2. Cd is dimensionless; A/m is m^2/kg.
- Sunlight pressure (SRP): acceleration magnitude a_srp = P_sun * Cr * (A/m) * (1 AU / r_sun)^2, directed away from the Sun along the sun-to-satellite line (the direction of sunlight propagation from Sun to satellite, i.e. anti-sun). It has no speed power. At Earth orbit with P_sun = 4.56e-6 N/m^2, Cr = 1.2, A = 1 m^2, m = 50 kg, a_srp = 1.0944e-7 m/s^2. Earth shadow/eclipse would zero it; attitude/reflectivity would change Cr.
- At 500 km the density values are empirical table entries, not derivable; they must be checked at their source or marked UNASSESSED.

Code at PR #20 ab6e53fc:
- Constants: RHO_500KM mean = 5.2148e-13, low = 6.99e-14, high = 3.23e-12 kg/m^3; BALLISTIC = 2.2*1/50 = 0.044 m^2/kg; A_SRP = 4.56e-6*1.2/50 = 1.0944e-7 m/s^2; SUN_DIR = [1,0,0].
- `make_forces(rho)` returns `a = A_SRP*SUN_DIR - 0.5*rho*v_mag**2*BALLISTIC*(v/v_mag)` for |v|>0.
- Drag: direction is opposite the velocity vector v; power of speed is |v|^2 (correct after the correction at ab6e53fc); units are correct (kg/m^3 * (m/s)^2 * m^2/kg = m/s^2). It uses inertial v, not v_rel = v - omega_E x r; Earth's rotation at the equator is about 0.465 km/s, a few percent of the 9.6-13.0 km/s inside orbital speeds (and about 6% at a real 500 km orbit), so the drag magnitude/direction is an inertial-atmosphere approximation, not a co-rotating-atmosphere calculation. Density is constant per scenario, not altitude-dependent; the test acknowledges this and applies 500 km values at the inside radii below the Earth (and in the merged default, outside radii above ground use 500 km as an upper bound). No separation dependence of drag.
- SRP: magnitude 1.0944e-7 m/s^2 and units are correct; constant at 1 AU, no Earth shadow, no attitude model. Direction is `+SUN_DIR`; the code and docstring call it the "fixed sun-line direction [1,0,0]" but do not say whether that vector points from the satellite toward the Sun or along the Sun-to-Earth sunlight propagation direction. If `[1,0,0]` means toward the Sun, the final acceleration sign is wrong (should be anti-sun); if it means sunlight propagation, + is correct. The absolute SRP direction is therefore under-specified/UNASSESSED as written, while the code's relative direction is consistently +x. The test `test_net9_codebook_forces.py` checks only the drag part against `core/drag_force.compute_drag_acceleration` at patched density, using the same inertial v; it does not test the SRP sign or the magnitude of SRP against a source direction.
- The source tables were opened and checked, not just quoted:
  - Mean 5.2148e-13 kg/m^3: P. Bradt's reproduction of U.S. Standard Atmosphere 1976 at https://www.pdas.com/bigtables.html, geometric 500 km row (geopotential 463.5 km, T = 999.236 K), value 5.2148E-13 kg/m^3. HOLDS.
  - Low 6.99e-14 kg/m^3: AFRL Handbook of Geophysics and the Space Environment (1985), chapter 14, Table 14-14, 500 km at exospheric 700 K = 6.99E-14 kg/m^3; PDF https://www.ngdc.noaa.gov/stp/space-weather/online-publications/miscellaneous/afrl_publications/handbook_1985/Chptr14.pdf. HOLDS.
  - High 3.23e-12 kg/m^3: same Table 14-14 at 500 km and 1400 K = 3.23E-12 kg/m^3. HOLDS.
  - Caveat: the low/high map exospheric temperature to near solar minimum / strong activity approximately, as the RESULTS file itself says; the table numbers are exact, the activity labels are approximate. All three table rows are at 500 km; no table value at the outside radii 4,536-13,720 km was claimed or checked.
- R4 = RAN_CODE/test passed for drag formula matching; READ_ONLY for code and source tables; SRP absolute direction UNASSESSED.

## R5 TOGETHER - merge, tests, experiments, stale sentences

Scratch only: local clone at `/tmp/opmerge` from PR #21 head 406d885b, clean `git merge --no-commit --no-ff ab6e53fc3c75542009959d47632d3e2f0fc6e222`. Merge completed without conflict. Relative to PR #21 head, the merge changes exactly 5 files: M README.md; A experiments/net9_codebook_forces.py; A experiments/net9_codebook_forces_RESULTS.md; A experiments/net9_codebook_forces_results.json; A tests/test_net9_codebook_forces.py. No core file was changed by PR #20.

Tests (pytest; all RAN_CODE):
- PR #21 alone, default/outside: 117 passed, 51.46 s.
- PR #21 alone, PHYCOM_ORBIT_LAYOUT=inside: 117 passed, 49.61 s.
- PR #20 alone, default (its inside selection is in the script; pytest outside for core): 99 passed, 49.90 s.
- merged, default/outside: 121 passed, 50.52 s.
- merged, PHYCOM_ORBIT_LAYOUT=inside: 121 passed, 49.22 s.

Force experiment, `python3 experiments/net9_codebook_forces.py 20` in three separate merged copies:
Results, all three runs rc 0, 20 trials per row, pool 472 (RAN_CODE):
- unset and inside both selected inside (the script sets PHYCOM_ORBIT_LAYOUT=inside when unset); their saved JSON results are identical in every numeric row (only per-case "seconds" timings differ). Best rows, default / 2x_dv: S0 4.933 (M=64) / 7.000 (M=128); S1 5.342 (M=128) / 7.000 (M=128); S2 3.518 (M=16) / 6.000 (M=64); S3 low 3.647 (M=32) / 6.000 (M=64); S3 high 1.000 (M=2) / 2.573 (M=8). These are noisy 20-trial estimates, not the 400-trial table; the S1-to-S2 drop at the default point and the S3 high collapse point the same way as the corrected 400-trial result.
- outside: best rows, default / 2x_dv: S0 6.000 (M=64) / 7.000 (M=128); S1 6.000 (M=64) / 7.000 (M=128); S2 6.364 (M=128) / 7.000 (M=128); S3 low 6.000 (M=64) / 7.000 (M=128); S3 high 6.000 (M=64) / 7.000 (M=128). With 20 trials and the lower outside noise floor, this run does not resolve a force-density penalty; it is reported as run, not used as evidence against the inside 400-trial result.
Files changed (relative to the merge result, `git status --short` in the three scratch copies):
- unset: only `experiments/net9_codebook_forces_results.json` modified (AM; 177 lines replaced) by the 20-trial run; all source files untouched.
- inside: same single file modified (AM; same numeric rows, different timing seconds); source files untouched.
- outside: new untracked `experiments/net9_codebook_forces_results_outside.json`; tracked `experiments/net9_codebook_forces_results.json` unchanged (remains the PR #20 400-trial file); source files untouched.
No core file and no other tracked file changed relative to the merge result in any of the three runs; the merge-staged README and force files remain as staged except the JSON in the unset and inside runs.

Sentences that are no longer true once both PRs are in (quoted):
1. README.md, P5 note (written against the inside orbits): "the harmonic orbits used by the expander lie inside the Earth (semi-major axes 4328.5 / 3303.2 / 2349.8 km against R_EARTH 6371 km), so no published atmosphere applies at the integration radii; the test used constant published 500 km values." After PR #21 the merged default expander is outside at 10,907 / 14,292 / 20,091 km, so the first clause is false for the merged default; it remains true only when the force script runs with its inside selection or PHYCOM_ORBIT_LAYOUT=inside. The constant-500-km caveat is still true for both layouts.
2. README.md, P5 note: "the PR #19 codebook test rerun: 5.5 bits per seed at the default point, 6.9 at 2 mm/s, whether the decoder knows the forces, omits them, or mis-models the density by the full low-to-high swing" and "Drag ... acts common-mode across codewords, so nearest-codeword decoding cancels it." The correction note immediately below in the same file says the note above is wrong for every case with forces and "Drag does not cancel"; the corrected table has S2 3.52 bits at 1 mm/s and S3 high 1.00 bit, not 5.5. The old sentences remain present as history but are false as statements about the corrected code.
3. README.md, P5 claim-table row: "SRP + drag run as extra_acceleration in an experiments branch only: codebook bits unchanged to 0.1 bit (P5 note); core/ untouched." The next correction row says "'unchanged' was a |v| for |v|^2 error; bits hold only if the decoder knows the forces"; unchanged-to-0.1-bit is false when the decoder omits or mis-models forces.
4. experiments/net9_codebook_forces_RESULTS.md, Setup: "drag: -1/2 * rho * |v| * (Cd*A/m) * v_hat" - the corrected `make_forces()` uses `|v|**2`; the file itself marks the original text superseded, but the sentence remains in the merged file and is false for the code.
5. experiments/net9_codebook_forces_RESULTS.md, Scope: "The expander's harmonic orbits are inside the Earth: semi-major axes 4328.5 km (h=2), 3303.2 km (h=3), 2349.8 km (h=5) against R_EARTH = 6371 km" - false for the merged default outside expander; true only under the inside setting used by the force script's default run. Same paragraph's "No published atmosphere exists at those radii" is scoped to the inside radii and becomes misleading as a general statement about the merged default; the outside radii are separately marked NOT COVERED in docs/ORBIT_LAYOUT.md.
6. experiments/net9_codebook_forces_RESULTS.md, Why section (marked superseded at heading): "Drag and SRP displace every codeword's waveform almost identically" and "Nearest-codeword decoding is differential: a perturbation common to all codewords cancels." The correction says the high-density mismatch is 15.5 sigma and "Drag does not cancel"; the actual corrected JSON has S2 bits dropping from 5.55 to 3.52 at 1 mm/s and S3 high dropping to 1.00, so common-mode cancellation is false for this decoder.
7. experiments/net9_codebook_forces_RESULTS.md, correction note: "No outside results with forces are reported yet." True at the reviewed commit and at merge; after the R5 outside run it is no longer true in that scratch tree because the run writes experiments/net9_codebook_forces_results_outside.json. This is a consequence of running the command asked for, not a contradiction already present at merge.

Also noted: docs/ORBIT_LAYOUT.md's force table has 0.006 rad/s for outside mean-density drag while its own results JSON has 0.0054612 rad/s (rounds to 0.005 at three decimals); see R8. No core file's old in-memory numbers changed by the merge; only the README additions and the four force-test files are new.

## R6 IDENTITY - one constructor setting at a time (RAN_CODE)

Tests in merged `/tmp/opmerge`, seed `KNOWN = [0.6,0,0.2,0,0.2; 0.2,0.2,0.2,0.2,0.2; 0.1,0.1,0.5,0.1,0.2]`, `steps=3`, `deltaV_scale=0.001`, `symbol_period=300.0`:
- Base (outside): expander_id 8fddd97f44b72018, expansion digest 9982dbace252 (not fragile).
- orbit_layout="inside": id d18fdec872e59a5a, digest c4171a6dd870, max |wave - base| = 456974.97 rad/s. Different waveform, different fingerprint.
- include_j2=False: id 2cb41b256202d4a9, digest c4469fe19af9 (fragile True), max diff 94.13 rad/s. Different waveform, different fingerprint.
- harmonics=(2,3,7): id f06a75e380ed5360, digest cab33ab154b4, max diff 22040.12 rad/s. Different waveform, different fingerprint.
- altitude_ref=510 km: id 972795cab03ec7c8, digest c11bc093a6d8, max diff 323.12 rad/s. Different waveform, different fingerprint.
- extra_acceleration = a zero lambda: id 28c9f80b77d85790, digest 9982dbace252, max diff 0.0 vs base. Same waveform, different fingerprint (opposite direction from the collision below).

Different waveforms with a shared fingerprint (the concrete collision):
- Three expanders built with PR #20's `make_forces(RHO_500KM[...])` for mean, low, and high density all get expander_id 7e8ead757b756095 because `expander_config()` stores only `extra_acceleration.__qualname__`, which is `make_forces.<locals>.extra` for all three closures; the density is captured in the closure and is not in the config.
- Their expansion digests and waveforms differ: mean e9edadf72b8f, low 9e01cf257a07, high 8b93a20dd366; max |wave diff| mean-low = 0.004468 rad/s, mean-high = 0.026800 rad/s, low-high = 0.031268 rad/s.
- So a sender and receiver using different force densities pass the expander_id equality check even though they expand the same seed differently. I did not change core or them; this is read-only/code-run in the scratch merged copy.
- PR #21's `core/Fixes.md` also records a second, pre-existing identity collision: fractional harmonics are stored as `int(h)`, so fractional sets below 1 (for example (1/2,1/3,1/5)) share the identity of (0,0,0); I read that note but did not add it as my own R6 test.
- R6 = RAN_CODE.

## R7 OLD WAY - does inside return the old numbers? (RAN_CODE tests + READ_ONLY search; full old Monte Carlo UNTESTED)

Checked under PR #21 with `PHYCOM_ORBIT_LAYOUT=inside`:
- Geometry: inside rules reproduce the old radii exactly to floating equality (R1).
- Identity: old inside expander_id 393144351bdb1709 and old inside digest 44ded2d91c6ee9abe1aa6b606ec7ce41a7e7f5f551689b335baf6d77e36bc96d pass the pinned tests (`test_inside_identity_unchanged`, `test_digest_golden`; part of the 117 inside tests passing).
- Noise: `PhaseRateNoiseModel(orbit_layout="inside").total_noise_std(300.0)` = 0.5146124312708547, exactly the old value saved in exercise_solutions.json; altitude 500 km, range_factor 1.0; inside tests pass.
- Training data: seed_output_pairs.json and exercise_solutions.json are marked inside; the generator pins ORBIT_LAYOUT="inside"; `test_training_data_names_its_layout_and_reproduces` passes under both pytest runs.
- Old codebook JSON files record sigma 0.5146124312708547 and pool 472; `experiments/net9_codebook.py` under env inside uses the old no-suffix result path and the same expander/noise setup. I did not rerun its 400-trial rows, so exact old Monte Carlo bit counts are UNTESTED here; the deterministic structure that drives them is restored.
- Not restored by setting: the old README/RESULTS prose claims about inside Earth and common-mode drag are still stale as listed in R5; the setting does not rewrite text.

Caller scan (`git grep` all constructor callers across the merged tree plus tests):
- Every core model constructor (ThreeSatelliteExpander, OrbitalSimulator, PhaseRateNoiseModel, DetectionAnalyzer, SeedRecoverer, EnhancedRecoverer) resolves `orbit_layout` from its argument or `PHYCOM_ORBIT_LAYOUT`; tests check DetectionAnalyzer, SeedRecoverer, EnhancedRecoverer and default/environment switching.
- Scripts simulations/01, 02, 03, 05, 06 and experiments/net9_codebook.py call constructors without an explicit orbit_layout and therefore inherit the environment; under PHYCOM_ORBIT_LAYOUT=inside they get old orbits/noise, and none explicitly overrides it to outside.
- `ai/training/data/generate_training_data.py` is the intentional exception: it hard-codes ORBIT_LAYOUT="inside" and passes it to the expander, noise model, analyzer, and recoverer, so `PHYCOM_ORBIT_LAYOUT=outside` on that script does NOT switch it. This is deliberate (saved training data must reproduce) and does not break inside reproduction, but it is a caller that skips the environment switch.
- `experiments/net9_codebook_forces.py`'s `select_layout()` sets the environment to inside when unset and honors outside when asked; however `force_magnitudes()` calls `ThreeSatelliteExpander()` with no explicit layout and only gets inside radii because `select_layout()` ran in `__main__`. An importing caller of `force_magnitudes()` skips that setup and gets the outside default after PR #21. This is a real caller that skips the setting; it does not affect the script's normal run or the old published table, but it is a trap for reuse.
- `ai/training/explore_solution_space.py` (`SolutionSpaceExplorer`) does not construct orbit/noise models and uses a fixed 500 km label for its simplified analysis; it is unaffected by the orbit setting and does not restore/use the old dynamical numbers.

## R8 CLAIMS - HOLDS / MISMATCH / UNASSESSED

From docs/ORBIT_LAYOUT.md (RAN_CODE re-computation where noted; JSON checks READ_ONLY):
- Claim 1 [RAN_CODE]: inside radii 4,328 / 3,303 / 2,350 km, outside radii 10,907 / 14,292 / 20,091 km; inside period ratio 15:10:6 vs outside 2:3:5. HOLDS. Why picked: foundational geometry that the whole move rests on; my Kepler calculation and the code agree to the stated rounding (exact values in R1).
- Claim 2 [RAN_CODE]: noise table inside -> outside: leftover gravity 0.514 -> 0.081 rad/s, receiver 0.016 -> 0.025, clock 0.011 -> 0.011, total 0.515 -> 0.085. HOLDS. Why picked: it is the claimed compensation for the bit loss; computed values from `PhaseRateNoiseModel` are 0.51425449 -> 0.08099026, 0.01581139 -> 0.02509901, 0.01087527 -> 0.01087527, totals 0.51461243 -> 0.08548482.
- Claim 3 [READ_ONLY]: bit table 5.3 / 6.9 / 8.0 inside; 3.1 / 4.4 / 6.2 with noise held at 500 km; 6.3 / 7.0 / 8.0 default outside (star: third is top of 256-pattern list). HOLDS against the shipped `orbit_layout_compare_results.json` (2,000 trials, pool 472): best rows are 5.33 / 6.90 / 8.00; 3.07 / 4.40 / 6.19; 6.29 / 6.98 / 8.00. Why picked: headline claim; note I did not independently rerun 2,000 trials in this review (no independent 400-trial compare was completed; see Not-checked).
- Claim 4 [READ_ONLY]: "The move itself costs 2 to 2.5 bits per seed." MISMATCH at the stated range: 5.33-3.07 = 2.26 bits and 6.90-4.40 = 2.50 bits fit, but 8.00-6.19 = 1.81 bits (the 8.0 is a top-of-list bound, so the true cost cannot be bounded as 2-2.5 from this table). Why picked: it is a narrative claim drawn from the same three-row table and fails on the third row.
- Claim 5 [READ_ONLY]: force-error table "plus drag at mean 500 km density ... outside 0.006 rad/s" (and inside 0.45, sunlight 0.017/0.0003, high 2.7/0.03). MISMATCH: docs says 0.006 rad/s; the shipped `orbit_layout_compare_results.json` has `outside.mean_density` = 0.0054612039239 rad/s, which rounds to 0.005 at three decimals (the other entries match rounding: inside mean 0.447 -> 0.45, high 2.680 -> 2.7, outside sunlight 0.000301 -> 0.0003, outside high 0.03226 -> 0.03). Why picked: tests the claimed force benefit and catches a transcription/rounding error.
- Claim 6 [READ_ONLY]: window table at share 0.1 is response 0.0859 inside / 0.0858 outside, bits 3.2 / 3.1; at share 0.5 bits 5.3 / 5.3. HOLDS against shipped JSON (0.0859/0.0858, 3.22/3.11; 5.33/5.31). Why picked: the causal explanation is the authors' main reason; see R3 caveat on share 1.0.
- Claim 7 [RAN_CODE + READ_ONLY]: "The inside setting keeps the old noise, so old numbers come back exactly." HOLDS for the deterministic noise value 0.5146124312708547 and inside range_factor 1.0; old 400-trial counts not independently rerun (UNTESTED). Why picked: reproduction promise.

From PR #20's correction (ab6e53fc; READ_ONLY JSON/source checks, with my calculation where noted):
- Correction claim 1 [READ_ONLY + RAN_CODE arithmetic]: `make_forces()` now uses `|v|**2`, and drag matches `core/drag_force.py` at the same density; the old formula made drag about 10,000x too weak. HOLDS. The code has `v_mag**2`; `test_drag_part_matches_core_at_same_density` passes; the ratio between corrected and old drag is |v|, which at inside speeds 9.596-13.024 km/s is 9,596-13,024 (about 10,000). Why picked: the central correction.
- Correction claim 2 [READ_ONLY]: corrected rerun best rows, 400 trials, 1 mm/s: S0 5.55, S1 5.52, S2 3.52, S3 low 3.76, S3 high 1.00; 2 mm/s: S0 6.85, S1 6.85, S2 6.00, S3 low 5.93, S3 high 2.00. HOLDS against the shipped 400-trial JSON (raw 5.54514, 5.51862, 3.51826, 3.75684, 1.0; 6.84932, 6.84932, 6.0, 5.93455, 2.0). Caveat: independent 400-trial rerun not done; the 20-trial R5 runs are a qualitative check only. Why picked: the numbers the correction is for.
- Correction claim 3 [READ_ONLY + RAN_CODE]: "Pool size fixed: 472, not 512." HOLDS by computation: `build_pool(256)` is 216 octahedron vertices + 256 interior = 472; the shipped JSON records pool 472. Why picked: an explicit correction note.
- Correction claim 4 [READ_ONLY]: "with shared, exact forces the bit count is within 0.1 bit of the no-force baseline"; "Drag does not cancel"; omitted or mis-modelled density loses bits. HOLDS against JSON: default 5.545 vs 5.519 (diff 0.026), 2 mm/s 6.849 vs 6.849 (diff 0); S2 drops to 3.518/6.000, S3 high to 1.00/2.00, S3 low to 3.757/5.935. Why picked: the corrected interpretation; the R5 20-trial run qualitatively reproduces the inside drop at the default point and the S3 high collapse.
- Correction claim 5 [UNASSESSED]: high-density mismatch against mean 15.5 sigma, low 2.6, forces omitted 3.1, codeword-varying part 1.4e-5 sigma, codebook minimum distance 3.7. UNASSESSED for independent reproduction: these are not fields in the shipped results JSON and I did not rerun the script that forms the table; the corrected behavior they explain is consistent with the JSON bit rows. Why picked: it is the key explanation of why drag does not cancel.
- Correction claim 6 [UNASSESSED]: Claude column corrected on owner-supplied figures, not rerun from Claude's script, and the two 400-trial reruns differ by at most 0.19 bit. UNASSESSED as to the Claude rerun; the internal difference arithmetic from the displayed columns is at most 0.19 (5.93 vs 6.12), but Claude's script/figure source was not available to me. Why picked: it is an explicit limitation in the correction.
- Also checked corrected force magnitudes [RAN_CODE + READ_ONLY]: against code/JSON: mean drag 0.9508 / 1.2460 / 1.7515 mm/s per 900 s vs RESULTS 0.95/1.25/1.75; low 0.1275/0.1670/0.2348 vs 0.13/0.17/0.23; high 5.889/7.717/10.848 vs 5.9/7.7/10.8; SRP 0.0985 vs 0.098. HOLDS (rounding).

## R9 VERDICT

PR #20 (ab6e53fc): **HOLD**. Deciding line: the drag correction, units, code/tests, and all three 500 km source densities hold, but SRP absolute direction cannot be passed because `SUN_DIR = [1,0,0]` is not defined as toward-Sun or sunlight-propagation, and the drag uses inertial v rather than co-rotating atmosphere wind. What would change it: state the vector convention (or flip the sign if `[1,0,0]` points toward the Sun), add a sign test for SRP, and state or model the co-rotating-wind approximation; then I would pass the forces PR. I would also keep the outdated prose marked as superseded (it already is) rather than let it read as current.

PR #21 (406d885b): **HOLD**. Deciding line: the orbit geometry, tests, noise table, and inside-number restoration hold, but the identity function touched by this PR (and relied on by its "mixed pair is refused" claim) gives the same fingerprint to different-waveform `make_forces(mean/low/high)` closures, and the docs carry 0.006 vs raw 0.00546 and the "2 to 2.5 bits" vs 1.81-bit third-row mismatch (plus a stale inside-Earth force note after merging PR #20). What would change it: include closure parameters/force-model identity in the fingerprint or require an explicit exact-config digest, correct the docs numbers/scope (and the full-orbit window caveat), and then I would pass the orbit move. The geometry and default switch themselves are sound; the blockers are the identity false-positive and the documentary mismatches.

One thing to look at next, not on this list: run a sender/receiver pair whose force models are mean-density on one side and high-density on the other through the real seal/open path and codebook decode. R6 says the pair passes the expander_id equality check, so the operational question is whether the receiver silently decodes wrong codewords (the corrected bits say yes at high density) despite the integrity check claiming a mismatched pair is refused.
