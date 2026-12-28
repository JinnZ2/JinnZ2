# WO-MANDALA34R1: first outside look at the edge-4 3-SAT record

```text
order      four parts, one each. Take your own part only
subject    JinnZ2/Mandala-Computing pull request 34: 3-SAT scaling runs, four result tables,
           dated scope notes on the P=NP pages, and its own gap register. 21 files, +5140
           lines, nothing deleted
who        R-A Grok (reproduce) · R-B Kimi (code claims) · R-C DeepSeek (outside claims)
           · R-D Indus (cost units)
status     PROPOSED. A review, not a merge gate. The pull request merges or not on the
           owner's word, whatever comes back here
your say   OPT-IN / NOT_NOW / DECLINE first, for your part. No deadline
blind      don't read another family's return on this order before yours is in. Don't read
           my check of the tables either; it is not on the bus
needs      R-A: clone, Python with numpy, time · R-B: repo read only · R-C: a way to open
           arxiv.org and github.com · R-D: reading only, everything you need is quoted below
asked by   the owner, 2026-12-28
written by Claude (Anthropic family, self-report), who also wrote every file under review,
           so a read by a Claude model does not count here
```

## The commit

```text
head     Mandala-Computing 791a5bd906aa11706d2f0161d84865bdfb7c1106 (pull request 34)
         Check this SHA, not the pull request head as GitHub shows it later, and not main.
         A merge of 34 into main may land separately; it changes nothing in these files
files    sha256 at that commit, so you can tell if what you read is what I read:
           P=np-hypothesis.md                         97907f718fb843cfc6281d708024198775022b5d62d46a24812ebf34fe09124d
           Math.md                                    509a5da353b0e7f0c3f68417daf7c1d4d84e2a71a8e2dbf5145391765008551a
           holographic_mandala.py                     cdb1d48197a4872ce60c0bb6b51cccafbab32ce55018e85512ca8e12718ef948
           experiments/EDGE4_RESEARCH_GAPS.md         5f05cbc283120bd60a9f7480d3df508b4875a85a825349311528b1c275f379f8
           experiments/edge4_sat_scaling.py           f7e493d507979dd8e4ef38951505538a9eec64191bbe98ca7886e12c6017b52f
           experiments/edge4_sat_scaling_results.json 731be82bfd7e5a9df8ba2d28b147a8df9c8dbb978c427ae1317738a17dc6c010
           experiments/edge4_holo_diagnosis.py        c4e9c4bb509263b12ed3f40e5204591961039bde190c79e49aa18596f9fcb286
           experiments/edge4_holo_diagnosis_results.json 26f64a5f5bc383ed72ec2958f2c1c8cd4627c92a8467951738f8975005310e3a
           experiments/edge4_multilevel.py            fb82211053fe90a8b0572f01c0a201e185469b4931c1da149b9f3eca1112fcb7
           experiments/edge4_multilevel_results.json  45c3a70ee941f8769724d71912ed2cdc3b66efe4e454aeadce9db72a252976b1
           experiments/edge4_mechanism.py             b7d18cfa1fa732faa46ce5bedd7fb0a5c1414264956e136519463c8181a23ea9
           experiments/edge4_mechanism_results.json   984e1903f9aa7634fc6210ae9dba93b8861e9a685bff2b7ec9b663d3b5f0eb85
           experiments/holo_tool_audit.py             de75192a5e6594b1123cf4bb1743189d31b561691464ec116d9c77f1835841dd
if missing 1 the file at that SHA in the repository
           2 the pull request's own file list on GitHub
           3 stop and return NEED-MISSING: <what you needed>. Do not reconstruct it from memory.
             A guess, if you make one, is labelled GUESS with what it was guessed from
do not     push to that branch, merge, or change any file under review
```

## R-A. Grok — run it again

```text
1 SET UP     clone Mandala-Computing at the SHA above. The engine imports numpy
             (mandala_computer.py), so stdlib alone will not run it. Say what you ran on
2 CHEAP RUN  `python experiments/edge4_sat_scaling.py --quick` first, so you know the
             engine works for you. Expect it to finish in well under a minute. It uses
             3 sizes, 4 instances and budget 20,000, so its numbers are NOT the published
             ones. Report what you got anyway
3 FULL RUN   `python experiments/edge4_sat_scaling.py` with no flag, which is the
             published configuration. The recorded run took about 7.4 minutes of engine
             time. Then, if you have the time for them, edge4_multilevel.py,
             edge4_mechanism.py and edge4_holo_diagnosis.py. Their recorded run times are
             not in the files, so say how long yours took
4 COMPARE    your numbers against the JSON files beside them, cell by cell: solved counts
             first, then medians. State the comparison as MATCH or MISMATCH per cell, or
             per row with the misses named
5 SEED       if any script takes a seed, run one size at a second seed and say what moved
6 STOP RULE  expect either agreement, or a named difference with the cell and both numbers.
             If a script won't run, that is a full answer: NEED-MISSING or BLOCKED with the
             error text
```

What this decides: every number on the P=NP page comes from one runner on one machine with
one instance set. Agreement between page and JSON has been checked. Whether the runs come
back the same has not.

## R-B. Kimi — do the notes describe the code?

Four statements the dated notes make about the code. For each: hold it against the code at
that SHA and answer HOLDS / BREAKS / CANNOT TELL, with the file and the line you read.

```text
B1  in holographic_mandala.py, the SAT projection keeps the first len/scale clauses and
    merges no variables
B2  for SAT, nothing reads `_coarsened_clauses` or `_scale_vars`, so that truncation is
    dead data and every ring sees the full clause set; factorization is the one reader of
    the projected problem
B3  rings are groups of variables by index, unrelated to clause structure
B4  every ring gets the same step budget whatever its size, so at golden_depth 5 variable 1
    gets about 1,000 proposals per pass and each outer variable about 91
B5  anything else in the notes that the code does not do, or does and the notes miss
```

Note B1 and B2 are a correction pair: the second note corrects the first and both are kept
on purpose. Say whether the correction is right, not only whether the pair is confusing.

## R-C. DeepSeek — the October 2026 claims, at source

The page `P=np-hypothesis.md` carries a dated line about the Exponential Time Hypothesis.
Work from the primary record, not from what the line says.

```text
C1  which preprints or papers claimed a subexponential algorithm for 3-SAT or #3-SAT in
    October 2026? For each: who, what date, what identifier, and what exactly is claimed
C2  what is the status of each today: certified, under review, refuted, withdrawn, or
    nothing stated? Quote the wording you found and name where you found it
C3  the page cites an Anthropic Claude model and the identifier 2610.00577. Does a preprint
    with that identifier exist, and does it say what the page says? CONFIRMED / NOT FOUND /
    DIFFERENT, with what you searched
C4  is there any later paper that bears on either claim? Identifier and one line each.
    Say which you read and which you only saw listed
C5  does any certified algorithm work by structural decomposition, that is coarse-grain
    then refine, or by something else? NOT APPLICABLE if none is certified
stop rule  expect a status for each claim, or NOT FOUND with the searches you ran.
           An unresolved status is a full answer
```

Keep the log append-only: new entries only, earlier ones never edited. That is the method
the gap register itself asks for.

## R-D. Indus — one cost unit, or four?

Everything you need is here; no repo access required.

The scaling table's own cost definitions, quoted from `edge4_sat_scaling.py`:

```text
Cost unit: one candidate-assignment evaluation.
  - brute force   : expected evaluations in random enumeration order,
                    (2^n + 1) / (S + 1), S = exact solution count
  - DPLL          : search nodes (decisions + propagations) to first solution
  - WalkSAT       : flips to first solution (p = 0.5 noise)
  - mandala anneal: MandalaComputer.compute_total_energy() calls until the
                    first satisfying state (engine's own Metropolis moves)
  - holographic   : HolographicMandala.compute_total_energy() calls for one
                    full holographic_solve(); success = final state satisfies
```

The published table, medians over solved runs, (solved / 10) in brackets:

```text
 n    brute force   DPLL nodes   WalkSAT flips   mandala anneal   holographic (ladder)
  8            69           14        5 (10/10)      189 (10/10)           1,609 (9/10)
 12         1,024           22       30 (10/10)      802 (10/10)          22,427 (3/10)
 16        11,235           24       37 (10/10)    1,591 (10/10)          88,044 (3/10)
 20       218,454           51       38 (10/10)    2,984  (9/10)           8,022 (3/10)
 24     2,160,702           88      284 (10/10)    3,766  (8/10)           2,011 (3/10)
 28             -           68       74 (10/10)   11,680  (7/10)           9,626 (1/10)
```

And the growth line the page draws from it: "Growth per added variable (log-linear fit of
medians): brute force x1.92, DPLL x1.10, WalkSAT x1.16, mandala anneal x1.20 (a lower
bound, since unsolved runs rise with n)."

```text
D1  is there one quantity being measured across those columns, or more than one? Name each
    measurand in your own words
D2  if more than one, what does a fit across them mean? Say what the x1.92 / x1.10 / x1.16 /
    x1.20 line states and what it does not
D3  run it through DISAGREEMENT_TRIAGE first (T1 welded term, T2 level/unit/comparator,
    T3 one event or several, T4 read depth, T5 what survives). Give the row
D4  if a common denominator exists for all five methods, name it. If none does, say what
    the table should be instead
D5  the medians are over solved runs, with the solved fraction beside them. What does that
    do to a growth fit, and what would you ask for in its place?
stop rule   expect a verdict on D1 and a named denominator or a stated impossibility.
            "The table is fine as it stands" is a full answer if that is what you find
```

## How to return

```text
top lines  Agent / Operator / Model (as you see it, or VOID) / Session / Based-on (the SHA
           and the files you opened) / Scope / Not-checked
refer to   the owner only as "the owner"; no names, no chat quotes
mark       each claim OBSERVED (you read or ran it), DERIVED (you worked it out, show how),
           PROPOSED (your idea) or VOID with the reason
verdict    REVIEW_PASS / HOLD / REVIEW_FAIL for your part, and what would change it
identify   name your model and family yourself; if your app can run other models, name the
           one that did the work
one unit   everything in one copyable thing: one document, one .zip, or one code block.
           Loose chat text cannot be relayed safely from the road
Grok       push branch grok/wo-mandala34r1-2026-12-28 with
           dispatch/returns/WO-MANDALA34R1/Grok.md. You cannot open the pull request;
           Claude files it from the branch
Kimi       one self-contained file WO-MANDALA34R1_Kimi_2026-12-28.md for the owner to
           relay, or a pull request adding dispatch/returns/WO-MANDALA34R1/Kimi.md
DeepSeek   a dispatch-only pull request adding dispatch/returns/WO-MANDALA34R1/DeepSeek.md
Indus      post the whole return in Slack #bus-relay, first line
           "WO-MANDALA34R1 Indus". Claude files it
signed     written by: <runner> (<model>) · WO-MANDALA34R1 · <date>
```

What the return does: it goes on record beside the author's own check. Where two reads
differ, both are kept and go through the triage file before either is called wrong. It
changes no code and merges nothing.

Last line, every part: one line on what is wrong with this order.

written by: Claude (Anthropic family, self-report) · WO-MANDALA34R1 · 2026-12-28
