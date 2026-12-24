# 13 — odd-cycle lift and situated observer paths

Status: EXPLORATORY; finite mathematical model only; not independently reviewed.
Co-authored: Kavik (scope/relations and exploration direction), GPT (ChatGPT app, GPT-6.2 self-report; model construction and run). 2026-12-17. CC0.
Based-on: 036c85cbb2eaff30afee223e03c3cb846baf982c (main read); continuation of 897a0d43c5ad70e34be72db30e2c21351cfe17e8 (exploration branch). Owner's chat prompt: "so lets explore 13".

## Scope and relations

We chose 13 as a projected cycle length, not a claim that a natural or Mandala structure must have 13 states. Given C13 with an elementary operation that toggles a binary coordinate on every edge, the projected circuit cannot restore full state. Lift to C26, label t mod 26, projected phase r=t mod 13, sheet b=floor(t/13), path parity h=t mod 2. In these coordinates h=(r+b) mod 2. b and h are NOT interchangeable: each elementary step flips h, but only phase wrap flips b. The projection returns after 13 steps; full state returns after 26.

Exact scalar coupling equality classes c(s,p)=min(d,13-d), d=(s-p) mod 13, represent equality of sin²(pi*d/13), not a physical energy. One anchor sees 7 classes; two distinct anchors uniquely identify each projected phase (156/156 ordered anchor pairs). All lifted coupling views leave the 13 fibers {r,r+13} unresolved.

Define a separate relative binary instrument H_p(s)=floor(((s-p) mod 26)/13). Fix target s=0 known, initial observer p unknown; move the observer by known directed stride k and read H at p+j*k for j=0,...,12. Instrument follows this partition, no noise/feedback; do not identify relative H with absolute path parity h or sheet b.

## Observed exact enumeration

- Stride 1: prefix class counts 2,4,...,26; 13 samples (12 transitions) distinguish all 26 candidate starts.
- Stride 2: same count sequence and unique localization, although the actual movement orbit has only 13 positions and keeps absolute h invariant.
- 24/26 possible strides localize all 26 states in 13 samples; only k=0,13 fail, returning two classes.
- Control C24 (m=12), stride 2: 12 actual path positions but 6 distinct partitions; only 12 of 24 starts distinguished, never uniquely.
- 418 stride rows across m=2..20 checked at every prefix j=1..m against the formula below, no assertion failures.
- The 13-anchor relative binary code for C26 has exactly 26 valid 13-bit words (8166 outside this codebook). Hamming distance equals shortest ring distance in all 676 ordered pairs. Five bits can name 26 states without preserving this metric, but at least 13 bits are necessary for an isometric Hamming embedding since the diameter is 13. The constructed code attains this bound.

## Derived relation

In C(2m), a stride k visits m/gcd(m,k) distinct antipodal partitions, while its actual path orbit has length 2m/gcd(2m,k). For j samples along that stride, the distinguishable class count is 2*min(j,m/gcd(m,k)). Each distinct partition adds two antipodal cut boundaries; between boundaries the word is constant, and crossing each selected cut toggles one bit. Any two different resulting sectors can be joined by an arc of length at most m, on which at least one selected bit toggles and none toggles twice. Thus they have distinct words. Full localization occurs iff gcd(m,k)=1 and j>=m. Primality of 13 makes all nonzero modulo-13 strides coprime. The distinction is arithmetic of the observation cuts, not a property of prime numbers detached from this instrument.

The path need not traverse every possible starting state to identify it. A movement that preserves absolute parity can nevertheless expose the relative coordinate, through the known target and the distinct relative cuts.

## Reproducibility

Run `python3 probe.py > result.json` (Python standard library only; no runtime network). Exact integer class arithmetic; no floating-point calibration.

sha256 probe.py: 0eeee0023f7ca9fb9991cd82e3178505f5f6a180c29699aaa5c13cc932d631e1
sha256 result.json: f234d7bdb30b6aee898693c67afde0ab1831fc2017b8521131aab6641d6d1c3b

Falsifier: a pair of distinct predicted sectors sharing its signature; a stride/prefix result different from the formula; a mismatch in the metric sweep; or a counterexample to full-state nonclosure under the specified every-edge toggle.

Not-checked: noisy/unknown instrument, unknown path direction or reference, any actual physical apparatus, resource cost, Mandala implementation equivalence, independent family review, full repository preflight. No production change or merge proposed. Next: test which subsets of an arbitrary path or reference availability still identify observer position, including uncertain direction and missing reads.
