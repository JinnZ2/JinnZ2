# WO-R1 / r1-10 — Simulators #339

| Original PR | What it changes | What it depends on | Paired PR | Concrete owner question | Newer superseding work |
|---|---|---|---|---|---|
| [JinnZ2/Simulators #339][1] — **NEEDS_USER** | TK-G1: stdlib finder port, synthetic finder/sorter gates, predeclared null/power rules and corrected-share reports; adds two reciprocal tool cards and extends card status/pair/scope handling. Seven new commits over #334; the main diff also carries the holdout/tool stack. | Explicitly after #334 at `c0a7d77c04eff06a00658a79eec4e8e19febddf5`, including #333 and Phases A–C (#330–332). #331 remains NOT_FOR_MERGE. The latest #332 correction is absent. Runtime uses existing `numpy_stream`; the comparison command additionally needs NumPy and the inherited Phase B/original finder. | None. The two cards pair inside this PR; this is not a mirrored PR pair. | Keep the explicit numbers-only NOT_FOR_MERGE hold, or authorize filing/use after #334 at the declared synthetic-only scopes? If broader or real-data gating is required, which measurement would release the hold? Any route must separately preserve #332's correction and resolve the inherited #331 prohibition. | **Scoped no confirmed superseder** on current main `36337153b4795eaf9600a94a30b9ab005609ab1f` or the newer PRs checked. #332's `7bec3751b3cd39177b730400e8fa4461c80514a7` corrects inherited provenance only; it does not replace TK-G1. |

## Frozen current state

Reviewed and resynced at **2026-12-02T17:23:57Z** through authenticated `gh`, without browser access. #339 is OPEN, non-draft, MERGEABLE/CLEAN; its body explicitly says “Open, NOT to be merged” and “Merge order: after #334.” No comments or reviews were present. Head, body and state did not change during this review. Reader completion is **not readiness, approval or an owner decision**. [1]

- Original head: `5e55a057a9c2a9137b6141904003c0eead83144d`. [2]
- Current base branch `main`: `36337153b4795eaf9600a94a30b9ab005609ab1f`. [3]
- PR GraphQL `baseRefOid` and REST `base.sha`: `9a118dfb46564275155da0711d19b3e057af4715`. This also equals the local merge base; it is **not** the independently read current main tip. `RESULT.json.base_sha` records the current base branch tip, and both values are preserved here and in `evidence/review-facts.json`.

The full GitHub diff is retained at `evidence/pr339.full.diff`, SHA-256 `af3d8e581f19e71209c40ace2f39f7e060be16851807e7b8d647865b4c8e8f37`. It covers 32 paths. The seven gate-specific commits change 18 paths; inherited data rows and prediction objects were structurally inspected, not independently scientifically validated.

## Dependencies and differences preserved

Actual ancestry confirms the current heads of #330 (`c214387351987aaf3992a9bb0482e4e49a33d87b`), #331 (`73055c1e090602756724e09e5ee7096bb50968d2`), #333 (`066f4dcbc9e3527eed5ef2a7681384e3e9056aa7`) and #334 (`c0a7d77c04eff06a00658a79eec4e8e19febddf5`) are contained in #339. Contrary to #334's still-current body saying it does not touch #333, its actual history includes the finder merge `3c56ffc16bf56c7afcd619d40ecf17d3377dccf8`. The diff therefore carries both tools. [4]

#339 contains Phase C `7a10271784e66655a18e33015c32b3f76c372ef6`, not current #332 head `7bec3751b3cd39177b730400e8fa4461c80514a7`. The latter adds 21 lines to `HOLDOUT_C.md`: an owner-ordered correction to the claim that all indented text came from script output, with the same-family recheck distinguished from independent-family evidence. No Phase C code changes. The exact difference is saved in `evidence/phase-c.current-vs-inherited.diff`; it must not be lost merely because #334 is already an ancestor. [5]

#335 (`124bff1ec7007b363daea0dd0007fe25ac709b58`) is a separate sibling off #334, not an ancestor or prerequisite of #339. Its current six-file diff addresses climate coverage, next-holdout design and fetch attempts; it does not replace the gates. Its body also says not to merge. No extra answer row was created for these dependency reads.

The declaration limits observations to finder **40 studies × 15 rows, six levels**, and sorter **20 × 10, row SD 0.3**. The finder floor reported in the pinned sample is planted share 0.07, with 20/20 replicates above the declared null maximum. Sorter splits are bookkeeping; a combined finding requires both a finder flag and a sorter outcome test. These are documented/sample observations, not a fresh gate reproduction in this reader run. Real-data performance remains unmeasured. [6] [7]

Current main has no changes to the gate/card paths since the merge base. Newer #340–349 work was checked by actual changed paths; open #342/#343 do not replace TK-G1. #344 adds seven PROPOSED finder gaps, including a root/common-denominator idea, but its actual three-file diff does not implement or replace these tools. Similar terminology is not supersession. [9]

## Checks and open facts

The nonwriting manifest inventory ran. `tools/check_cards.py --selftest` returned **45 checks, 0 failed**; `--json` reported **29 rows: 11 OK, 16 NOT_CHECKED, 2 PENDING**. The two new cards are PENDING with matching branch files, not merged pins. Unavailable sibling repositories account for NOT_CHECKED rows; no other item's checkout was used.

The repository's adopted preflight was extracted from current main and run read-only against this distinct clone. It returned **HOLD**: G1 behind current main by **16 commits**, and G5 missing the six required provenance trailers on the unmerged commits. It also names stack/path overlaps and the old branch naming convention. These are recorded findings, not permission to rewrite historical commits. [8]

Root `CLAUDE.md` instructions and scoped catalog entries, `AGENTS.md`, forest-ledger `CLAUDE.md`/README, `AUDIT_CONTRACT.md`, `EXIT_CONTRACT.md`, tool documentation, full diff inventory and relevant scoped code/documents were inspected. No root CONTRIBUTING file or deeper rules in the changed scope were found. Applicable scoped rules/documents were unchanged between PR head and current main; final resync found no newly changed scoped files. Whole-repository tests, census, claim falsifiers, original synthetic gates, ledger-failure reproduction and external Zenodo retrieval were **not run**. Historical green CI is not a current-main gate or scientific validation.

## Provenance and reasoning

**Agent:** Manus. **Model:** unknown. **Session:** https://manus.im/app/7CHpscabHrc1asY69WMNwg. **Based-on:** current main `36337153b4795eaf9600a94a30b9ab005609ab1f`. **Scope:** read-only #339 and necessary dependencies; local report/JSON/evidence only. **Not-checked:** the unrun checks named above. No commit, branch, comment, PR action, tracked-file edit, merge or central-register edit was made. The clone's tracked status is clean.

**OBSERVED:** Current PR/body/diff, frozen heads, actual ancestry, scoped declarations, card checks and preflight output. **DERIVED:** #339 is dependent on #334 and inherits a held chain; the latest Phase C provenance correction is missing; internal card pairing is not PR mirroring. **PROPOSED:** VOID. **OPEN:** Owner disposition and required scope of tool-use evidence; handling of the held inherited chain and missing correction. **FALSIFIER:** A current owner decision releasing the hold, or newer actual code/declarations implementing and replacing TK-G1, would change this row; neither was observed.

## References

[1]: https://github.com/JinnZ2/Simulators/pull/339 "Current original PR and explicit hold"
[2]: https://github.com/JinnZ2/Simulators/tree/5e55a057a9c2a9137b6141904003c0eead83144d "Frozen original PR head"
[3]: https://github.com/JinnZ2/Simulators/commit/36337153b4795eaf9600a94a30b9ab005609ab1f "Current main head at final resync"
[4]: https://github.com/JinnZ2/Simulators/pull/334 "Sorter prerequisite and actual inherited finder files"
[5]: https://github.com/JinnZ2/Simulators/blob/7bec3751b3cd39177b730400e8fa4461c80514a7/forest-model-ledger/holdout/HOLDOUT_C.md "Current Phase C append-only provenance correction"
[6]: https://github.com/JinnZ2/Simulators/blob/5e55a057a9c2a9137b6141904003c0eead83144d/forest-model-ledger/ledger/toolkit/gate/DECLARED.json "Declared synthetic-only finder and sorter rules"
[7]: https://github.com/JinnZ2/Simulators/blob/5e55a057a9c2a9137b6141904003c0eead83144d/tools/TOOL_CARDS.json "Reciprocal cards with pending locations and synthetic scope"
[8]: https://github.com/JinnZ2/Simulators/blob/36337153b4795eaf9600a94a30b9ab005609ab1f/tools/agent_preflight.py "Adopted current-main read-only preflight"
[9]: https://github.com/JinnZ2/Simulators/pull/344/files "Newer finder gaps are not a replacement implementation"
