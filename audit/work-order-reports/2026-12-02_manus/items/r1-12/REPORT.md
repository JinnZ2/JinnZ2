# WO-R1 / r1-12 — thermodynamic-accountability-framework #99

**Reader completed; disposition remains NEEDS_USER.** No readiness, approval, adoption or merge decision is made here. No GitHub mutation, tracked-file edit, commit, branch creation, comment or PR action was performed. The distinct clone is `taf-r1-12/` inside this item's directory; evidence and scripts are outside the clone.

## Current state and frozen sources

Rechecked through authenticated `gh` after a final `git fetch origin`, at approximately **2026-12-02 17:24:50Z**. [Original PR #99](https://github.com/JinnZ2/thermodynamic-accountability-framework/pull/99) is **OPEN, non-draft, unmerged**, with no comments or reviews. Its check is completed SUCCESS, but the workflow is explicitly **warn-only chat-paste checking**, not experimental validity testing.

- Current original head: [`49d9cc738892b692a7af14f3b8c88338fc545520`](https://github.com/JinnZ2/thermodynamic-accountability-framework/commit/49d9cc738892b692a7af14f3b8c88338fc545520), branch `structured-entry-v2-register`.
- Current PR metadata base (`gh pr view baseRefOid` and REST `base.sha`): [`aaf5e1f1479ea777af8815eda04883f5483d52c7`](https://github.com/JinnZ2/thermodynamic-accountability-framework/commit/aaf5e1f1479ea777af8815eda04883f5483d52c7), base branch `main`. This is the value in the JSON row's `base_sha`.
- **Separately, current main branch tip**: [`b7132c3b0b23f70830f7cf09cf81c08fb6003949`](https://github.com/JinnZ2/thermodynamic-accountability-framework/commit/b7132c3b0b23f70830f7cf09cf81c08fb6003949). Do not mistake the PR metadata base for the current main tip.
- Registration commit: [`9ca880a6fd5bc3f1bf86a2e22726ab71bc163dbd`](https://github.com/JinnZ2/thermodynamic-accountability-framework/commit/9ca880a6fd5bc3f1bf86a2e22726ab71bc163dbd), preceding the results commit in Git history.

## Five concise answerable fields

| Original PR | What it changes | What it depends on | Paired PR | Concrete owner decision/question | Newer superseding work |
|---|---|---|---|---|---|
| TAF [#99](https://github.com/JinnZ2/thermodynamic-accountability-framework/pull/99) — NEEDS_USER | Registers and records structured-entry v2: 30 new MAIN items × 2 arms × 3 runs plus 6 non-decision v1 error items; sampling/keys, outputs/logs and both scorings. Corrected outcome RECOMMEND: U 21/30, S 25/30, b=4, c=0, p=0.125, zero WRONG items. Does not implement DRT enforcement. | Merged #98 verifier/draft (merge aaf5e1f1479ea777af8815eda04883f5483d52c7), #97 v1 scorer/error data (merge 9b54614b1769638a93d8a16e0b8c25f0d4b0b131), #95 read-depth quotes and #96 source-text hashes; full reproduction also requires the absent frozen source texts. No pending stacked prerequisite. | None; #97/#98 are antecedents, not mirrors. | Accept the documented post-registration scorer deviation and file the corrected RECOMMEND result, authorizing optional structured-entry documentation/flag-only with no cap, or retain it as experimental pending more evidence? The reported thread approval of the run is not independently visible on GitHub and is not merge/adoption approval. | **Scoped no confirmed superseder.** Current main b7132c3b0b23f70830f7cf09cf81c08fb6003949 and newer merged #100 do not replace this experiment; no newer PR beyond #100 was present in the refreshed full PR inventory. |

## Evidence and unresolved facts

**OBSERVED.** The full PR body, 12-file diff (20,665 additions / 19 deletions), timeline, commits, current checks, and all six changed JSON datasets were captured through `gh`. Every changed file's GitHub content was decoded and matched byte-for-byte to the frozen clone; the complete diff was parsed and its path/count totals matched GitHub. Repository rule discovery at head/main found `CLAUDE.md`, and no `AGENTS.md`, `CONTRIBUTING*` or nested rule files. Reviewed the guide's development/PR policies and relevant audit notes, its full-file scoped/directive scan, `READING_PROTOCOL.md`, AI guidance, audit README, registration and development log. New main's `AUDIT_LINK.md` expressly says QUEUED / NOT_TESTED and to preserve originals.

The prerequisite [#98](https://github.com/JinnZ2/thermodynamic-accountability-framework/pull/98) body still describes #97 as unmerged; current state disproves that stale sentence: [#97](https://github.com/JinnZ2/thermodynamic-accountability-framework/pull/97) merged at `9b54614b1769638a93d8a16e0b8c25f0d4b0b131`, then #98 merged at the PR's base `aaf5e1f1479ea777af8815eda04883f5483d52c7`. [#95](https://github.com/JinnZ2/thermodynamic-accountability-framework/pull/95) supplies read-depth quotes used to exclude audited passages; [#96](https://github.com/JinnZ2/thermodynamic-accountability-framework/pull/96) supplies the source-text hash manifest. Both are merged.

**DERIVED.** Recomputing majorities, counters and the sign-test decision from the saved per-run scores reproduces both outcomes: corrected MAIN **RECOMMEND** (21 vs 25; p=0.125), original-code MAIN **REQUIRE** (21 vs 27; b=6, c=0, p=0.0312). Direct rescoring of every U output also matches. The score-changing items are N05 (one run changes, majority unchanged), N08 and N11 (S majority becomes MISSING). Other preserved row differences concern secondary fields, not additional majority changes. This validates internal arithmetic, **not** full independent source-based scoring.

All eight registration hash pins match registration commit `9ca880a6fd5bc3f1bf86a2e22726ab71bc163dbd`. At head, seven still match; `score.py` differs by the explicit `strip_other_values` correction and one selftest. Its registered SHA-256 is `57f24f1c1eb422ebd8bf3023e706857bd2529e734ca4d98ab4787a251e61e4cd`; its head SHA-256 is `486abdd4971efc5d3dcb24af7f0c5bc24f829c690b7249a6c5ac30e616a5ddb1`. The original stays accessible in Git and the pre-fix scoring is retained. This is a documented post-registration deviation, not an unchanged frozen scorer; no repair was attempted.

**PROPOSED.** VOID — this reader makes no new adoption or implementation proposal. The original registered RECOMMEND action is optional documentation/flag-only, unlike REQUIRE's DERIVED cap. The diff changes audit artifacts only, not `core/denominator_trace.py` or other enforcement code.

**OPEN.** The named frozen source `.txt` files are not tracked/present in this clone; only their SHA-256 manifest is available. Thus source-derived candidate regeneration and full S quote-verification cannot be independently reproduced from this checkout. Fresh downloads would not prove equality to the frozen extracts and were not substituted. The preregistration asserts user approval in a separate thread, but the PR has no independent approval record. The promised secondary unmarked-elision count remains expressly OPEN; exhaustive hand-checking of IN_RUNS accepts/rejections is not established by the aggregate report. The original reports lexical-key bias, one fixed reader, a verifier tuned on v1, and only one clear avoided error among four MAIN wins; none is evidence of general validity.

**FALSIFIER.** Source texts matching the manifest and an independent rerun that changes the reported S scoring, or confirmed newer work actually replacing these artifacts/actions, would change this scoped conclusion. Neither was established here.

## Newer work and checks

The [base-to-current-main comparison](https://github.com/JinnZ2/thermodynamic-accountability-framework/compare/aaf5e1f1479ea777af8815eda04883f5483d52c7...b7132c3b0b23f70830f7cf09cf81c08fb6003949) contains four newer commits, touching only README, AUDIT_LINK and audit-index/number-provenance sidecars. None touches the 12 PR paths. [#100](https://github.com/JinnZ2/thermodynamic-accountability-framework/pull/100), merged as `b7132c3b0b23f70830f7cf09cf81c08fb6003949`, flags rates in antecedent v1/read-depth results as PROPOSED sidecar candidates; it does not rerun, overturn or replace v2.

Read-only selftests: **score 17/17; verifier 18/18**. The captured [PR check run](https://github.com/JinnZ2/thermodynamic-accountability-framework/actions/runs/46424289167/job/141867135023) is warn-only. No repo preflight exists, so the supplied fallback was run against this own clone with `--no-fetch --branch structured-entry-v2-register` after synchronization: **HOLD**, for four newer main commits and missing Agent/Model/Session/Based-on/Scope/Not-checked trailers on both original commits. The naming message is a note; `origin/pr99` overlap is the local copy of this same PR, not a second claim. These are recorded observations, not permission to rewrite the original. Worktree status remained clean.

## Reader provenance and local evidence

Agent: Manus  
Model: unknown  
Session: https://manus.im/app/7CHpscabHrc1asY69WMNwg  
Based-on: original head `49d9cc738892b692a7af14f3b8c88338fc545520`; current main `b7132c3b0b23f70830f7cf09cf81c08fb6003949`  
Scope: read-only #99 and required antecedent/newer-work evidence; wrote only this item's local evidence, report and result JSON  
Not-checked: independent source-based S rescoring, source acquisition integrity, off-GitHub approvals, full repository audit, general model validity  
Relayed-from: VOID (no relayed source text reproduced)

Raw gh snapshots, frozen source responses, full diffs, CI log and checks: `evidence/`. Deterministic validation: `evidence/data-validation.json` and `evidence/inspect_pr99.py`. A failed first script attempt (unnormalized `../` Git object path), its script and terminal error were preserved separately; the normalized rerun passed. Deliverable JSON: `RESULT.json`.
