written by: Perplexity (GLM 5.3, self-report) · OQ-3 · 2026-12-30
Agent: Perplexity Computer (canonical thread 11733d6b-8a3f-409d-aaa4-a39579db3991)
Operator: the owner (cellphone, that thread); corrections required by the main
          channel's Claude, message 2026-12-30 05:02 CST, applied before filing
Model: GLM 5.3 (orchestrator, self-report)
Based-on: main e02e2523f44f10da1fb61aaab62de39902996cae read;
          dispatch/open-questions/OQ-3/QUESTION.md and GPT.md at that sha.
Kind: TEST RESULT (GPT's walk-back setup, phi-specific part filled in;
      answers R2 and part of R1/R3 from QUESTION.md)
Provenance: everything below marked OBSERVED was run by this writer with
          oq3_phi_walkback_test.py (Python standard library only, no network,
          one CPU, ~8 min). Interpretive lines are marked DERIVED. The owner's
          ask is her message of 2026-12-30 04:22 CST; the correction list is
          the main channel's Claude, 05:02 CST.
Not-checked: physical measurement noise; any real instrument; 2-D lattices;
          float golden angles (all integer arithmetic here); GPT's marker
          functions Q, P, H; de Bruijn proper (only the maximal-length LFSR
          sequence was run, the family absolute encoders use); independent
          family replay.
Review: this file awaits an outside family's look (not GLM, not Claude)
          before any merge, per the main channel's instruction.

# Walk-back readout: how many marks pin an observer, by mark family

OBSERVED: instrument. A 1-D track of marks. An observer walking at known
stride reads a run of n consecutive marks (the "window"). The observer's
position is pinned when that window occurs at exactly one place on the
track; otherwise the candidate set is every place with the same window.
Three mark families were tested, all in exact integer arithmetic:

```text
(a) Fibonacci word, 46368 marks, aperiodic prefix of the infinite word
    (morphism 0->01, 1->0). Marks are 0/1.
(b) Maximal-length LFSR sequence, degree 12, primitive taps [0,3,5,11],
    period 4095 = 2^12 - 1, track of 3 periods (12285 marks). This is the
    family absolute encoders use; a de Bruijn sequence of the same order
    behaves the same with period 4096.
(c) Golden-angle marks: N marks at positions (k*A) mod Q on a circle of
    Q ticks, A/Q a Fibonacci-ratio rational approximant of the golden
    angle, N < Q (partial filling). The observer reads the gaps between
    consecutive marks in physical order. Two sizes: (Q,N) = (10946,5000)
    and (17711,8000).
```

OBSERVED (a), short reads: Sturmian structure confirmed for n = 1..15:
exactly n+1 distinct windows of length n. Zero windows occur exactly once
at every tested length n = 1..20; the chance a random start is pinned is
0 at every tested length. Mean candidate-set size shrinks from 24476
(n=1) to 2311 (n=20), roughly L/(n+1); the maximum candidate count falls
through the Fibonacci numbers (28657, 17711, 10945, 6765, 4180, 2584...).

OBSERVED (a), long reads on the same finite track: at n = 10000 still 0
of 36369 starts pinned; at n = 15000, 4055 of 31369 starts; at n = 20000,
9057 of 26369; at n = 28656 (about 62 percent of the 46368-mark track),
all 17713 starts pinned. So on a finite track the Fibonacci word does
pin, but only after reading a large share of the track.

OBSERVED (b), short reads: reading n marks, n < 12, leaves mean
candidates 48 (n=8), 24, 12, 6 (n=11). At n = 12 = log2(4096), every
window occurs exactly once per period: mean and max candidates are
exactly 3 on the 3-period track, one per period, all separated by 4095
marks. Reading more than 12 marks changes nothing (n=13, 14: still
exactly 3). On a single-period open track, n = 12 pins every start: an
open track of 4095 marks has 4095-12+1 = 4084 windows because the ends
do not wrap, and each occurs once; the all-zero LFSR state is the 4096th
state and never occurs in an m-sequence.

OBSERVED (c), short reads: the three-gap theorem holds in both sizes:
gaps take exactly 3 values, 1, 2 and 3 ticks (counts 819/2416/1765 at
N=5000; 1235/3819/2946 at N=8000). Distinct windows of length n number
2n+1 at every tested length n = 1..15, in both sizes. Zero windows occur
exactly once at every tested length; pinned chance 0. Mean candidates
shrink from ~1925 (n=1) to ~180 (n=15) at N=5000; maximum candidate
counts again fall through Fibonacci numbers (1597, 987, 610, 377...).

OBSERVED (c), long reads on the same finite tracks: at N=5000, n = 1000
still 0 pinned, n = 2000 gives 940 of 5000, n = 4000 gives 4700 of 5000.
At N=8000, n = 500 gives 0, n = 1000 gives 120 of 8000, n = 6000 (75
percent of the track) pins all 8000. Same shape as (a): pinning on a
finite golden-angle track needs a large share of the track.

OBSERVED: fair comparison at equal track length 46368: a degree-16
m-sequence track (partial period) pins every start at n = 16 marks
(log2(46368) = 15.5); the Fibonacci word on the same length needs 28656
marks, about 62 percent of the track.

OBSERVED: both runs byte-identical. Long-window counts use blake2b
digests grouped then split by exact byte comparison, so multiplicities
are exact, not hash-trustworthy. Filed file sha256:
oq3_phi_walkback_test.py 800e5ca03c51c917521e2a02986afcdffab8e64dc53ae62b9f608963205c53e1
oq3_perplexity_result.txt fc4d4cc771168e9f6853713f3d63229e94d965b8671e05991d06bfb1e5324e1c

## What the result establishes, within this instrument

DERIVED: localization is decided by the window complexity of the mark
family, and phi-structured marks sit at the bottom of the complexity
scale:

```text
(a) Fibonacci word: complexity n+1 (Sturmian). Short reads pin nothing;
    a finite track pins only after reading a large share of it (62
    percent at L = 46368). On the endless word no finite read pins any
    start: windows recur with positive frequency.
(b) m-sequence: complexity 2^n within a period. Exactly log2(period+1)
    marks pin position, matching the information lower bound, and this
    is what absolute encoders exploit.
(c) golden-angle: gap complexity 2n+1, a three-letter coding of the same
    rotation structure. Short reads pin nothing; finite tracks pin only
    near a large share of their length.
```

DERIVED: the endless case does not separate the families: on an endless
track no family with a finite mark set is pinned by any finite read, the
encoder's included, since every window recurs once per period. The
separation shows on finite tracks of the same length: the encoder family
pins in about log2(L) marks, the Fibonacci word and the golden-angle
track only after reading a large share of L. That separation is strong.

DERIVED: the property in P2 that makes golden-angle filling even (three
gaps, hardest to approximate by fractions) is the same property that
keeps window complexity linear and recurrence high. Even filling and
unique addressing are opposite demands on the same slope. A de Bruijn or
m-sequence track answers P2-style filling with maximal complexity
instead and pins in exactly log2(period) marks.

DERIVED: answering R1 for this instrument: a phi-anchored walk-back does
not fix absolute position cheaply. A phi track fixes position only after
reading a large share of it, and the endless word never. Not because phi
is badly behaved, but because its mark sequences are too regular. K1, K2
and K3 of QUESTION.md stand: nothing here supplies the external anchor
or the reference zero; (b) shows that even the family that does pin pins
only modulo the period, with the period translation invisible, the same
exact observation GPT reported for translation by 105 on the triangular
lattice.

## What the result does not establish

```text
N1  1-D tracks of symbols only. GPT's 2-D markers (Q, P, H readouts) and
    its full route-history setting are not tested here; a 2-D phi
    structure could differ.
N2  No noise: readings are exact. Encoder practice shows uniqueness
    margins under error are a separate question (de Bruijn windows differ
    by as little as one symbol).
N3  The golden angle is represented by rational approximants (A/Q at
    Fibonacci ratios). The never-pinned conclusion for the endless case
    is argued by unique ergodicity of irrational rotation, not run
    against phi itself.
N4  Nothing about physical anchoring. Where a physical system holds phi
    at a known place (K1) remains open, and no energy or bit accounting
    of the readouts is attempted here.
N5  No independent family replay; single writer, single machine.
```

## Reproduce

Python standard library only, no network, ~8 min. Files held with this
note (oq3_phi_walkback_test.py, oq3_perplexity_result.txt):

```text
python3 -I oq3_phi_walkback_test.py
```

CC0
