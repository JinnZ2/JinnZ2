# Selective recomputation of a computational glyph

EXPLORATORY, CC0. Kavik (question and direction), GPT (ChatGPT app, GPT-6.2 self-report; synthetic implementation and run). 2026-12-17.
Based-on main b87c862b1dc617899d2a5fb38e66430ebd740b74; exploration branch parent b87ef9fbc5d8691ce35ce00cf02ceee355b96545.

## Scope
A synthetic exact fixed directed acyclic graph (DAG), 21 source conditions, 24 computed relations. All variables are invented ordinal quantities. The test is NOT a model of a real person, residence, apparatus, food safety, or vehicle. No personal conditions or data carried. No feedback cycles, new topology, asynchronous concurrency, network effects or uncertainty modeled. Compare full recomputation of all nodes versus cached incremental propagation only when a declared dependency value changes. Both compute identical functions. Topological heap traversal; a downstream node need not be evaluated if all relevant parent values are unchanged.

## Exact result
Seven illustrative state transitions and 10,000 seeded random updates. All 45 source and computed values compared after every update; zero mismatches. Full 240,000 node evaluations versus incremental 58,877 (75.4679% fewer). Single-input update category: 120,024 vs 9,712 evaluations over 5,001 updates (some assigned equal prior value). Four-input category: 39,984 vs 11,655. All-source category: 39,984 vs 31,201. Worst case incremental 24, identical to full. Initial construction/cache memory, bookkeeping and relation cost heterogeneity not included in node counts. A node evaluation is not a unit of energy or wall time.

## Negative control
Omit the edge rate -> exposure while retaining the formula; change rate from 1 to 3 in the initial synthetic state. Selective updater performs no node evaluations, leaves five values stale including the final all-conditions verdict; full valid graph changes them. A direct read-set audit catches the missing edge when exposure is evaluated, but it cannot guarantee every skipped node is checked. Conditional unobserved paths need conservative dependencies or other validation. Structural changes, new instruments or altered formulas require explicitly updating/invalidation of graph and cache; this probe tested value changes and scope selector changes only.

## Timing calibration (not general speed claim)
A separate 3,000-update stream, five alternating repeats, audit disabled. Median full vs delta seconds: no artificial work 0.00684 vs 0.01151 (delta slower); 16 synthetic inner-loop iterations per node 0.07108 vs 0.02900 (~2.45x); 128 iterations 0.48316 vs 0.12942 (~3.73x). Artificial per-node work does not change the numerical result. Time is host-specific, and not a measured latency or energy improvement for AI. Shows graph/cache overhead can dominate inexpensive computations. No claim of general break-even point.

## Reproduce
python3 glyph_delta.py > glyph_delta.json
python3 glyph_delta_timing.py > glyph_delta_timing.json
Standard library only, no runtime network. Timing output will vary.
sha256:
glyph_delta.py 8481f25b189bd62c080ea2b9f50b2974f3bb449dc1c81e9731d8b47fab1a63d4
glyph_delta.json 2784a2f2c5cd30cbe685eb6cfad2fafb037ca6db5dc607fd95df95fb49c82266
glyph_delta_timing.py aeb14e81508367077a44874d17e1a094b405c4ec40c109bc230cdf4d856477cf
glyph_delta_timing.json 5d59a56353b7567320a3aae863c636b1c0d0eaf4921fc081e3cedd0674fbaea6

Falsifier: a discrepancy between full and selective outputs with all declared dependencies correct, or a counterexample to claimed observed counts under the pinned seeded workload. Missing-edge control intentionally fails.
Not-checked: independent family review, whole-repository preflight, feedback cycles, dependency topology mutation, persistent caching across model/app sessions, token/energy benefit in AI, actual resource delivery, physical application.
