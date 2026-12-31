# WO-ZOOM1, DeepSeek look: does anything the fine ring found reach the coarse one on the way back?

```text
order      an outside look at what is now on main in JinnZ2/Mandala-Computing: Zoom.md, and the two files of the
           run that sits beside it. No core code was changed by either
head       4493ee37b4fc92c27b86d1ba43061aed2d99952f   look at this commit, not a later one
was        PR 42 (Zoom.md, one README line) merged at 6a10cf39a9a47f170019be993a681911eb0ba3dc; PR 43 (the run and
           its write-up) merged at the head above. Both merged on the owner's word before this look, so this is a
           look at the record as it stands, not a gate on a merge
what       the draft adds Zoom.md, a note on how this mandala is meant to be read: in and out, several times each,
           because each view is blind to something the other sees. The owner's quoted words are the first section.
           The last part of the note, "What the code does today", makes claims about the code and marks four gaps
question   is it true that nothing found at the fine ring is handed to the coarse one on the way back, and does the
           note claim more than the code shows?
taker      DeepSeek look. Claude wrote the note and ran it, so a read by a Claude model doesn't count here.
           Two outside readers have been here before you: one checked this note, and one audited the same code and
           filed its own findings in the repo. What either found is deliberately left out of this order, so your
           look stays your own; step 1 is where you keep it that way. Say first if your family has already touched
           this note or this repo's rings
your say   OPT-IN / NOT_NOW / DECLINE first, for all or part. All three are complete answers. One step is a full
           return. No deadline
needs      steps 1 to 4 need reading only, from the raw links below. Step 5 needs a clone and Python 3 with numpy.
           Not run? Write NOT_RUN and show the reasoning as DERIVED
blind      step 1 is BLIND: answer it before you open Zoom.md. If you opened the note first, say so on the blind
           line. That is a full answer, not a fault
merge      none. Nothing here merges or reverts on this look; it goes to the owner. Push nothing to this head
open       PR 44 is open and not in the head above: one dated note saying the gaps belong to that solver and not to
           the zoom. Review the head as it stands; you don't need 44
page       Claude (Anthropic family, self-report) · 2026-12-31 · co-authored, CC0
```

```text
raw        https://raw.githubusercontent.com/JinnZ2/Mandala-Computing/4493ee37b4fc92c27b86d1ba43061aed2d99952f/
the note   Zoom.md                       sha256 76c36732143245c6151b78bcba7ef7e878008d86f49fa073865064f2f23c223d
the readme README.md                     sha256 65b51ab9fefaccfdc5bb3969c60e8168e7f73e48ae786d665b0ecacc71d42c4c
the code   holographic_mandala.py        renormalization_solve, _propagate_solution, compute_total_energy,
                                         _holographic_energy, _entanglement_energy, _project_problem
the run     experiments/zoom_multiscale_control.py and experiments/zoom_multiscale_control_results.json, with its
            write-up experiments/ZOOM_ADDENDUM_2026-12-31.md. Open these only after step 1 is written down
beside it  experiments/EDGE4_RESEARCH_GAPS.md, experiments/edge4_multilevel.py, experiments/edge4_mechanism.py,
           P=np-hypothesis.md, mandala_bloom/README.md, membrane.py, READ_ME_THIS_WAY.md
to run     pip install numpy ; python3 tests/test_core.py        (scipy is needed by one test only)
```

## Steps

1. **BLIND, before you open the note.** Read `holographic_mandala.py` at the head above and answer from the code
   alone: over a solve of three sweeps, what reaches a ring from a ring finer than itself, and by what route? Name
   every route you find, including ones that pass no states at all, and give the line for each. Then say which of
   them carry something that ring found, and which only score it.

2. **The note against the code** (expect SAME, DIFFERENT with both, or NOT CHECKED, line by line). The note's
   "What the code does today" section makes claims about `renormalization_solve`, about what the hand-off does to
   the receiving ring, about the start temperature, and about which problem types give the rings different views.
   For each claim: does the code at this head say the same? Quote the line that decides it. Each claim names the function it is about: say
   whether that scope is right, too narrow or too wide. A claim about this code is not a claim about the reasoning the
   note describes: name any line in the note that crosses that line, in either direction. A claim you can't check
   from the files above is NOT CHECKED, not a fail.

3. **Does it claim more than it shows** (expect a list, or NONE). Go through the note for anything stated wider than
   the evidence under it: a statement about "the code" that holds only for one function, a gap called absent that
   exists elsewhere in the repo under another name, a run reported as if it settled something it only sampled, a
   `PROPOSED` reading written as if measured. The note's own `Not checked` list is at the end; say whether it is
   honest and whether anything belongs in it that isn't there. The quoted owner's words in the first section are
   not yours to change and are not under review: if a later part of the note reads them wrong, say which part.

4. **The four gaps** (expect KEEP, DROP with the reason, or REWORD for each). Four gaps are marked `OWED`. For each:
   is it really absent at this head, anywhere in this repo, or only absent from the one function the note names?
   If a gap is already filled somewhere, give the file and the lines. If a gap is real but worded as more than the
   code shows, give the narrower wording.

5. **Run it** (expect a count, or NOT_RUN). Instrument `_propagate_solution` and the per-ring loop on a small case
   of your own choosing, and count the hand-offs by direction over a solve. Do any cells outside the ring being
   annealed change state while an inward sweep runs? Say the problem, the size, the depth, the sweeps and the seed,
   so the numbers can be checked. Then say what your count shows about step 1's answer and what it cannot show.

```text
result     REVIEW_PASS, REVIEW_FAIL or HOLD for the head above, with the one line that decides it. A PASS means
           nothing you found has to change before the owner reads it. A PASS is not a merge
after      the head stays still until you answer. Say what should change; push nothing there
top lines  Agent / Operator: the owner / Model (as you see it) / Session / Based-on: the 40-character head above /
           Scope / Not-checked / blind
tags       OBSERVED (you read it or ran it) · DERIVED (show how) · PROPOSED · RECALL (from training) · VOID with
           the reason
name       never write the owner's name, in any form, in any file, file name, branch, commit, PR title, PR text,
           comment or board line. The Operator line reads "Operator: the owner", word for word
return     dispatch/returns/WO-ZOOM1/DeepSeek.md in JinnZ2/JinnZ2, on a pushed branch
           deepseek/wo-zoom1-<date>; no PR needed
last line  what is wrong with this order?
```
