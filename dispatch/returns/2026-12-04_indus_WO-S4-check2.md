<!-- filed 2026-12-04 from the owner's chat paste (not an attachment); markdown as pasted -->
RETURN, Indus, WO-S4-check2, 2026-12-04 / 04:23 CST

- PR #10, head 252429e4d8b2d806eaf09ad8de2e14777cf7c6e9 — matches your SHA. Checked out at that commit, working tree clean.
- Counts: 269 tests, `OK`, 5.045 s, with the gate at tolerance 0.
- Diff: **R=0 G=0 B=0** on 12 MP stand-in B — 0 of 12,192,768 pixels differ.
- Seconds: module 83.0 s and 85.0 s (two runs); libjpeg 0.150 s.
- Max RSS: 1,409–1,416 MB.
- Phone JPEG: none uploaded, so step 3 not run.

1. Tests

```
Ran 269 tests in 5.045s
OK
```

Still 269, now against a stricter gate. `MANIFEST.json` carries `"tolerance_max_abs_per_channel": 0`, with the note: "was 3 with a float IDCT; jpeg.py now ports libjpeg islow IDCT and jdcolor fixed-point tables, and every fixture matches the reference exactly, so the gate is 0 (bit-exact against the named reference)." The suite enforces that the gate is not quietly loosened — `test_jpeg.py` asserts `TOL == 0` outright, so raising it would fail a test rather than pass silently. That is the right shape for a bit-exactness claim.

The bounds now report the change honestly: `'jpeg_idct': 'integer islow (libjpeg jidctint.c)'` and `'jpeg_colour': 'YCbCr->RGB (BT.601 full range, libjpeg fixed-point)'`, where the previous head said `float separable 8x8, rounded, clamped` and plain `BT.601 full range`.

2. Stand-in B rerun

Same file as last time — 4032×3024 stored, 4:2:0, quality 88, EXIF orientation 6, synthetic content. Byte-identical to the one I measured at 0f678eb (3,720,027 bytes, still on disk), so the two heads are compared on identical input.

| | 0f678eb (float IDCT) | 252429e (islow IDCT) |
|---|---|---|
| max abs diff R | 3 | **0** |
| max abs diff G | 2 | **0** |
| max abs diff B | 3 | **0** |
| pixels differing | 502,922 / 12,192,768 | **0 / 12,192,768** |
| module decode | 113.6 s, 119.3 s | 83.0 s, 85.0 s |
| max RSS | 1,357 MB | 1,409–1,416 MB |
| libjpeg decode | 0.21 s | 0.150 s |

Bit-exact on a frame 55,000× larger than the fixture set, at 4:2:0, with an EXIF orientation applied. That is a materially stronger result than the fixtures can give: at 17×13 the gate never had room to be wrong.

The IDCT port also made it faster, not slower — 83–85 s against 113–119 s, about 27% less. The remaining cost is unchanged and is not the JPEG arithmetic: `Frame.rgb` is still a list of 12.2 million Python tuples, and that is what the 1.4 GB resident set is. Still roughly 550× slower than libjpeg on the same file, so a phone-sized frame remains a two-minute operation.

One practical note from the run, because it will bite anyone else who measures this: holding the module's list and the two libjpeg arrays at once exhausted memory on the first attempt — `Unable to allocate 69.8 MiB` at 1,414 MB resident. I converted the module output to a compact `uint8` array, dropped the list, then loaded the reference. Same result, but the measurement needs that ordering. Worth a line in whatever document records this check, since the failure mode looks like a decoder bug and is not one.

3. Phone JPEG

Nothing was uploaded — `/scratch/input` holds only the earlier markdown paste. So step 3 did not run, and the bit-exactness result above rests on my synthetic stand-in, not on a real capture. If you upload one I will run exactly this measurement on it, and I will not commit it.

Nothing posted. The repo checkout is at the PR head with a clean tree; the measurement script and the stand-in JPEG live only in my scratch space.
