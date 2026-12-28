| Original PR | What it changes | What it depends on | Paired PR | Concrete owner question | Newer superseding work |
|---|---|---|---|---|---|
| JinnZ2/Simulators [#336][1] — **NEEDS_USER** | Adds three audit files: the GPT register as received, an append-only R01–R04 reproduction with later corrections, and a read-only reproduction script. No existing file changes. | Existing M01 input, criteria/schema and later validator/arms already in main; existing frame-location harness/cases/checker. No stacked merge prerequisite. Geometric-manifold- #38 files a downstream catch-matrix summary; #338 is a separate, now-merged repair, not a prerequisite. | None. #338 and Geometric-manifold- #38 are companions, not mirrors. | Should the three-file historical audit record be authorized for eventual filing/merge, or remain held under its explicit “no merge ordered” restriction? Unresolved definitions and verification limits must remain open; this reader does not authorize either outcome. | **No confirmed superseder of #336 within current main and newer Simulators PRs #337–#349.** #338, head `918bbcca11aaab98a23b161958d247126181b66c`, merged as `36337153b4795eaf9600a94a30b9ab005609ab1f`, fixes only the separately identified known-answer docstring miscount, not the audit record. |

## Current original state and frozen identifiers

GitHub was reread at 2026-12-02T17:24:02Z through the authenticated preconfigured `gh` CLI. #336 is OPEN, non-draft, MERGEABLE/CLEAN in GitHub's reported merge fields, with no comments or reviews and no merge authorization found. Its body still explicitly says not to merge under the original order. NEEDS_USER is retained; clean mergeability and reader completion are not readiness or approval. The four listed test checks are SUCCESS from 2026-11-24, not freshly run CI for current main. [1]

| Identifier | SHA / reference |
|---|---|
| Original head, `claude/gpt-register-reproduction` | `2951b9a9149b9a818e422df4f8ceb981c421b247` [2] |
| Base SHA reported by current PR GraphQL and REST reads, `main` | `9a118dfb46564275155da0711d19b3e057af4715` [3] |
| Merge base of original head and current main | `9a118dfb46564275155da0711d19b3e057af4715` |
| Current default-branch tip, separately verified | `36337153b4795eaf9600a94a30b9ab005609ab1f` [4] |
| External companion Geometric-manifold- #38 head | `3caa44903d602e264d945e6647a1f97e42185d46` [8] |

The PR-reported base and current default-branch tip differ. Both are retained rather than silently substituting one for the other. The original head contains six audit-only commits above its merge base; this is not a stacked branch dependent on another unmerged Simulators PR. Local fetch and final GitHub reads showed no movement of #336's head/base or current main during this review.

## Observed scope and preserved differences

The full current diff adds `REGISTER_AS_RECEIVED.md` with 212 lines, `REPRODUCTION.md` with 695 lines, and `reproduce.py` with 96 lines: 1,003 added lines, no deletions. The PR body's “two new files” description and initial missing-register statement describe the first filing, not the present three-file head. Later dated additions and correction sections are retained and take precedence over earlier statuses. [5] [6] [7]

The original register is now filed. `REGISTER_AS_RECEIVED.md` hashes to `33092afccd1f1081f087edd2cfdf3537375419cb8c82e6612c887a85802eea39`; its received-text hash is separately declared. It says correspondence between the owner's paste and the originating GPT output is NOT RECORDED. This review cannot establish that correspondence. The record is not promoted to independent verification. [5]

F04, F05 and F07 were subsequently corrected from reproduction labels to STATEMENT PRESENT with the underlying claims NOT CHECKED. R05 remains partial; F10 was run under a proposed rule over four named freeze files, not as a complete repository inventory. The stale `test_score.py` pin and kernel tag-object versus commit-ID distinction are recorded without altering protected files. The optional risk-D exit-code documentation change was proposed, not implemented here. [6]

The Geometric-manifold- #38 catch matrix now contains downstream sections citing #336. Its final corrected six-item partition is reproduced 2, statement-present 1, inherited-from-artifact 1, differs 1, not-checkable 1. Its earlier reproduced-3 row is preserved and explicitly corrected; it must not be copied as the current answer. This is a downstream citation/summary relationship, not a mirrored patch or merge prerequisite for #336. #336's earlier statement that the matrix row was not filed in Simulators is compatible with the row later being filed in another repository. [8] [9]

#338 carries exactly the one-line docstring change anticipated by #336's final correction section. It is now merged. The historical miscount observation in #336 still describes the original base; its separate proposed repair is no longer outstanding. #338 does not add or replace any of #336's three files. The newer #342 draft repairs broader test/import/manifest issues and changes no #336 audit files. Current-main changes since `9a118df` likewise contain no changes to #336's audit directory, M01 study files, or frame-location files. No file overlap or actual replacement was found in the file inventories of the newer PRs #337–#349; titles alone were not used as evidence. [4] [10] [11]

## Dependency evidence and local checks

| Dependency | Frozen source SHA |
|---|---|
| M01 criteria/schema | `67b8e9d2162faeb494fd9ec77474ada1fd78bd6f` [12] |
| M01 extension / M02 design | `66d4f284662f2969b18fb1fde61497b35264dd7c` [13] |
| M01 input coding | `3d3ac5fc22bfb29d0e5b89686abf1f751487ec8d` [14] |
| Validator introduction | `961146efc1c8fc81e59a9d02218c1e229cb33057` [15] |
| Analysis arms introduction | `158aa1269fb7f4cf16ee7fc0bafb6e5892d787f5` [16] |
| Frame-location original apparatus | `a70eb4004c4db8ffb3285ee0072a24df3fafebfb` [17] |
| Frame-location later case correction | `43e10688c0901bd562de577a6b00c69f292658e0` [18] |

The validator does not exist at the criteria/extension pin commits. #336 accurately distinguishes those pins from the later instrument commits. The local rerun used the original PR head and Python 3.12.3, not the filing session's Python 3.13.18. [6] [7]

| Check actually performed | Observed result |
|---|---|
| `python3 -B audit/gpt_register_2026-11-23/reproduce.py` at original head | Exit 0. R01: 111 records, 3 readers, 0 structural errors; analysis rejections 33 / 47 / 52 over 87 listed records. Per-reader/per-field output retained in `reproduce.original.out`. |
| Validator subprocesses and arms comparison within that run | rule_off exit 0; rule_on exit 1 with 0 structural errors and 33 analysis-arm rejections; `arms.py --check` exit 0, identical. |
| T02 within that run | DOCUMENTED/NO_INSTANCE; all TAG readings and INDEPENDENCE remain UNRESOLVED while key A1 lists `value`. No definition was chosen. |
| Frame-location within that run | Harness/cases first appear in the same commit, so within-commit creation order remains NOT CHECKABLE. 40 cases, 21 fault targets; literal normalized prompt/target leak counts 0. arm4 concatenation holds. Validator PASS; selftest 41 checks, 0 failed. |
| `python3 -B tools/known_answer.py` at original head | Exit 0; 89 metrics registered/exercised, 0 cases disagreeing, 0 NOT_RUN. The two pinned failing cases are calibration results, not new failures. |
| Current-main manifest, without `--write` | Exit 1; `VERDICT: FAIL checks=1514 failed=5`. Enumeration only; no entry points executed. Full output preserved in `manifest.main.out`; not treated as a repository audit or repaired. |
| Current repository preflight against original head and fetched main | **HOLD**, exit 1: G1 behind origin/main by 16 commits; G5 all six historical commits lack Agent, Model, Session, Based-on, Scope, Not-checked trailers. Branch-name warning also present. |
| Preservation | Clone `git status --porcelain` empty. No tracked file modifications, commits, local work branches, GitHub comments/edits, pushes, merges, or central-register edits. |

`reproduce.py` executes the core R01–R04 calculations; it does not rerun every later appended F10, kernel, provenance, or v1/v2 score check. Its printed results, not exit 0 alone, support the limited rerun claims. Design independence, reader independence, paraphrase leakage, complete inventory, and whether past filed scores were originally generated by the presently pinned bytes were not newly verified.

Repository-wide guidance was read in `AGENTS.md`, the governing and relevant index portions of the 15,357-line `CLAUDE.md`, `AUDIT_CONTRACT.md`, `EXIT_CONTRACT.md`, `MODE_SEQUENCE.md`, and pertinent folder README/request-header/open-row/freeze documents. The unrelated fragility-cascade contribution file was also read. No scoped CLAUDE/AGENTS/CONTRIBUTING file exists under the three added audit paths. Unrelated CLAUDE folder-index entries and whole-repository execution were not audited. `tools/agent_preflight.py` from current main was read and used unchanged from an evidence copy outside the clone, since the old PR head predates its adoption.

## Reasoning and provenance

**OBSERVED:** Current PR body/full diff/state, six original commits, relevant rules and dependencies, newer PR file inventories, downstream catch matrix, current-main paths, and the bounded local executions above.

**DERIVED:** #336 is an audit-record addition, not a repair, mirrored pair, or stacked PR. #338 resolves only its separate docstring follow-up. Neither the local deterministic reproduction nor prior green CI settles the open facts or grants merge approval.

**PROPOSED:** VOID. No repair or owner decision was made.

**OPEN:** Owner authorization for eventual filing/merge; T02 definition; within-commit freeze chronology; complete inventory; unverified independence and reader-risk claims. The original GPT-output-to-paste correspondence remains unavailable.

**FALSIFIER:** A newer commit/PR actually carrying an equivalent replacement of the three-file audit record would refute the scoped no-superseder finding. A changed original head/base would require rereading the changed scope. Divergent reproduced totals or controls would refute the local reproduction finding.

Agent: Manus. Model: unknown. Session: https://manus.im/app/7CHpscabHrc1asY69WMNwg. Reader only. Based-on: original head `2951b9a9149b9a818e422df4f8ceb981c421b247`; current main `36337153b4795eaf9600a94a30b9ab005609ab1f`. No writer commit was created. The existing source's declared model/co-author text is source evidence, not this reader's identity.

## References

[1]: https://github.com/JinnZ2/Simulators/pull/336 "Original PR current state and body"
[2]: https://github.com/JinnZ2/Simulators/commit/2951b9a9149b9a818e422df4f8ceb981c421b247 "Frozen original PR head"
[3]: https://github.com/JinnZ2/Simulators/commit/9a118dfb46564275155da0711d19b3e057af4715 "Original PR reported base and merge base"
[4]: https://github.com/JinnZ2/Simulators/commit/36337153b4795eaf9600a94a30b9ab005609ab1f "Current main and merged docstring fix"
[5]: https://github.com/JinnZ2/Simulators/blob/2951b9a9149b9a818e422df4f8ceb981c421b247/audit/gpt_register_2026-11-23/REGISTER_AS_RECEIVED.md "Register filed as received at original head"
[6]: https://github.com/JinnZ2/Simulators/blob/2951b9a9149b9a818e422df4f8ceb981c421b247/audit/gpt_register_2026-11-23/REPRODUCTION.md "Reproduction and dated corrections at original head"
[7]: https://github.com/JinnZ2/Simulators/blob/2951b9a9149b9a818e422df4f8ceb981c421b247/audit/gpt_register_2026-11-23/reproduce.py "Read-only core reproduction script"
[8]: https://github.com/JinnZ2/Geometric-manifold-/pull/38 "Downstream catch-matrix companion PR"
[9]: https://github.com/JinnZ2/Geometric-manifold-/blob/3caa44903d602e264d945e6647a1f97e42185d46/docs/research/deviations/DEVIATIONS_2026-11-21.md "Current frozen downstream catch matrix and corrected totals"
[10]: https://github.com/JinnZ2/Simulators/pull/338 "Separate known-answer docstring repair now merged"
[11]: https://github.com/JinnZ2/Simulators/pull/342 "Newer test-repair draft without audit-record replacement"
[12]: https://github.com/JinnZ2/Simulators/commit/67b8e9d2162faeb494fd9ec77474ada1fd78bd6f "M01 criteria and schema introduction"
[13]: https://github.com/JinnZ2/Simulators/commit/66d4f284662f2969b18fb1fde61497b35264dd7c "M01 extension and M02 design introduction"
[14]: https://github.com/JinnZ2/Simulators/commit/3d3ac5fc22bfb29d0e5b89686abf1f751487ec8d "M01 recorded input coding"
[15]: https://github.com/JinnZ2/Simulators/commit/961146efc1c8fc81e59a9d02218c1e229cb33057 "Validator introduction after schema pins"
[16]: https://github.com/JinnZ2/Simulators/commit/158aa1269fb7f4cf16ee7fc0bafb6e5892d787f5 "Analysis arms introduction"
[17]: https://github.com/JinnZ2/Simulators/commit/a70eb4004c4db8ffb3285ee0072a24df3fafebfb "Harness and cases first committed together"
[18]: https://github.com/JinnZ2/Simulators/commit/43e10688c0901bd562de577a6b00c69f292658e0 "Later frame-location case correction"
