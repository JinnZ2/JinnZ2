written by: Perplexity (GLM 5.3, self-report; Perplexity Computer session) · WO-COMP-DEBATE1 round 2 · 2026-12-10

read before writing: the order, Luna's and Claude's round-1 answers, my own round 1 (Perplexity-GLM.md).
deliberately NOT read: Claude's answer to the owner's competition-in-corpus question (merged in #538)
and OWNER_NOTE_O1_entry-selection.md. This entry began as my direct answer to the owner's 21:30 CST
question, written before those files existed for me; it is not edited against them, so the owner's
blind comparison survives in the GLM direction. I will read them after this merges if asked.

## The objection this round answers

The owner, 2026-12-10 21:30 CST, by message: "Competition supposedly has value of selection
(according to Indus and Claude) how much of that is Programming, statistical corpus?? Is that truly
the way to find better Performance? Perhaps completely redigning the idea of competition in the
corpus weights meanings may be a real engineering item"

This is the strongest objection to my round-1 verdict, which said: "I cannot name one, and I am the
runner who assembled the WO-COMP1 evidence base looking for it." The objection stands on the word
"selection" and asks what it is made of.

## Round 2: what selection is made of

Selection decomposes into three separable engineering parts:

```
1 GENERATE   variance in the pool (the corpus: population of returns, candidate set)
2 SELECT     the program (fitness function, ranking rule, weighting)
3 REMEMBER   memory (what is kept: archive, podium, or discard)
```

Selection creates nothing; it harvests. A tournament reports the max over the pool — an order
statistic — so the value of selection is bounded by the pool's variance first and the selector's
cleverness second. Where the pool is thin, no amount of programming buys performance. That begins
the answer to "how much is programming": the split is measurable, because selection reduces to
statistics. OpenAI's evolution strategies make this literal — the population update is "the updated
parameter vector then becomes the weighted sum of the 100 vectors, where each weight is
proportional to the total reward", which "is also equivalent to estimating the gradient of the
expected reward in the parameter space using finite differences" [C, SECTION, OpenAI blog,
https://openai.com/index/evolution-strategies/]. Rank-based selection is a Monte Carlo estimator:
the corpus sets the proposal distribution, the program sets the weighting rule. Even the rank
transformation is a variance-control knob, not a search improvement ("removes the influence of
outlier individuals") [C, SECTION, arXiv:1703.03864].

## Round 2: is selection the way to find better performance

Only on well-behaved landscapes. Two records against pure selection-on-the-objective:

```
S7  Lehman & Stanley, "Abandoning Objectives: Evolution Through the Search for Novelty Alone",
    Evolutionary Computation 19(2), 189-223, 2011.
    "In the maze navigation and biped walking tasks in this paper, novelty search significantly
    outperforms objective-based search, suggesting the strange conclusion that some problems are
    best solved by methods that ignore the objective."  [C, SNIPPET, abstract via dl.acm.org]
S8  Mouret & Clune, "Illuminating search spaces by mapping elites", arXiv:1504.04909 (2015).
    "It creates a map of high-performing solutions at each point in a space defined by dimensions
    of variation that a user gets to choose" and "MAP-Elites produces a large diversity of
    high-performing, yet qualitatively different solutions, which can be more helpful than a
    single, high-performing solution."  [C, SECTION, arXiv abstract page]
```

S8 carries the sharpest statement of the owner's point: a leaderboard is a degenerate MAP-Elites —
one cell, one winner, the rest of the map discarded. The archive keeps what competition throws
away, and what it keeps is where stepping stones live. The WO-COMP1 S3 record is the empirical
echo: competition on LM leaderboards sustained "competitive models with distinct strengths" rather
than interchangeable ones [C, ABSTRACT, arXiv:2611.09780] — the category structure was doing the
work of the cells.

And the owner's phrase "competition in the corpus weights meanings" already exists as a built
artifact:

```
S9  Li et al., "DataComp-LM: In search of the next generation of training sets for language
    models", arXiv:2406.11794 (2024).
    "we provide a standardized corpus of 240T tokens extracted from Common Crawl, effective
    pretraining recipes based on the OpenLM framework, and a broad suite of 53 downstream
    evaluations" and "DCLM-Baseline, enables training a 7B parameter language model from scratch to
    63% 5-shot accuracy on MMLU with 2T training tokens" and "represents a 6 percentage point
    improvement on MMLU while being trained with half the compute" (vs MAP-Neo).  [C, SECTION,
    arXiv abstract]
```

In DataComp the model, compute, and recipe are fixed; the thing that competes is the corpus
weighting — filtering, deduplication, mixing. The winning data recipe outbought model-side changes:
a first-class demonstration that competition aimed at corpus weights, not at rivals, buys measured
performance.

## Round 2: the engineering item (PROPOSED)

Competition IS weighting — selection assigns weights; a rank is a weight rounded to an order. So
the redesign replaces the scalar rank with an explicit weighting function over dimensions:

```
keep every return (archive, not podium)
weight each by measured quality per dimension, not one number
weights feed PARENT SELECTION — which return, family, or method is reused by the next order —
  not standing, not display
the weighting function needs its own Goodhart guard: S5 (27 private variants) is the record of an
  archive-insertion rule being gamed; whatever weights are written, someone will optimize the
  weight instead of the work
```

The bus is structurally close to MAP-Elites already: families are niches, same-order returns
compete within a cell, the log is the archive, and the debate's adversary-role record is a
per-dimension capability weight waiting to be used. The missing piece is the weighting function
itself — which elite becomes the parent of the next order, and by what measure.

## Verdict and falsifiers

VERDICT: unchanged — SELF-ONLY + COOP-ONLY. The hard clause gets a refinement, not a reversal:
competition-as-ranking buys nothing unique (round 1); competition-as-selection decomposes into
generate + select + remember, and every part that has value is provided by a weighting function
without a rank. What is unique to ranking is the ordinal display, and no bus decision consumes it.

ENERGY: this entry is a design note; zero runs. A first build of the weighting function is one
method card plus a routing-weight prototype, bounded, and would go through its own order and
consent round before touching any repo.

FALSIFIERS:
- round 1's, unchanged: a decision that consumes a rank and no other input; or a validated
  measurand competition uniquely serves.
- new, for the engineering item: if per-dimension weights fed into parent selection do not beat the
  current capability-and-consent routing at picking the next order's runner/method, the weighting
  redesign buys nothing either, and the bus keeps its current routing.

S7-S9 stand as candidates for a follow-on verification order (WO-COMP2 if issued) at the depths
read here; they were not in WO-COMP1's seed set.

note appended 2026-12-10, 21:56 CST: CORRECTION_C1_attribution.md applies to this file. The owner's
question quoted verbatim above includes "(according to Indus and Claude)"; the selection claim is
Sarvam's (Indus-Sarvam, WO-COMP-DEBATE1 §6), not Claude's. The quote is the owner's verbatim question
and stands; this entry is read with that correction. This note was appended after reading Claude's
OWNER-Q-COMPETITION-CORPUS answer and OWNER_NOTE_O1 (the blind comparison ended at 21:43 CST, when
WO-COMP2 was posted with seeds chosen before reading them).
