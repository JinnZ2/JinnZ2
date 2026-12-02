# WO-R1 · r1-05 · Simulators #246

| Original PR | What it changes | What it depends on | Paired PR | Concrete owner decision | Newer superseding work |
|---|---|---|---|---|---|
| [JinnZ2/Simulators #246][1] — **NEEDS_USER** | Adds AUDIT_NOTES §12 and a test pinning that contradictory claim text can still be `supported` with no finding; README test count 69→70. No gate/API implementation change. | Existing `claim()`/G-SUP/G-LAYER and registry already in main. Mandala-Computing #34 contains the cited caller/case, not a merge prerequisite. Main’s later README aliases from #252 must be preserved on any future resync. | None; Mandala #34 is a source companion, not a mirror or stack. | Should this limitation-and-test record land under the existing structural-only support contract, or remain held pending separately scoped structured direction-checking work? No owner answer is recorded. | **Scoped no confirmed superseder:** current main lacks §12 and its test; newer merged #252 only appends README aliases. It does not implement direction checking or replace this change. |

## Frozen state and sources

Reviewed through authenticated, read-only `gh` calls on 2026-12-02, with a final refresh at approximately 17:25Z. Original #246 is OPEN, non-draft, unmerged; GitHub currently reports MERGEABLE/CLEAN. There are no issue comments, review comments, or reviews in the retrieved records. Reader completion is not readiness or approval. [1]

| Ref | Frozen SHA |
|---|---|
| Original PR head, `claude/gate-content-blindness` | `411b22e951fa9d3259f1edb9b7cc903d503e5bff` |
| Original PR base SHA reported by both REST and GraphQL, `main` | `7e23b8c7fbaa0c0ceeb8efa85dd5b3ba9b312513` |
| Actual current `main` branch tip, independently read from the branch API and fetched clone | `36337153b4795eaf9600a94a30b9ab005609ab1f` |

The JSON `base_sha` preserves the current PR API’s reported base SHA, **not** the independently refreshed main tip. These two values differ and must not be conflated. The PR has one commit, three files, +68/−2. Its sole parent is the reported base SHA; it is not based on another open PR branch. [1] [2] [3]

## OBSERVED

The complete original diff modifies only `reasoning-gate/AUDIT_NOTES.md`, `reasoning-gate/README.md`, and `reasoning-gate/tests/test_gate.py`. The test records generator quantities 2 and 4, supplies claim text saying removal has no effect, and asserts `status == "supported"` and no findings. `gate.py::claim()` checks support existence and support/scope layers, not the prose’s direction against values. `gate.py` and `guards.json` are byte-identical between original head and current main: blob SHAs `3d18157f29dddb1f4006c3d149e98659df09769d` and `35ca0f9070a659d3b5b903f52edf6d7984d695e1`. [4] [5] [6]

The cited Mandala-Computing companion #34 is currently open with head `791a5bd906aa11706d2f0161d84865bdfb7c1106`. Its `experiments/holo_tool_audit.py` imports the Simulators gate and contains the corrected dominant/secondary-cause wording. Its delivered diagnosis JSON’s n=28 counts are base 2, no_M4 4, whole_anneal 6 and plain 9, matching the new note. This confirms the current filed case and numbers, not the historical first wording or the experimental results themselves by independent execution. No Mandala tracked files were cloned, edited or executed. [7] [8] [9]

The scoped comparison covers current main’s reasoning-gate history and actual file lists/patches of newer Simulators PRs and all open Simulators PRs at the retrieval snapshot. The only newer reasoning-gate overlap found is merged #252: `reasoning-gate/README.md` gains a Finds-by alias section in commit `3f7d3f56836fb3cf03c86c1f382492d8ac6fe171`, carried into main by merge `b1247e2b7883ee05e165f051647925bfc9a070c2`. The note and test remain absent on current main. A direct main-to-old-head comparison displays the alias block as missing on the old head; that is branch divergence, **not a deletion in #246’s original diff**. [10] [11]

Repository root `CLAUDE.md`, `AGENTS.md`, reporting/reading and exit contracts, required spine documents, and the reasoning-gate entry/docs/code were read for this finite PR scope. There are no CLAUDE/AGENTS/CONTRIBUTING rules under reasoning-gate or its tests. The repository’s separate fragility-cascade CONTRIBUTING document was also read; it does not govern these paths. Root CLAUDE’s historical delivered/verbatim description of README is relevant to any future writer; this reader grants no permission to edit protected material. [12] [13]

## DERIVED

There is no observed unmerged runtime prerequisite: this change pins the existing gate behavior and changes neither its signature nor registry. The external source companion is evidence of where the limit was found, not code required by the added local test. #252 is an overlap to retain, not a superseder. These conclusions follow from the original three-file diff, identical implementation blobs, companion imports and actual newer patch—not titles alone.

## PROPOSED

VOID — no repair, contract choice, branch, commit or PR change is proposed by this reader. The original PR itself proposes a future per-quantity direction field (`supports`/`against`/`bound`), explicitly not built. [5]

## OPEN

**NEEDS_USER remains NEEDS_USER.** The owner has not decided whether to land the current limitation record or require different checking semantics. The original body’s assertion of three pre-existing root-suite failures was not rerun here. Historical first wording in the external case was not independently recovered. No exhaustive ecosystem-wide supersession claim is made.

Repository preflight was run read-only on a local original-head worktree using the repository’s current tool, after a manual fetch (`--no-fetch --base main --branch claude/gate-content-blindness`). It returned **HOLD**, exit 1:

```text
G1 behind origin/main by 374 commit(s): resync and re-read your scope
G1 paths changed on both sides: reasoning-gate/README.md
G5 commit 411b22e missing trailer(s): Agent, Model, Session, Based-on, Scope, Not-checked
```

It also notes the historical two-component branch name. Its `origin/pr246` overlap note is an inspection-ref artifact pointing to the same original PR, not an additional competing owner branch. These are observations, not instructions to rewrite the original PR.

## FALSIFIER

The no-superseder conclusion would change if a current-main or relevant newer PR patch actually contains §12 and the pinning test, or implements a replacement contract that resolves this limitation. The claim about current behavior would change if the contradictory fixture produces a finding or non-supported status under the reviewed implementation.

## Checks and limits

**As documented plus scoped as-run**, not a whole-repository audit and not as-falsified. Tests ran only in untracked local exports so generated files could not affect tracked worktrees:

| Check | Original head | Current main |
|---|---|---|
| `python3 -m unittest discover tests`, inside reasoning-gate | 70 tests, OK, exit 0 | 69 tests, OK, exit 0 |
| `python3 tools/run_manifest.py`, local export; AST enumeration only | 1,270 files; `VERDICT: FAIL checks=1270 failed=5`, exit 1 | 1,514 files; `VERDICT: FAIL checks=1514 failed=5`, exit 1 |

The five manifest violations are the same on both refs and match the recorded redirect baseline in KNOWN_RED §8.3/§19.8. They are not new #246 findings. Current main also reports 12 UNPARSEABLE packet files; these are not runtime pass/fail verdicts and were not investigated beyond this manifest observation. Full verbatim outputs remain in `evidence/`. Root calibration, root unittest suite, gate-check, census, external experiments and claim-table falsifiers were not run. The original-head GitHub check-runs retrieved are successful, but they are historical head checks, not current-main integration approval.

Final fetch left main unchanged and the scoped resync diff empty. The distinct clone and original-head worktree have clean tracked status. No GitHub mutation, commit, branch push, comment, repair, merge, central-register edit or tracked-file edit occurred.

## Provenance

```text
Agent: Manus
Model: unknown
Session: https://manus.im/app/7CHpscabHrc1asY69WMNwg
Based-on: 36337153b4795eaf9600a94a30b9ab005609ab1f
Scope: local REPORT.md, RESULT.json and evidence only; read: Simulators #246, scoped docs/code, relevant newer PR patches, cited Mandala #34/source
Not-checked: whole-repository execution/audit; external experiment reproduction; historical external first wording; ecosystem-wide supersession
```

## References

[1]: https://github.com/JinnZ2/Simulators/pull/246 "Original PR state and body"
[2]: https://github.com/JinnZ2/Simulators/commit/411b22e951fa9d3259f1edb9b7cc903d503e5bff "Original frozen head commit"
[3]: https://github.com/JinnZ2/Simulators/commit/36337153b4795eaf9600a94a30b9ab005609ab1f "Actual current main tip"
[4]: https://github.com/JinnZ2/Simulators/pull/246/files "Complete original three-file change"
[5]: https://github.com/JinnZ2/Simulators/blob/411b22e951fa9d3259f1edb9b7cc903d503e5bff/reasoning-gate/AUDIT_NOTES.md#L445-L487 "Frozen proposed limit note"
[6]: https://github.com/JinnZ2/Simulators/blob/411b22e951fa9d3259f1edb9b7cc903d503e5bff/reasoning-gate/gate.py#L359-L428 "Frozen claim implementation"
[7]: https://github.com/JinnZ2/Mandala-Computing/pull/34 "Cited source companion, not a work unit"
[8]: https://github.com/JinnZ2/Mandala-Computing/blob/791a5bd906aa11706d2f0161d84865bdfb7c1106/experiments/holo_tool_audit.py#L115-L165 "Frozen external caller and corrected claim"
[9]: https://github.com/JinnZ2/Mandala-Computing/blob/791a5bd906aa11706d2f0161d84865bdfb7c1106/experiments/edge4_holo_diagnosis_results.json "Frozen delivered diagnosis values"
[10]: https://github.com/JinnZ2/Simulators/pull/252 "Newer merged README-only scoped overlap"
[11]: https://github.com/JinnZ2/Simulators/commit/3f7d3f56836fb3cf03c86c1f382492d8ac6fe171 "Newer alias addition, not supersession"
[12]: https://github.com/JinnZ2/Simulators/blob/36337153b4795eaf9600a94a30b9ab005609ab1f/CLAUDE.md "Frozen repository rules and scoped index"
[13]: https://github.com/JinnZ2/Simulators/blob/36337153b4795eaf9600a94a30b9ab005609ab1f/AGENTS.md "Frozen execution and reporting rules"
