# WO-R1 / r1-02 — Geometric-manifold- #38

**NEEDS_USER remains NEEDS_USER.** PR #38 is OPEN, non-draft, and explicitly says it is not to be merged under its existing order. Reader completion is not readiness, approval, or an owner decision. Final read-only resync: **2026-12-02 17:23:56 UTC**; the original PR, companion heads and main did not move during this review. [1]

| Original PR | What it changes | What it depends on | Paired PR | Concrete owner question | Newer superseding work |
|---|---|---|---|---|---|
| Geometric-manifold- #38 | Adds two research docs: reviewer catch matrix and PROPOSED planted-defect design, including §12/§13 amendments and the appended GPT-row correction: 2 reproduced, 1 statement-present. Five commits, 446 added lines, no code. | No technical stack. Cited evidence is on #39 and #40; the GPT row cites Simulators #336. Filing does not authorize a build/run; rate slots remain VOID. | None. #39/#40 are source companions, not mirrors. | File the current five-commit docs packet or keep it held, and should the #39/#40 sources be filed in a coordinated order? A build/run needs a separate owner order. | Scoped no confirmed superseder at main `82b5e1ee2012eab3c56b2438f292343e52c38d09` or newer repo PRs through #68. Simulators #338 fixes a cited docstring only; it does not replace #38. |

## Frozen state and actual content

The current original head is **`3caa44903d602e264d945e6647a1f97e42185d46`**, branch `claude/deviations-planted-defect-spec`. GitHub's current PR response reports base branch `main` at **`a440c1205a9b59a9ddc1cb7fa8fff06da1eb777b`**. The independently queried current default-branch tip is **`82b5e1ee2012eab3c56b2438f292343e52c38d09`**. These are different facts; the PR base value is not represented here as today's main tip. The merge base is `a440c1205a9b59a9ddc1cb7fa8fff06da1eb777b`, with five original-branch commits and twelve main-only commits. [1] [2]

The PR body still describes two commits and a spec ending at §12. The actual full diff and commit API show five commits: the initial filing `5105935bc227048906de0997a9c19a2f5bfe3527`; §12 `6535c62ed65fb89692a9ad5a78426cc575ce550e`; §13 `4d9c971b8ba10b321ffd8a3dcbde4975619befcb`; GPT comparison addition `5c60a50a5aedb594e0dcf44b947cca03560bbc78`; and GPT count correction at the current head. Nothing was removed in any of these commits. The two added paths are `docs/research/deviations/DEVIATIONS_2026-11-21.md` and `docs/research/deviations/PLANTED_DEFECT_SPEC.md`. [1] [3] [4]

The matrix is an analysis record, not a catch-rate measurement. Its later sections preserve the initial GPT row and correct its classification to reproduced 2, statement-present 1, inherited-from-artifact 1, differs 1, and not checkable 1, totaling six. The cited Simulators #336 record actually distinguishes confirmed 3's statement presence from execution reproduction and reclassifies confirmed 1 as inherited from a docstring. I read those source sections; I did not rerun their experiments. [3] [8]

The spec proposes seeded, verified and sealed known answers, stance/arm comparisons, incidental-finding adjudication, trigger verification, and declared-versus-verified family fields. §13 adds multiplicity, effort records, adjudicator disagreement handling and scorer-only trigger fields. It remains PROPOSED, with result slots VOID and a separate build order required. One wording difference is preserved: the cited Kimi §12 review asks for at least one runner per family per condition; §13 specifies at least two runners from at least two families per label condition. That is a strengthened formulation, not a word-for-word adoption despite §13's introductory wording. [4] [7]

Local object checks confirmed that both original filed documents remain exact prefixes of their current versions. The first 9,455 bytes of DEVIATIONS hash to `01e805a7e757f5adc0edc0a63cba5c26eb18997596d930622be6dd515eb87f98`; the first 7,040 bytes of the spec hash to `c7821038fb3b3e2342be9534e07040a94e854352a3117fa9c5911b52632f8ef9`. This verifies preservation against the first Git commit, **not independently against the unavailable owner's original zip**. Full current-file hashes are recorded in `evidence/content-validation.json`.

## Dependencies, differences and order

PR #39 is OPEN at **`def7d48973d61cc5002651f2be62b055ea78aee5`**, base **`a440c1205a9b59a9ddc1cb7fa8fff06da1eb777b`**. It supplies the Kimi tool-selection lineage, `REVIEW_2026-11-21_kimi.md`, exposure/record files and a chat-Claude selftest record. Its Kimi lineage is intentionally beside the DeepSeek lineage, not replacing it. The review preserves differences: Kimi has the judge-label path; Claude's `_v2` has limit-transparency fields; neither is a blanket successor to the other. Those are evidence behind the matrix, not a mirrored #38 change. [5]

PR #40 is OPEN at **`9362db87ea70b4fd61c73588d787a1396326ccb8`**, the same reported base. It supplies fetch records, the §12 cross-family review, both canonical and regenerated PC responses, and the check record cited by §13's regeneration-drift specimen. That check describes real content differences between canonical and regenerated responses, including a number reattached to another measurand and a claim attributed to another reviewer. Filing one response does not make the other identical or disposable. [6] [7] [9]

#38, #39 and #40 all target main; none has another's head as its base. Their changed filename sets do not intersect. Shared directories alone do not establish a stack or force a same-file merge order. The source companions are still unmerged, and their cited paths remain absent from current main. The owner must decide filing/publication coordination; this reader neither supplies nor infers that decision. PR #37's three changed paths likewise do not overlap #38 and it is not an implementation prerequisite for these docs. [1] [5] [6] [10]

**OPEN — register attribution:** I inspected #23 because the register flags #39/#40 as sources that #23 links to. #23 is already merged; its current body, its single issue comment, and a source-name search of its relevant main research material did not confirm literal links to these later source filings. The directly demonstrable dependencies are #38's citations to #39/#40. The register's more specific #23-link assertion remains unconfirmed, not silently rewritten as fact. [11]

## Newer work and preflight

Current main does not contain either #38 document or the source directories from #39/#40. The main-since-base comparison and newer PR inventory show no scoped replacement. I checked the newer planted-driver sketch from #42 rather than relying on its name: it measures the hypothesis engine's detection of a synthetic exogenous driver, not human/AI reviewer catches by defect class and stance. The #66 hidden-constraint result also measures geometric residuals, not this reviewer instrument. Neither supplies #38's proposed rate matrix. [2] [12] [13]

Simulators #338 is actually MERGED at **`36337153b4795eaf9600a94a30b9ab005609ab1f`**, with original head **`918bbcca11aaab98a23b161958d247126181b66c`**. Its actual one-line diff changes the known-answer docstring from one pinned failing seed to both. This updates a source discussed in the historical GPT comparison; it does not replace the comparison record or the proposed instrument. [14]

There is no repo preflight tool. I ran the supplied fallback against a separate detached #38 worktree, without creating a branch. It returned **HOLD**: G1 behind main by twelve commits; G5 each of the five historical commits lacks Agent, Model, Session, Based-on, Scope and Not-checked trailers. It also notes that the original two-component branch name is outside the new naming convention. These are recorded findings, not permission to repair the original branch. No scoped document or rule changed on main during the final resync.

The original head has zero check runs and zero commit statuses; the combined-status response is `pending` with an empty status list, not evidence of a running or passing job. Main has a scheduled/manual hypothesis-engine workflow, including an offline test job, but no pull-request trigger. No code tests, lint, smoke run, planted-defect build, model experiment or external dataset fetch was run by this reader. [15]

## Reader provenance and reasoning

Agent: Manus. Model: unknown. Session: https://manus.im/app/7CHpscabHrc1asY69WMNwg. Based-on: original head `3caa44903d602e264d945e6647a1f97e42185d46`, reported PR base `a440c1205a9b59a9ddc1cb7fa8fff06da1eb777b`, and current main `82b5e1ee2012eab3c56b2438f292343e52c38d09`.

Scope: one original PR, #38; read-only companion inspection as needed. Read inputs in the required order; then root `CLAUDE.md`, `READING_PROTOCOL.md`, `READ_ME_THIS_WAY.md`, scoped research README, parent harness spec, full #38 body/diff/commits, current discussions/state, cited companion material and scoped newer candidates. No `AGENTS.md`, `CONTRIBUTING*` or additional scoped agent rules were present in the main or #38 tree. Not-checked: original zip identity, live dataset claims, experimental reproducibility, full repository correctness or owner intent beyond the supplied order. No relayed source text is reproduced as this reader's own evidence.

OBSERVED: current APIs, frozen Git objects, cited source text, additive diff, preserved prefixes, empty PR check inventory and preflight HOLD. DERIVED: source-filing dependencies are not a mirrored pair or technical stack; the examined newer work does not replace this scope. PROPOSED: VOID — no code or content proposal made. OPEN: owner filing/build decisions, the register's exact #23-link assertion, and unrun rate slots. FALSIFIER: a confirmed newer file/run replacing the same reviewer instrument, a moved head/base, or a concrete source showing the flagged #23 links would require revising the affected finding.

Only local evidence, this report and RESULT.json were written. The clone and detached snapshot remain clean. No GitHub changes, commits, branches, comments, PR edits, merges, closing, readiness actions, tracked-file repairs or central-register edits occurred. The first directory setup attempt failed before source retrieval because its requested cwd did not yet exist; the successful retry used `/home/ubuntu`. No failed source artifacts were overwritten.

## References

[1]: https://github.com/JinnZ2/Geometric-manifold-/pull/38 "Original PR 38 current body and five-commit change"
[2]: https://github.com/JinnZ2/Geometric-manifold-/compare/a440c1205a9b59a9ddc1cb7fa8fff06da1eb777b...82b5e1ee2012eab3c56b2438f292343e52c38d09 "Frozen main changes since PR base"
[3]: https://github.com/JinnZ2/Geometric-manifold-/blob/3caa44903d602e264d945e6647a1f97e42185d46/docs/research/deviations/DEVIATIONS_2026-11-21.md "Current frozen catch matrix and corrections"
[4]: https://github.com/JinnZ2/Geometric-manifold-/blob/3caa44903d602e264d945e6647a1f97e42185d46/docs/research/deviations/PLANTED_DEFECT_SPEC.md "Current frozen proposed planted-defect design"
[5]: https://github.com/JinnZ2/Geometric-manifold-/pull/39 "Cited-source companion PR 39"
[6]: https://github.com/JinnZ2/Geometric-manifold-/pull/40 "Kimi delivery and canonical-source companion PR 40"
[7]: https://github.com/JinnZ2/Geometric-manifold-/blob/9362db87ea70b4fd61c73588d787a1396326ccb8/docs/research/deviations/REVIEW_2026-11-21_kimi_on_spec12.md "Frozen cross-family review of spec section 12"
[8]: https://github.com/JinnZ2/Simulators/blob/2951b9a9149b9a818e422df4f8ceb981c421b247/audit/gpt_register_2026-11-23/REPRODUCTION.md "Frozen cited GPT comparison source"
[9]: https://github.com/JinnZ2/Geometric-manifold-/blob/9362db87ea70b4fd61c73588d787a1396326ccb8/docs/research/review2-harness-run/CHECK_2026-11-21_chat-claude_on_kimi_delivery.md "Frozen canonical-versus-regenerated delivery check"
[10]: https://github.com/JinnZ2/Geometric-manifold-/pull/37 "Residual-audit implementation companion state"
[11]: https://github.com/JinnZ2/Geometric-manifold-/pull/23 "Merged PR 23 and current discussion"
[12]: https://github.com/JinnZ2/Geometric-manifold-/blob/82b5e1ee2012eab3c56b2438f292343e52c38d09/experiments/sketches/hvd_planted_trigger.py "Newer planted-driver sketch with a different measurand"
[13]: https://github.com/JinnZ2/Geometric-manifold-/blob/82b5e1ee2012eab3c56b2438f292343e52c38d09/experiments/results/EXP-HVD-04/results.md "Newer geometric hidden-constraint result"
[14]: https://github.com/JinnZ2/Simulators/commit/36337153b4795eaf9600a94a30b9ab005609ab1f "Confirmed merged PR 338 docstring count correction"
[15]: https://github.com/JinnZ2/Geometric-manifold-/blob/82b5e1ee2012eab3c56b2438f292343e52c38d09/.github/workflows/hypothesis-engine.yml "Current workflow triggers and offline engine test job"
