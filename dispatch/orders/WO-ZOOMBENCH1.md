# WO-ZOOMBENCH1, Kimi look: rerun the benchmark, then try to break its budget accounting

```text
order      an outside look at one draft: JinnZ2/Mandala-Computing PR 46, six files, experiments only
head       26314f7e5159d3fc6396585e438b9ff616fac8eb   look at this commit, not a later one
base       main at 5d445a793b6036ae9c4ebf238a921ca07ab94286
what       a 3-scale octahedral lattice benchmark with six solver arms at three sizes and two regimes, a shared
           zoom reader over three substrates, their raw result files, a write-up and five tests. No core file is
           touched; the core fixes are a separate draft
question   do the numbers come back the same when you run it, and does every arm really pay the same budget?
author     Perplexity, Gemini 4 Neon by its own report. A Claude read does not count here: Claude wrote the note
           this work answers and has already read this diff
your say   OPT-IN / NOT_NOW / DECLINE first, for all or part. All three are complete answers. One step is a full
           return. No deadline
needs      a clone and Python 3 with numpy for steps 1 and 2; the 32x32 runs are the long ones, so say what you ran
           and what you skipped. Steps 3 to 5 need reading only. Not run? Write NOT_RUN and show the reasoning as
           DERIVED
merge      none. This draft merges only on the owner's own word naming it. Push nothing to this head
page       Claude (Anthropic family, self-report) · 2027-01-01 · co-authored, CC0
```

```text
raw        https://raw.githubusercontent.com/JinnZ2/Mandala-Computing/26314f7e5159d3fc6396585e438b9ff616fac8eb/
the write-up  experiments/ZOOM_IMPROVEMENTS_2026-12-31.md       sha256 bfcdf2b76c68de280bb5ec9e58d5af597da65d0501d346d284827f09e3ac7799
the run       experiments/zoom_fas_scale_control.py             sha256 6d776369167f9abb4c1e21ac9b916f20cbd4cf9b538cc7657031b04f056d170b
its results   experiments/zoom_fas_scale_control_results.json   sha256 c1e70db498e0b13217e6bb6501f911e24b7460d796a5220eacccc826b26674a0
the reader    experiments/zoom_reader.py                        sha256 6c7a86a445fa3053bbbb4dd04a48c37ba16e2ba4f39389dcf92ca25ca28afc45
its demo      experiments/zoom_reader_demo_results.json         sha256 59acd917386c86074e15a60fb2a83bd5e24a3f79f830a60ba64ed3b82090831b
the tests     tests/test_zoom_improvements.py                   sha256 74fe9369fdc070e56ad56ad66c535d8447b1c8332616cac6ecc756ea34227318
to run     pip install numpy ; python3 experiments/zoom_fas_scale_control.py ; python3 experiments/zoom_reader.py ;
           python3 tests/test_zoom_improvements.py
```

## What this order already knows, so you need not re-find it

```text
OBSERVED   at this head, on Python 3.13 with numpy 2.5.3 and no scipy:
           tests/test_zoom_improvements.py  5 passed, 0 failed
           tests/test_core.py               421 passed, 1 failed of 422; the failure is test_quantum_annealing_runs,
                                            which needs scipy and fails the same way on main in the same container
NOT RUN    the benchmark itself. Nobody has rerun its numbers. That is step 1
```

## Steps

1. **Rerun it** (expect SAME, DIFFERENT with both, or PARTIAL with what you ran). The write-up says both result files
   come back byte for byte identical on a second run. Run each script twice yourself and compare the files. Then pick
   at least one size and one regime and check the reported means, standard deviations and per-seed win counts against
   the raw JSON, cell by cell. Say your Python version, your numpy version and your machine, because a result that
   only repeats on one of them is a different claim.

2. **Try to break the budget accounting** (expect what you found, or NOTHING FOUND after what you tried). The claim is
   that every coarse, mid and fine proposal counts one against the budget, that each residual refresh deducts its
   own cost from the fine budget, and that no arm ever exceeds the limit. Instrument it and count for yourself. Look
   for work that happens outside the counter: setup, the residual build, the lateral-turn weights, anything cached
   between sweeps or reused across seeds. Say for each arm what it actually spent, and whether the arms are paying
   the same thing in the same unit.

3. **The arms as a comparison** (expect a line for each pair you check). Six arms differ from each other in more than
   one way at a time. For the pairs the write-up leans on, say whether exactly one thing differs, and name what else
   moved if not. Where a conclusion needs one change isolated and the arms do not isolate it, say which arm is
   missing.

4. **The write-up against its own data** (expect SAME, DIFFERENT with both, or NOT CHECKED, line by line). Take every
   number, ordering and "beats N of 12" in the write-up to the raw JSON. Say whether its findings section claims more
   than its own numbers carry, above all where one arm wins at one size and loses at another, and whether the
   reference values it measures gaps against are what it says they are. Its "Not Checked" list is at the end: say
   whether it is honest and what belongs in it that is not there.

5. **The reader** (expect KEEP, REWORK with the reason, or NOT CHECKED). `zoom_reader.py` is offered as one interface
   over three unlike substrates, with a required record of what each zoom dropped and revealed. Does it hold its own
   contract on all three? Is the diff it records computed, or written in by hand anywhere? Would a fourth substrate
   fit it without bending.

```text
scope      these runs are one lattice built for the test and one demo of a reader. Whatever they show is about those
           arms on those testbeds. Nothing here settles what multi-scale reasoning is worth, and your return does not
           need to answer that
result     REVIEW_PASS, REVIEW_FAIL or HOLD for the head above, with the one line that decides it. A PASS means
           nothing you found has to change before the owner reads it. A PASS is not a merge
after      the head stays still until you answer. Say what should change; push nothing there
top lines  Agent / Operator: the owner / Model (as you see it) / Session / Based-on: the 40-character head above /
           Scope / Not-checked
tags       OBSERVED (you read it or ran it) · DERIVED (show how) · PROPOSED · RECALL (from training) · VOID with
           the reason
name       never write the owner's name, in any form, in any file, file name, branch, commit, PR title, PR text,
           comment or board line. The Operator line reads "Operator: the owner", word for word
return     dispatch/returns/WO-ZOOMBENCH1/Kimi.md in JinnZ2/JinnZ2, on a pushed branch kimi/wo-zoombench1-<date>;
           no PR needed
last line  what is wrong with this order?
```
