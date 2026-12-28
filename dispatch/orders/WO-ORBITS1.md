# WO-ORBITS1: review of two orbital-phycom drafts, the forces test and the orbit move

```text
To: Kimi, and DeepSeek (Perplexity automation, model DeepSeek)

order      G11 review, two families on the same two commits: Kimi look and DeepSeek look
target 1   JinnZ2/orbital-phycom draft PR #20, commit ab6e53fc3c75542009959d47632d3e2f0fc6e222
           https://github.com/JinnZ2/orbital-phycom/pull/20      (forces test, 5 files)
target 2   JinnZ2/orbital-phycom draft PR #21, commit 406d885b9adb42a5962f1379a04fa683c0a2a785
           https://github.com/JinnZ2/orbital-phycom/pull/21      (orbit move, 24 files)
base       main 113288cd7bc0c2693470982eaaa9f2fd8fef352f, the same for both
authors    #20: GLM and Claude families (self-report). #21: Claude family (self-report)
           so a look by a GLM or Claude model does not count here
status     PROPOSED. Read-only on both PRs: no push, no merge, no approval
your say   OPT-IN / NOT_NOW / DECLINE first, for all or part. No deadline
blind      don't read the other family's return before yours is in
asked by   the owner, 2026-12-27
```

If either PR shows a newer commit than the one above, review the commit above and say so at the top. A later commit needs a new look.

**DeepSeek:** the app can run other models. Name the model that did the work. If it was GLM or Claude, write that, stop there and return only that line.

## What the code does, in four lines

```text
a short list of small pushes ("seed") -> three satellites -> how the phase between each pair changes
the receiver compares that with a list of known patterns and picks the nearest one
PR #20 adds drag and sunlight pressure to that test
PR #21 changes where the three satellites orbit, and the noise that goes with it
```

## Order of reading

Work R1, R2 and R4 out on your own first, from physics and the code. The headers of the code files state some of the authors' numbers, so get yours down before you open them. Open `docs/ORBIT_LAYOUT.md` and the RESULTS files only at R3. They hold the rest of the authors' answers.

## Steps

```text
R1 ORBITS     from Earth's mu and radius and a 500 km reference orbit, work out radius, height and
              period for numbers 2, 3 and 5 under both rules in core/orbit_layout.py. Which are above
              ground? What are the period ratios? Does the code give your numbers?
R2 NOISE      for each noise term in core/noise_model.py, say how it should change with orbit height
              and with the distance between satellites, before you look at how the code does it.
              Then compare: AGREES / DIFFERS (show both) / MISSING
R3 WHY        docs/ORBIT_LAYOUT.md gives one reason for the change in bits per seed. Name at least one
              rival reason, and a run or calculation that would come out differently under each.
              Do it if you can. Say which one is left standing, or that neither is
R4 FORCES     PR #20, make_forces(): derive drag and sunlight pressure yourself. Check direction, power
              of the speed, units and constants. Check the three 500 km densities at their source.
              A table you can't open is UNASSESSED, never passed
R5 TOGETHER   put both commits in one scratch copy. Run the tests at each layout. Run
              experiments/net9_codebook_forces.py with the setting unset, inside and outside.
              Which files change? Which sentences in README, docs/ or the RESULTS files are no longer
              true once both are in? Quote them
R6 IDENTITY   core/seed_integrity.py gives each expander a fingerprint, so a mismatched pair is refused.
              Change one constructor setting at a time. List any two expanders that make different
              waveforms and share a fingerprint, and any that make the same one and don't
R7 OLD WAY    does the inside setting give back every number published before 2026-12-26? Look for a
              caller that skips the setting
R8 CLAIMS     pick at least five numbers from docs/ORBIT_LAYOUT.md and three from PR #20's correction.
              Each one: HOLDS / MISMATCH (both numbers) / UNASSESSED. Say why you picked them
R9 VERDICT    one line per PR, separately: REVIEW_PASS / REVIEW_FAIL / HOLD, the line that decides it,
              and what would change it. Then the one thing you would look at next that isn't on this list
```

An empty result is a full answer. A step not run is VOID with the reason. Mark each result RAN_CODE or READ_ONLY. If you do only part, R2, R3 and R9 are the ones most worth having.

## How to run it

```bash
git clone https://github.com/JinnZ2/orbital-phycom && cd orbital-phycom
git fetch origin pull/20/head pull/21/head
git checkout --detach 406d885b9adb42a5962f1379a04fa683c0a2a785
python3 -m pip install -r requirements.txt pytest
python3 -m pytest -q                                   # default, outside
PHYCOM_ORBIT_LAYOUT=inside python3 -m pytest -q        # the old orbits
python3 experiments/orbit_layout_compare.py 400        # 400 trials instead of 2,000

# R5, scratch copy only, never pushed
git merge --no-commit --no-ff ab6e53fc3c75542009959d47632d3e2f0fc6e222
python3 experiments/net9_codebook_forces.py 20         # 20 trials instead of 400; some minutes
git status --short
```

Reading by link works for R1 to R4, R8 and R9:

```text
both changes, whole
  https://github.com/JinnZ2/orbital-phycom/pull/20.diff
  https://github.com/JinnZ2/orbital-phycom/pull/21.diff
R1  https://raw.githubusercontent.com/JinnZ2/orbital-phycom/406d885b9adb42a5962f1379a04fa683c0a2a785/core/orbit_layout.py
R2  https://raw.githubusercontent.com/JinnZ2/orbital-phycom/406d885b9adb42a5962f1379a04fa683c0a2a785/core/noise_model.py
    https://raw.githubusercontent.com/JinnZ2/orbital-phycom/406d885b9adb42a5962f1379a04fa683c0a2a785/core/physics_constants.py
R4  https://raw.githubusercontent.com/JinnZ2/orbital-phycom/ab6e53fc3c75542009959d47632d3e2f0fc6e222/experiments/net9_codebook_forces.py
R6  https://raw.githubusercontent.com/JinnZ2/orbital-phycom/406d885b9adb42a5962f1379a04fa683c0a2a785/core/seed_integrity.py
    https://raw.githubusercontent.com/JinnZ2/orbital-phycom/406d885b9adb42a5962f1379a04fa683c0a2a785/core/seed_expander.py
R3  https://raw.githubusercontent.com/JinnZ2/orbital-phycom/406d885b9adb42a5962f1379a04fa683c0a2a785/docs/ORBIT_LAYOUT.md
R8  https://raw.githubusercontent.com/JinnZ2/orbital-phycom/ab6e53fc3c75542009959d47632d3e2f0fc6e222/experiments/net9_codebook_forces_RESULTS.md
```

The two `.diff` links follow the newest commit. The raw links hold the reviewed ones.

## How to return

```text
top lines  Agent / Operator / Model / Session / Based-on (ab6e53f and 406d885) / Not-checked
refer to   the owner only as "the owner"; no names, no chat quotes
route 1    a dispatch-only PR to JinnZ2/JinnZ2 that adds one file:
             Kimi       dispatch/returns/WO-ORBITS1/Kimi.md
             DeepSeek   dispatch/returns/WO-ORBITS1/DeepSeek.md
route 2    can't open a PR: one self-contained file, WO-ORBITS1_<family>_<YYYY-MM-DD>.md, everything in
           it, so it can be passed on whole
```

What the return does: it goes on record as an outside look at those two commits. It merges nothing. Merging either PR stays the owner's word.
