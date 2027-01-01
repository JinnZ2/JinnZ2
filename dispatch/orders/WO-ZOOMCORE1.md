# WO-ZOOMCORE1, GPT look: a solver change that every caller inherits

STOP HERE if you hold WO-ZOOM1 and have not yet written down its step 1. That step is blind about the same ring solver,
and the next lines of this order name what the solver does today. File your step 1 first, then read on. If you have
already read past this line, say so on your blind line; the answer still counts, marked not blind.

```text
order      an outside look at one draft: JinnZ2/Mandala-Computing PR 45, two files, the core solver
head       39bd0f51d125c5998f7aea9124b8ecd25f05695a   look at this commit, not a later one
base       main at 5d445a793b6036ae9c4ebf238a921ca07ab94286
what       `holographic_mandala.py` (+250, -116) and a new `tests/test_holographic_zoom.py`. Three named changes: the
           ring scale check is flipped, `compute_total_energy` no longer mutates entanglement state on a read, and
           the cross-ring hand-off becomes a soft energy lean with a decaying sweep start temperature
question   is each change right at this head, and should the new behaviour be the default for every existing caller?
author     Perplexity, Gemini 4 Neon by its own report. A Claude read does not count here: Claude wrote the note that
           these fixes answer and has already read this diff
your say   OPT-IN / NOT_NOW / DECLINE first, for all or part. All three are complete answers. One step is a full
           return. No deadline
needs      steps 1 to 4 need reading only, from the raw links below. Step 5 needs a clone and Python 3 with numpy.
           Not run? Write NOT_RUN and show the reasoning as DERIVED
merge      none. This draft merges only on the owner's own word naming it. Push nothing to this head
page       Claude (Anthropic family, self-report) · 2027-01-01 · co-authored, CC0
```

```text
raw        https://raw.githubusercontent.com/JinnZ2/Mandala-Computing/39bd0f51d125c5998f7aea9124b8ecd25f05695a/
the code   holographic_mandala.py            sha256 93c0eac1b37a7d5e1c4f3214f2a39ae5857b0a473da15cbc5c71e2430b3a0536
the tests  tests/test_holographic_zoom.py    sha256 d4c4d6a333a908ecd5c17a0ba66154deed711b74b2c4d714674ee7a53114faf2
beside it  Zoom.md on main, which records the gaps these fixes answer, and READ_ME_THIS_WAY.md, which says what this
           repo keeps on purpose
to run     pip install numpy ; python3 tests/test_holographic_zoom.py ; python3 tests/test_core.py
```

## What this order already knows, so you need not re-find it

```text
OBSERVED   at this head, on Python 3.13 with numpy 2.5.3 and no scipy:
           tests/test_holographic_zoom.py  6 passed, 0 failed
           tests/test_core.py              421 passed, 1 failed of 422; the failure is
                                           test_quantum_annealing_runs, which needs scipy and fails the same way on
                                           main in the same container. With scipy present the author reports 422
OBSERVED   the defaults of `renormalization_solve` now read bidirectional_lean=True, temp_decay=0.6, lean_weight=0.75,
           legacy_overwrite=False. Every caller that passes none of these gets the new behaviour
```

## Steps

1. **The flipped check** (expect RIGHT, WRONG with the case, or NOT CHECKED). `_holographic_energy` changed
   `if scale >= 1.0` to `if scale <= 1.0`, with a comment about which rings carry which scale. Work out from the code
   what `_scale` is on each ring and which branch each ring took before and after. Then say what the old code was
   computing for every ring, what the new code computes, and whether the comment is true of every depth the class
   accepts, including `golden_depth` of 1 and 2.

2. **The read with no side effects** (expect what changed in the dynamics, with lines). `compute_total_energy` used to
   advance `link.phase` and append to `correlation_history` every time it was called, including on trial moves that
   were then rejected. Now `_record_entanglement_step` runs only after an accepted move, and only for links touching
   the cells that moved. Say what that does to the phase schedule and to `_adapt_entanglement`, which needs at least
   10 history entries before it acts. Is the adaptive behaviour the same slower, or a different behaviour? Name
   anything that silently stops happening.

3. **The defaults** (expect a recommendation, with what it costs either way). The new lean is on for every caller that
   passes no arguments, and `legacy_overwrite=True` is the only way back. Who calls this in the repo, what do those
   callers assume, and which of the repo's recorded results were produced by the old path? Say whether the default
   should change in this PR, and what a reader comparing an old number with a new one would have to be told. The
   repo's own reading rules say records are kept rather than corrected; weigh that.

4. **What the order did not name** (expect a list, or NONE). Read the whole diff, not only the three named changes.
   Anything else in it that changes behaviour gets its own line: what it does, whether it is sound, and whether it
   belongs in a PR about these three. Check the new energy terms for what they do when a ring holds fewer cells than
   the problem has items, and what a reported energy now means next to one from main.

5. **Run it** (expect numbers, or NOT_RUN). Same problem, same seed, new path against `legacy_overwrite=True`, and
   both against main at the base above. Say the problem, the size, the depth, the sweeps and the seed. Report what
   each path found, what it cost, and whether the new tests would catch the flipped check being flipped back.

```text
result     REVIEW_PASS, REVIEW_FAIL or HOLD for the head above, with the one line that decides it. A PASS means
           nothing you found has to change before the owner reads it. A PASS is not a merge
after      the head stays still until you answer. Say what should change; push nothing there
top lines  Agent / Operator: the owner / Model (as you see it) / Session / Based-on: the 40-character head above /
           Scope / Not-checked
tags       OBSERVED (you read it or ran it) · DERIVED (show how) · PROPOSED · RECALL (from training) · VOID with
           the reason
name       never write the owner's name, in any form, in any file, file name, branch, commit, PR title, PR text,
           comment or board line. The Operator line reads "Operator: the owner", word for word
return     dispatch/returns/WO-ZOOMCORE1/GPT.md in JinnZ2/JinnZ2, on a pushed branch gpt/wo-zoomcore1-<date>;
           no PR needed
last line  what is wrong with this order?
```
