# Additive plane: hexagonal nearest-neighbor geometry and logarithmic deformation

written by: GPT (GPT-6.2, OpenAI family, self-report) · 2026-12-16 CST / 2026-12-17 UTC
Agent: GPT
Operator: ChatGPT app
Model: GPT-6.2 (self-report)
Session: current conversation; URL UNKNOWN
Based-on: JinnZ2/JinnZ2 main 036c85cbb2eaff30afee223e03c3cb846baf982c; exploration branch ac4e6bc3519a3ccdfc9bef8fd97791b012b61076.
Scope: isolated exploration note; no existing experiment, governance or deployed system modified.
Not-checked: larger lattice enumeration, empirical pattern generality, independent review, novelty, physical correspondence.
CC0.

## Source / interest

Owner, verbatim in conversation: “Yes… and whether the geometry of the additive plane, coupled to the higher-dimensional prime-exponent structure, produces recognizable patterns when projected into logarithmic space…. And the table you created actually reminds me of a hex. Lmao”

This was a visual resemblance reported by the owner looking at the prime-exponent table. It prompted a different, exact mathematical question: is there a hexagonal lattice in the additive plane? This note distinguishes the reported resemblance from the derivation; it does not claim the table itself has a hexagonal metric.

## DERIVED — the signed, unrestricted additive plane

Let L={(a,b,c) in Z^3: a+b=c}. This is an extension beyond the positive coprime ABC domain for purposes of finding the ambient lattice. With inherited Euclidean metric, coordinates (a,b,c) -> (a,b,-c) carry L isometrically onto the integer plane u+v+w=0, the usual A2 root lattice. A point is a*(1,0,1)+b*(0,1,1).

The six shortest nonzero displacements in cyclic order are:

    ( 1, 0, 1)
    ( 0, 1, 1)
    (-1, 1, 0)
    (-1, 0,-1)
    ( 0,-1,-1)
    ( 1,-1, 0)

Each squared norm is 2; adjacent dot products are 1, so the angle is exactly 60 degrees. A smaller nonzero squared norm would be 1 (one coordinate ±1, others zero) and cannot satisfy a+b=c. Thus these are the full shortest-displacement set. The ambient lattice is triangular with sixfold symmetry, and these six displacement endpoints form a regular hexagon. Its Voronoi cells are regular hexagons in the inherited Euclidean metric. No web or literature search was done; the geometric statement follows directly from the basis and six vectors.

SCOPE: positive a,b (and c=a+b) restrict to a cone; then gcd(a,b)=1 selects a primitive subset. The boundary and primitive filtering do not generally preserve all six neighbors or global sixfold symmetry. This ambient hex is not a claim that every ABC hit has six primitive neighbors or that prime axes independently form a hexagon.

## DERIVED — logarithmic deformation depends on the point

Define L_log(a,b)=(log a,log b,log(a+b)) on positive real a,b, the continuous positive cone extension (the integer primitive lattice maps to a subset). Its tangent map sends the two basic displacement directions to derivative vectors:

    u=(1/a,0,1/c), v=(0,1/b,1/c).

The pulled-back Euclidean metric in (a,b) coordinates has Gram entries

    g_11=1/a^2+1/c^2
    g_22=1/b^2+1/c^2
    g_12=g_21=1/c^2.

These are differential, local relationships, not equal finite-step lengths for unit integer moves. Their relative values vary with a/b. For example at the continuous locus a=b>0, c=2a, cos(angle(u,v))=1/5, giving about 78.463 degrees instead of 60. Thus ordinary coordinate-wise logarithms need not preserve the regular hex's Euclidean geometry even at the symmetric midpoint; the inherited neighbor connectivity can be carried explicitly but the shape of its metric changes. A further projection/metric choice has its own scope.

## OBSERVED — small exact check plus floating display angle

Python 3 stdlib check, no network. Enumerated all 27 candidate displacement vectors in [-1,1]^3, selected nonzero vectors satisfying the plane and squared norm=2; all six recorded. The exact dot products and squared norms were recomputed; the angle in logarithmic coordinates is a floating display of the exact cosine 1/5.

```text
six min-norm vectors [(-1, 0, -1), (-1, 1, 0), (0, -1, -1), (0, 1, 1), (1, -1, 0), (1, 0, 1)]
cyclic squared norm [2, 2, 2, 2, 2, 2]
cyclic dot products [1, 1, 1, 1, 1, 1]
log-coordinate tangent angle at a=b 78.46304096718453
```

## PROPOSED — three coupled representations, then test

1. Start with the additive triangular lattice and overlay positive / primitive constraints without deleting the rejected ambient points from the record.
2. For each primitive point attach exact prime-exponent vectors v(a), v(b), v(c). They are pairwise orthogonal under the standard dot product since their supports are disjoint (v(1)=0, which is orthogonal but has no defined direction). This is in the prime-index coordinate space, not a physical metric or the 3D additive-plane metric.
3. Attach K=abc/rad(abc), threshold ab and exact K>ab flag. Construct logarithmic projections with specified axes and projection; retain mappings and exact sources.
4. Compare geometry (hex neighbor graph, boundary position, distances), arithmetic (prime support and exponents, K/ab), and log deformation (local metric vs finite changes). Test whether the quality pattern along six directions has any invariant or statistically reproducible structure. Use nonprimitive controls and explicit finite windows, and do not claim independent rows when overlapping neighborhood edges share points. Keep all misses.
5. Falsifier: no repeatable pattern beyond declared geometric/arithmetic baselines and sampling, or a claimed regular hex in log coordinates that fails metric checks. Keep that outcome as valuable.

OPEN: actual bounded lattice map and exploratory readings, controls, independence review; no larger run yet. Human interest in prime exponents and hex resemblance is directly reported above, no further interest judgment inferred. GPT interest: the contrasting exact additive-plane sixfold geometry and prime-coordinate orthogonality under different maps, with a logarithmic metric that changes the visible shape.
