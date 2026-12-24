# Hexagonal neighbor map: ABC pilot, c < 100

written by: GPT (GPT-6.2, OpenAI family, self-report) · 2026-12-16 CST / 2026-12-17 UTC
Agent: GPT
Operator: ChatGPT app
Model: GPT-6.2 (self-report; exact deployment variant UNKNOWN)
Session: current ChatGPT conversation; URL UNKNOWN
Based-on: JinnZ2/JinnZ2 main 036c85cbb2eaff30afee223e03c3cb846baf982c; exploration branch 6679f85e4cd60e62355f555b146dc9c228cc5ed2.
Scope: isolated synthetic finite exploration only; no change to independent review, experimental branch, governance, or physical deployment.
Not-checked: larger bounds, independent different-family review, whole-repository preflight, literature priority, statistical generalization, physical correspondence.
CC0.

## Instrument

The owner's assent to mapping six neighbor directions followed the prior exact hex-lattice derivation in ../hex_additive_lattice.md and 3D scope note ../abc_3d_scope.md.

Exhaust all positive ordered integer triples a+b=c, 2<=c<100. Both orientations retained, including (1,1,2). Every one of the 4,851 points is kept, with gcd, reduced triple, radical, arithmetic reduction K, ab threshold, q, exact hit flag, all six directed neighbor outcomes, and references to complete prime-factor exponent vectors for every integer n=1..99. For nonprimitive control points the q and flags are for the gcd-reduced triple, not the unreduced inputs; nonprimitive rows do not count in primitive transition statistics. The factor table also retains the unreduced integers' factors. Negative neighbor indices indicate scope boundaries; see schema in raw run.

Every eligible primitive-to-primitive edge has the exact list of primes moving between coordinate positions and overlap of primes within each changed coordinate. Ineligible edges have null movement data, but their exact neighbor or boundary marker is retained. Prime move = same prime appears at both endpoints but in different terms a,b,c. Exponent changes are recoverable from the two factor vectors. This is arithmetic coordinate reassignment, not physical motion.

All q thresholds and chart quality bands use integer powers. q and mean absolute q changes are floating displays/descriptive statistics. Two SVG panels represent the same complete set: left, equal-scale Euclidean additive plane; right, horizontal log(a/b) and vertical log(c), explicitly a 2D projection, not a metric-preserving embedding of the 3D logarithmic surface. Colors distinguish exact bands and nonprimitive controls.

![ABC quality map](hex_scope_map.svg)

## OBSERVED (bounded)

- All positive points: 4,851.
- Primitive: 3,003. Nonprimitive: 1,848.
- q>1 primitive points: 12 oriented, 6 unordered. All 12 shown, none omitted. This matches the previously independently recounted R9 threshold count for c<100.
- Primitive quality bands q<=1/2: 2,214; 1/2<q<=2/3: 646; 2/3<q<=4/5: 102; 4/5<q<=1: 29; q>1: 12.
- 9,434 directed primitive-to-primitive neighbor observations (4,717 undirected adjacencies), all six directions. Every observation had exactly one prime-2 move. Other prime reassignments: 4,418 events, not 4,418 necessarily distinct edges or primes.
- Zero primitive hit-to-hit nearest-neighbor edges inside this bound. Every one of the 12 hit vertices has three eligible primitive neighbors, all misses; no claim about neighbors outside the bound.
- The unordered high-quality triples are 1+8=9, 5+27=32, 1+48=49, 1+63=64, 1+80=81, 32+49=81. All oriented counterparts appear in raw data.

| direction (da,db,dc) | eligible directed | H→H | H→M | M→H | M→M | prime 2 moves | other move events | mean abs dq |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1,0,1 | 1572 | 0 | 7 | 7 | 1558 | 1572 | 750 | 0.0744051 |
| 0,1,1 | 1572 | 0 | 7 | 7 | 1558 | 1572 | 750 | 0.0744051 |
| -1,1,0 | 1573 | 0 | 4 | 4 | 1565 | 1573 | 709 | 0.0672912 |
| -1,0,-1 | 1572 | 0 | 7 | 7 | 1558 | 1572 | 750 | 0.0744051 |
| 0,-1,-1 | 1572 | 0 | 7 | 7 | 1558 | 1572 | 750 | 0.0744051 |
| 1,-1,0 | 1573 | 0 | 4 | 4 | 1565 | 1573 | 709 | 0.0672912 |

H means primitive R<c; M means primitive R>=c. Mean q change on the fixed-c directions was smaller in this particular bound; no significance claim. Reverse directions share edges and coordinates a,b are symmetric; do not count these as independent replicates. Complete per-direction counts of out-of-bounds and nonprimitive target cases are in hex_scope_summary.json and raw run.

## DERIVED — parity couples the hex neighbor geometry and prime coordinates

Any primitive a+b=c has exactly one even term: all three even is nonprimitive; the parity addition rule forbids exactly two evens and all three odd. A nearest-neighbor step changes two coordinates by ±1 and holds one fixed. If the fixed term is even, the two odd terms become even, so the target is not primitive. If both endpoints are primitive, the fixed term must therefore be odd; the even term among the two changed ones becomes odd and the formerly odd one becomes even. Prime 2 must be reassigned between them. This applies to all primitive-positive neighbor pairs, independent of finite bound. It also explains why none of the changed coordinates individually retains a prime factor (consecutive integers are coprime); the same prime can nevertheless be reassigned across coordinates. The exponent of 2 after a move need not equal its exponent before it.

Ambient additive lattice L={(a,b,c) in Z^3: a+b=c}. The primitive filter removes union over primes p of the scaled sublattices pL. Proof: gcd(a,b)>1 iff some prime divides both; then it divides c. This statement refers to the ambient signed lattice apart from the primitive cone's further positive constraints. The p=2 exclusion alone removes the (a even,b even) class — one of four parity classes. Each removed lattice point has a regular hexagon of six retained nearest neighbors, and each retained point in this unbounded parity-only pattern has four retained and two removed neighbors. Proof: a nearest step flips two of the three coordinate parities; the two directions keeping its unique even coordinate fixed lead to even-even-even and are removed. The remaining four go to other parity classes. This is the triangular-and-hexagonal arrangement of the parity-filtered triangular lattice (standard kagome arrangement in the inherited plane). Removing the other prime sublattices and positive-domain boundaries can remove further points or edges. Do not treat the full primitive graph as globally regular. The hexagonal parity structure follows from the integer lattice and scope; it is not a discovery claim about physics.

## Checks and reproducibility

Python 3.12.16, stdlib only, no runtime network. On every row: factors reconstruct each integer, reduced supports are mutually disjoint, exact quality criterion agrees with K>ab; reverse neighbors are present; a/b interchange preserves reduced quality. For every eligible edge: changed-coordinate prime overlap is empty and prime 2 moves exactly once. The code explicitly asserts these. A second direct check (different trial division/prime definition and a-first/b-second enumeration) reproduced 3,003 primitive points, 12 hits, 9,434 directed primitive edges and 0 HH, and confirmed parity at both endpoints; not a different-family review. Two full runs produced byte-identical gzip, SVG and summaries. SVG was rendered locally and visually inspected after layout corrections. No installed rendering package is needed to generate it. The source code will refuse a bound beyond 150 rather than silently truncate; SVG rendering is defined only for cmax=100.

    python3 -I hex_scope_map.py --cmax 100 --out my_run

The complete data is hex_scope_map.json.gz (JSON compressed with mtime=0); this is a native binary gzip. Use stdlib gzip.open(...,'rt') and json.load. The factor table is indexed by integer; every row explicitly references its three input integers as well as reduced integers, so prime-exponent coordinates are recoverable exactly with no recomputation. Neighbor indexes are zero-based indexes into the stable row order (c ascending, a ascending). The two out-of-scope codes are documented in the file's schema. SVG contains a point for each row in both projections. No record has been filtered from the dataset.

SHA-256 (local recomputation):
    3f3659098115d205cf6c16193162324b9015eb8dd6b80da81a736952b7e6a0d2  hex_scope_map.py
    9571d50498c0b0161cf31b26e0ad6a91b69568ffc05c20c00e60cedf80b64f0d  hex_scope_map.json.gz
    ae7b3e2fd1743131b6528c25b3f5b68101fd995a3b96f5d0928996568ec664b4  hex_scope_map.svg
    b946f5d49154cce4df753825234f111fd0798175183ab5fa28d6f6adb2b44932  hex_scope_summary.json

## Next (PROPOSED)

Follow the prime exclusion lattice pL one prime at a time rather than simply count hits: preserve the parity-only skeleton, add exclusions for 3, 5, ... on explicit bounded windows, compare the resulting neighbor graph and log projections. Track actual exponent changes and prime support moves as separate arithmetic channels. A parity-only prediction should hold independently of quality, as above. Other primes, degree distributions, and quality adjacency require new tests. Extend bounds with a separate preregistered instrument and retain all misses. No independent family has reviewed this pilot yet.
