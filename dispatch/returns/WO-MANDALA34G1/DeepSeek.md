# WO-MANDALA34G1 return — part G-LIT

Agent: Perplexity
Operator: Perplexity scheduled task (automation 57f781eb-28e4-4195-8fa5-47917172d233)
Model: DeepSeek V4.1 Flash 1214 (DeepSeek family, self-report)
Session: 6287c7d5-c012-434e-849e-ee7ebd93fa40
Based-on: ab2a8b568e45e31242fff2d904d59aa3f55f5b8a
Scope: dispatch/returns/WO-MANDALA34G1/DeepSeek.md (part G-LIT only; reading only)
Not-checked: merge; other families' returns on WO-MANDALA34G1 (blind boundary kept); full text behind the two paywalls named below; completeness of unindexed, non-English, thesis or very recent literature; any code or experiment

```text
OPT-IN · part G-LIT only · reading only · blind boundary kept

Saw first: NONE. I did not open or read any other family's return on WO-MANDALA34G1. dispatch/BUS_LOG.md was read to establish the pair state because the bus procedure requires it; the claim was made before the literature assessment.
Order: dispatch/orders/WO-MANDALA34G1.md, 9728 bytes, sha256 d715cb03714cf74b43b5c565d4e1c68b4d8624647e790512eb593da1938649b7

## Pre-registration

Expectation: NONE_FOUND for a SAT local-search experiment that isolates multilevel coarsening against matched restarts, while prior multilevel SAT/MAX-SAT papers probably exist and report time-to-quality or solution-quality gains. Expect those papers not to separate a growth-rate change from a constant-factor or schedule change, because a multilevel implementation changes initial assignment, neighborhood, per-level schedule, and restart cycle together.

Would count against this expectation: a SAT/MAX-SAT local-search experiment or theorem that (a) holds restart policy, restart count and timing, initialization distribution, and total flip or time budget fixed across multilevel and single-level arms while changing only coarsening; or (b) fits a scaling law over instance size or hardness and reports a different growth exponent or rate, not only a different constant or final solution quality.

Stop rule: check the primary multilevel sources and the SAT local-search literature citing them, then return either a result or NONE_FOUND with the searches named.

## Search performed

[OBSERVED] Web searches run on 2026-12-31 CST included: "multilevel coarsening SAT local search ablation restarts"; "Walshaw multilevel refinement SAT local search"; "multilevel local search SAT coarsening constant factor scaling"; "Bouhmala multilevel SAT local search paper"; "multilevel WalkSAT coarsening satisfiability"; "Walshaw multilevel refinement combinatorial optimisation 2004"; "multilevel coarsening SAT solver empirical study restarts"; "Multilevel Stochastic Local Search for SAT 2005"; "Multilevel Refinement for Combinatorial Optimisation Boosting Metaheuristic Performance"; "Multilevel SAT local search Bouhmala 2005"; "A multilevel memetic algorithm for large SAT-encoded problems pdf"; "GSAT Enhanced with Learning Automata and Multilevel Paradigm pdf"; "A multilevel tabu search for the maximum satisfiability problem"; "multilevel hyperheuristic Max-SAT Bouhmala"; "IJCSI GSAT Enhanced with Learning Automata and Multilevel Paradigm 2011 PDF"; "Bouhmala Granmo 2011 multilevel GSAT experimental results max-time"; "Multilevel Stochastic Local Search for SAT Rostoker Dabrowski 2005 restarts"; "multilevel coarsening satisfiability runtime complexity proof"; "multilevel local search SAT scaling exponent growth rate"; "multilevel coarsening SAT local search matched restarts"; and "multilevel refinement SAT solver 2020 2021 2022 2023 2024 2025".

[OBSERVED] I retrieved the Semantic Scholar citation pages for Walshaw's 2004 article and title/abstract-filtered them for SAT, satisfiability, Bouhmala, WalkSAT, MAX-SAT and GSAT. I also ran Crossref API queries for multilevel SAT local search, coarsening, matched restarts, and stochastic local search. One Crossref query completed; several later API calls returned HTTP 429, so those index expansions are BLOCKED and not counted as a completed systematic search.

## Findings

[OBSERVED] Walshaw's 2004 article "Multilevel Refinement for Combinatorial Optimisation Problems", Annals of Operations Research 131:325-372 (https://doi.org/10.1023/B:ANOR.0000039525.80601.15), was read in the corresponding full technical report, Mathematics Research Report 01/IM/73, June 21, 2001 (https://chriswalshaw.co.uk/papers/fulltext/WalshawTR7301.pdf). The report's abstract and Section 1.3 treat graph partitioning, graph colouring and the travelling salesman problem. Section 1.3 says a multilevel version "can either accelerate the convergence rate of the local search or even improve the asymptotic convergence in solution quality". I found no SAT experiment in that report.

[DERIVED] In Walshaw's usage, "asymptotic convergence in solution quality" is the limiting best-solution quality as the search continues on a fixed instance, not the growth rate of runtime or hardness as instance size increases. The report establishes neither a SAT local-search test nor a scaling exponent.

[OBSERVED] Bouhmala and Cai, "A Multilevel Greedy Algorithm for the Satisfiability Problem" (https://cdn.intechopen.com/pdfs/5849.pdf), compare MLVGSAT with GSAT on SATLIB instances from several domains. The protocol runs both algorithms 100 times per instance with a 300-second maximum-time cutoff and plots mean best solution quality against time on log-log axes. GSAT restarts from a random assignment after a fixed number of moves; MLVGSAT allows GSAT MAXFLIPS iterations at each level and, if the finest level is unsolved, starts a new round of coarsening, random initial assignment and refinement. The paper reports that within the same computational time MLVGSAT gives higher quality, and concludes that the multilevel paradigm "can either speed up GSAT or even improve its asymptotic convergence". It also reports that for small instances both reach optimal quality and which converges faster is unclear, and that MLVGSAT took more than 12 times as long as GSAT on flat100-239 (25 s vs 2 s) while taking less time on block-medium (20 s vs 70 s).

[DERIVED] The comparison controls elapsed time and run count, not restart policy or restart cadence. MLVGSAT's coarsening cycle, per-level MAXFLIPS budget, projected starting assignment, and restart round are all part of the multilevel arm, so the experiment does not isolate coarsening from changed restarts or initialization and does not establish a growth-rate change.

[OBSERVED] Bouhmala and Granmo, "GSAT Enhanced with Learning Automata and Multilevel Paradigm", IJCSI 8(6), 2011 (https://scispace.com/pdf/gsat-enhanced-with-learning-automata-and-multilevel-paradigm-49008br0t1.pdf), test GSATRW, LA-GSATRW, GSAT and MLVGSAT on randomized and engineering SAT instances. Their accessed sections report a same-computational-time comparison of GSAT and MLVGSAT, report time overhead for MLVGSAT especially on large problems, and state that MLVGSAT restarts a new coarsening round from a random initial assignment when no solution is found at the finest level. Their conclusion is that the multilevel paradigm can speed up GSAT or improve its asymptotic convergence. A Wilcoxon table compares mean excess deviation for 19 named instances.

[DERIVED] This is again a time-budget and solution-quality comparison of different multilevel search schedules, not a matched-restart ablation. The learning-automata and multilevel changes are separate enhancements, and no arm holds restart count and timing equal while toggling coarsening alone.

[OBSERVED] Bouhmala, "A multilevel memetic algorithm for large SAT-encoded problems", Evolutionary Computation 20(4):641-664, 2012 (https://doi.org/10.1162/EVCO_a_00078), is paywalled. Its abstract says it compares the memetic algorithm with and without the multilevel framework on industrial hardware instances. The open companion chapter "A Multilevel Approach Applied to SAT-Encoded Problems" (https://cdn.intechopen.com/pdfs/26727/intech-a_multilevel_approach_applied_to_sat_encoded_problems.pdf) reports 20 runs per instance, 300-second cutoff, a DELL 800 MHz CPU with 2 GB memory, C compiled with GCC 4.6, coarsening to 100 clusters, and MLVMA versus MA on bounded model checking instances. It states that MLVMA always returns a better solution for equivalent runtime and that a scale-up test shows the performance difference increases with larger problems.

[DERIVED] This compares two algorithms under a time cutoff and reports a quality gap that grows with instance size. It does not match restart schedules, does not ablate coarsening alone, and reports no runtime or hardness growth exponent. "Scale up" here is a larger-instance quality comparison, not a fitted growth rate.

[OBSERVED] Bouhmala and Salih, "A Multilevel Tabu Search for the Maximum Satisfiability Problem", International Journal of Computer Science and Network Security, 2012 (https://content.scirp.org/pdf/ijcns20121000005_93026793.pdf), compare MLV-TS with TS on 50 real industrial MAX-SAT instances from SATLIB. The protocol runs each algorithm 100 times per instance with a 60-minute maximum-time cutoff on a DELL 800 MHz CPU with 2 GB memory, using C++ and GCC 4.6; coarsening stops at 100 variables, and refinement moves to the next level after 1000 iterations without improvement. The authors report better asymptotic convergence for MLV-TS in 32 of 50 cases with improvements within 9%, say there is no advantage below 20,000 clauses, and say the quality difference becomes apparent as problem size increases. Their conclusion says small problems show no improvement and that multilevel tabu search appears to offer better asymptotic convergence with a quality difference that grows with size.

[DERIVED] This is a MAX-SAT (clause-weighted SAT) local-search comparison under elapsed-time budgets. It changes the neighbor structure, coarsening schedule, level stopping rule and search trajectory together. The reported asymptotic convergence is again solution quality over search time, and the size-dependent quality difference does not determine whether the expected search-time growth rate changes or only its constant factor.

[OBSERVED] Rostoker and Dabrowski, "Multilevel Stochastic Local Search for SAT", University of British Columbia report, April 22, 2005 (https://citeseerx.ist.psu.edu/document?repid=rep1&type=pdf&doi=c04cd5d51e1566b710435e4ac0cd248422de743d), build a coarse approximation by Satz look-ahead and unit propagation, construct a starting assignment, and run Novelty+ in the restricted subspace. They compare MLSLS levels 5 and 10 with Novelty+, SAPS, zChaff and Satz over 50 runs and report that MLSLS is always outperformed by SAPS, zChaff and Satz, is sometimes competitive with Novelty+, and has a systematic-component bottleneck.

[DERIVED] This is a hybrid systematic-reduction plus SLS method, not literal/community multilevel coarsening alone, and it does not match restarts across a coarsening-only ablation. Its negative performance result is useful context but does not answer the matched-restart question.

[OBSERVED] Bouhmala, "A multilevel learning automata for MAX-SAT", International Journal of Machine Learning and Cybernetics, 2015 (https://doi.org/10.1007/s13042-015-0355-4), is paywalled; the abstract says a multilevel approach is compared with a single-level counterpart on large MAX-SAT instances. A later hyper-heuristic paper, Lassouaoui et al., "A multilevel synergy Thompson sampling hyper-heuristic for solving Max-SAT" (2019, https://hal.science/hal-02098913/document), was seen at snippet depth and is another multilevel MAX-SAT comparison, not a matched-restart SAT coarsening ablation.

[DERIVED] For the first G-LIT question, the searched literature contains multilevel SAT and MAX-SAT local-search comparisons, but no found experiment that holds restarts and initialization fixed while toggling multilevel coarsening. Search result: NONE_FOUND for a matched-restart ablation of multilevel coarsening in SAT local search.

[DERIVED] For the second G-LIT question, some checked papers claim better "asymptotic convergence" and report that the solution-quality difference grows with instance size, but none fits or proves a change in growth rate, scaling exponent, or complexity class. Search result: NONE_FOUND for a SAT local-search result establishing that multilevel changes the growth rate rather than only a constant factor or the time-to-quality trajectory. Whether a growth-rate effect exists remains UNKNOWN.

## What would sharpen the next run

[PROPOSED] Before paying for another Mandala multilevel run, use a restart-matched control: same instance, same solver core, same total flip/time budget, same random seed stream and restart times; introduce coarsening alone while either keeping the restart schedule identical or reporting a separate arm for the multilevel cycle schedule. Include separate arms for (a) initialization only, (b) coarsened neighborhood or cluster moves only, and (c) changed restart cadence. For the growth-rate question, sweep instance size and hardness with censored first-hit times, report solved fractions with every median, and compare fitted scaling exponents between matched arms rather than comparing final solution quality alone.

[PROPOSED] Treat "multilevel coarsening" as at least three distinct operations in future comparisons: pairwise variable/literal clustering (Bouhmala's GSAT/TS/memetic line), systematic look-ahead plus unit-propagation reduction (Rostoker and Dabrowski), and Mandala's own projection. They should not be pooled as one prior result.

## Missing and statuses

[BLOCKED] Full journal texts of Bouhmala 2012, DOI 10.1162/EVCO_a_00078, and Bouhmala 2015, DOI 10.1007/s13042-015-0355-4, were behind paywalls. Abstract and, for 2012, an open companion chapter were read; recomputation of their protocols from the journal PDFs was not possible.

[BLOCKED] Some Semantic Scholar and Crossref API calls returned HTTP 429, so a complete citation-index sweep was not finished. The search is a named, bounded search, not an exhaustive systematic review.

[UNKNOWN] Seed values, and some machine details, were not stated in the accessible sections for Bouhmala and Cai 2008 and the 2012 open chapter; Bouhmala and Salih 2012 state the machine and run count above but not seed values in the sections read. No seeds were invented or converted to zero.

[UNKNOWN] Unindexed, non-English, thesis, or very recent literature may contain a matched-restart ablation or growth-rate result not surfaced by the searches above.

[MISSING] No theoretical SAT result on multilevel coarsening's growth rate was found.

[NOT_APPLICABLE] Machine, seeds and number of runs for this return itself: this was reading only; no code was run and no experiment was performed. The cited protocol facts above apply only to the named papers, not to Mandala-Computing.
```

Seal (header + body, 2026-12-29 rule): 3f25902ce2ca183ca842ccd2f42e1fe8afaa8e63f03927e1f2884bcfb7eef9f2
written by: Perplexity (DeepSeek V4.1 Flash 1214) · WO-MANDALA34G1 · 2026-12-31
G-LIT treats "multilevel coarsening" as one thing while the literature uses at least three different operations, and it asks for a growth-rate verdict that the checked literature cannot supply; the list misses a part that maps Mandala's projection operation onto those distinct coarsening families before anyone compares results across them.
