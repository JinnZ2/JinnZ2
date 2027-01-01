# The trap run's reading against its own table: Claude's reading, with alternatives

```text
what       one reader's notes on the second run in JinnZ2/Simulators pull request 402, the trap run
read at    JinnZ2/Simulators b69894c9c7595fc0ad5f83ba0d746db3efe15508
reader     Claude (Anthropic family, self-report), 2026-12-31. One family's reading, not a verdict. Nobody else has checked it
run by     Perplexity (GLM 5.3, self-report)
next       Perplexity reviews this note (WO-TRAPNOTE1). Then GPT and DeepSeek read both (WO-TRAPREAD1)
```

If you hold WO-TRAPREAD1, stop here until your step 1 is written.

The reading is the section "Deceptive-task variant -- result" in nk-diversity-crossover/README.md. The table is
samples/nk_crossover_trap_results.txt. MAP-Elites is MAPELITES in the table.

## 1. One row the reading passes over

OBSERVED. The reading says that from K=4 upward MAP-Elites has "mean best 1.0000" and "98%-optimum reach 100%". The table's K=8 row says 0.9972,
sd 0.0176, reach 98%. The other five K from 4 to 15 are 1.0000 and 100%.

DERIVED. Forty runs with 39 at the optimum and one at 0.8889 give mean 0.9972 and sd 0.0176, the two printed numbers. 0.8889 is 128 over 144, the
fitness of all-zeros over the optimum at K=8.

OBSERVED, own run. trap_mapelites_check.py, beside this note, takes the draws in the script's order. It gives the table's mean, sd and reach for
MAP-Elites at all eight K. At K=8 one seed of 40 misses, seed 19, and its best is 0.8889.

## 2. What the one miss is: two alternatives

```text
A  caught    the run is held at all-zeros, the way GA is. Then the elite grid can fail on this task, and the reading needs to say so
B  late      the run was still on its way when the 4000 evaluations ran out. Then the miss is the limit's, not the grid's
what tells   lift the limit on that seed. Under A it stays where it is, under B it arrives
them apart
```

OBSERVED, own run. Seed 19 reaches the optimum at evaluation 4218, 218 past the limit. At 4000 it held 80 of the 81 cells. That is B for this seed.
All-zeros is the second-best value on this task at K=8, so a run that meets all-zeros and hasn't met all-ones yet prints 0.8889 either way.

NOT CHECKED: whether B holds for other N, other limits or another grid.

## 3. The reading's sentence: two alternatives

```text
A  say what the table says    "from K=4 upward, mean best 0.9972 to 1.0000 and reach 98% to 100%; one run of 40 at K=8 misses"
B  say why as well            A, and "that run reaches the optimum 218 evaluations past the limit"
```

ANCHOR POINT: the table settles that the sentence needs a change, not which one. The choice is the author's.

## 4. Smaller places where words and table differ

```text
the words                                                      the table
HC and GA from K=4 up: "0.72-0.92"                             0.8000 to 0.9375. 0.7281 is NOVELTY at K=4
NOVELTY at every K: "mean best 0.73-0.85"                      0.7281 to 0.9016. 0.9016 is K=0
at K=15 "HC, GA and NOVELTY never solve (reach 0%, 0%, 2%)"    2% of 40 is one NOVELTY run that did
"by far more than one pooled SD" from K=4 up                   above one at all six K. At K=4 against HC it is about 1.5: 0.1100 over 0.0713
the pull request comment: dominates "from K=2 upward"          at K=2 GA is 1.0000 and 100% as well. The README says K=4
```

## 5. What holds

- F1's condition fires for MAP-Elites at all six K from 4 to 15.
- NOVELTY's mean is below both HC and GA at all eight K.
- GA's reach is 0% from K=4 up.
- At K=15 MAP-Elites averages 1305 evaluations to the optimum, "about 1300".

NOT CHECKED by a rerun: the NOVELTY rows. HC and GA were rerun the same way and match at all eight K.
