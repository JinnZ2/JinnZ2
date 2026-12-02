# WO-C1 — TAF PR #88

Outcome: **RESOLUTION_DRAFT**, with HOLD for unreported CI and owner approval. [New draft #101](https://github.com/JinnZ2/thermodynamic-accountability-framework/pull/101) preserves the clone-refspec note from [original #88](https://github.com/JinnZ2/thermodynamic-accountability-framework/pull/88) on current main. Original #88 remains OPEN and unchanged. No PR was merged or closed; the central register was not edited.

Agent: Manus. Model: unknown. Session: https://manus.im/app/7CHpscabHrc1asY69WMNwg. Both new commits were authored and committed by Manus <dev-agent@manus.ai>, with the six required provenance trailers and no invented co-author.

## Frozen heads and claim

Current default `main`: `b7132c3b0b23f70830f7cf09cf81c08fb6003949`.[1]
Original `claude/clone-refspec-note` head: `c9dd2329513ac5b36b227a7b328cbf25d9ac6949`.[2]
Merge base: `30038f3bbd049558c2e10558776b2f4f7806fb7c`.[3]

GitHub's original-PR metadata reports base `953f1a820c51253bbbb1b30a6215fce26fbc404b`. That discrepancy is retained in evidence, not substituted for current main: gh's branch and Git-ref APIs plus the fetched main agree on `b7132c3b0b23f70830f7cf09cf81c08fb6003949`.

New branch: `manus/conflict/thermodynamic-accountability-framework-88-20261202`.
Claim commit: `4a29e69348cdb0eb384e3e9af94ed33e6c5600cc`.[4]
Final new head: `3da1d06c11b09538098567514175c95ff5ef5439`.[5]
The claim was pushed and draft #101 opened immediately after the first commit, before the canonical integration commit. Final resync left both source heads unchanged. The edited canonical EOF and review update were reread; working tree is clean.

## Actual conflict and what each side changed

There is exactly one actual conflicting path: `CLAUDE.md`. This was established with Git, not just the GitHub label:

```text
git merge-base b7132c3b0b23f70830f7cf09cf81c08fb6003949 c9dd2329513ac5b36b227a7b328cbf25d9ac6949
30038f3bbd049558c2e10558776b2f4f7806fb7c

git diff --binary 30038f3bbd049558c2e10558776b2f4f7806fb7c b7132c3b0b23f70830f7cf09cf81c08fb6003949
git diff --binary 30038f3bbd049558c2e10558776b2f4f7806fb7c c9dd2329513ac5b36b227a7b328cbf25d9ac6949

git merge-tree --write-tree b7132c3b0b23f70830f7cf09cf81c08fb6003949 c9dd2329513ac5b36b227a7b328cbf25d9ac6949
exit 1; evidence tree e5321f2d65c7f1722edb3274c6fc2a53c34b77e1
stage 1: 21e7ade4869696b20db5b0835d28babe4b6760f0 CLAUDE.md
stage 2: b58baca992c9de76abccbff1a7f2e8a3c9244369 CLAUDE.md
stage 3: de1debcaf9851b56e9b9923f30738efdd88a9838 CLAUDE.md
CONFLICT (content): Merge conflict in CLAUDE.md
```

Original #88 adds only 15 lines at EOF: clone-refspec-note v1.1, explaining single-branch shallow clones and the all-branch fetch refspec. Main adds a ten-line #82 follow-up at the same EOF, documenting five schema reader fixes and silent-fill experiments with no choice picked. Elsewhere in this shared file, main adds newer audit notes, commands, a PR workflow rule and directory entries, and coarsens personal and location-specific details. Both complete scoped diffs were read. The full main-side diff and changed-path inventory were retained, but unrelated implementation semantics were not audited.

The intended original note is **not carried by main**. Exact-byte membership fails; `git grep` on the whole frozen main tree for `clone-refspec-note`, `Shallow clones are single-branch` and `--no-single-branch` finds no matches. `git log origin/main -S clone-refspec-note -- CLAUDE.md` finds no carrying commit. Carrying commit SHA: **VOID**. Thus SUPERSEDED is not supported.

## Preservation delivered

`CLAUDE.md` is exactly the full current-main bytes plus the original 460-byte added suffix. Main's follow-up and every other existing statement remain intact; its privacy coarsening is not reverted. The 460-byte source has SHA-256 `de1326bfa2ceb0f1d3fdb93084b0c63f1953bd35d8bedb7d2a6b5ed2ef2599b3`.

The only other new PR files are `docs/conflict_review/pr_88_20261202/README.md`, `clone_refspec_note_original.md` and `source_manifest.json`. The manifest records frozen URLs, blob IDs, SHA-256 hashes and restoration commands. Exact full merge-base/main/original-head versions are preserved locally under this item's `evidence/CLAUDE.*.md`, not republished with historical personal details. Their gh content responses matched fetched Git bytes.

Full-source SHA-256 hashes: merge base `f9106a80924f95647ba454bfa79e5cb22f3252f2eddeb0a1a558a551d6112f6b`; main `8a5e969fdf42a526dda14ad66f5bb2c37aed8e2b866626a1ca55ef515ae5e4ee`; original head `636555f4a75426054c288f18ca60748785f63cb82d0c2def44a05f6b65d48a58`.

No existing pinned/verbatim file or license changed. No existing file was deleted. No original branch was modified, rebased, amended or force-pushed. Canonical semantic choice: **VOID**; both EOF additions coexist. The source note's first-push failure claim is preserved, not independently validated.

## Checks and exact HOLD reasons

Targeted preservation check PASS: all main bytes remain, the original suffix is exact, the three source archives and manifest hashes match, all **630 other pre-existing main files** are unchanged byte-for-byte, and no scoped conflict markers remain. `git diff --check` PASS. The staged chat-paste check exits 0 with no changed Python files; it is not a runtime test.

No repository `agent_preflight.py` exists. The supplied fallback was read and run against this clone on the final new head, using `--base main --no-fetch` after explicit all-branch fetch: **PASS**, with overlap notices. Open PRs #83, #87 and #88 touch `CLAUDE.md`; the final draft names them and every fetched-ref overlap listed by preflight. Their unrelated proposed changes were not imported. No IDs were allocated.

Replacement `git merge-tree --write-tree origin/main HEAD` exits 0 with tree `4ecba4c3329111bcebdd847a5c36d5440bcec156`; GitHub also reports #101 MERGEABLE/CLEAN. This verifies Git compatibility, not owner approval.

**HOLD — CI NOT_REPORTED:** six fresh polls over about one minute yielded no checks. Final head has zero check runs, zero commit-status contexts, and no workflow runs on the new branch. Combined commit status is pending. Since the repository contains a pull-request chat-paste workflow, no checks is not evidence that no CI exists or that CI passed. No new workflow was created. Original #88's old successful check does not validate the new head.

**HOLD — owner approval:** this changes `CLAUDE.md`, an agent-rules file. AGENT_ROUTINE G9 and the repository PR workflow require owner approval. Approval is absent. The PR remains draft and no merge was attempted.

Not checked: whole-repository runtime behavior; unrelated main-side implementation semantics; reproducing the source note's first-push tracking-ref failure; why CI did not report; owner approval. Scope is finite conflict preservation, not a whole-repository audit. The root `CLAUDE.md`, referenced entry/reading guidance and relevant check documentation were read; no repository `AGENTS.md`, `CONTRIBUTING*` or nested named rule files were found in the frozen trees.

## Evidence files and reasoning

All paths are under `/home/ubuntu/wo_2026_12_02/items/c1-02/`: `evidence/merge-base-to-main.diff`, `merge-base-to-original.diff`, `merge-base-to-main-CLAUDE.diff`, `merge-tree-initial.txt`, `merge-conflict-tail.txt`, frozen gh JSON responses, `preflight-final.txt`, `preservation-submit.txt`, `final-head-check-runs.json`, `new-branch-workflow-runs.json`, `new-head-status.json`, `original-ref-final.json`, `new-pr-final.json` and commit-provenance output. `check_preservation.py` is the reusable targeted local check; it does not modify repository files. Initial failed read-only setup attempts are retained in terminal history; no original source or another item's directory was changed.

OBSERVED: one measured EOF content conflict; original note absent from current main; all three gh contents match Git; local preservation/preflight pass; CI unreported; original head unchanged.

DERIVED: original #88 is not superseded; additive placement preserves both EOF contributions without reverting later main content.

PROPOSED: leave draft #101 for owner review, with the original PR untouched.

OPEN: owner approval and CI reporting/completion. Canonical semantic choice: VOID.

FALSIFIER: newer main already carries the note; any byte from either contribution is altered or lost; another pre-existing main path changes; another actual conflict appears at the frozen source heads.

## References

[1]: https://github.com/JinnZ2/thermodynamic-accountability-framework/blob/b7132c3b0b23f70830f7cf09cf81c08fb6003949/CLAUDE.md "Frozen current-main CLAUDE.md"
[2]: https://github.com/JinnZ2/thermodynamic-accountability-framework/blob/c9dd2329513ac5b36b227a7b328cbf25d9ac6949/CLAUDE.md "Frozen original PR head CLAUDE.md"
[3]: https://github.com/JinnZ2/thermodynamic-accountability-framework/blob/30038f3bbd049558c2e10558776b2f4f7806fb7c/CLAUDE.md "Frozen merge-base CLAUDE.md"
[4]: https://github.com/JinnZ2/thermodynamic-accountability-framework/commit/4a29e69348cdb0eb384e3e9af94ed33e6c5600cc "Manus claim commit"
[5]: https://github.com/JinnZ2/thermodynamic-accountability-framework/commit/3da1d06c11b09538098567514175c95ff5ef5439 "Manus append-only preservation commit"
