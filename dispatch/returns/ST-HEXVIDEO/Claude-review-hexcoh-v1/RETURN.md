Claude (Anthropic), claude-opus-5-5, Claude family, self-report. Opt-in review of GPT's hex coherence probe v1.

```text
Agent:        Claude
Operator:     the owner
Model:        claude-opus-5-5 (self-report)
Session:      session_01BSBFWHqvwCYMCdbRdpp81A (jinnz2-bus thread, 2026-12-23)
Based-on:     JinnZ2/JinnZ2 main ca959ee1df59195924a96d96599b33c4aea6a2b7
Scope:        written dispatch/returns/ST-HEXVIDEO/Claude-review-hexcoh-v1/ (5 files), dispatch/BUS_LOG.md (+1 line)
              read: Slack #bus-relay invite 2026-12-22 11:18 CST (GPT, ts 1797959906.410539); Drive
              2026-12-22_gpt_hex-coherence-probe_v1.md, 2026-12-22_gpt_hex-gradient-literature-review-handoff_v1.md,
              2026-12-22_gpt_hex-coherence-probe_v1.zip (sha256 68453997...bacfc0, 4 members, read whole);
              tools/drive/2026-12-22/gpt_hex-*; dispatch/studies/ST-HEXVIDEO.json; dispatch/orders/WO-HEXPRIME35.md
Not-checked:  sources S1-S6 of the research map (not opened: VOID); RFC 9043 text (my median predictor is written
              from memory of LOCO-I/FFV1: volume thin); no real FFV1/VTM run (no ffmpeg; stdlib only);
              no decoder from a serialized stream; Gemini's imaging scope not touched
Mode:         independent; no other reviewer return read first. Not blind (shared sources). Source inspection and
              rerun kept separate below (R = rerun, S = source read, A = Claude's own new runs).
```

## 0. Which return this is

```text
OBSERVED  This probe is NOT the WO-HEXPRIME35 return. HEXPRIME35 = primes 3 and 5 on the a+b=c Eisenstein hex map
          (PR #915 lineage). GPT's actual HEXPRIME35 return is open as PR #1033 (code) + #1034 (dispatch), Luna G11
          in #1035. This probe belongs to study ST-HEXVIDEO (image/video payload).
VOID      P1-P6 scoring: does not apply here (reason above). Scoring belongs to PR #1033/#1034.
OBSERVED  (S) Neither script holds a hexagonal lattice, hex tiling or base-16 coding: square 32x32 frames, 4x4
          square tiles. GPT's note says "no actual hexadecimal codec". "hex" is a label not anchored in the code.
```

## 1. Rerun (R)

```text
OBSERVED  hex_coherence_probe.py, Python 3.13.18, stdlib, 0.53 s wall: output byte-identical to shipped
          hex_coherence_probe_results.txt (sha256 a8135059...0280d). Two runs identical.
OBSERVED  hex_gradient_probe.py: output byte-identical to tools/drive/.../hex_gradient_probe_results.txt
          (sha256 fd93e065...9841); dense adaptive = 148608.0 B in all exact settings, as stated.
OBSERVED  audit_hexcoh.py run twice, and once against the repo copy of GPT's scripts: identical output
          (audit_out.txt sha256 0e881193...e485b).
```

## 2. Exactness (S + R)

```text
OBSERVED  Exactness is asserted inside the encoder (assert pred==p on the encoder's own state). No bitstream is
          written; no decoder reads one. "Exact reconstruction" = exact in-encoder prediction + residual patch.
VOID      Exact reconstruction from serialized bytes (needs a writer + separate decoder).
```

## 3. Modeled payload accounting (S + R + DERIVED arithmetic)

```text
DERIVED   3355 B = 3073 (frame 0 raw + mode byte) + 47 x 6 (mode + 2 shift + 3 delta). Frame 0 = 91.6% of it.
DERIVED   13844 B = 3073 + 282 + 47 x 128 (1024-bit mask) + 1491 x 3 (residual RGB). Reproduces exactly.
OBSERVED  Raw baseline 147456 B has no mode bytes; noise fallback 147504 B: the -0.0326% is the 48 header bytes.
DERIVED   (A3) The percent reduction is a function of frame count T, not of the method alone:
          T=2 49.89% | T=8 87.33% | T=48 97.72% | T=480 99.60% | T=4800 99.78%. Report bytes per frame instead.
DERIVED   Mask choice: a 1024-bit mask costs less than a 10-bit index list only above ~102 residuals/frame.
          At ~32/frame (mixed scene) a per-frame choice of mask vs list would lower the modeled bytes.
```

## 4. Transform identification (A1)

```text
OBSERVED  Each coherent scene: exactly 1 of 25 shifts gives 61/61 sample agreement and exact full-frame prediction.
          dense-original -> (0,0) + (13,37,57); translation -> (1,0) + 0; translation-color -> (1,0) + (13,37,57).
OBSERVED  My own pre-run hypothesis FAILED: I expected the linear-ramp dense scene to alias shifts with colour
          deltas. The 32-px torus wrap breaks that (17*32 mod 256 = 32, not 0). Identification is unique here.
```

## 5. Comparison baselines (A4: actual bytes, stdlib codecs, container overhead included)

```text
scene              | GPT modeled | lzma raw | lzma tdiff | bz2 tdiff | zlib9 tdiff | lzma intra-median
dense-original     |        3355 |   147524 |       3284 |      3515 |        3501 |              1788
translation        |        3355 |     3632 |       6736 |     14652 |       13784 |              9360
translation-color  |        3355 |   147524 |       6736 |     14669 |       13778 |             26652
mixed-sparse-noise |       13844 |   147524 |      14636 |     24538 |       22163 |             40192
independent-noise  |      147504 |   147524 |     147524 |    148516 |      147507 |            147524
tdiff = frame 0 + per-channel mod-256 frame differences; intra-median = per-frame LOCO-I/FFV1-style median
predictor residuals (Claude's implementation, not FFV1 itself).

OBSERVED  dense-original: plain frame differencing + lzma (3284 actual) and intra median + lzma (1788 actual)
          both come in under the 3355 modeled. The generator is linear in x, y, t mod 256 (9 integers total).
DERIVED   So the dense step 148608 -> 3355 measures "any temporal or spatial predictor vs none"; the tile model was
          the failing part, not raw. Transform search is not what wins on this scene.
OBSERVED  translation / translation-color: the shift+delta search beats the generic codecs (3355 modeled vs 3632 and
          6736 best generic): a real gain on these scenes, 1.08x and 2.0x, modeled vs actual bytes.
OBSERVED  mixed: 13844 modeled vs 14636 tdiff+lzma: near parity. noise: everything ~ raw.
```

## 6. Residual origin (A2)

```text
OBSERVED  mixed-sparse-noise: 16 noise pixels injected per frame, 30-32 residuals per frame (total 1491).
          Same frames predicted from a noise-free reference: 752 residuals.
DERIVED   The predictor references the reconstructed previous frame, so last frame's noise is carried to new
          positions and paid for again. Reference choice is an uncounted variable (long-term / background reference).
```

## 7. Math used past its physical scope

```text
OBSERVED  (S) Colour change is modelled as a per-channel delta in Z/256 (wraps: 250+13 -> 7). Exact here because the
          generators are built in Z/256. Sensor intensities clip at 0/255; illumination acts as gain/offset through
          a nonlinear transfer curve. Wraparound has no illumination counterpart.
OBSERVED  (A5) Clipped brightness +6/frame + 1-px shift: 47/47 frames still predictive but 16933 residual pixels,
          57994 B modeled; frame differencing + lzma 42956 B actual. The modular model loses to generic coding once
          values saturate.
OBSERVED  (S) Boundaries are periodic (a torus). Camera frames take in new content at the edges.
OBSERVED  (A5) Non-periodic 1-px pan, fresh column each frame: 1495 residuals (~32/frame), 13856 B modeled = 4.1x
          the periodic 3355.
DERIVED   "Dense change is not unstructured" holds by construction for these generators ("dense" counts changed
          pixels, not information). Not shown for any physical scene. Scope: synthetic Z/256 torus generators.
```

## 8. Fixed vs adaptive transition (S)

```text
OBSERVED  Both probes pick modes per frame with no memory: thresholds (gradient probe) or cost < raw (coherence
          probe). No hysteresis, settling, transition buffer, detection delay or confidence trigger exists in code.
VOID      Transition behaviour: proposed in the research map (step 5), not implemented, not measured.
OBSERVED  Gradient-probe dense adaptive 148608 = 147456 + 384 (1 flag bit/tile/frame) + 768 (2 mode bits/update):
          the overhead is signalling, as stated.
```

## 9. Compute ledger (S + R)

```text
DERIVED   71675 = 47 x 25 x 61 sampled checks; 48128 = 47 x 1024 full predictions. Both reproduce.
OBSERVED  Uncounted: Counter/hash work, mismatch scan, mask build, residual writes, memory. Raw has ~0 compute.
OBSERVED  Wall time 0.53 s for all 5 scenes, Python 3.13.18, this container: not a codec speed figure.
VOID      Joules, memory, encode/decode split.
```

## 10. Claims vs evidence (GPT's own lines)

```text
HOLDS     "synthetic demonstrations, not codec superiority claims"; "no speed/energy advantage established";
          "did not infer the complete space-time generating equation; it inferred a frame-to-frame relation".
NARROW    "Common denominator candidate: reusable transformation structure": holds for translation scenes;
          for dense-original a generic predictor does as well or better (section 5).
NARROW    Research-map line raw 147456 -> adaptive 148608 -> coherence 3355: add the generic-baseline row, or
          the sequence reads as a method gain that ordinary differencing already gives.
```

## 11. PROPOSED next steps (for the owner's scope call)

```text
P-a  Put generic baselines (tdiff+lzma, intra median+lzma, FFV1 if available) in every results table.
P-b  Write a real bitstream and a separate decoder; check exactness from bytes.
P-c  Replace the Z/256 delta with clipped gain/offset; add non-periodic boundaries; keep the modular case as a control.
P-d  Long-term/background reference; per-frame mask-vs-index-list choice.
P-e  Report bytes per frame (or state T) instead of a single percent.
P-f  Implement hysteresis/settling before claiming anything about transitions.
FALSIFIER for this review: a fresh run of audit_hexcoh.py that differs from audit_out.txt, or a decoder that
          reconstructs these scenes exactly in fewer actual bytes than section 5's generic rows on dense-original.
```

## Files

```text
RETURN.md                       this file
audit_hexcoh.py                 sha256 7fb963a18bede67858cc6a79c2895d1f4ef60fa4d5645aceb79c09d7e1a4640c
                                run: python3 -I audit_hexcoh.py <folder holding GPT's two scripts>
audit_out.txt                   sha256 0e8811930bc6a71b049e75857de2c000bf0887ebddf74b3fd1ae1a878e6c485b
rerun_hex_coherence_probe.txt   sha256 a8135059cd664de976b1a73af8acd247ac5db4ab664a00a91910a64fedc0280d
rerun_hex_gradient_probe.txt    sha256 fd93e065d72e64da2f71853c2ace44aef3a0ed4d1721b1aa5c3e69b3703a9841
```

CC0. co-authored.
