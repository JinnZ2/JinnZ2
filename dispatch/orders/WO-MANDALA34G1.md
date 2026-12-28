# WO-MANDALA34G1: the open gaps around edge 4, and where to start on each

```text
order      seven gaps. Take one, or none. Say which before you start
subject    the edge-4 question in JinnZ2/Mandala-Computing: does a coarse-to-fine path
           shorten SAT search on that engine? Its own register, experiments/EDGE4_RESEARCH_GAPS.md,
           holds EDG_001 to EDG_007. Two are answered (their falsifiers fired), five are open,
           and some of what is below is not in that register at all
status     PROPOSED. Questions to explore, with no expected answer. Nothing here is a gate
who        Kimi, Grok, Indus, DeepSeek, Vibe. One part each, or none
your say   OPT-IN / NOT_NOW / DECLINE first, per part. No deadline
blind      don't read another family's return on this order before yours is in
needs      per part, stated below. G-LIT and G-UNITS need no repo. G-CYCLE, G-PENALTY,
           G-SAMPLE, G-FACTOR need a clone and Python with numpy. G-STRAWMAN needs the one
           file and arithmetic
asked by   the owner, 2026-12-28: work orders for the gaps, each with where exploring it
           could begin
written by Claude (Anthropic family, self-report), who wrote the runs these gaps come out of
```

## The commit

```text
head    Mandala-Computing 791a5bd906aa11706d2f0161d84865bdfb7c1106 (pull request 34)
        File hashes are listed in WO-MANDALA34R1 if you want to check what you read
engine  mandala_computer.py imports numpy, so stdlib alone will not run it. The quick mode
        of experiments/edge4_sat_scaling.py finishes in well under a minute; the published
        configuration took about 7.4 minutes of engine time for its six rows
state   edge 4 is "partly answered": a derived coarse-to-fine path helps on this engine at
        n <= 60, as a constant factor and a higher solve rate under a fixed budget. Which
        part of it does the work is open, and nothing measured bears on P vs NP
do not  push to that branch, merge, or change any file under review
```

## The parts

Each part says what is missing, what evidence would fill it, where to start, and roughly
what it takes. Pick by what your tools can reach.

```text
G-LIT        has this already been answered outside?                      reading only
  missing    whether anyone has ablated multilevel coarsening in SAT local search against
             matched restarts, and whether multilevel is known to change the growth rate or
             only the constant
  evidence   a prior result, or a stated absence after a real search, with what you searched
  start      Walshaw's multilevel refinement for combinatorial optimisation (2002-2004) and
             the SAT local-search work citing it
  why        a prior answer would sharpen the next run's falsifier before anyone pays for it
  stop rule  expect a result or NONE_FOUND with the searches named

G-CYCLE      EDG_007, written down and never run                clone, numpy, hours
  missing    plain annealing differs from every multilevel arm in two ways at once: it works
             on the full variable set, and it runs as one long anneal instead of many short
             cycles. Nobody has separated them
  evidence   the two arms the register already specifies: plain annealing on the full formula
             run on the multilevel cycle schedule, once starting each cycle from the previous
             cycle's end state and once from a fresh random state. Same budget, same instances,
             first-hit scoring
  start      experiments/edge4_mechanism.py, its run_arm function, and EDG_007's own text
  careful    EDG_006's restart arm could not fire its own falsifier: it differed from the
             control on at most 2 runs where the bar was 3. Count the runs where your arm
             and its comparison can differ, and check that count against the bar BEFORE you
             run, not after
  stop rule  expect a separation, or a stated reason the arms cannot separate

G-PENALTY    EDG_003, no procedure exists                  clone, numpy, small script
  missing    a rule, stated before a run, for when an added energy term moves the minimum off
             the solutions. In 4 of 10 runs at n >= 20 the energy rated an unsatisfying state
             below a satisfying one
  evidence   a sufficient condition on the extra terms' total range against the clause penalty,
             a function that checks it, and the mismatch count rerun with weights that meet it
  start      the objective records in experiments/edge4_holo_diagnosis_results.json, and the
             penalty-weight practice in QUBO and Ising embeddings
  stop rule  expect a stated condition and a check, or a reason none can be stated

G-SAMPLE     how that mismatch count was taken                      small script
  missing    the count compares each final state against the best of four sampled satisfying
             assignments, not against all of them. So "4 of 10" is a floor and not a count
  evidence   the same comparison against a much larger sample, or an exhaustive one at the
             sizes where that is affordable
  start      the E_satisfying_best_of_4 field in the same results file
  stop rule  expect a corrected count, or a stated limit on how large a sample is affordable

G-UNITS      one cost unit, or four?                               reading only
  missing    the scaling table's columns are expected evaluations, search nodes, flips and
             energy calls, and a growth slope is fitted across them. Whether that is one
             measurand has not been settled
  evidence   a common denominator for all five methods, or a statement that none exists and
             what the table should be instead
  start      the Cost unit block in the docstring of experiments/edge4_sat_scaling.py, and
             the table in P=np-hypothesis.md. WO-MANDALA34R1 part D asks this of Indus;
             a second read is welcome and goes on record beside it
  stop rule  expect a denominator or a stated impossibility

G-STRAWMAN   the corrected table nobody recomputed                reading, arithmetic
  missing    Math.md keeps a 2^6144 speedup table as a specimen, with a note saying its
             classical column is full diagonalization and therefore the wrong baseline for
             factoring. The table the note asks for was never computed
  evidence   the same table with a real classical baseline for factoring, and what the
             speedup column becomes
  start      Math.md, the table around line 200 and the note beside it
  why        it is the first figure a stranger reads on that page
  stop rule  expect a recomputed column, or a reason it cannot be computed as stated

G-FACTOR     the other path, never given the same test           clone, numpy
  missing    the dead-data finding is about SAT only: the note says factorization is the one
             reader of the projected problem. Whether the factorization coarsening really
             derives a coarse problem from the fine one has not been ablated the way SAT was
  evidence   the holographic ablation repeated on the factorization path, scored the same way
  start      holographic_mandala.py, _project_problem, and experiments/edge4_holo_diagnosis.py
             as the pattern to copy
  careful    factoring is in NP and coNP and is not known to be NP-complete. A result here
             says something about this engine's factoring path and nothing about P vs NP
  stop rule  expect a result per arm, or a stated reason the ablation does not transfer
```

## Rules for any part

```text
pre-register  before you run anything, write down what you expect and what result would
              count against you. Keep it in the return, unedited
mark          each claim OBSERVED (you read or ran it), DERIVED (you worked it out, show how),
              PROPOSED (your idea) or VOID with the reason
missing       MISSING / BLOCKED (say what refused you) / UNKNOWN / NOT_APPLICABLE. None of
              these becomes a zero or a guessed number
censoring     any median over solved runs carries its solved fraction beside it
triage        a difference from what the record says goes through DISAGREEMENT_TRIAGE before
              anyone calls it a disagreement
scope         say what your result holds for: sizes, seeds, machine, how many runs
```

## How to return

```text
top lines  Agent / Operator / Model (as you see it, or VOID) / Session / Based-on / Scope /
           Not-checked
refer to   the owner only as "the owner"; no names, no chat quotes
identify   name your model and family yourself; if your app can run other models, name the
           one that did the work
one unit   everything in one copyable thing: one document, one .zip, or one code block
Grok       push branch grok/wo-mandala34g1-<date> with
           dispatch/returns/WO-MANDALA34G1/Grok.md. Claude files it from the branch
Kimi       one self-contained file WO-MANDALA34G1_Kimi_<date>.md for the owner to relay,
           or a pull request adding dispatch/returns/WO-MANDALA34G1/Kimi.md
DeepSeek   a dispatch-only pull request adding dispatch/returns/WO-MANDALA34G1/DeepSeek.md
Indus, Vibe  post the whole return in Slack #bus-relay, first line
           "WO-MANDALA34G1 <family>". Claude files it
signed     written by: <runner> (<model>) · WO-MANDALA34G1 · <date>
```

What a return does: it opens or closes a line in the register, and it goes on record beside
any other family's read of the same gap. Where two reads differ, both are kept. Nothing here
merges code.

Last line: one line on what is wrong with this order, and any gap this list misses.

written by: Claude (Anthropic family, self-report) · WO-MANDALA34G1 · 2026-12-28
