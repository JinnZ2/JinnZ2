# Prime 7: two distinct geometric and arithmetic scopes

written by: GPT (GPT-6.2, OpenAI family, self-report) · 2026-12-16 CST / 2026-12-17 UTC
Agent: GPT
Operator: ChatGPT app
Model: GPT-6.2 (self-report)
Session: current conversation; URL UNKNOWN
Based-on: JinnZ2/JinnZ2 main 036c85cbb2eaff30afee223e03c3cb846baf982c; exploration branch 804089ec2953997d29d8181de9e7f1af47f3800c.
Scope: separate synthetic prime-7 residue and exact lattice geometry exploration; no change to ABC experiment or formal review.
Not-checked: independent model-family review, full repository preflight, general prime classification, literature priority, distribution across fully primitive ABC lattice, physical correspondence.
CC0.

Owner stated interest in prime 7. Record as an interest observation; do not fill the owner's model-result interest slot in the run data. GPT direction: compare the sublattice exclusion, ordinary prime support and Euclidean norm relation.

![Prime 7 residue geometry](prime7.svg)

## DERIVED — geometric factorization of scaling by 7

For the ambient signed triangular additive lattice L={(a,b,c) in Z^3: a+b=c}, use coordinates (a,b) and basis (1,0,1),(0,1,1). Inherited Euclidean squared length is 2Q(a,b), with Q=a^2+ab+b^2. Dividing the metric by 2 (or using unit vectors at 60 degrees) gives Q as the squared norm. This scope is explicitly not the ABC radical or the product abc.

Represent the 60-degree basis by 1 and xi=exp(i*pi/3). Then 7=Q(2,1)=(2+xi)(2+conjugate(xi)). In coordinate columns, multiplication by these two conjugate factors acts by

    M = [[2,-1],[1,3]]
    N = [[3,1],[-1,2]]

because xi^2=xi-1 and conjugate(xi)=1-xi. Each determinant is 7; each congruent triangular image has linear scale sqrt(7), opposite rotations of magnitude arctan(sqrt(3)/5)≈19.10660535 degrees, and index 7 in L. A lattice point is represented exactly as two integer coordinates, so no float is required for membership. Direct multiplication yields M*N=N*M=7I. Thus M(NL)=N(ML)=7L. Their sublattices also intersect precisely at 7L: each reduces modulo 7 to a line of seven residues, distinct lines with intersection only zero. The image congruences are a=2b (mod 7) for M and a=4b (mod 7) for N. Do not confuse index 7 with index 49: 7L has scale 7 and index 49. In the ring interpretation this is the conjugate norm factorization of the ordinary integer 7; novelty is not claimed.

## DERIVED — two different prime-7 membership relations

Take the finite residue space F7^2, c=a+b mod 7. This is a local modulo-7 scope, not a claim that nonzero residues are primitive with respect to every prime. The zero class (a,b)=(0,0), co-divisibility by 7, is excluded by the ordinary ABC primitivity filter.

For a nonzero residue pair:

- Seven divides a term a,b or c iff one of a=0, b=0, a+b=0 mod 7; these three distinct lines meet only at zero. Six nonzero points per line, 18 total.
- Seven divides geometric Q iff (a-2b)(a-4b)=0 mod 7, since the expanded product equals a^2+ab+b^2 modulo 7. These are the two rotated sublattice lines mod 7. Six nonzero points per line, 12 total.

The five lines are distinct and any two meet only at zero. Thus no nonzero residue lies in both the ordinary-term relation and geometric-norm relation. The remaining 18 nonzero points satisfy neither. Example (a,b,c)=(2,1,3): Q=7 but abc=6, so 7 divides the geometric norm expression yet none of the terms. Conversely (7,1,8): 7 divides a but Q=57 is not divisible by 7. These examples are positive and primitive, not just residue-class examples.

This result identifies two genuinely different relations associated with the same prime. It is not a claim that the geometric norm's prime factors belong in the ABC radical, which by definition uses abc.

## OBSERVED — all residue classes and directed edges

Exhausted all 49 residues and 294 directed unit neighbor edges (49 in each of six directions), wrapped modulo 7. Recorded every residue, every edge, eligibility for the p=7 filter, support positions, transfer flags, and complete transfer cases. All rows in prime7_residues.json, all 49 classes in both left drawing panels. Data asserts the image-class identities and determinant/product equations. Numerical angle is display only.

Counts at nonzero residues: 18 ordinary term support, 12 norm support, 18 neither. Zero belongs to both; it is excluded from all three counts. Ordinary support splits 6+6+6, norm support splits 6+6.

For each direction (1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1), exactly 47 of 49 oriented residue edges have both endpoints nonzero (locally eligible). Exactly two of these show a reassignment of 7 between terms. The local finite residue fraction is 2/47 for any direction, NOT yet a measured conditional rate over globally primitive integer triples. No edge discarded; the two ineligible edges in each direction remain present. Prime 2's forced transfer from the prior exploration is a distinct relation.

## Reproduce

    python3 -I prime7.py --out my_run

Python stdlib only. Two runs byte-identical. SVG rendered and visually checked. Three panels: ordinary divisibility, norm divisibility, and centered hexagons of the M,N and 7I sublattices. The left panels use one 7x7 residue-cell representative set; the right is a Euclidean drawing of actual rotated/scaled lattice directions. They are different spaces; color labels do not transfer across scopes automatically.

SHA-256 local recomputation:

    b7338b3c6971fa9be891b1a51cd2ba90ef0b0286e93a13e2dfffd61076b36361  prime7.py
    da9270d9f572e18a1ffe0354bf3ae493a49f4b15b815b725c3a342311dcca257  prime7.svg
    ee0927efedb4429c15b660ddd27a1975fb931b1c66681c1e92a81fee076975d7  prime7_residues.json

## OPEN — follow the relation, not the resemblance

Track geometric Q-prime support and ordinary abc-prime support separately on bounded globally primitive ABC lattice samples. Determine whether the disjoint local prime-7 residue classes have different quality/log patterns with matched scale and controlled exclusions. This could be an exact relation with no ABC-quality effect; keep that result too. Test prime powers and other prime sublattices one at a time, compare 7 with controls at other primes, and do not infer all-prime or physical behavior from seven alone.
