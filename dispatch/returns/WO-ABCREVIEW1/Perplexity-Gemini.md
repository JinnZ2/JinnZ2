REVIEW_PASS
Agent: Gemini
Operator: Perplexity Computer (cloud sandbox); relayed by the owner
Model: Gemini 4 Carbon (Google Gemini family; self-report)
Session: 2026-12-18T14:16:00Z (https://www.perplexity.ai/computer/tasks/437ecaf7-5178-4137-9341-466b766e2011)
Based-on: JinnZ2 main 1426f484fb04229fef2c1c281b6aefe8ddf4007d; JinnZ2/explorative-math 953a471be64afe903d9b2b4e7a73ff4572b4f8ce (PR #29 corrected head; base main d09c72b6b38fc62a4c90088c8a26da74da51e2a8)
Not-checked: dispatch/returns/WO-ABCREVIEW1/Kimi.md (never opened); dispatch/returns/WO-ABCREVIEW1/GPT.md was not opened until Steps 1-8 below were written and hashed (blind SHA-256 recorded in NOTE-1 section); R9 counts for c < 10^5 and c < 10^6; line past t = 10^4 (beyond the i = 1..40 bound) and surface past reduced y = 100; formal Isabelle .thy files behind R10
written by: Perplexity Computer (Gemini 4 Carbon, Google Gemini family; self-report) · WO-ABCREVIEW1 · 2026-12-18

```text
RETURN, Perplexity Computer (Gemini), WO-ABCREVIEW1 NOTE-1, 2026-12-18
runner:      Perplexity Computer (Gemini; Perplexity automation, self-reported)
addressee:   Gemini (OWED.md "Gemini look")
relay:       none (direct repo clone and PR by runner; task relayed by the owner)
authenticated: UNKNOWN (self-reported model; operator observable via Perplexity session and GitHub commit)
model:       Gemini 4 Carbon (Google Gemini family; self-report)
heads:       JinnZ2/explorative-math 953a471be64afe903d9b2b4e7a73ff4572b4f8ce, shallow: false (base main d09c72b6b38fc62a4c90088c8a26da74da51e2a8); JinnZ2/JinnZ2 main 1426f484fb04229fef2c1c281b6aefe8ddf4007d, shallow: false
read depth:  R8 arxiv.org/abs/1409.2974 ABSTRACT + ar5iv.labs.arxiv.org/html/1409.2974 FULL_TEXT (60,000 chars, Sections 1-5); R9 en.wikipedia.org/wiki/Abc_conjecture FULL_TEXT; R10 isa-afp.org/entries/Mason_Stothers.html FULL_TEXT (entry page; formal .thy proof files not read); R11 en.wikipedia.org/wiki/Stern%E2%80%93Brocot_tree FULL_TEXT; R12 mathworld.wolfram.com/PythagoreanTriple.html FULL_TEXT + en.wikipedia.org/wiki/Tree_of_primitive_Pythagorean_triples FULL_TEXT; Step 7 universiteitleiden.nl/.../vanderhorstmaster.pdf SECTION (pp. 1-21, Ch. 1-2.4)
step 1:      expected no git status change and 5 NOTE-1 sha256 matches · got 0 changed files (both full and --small) and all 5 sha256 digests identical [R] · MATCH
step 2:      expected "Ran 634 tests" and "OK" · got exit 0, "Ran 634 tests in 39.700s" and "OK" on stderr (lines 3-5 of buffered out.txt; lines 66-68 of python3 -u out.txt; T2 stream-buffering note below) [R] · MATCH
step 3:      expected DERIVED claims 3a-3f (with NOTE-1 3f natural-density wording) to hold · got 3a HOLDS, 3b HOLDS, 3c HOLDS, 3d HOLDS, 3e HOLDS (ordered (x^2, z, y^2) 1-to-1; unordered {a, b} 2-to-1 on primitive Pythagorean z = w^2, T1/T2 precision note), 3f HOLDS unconditionally in natural density (T1 log-scale note on "rad ~ t^3") [R] · MATCH
step 4:      expected c<100: 6 4 4 2 0 0; c<1000: 31 17 14 8 3 1; c<10000: 120 74 50 22 8 3; 44 on surface, 10 on t line · got [6, 4, 4, 2, 0, 0], [31, 17, 14, 8, 3, 1], [120, 74, 50, 22, 8, 3], 44 on surface, 10 on t line from independent stdlib Python recount [R] · MATCH
step 5:      expected t=2,8,49,64,1025,4375,4096 above 1 (1.2263, 1.1757, 1.2040, 1.0552, 1.2407, 1.3201, 1.0250) and t=2048 below 1 (0.9566) · got 1.2263 (True), 1.1757 (True), 1.2040 (True), 1.0552 (True), 1.2407 (True), 1.3201 (True), 1.0250 (True), 0.9566 (False) [R] · MATCH
step 6:      expected R8-R12 carried lines FOUND | NOT_FOUND | BLOCKED with R4 read depth · got R8 FOUND (FULL_TEXT), R9 FOUND (FULL_TEXT), R10 FOUND (FULL_TEXT of entry page), R11 FOUND (FULL_TEXT), R12 FOUND on both MathWorld and Wikipedia (FULL_TEXT) [C] · MATCH
step 7:      expected source (quote + id) or NONE_FOUND with queries tried · got NONE_FOUND for the explicit 1-parameter sequence ((8^i - 1)^2, 4*8^i, (8^i + 1)^2) across 9 web queries and primary texts; PARTIAL LIFT FOUND [C]: the 2-variable transfer ((A - B)^2, 4AB, (A + B)^2) is written down in van der Horst (2010, Section 2.3, p. 19) and Martin and Miao (arXiv:1409.2974, Section 2.4), and applying van der Horst's odd-C rule to (1, 8^(2m+1), 8^(2m+1)+1) yields the odd-i half · MATCH (stop rule met)
step 8:      expected a break of an OBSERVED number in L, S, E or I, or NONE_FOUND with what was tried · got NONE_FOUND across independent stdlib recomputation of every OBSERVED count, table, cluster, correlation, mean, family range, tree depth count, and pixel-by-pixel PNG decode (plus 80-digit exact tie check on Spearman: +0.01798743 float64 vs +0.01798795 exact, both +0.018 at 3 d.p.) [R] · MATCH (stop rule met)
new:         (N1) van der Horst (2010, Section 2.3, p. 19) and R8 itself (Martin and Miao 2014, Section 2.4) record the lifted polynomial transfer (b - a)^2 + 4ab = c^2; (N2) live Wikipedia R9 also carries (1, 2^(6n) - 1, 2^(6n)) = (1, 8^(2n) - 1, 8^(2n)) via 9 | (2^(6n) - 1); (N3) two minor prose precision notes in docs/abc_shadow_2026-12-17.md (Section S line 121 ordered vs unordered Pythagorean pairs, already noted at lines 157-159; Section P line 41 "rad ~ t^3" holds on the log scale log rad ~ 3 log t, not rad / t^3 -> 1); (N4) IEEE float64 breaks 2 exact ties in sb_length / log c on the 3,043 surface points without changing the rounded +0.018; (N5) CLAUDE.md schema and rules checked across all 8 run files (human_interest null, ai_interest labelled or null, stdlib only, --small reproducible)
not checked: dispatch/returns/WO-ABCREVIEW1/Kimi.md (never opened); dispatch/returns/WO-ABCREVIEW1/GPT.md during Steps 1-8 (opened only after locking Steps 1-8 per NOTE-1); R9 counts for c < 10^5 and c < 10^6; line past t = 10^4 and surface past reduced y = 100; formal Isabelle .thy proof files behind R10
```

## Blind Review Evidence (Steps 1-8, locked before reading GPT.md)

### Step 1 — Reproduce and SHA-256 Verification

```text
OBSERVED [R]  Checked out JinnZ2/explorative-math at 953a471be64afe903d9b2b4e7a73ff4572b4f8ce
              (confirmed refs/pull/29/head == 953a471be64afe903d9b2b4e7a73ff4572b4f8ce,
              full clone, shallow: false, commit a2b6ac0ca66ac93fa274814828b225f2c4e24bd9 present).
OBSERVED [R]  Ran `python3 experiments/abc_shadow.py` then `git status --short`: empty output
              (0 modified or untracked files; gzip mtime=0 deterministic).
              Also ran `python3 experiments/abc_shadow.py --small` then `git status --short`:
              empty output (0 modified or untracked files).
OBSERVED [R]  SHA-256 digests at 953a471be64afe903d9b2b4e7a73ff4572b4f8ce (all 5 match NOTE-1):
              cec3dbff91546abd09fe392237460551b81b26db8aa77c7b20b8416cc426c737  experiments/abc_shadow.py
              ef4e53e267021aa372cbbac14685cee41c2fcd66e3b0f1e6d0200f267851f1e1  runs/abc_shadow_line_seed0.json.gz
              4d6ed81eda9f811e111d8601e83c7391313f5ad0a2c431a91461462768e244ff  runs/abc_shadow_surface_seed0.json.gz
              6fd3755fc919d5c224f8a1d86d1c0c230e6135d3c8c2047c01e7478deb148ade  runs/abc_shadow_outside_seed0.json
              39d0026808c0d75728c86de5d15ecb2c1e062142d82be8c619d3e9a0e4a5c3a5  runs/abc_shadow_tree_seed0.json.gz
VERDICT       MATCH
```

### Step 2 — Full Test Suite

```text
OBSERVED [R]  Ran `python3 -m unittest discover -s tests > out.txt 2>&1` (exit code 0) and
              `python3 -u -m unittest discover -s tests > out_unbuf.txt 2>&1` (exit code 0).
              Also ran `python3 claims/check.py --strict` (exit code 0, violations: none).

              Literal `tail -3 out.txt` (default buffered stdout, where test_claims stdout
              flushes at exit after unittest's unbuffered stderr summary on lines 3-5):
                ## claims
                - **C1** [OBSERVED · SUPPORTED · PATTERN · tier FLOAT · field R_float] Coxeter's spherical eq 5.1, tan(n theta) = (1 + sec(2 pi / w)) tan(theta) with w from the chain's own dihedral angle (carried from REFERENCES R5), holds in bounded cross-multiplied form, cos(d) sin(n t) cos(t) - (1 + cos(d)) sin(t) cos(n t) = 0, on every rotation plane of the N=24 (1, 7, 12) 5-cell (4-simplex) chain (labelled 6D 5-cells in the run; points span 5 = n, in Coxeter's setting), n=5, within tol 1e-9. On the 90-degree plane (turn 12) both tangents are undefined; only the bounded form is asserted there.
                - **C2** [OBSERVED · UNDETERMINED · PATTERN · tier FLOAT · field R_float] eq 5.1 does not settle the three other 6D 5-cell chains N=18 (1,5,8), N=28 (1,8,13), N=28 (5,9,12): D holds, E fails on every plane, and each chain spans 6 with n 5, outside Coxeter's setting.

              Lines 3-5 of `out.txt` AND literal `tail -3 out_unbuf.txt` (`python3 -u`):
                Ran 634 tests in 39.073s

                OK

              DISAGREEMENT_TRIAGE on the literal `tail -3` line position: DISSOLVED at T2
              (buffered vs unbuffered stdout/stderr interleaving when redirecting to a file;
              unittest writes `Ran 634 tests` + `OK` to stderr, while `test_claims` prints to
              block-buffered stdout).
VERDICT       MATCH (634 tests run, exit 0, OK)
```

### Step 3 — Verification of DERIVED Claims (3a-3f)

```text
3a  HOLDS (DERIVED [R])
    Let a = (t - 1)^2, b = 4t, c = (t + 1)^2 for integer t >= 2. Since a + b = c, any common
    prime divisor p of (a, b, c) divides gcd((t - 1)^2, 4t). No odd prime p can divide both t
    and t - 1 because gcd(t, t - 1) = 1; hence gcd(a, b, c) is a power of 2.
    - If t is even, t - 1 is odd, so (t - 1)^2 is odd and gcd(a, b, c) = 1.
    - If t is odd, write t = 2m + 1 (m >= 1): then a = 4m^2, b = 4(2m + 1), c = 4(m + 1)^2.
      Dividing by 4 gives (m^2, 2m + 1, (m + 1)^2), and gcd(m, 2m + 1) = gcd(m, 1) = 1, so
      gcd(m^2, 2m + 1) = 1 and gcd(a, b, c) = 4.

3b  HOLDS (DERIVED [R])
    For a reduced coprime triple x^2 + z = y^2 with integers x >= 1, z >= 1, y >= 2 and
    gcd(x^2, z) = gcd(z, y^2) = gcd(x^2, y^2) = 1, the integers x, z, y are pairwise coprime,
    and rad(n^2) = rad(n). Therefore:
      rad(x^2 * z * y^2) = rad(x) * rad(z) * rad(y) = (x / k(x)) * (z / k(z)) * (y / k(y))
                         = (x * z * y) / K,   where k(n) = n / rad(n) and K = k(x) k(z) k(y).
    Since y >= 2 implies rad(x^2 * z * y^2) >= 2 > 1, q = log(y^2) / log(rad) > 1 holds if and
    only if y^2 > (x * z * y) / K, which (dividing by y * K > 0) is equivalent to K * y > x * z.

3c  HOLDS (DERIVED [R])
    For t = 8^i (i >= 1), t is even, so by 3a the triple is already reduced with x = t - 1,
    z = 4t = 2^(3i + 2), y = t + 1. Thus rad(z) = 2 and k(z) = 4t / 2 = 2t.
    Since 8 = -1 (mod 9), 8^i = (-1)^i (mod 9), so 9 divides t - 1 (even i) or t + 1 (odd i).
    An integer divisible by 9 has k(n) = n / rad(n) >= 3, so k(t - 1) * k(t + 1) >= 3.
    Hence K = k(x) * k(z) * k(y) >= 3 * 2t = 6t, giving:
      K * y >= 6t * (t + 1) > 4t * (t - 1) = x * z   for every t >= 1,
    so q > 1 for every i >= 1 by 3b.

3d  HOLDS (DERIVED [R])
    For t = 2^j (j >= 2, so t >= 4 is even), x = t - 1, z = 4t = 2^(j + 2), y = t + 1, and
    k(z) = 2t. By 3b, q > 1 <=> k(t - 1) * k(t + 1) * 2t * (t + 1) > 4t * (t - 1), i.e.,
      k(t - 1) * k(t + 1) > 2(t - 1) / (t + 1).
    For every t >= 4, 6/5 <= 2(t - 1) / (t + 1) < 2. Because t - 1 and t + 1 are both odd:
    - If both t - 1 and t + 1 are squarefree, k(t - 1) = k(t + 1) = 1, so the product is
      1 < 6/5 <= 2(t - 1)/(t + 1), giving q < 1.
    - If either t - 1 or t + 1 is not squarefree, some odd prime square p^2 >= 9 divides it,
      so k(t - 1) * k(t + 1) >= p >= 3 > 2 > 2(t - 1)/(t + 1), giving q > 1.

3e  HOLDS on ordered triples (x^2, z, y^2) (DERIVED [R]; T1/T2 precision note on unordered {a, b})
    Let U = {(u, v) in Z^2 : u > v >= 1, gcd(u, v) = 1} and
        T_ord = {(x, z, y) in Z^3 : x >= 1, z >= 1, y > x, x^2 + z = y^2, gcd(x, y) = 1}.
    Note gcd(x, y) = 1 <=> gcd(x^2, y^2 - x^2) = 1. Every (x, z, y) in T_ord splits by parity:
    - Case 1 (x, y both odd): set u = (y + x)/2, v = (y - x)/2. Since x and y are both odd,
      u and v are integers with u + v = y (odd), so u and v have opposite parity, u > v >= 1,
      and any common divisor of u, v divides u + v = y and u - v = x, so gcd(u, v) = 1.
      Reduction has g = 1 and recovers ((u - v)^2, 4uv, (u + v)^2) = (x^2, y^2 - x^2, y^2).
    - Case 2 (x, y opposite parity): set u = x + y (odd), v = y - x (odd). Then u > v >= 1;
      any common divisor of u, v divides u + v = 2y and u - v = 2x, and since u, v are odd,
      gcd(u, v) | gcd(x, y) = 1. Reduction has g = 4 and recovers (((u-v)/2)^2, uv, ((u+v)/2)^2)
      = (x^2, y^2 - x^2, y^2).
    The two parity cases partition both U and T_ord, establishing a strict bijection U <-> T_ord.
    Precision note (T1/T2, non-defect): if triples are viewed as unordered abc triples {a, b}
    with a < b and a + b = c ("a and c both squares" vs "c a square and at least one of a, b a
    square"), primitive Pythagorean triples x^2 + w^2 = y^2 (occurring when u, v are both
    squares) appear twice in T_ord as (x^2, w^2, y^2) and (w^2, x^2, y^2). The report itself
    states this explicitly at lines 157-159 and in `enum_part` (`3,043 - 40 [at y=100] - 16
    [Pythagorean swaps for y < 100] = 2,987` unordered surface triples with c < 10^4).

3f  HOLDS unconditionally on NOTE-1 wording "q tends to 2/3 in natural density" (DERIVED [R])
    For t >= 2, reduced c = y^2 satisfies (t + 1)^2 / 4 <= c <= (t + 1)^2, so
      log c = 2 log t + O(1).
    For the reduced radical R = rad(x) rad(z) rad(y):
    - Upper bound on R (hence lower bound on q for ALL t): R <= rad(t - 1) * rad(4t) * rad(t + 1)
      <= 2 * (t - 1) * t * (t + 1) < 2 t^3, so log R < 3 log t + log 2 and
      q(t) > (2 log t + O(1)) / (3 log t + log 2) = 2/3 - O(1 / log t) for every t >= 2.
    - Lower bound on R in natural density: for any n >= 1, write n = m * s where s = s(n) is
      the powerful (squarefull) part of n (every p | s has p^2 | s). Then k(n) = n / rad(n) <= s(n).
      Because sum_{s powerful} 1 / s = prod_p (1 + 1/p^2 + 1/p^3 + ...) = prod_p (1 + 1/(p(p-1)))
      < infinity, for any B >= 1 the number of n <= N + 1 with k(n) > B is at most
      sum_{s powerful, s > B} floor((N + 1) / s) <= (N + 1) * sum_{s powerful, s > B} 1 / s.
      Since every powerful s has the form a^2 b^3, sum_{s > B} 1 / s = O(B^(-1/2)).
      Taking B = (log N)^4 (or any B -> infinity with B = t^(o(1))), the exceptional set
      E_N = {2 <= t <= N : max(k(t - 1), k(t), k(t + 1)) > (log N)^4} satisfies
        |E_N| / N <= 3 * O((log N)^(-2)) -> 0   as N -> infinity.
      For every N^(1/2) <= t <= N outside E_N, K(t) <= 2 * (log N)^12, so
        R(t) >= x * z * y / K(t) >= ((t - 1) * t * (t + 1) / 4) / (2 * (log N)^12),
      whence log R(t) >= 3 log t - O(log log t) and |q(t) - 2/3| = O(log log t / log t) -> 0.
      Therefore, for every epsilon > 0, {t >= 2 : |q(t) - 2/3| > epsilon} has natural density 0.
    Minor notation note (T1, non-defect) on report line 41: "rad ~ t^3" in analytic notation
    usually denotes rad / t^3 -> 1, which fails even at squarefree odd t (where R = (t^3 - t)/4)
    or divisible-by-4 t; what holds and drives q -> 2/3 is the logarithmic asymptotic
    log rad ~ 3 log t in natural density.
```

### Step 4 — Independent Recount [R] (`c < 10,000`)

```text
OBSERVED [R]  Wrote an independent stdlib-only sieve and enumerator (without importing
              abc_shadow.py or emlib.py) iterating over all coprime 1 <= a < b with
              c = a + b < 10,000, deciding q > p/r by exact integer powers c^r > rad(abc)^p
              for (p/r) in {1/1, 21/20, 11/10, 6/5, 13/10, 7/5}:

              bound       q>1   >1.05  >1.1   >1.2   >1.3   >1.4
              c < 100       6       4     4      2      0      0   (expected: 6 4 4 2 0 0)
              c < 1000     31      17    14      8      3      1   (expected: 31 17 14 8 3 1)
              c < 10000   120      74    50     22      8      3   (expected: 120 74 50 22 8 3)

OBSERVED [R]  Among the 120 coprime triples with c < 10,000 and q > 1:
              - c is a square and (a is a square or b is a square): 44 (expected: 44)
              - lies on the v = 1 line (reduced shadows of t = 2..10,000 with c < 10,000):
                10 (expected: 10), namely:
                  t=2: (1, 8, 9),       t=8: (32, 49, 81),      t=26: (104, 625, 729),
                  t=48: (192, 2209, 2401), t=49: (49, 576, 625), t=64: (256, 3969, 4225),
                  t=80: (320, 6241, 6561), t=81: (81, 1600, 1681), t=99: (99, 2401, 2500),
                  t=161: (161, 6400, 6561).
                The 3 both-addends-square triples where the line's x^2 is the larger addend
                are (49, 576, 625) [t=49], (256, 3969, 4225) [t=64], and (81, 1600, 1681) [t=81].
VERDICT       MATCH
```

### Step 5 — Spot Recompute [R]

```text
OBSERVED [R]  Independent stdlib recomputation from reduced ((t-1)^2, 4t, (t+1)^2), exact
              c > rad integer check, and IEEE-754 log(c) / log(rad):

              t       g   reduced (a, b, c)              rad        q (4 d.p.)   q > 1   expected
              2       1   (1, 8, 9)                      6          1.2263       True    1.2263 (above 1)
              8       1   (49, 32, 81)                   42         1.1757       True    1.1757 (above 1)
              49      4   (576, 49, 625)                 210        1.2040       True    1.2040 (above 1)
              64      1   (3969, 256, 4225)              2730       1.0552       True    1.0552 (above 1)
              1025    4   (262144, 1025, 263169)         23370      1.2407       True    1.2407 (above 1)
              4375    4   (4782969, 4375, 4787344)       114870     1.3201       True    1.3201 (above 1)
              4096    1   (16769025, 16384, 16785409)    11098710   1.0250       True    1.0250 (above 1)
              2048    1   (4190209, 8192, 4198401)       8388606    0.9566       False   0.9566 (below 1)
VERDICT       MATCH
```

### Step 6 — Source Verification of `REFERENCES/related_studies.md` R8-R12

```text
R8   https://arxiv.org/abs/1409.2974 (ABSTRACT) and https://ar5iv.labs.arxiv.org/html/1409.2974 (FULL_TEXT)
     status: FOUND [C] · read depth: FULL_TEXT (60,000 chars, Greg Martin and Winnie Miao, "abc triples")
     quote (Section 1, Introduction):
       "One such example is (a,b,c)=(1,9^{n}-1,9^{n}): since 9^{n}-1\equiv 1^{n}-1\equiv 0 (mod 8),
        we see that 8 divides 9^{n}-1 for every positive integer n. Writing b=2^{3}k for some
        positive integer k, we calculate that R(abc)=R(a)R(b)R(c)=1\cdot R(2^{3}k)\cdot 3 is at
        most 2k\cdot 3=6k, which is less than c=8k+1 for every n."

R9   https://en.wikipedia.org/wiki/Abc_conjecture
     status: FOUND [C] · read depth: FULL_TEXT
     quotes:
       - Table "Distribution of triples with q > 1" (citing Bart de Smit / ABC@home):
         c < 10^2: 6, 4, 4, 2, 0, 0; c < 10^3: 31, 17, 14, 8, 3, 1;
         c < 10^4: 120, 74, 50, 22, 8, 3; c < 10^5: 418, 240, 152, 51, 13, 6;
         c < 10^6: 1,268, 667, 379, 102, 29, 11.
       - Table "Highest-quality triples": Rank 1, q = 1.6299, a = 2, b = 3^10 * 109, c = 23^5
         (Eric Reyssat).
       - Lead section verbatim: "The abc conjecture is an integer analogue of the Mason-Stothers
         theorem for polynomials."

R10  https://isa-afp.org/entries/Mason_Stothers.html
     status: FOUND [C] · read depth: FULL_TEXT (AFP entry page, Manuel Eberl, Dec 21, 2017;
     formal Isabelle .thy proof files not read, matching R10's own status note)
     quote:
       "In short, the statement of the theorem is that three non-zero coprime polynomials A, B, C
        over a field which sum to 0 and do not all have vanishing derivatives fulfil
        max{deg(A), deg(B), deg(C)} < deg(rad(ABC)) where rad(P) denotes the radical of P, i. e.
        the product of all unique irreducible factors of P."

R11  https://en.wikipedia.org/wiki/Stern%E2%80%93Brocot_tree
     status: FOUND [C] · read depth: FULL_TEXT
     quotes:
       - Lead: "...discovered independently by Moritz Stern (1858) and Achille Brocot (1861)."
       - Lead: "Every positive rational number appears exactly once in the tree..."
       - Section "Relation to continued fractions": "Every positive rational number q may be
         represented as a finite simple continued fraction [a0; a1, ..., ak] ... reach the root
         [1;] = 1/1 of the tree (in a0 + ... + ak - 1 steps to be precise)."

R12  https://mathworld.wolfram.com/PythagoreanTriple.html and
     https://en.wikipedia.org/wiki/Tree_of_primitive_Pythagorean_triples
     status: FOUND [C] (both URLs) · read depth: FULL_TEXT on both
     quotes:
       - MathWorld eqs. (2)-(8): gives U = [[1, 2, 2], [-2, -1, -2], [2, 2, 3]],
         A = [[1, 2, 2], [2, 1, 2], [2, 2, 3]], D = [[-1, -2, -2], [2, 1, 2], [2, 2, 3]]
         applied on the right to row vector (a_0, b_0, c_0) with a_0 odd and b_0 even:
         "Roberts (1977) proved that (a,b,c) is a primitive Pythagorean triple iff
          (a,b,c)=(3,4,5)M, where M is a finite product of the matrices U, A, D (Hall 1970)."
       - Wikipedia: root (3, 4, 5), unique path per primitive Pythagorean triple, citing
         B. Berggren (1934), F. J. M. Barning (1963), and A. Hall (1970).
```

### Step 7 — Open Literature Search for `t = 8^i` on `(t - 1)^2 + 4t = (t + 1)^2`

```text
RESULT        NONE_FOUND for the explicit 1-parameter closed-form family
              ((8^i - 1)^2, 4 * 8^i, (8^i + 1)^2) written down as a single indexed sequence;
              PARTIAL LIFT FOUND [C] for the underlying 2-variable transfer identity and its
              odd-exponent half.

QUERIES TRIED (9 web queries across 3 search calls + full-text inspection of R8, R9, and
              van der Horst 2010):
  1. abc triples infinite family 8^n - 1 square 8^n + 1 square
  2. abc conjecture infinite family (t-1)^2 + 4t = (t+1)^2
  3. abc triples Mason Stothers polynomial identity (t-1)^2 4t (t+1)^2
  4. abc triples infinite families 2^(3n) 8^n 9 divides
  5. abc triples (2^n - 1)^2 (2^n + 1)^2 quality greater than 1
  6. Browkin Brzezinski Nitaj infinite family abc triples squares 4t
  7. abc triples 32 49 81 256 3969 4225 infinite family
  8. abc triples (8^n - 1)^2 (8^n + 1)^2
  9. van der Horst polynomial transfers (b-a)^2 + 4ab = c^2 abc triples

PRIMARY SOURCES FOUND FOR THE LIFTED IDENTITY AND BASE SEQUENCES [C]:
  1. J. P. van der Horst, "Finding ABC-triples using Elliptic Curves", Master's thesis
     (advisor Bart de Smit), Universiteit Leiden, August 27, 2010,
     https://www.universiteitleiden.nl/binaries/content/assets/science/mi/scripties/vanderhorstmaster.pdf
     (read depth: SECTION, pp. 1-21, Chapter 1 and Chapter 2 through Section 2.4.2).
     Section 2.3 ("Transfer method", p. 19) writes down the exact 2-variable surface identity
     as an abc-triple transfer:
       "For example, when we have an ABC-triple (A, B, C) with C an odd number, then A * B is
        even and we can use the transfer ((A - B)^2, 4AB, (A + B)^2). Since A + B is odd, 4AB
        and (A + B)^2 are coprime and the necessary factor 2 is involved in the term 4AB. So
        compared to the transfer (A^2, (A + B)(B - A), B^2) the radical is the same, but the
        advantage is that the largest number now is (A + B)^2 rather than B^2."
  2. Greg Martin and Winnie Miao, "abc triples", arXiv:1409.2974 (R8, read depth: FULL_TEXT),
     Section 2.4 ("Transfer method", citing van der Horst [43, Section 2.3]), explicitly lists
     the same transfer:
       "(b - a)^2 + 4ab = c^2"
  3. Connection to t = 8^i (DERIVED [R] from [C]):
     - At A = 1, B = t, C = t + 1, van der Horst's transfer ((A - B)^2, 4AB, (A + B)^2) is
       identically ((t - 1)^2, 4t, (t + 1)^2).
     - For odd i = 2m + 1, (A, B, C) = (1, 8^i, 8^i + 1) has C = 8^(2m+1) + 1 odd and divisible
       by 9, so (1, 8^i, 8^i + 1) is already a folklore abc-triple (also tabulated in Gherga,
       Siksek et al. / arXiv:2301.01376v2 Corollary 3.12), and van der Horst's odd-C transfer
       directly produces ((8^i - 1)^2, 4 * 8^i, (8^i + 1)^2).
     - For even i = 2m, (1, 8^(2m) - 1, 8^(2m)) = (1, 2^(6m) - 1, 2^(6m)) is carried on
       Wikipedia (R9), whereas (1, 8^(2m), 8^(2m) + 1) is in general NOT an abc-triple (e.g.,
       i = 2: (1, 64, 65) has rad = 130 > 65); there ((8^i - 1)^2, 4 * 8^i, (8^i + 1)^2) gets
       its factor of 9 from A - B = 1 - 8^(2m) rather than A + B.
     - Neither van der Horst (2010) nor Martin and Miao (2014) writes out the specialized
       sequence t = 8^i on (t - 1)^2 + 4t = (t + 1)^2 explicitly.
```

### Step 8 — Open Break Attempt Across Sections L, S, E, and I

```text
RESULT        NONE_FOUND (no printed OBSERVED number in docs/abc_shadow_2026-12-17.md Sections
              L, S, E, or I broke under independent recomputation).

WHAT WAS TRIED [R] (all in stdlib Python, without calling abc_shadow.py functions):
  1. Section P / L tail mean: recomputed mean(q) over t = 9901..10000 -> 0.71076015...
     (rounds to 0.711, matching line 46).
  2. Section L counts and parity split (t = 2..10000):
     - Exact integer threshold counts: [78, 45, 26, 7, 1, 0] (matches lines 60-61).
     - Parity split: even 42 of 5,000; odd 36 of 4,999 (matches line 62).
     - Criterion check K * y > x * z vs y^2 > rad on all 9,999 values: 0 disagreements (line 58).
     - Unreduced vs reduced radical on all 9,999 values: 0 differences.
     - Largest square-content factor argmax(kx, kz, ky) across the 78 hits: checked for ties
       first — 0 ties among the 78 hits, strict counts z: 41, y: 20, x: 17 (matches lines 63-64).
     - Top 7 shadows table (lines 70-77): all 7 t values, reduced triples, factorizations, and
       4-d.p. q values match to the last printed digit.
     - Adjacency clusters (lines 85-90): counted hits h in {2..10000} with h-1 or h+1 also in
       hits -> 40 of 78 (matches line 85); verified every named cluster (48-49, 242-244,
       1024-1025, 2400-2402, 4374-4375, 6859-6860, 9800-9801) and t = 8749 (4374^2 + 8749 =
       4375^2, q = 1.0772 > 1, entering through y = 4375).
     - Powers of 2 up to 10,000 (lines 93-99): 13 values (2^1 .. 2^13); exactly 6 above 1
       ({2, 8, 64, 512, 1024, 4096}) and 7 below 1 ({4, 16, 32, 128, 256, 2048, 8192}).
     - Powers of 8 lower bound (line 109): log((8^i + 1)^2) / log(2(8^(2i) - 1)/3) gives
       1.175655... -> 1.1757 at i = 1 and 1.002438... -> 1.00244 at i = 40.
  3. Section S surface counts, paths, and correlations (reduced y <= 100):
     - Enumerated coprime u > v >= 1 with reduced y <= 100 -> 3,043 points; threshold counts
       [47, 26, 20, 8, 2, 1] (matches lines 124-126); top 3 triples and q values match lines
       127-129 (1.4557, 1.3376, 1.2920).
     - Line decomposition (`rows_and_hits_by_line`, lines 138-142):
       v = 1: 148 rows, 10 hits (6.756% -> 6.8%);
       x = 1: 99 rows, 19 hits (19.191% -> 19.2%);
       other: 2,798 rows, 19 hits (0.679% -> 0.7%);
       overlap {(2,1), (3,1)} = 2 rows, 1 hit ((2,1)), reconciling 148 + 99 + 2798 - 2 = 3,043
       and 10 + 19 + 19 - 1 = 47.
     - Stern-Brocot words on x = 1 (line 155): checked all 99 rows with x = 1; every word is
       either R L^(v-1) (when u = v + 1, opposite parity, 49 rows) or R L^k R with k = (v-1)/2
       (when u = v + 2, both odd, 50 rows).
     - Primitive Pythagorean points on surface: 32 points (16 unordered pairs), Berggren inverse
       step unique at every step back to (3, 4, 5), both (7, 24, 25) and (24, 7, 25) give UU.
     - Spearman rank correlations and means (lines 165-171):
       Tested BOTH IEEE-754 float64 and 80-digit exact decimal arithmetic (`decimal.Decimal`
       with `prec=80`) to check whether float rounding creates or breaks ties in `q` or
       `sb_length / log c`:
         - `q`: 1 exact tie pair among 3,043 points; 0 ULP-broken ties in float64.
           Spearman(q, sb_length) = -0.018995... (-0.019);
           Spearman(q, sb_runs)   = -0.232325... (-0.232);
           Spearman(q, berggren)  = -0.052126... (-0.052 on 32 points).
         - `sb_length / log c`: 2 exact algebraic ties (where (s1, y1) = (k*s0, y0^k)) are
           broken by 1 ULP in float64 (`+0.01798743` in float64 vs `+0.01798795` in 80-digit
           exact arithmetic); BOTH round to `+0.018` at 3 decimal places.
         - Means: 18.9635 (18.96), 26.6170 (26.62), 3.8166 (3.82), 2.5957 (2.60),
           2.2903 (2.29), 3.3771 (3.38) — all 6 match lines 169-171.
  4. Section E outside checks (lines 182-199):
     - Base rate: sum_{3 <= c < 10000} phi(c)/2 = 15,196,742 coprime triples; distinct unordered
       surface triples with c < 10,000 = 2,987; 2,987 / 15,196,742 = 0.0196555% (0.0197%);
       44 / 120 = 36.666...% (36.7%).
     - Family (1, 9^n - 1, 9^n) for n = 1..20: factored 9^n - 1 independently for all 20;
       c > rad holds for all 20; min q is n = 19 at 1.006889... (1.0069), max q is n = 5 at
       1.323526... (1.3235); all 20 have a = 1 = x^2 (on x = 1 line), and only n = 1 lies on
       the t line.
  5. Section I tree node counts and PNG byte/pixel verification (lines 204-213):
     - Recomputed Stern-Brocot subtree below 2/1 for depths 0..10 (2,047 nodes): hits by depth
       are [1, 0, 1, 1, 1, 1, 5, 2, 3, 4, 8] (matches line 213).
     - Decoded IHDR, IDAT (zlib), and CRC-32 of every PNG in docs/abc_shadow_images/
       (tree_depth00.png .. tree_depth10.png and grid_uv_256.png): 0 CRC errors, dimensions
       2^k x 8(k+1) and 256 x 256 exact, every pixel RGB value matches the declared color(q)
       rule, and every tree_depth{k}.png equals tree_depth{k+1}.png with its bottom 8 rows
       removed and adjacent column pairs merged (0 mismatched pixels).
```

## NOTE-1 Post-Blind Comparison Against GPT Return (JinnZ2 PR #913)

### Blind Lock and Provenance

- Blind prefix lock: lines 1..382 of this file (`dispatch/returns/WO-ABCREVIEW1/Perplexity-Gemini.md`) are byte-for-byte identical to `/tmp/abcreview1_steps1_8_blind.md`, SHA-256 `c9f1d8aeb2e55a6d236dbdbf37a28596406f4235d1ae7fdb97272a1a16ae5a38`, written and locked read-only before fetching or reading `GPT.md` (`head -n 382 dispatch/returns/WO-ABCREVIEW1/Perplexity-Gemini.md | sha256sum` reproduces `c9f1d8aeb2e55a6d236dbdbf37a28596406f4235d1ae7fdb97272a1a16ae5a38`) [OBSERVED].
- GPT return read after lock: `JinnZ2/JinnZ2` PR `#913` head `2ef0f88cb836b2f6b1f6732e53bd4f950fba451e`, path `dispatch/returns/WO-ABCREVIEW1/GPT.md`, SHA-256 `16d29bd8e6eefc1f74f1d2a5c0b00c1b54fb5d7619cb3cdfaf0fc90d9864f528`, read depth `FULL_TEXT` [OBSERVED]. Because PR `#913` is not merged onto `main` (`a127e114ac9dc2d25e3fe284e6e0c49d709cfd8d`, resynced from `1426f484fb04229fef2c1c281b6aefe8ddf4007d` with zero changes to `WO-ABCREVIEW1`), relevant `GPT.md` lines are quoted inline below per `DISAGREEMENT_TRIAGE.md` guard `G6`.
- Kimi blind rule: `dispatch/returns/WO-ABCREVIEW1/Kimi.md` was NOT opened or read at any time [OBSERVED].
- Dated post-lock self-erratum (2026-12-18 UTC) on Gemini's own Step 5 display row (line 216 above): for `t = 4096`, `rad(x * z * y) = rad(4095) * rad(16384) * rad(4097) = 1365 * 2 * 4097 = 11184810`, whereas line 216 transcribed `11098710`. Both `q = log(16785409) / log(11184810) = 1.0250124281817603` (`1.0250`) and `above 1 = True` are unchanged; lines 1..382 are kept unedited beside this dated note to preserve the pre-read blind digest [OBSERVED].

### One Line Per GPT Finding (AGREE | DISAGREE + DISAGREEMENT_TRIAGE Row)

```text
GPT-F1  (GPT.md:1,29 — REVIEW_FAIL on b37837ea due to Break E1 7->10, 3f density wording, AI_LINE bound): AGREE on b37837ea · Triage: DISSOLVED at T3 (two commits: b37837ea had the 3-triple defect; 953a471b fixes all three items -> REVIEW_PASS on 953a471b; residue NONE)
GPT-F2  (GPT.md:23,34-45 — Step 1: 5 SHA-256 digests matched at b37837ea; git status [NC] under TLS block): AGREE · Triage: DISSOLVED at T3/T4 (T3: b37837ea vs 953a471b accounts for the 3 updated file hashes while surface and tree hashes match across both; T4: full git clone verifies git status empty; residue NONE)
GPT-F3  (GPT.md:24,47-54 — Step 2: 12/12 target tests OK; full 633-test suite HOLD [NC] without git history): AGREE · Triage: DISSOLVED at T3/T4 (T3: 953a471b adds 13th target test -> 634 tests; T4: non-shallow git clone runs full suite OK including test_calibration_ledger; residue NONE)
GPT-F4  (GPT.md:58-65 — Step 3a, 3b, 3c, 3d: all HOLDS; k(n)=n/rad(n) defined label; 3c lower-bound -> 1 does not prove q(8^i) -> 1): AGREE · Triage: PASSED T1-T4, identical verdict and proof structure (residue NONE)
GPT-F5  (GPT.md:67 — Step 3e: HOLDS for oriented square-leg (x^2, z, y^2), 2-to-1 on unordered Pythagorean triples): AGREE · Triage: DISSOLVED at T1 (split ordered surface point (x^2, z, y^2) vs unordered abc triple {a, b}; matches Gemini 3e note; residue NONE)
GPT-F6  (GPT.md:25,69 — Step 3f + AI_LINE: BREAKS as pointwise limit or ratio rad/t^3 -> 1, HOLDS in natural density; AI_LINE bound vs actual q): AGREE · Triage: DISSOLVED at T1/T2/T3 (T1: rad ~ t^3 ratio vs log rad ~ 3 log t; T2: natural-density vs pointwise limit; T3: 953a471b updates 3f and AI_LINE, leaving only shorthand rad ~ t^3 on report line 41; residue NONE)
GPT-F7  (GPT.md:26-27,73,205-220 — Steps 4-5: [6,4,4,2,0,0], [31,17,14,8,3,1], [120,74,50,22,8,3], 44 surface hits, 15,196,742 coprime triples, 2,987 surface triples, 8 spot q/flags): AGREE · Triage: PASSED T1-T4, exact numerical match across all counts and spot checks (residue NONE)
GPT-F8  (GPT.md:28,77-85 — Step 6: R8-R12 all FOUND at SECTION/ABSTRACT; ar5iv BLOCKED): AGREE · Triage: DISSOLVED at T4 (input depth SECTION/ABSTRACT/BLOCKED in GPT sandbox vs FULL_TEXT in Gemini run; both establish FOUND on all five carried citations; residue NONE)
GPT-F9  (GPT.md:29,89-98 — Step 7: NONE_FOUND across 7 queries for explicit ((8^i-1)^2, 4*8^i, (8^i+1)^2) family): AGREE · Triage: DISSOLVED at T4 (both find NONE_FOUND on the explicit 1-parameter t=8^i formula; Gemini's FULL_TEXT read of R8 Section 2.4 and SECTION read of van der Horst 2010 Section 2.3 add the 2-variable parent transfer ((A-B)^2, 4AB, (A+B)^2); residue NONE)
GPT-F10 (GPT.md:30,102-128 — Step 8 Break E1: n_on_line 7 -> 10 on (49,576,625), (81,1600,1681), (256,3969,4225); proposed any(...) fix; L/S/I held): AGREE · Triage: DISSOLVED at T3/T4 (T3: 953a471b applies GPT's exact any(...) fix so E now records 10; T4: Gemini also verified Berggren paths, Spearman rank correlations, and committed PNG bytes marked [NC] by GPT; residue NONE)
```

### Structured DISAGREEMENT_TRIAGE Records (G6 Inline Quotes from PR #913)

```text
Item: WO-ABCREVIEW1-T1 — Overall verdict and Break E1 (GPT-F1, GPT-F10)
  Side A (GPT, JinnZ2 PR #913 @ 2ef0f88c, GPT.md:1,102-111):
    "REVIEW_FAIL" / "report section E says '44 on the surface, 7 on the t line'; run E n_on_line=7. In enum_part lines 532-535, square a is preferred if both a and b are squares. ... Independent direct enumeration yields 10, preserves all other counts, and identifies exactly three false negatives: 49 576 625 (t=49), 81 1600 1681 (t=81), 256 3969 4225 (t=64)."
  Side B (Gemini, WO-ABCREVIEW1 NOTE-1 on explorative-math @ 953a471b):
    "REVIEW_PASS" / Step 4 and Step 8 confirm n_on_line = 10 at t in {2, 8, 26, 48, 49, 64, 80, 81, 99, 161}, including (49, 576, 625), (81, 1600, 1681), and (256, 3969, 4225), with NONE_FOUND on remaining defects in L, S, E, I.
  T1 (word):        PASSED — both define t-line membership of an unordered triple {a, b, c} existentially over either square addend (sq_c - x in {1, 2}).
  T2 (denominator): PASSED — both evaluate coprime unordered triples with c < 10000 and q > 1 (120 hits, 44 on surface).
  T3 (event):       DISSOLVED at T3 — GPT audited pinned head b37837ea5c22adaf501555d94f0334a8fa2ab3d5 (before fix); Gemini audited corrected head 953a471be64afe903d9b2b4e7a73ff4572b4f8ce (NOTE-1), which applies GPT's proposed any(...) fix in experiments/abc_shadow.py:534-536 and adds test_line_membership_both_squares.
  T4 (inputs):      Gemini additionally checked full 634-test suite, Berggren matrix paths, Spearman rank correlations, and committed PNG bytes (all marked [NC] in GPT.md:32).
  T5 (residue):     NONE — both reviewers agree on the exact 10 t-line triples and the exact three both-square cases.
  Status:           DISSOLVED at T3

Item: WO-ABCREVIEW1-T2 — Claim 3f natural-density limit, rad ~ t^3 shorthand, and AI_LINE lower bound (GPT-F6)
  Side A (GPT, JinnZ2 PR #913 @ 2ef0f88c, GPT.md:69):
    "3f BREAKS if ordinary limit, or if rad ~ t^3 means ratio tends to 1. Countersequence t=8^i has q>1 at every i, incompatible with any pointwise limit 2/3. ... DERIVED replacement: q converges to 2/3 in natural density. ... Distinguish the provable limiting lower bound in 3c from AI_LINE's wording 'tending to 1 from above' (line 767)."
  Side B (Gemini, WO-ABCREVIEW1 NOTE-1 on explorative-math @ 953a471b):
    "3f HOLDS [DERIVED]" at 953a471b where 3f is already stated in natural density, proved unconditionally via powerful-part tail sum_{s>B} 1/s = O(B^(-1/2)), while noting under T1 that docs/abc_shadow_2026-12-17.md:41 still writes "rad ~ t^3" where the true relation is log rad = 3 log t - O_P(1).
  T1 (word):        DISSOLVED at T1 for "rad ~ t^3" — standard asymptotic ratio R / t^3 -> 1 fails whenever 2 | t (where R <= t(t^2-1)/2 <= t^3/2), whereas logarithmic scale log R / log t -> 3 in density holds.
  T2 (denominator): DISSOLVED at T2 — natural-density limit over t <= T vs pointwise limit as t -> infinity.
  T3 (event):       DISSOLVED at T3 — 953a471b amended report P (natural-density wording) and experiments/abc_shadow.py:768-770 ("their proven lower bound on q falls toward 1 (whether q itself does is not shown)").
  T4 (inputs):      PASSED — both prove natural-density convergence unconditionally without assuming abc (GPT via average of log k(n) and Markov; Gemini via powerful-part tail over s > B).
  T5 (residue):     NONE — non-blocking wording note on docs/abc_shadow_2026-12-17.md:41 ("rad ~ t^3" -> "log rad ~ 3 log t in density") recorded by both.
  Status:           DISSOLVED at T1/T2/T3

Item: WO-ABCREVIEW1-T3 — Step 7 open search vs 2-variable lifted transfer (GPT-F9)
  Side A (GPT, JinnZ2 PR #913 @ 2ef0f88c, GPT.md:89-98):
    "NONE_FOUND in scoped search. ... Search found related general abc-family and radical-of-powers literature, not a source establishing this exact parameterized squared-leg family in those results."
  Side B (Gemini, WO-ABCREVIEW1 NOTE-1 on explorative-math @ 953a471b):
    "NONE_FOUND" for the explicit 1-parameter sequence ((8^i - 1)^2, 4 * 8^i, (8^i + 1)^2) across 9 web queries; "PARTIAL LIFT FOUND [C]" for the 2-variable parent transfer ((A - B)^2, 4AB, (A + B)^2) in van der Horst (2010, Section 2.3, p. 19) and Martin and Miao (arXiv:1409.2974, Section 2.4).
  T1 (word):        PASSED — both separate the exact 1-parameter t = 8^i formula from general polynomial/exponent transfer constructions.
  T2 (denominator): PASSED — open mathematical literature prior to PR #29.
  T3 (event):       PASSED — timeless literature check.
  T4 (inputs):      DISSOLVED at T4 — GPT's R8 read was SECTION (opening pp. 1-2, ar5iv BLOCKED); Gemini read R8 FULL_TEXT (including Section 2.4) and van der Horst 2010 Section 2.3, locating the exact 2-variable identity ((A - B)^2, 4AB, (A + B)^2) while confirming t = 8^i is not substituted there (Martin and Miao substitute A = 9^n, B = 1, giving q -> 1 from below; van der Horst's odd-C theorem applied to (1, 8^(2m+1), 8^(2m+1)+1) yields the odd-i half).
  T5 (residue):     NONE — both agree no novelty claim is needed for 3c and no source writing ((8^i - 1)^2, 4 * 8^i, (8^i + 1)^2) verbatim was found.
  Status:           DISSOLVED at T4
```
