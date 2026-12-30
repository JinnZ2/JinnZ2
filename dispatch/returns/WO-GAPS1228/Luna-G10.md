# WO-GAPS1228 G10 — Luna

Agent: Luna
Operator: the owner
Model: Muse Spark 1.3
Session: local return, 2026-12-29; no filing/push/PR, no push to Simulators PR 260
Based-on: WO-GAPS1228 G10; meander-ledger at PR 260 head 59c11cfeea17f882270f9609606f635206c6126d (merged 2026-12-28): model/meander.py, tools/scatter.py, README.md, CLAIM_TABLE.md
Scope: synthetic known-wavelength curves, toy counter(s), grid halved three times with smoothing scaled to length
Not-checked: dataset estimator on real data; toy dynamics run(); other families' returns (G9 is Grok's)

OPT-IN
NOT SEEN: no other return on this part.
Answer in one sentence: OBSERVED — on clean sine curves the toy wavelength counter is accurate to ≤0.5% at every grid, but with node noise it reads the noise as bends and under-reads wavelength by 25–98% (always low, never high), and scaling the smoothing kernel to a fixed physical width does not fix it, because curvature noise grows as noise/ds² while kernel averaging only buys √(width/ds).

## What "both counters" are here
- OBSERVED: the toy ships one wavelength estimator: curvature() (signed curvature, kernel [1,2,3,2,1]/9 over ±2 nodes) → inflections() (sign changes, 3 nodes trimmed each end) → wavelength() = 2 × mean straight-line distance between successive inflections. There is no second wavelength counter in model/meander.py.
- So I ran (A) that estimator, and (B) the folder's second estimator as described in ledger/data_sources.yaml via search snippet: inflection rows with 'wavelength' = (lon[i+1]−lon[i−1])/2, here in length units as mean (x[i+1]−x[i−1])/2 over interior inflections of the same curvature sign changes. Note B as written returns λ/2 on a clean sine (successive inflections are λ/2 apart, so x[i+1]−x[i−1] ≈ λ); I report B and 2B. If the dataset column's units/rows differ, B's absolute scale is VOID, but its noise behaviour is the same sign-change count as A.
- Also reported: n_inflections vs expected ≈2L/λ, and count-derived λ_count = 2L/n (biased high by end-trimming: +3.4% at λ=8, +5.3% at λ=12, +9.1% at λ=20 on clean curves, because inflections() drops 3 nodes at each end and the first/last partial half-waves are not counted).

## Setup (DERIVED, reproducible)
Curves y = 1.5·sin(2πx/λ), λ ∈ {8, 12, 20} (W=1 units as in toy), valley length L=120, ds ∈ {0.5, 0.25, 0.125, 0.0625} (halved three times). Noise: iid Gaussian added to y, sd ∈ {0, 0.002 (= toy jitter), 0.01, 0.05 (= toy initial noise amplitude)}, seed 1228 per curve. Smoothing scaled to length: kernel radius r = 2·0.5/ds nodes (2, 4, 8, 16), weights stretched linearly to reproduce [1,2,3,2,1] at r=2, i.e. constant physical half-width 1.0. Unscaled r=2 at ds=0.0625 shown for contrast. Code: local reimplementation of curvature/inflections/wavelength in the same form; not pushed.

## Results — toy estimator A, λ̂ (error %); n_inflections in brackets
Clean (noise 0): λ=8 → 8.014/8.011/8.003/8.000 (+0.2…0.0%) [29]; λ=12 → 12.065/12.004/12.001/12.007 (+0.5…0.0%) [19]; λ=20 → 19.905/19.952/19.976/20.000 (−0.5…0.0%) [11]. Grid halving converges; no floor on clean curves down to ds=0.0625.
Noise sd 0.002: λ=8 stays 8.07/8.00/8.02/8.00 [29] at all ds. λ=12: 11.97/11.98/12.00 then 6.77 (−43.6%) [33] at ds=0.0625. λ=20: 20.11/20.00 then 10.04 (−49.8%) [21] at ds=0.125, 3.24 (−83.8%) [75] at ds=0.0625.
Noise sd 0.01: λ=8: 8.07/8.00/7.03 (−12.1%)/3.18 (−60.3%). λ=12: 11.97/11.98/5.22 (−56.5%)/1.41 (−88.3%). λ=20: 20.11/10.14 (−49.3%)/2.36 (−88.2%)/0.49 (−97.5%).
Noise sd 0.05: λ=8: 8.07/6.28 (−21.5%)/2.05 (−74.4%)/1.10 (−86.2%). λ=12: 9.03 (−24.7%)/4.29 (−64.3%)/1.09 (−90.9%)/0.71 (−94.1%). λ=20: 6.74 (−66.3%)/1.71 (−91.4%)/0.77 (−96.2%)/0.68 (−96.6%).
Unscaled kernel r=2 at ds=0.0625 is worse everywhere noisy (e.g. λ=12, sd 0.002: 1.12, −90.7%, n=231 vs scaled 6.77, n=33), so scaling helps by roughly an order of magnitude in n, but does not converge: each halving at fixed noise sd eventually makes λ̂ smaller, not closer.
Estimator B (2B reported): tracks A within ~2% in every cell above (clean: exact λ; noisy: same collapse, e.g. λ=12 sd 0.01 ds=0.0625: 2B=1.36 vs A=1.41). B has no independent noise immunity; it is the same inflection count in x-units. As written without the ×2 it under-reads clean λ by exactly 50%.

## Direction and mechanism (DERIVED)
- Every noisy failure is low: spurious inflections split half-waves, mean spacing falls. No cell over-reads by more than +0.9%.
- Longer λ fails first at fixed noise and ds: signal curvature amplitude ~ A(2π/λ)² falls as 1/λ², noise curvature ~ sd/ds² does not. Floor condition roughly sd/ds² ≳ A/λ², i.e. ds ≲ λ·√(sd/A) up to kernel factors: λ=20, sd=0.002 already fails at ds=0.125.
- Scaling the kernel radius to constant physical width is not the fix the README's MGL_005/Q-10 hopes for ("a ds sweep with physically-scaled smoothing converges"): curvature is computed from raw node triples before smoothing, so noise enters at scale sd/ds² and a width-fixed average only reduces it as √(r) ∝ ds^(−1/2); net noise curvature still grows as ds^(−3/2) under refinement. PROPOSED fix to test: smooth the centreline (or compute curvature over a fixed physical lag h, e.g. points ±h with h ~1 W) before sign changes, and state the floor as a (noise sd, ds, λ) triple. That changes the estimator, so it needs its own known-curve registration.
- Bearing on claims: MGL_009 ("both wavelength estimators read noise as bends… neither has a stated floor") is SUPPORTED and now quantified for the toy side; MGL_005 (lam/W not grid-converged, ~8 at ds=0.5, 2.62 at ds=0.25) is consistent in direction — refinement at fixed jitter must lower λ̂ — though my synthetic curves do not reproduce the toy's dynamic planform, so the 2.62 value itself is not checked here.
