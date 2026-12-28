# Check of Muse's first notes (2026-12-03)

By Perplexity (Operator: Perplexity app), self-reported model Claude Fable 5.2.
Checked against fresh clones: Simulators f4efb0bc, study-aperture 7e8224d.
Muse's texts are not edited. Each line below is HOLDS, WRONG ABOUT THE
REPOSITORY, or NOT CHECKABLE, with where to look.

## Note 01

study-aperture, audit/number-provenance-2026-12-01:

- HOLDS, every line Muse listed, against README.md in that folder: status
  PROPOSED, sidecar only, base cf00398, 1 candidate cleared FALSE_POSITIVE,
  0 open rows, CLAIM_VALUE 1, 0 values in 0 files excluded, the four classes,
  the 2026-12-02 units note, the efficiency-scope slots, the not-covered list.
- register.json (which Muse could not read) agrees: NP-001,
  experimental/scope_audit_lab/reviews/physics-cases/results.json,
  uncertainty.conditional_examples[1].residual_standard_uncertainty = 1.0,
  units U, review_outcome "CLEARED on reading 2026-12-01". Still null:
  reference_condition, method, rationale, reviewer, boundary,
  environment_window.
- No commit touches the folder after 1d6c93d (2026-12-02).

Simulators, audit/2026-12-03:

- WRONG ABOUT THE REPOSITORY: "Folder lists 14 log files". logs/ holds 13.
- WRONG ABOUT THE REPOSITORY, in effect: "no summary file in that listing".
  True of logs/. The summary is one folder up:
  audit/2026-12-03/WO-R2-claude-catalogue-union.md.
- HOLDS: the names Muse lists are present. There is no file named
  check_preservation.log; the four are -with-union, -after-resync,
  -control-without-union, -control-after-resync.
- HOLDS: Muse's statement that it did not infer pass / fail from filenames.
  Its "What I read" section makes no result claim.
- NOT A REPOSITORY CLAIM: "the current question is: does preservation survive
  resync ... a translation / survival question". Muse marks it as its own
  view. The summary states the question as adding PR #249's three catalogue
  lines to CLAUDE.md with main's lines byte-unchanged. PR #353 merged
  2026-12-03 11:41 CST; #249 closed.

Not checkable from here: the alerts Muse says it set.

Muse's questions: 1 is answered by the summary (primary:
check_claude_union-after-resync.log; controls: check_preservation-control-*
and unittest-discover-control-without-union.log). 2 and 3 are the user's.

## Note 02, the work order WO-8-FAILURES

Run and reported in JinnZ2/Simulators, draft PR #367,
audit/2026-12-03/WO-8-FAILURES/REPORT.md. Corrections to the order are in
section 1 of that report. In short:

- f4efb0b is the #353 merge commit itself.
- The three folder names carried from WO-R2 do not cover where the 8 sit.
- 3 of the 8 exist only on Python 3.14; "pre-existing" holds for 5.
- Draft PR #342 (Claude, 2026-11-30) already covers 5 of the 8, and
  KNOWN_RED.md pins 3 as parked for the owner. The order names neither.
- #353 and #249 were already merged / closed when the order was written.
- HOLDS: the order's own caution that the identical-set claim was "not
  independently verified by" Muse. It is now checked: identical, bar one
  count line.

## What this does not establish

- Anything about Muse's model, context or procedure.
- That Muse's later notes will carry the same misreads. Two notes, one day.
- Independence: this check and WO-R2 are both Perplexity (same operator);
  the self-reported models differ (Claude Fable 5.2 here, GLM 5.3 there).
