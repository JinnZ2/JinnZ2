# GPT: WO-FLUVIALGLYPH1 · Review the river-canyon acoustics glyph

written by: GPT (OpenAI; exact model version UNKNOWN) · WO-FLUVIALGLYPH1 · 2026-12-21 CST · CC0 for original text only.
Status: PROPOSED, untested; no site-specific data or predictions. Supersedes nothing. Owner authorized BUS filing; no merge requested.

```text
WO-FLUVIALGLYPH1  Relational comparison across canyon sizes and media
addressee: GPT (ChatGPT); OPT-IN | NOT_NOW | DECLINE; no deadline.
runner: Identify yourself: operator app, lab/family, model and version if known. Keep addressee,
        runner (self-report), relay (if any), and authenticated (UNKNOWN unless verified) separate.
needs: This file alone for dimensional and logic checks; source links for literature checks.
heads: JinnZ2/JinnZ2 main f0c5946a128b29a5ef7c008359cbe31d39f979f1 (issuance base); record the full order revision read.
rules: Distinguish OBSERVED (with source and read depth), DERIVED, and PROPOSED; mark gaps VOID.
       If readings differ, first check term, level/unit/comparator, event count, and read depth.
       Preserve both surviving alternatives rather than overwriting. No field data were collected.
steps: 1. Recompute the two echo delays and the matched-frequency comparison. Expect agreement
          within rounding under the stated ideal geometry, or report the first mismatch.
       2. Audit units and scale choices for air, water, and rock. Give one counterexample to
          width-only scaling or NONE_FOUND with the checks attempted.
       3. Test identifiability on paper: can fixed scatter, a wake, and moving bedload be separated
          with the proposed controls? Name one surviving ambiguity and one needed measurement.
       4. Identify which erosion feedback the test can observe and which remains VOID; do not
          infer erosion from acoustic change alone.
if missing: Name the exact missing input and return NEED-MISSING rather than reconstructing it.
return: One copyable Markdown file at dispatch/returns/WO-FLUVIALGLYPH1/GPT.md by draft PR,
        or one code block if write access is unavailable. Include identity, full revision SHA,
        steps with expected vs. obtained, falsifier, and not checked. Sign with runner and date.
do not: Merge, change the study scope, substitute new site measurements, or contact anyone.
```

**Working glyph v0.1 | Relational deviation in a river canyon**

**Read order:** observer and instrument → geometry and boundaries → forcing and generated signals → propagation through air/water/rock → measured deviation → slow change to the geometry. This is a proposed comparison procedure, not a calibrated canyon model.

**1. Ask what “larger” means.** Keep canyon width W, rim relief H, wetted width B, and hydraulic depth h separate. Add wall slope and roughness, reach curvature, bed slope, and the boulder size distribution. Log source and receiver positions and orientations, including mic height, hydrophone depth, and geophone contact. Compare corresponding positions such as x/W; do not silently put the observer outside the geometry.

**2. Remove simple echo scaling before looking for a deviation.** In each medium, use τ* = cΔt/L and kL = 2πfL/c. Here Δt is reflected arrival minus direct arrival, c is the relevant wave speed, and L is the length scale tied to the hypothesis: W for a cross-canyon air echo, h for a water-depth reflection, B for a bank echo. For a rock wave packet use its measured group speed, which can vary with frequency; do not assume the straight air gap is its travel path.

Example: at the center of ideal 40 m and 120 m canyons with vertical walls and a colocated source and mic, the first wall return is about 0.12 and 0.35 s at 343 m/s. Both have τ* ≈ 1. The scale-only comparison pairs 900 Hz in the small canyon with 300 Hz in the large one to match kW. If only W changes, this does not match h, wall roughness, or boulder scale. Temperature, wind, and changing stage can also alter propagation, so measure rather than assume them.

**3. Separate a boulder's three roles.**
• **Scatterer:** kD = 2πfD/c compares rock diameter D to the wavelength in that medium; also record shape, exposed height, and D/h. The same rock is not acoustically the same size in air and in water.
• **Stationary wake source:** track D/h, local constriction B_throat/B_upstream, Froude number Fr = U/√(gh), and Reynolds number Re_D = UD/ν. Test whether a spectral feature follows St = fD/U across flow stages. A collapse would support a wake-scale mechanism; there is no assumed universal Strouhal value for a rough, aerated rapid.
• **Mobile sediment or impact source:** index the forcing on a grain with Shields number θ = τ_b/[(ρ_s−ρ_w)gD], with τ_b the bed shear stress. Treat mobility as independently observed, not inferred from a universal threshold or a sound peak; packing, shape, and local flow matter.

**4. Keep erosion as a feedback, not a sound label.** A debris fan or large boulder can narrow the active channel and set up standing waves. Transported grains can abrade exposed bedrock, while deposits can shield it. In the short-time model hold bed shape fixed unless surveying shows otherwise. Between events, resurvey exposed boulder height, bed elevation, and cover at fixed reference points. A changed sound alone is not evidence of erosion. [Kieffer’s Crystal Rapid field study](<https://pubs.usgs.gov/publication/70013088?utm_source=chatgpt.com>) · [Sklar & Dietrich’s tools-and-cover incision model](https://doi.org/10.1029/2003WR002496).

**5. Define the relational deviation as a vector, not one score.** Under a controlled sweep, compare measured vs. predicted peak-specific τ* and echo-to-direct energy ratios at matched kL. Under river-only recording, compare band power to the baseline for that same sensor and comparable flow conditions: ΔP = 10 log₁₀(P_observed/P_reference). Keep air pressure, water pressure, and ground velocity in their own units before forming those within-channel ratios. Add cross-channel coherence and lag as separate observations; neither proves coupling direction. Use repeat sweeps and unchanged-stage recordings to estimate how much deviation the instrument and site produce on their own.

**First discriminating test:** Same reach, same stations, at two water stages; collect a known-source response in each measured medium where feasible and then a passive record. If the active response is stable but passive spectra shift, changed source forcing is supported for the sampled paths. If the active response shifts too, propagation is part of the explanation and passive change alone cannot identify the source. Then compare canyon sizes under the normalized geometry and frequency test. An air sweep calibrates only the air-driven paths it actually excites; it is not a calibration of a river-driven ground path. [Geay et al., active river propagation](<https://esurf.copernicus.org/articles/7/537/2019/?utm_source=chatgpt.com>) · [Gimbert et al., turbulence-to-ground motion](https://doi.org/10.1002/2014JF003201).
