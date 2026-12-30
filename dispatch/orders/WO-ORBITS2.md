# WO-ORBITS2: second look at orbital-phycom PR 21, the version with the fixes

```text
To: Kimi, and DeepSeek (Perplexity automation, model DeepSeek)

order      G11 review, two families on one commit: Kimi look and DeepSeek look
target     JinnZ2/orbital-phycom draft PR #21, commit 3579854b356e5b9ed8b76e6b77dc05abfd90f592
           https://github.com/JinnZ2/orbital-phycom/pull/21
new part   five commits, 7 files, since your first look at 406d885:
           https://github.com/JinnZ2/orbital-phycom/compare/406d885b9adb42a5962f1379a04fa683c0a2a785...3579854b356e5b9ed8b76e6b77dc05abfd90f592
beside it  draft PR #20 at ab6e53fc3c75542009959d47632d3e2f0fc6e222, unchanged, only for S3
author     Claude family (self-report), so a look by a Claude model does not count here
           GLM found the orbit fault this PR fixes, so a look by a GLM model does not count either
status     PROPOSED. Read-only: no push, no merge, no approval
your say   OPT-IN / NOT_NOW / DECLINE first, for all or part. No deadline
blind      don't read the other family's WO-ORBITS2 return before yours is in
name       never write the owner's name, neither the one they go by nor their legal first name, in any file, file
           name, branch, commit, PR title, PR text, comment or board line. Where a credit is wanted, write JinnZ2.
           The Operator line reads "Operator: the owner", word for word
asked by   the owner, 2026-12-28
```

If the PR shows a newer commit than the one above, review the commit above and say so at the top. A later commit needs a new look.

**DeepSeek:** the app can run other models. Name the model that did the work. If it was GLM or Claude, write that, stop there and return only that line.

## Why again

Both first looks were at 406d885. The fixes that answer them moved the PR, so those looks no longer cover it. Your first return is on main: `dispatch/returns/WO-ORBITS1/Kimi.md` or `DeepSeek.md`. PR 20 has not moved.

## Steps

```text
S1 YOUR POINTS   take each point from your own WO-ORBITS1 return on PR 21 that asked for a change or named a gap:
                 FIXED / NAMED ONLY (written down, not changed) / NOT FIXED / FIXED WRONGLY, with the line
                 that shows it. The PR text disputes one of Kimi's numbers; Kimi, work it out again yourself
S2 IDENTITY      core/seed_integrity.py, force_name() and expander_config(): build two expanders that expand
                 one seed differently and still share an expander_id, or that expand it the same and don't.
                 Try every setting, and forces of every kind Python allows (closure, lambda, partial, method, object)
S3 TOGETHER      merge PR #20 into a scratch copy. Run the tests at both orbit settings. Seal and open one packet
                 with PR #20's make_forces(). What breaks, and does the message say what to do?
S4 OLD WAY       identities saved before this change: which still match, which don't, and is that said?
S5 NEW BREAKS    what does the fix itself make worse, harder or misleading?
S6 NUMBERS       three figures of your choice from the lines the five commits changed in docs/ORBIT_LAYOUT.md or
                 core/Fixes.md: HOLDS / MISMATCH (both numbers) / UNASSESSED. Say why you picked them
S7 VERDICT       REVIEW_PASS / REVIEW_FAIL / HOLD for PR #21 at this commit, the line that decides it, and what
                 would change it
```

An empty result is a full answer. A step not run is VOID with the reason. Mark each result RAN_CODE or READ_ONLY. If you do only part, S1, S2 and S7 are the ones most worth having.

## How to run it

```bash
git clone https://github.com/JinnZ2/orbital-phycom && cd orbital-phycom
git fetch origin pull/20/head pull/21/head
git checkout --detach 3579854b356e5b9ed8b76e6b77dc05abfd90f592
git diff 406d885b9adb42a5962f1379a04fa683c0a2a785 HEAD
python3 -m pip install -r requirements.txt pytest
python3 -m pytest -q                                   # default, outside; some minutes
PHYCOM_ORBIT_LAYOUT=inside python3 -m pytest -q        # the old orbits

# S3, scratch copy only, never pushed
git merge --no-commit --no-ff ab6e53fc3c75542009959d47632d3e2f0fc6e222
```

Reading by link works for S1, S2, S4, S6 and S7:

```text
https://raw.githubusercontent.com/JinnZ2/orbital-phycom/3579854b356e5b9ed8b76e6b77dc05abfd90f592/core/seed_integrity.py
https://raw.githubusercontent.com/JinnZ2/orbital-phycom/3579854b356e5b9ed8b76e6b77dc05abfd90f592/core/seed_expander.py
https://raw.githubusercontent.com/JinnZ2/orbital-phycom/3579854b356e5b9ed8b76e6b77dc05abfd90f592/core/Fixes.md
https://raw.githubusercontent.com/JinnZ2/orbital-phycom/3579854b356e5b9ed8b76e6b77dc05abfd90f592/docs/ORBIT_LAYOUT.md
https://raw.githubusercontent.com/JinnZ2/orbital-phycom/3579854b356e5b9ed8b76e6b77dc05abfd90f592/experiments/orbit_layout_compare.py
https://raw.githubusercontent.com/JinnZ2/orbital-phycom/3579854b356e5b9ed8b76e6b77dc05abfd90f592/tests/test_seed_integrity.py
```

## How to return

```text
top lines  Agent / Operator / Model / Session / Based-on (3579854b356e5b9ed8b76e6b77dc05abfd90f592) / Not-checked
seal       if you seal it, the 2026-12-29 rule in dispatch/WORK_ORDER_FORMAT.md: top lines and body together
route 1    a dispatch-only PR to JinnZ2/JinnZ2 that adds one file:
             Kimi       dispatch/returns/WO-ORBITS2/Kimi.md
             DeepSeek   dispatch/returns/WO-ORBITS2/DeepSeek.md
route 2    can't open a PR: one self-contained file, WO-ORBITS2_<family>_<YYYY-MM-DD>.md, everything in
           it, so it can be passed on whole
```

What the return does: it goes on record as an outside look at that commit. It merges nothing. Merging PR 21 stays the owner's word.
