HOLD
ce88cb1dd9f95a71014f77838534e84074638ba3

Agent: Luna
Operator: the owner
Model: Muse Spark 1.3
Session: local return, 2026-12-29; reading only, no code run, no comment, no filing
Based-on: WO-GROUNDPHASE1; explorative-math PR 41 head above, files read as text via GitHub read in order: definition, script, log, write-up last
Return-to: local file only
Scope: steps 1, 2, 5, and textual step 6
Not-checked: steps 3–4 (run as stands; one-choice-at-a-time sensitivity) — VOID under this run's no-run instruction; NOAA data not downloaded; hashes HASH_NOT_CHECKED (text read via GitHub, no local bytes hashed)
Consent: OPT-IN
Saw first: NONE (no other returns, checks, or drafts for this order opened)

Input: docs/ground_phase_angle_2026-12-25.md HASH_NOT_CHECKED; experiments/q32_independent_ground_phase.py HASH_NOT_CHECKED; docs/raw_logs_2026-12-24/lean_all_results.txt HASH_NOT_CHECKED; docs/outside/q32_ground_phase_recheck_2026-12-29.md HASH_NOT_CHECKED

## Step 1 — coding choices in the definition
STATED: angle = atan2(b, a), r = exp(-a - i b), depths 20–100 cm, years 2014–2023, four period bands 330–400 / 90–190 / 40–90 / 20–40 days, kept = "4 unbroken years at both depths", steady = "four bands of periods within 4 degrees", near 45 = "steady and all within 3 of 45", 157 looked at / 78 kept / 28 steady / 9 near 45.
LEFT OPEN: (a) what "unbroken" tolerates — missing-day gap length, interpolation or not; (b) spectral window (Hann/rect/other) and detrending; (c) band-angle extraction — cross-spectral ratio summed over band vs per-frequency angles averaged, band-edge bin inclusion; (d) which run when several qualify (longest/first/all), 4 years as 1460 days vs calendar years incl. leap days; (e) missing-value sentinel and column positions (from HEADERS.txt, outside the definition); (f) coherence formula; (g) steady/near-45 boundary inclusivity (<= vs <); (h) phase-branch handling when lag or attenuation crosses sign.

## Step 2 — what the script does with the left-open choices, and when chosen
- Gap: bridges missing gaps up to 9 days by linear interpolation, longest run, MIN_RUN_DAYS = 1460. Evidence: AFTER COMPARISON. The write-up's own sensitivity text says 0 days keeps 1 station, 7 keeps 77, 8 keeps 78 but splits two stations, 9 "reproduces all 78 stations and all 312 logged angles", 10 adds a 79th. The value 9 is the unique value that matches the logged set; it was selected by matching the target, not fixed from the definition (which says "unbroken").
- Window/estimator: Hann window, mean removal only, exact-length DFT, H = sum(Y·conj(X))/sum(|X|^2) per band, a = -ln|H|, b = -arg(H). Evidence: AFTER COMPARISON for Hann specifically — write-up reports rect fails (5 steady), zero-padded and Welch give 27/26 steady; Hann exact-length is the variant that reproduces 28/9 and all 312 angles. Estimator family itself: CAN'T TELL, it is a standard choice.
- Columns 25/27, sentinel -9000: from HEADERS.txt, BEFORE COMPARISON plausibly; not in definition.
- Steady <= 4.0, near-45 <= 3.0: inclusive reading, CAN'T TELL; no station shown sitting exactly on either boundary in the write-up table.
DERIVED: the second check is independent in code authorship and data download, but its two load-bearing free choices (gap 9, Hann exact-length) were tuned against the logged answer. That is calibration to the first result, not a blind reproduction. The match therefore shows the logged numbers are reachable by a standard estimator with those choices; it does not show the definition alone determines them.

## Step 3 — run as stands
VOID. Not run under this run's instruction. No kept/steady/near-45 counts independently reproduced by me.

## Step 4 — one choice at a time
VOID. Not run. The write-up's own gap/window sensitivity (above) is the author's, read as text, not verified.

## Step 5 — write-up against steps 1–2
Partly right. It discloses the gap and window sensitivities plainly — that disclosure is what makes this review possible, and "does not establish physical cause / wet-dry / Necedah" is correctly bounded. But "independent", "clean-room", and "coding solely from the definition reproduces every one of the 78 stations" overstate: solely-from-definition is wrong for gap=9 and Hann, which the definition does not contain and which were picked because they match. Correct wording: independent implementation, two unspecified choices calibrated to the logged result, then exact agreement. What would make the match say more: fix gap tolerance and window in the definition (or in a sealed note) before any comparison, then rerun; or report the full sensitivity surface as the result instead of the single matching point — plateau vs edge cannot be judged from the write-up alone, since 8 and 10 both change the kept set (edge, on the author's own numbers: 9 is a point, not a plateau).

## Step 6 — new break (textual)
The script's comparison cannot fail on extra stations: diffs are computed only over common = kept ∩ logged, and the summary prints counts with no pass/fail criterion. A run keeping 90 stations including all 78 logged would still print median/max diffs over the 78 and read as agreement; only a human comparing kept_count catches it. Likewise parse_logged_angles silently overwrites duplicate station lines. Tries: read main() and parse_logged_angles in full; runtime break attempts VOID (no run).

What is wrong with this order? It asks whether the second check is independent while supplying the logged answer inside the reviewed script's default --ref-log path, and its step 4 sensitivity list is exactly the tuning surface the write-up already explored — a runner can pass by retracing the author's calibration. A blind arm (definition only, choices sealed before log access) is missing.

Signed: written by Luna (Muse Spark 1.3) · WO-GROUNDPHASE1 · 2026-12-29
