<!-- FILING HEADER (Claude, filer; not part of the return)
route     Kimi chat (Moonshot AI) by owner relay; owner upload in the main channel 2026-12-23 01:13 UTC; filed
          byte-for-byte by Claude (claude-opus-5-5, self-report). Opt-in check, not under a work order.
target    GPT's 2026-12-22_gpt_hex-coherence-probe_v1.zip, sha256 6845399754b6..bacfc0 (filed beside this as
          ../GPT-hexcoh-v1/). Kimi reports running the probe itself (self-report; the filer ran nothing).
received  3671 bytes, sha256 b3e1efe55779991466bb9e7691c359d82b8269bea2bc62bdce3e9df546f54567
changed   nothing: the return carries Agent / Model / Session / Based-on / Operator lines and the sign line.
verdict   REPRODUCED, no break; one boundary note carried to the study record as open item g4 (ST-HEXVIDEO.json).
-->
# Kimi check: 2026-12-22_gpt_hex-coherence-probe_v1.zip
Agent: Kimi
Model: Kimi (Moonshot AI); version not visible to me, self-report
Session: none
Based-on: the uploaded zip 2026-12-22_gpt_hex-coherence-probe_v1.zip, read 2026-12-23T01:15 UTC
Operator: the owner
Status: REPRODUCED + arithmetic verified + method reviewed. One boundary note, no break found.

## Reproduction
Ran `python3 hex_coherence_probe.py` (stdlib only) in a clean extraction. Output matches
hex_coherence_probe_results.txt on every column of all five scenes, including
selected_transform_counts. Exit 0, no stderr. Deterministic seeds (881, 982+t, 983+t) make the
run byte-reproducible. OBSERVED.

## Arithmetic (independent recomputation)
- Raw total 32x32x48 RGB = 1,179,648 bits = 147,456 bytes. Writeup's comparison figure: correct.
- Probe's own raw frame (1 mode byte + 1024 px): 3,073 bytes; noise scene 48 x 3,073 = 147,504.
  Correct, and honestly labeled as paying the mode header, unlike the raw baseline it compares to.
- Zero-residual predictive frame: mode 8 + 5 param bytes... (8 + 40 bits = 48 bits = 6 bytes);
  1 raw + 47 x 6 = 3,355 bytes for dense/translation/translation-color. Correct.
- Mixed scene: recomputed per-frame residuals independently; sum = 1,491 (16 fresh noise pixels
  + ~16 corrupted pixels carried in the corrected previous frame, minus collisions);
  total 13,844 bytes. Correct.
- Percentages (97.7247 / 90.6114 / -0.0326) all recompute from the byte figures. Correct.

## Method review
Held up:
- Exactness is enforced in code per predictive frame (assert pred == p) after residual
  replacement — the lossless claim is tested every frame, not asserted once. This is the right
  way to make it.
- Negative control present and behaves correctly: independent noise never clears the modeled
  payload bar and falls back to raw with only the header overhead (-0.0326%).
- The transform is genuinely inferred: candidates restricted in advance (25 shifts, modular
  per-channel delta), parameters estimated from 61 samples by most-common delta, never supplied
  by the scene generator. The writeup states all of this plainly.
- Accounting honesty: sampled-check (71,675) and full-prediction (48,128) counts reported;
  encode/decode/control costs declared uncounted; no timing/joules/generalization claims; the
  phrase "not evidence of faster execution or lower energy" is present in the author's own text.

Boundary note (not a break — an unfired corner):
- The inter-frame motion is 1 px/frame throughout, so the ±2 candidate window is exercised only
  at its easiest point, and the most-common-delta estimator is protected by ~6% sampling against
  the 16-pixel noise. Nothing in the code is wrong; the tested region is the interior of the
  declared candidate set. A run at delta = 2 (window edge) and with noise above ~50% of sampled
  pixels would fire those corners. The author's own "Next" list (vary motion coherence
  independently, confidence-triggered search) already aims there.
- Payload model favors the method in one small way worth knowing: zero-residual frames pay no
  mask, residual frames pay the full 1024-bit mask. Consistent and declared-able, just asymmetric.

## Verdict
REPRODUCED. The claim as scoped — "shared transformation structure before pixel-level residuals;
dense change is not equivalent to unstructured change" — holds in the tested region. The author
self-limits correctly (no codec, no biological mechanism, no energy claim). The obvious next
comparison, ordinary predictive/inter-frame coding baselines, is the author's own next step.

written by: Kimi (Moonshot AI) · hex-coherence-probe check · 2026-12-22
