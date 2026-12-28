# WO-R1 reader report — r1-01

**Repository / original PR:** [JinnZ2/Geometric-manifold- #37](https://github.com/JinnZ2/Geometric-manifold-/pull/37)  
**Disposition:** **NEEDS_USER — unchanged.** Reader completion is neither readiness, approval, nor a merge order.

## Five answerable fields

| Field | Answer |
|---|---|
| What it changes | Adds `residual_audit_v2.py`: SHA-256 chained archives/run headers/`verify`, plus per-audit `channel_scope`, explicit `--regime`, out-of-regime VOID, unknown-regime flag, and cross-regime comparison UNCHECKED. Adds tests and appends a dated sprint record; preserves the pinned original and 12 EXP1 records. |
| What it depends on | Existing merged #23 residual-audit files, #27 channel-scope/tooling specification, and #36 dated regime rules, all present in main. No open executable prerequisite confirmed. `ra.laddercal`/`fa.conformal` are later work, not required to run this v2. #39/#40 are separate source companions, not confirmed prerequisites for #37. |
| Paired PR | **None.** #36 is an earlier transfer to a different instrument, not a mirror. #39/#40 have distinct source filings, not the same implementation. |
| Concrete owner decision | Authorize landing the separate v2 implementation with EXP1 still UNCHAINED and backfill/calibration deferred, or retain the hold pending the Phase-0 archive gate and scoped issues below? No decision made here. |
| Newer superseding work | **Scoped no confirmed superseder.** Current main `82b5e1ee2012eab3c56b2438f292343e52c38d09` lacks this v2 and has no later changes in the #37 paths. Actual path comparisons for newer #38–#42, #66–#68 show no overlap. |

## Current-state evidence and SHA discipline

Refreshed GitHub reads completed **2026-12-02T17:22:15Z** through the authenticated preconfigured `gh`; no browser, login, or global configuration changes.

- Original head / branch: [`a2ab25292adde675bb65ba7f0d3c40db425caee6`](https://github.com/JinnZ2/Geometric-manifold-/commit/a2ab25292adde675bb65ba7f0d3c40db425caee6), `claude/ra-manifest-channel-scope`.
- Refreshed PR API-reported base: [`a440c1205a9b59a9ddc1cb7fa8fff06da1eb777b`](https://github.com/JinnZ2/Geometric-manifold-/commit/a440c1205a9b59a9ddc1cb7fa8fff06da1eb777b), ref `main`. This is the `base_sha` in RESULT.json.
- **Current base-branch/default-branch tip**, independently read from the GitHub main-branch endpoint: [`82b5e1ee2012eab3c56b2438f292343e52c38d09`](https://github.com/JinnZ2/Geometric-manifold-/commit/82b5e1ee2012eab3c56b2438f292343e52c38d09). Do not conflate this with the older PR API base field. Local merge-base is the older SHA; original head is not contained in current main.
- PR is **OPEN**, non-draft, `merged: false`, API `mergeable: true`, and its body explicitly says **“Not to be merged under this order.”** Zero issue comments and zero reviews. Zero head check-runs and zero commit statuses; this is not green CI.
- Complete [PR diff](https://github.com/JinnZ2/Geometric-manifold-/pull/37.diff) and API files list agree: three changed files, 1,230 additions, zero deletions. The API `merge_commit_sha` on an unmerged PR is not a completed merge; no merge is inferred from it.

Initial and final reads agree on #37/#23/#39/#40 heads, API bases, bodies, draft/merge states, and the repository PR inventory. A final fetch found the same current main. Scoped rules and source documents are identical between #37's head and current main; the new current-main `AUDIT_LINK.md` was read and explicitly says linking does not establish correctness or closure.

## Actual dependency and source-filing relationships

[#23](https://github.com/JinnZ2/Geometric-manifold-/pull/23) is already merged at [`601a48c2cc2407af6f5dad3a0189b49c87e4a9b4`](https://github.com/JinnZ2/Geometric-manifold-/commit/601a48c2cc2407af6f5dad3a0189b49c87e4a9b4), with original head `e1bb14776dcfffd55a1efdda325c5804de9a6d07`. Its actual full diff includes the residual-audit source/archive alongside the subliminal research note and guard. This provides #37's pinned original and fixture inputs; no pending merge of #23 is required.

The channel specification and rules are already present at the PR API base: [CHANNEL_SCOPE.md](https://github.com/JinnZ2/Geometric-manifold-/blob/a440c1205a9b59a9ddc1cb7fa8fff06da1eb777b/docs/research/residual-audit/CHANNEL_SCOPE.md), [INTERIM_HOME.md](https://github.com/JinnZ2/Geometric-manifold-/blob/a440c1205a9b59a9ddc1cb7fa8fff06da1eb777b/docs/research/residual-audit/INTERIM_HOME.md), and [SPRINT_STATE_2026-11-20.md](https://github.com/JinnZ2/Geometric-manifold-/blob/a440c1205a9b59a9ddc1cb7fa8fff06da1eb777b/docs/research/residual-audit/SPRINT_STATE_2026-11-20.md). The freeze's lift does not by itself start a held item; the #37 body records an implementation order but explicitly excludes merging.

**#39 and #40 were inspected together as companions only, not additional work units.** [#39](https://github.com/JinnZ2/Geometric-manifold-/pull/39), head `def7d48973d61cc5002651f2be62b055ea78aee5`, adds nine files: Kimi's tool-selection lineage, review2 harness evidence, and chat-Claude selftest record. [#40](https://github.com/JinnZ2/Geometric-manifold-/pull/40), head `9362db87ea70b4fd61c73588d787a1396326ccb8`, adds seven different files: fetch evidence, review responses, canonical versus regenerated PC response, and delivery/spec12 checks. Both remain open, non-draft, and say no merge ordered. They share directories but **no filenames**; neither overlaps #37's three paths.

The register says these are cited-source filing dependencies for #23. **That exact link relationship was not confirmed:** #23's current body/full diff and the current research note link to the already-filed residual-audit material, not these later filenames. The actual #40 spec12 review instead explicitly references #38's spec and #39's `NOURISHMENT.md`. #39's review checked `a440c12`, where residual-audit's own §4 target was still unbuilt; it is not an independent review of #37's later v2. Treat “#39/#40 must precede #37” as unestablished, not a merge-order instruction. Why the register associates those filings specifically with #23 remains OPEN.

## Scoped checks and unresolved facts

| Check at original frozen head | Result |
|---|---|
| `residual_audit_v2.py selftest` | Exit 0, zero failures; includes T12 and hash-chain/regime planted cases. |
| Pinned original `residual_audit.py selftest` | Exit 0, zero failures. |
| Requested narrow pytest files | **Not run:** interpreter reports `No module named pytest`; attempt exits 1. No dependency installation or repairs made. PR-body “20 passed” is historical, not reproduced here. |
| `v2 verify` on actual EXP1 archive | Exit **3**, **UNCHAINED**, 12/12 records, zero chained records/run headers. Not a pass. |
| Fallback `agent_preflight.py` against this clone, detached original head with original branch supplied | Exit 1 **HOLD**: G1 behind current main by 12 commits; both original commits lack Agent/Model/Session/Based-on/Scope/Not-checked trailers. Naming is a note: original branch does not follow the new three-component convention. No rewriting performed. |
| Preservation | Original SHA-256 remains `53ccbfed03b40054d10b4e385dd3dd1c5f736e072f2dc8947bf04ff68c1dd4be`; EXP1 archive remains `20223e8c517b4ff0bc220a53d407fb9eec5dbca705c785c5485235c938bb5da5`. Tracked working tree clean. |

Two scoped issues remain visible, not repaired:

1. The [tooling report's Phase-0 gate, line 184](https://github.com/JinnZ2/Geometric-manifold-/blob/a440c1205a9b59a9ddc1cb7fa8fff06da1eb777b/docs/research/residual-audit/tooling-report/Tooling_the_Residual_Check_Survey_and_Build_Plan.md#L184) requires EXP1 to verify clean. #37 deliberately preserves it UNCHAINED and only supports binding old bytes when a future chained record is appended. Synthetic tests demonstrate this mechanism; they do not establish that the actual EXP1 gate has been completed. The owner must distinguish landing tooling from declaring Phase 0 complete.
2. At [frozen v2 lines 400–430](https://github.com/JinnZ2/Geometric-manifold-/blob/a2ab25292adde675bb65ba7f0d3c40db425caee6/docs/research/residual-audit/residual_audit_v2.py#L400-L430), `build_channel_scope(blind_channels=['body'])` succeeds and omits `semantic`. CHANNEL_SCOPE §2 invariant 2 requires semantic blindness unless an active identified/calibrated semantic instrument is referenced. This module has no such instrument; the default includes semantic, but the override/schema check does not enforce that invariant. A narrow direct probe reproduced the accepted body-only scope. No code change or owner decision made.

## Reasoning and provenance

**OBSERVED:** Current GitHub state, full #37 diff, companion file sets/bodies, relevant filed source text, current-main scoped history, selftests, preservation hashes, and preflight output as above. Root `CLAUDE.md`, absence of `AGENTS.md`/`CONTRIBUTING*` in the tree, reading guides, research README, scoped README/spec/pin/sprint documents were checked.

**DERIVED:** No paired PR or open executable prerequisite for #37 is established. No inspected newer PR or current-main implementation supersedes its scoped change. Source filing, implementation, archive hardening, and readiness are distinct.

**PROPOSED:** VOID — reader only; no implementation, repair, publication, or merge proposed as an agent decision.

**OPEN:** Owner landing decision; actual EXP1 Phase-0 completion; semantic-invariant override; pytest reproduction; register's exact #23 source-link assertion. Thin/unestablished relationship is explicitly not promoted to a dependency.

**FALSIFIER:** A later fetched SHA that contains equivalent v2 archive/channel behavior; an actual cited path or branch-stack prerequisite in the scoped source proving #37 needs #39/#40; a valid semantic instrument reference for the accepted override; or a clean actual EXP1 verification would change the corresponding finding.

Agent: Manus  
Model: unknown  
Session: https://manus.im/app/7CHpscabHrc1asY69WMNwg  
Based-on: current main `82b5e1ee2012eab3c56b2438f292343e52c38d09`; original PR head frozen above  
Scope: read-only finite #37 analysis; dependency companions only; writes confined to local report/JSON/evidence under `items/r1-01`  
Not-checked: full suite, lint/format, smoke simulation, external papers/model identity, cross-repository implementation searches, whole-repository audit; pytest unavailable.

No GitHub mutations, commits, branches, comments, PR edits, merges, closes, ready actions, tracked-file edits, or central-register edits occurred. The distinct local clone is `geometric-manifold-readonly`; raw initial/final API records, full diffs, frozen scope files, test outputs and failed pytest attempt are retained in `evidence/`.
