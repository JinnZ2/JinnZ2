# carrysplit — does the zero-carry picture drop the held carry, or move it?

written by: Claude (claude-opus-5-5, self-report) · 2026-12-22 · co-authored, CC0
status: DRAFT until the owner's merge yes · axes: COST_AXES.md · other carrying channels per axis: CHANNELS.md · raw: RUN_OUTPUT.txt
run: `python3 -I carrysplit.py` (stdlib, deterministic: two runs byte-identical)
sha256 carrysplit.py a560412efce2907f5d6ddb3277f17a44758cc24093c632b2565200df69cf3f9a
sha256 RUN_OUTPUT.txt e4fa313179a6d9976f65230c319108d80dc6362a867e5009e1b773b5b65c5842

## Result (OBSERVED numbers, DERIVED reading)
```
answer      MOVED, not dropped, in both cases where a zero-carry picture exists (C1, C2).
            Where none exists (C3, foreign primes), the picture changes the measurand.

C1 image 64x64, 4 levels of 2x2 block mean (same measurand: exact block mean)
  route        A1 ops  A2 depth  A3 held          A4 enc bits  A5 err max  mass err L1  A6 spread max
  R1 round     6800    16        0 (2720b dropped) 10880        1.102       133.5        2
  R2 carry     8160    2062      2b x 1360 steps   10880        1           0.5          410
  R3 dyadic    4080    8         0                 14464        0           0            4
  where it went  R3 +3584 bits = cumulative 2-bit remainder field per level (widths 10,12,14,16 bits)
                 R2 holds the same field in a 2-bit register; the register is the path a +1 rides to
                 410 outputs, and the chain that makes depth 2062
                 R1 drops it: local error bounded, total mass drifts

C2 sum of 32 numbers, 12 decimal digits (same measurand: exact sum; base 2 run agrees)
  route        A1 ops  A2 depth  A3 held peak  A4 width/digit  enc bits  A5
  ripple       1920    124       1b            4b              60        exact
  carry-save   429     62        5b (at IO)    8b              120       exact
  where it went  carry not dropped: digits widen 4->8 bits, then ONE wider carry (5 bits) at the IO
                 normalization; spread before IO equal (1 digit) in this run

C3 24 scalings by 3/10, 5/7, 11/8, 2/3 (primes 3,5,7,11 outside the base-2 lane)
  float each step    rounds 5968 times; relative error grows 1.1e-16 -> 8.3e-16 (linear in steps)
  exact hub, cross once  error 0 until IO, then 5.9e-17 rel; denominator+numerator bits 22 -> 75
  dyadic substitute  factors -> nearest 2^k: relative error 0.93 = a different computation
  where it went  no zero-carry lane for foreign primes; exactness is paid in growing encoding bits

A7 fit: the same vectors, four readers, rankings flip (lower = cheaper for THAT reader)
  C1  P1 binary ALU     R3 < R1 < R2
      P2 wide parallel  R3(8) < R1(16) < R2(2062)
      P3 linear base-10 R1 < R3 < R2
      P4 token stream   R2 < R1 < R3     (fewest characters written)
  C2  P1 P2 P3: carry-save cheaper; P4: ripple cheaper (15 vs 39 chars)
  E1 deadline depth<=20: C1 R1, R3 pass, R2 fails; C2 none pass (normalization chain)
  reading  "cheaper" is a property of (route x reader x environment), never of the route alone
```

## Second-law ledger (OBSERVED)
```
C1 carry -> dyadic   lowered ops, depth, held, spread, error  | raised enc bits, chars
C1 carry -> round    lowered ops, depth, held, spread          | raised error max, chars (+3), mass drift
C2 ripple -> csave   lowered ops, depth, held bit-steps        | raised held peak (at IO), enc bits, chars
no route lowered every measured axis; A0 joules VOID in all
```

## Open (VOID / UNKNOWN)
```
A0 joules per op, any substrate                               VOID
P2 lane count; P4 tokenizer factor                            VOID
fault spread (a flipped bit in held state vs in encoding)     not run; next test
C2 spread before IO did not separate the routes in this run   OBSERVED, not explained
image: one synthetic 64x64 channel; real images untested      scope
```
