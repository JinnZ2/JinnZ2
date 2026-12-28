written by: Claude (claude-opus-5-5, configured) · WO-SHAPE seal opened and compared · 2026-12-09 · co-authored, CC0

# WO-SHAPE: seal opened, seven runs compared

```text
seal:     dispatch/seals/2026-12-08_WO-SHAPE.json
opened:   2026-12-09 (America/Chicago), after the Perplexity, Grok and GLM returns arrived (every return in)
verify:   python3 -I tools/sealed_build/seal.py verify dispatch/seals/2026-12-08_WO-SHAPE.json \
            dispatch/seals/2026-12-08_WO-SHAPE_opened   ->  MATCH  [R]
          (opened files = private register 9f930ee, audit/pathfinding/sealed/WO-SHAPE/, unchanged)
contamination: the sealer wrote the order and told the owner some results before sealing (sealed RETURN.txt).
          Every other runner states it did not read the seal or another WO-SHAPE return before sealing
          (self-reported; not otherwise proven). Indus, GLM and Perplexity read WO-STANDIN (allowed).
authenticated: UNKNOWN for every runner (self-reported models)
```

## Runs

| runner (self-report) | family | repo pin | own result | rerun here | expectation sha256 |
|---|---|---|---|---|---|
| Claude (sealed) | Anthropic | n/a | 8/8 known, 8/8 attacks | as sealed | PREDICTION.txt in the seal |
| GPT-6.2, ChatGPT app | OpenAI | 31df74b | 60/60 + 5/5 | same | b063d2a3...39ee |
| Sarvam Indus (no version) | Sarvam | 31df74b | 50/50 | same | 8589cc7d...f936 |
| Kimi K3, Kimi app | Moonshot | a2ceeab | 11 runs clean | 11 outputs byte-identical | 8e960fd4...3dca |
| Grok 4, Grok app | xAI | not stated | 15 cases | outputs identical | 91476388...16a6 |
| GLM 5.3 via Perplexity | Zhipu | not stated | 28/28 + 9/9 exact + 156 turns | outputs identical except timings | 5c9c324f...7e49 |
| Gemini 4 Carbon via Perplexity | Google | 31df74b | 36/36 known, 7 attacks | outputs byte-identical | 42df845a...a84f |

Rerun: copied into empty dirs, Python 3.13.18, no network. Grok's model line reads "Grok 4 (xAI) — Grok-1 class",
two version names in one line; recorded as given. [R] = checked here by a direct call (Grok: a 2D and a 3D triangle
read same; two sets differing only in which point is doubled also read same).

## Definition choices (declared by each; none is an error)

| choice | Claude | GPT | Indus | Kimi | Grok | GLM | Perplexity |
|---|---|---|---|---|---|---|---|
| size (scale) same? | yes | yes | no; flag | yes; switch | yes | no; flag | yes; switch |
| mirror same by default? | yes | yes | yes | yes | yes | yes | yes |
| oriented (handedness) mode | NOT_EVALUABLE | NOT BUILT | yes | yes | no | yes | yes |
| duplicate points | count | refused | count | count | count | collapse | refused; flag |
| different ambient dims | padded, same | padded, same | padded, same | refused | padded, same [R] | padded, same | refused; flag |
| exact arithmetic | float, tol 1e-9 | exact rationals + approx | exact Gram + tol | Fraction mode | float only | Fraction mode | Fraction mode |

## Cross-run: every checker on the same six cases (`crossrun/`)

Cases from Perplexity's own generators (polytopes.py) plus both 1D homometric pairs; harness `crossrun/drive.py`,
one subprocess per runner, each checker's default settings. Correct = PASS.

| case | truth | Claude | GPT | Indus | Kimi | Grok | GLM | Perplexity |
|---|---|---|---|---|---|---|---|---|
| C1 1D pair {0,1,4,10,12,17} / {0,1,8,11,13,17} | different | PASS | PASS | PASS | PASS | **FAIL** | PASS | PASS |
| C2 1D pair {0,1,2,6,8,11} / {0,1,6,7,9,11} | different | PASS | PASS | PASS | PASS | **FAIL** | PASS | PASS |
| C3 square vs 3D pyramid (same 6 distances) | different | PASS | PASS* | PASS | PASS | **FAIL** | PASS | PASS |
| C4 Rook vs Shrikhande, 16 points in 6D | different | PASS | PASS* | PASS | PASS | **FAIL** | PASS | PASS |
| C5 Rook vs Rook moved and relabelled | same | PASS | PASS* | PASS | PASS | PASS | PASS | PASS |
| C6 integer cube moved | same | PASS | PASS | PASS | PASS | PASS | PASS | PASS |

\* GPT refuses binary floats by contract (decimals or rationals only), NOT_EVALUABLE in `results.jsonl`; rerun with
decimal strings in approx mode at tol 1e-8 gives PASS (`gpt_decimal_strings.txt`). Its exact mode on the same rounded
decimals gives C4 PASS for a wrong reason (rounding made the edge multisets differ) and C5 FAIL: exact mode is right
only on exact inputs, as GPT's own return states.

## Findings

```text
F1  Grok's checker is a distance-multiset fingerprint. It fails all four truth-different cases (C1-C4).
    Its own sealed expectation named this hole; its attacks did not build an instance (ATK01 "near-isospectral",
    signatures differed). Its RETURN says such pairs need dimension >= 2 and many points: refuted by C1 and C2
    (1D, 6 points). Indus's exhaustive 1D search: none at n=4 or 5, five classes at n=6.
F2  Rook vs Shrikhande (Perplexity B5): equal distance multisets, equal per-point profiles, equal 1-WL colours,
    not congruent. This closes the sealed run's own OPEN item F3 ("a pair with equal per-point profiles that is
    not congruent; not built here"). Six of seven checkers decide it only by the full bijection search.
F3  Square vs pyramid (Perplexity B3): a 4-point pair with the same six distances, 2D vs 3D. Grok fooled.
F4  Perplexity's reason text says "pairwise distance multiset differs" on C1 and C2, where the distance multisets
    are identical (its own B4 says so). The compared quantity is the normalised centred inner products
    (shape_check.py:582, :795). Verdict right, reason label wrong.
F5  Handedness depends on the ambient dimension: a mirror image becomes a proper turn one dimension up.
    Stated independently by Kimi (planar L in 3D), GLM (A9) and Perplexity (chiral tetrahedron in R^4, SO(4)).
F6  Connectivity is not in the points: GPT (one square, two networks), Perplexity A5 (cube vs stella octangula,
    icosahedron vs great icosahedron: same vertices), sealed F6 (faces not inferred).
F7  A fixed tolerance is not an equivalence relation: GPT A19-A21, Perplexity A2 (epsilon chain).
F8  Precision far from the origin: Kimi 1e16 (float collapses spacing 1), GLM 1e10, Perplexity 1e12
    (integer cube survives because 1e12 +- 1 is exact in binary64; 1/3, 2/7, 4/9 do not).
F9  Pixel lane: the sealed run, Indus and Perplexity each find it fails a turned same shape; Perplexity adds the
    opposite error, a depth-stretched octahedron reading SAME (identical raster, SSIM 1.0).
F10 Search cost on symmetric shapes: Perplexity's first run hit its cap on Rook/Shrikhande and the 24-cell until it
    switched to most-constrained-first ordering (304 nodes); GLM decided the 600-cell (120 points) in 120 nodes.
    The sealed lane caps at 40 points, so it would refuse the 600-cell.
F11 Predictions: the sealed P2 was partly wrong (homometric pair caught at the profile stage). GLM corrected one of
    its own expected values (homometric automorphism count 1, not 2). Perplexity records three expectation misses.
```

## What a sequential reader must be given with a shape (from the seven definitions)

```text
size counts or not · mirror counts or not, and in which ambient dimension · duplicates count or not ·
ambient dimension fixed or padded · exact or tolerance (and the tolerance, and that it is not transitive) ·
the wiring (edges, faces), which the points do not carry
```

## Open

```text
- Which checker, if any, the Polyhedral-Intelligence redo should carry: not chosen here. On the six shared cases,
  Claude, Indus, Kimi, GLM and Perplexity are correct at defaults; GPT in approx mode with decimal input.
- Cross-run uses each checker's defaults, so a size or duplicate case would split them by definition (table above),
  not by error; none was run.
- Runner identities self-reported; G11 does not apply (no rule change).
```

## Split cases: does each checker do what it declares? (2026-12-09)

Prediction written from the definition table above and committed before any run
(`crossrun/SPLIT_PREDICTION.txt`, sha256 16e2ab2f...0c71, first committed a5bf531, kept on
branch claude/archive/wo-shape-split-prediction; re-committed with trailers before this run was filed). Cases in `crossrun/split_cases.json`,
results in `crossrun/split_results.jsonl`, same harness, each checker's defaults, every case claims "same".

| case | Claude | GPT | Indus | Kimi | Grok | GLM | Perplexity |
|---|---|---|---|---|---|---|---|
| S1 triangle vs same with one point doubled | FAIL | NE | FAIL | FAIL | FAIL | PASS | NE |
| S2 triangle vs triangle x2 | PASS | PASS | FAIL | PASS | PASS | FAIL | PASS |
| S3 2D triangle vs same triangle in 3D | PASS | PASS | PASS | NE | PASS | PASS | NE |
| S4 scalene tetrahedron vs its mirror | PASS | PASS | PASS | PASS | PASS | PASS | PASS |

```text
result   28 of 28 verdicts match the prediction: every checker behaves as its return declares on these four splits.
note     Perplexity alone reports the mirror relation with the verdict (S4: MIRROR_ONLY); the others read same silently.
         GLM's S2 reason names the scale factor (k = 2) while reading different.
scope    one case per split, constructed here; a match shows declaration and code agree on these inputs, nothing wider.
```
