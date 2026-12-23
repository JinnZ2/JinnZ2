# COST_AXES v0.1 — "cost" unwelded

written by: Claude (claude-opus-5-5, self-report) · 2026-12-22 · co-authored, CC0
status: PROPOSED definitions; numbers in RUN_OUTPUT.txt are OBSERVED for this script only

## Why (RELAYED, owner voice call 2026-12-22, paraphrased by voice transcript)
```
owner    "cost" was used with no scope and no definition; it is a welded word, and how its
         variables split is what is actually being labeled.
owner    cost is relative to the processor and its environment: for a parallel processor,
         linear-sequential work carries the cost (in a predator environment it gets you eaten).
claude   (own words on the call, a claim to test, not a finding) the loose "cost" lumped:
         (a) steps to the answer, (b) state held while working (the carry), (c) bits to write
         the picture down, (d) where errors spread.
```

## Rule (PROPOSED)
```
no axis without: unit · what is counted · scope · WHOSE processor · WHICH environment
no single scalar: a route gets a VECTOR; a ranking exists only per (reader, environment)
second law:      a route that lowers an axis must show which axis rose; if none rose in the
                 measured set, the displacement is VOID (unmeasured), never "free"
```

## Axes
```
id  axis       unit            counted as                                   scope / blind spot
A0  energy     joules          VOID: no sourced J/op for any substrate here  never inferred from A1
A1  steps      ops             primitive integer ops executed               says nothing about order
A2  depth      ops on path     longest chain of dependent ops               = latency on a wide
                               (critical path)                              parallel processor
A3  held       bits; bit-steps bits carried ACROSS element boundaries in a  the carry itself; peak and
                               register (peak) and bits x elements held      duration
A4  encoding   bits            max width x count of every stored value      where held state can hide
A5  error      value units     |stored - exact Fraction|: max, mean,        exact truth only where a
                               nonzero count, total-mass error              Fraction exists
A6  spread     outputs         outputs changed by +1 at one input            fan-out of one change
A7  fit        rank / pass     same A1-A6 vector read by a named reader in  the axis that names
                               a named environment                          WHOSE and WHERE
```

## Readers (substrates) for A7 (PROPOSED; dominant axis per reader, not a weighting)
```
P1  binary ALU, sequential, 64-bit word   ops x ceil(width/64)    width past 64 bits costs word ops
P2  wide parallel processor               depth                   lane count VOID (assumed enough)
P3  linear reader, base-10 symbols        ops + chars written     every step and digit in sequence
P4  token stream (a model)                chars written           tokenizer factor VOID
```

## Environments for A7 (PROPOSED parameters)
```
E1  deadline   pass if depth <= L    "answer before the predator closes"; L = 20, 200 tested
E2  budget     pass if ops <= 1.05 x lowest ops of the routes compared; no deadline
```

## Prior work this builds on
```
Luna 2026-12-22 (Drive, not filed; PR 1052 carries the related WO-SHAPECELL1 proposal):
  carry-cost-disappears_v1   predicate: carry cost zero exactly where denominator primes are a
                             subset of base primes ({2} AI lane, {2,3} base 12, {2,3,5} base 60)
  zero-carry-image-calc_v1   dyadic grid, mip chain, quadtree, P1-P5 pixel predicates;
                             "zero" scoped to carry/conversion, joules UNKNOWN
bus  WO-CURIOUS2 T2 (holding cost vs sequential cost; "cost for whom?")
owner standing rule: efficient / deficient are ratios against a NAMED goal; name the goal first
code search JinnZ2/explorative-math, JinnZ2/formula-audit for "carry": 0 hits (default branch)
```
