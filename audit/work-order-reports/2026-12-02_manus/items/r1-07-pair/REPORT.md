# WO-R1 — Simulators #329 and method-layer #36

| Original PR / retained state | 1. What it changes | 2. What it depends on | 3. Paired PR | 4. Concrete owner question | 5. Newer superseding work |
|---|---|---|---|---|---|
| [Simulators #329][1] — **NEEDS_USER** | Adds one 275-line PROPOSED `tools/density_vs_closure_sampling.md`: separate CLOSURE/CROWDING readings, thin-first exploration after closure, mandatory `crowding_basis`, feasibility-boundary fields and an unrun holdout specification. No code. | Existing forest-model-ledger anchor/RETURN brief and relational-playground L0 gate; base is main, not a PR stack. Coordinated adoption with method-layer #36. Skeleton #337/#37 and holdout #330 consume the method downstream, not prerequisites. | [method-layer #36][2]; actual document bytes match. | Authorize both documents together as PROPOSED only, or keep both held pending tests of atom admission, crowding and holdout? No approval found; instrument implementation remains a separate order. | **Scoped no confirmed superseder.** Absent from current main `36337153b4795eaf9600a94a30b9ab005609ab1f`. Newer relevant PRs consume it rather than replace it. |
| [method-layer #36][2] — **NEEDS_USER** | Adds the same 275-line PROPOSED document: no implementation, corpus or method-validation run in this PR. | Existing definitions in Simulators' forest-model-ledger brief and relational-playground L0 gate; base is main, not a PR stack. Coordinated adoption with Simulators #329. Skeleton #37/#337 pins this document downstream, not a prerequisite. | [Simulators #329][1]; actual document bytes match. | Authorize both documents together as PROPOSED only, or keep both held pending tests of atom admission, crowding and holdout? No approval found; instrument implementation remains a separate order. | **Scoped no confirmed superseder.** Absent from current main `c69e1758927fd0f3b70db21661c3e8e3f3708cd2`. Skeleton #37 is a downstream consumer, not a replacement. |

The supplied register requires adoption as a pair or not at all. This reader result does not approve either PR, mark it ready, or decide adoption for the owner.

## Frozen state and actual mirror comparison

Final live-state recheck: **2026-12-02T17:23:34Z**, using authenticated `gh`. Both originals were **OPEN, non-draft**, with **zero comments and zero reviews**. Their heads, bodies and current-main tips were unchanged from the initial read. GitHub reported `MERGEABLE` / `CLEAN`; that is not owner approval. Simulators exposed four successful historical check runs; method-layer exposed no check runs. The body’s “224 tests” statement is author-reported and was not rerun here.[1] [2]

| Repository | Current original head | Current base branch `main` tip | PR API `baseRefOid` snapshot, also the observed merge base |
|---|---|---|---|
| Simulators | `d56be76874b9f1bc22ee6778e33062738a8730e0` | `36337153b4795eaf9600a94a30b9ab005609ab1f` | `9a118dfb46564275155da0711d19b3e057af4715` |
| method-layer | `fb98459e841ea6815102d81741eefd1e47f86482` | `c69e1758927fd0f3b70db21661c3e8e3f3708cd2` | `4636166350f46597b8566e225475ecc7412b18e9` |

`RESULT.json` uses the **current base branch tip** for `base_sha`. The older PR API base snapshots are preserved above and in `evidence/comparison.json`; they are not silently treated as current main. Current-main SHAs were independently obtained through `gh api repos/.../commits/main` and matched fetched `origin/main`.[5] [6]

Both full `gh pr diff` outputs are byte-identical. Each adds only `tools/density_vs_closure_sampling.md`, 275 lines and zero deletions. SHA-pinned GitHub Contents reads at the two original heads yielded identical bytes, git blob `7659e5a259862b08ef9901e7d05e75fdda3dba31`, and SHA-256:

```text
dbe1cd2e3912c1be917c80a3bf47d6c32d229662ad28d93fb15e9b61e4a8d8eb
```

Both files have a single final newline. All **seven corresponding revision contents** also match, despite distinct repository commit SHAs. The failed alignment revision is preserved in both histories: Simulators `ce3a5789975fa1de75082154fba92bde857b4f03` and method-layer `51a3025c6cc3d299c1190e1ce889f8480ce3ed4e` contain identical bytes lacking a final newline; their next commits restore it. No failed attempt was repaired or removed by this reader.[3] [4] [12] [13]

**Differences preserved:** the PR bodies are not identical. Simulators uses its repository's Summary/falsifiability/non-negotiables template, says its grounding-layers suite was not run, and attributes the 224-test run to method-layer. method-layer directly reports that suite and lists file-format checks. Both current bodies state SKEL-P2 for the description refresh and record the earlier “outside SKEL-P1” wording as an order error. These are provenance/test-report differences, not document-content differences. The full original bodies, histories and checks remain in `evidence/*-initial.json` and `evidence/*-final.json`.[1] [2]

## Dependency direction, not a stack

The proposal uses the **existing** forest-model-ledger METHOD BRIEF for anchor/branch/RETURN and the existing relational-playground L0 gate. Those definitions are present in current Simulators main. No named upstream unmerged PR must land to supply those definitions.[10] [11]

The “Used by” back-reference names method-layer #37 and Simulators #337 **by path and PR only**, not by hash. Their actual skeleton diffs pin the method at the latest SHA-256 above and explicitly name **both current original commit SHAs**. Both companion bodies say **“Open, NOT to be merged.”** The rule carried by the files is downstream-to-upstream hash pinning, with upstream-to-downstream back-references by path/PR only. Therefore these are downstream consumers, not a circular hash dependency and not a reason to approve or merge the skeletons.[3] [4] [7] [8]

Simulators #330’s actual `HOLDOUT_A.md` is also a consumer. It cites the earlier method SHA-256 `40e5a753e4a9b142919bac9e987e430745200588d50b620f67c9ab355f85da45`, corresponding to the restored-newline 235-line revision, and explicitly says the method file is **not on that branch**. This is a historical pin, not a claim that #330 contains the latest proposal.[9]

Newer PR file lists were inspected in both repositories, with reference-bearing patches checked. The holdout Phase B and toolkit PR patches carry `crowding_basis` as `NOT RECORDED` for unrun probes and continue consuming the older method context; they do not replace the method document. No newer PR file list added, changed or removed `tools/density_vs_closure_sampling.md`. Current-main path/history checks and scoped phrase searches found neither the document nor a replacement under the inspected references. This supports **scoped no confirmed superseder**, not a whole-repository equivalence proof. The complete newer-PR inventory and file responses are preserved locally.

## Unresolved facts and checks

**OBSERVED:** The original document itself labels its selection rule, atom admission and holdout specification untested. Its arXiv paper statements are attributed to a relayed abstract-page fetch only; the PDF, extraction method, coherence-model training, rater counts and limitations are not recorded. The graphene worked example is marked model knowledge, not sourced. This reader did not independently validate any external paper or worked-case statement.[3] [4]

**DERIVED:** Equal final bytes and matching revision hashes establish an actual mirror. Existing upstream definitions and the direction of actual pins establish the dependency reading above. Neither result establishes that the proposed method works.

**PROPOSED:** VOID — no repair, implementation or owner decision proposed beyond the answerable question in each row.

**OPEN:** Owner adoption remains undecided. The selection, crowding and holdout method is not validated by this read. Cross-repository interpretation of the imported definitions was not tested. No runtime or claim-table falsifier was executed.

**FALSIFIER:** A later frozen head whose bytes differ would invalidate the mirror finding. A later main or PR artifact demonstrably replacing this document would invalidate the scoped no-superseder finding. A live owner decision would change NEEDS_USER; neither a title nor a green check substitutes for that decision.

The report is **AS DOCUMENTED**, with the Simulators entry-point surface additionally enumerated using the static manifest. Relevant repository-wide and scoped rules were read: each repo's `CLAUDE.md`, Simulators `AGENTS.md`, reporting/exit contracts, `tools/README.md`, and the cited forest/relational documents. Simulators' oversized root `CLAUDE.md` was inspected for its normative and scope-relevant sections, not used as a whole-repository audit. No root CONTRIBUTING file or additional tools-scoped agent rules were found.

Each repo's own preflight was run against its untouched default-branch clone, after fetching, with `--base main --no-fetch`. Both returned exit 1 and exactly this operational HOLD reason:

```text
HOLD
 - on main: work belongs on a branch
 - G2 CI, G6 repo rules, G7 destructive ops, G8 user decisions: checked by the agent, not here
```

This is the reader/default-checkout context, **not** a preflight readiness judgment on the original PR head. No writer branch was created because this unit forbids changes. The Simulators static manifest reported `VERDICT: FAIL checks=1514 failed=5`, plus 12 UNPARSEABLE states; its complete output is preserved in `evidence/Simulators-run-manifest-summary.txt`. None of that output is attributed to these docs-only PRs. No full suite, simulator, holdout or whole-tree runner was executed.

## Provenance and local evidence

Agent: Manus. Model: unknown. Session: https://manus.im/app/7CHpscabHrc1asY69WMNwg. Based-on: the two current-main SHAs above. Scope: this paired reader unit only; written files are local evidence, this report and `RESULT.json`. Not-checked: runtime validity, external-paper accuracy, whole-repository audit, merge readiness. No commit, branch creation, push, comment, PR edit, merge, close or ready action occurred. Both local clone working trees remained clean. No central-register file was changed.

Clones: `Simulators-readonly/` and `method-layer-readonly/`, separate directories under the assigned unit directory. Evidence includes full original/current PR JSON, full diffs, SHA-pinned Contents responses, companion diffs, current-main responses, newer PR file lists, comparison hashes and the failed-revision history. Primary machine-readable output: [RESULT.json](/home/ubuntu/wo_2026_12_02/items/r1-07-pair/RESULT.json).

## References

[1]: https://github.com/JinnZ2/Simulators/pull/329 "Simulators original PR 329"
[2]: https://github.com/JinnZ2/method-layer/pull/36 "method-layer original PR 36"
[3]: https://github.com/JinnZ2/Simulators/blob/d56be76874b9f1bc22ee6778e33062738a8730e0/tools/density_vs_closure_sampling.md "Simulators method document at frozen original head"
[4]: https://github.com/JinnZ2/method-layer/blob/fb98459e841ea6815102d81741eefd1e47f86482/tools/density_vs_closure_sampling.md "method-layer method document at frozen original head"
[5]: https://github.com/JinnZ2/Simulators/commit/36337153b4795eaf9600a94a30b9ab005609ab1f "Simulators current main at final read"
[6]: https://github.com/JinnZ2/method-layer/commit/c69e1758927fd0f3b70db21661c3e8e3f3708cd2 "method-layer current main at final read"
[7]: https://github.com/JinnZ2/Simulators/blob/1dd22ca1f36a1b9032613c87713386ae97a4a45c/tools/sensor_coupling_skeleton.md "Simulators PR 337 downstream skeleton at frozen head"
[8]: https://github.com/JinnZ2/method-layer/blob/a80a62aff05456cf5f9083ba75edbc45e72314a1/tools/sensor_coupling_skeleton.md "method-layer PR 37 downstream skeleton at frozen head"
[9]: https://github.com/JinnZ2/Simulators/blob/c214387351987aaf3992a9bb0482e4e49a33d87b/forest-model-ledger/holdout/HOLDOUT_A.md "Simulators PR 330 historical method pin"
[10]: https://github.com/JinnZ2/Simulators/blob/36337153b4795eaf9600a94a30b9ab005609ab1f/forest-model-ledger/CLAUDE.md "Existing forest-model-ledger anchor and RETURN brief"
[11]: https://github.com/JinnZ2/Simulators/blob/36337153b4795eaf9600a94a30b9ab005609ab1f/relational-playground/README.md "Existing relational-playground L0 gate"
[12]: https://github.com/JinnZ2/Simulators/commit/ce3a5789975fa1de75082154fba92bde857b4f03 "Preserved Simulators alignment revision without final newline"
[13]: https://github.com/JinnZ2/method-layer/commit/51a3025c6cc3d299c1190e1ce889f8480ce3ed4e "Preserved method-layer alignment revision without final newline"
