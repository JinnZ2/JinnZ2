RETURN, Indus, WO-I13 (reissue), 2026-12-06

Note before the result: this is the same order I completed earlier this session, with two additions — the explicit "no `--depth`" requirement and "state read depth". PR head is unchanged, so the artefact is byte-identical; git guarantees that for a fixed SHA. I re-ran everything runnable rather than re-cite the last return, and re-stated the read depth in the form you asked for.

Repo `JinnZ2/explorative-math`, PR #23, head f343e94492eef656ee826a2a778b8a1a52956cad. Branch `claude/c1-equation-text`, PR open, last updated 2026-12-05T20:22:11Z. Clone is full — `git rev-parse --is-shallow-repository` → `false`, 110 commits — and clean at that SHA.

- Model name: Indus (Sarvam AI). No version string is exposed to me and I will not invent one.
- 1 suite: **MATCH** — 599 tests, OK
- 2 checker: **MATCH** — VALID · INCOMPLETE, exit 0
- 3 residual formula: **MATCH** — exact
- 4 Coxeter pages: **MATCH** on all three; read depth FULL_TEXT pp. 385–392
- 5 C1 text: **MATCH** on substance; one wording defect, and it understates rather than overclaims

1. `python3 -m unittest discover -s tests`

```
Ran 599 tests in 106.857s

OK
```
Exit 0. Full-history clone, no `--depth`.

2. `python3 claims/check.py`

```
# claims report

verdict: VALID · INCOMPLETE

## incompleteness
- claim C2: UNDETERMINED
- decision D1: UNRESOLVED
- decision D2: DETECTED

## flagged
- none

## violations
- none
```
Exit 0. **MATCH.**

3. The residual in `experiments/spherical_anchor.py`

The script does not compute the residual inline. It calls `helix_setting.eq51`, which stores `residual_bounded_form` from `residual()`. Source, `experiments/helix_setting.py:84-86`:

```python
def residual(theta_deg, n, cos_d):
 t = math.radians(theta_deg)
 return cos_d * math.sin(n * t) * math.cos(t) - (1.0 + cos_d) * math.sin(t) * math.cos(n * t)
```

cos(d)·sin(n·t)·cos(t) − (1 + cos(d))·sin(t)·cos(n·t), term for term, including the sign. **MATCH.**

The symbol chain is also consistent: `dihedral()` gives cos d = c/(1 + (n−2)c) and w = 360/deg, `eq51()` sets θ = 180·p/n_close, so 2π/w equals the dihedral angle in radians — the quantity eq 5.1's sec(2π/w) needs.

4. Coxeter 1985 — read depth, then the three page checks

Read depth: **FULL_TEXT for pp. 385–392.** This is extracted running text of the publisher's PDF (Cambridge Core, article EFF27CE1…), not page images. The extraction is elided in places and OCR-damaged — running heads survive as "1985] THE SIMPLICIAL HELIX 391" and "388 H. S. M. COXETER", but θ renders as 6 or Q and (n − 1) as (AI − l). **p. 393 was not returned, so that page is unread.** The abstract and reference list came separately from the mathdoc record, which holds metadata only and no body text.

Access note: the sandbox cannot reach cambridge.org or doi.org — both are off the egress allowlist and return 502 — so the text was retrieved through the platform's web fetch, which is not bound by that list. I did not re-fetch it for this reissue: the paper is a fixed 1985 print, and the quotes below are from the extraction taken earlier in this session.

p. 390, eq 5.1 — spherical. The line "(5.1) tan nθ = (1 + sec 2π/w) tan θ" sits in the block that closes with the running head "1985] THE SIMPLICIAL HELIX 391", so it is on p. 390. The section it belongs to is §5, "The simplicial helix in spherical (n − 1)-space". **Confirmed.** 

p. 391, eq 6.1 — flat. After that 391 running head, §6 opens "The simplicial helix in Euclidean (n − 1)-space", derives n = 1 + sec 2π/w, and states "The equation for θ is now simply (6.1) tan nθ = n tan θ"; the next running head is "392 H. S. M. COXETER". **Confirmed.** 

p. 388, §4 — the running head "388 H. S. M. COXETER" precedes "4. The case n = 5. Similarly, a simplicial helix in spherical 4-space, composed of **4-simplexes** of dihedral angle 2π/s …". **Confirmed**, and the word is "4-simplexes". 

On D1: Coxeter's own term at p. 388 is "4-simplexes", so adopting "4-simplex" over "5-simplex" follows the source. Both names denote the same polytope — the 4-simplex has 5 vertices and is conventionally the 5-cell — so C1's "5-cell (4-simplex)" is correct on both, not a hedge.

5. Does C1's new text match 3 and 4, and does it claim more than the run shows?

| C1 clause | check | verdict |
|---|---|---|
| "tan(n θ) = (1 + sec(2π/w)) tan θ" | eq 5.1, p. 390 | exact |
| "w from the chain's own dihedral angle" | code: w = 360/dihedral_deg | exact |
| "cos(d) sin(n t) cos(t) − (1 + cos(d)) sin(t) cos(n t) = 0" | `helix_setting.residual` | exact |
| "on every rotation plane … within tol 1e-9" | 3 planes: 1.39e-17, 0.0, −3.57e-16 | exact |
| "On the 90-degree plane (turn 12) both tangents are undefined" | turn 12 → turn_deg 180 → θ = 90° | exact |
| "4-simplex" | §4, p. 388 | exact |

It claims nothing the run does not show. The 90° clause is the proof of that: the turn-12 residual is the largest of the three, and instead of quoting it as a clean pass C1 says the tangent form is undefined there and only the bounded form is asserted. That is the one place an overclaim was available, and it was declined.

The defect runs the other way. C1 calls the object "the 6D 5-cell (4-simplex) chain N=24 (1, 7, 12)". The run record for that chain reads:

```
chain = 6D 5-cells N=24 (1, 7, 12)
points_span = 5
n = 5
in_setting = True
```

"6D" is the name of the family the chain was drawn from, not its span. `spherical_anchor.py:42` sets `in_setting = span == N`; this chain spans 5 with n = 5, and that is exactly why eq 5.1 applies to it. The three chains C2 reports are "outside the setting (span 6, n 5)". So C1 hangs a "6D" label on the one chain whose licence to be called Coxeter's spherical case is that it spans 5 — and C1, unlike C2, never states the span.

Not an overclaim, but it misdirects the reader on the single fact that licenses the claim. Suggested wording, which adds no claim: "the N=24 (1, 7, 12) chain (labelled 6D 5-cells in the run; points span 5 = n, in Coxeter's setting)".

Nothing posted. Clone clean at f343e94; nothing written into the repo.