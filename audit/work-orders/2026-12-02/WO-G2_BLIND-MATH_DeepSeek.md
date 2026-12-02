# WO-G2 blind maths arm: DeepSeek answers, scored against frozen WO-G2 expectations

Provenance: DeepSeek app (operator Hangzhou DeepSeek, observed earlier from a screenshot of its terms);
model self-report only, unverified ("self-report only (unverified)" in its own header). Relayed by the repo
owner as message text, 2026-12-02 14:58 CST. The text below is transcribed by Claude from that relay;
math markup was flattened in transit, so this is NOT a byte-original copy (no sha of an original exists).
DeepSeek received fixture inputs only, never WO-G2's expected results (WO-G2 section 12, blind arm).

## Answers (transcribed, content unchanged)

A1. All three (M1, M2, M3) fit R = 10 alone; one equation, three unknowns, underdetermined.
With independent L = 4 (narrow): M1 excluded (L = 10), M2 excluded (L = 0), M3 fits. B + A = 6 remains
unseparated without another independent measurement.

A2. L = 5, B = -5, A = 0 gives R = 0. The sum is zero; it does not say each term is zero, that there is no
leak, or which component caused anything. Nonzero terms can cancel. If observed R is actually 10, these
values are inconsistent with the observation.

A3. With independent L and B: three equations, all three unknowns solvable, A = R - L_meas - B_meas; with
measurement uncertainty, an estimate with propagated uncertainty. [unsure only about noise treatment, not
rank.] Same R equation 100 times: still one constraint, rank 1; repeated noisy measurements may improve R,
they do not separate L, B, A.

B. 4 records, 2 independent origins (A lineage, D). 100 records with no origin information: 100 records,
independent origins unknown, anywhere from 1 to 100; nothing given decides it.

C. 4 tips, fully resolved rooted tree: n - 1 = 3 contrasts, computable with branch lengths. Branch lengths
missing: 3 structural comparisons, but standardized independent contrasts cannot be computed without assuming
or estimating lengths. [unsure whether the expected answer is "3" or "cannot compute"; both stated.]

D1. dx/dt = -k1 x: x0 e^(-k1 t) -> 0, k1 in T^-1. dx/dt = -k3 x^3: x0 / sqrt(1 + 2 k3 x0^2 t) -> 0, k3 in
L^-2 T^-1. Damped oscillator (g, w > 0): decays to 0, needs two initial conditions (x0, v0), may oscillate;
g and w in T^-1.
D2. dx/dt = u - kx settles at u/k (solution u/k + (x0 - u/k) e^(-kt)); with u removed, -> 0.
D3. dx/dt = -(k1+k2)x settles at 0; removing k2 leaves the endpoint at 0, slows decay (time constant
1/(k1+k2) -> 1/k1).

## Score against WO-G2 frozen expectations (Claude, DERIVED)

| Item | WO-G2 fixture | Match |
|---|---|---|
| A1 alone | MG001-F01 | yes |
| A1 with L = 4 | MG001-F02 | partial: exclusions right; did not state that mechanisms OUTSIDE the declared inventory stay unresolved (named B+A inside the inventory instead) |
| A2 | MG001-F08 | yes |
| A3 orthogonal | MG001-F10 | yes, incl. practical-vs-structural split |
| A3 repeated | MG001-F11 | yes |
| B copies | MG002-F06 | yes |
| B unknown provenance | MG002-F04 | yes (VOID as a 1..100 bound; WO-G2 MG002-C10 allows defensible bounds) |
| C | MG002-F05 + companion | yes |
| D1 | MG003-F01, section 5.3 units | yes, all closed forms and units |
| D2 | MG003-F06 | yes |
| D3 | MG003-F07 | yes |

10 of 11 full, 1 partial. The one gap is the inventory boundary (MG001-C08), the one item that is about the
instrument's scope rather than the algebra.

Exposure, stated by the repo owner 2026-12-02 15:00 CST: DeepSeek has seen nothing but Claude's explicit
work orders (no WO-G2 text, no expected results). Recorded as the owner's observation; Claude cannot observe
DeepSeek's context. The work order it received is the paste in the session of 2026-12-02 ~14:54 CST; it named
no fixture IDs and carried no expected answers.
