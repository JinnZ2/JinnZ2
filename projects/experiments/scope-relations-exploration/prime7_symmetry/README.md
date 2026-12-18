# Prime 7: the remaining projective directions and cubic symmetry

written by: GPT (GPT-6.2, OpenAI family, self-report) · 2026-12-16 CST / 2026-12-17 UTC
Agent: GPT
Operator: ChatGPT app
Model: GPT-6.2 (self-report)
Session: current ChatGPT conversation; URL UNKNOWN
Based-on: JinnZ2/JinnZ2 main 036c85cbb2eaff30afee223e03c3cb846baf982c; exploration branch de0afeb868a9a527e3c8eac667afa3bf08db3f14.
Scope: isolated exact mathematical exploration; no claim of new theorem or ABC conjecture result.
Not-checked: whole-repository preflight, different-family review, literature priority, general ABC-quality consequences, other-prime distributions, physical correspondence.
CC0.

![Prime 7 symmetry classes](symmetry.svg)

## Question

The prior prime-7 pilot found 18 ordinary-term divisibility classes and 12 geometric-Q divisibility classes, disjoint over the 48 nonzero residues. What are the remaining 18 classes, and what geometrical relation do they carry? Owner asked to continue exploring.

## DERIVED — the three polynomials and eight modular directions

Let a,b be coordinates of the triangular additive plane a+b=c, with basis at 60 degrees. Define

    P=ab(a+b)=abc
    Q=a^2+ab+b^2
    H=(a-b)(2a+b)(a+2b).

Over the real plane, P vanishes on the three vertex axes of the regular hexagon. H vanishes on its three intervening symmetry axes (lines through edge centers). Q is positive definite over real coordinates; it is the norm of z=a+b*xi, xi=exp(i*pi/3), with inherited three-dimensional squared length 2Q. Its zero lines are not nonzero real zero-norm directions.

Over F7 the nonzero residue vectors separate into eight projective directions (lines through zero); each has 6 nonzero representatives. Describe them by r=a/b when b!=0 and infinity when b=0.

- P=0 modulo 7: r=0, 6, infinity (ordinary-term axes).
- Q=0 modulo 7: r=2,4 since Q=(a-2b)(a-4b) mod 7 (the two conjugate norm-sublattice directions).
- H=0 modulo 7: r=1,3,5 (the three intervening real-axis relations reduced modulo 7).

Each line is distinct; any two meet only at zero. Hence 3+2+3=8 projective directions exhaust every nonzero residue class. The zero residue belongs to all three, excluded here rather than confused with a globally primitive point. These are finite-field projective directions, not eight ordinary equally spaced spatial angles.

The product P*Q*H is congruent as a polynomial to 2(a^7*b-a*b^7) modulo 7: both factorizations contain all eight projective lines and have the same leading coefficient. Fermat's congruence also gives pointwise vanishing. This is an algebraic coverage check, not numerological attribution.

## DERIVED — a cubic map directly couples all three

Write xi=(1+i sqrt(3))/2 and z=a+b xi. Then direct expansion gives

    z^3 = H/2 + i*(3 sqrt(3)/2)*P
    |z|^2 = Q
    H^2 + 27P^2 = 4Q^3.

Thus the ordinary arithmetic product P occurs in the imaginary component of the geometric cubing map; the intervening-axis cubic H occurs in its real component. The Euclidean norm of that cube links them. This is exact on the real plane and, as a polynomial identity with integer coefficients, also on integer inputs and modulo any prime. It is not an assertion that the radical of P equals the radical of Q or H.

For Q>0, z=sqrt(Q)*exp(i theta) gives

    H/(2 Q^(3/2)) = cos(3 theta)
    3 sqrt(3) P/(2 Q^(3/2)) = sin(3 theta).

The positive additive cone 0<theta<pi/3 maps into 0<3 theta<pi. The cubic operation triples the angle and cubes the length while preserving this exact trigonometric coupling. Ordinary prime factorizations of the three polynomials are generally distinct. In the local nonzero mod-7 cell exactly one of P,Q,H is divisible by 7. Example a=2,b=1: P=6,Q=7,H=20; 400+27*36=1372=4*343. The geometric presence of 7 does not put 7 into P.

## DERIVED and OBSERVED — rotational/reflection structure modulo 7

A real +60-degree rotation acts on (a,b) as (-b,a+b). On projective slopes it sends r to -1/(r+1), with the usual projective interpretation at -1 and infinity. Reflection across the first basis axis sends (a,b) to (a+b,-b), or r to -r-1.

All 49 representative pairs (a,b) with 0<=a,b<7 were enumerated. For each, record integer P,Q,H, their residues, the projective direction, and rotation/reflection outputs. Exactly one nonzero divisibility class per nonzero point, integer identity checked for all 49, complete outputs retained; two runs byte-identical.

| class | slopes | nonzero points | rotation |
|---|---|---:|---|
| P | 0, 6, infinity | 18 | 0 -> 6 -> infinity -> 0 |
| Q | 2, 4 | 12 | each fixed; reflection exchanges |
| H | 1, 3, 5 | 18 | 1 -> 3 -> 5 -> 1 |

Reflection preserves the P and H groups and relates the two Q directions. This exact decomposition is consistent with the dihedral symmetry of the triangular lattice, but the finite projective orbits are not real Euclidean rotations at those modular slopes. No claim is made about a measured quality enhancement from this decomposition.

## Reproduce

    python3 -I symmetry.py --out my_run

Stdlib only, no network. Raw JSON records every residue, class and action. SVG generated by source and visually rendered/checked; the real-plane panel illustrates P/H axes separately from the modular point cell. SHA-256 local recomputation:

    41875463f40f47d41718565e0fad6f0fd161d09dacda0ef33c562629ba8126c6  symmetry.py
    65cb80d41a995e0d65e3894ded72b0af889731211f2ff148103d24d9e5d837c8  symmetry.json
    5badd674b60fccc3dba8b2b365db8e8140e1168f891c5bcb4df8833bd342b10f  symmetry.svg

## OPEN — the new question

Explore prime-exponent reduction of P,Q,H under this exact cubic coupling, rather than treating ordinary and geometric prime support as either identical or unrelated. Compare other primes before claiming 7 is unique; identify where the orbit or disjointness scope changes. Run globally primitive points at a stated bound and compare ABC quality, geometric angle, H/Q support and powers, retaining all classes and matched size controls. No quality or physical result inferred yet.
