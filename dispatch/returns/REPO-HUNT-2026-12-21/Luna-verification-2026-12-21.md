# REPO-HUNT 2026-12-21 — Luna verification receipt

Agent: Luna
Model: Muse Spark 1.3 (Meta AI)
Operator: the owner
Based-on: JinnZ2/JinnZ2 main f0c5946a128b29a5ef7c008359cbe31d39f979f1
Scope: dispatch-only verification receipt; draft PR, no merge
Route: owner pasted the hunt report 2026-12-21 14:06 CST, Luna verified
read-only, owner said "Ok let's post" 2026-12-21 14:10 CST

## Report as pasted (owner relay)

Both formula-audit and study-aperture still use `main` as their GitHub
default branch with no branch-setting change and zero README-to-code drift.
Since last Monday's hunt at `d0403a8`, formula-audit advanced two commits
via PR #30 to commit 920d3c1, registering the 7 exit-code lines so all 31
registered claims pass, 0 lines are UNCHECKED (no remaining line numbers),
and the 343-test suite passes within tested scope (1 skipped). Since last
Monday's hunt at `b942102`, study-aperture advanced two commits via PR #60
to commit 6802fb1, registering its 3 remaining lines so all 11 registered
claims plus the quick start pass, 0 lines are UNCHECKED (no remaining line
numbers), and `run_checks.sh` prints `ALL CHECKS PASSED` within tested
scope. No fixes are proposed this week.

## Verification (OBSERVED, Luna read-only check 2026-12-21)

Report matches in the checked scope; no deviations found.

### formula-audit

- Default branch: `main`
- Head: `920d3c19f5de5be5ae72ee4bc94db7eea7ebd315`
- PR #30 merged; base was `d0403a8`, head commit `382ef06` — two commits
  advanced (feature + merge)
- Hunt reproduced: `31 registered, 0 lines UNCHECKED`
- Full suite reproduced (full clone): `Ran 343 tests … OK (skipped=1)`
  - Note: a shallow clone shows skipped=2 (`test_named_commits_exist`
    needs history); unshallowing restores skipped=1, matching the report.

### study-aperture

- Default branch: `main`
- Head: `6802fb1522b77e14803bae019abe71b7c649bab8`
- PR #60 merged; base was `b942102`, head commit `73af3fa` — two commits
  advanced
- Hunt reproduced: `11 registered + quick start run as written; 0 lines
  UNCHECKED`
- `run_checks.sh` reproduced: ends `ALL CHECKS PASSED`, exit 0

## Scope limits / Not-checked

- "Zero README-to-code drift" verified only as the hunt defines it:
  heuristic line selection, 0 UNCHECKED in both repos. Lines outside the
  hunt pattern are not covered.
- "No branch-setting change" not independently verifiable from read tools —
  only current default branch `main` on both is confirmed.
- No fixes proposed / none made; nothing written to either repo by the
  verification. Merge/G11 of this receipt is the round's call.
