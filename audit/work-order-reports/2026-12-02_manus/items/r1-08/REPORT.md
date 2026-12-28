| Original PR / retained triage state | What it changes | What it depends on | Paired PR | Concrete owner decision | Newer superseding work |
|---|---|---|---|---|---|
| JinnZ2/Simulators [#330][1] — **NEEDS_USER**; currently OPEN, non-draft | Adds Phase A fetch/split/seal record, 3,707 anchor rows from 155 studies, and a salted commitment for 2,262 holdout rows from 47 studies; also marks DS_JIANG_PSF retrieved in `ledger/data_sources.yaml`. No model or scoring code. | Data-only Phase A has no demonstrated prior-PR merge prerequisite. It cites the historical #329 method by hash. It is upstream of #331–335; #331 is explicitly NOT_FOR_MERGE. #334 also contains #333; #333/#334 lack #332's later correction. | None; #331–335 are stacked companions, not mirrors. | Merge #330's four-file Phase A data/provenance record separately, or keep it held? Any downstream landing route remains the owner's decision and must preserve #331's NOT_FOR_MERGE restriction and the later Phase C correction. | **Scoped no confirmed superseder.** Current main lacks the Phase A files. #339 at `5e55a057a9c2a9137b6141904003c0eead83144d` contains all four changes byte-identically but explicitly follows #334 and is not for merge: continuation, not confirmed replacement. |

## Frozen current state

Final resync: **2026-12-02T17:25:38Z**. Original #330 head: `c214387351987aaf3992a9bb0482e4e49a33d87b`. Current named base branch `main`: `36337153b4795eaf9600a94a30b9ab005609ab1f`, read directly through `gh api .../git/ref/heads/main`. GitHub's PR REST/GraphQL base field still reports `9a118dfb46564275155da0711d19b3e057af4715`; git confirms that SHA is also the head/main merge base. These are distinct observations, not interchangeable base SHAs. The JSON row uses the **live named-base branch SHA**. [1] [2] [3]

GitHub reports open, non-draft, unmerged and mergeable/clean. Its four listed checks are successful runs from 2026-11-22, not checks of a resynced branch under the newly adopted preflight. No PR issue comments, review comments or submitted reviews were returned by the inspected endpoints. No owner merge decision was located there. Reader completion is not readiness or approval. [1] [14]

## Actual change, not the stale body

The full GitHub diff contains **four paths**, although the PR body still says three new files and says the source ledger was left unchanged. The three additions are `holdout/HOLDOUT_A.md`, `holdout/anchor_studies.csv` and `holdout/holdout_commitment.json`; the fourth is the existing `ledger/data_sources.yaml`. Follow-up commits `4bcca3af6f534bccb5135f30bd7656bbfccfd4b4`, `2c02eaa59c92835f10a8eb325f295c71c2983332`, `ef08af6915d8b441de658feae3c0b62da043e4e7` and final head `c214387351987aaf3992a9bb0482e4e49a33d87b` record the retrieval and preserve the earlier Phase A statement with a dated note. [4] [5] [6]

The complete CSV diff was reconstructed and matched the frozen head blob byte-for-byte: 1,007,858 bytes, SHA-256 `e2ea825c7bb1372dc2b9a2d1c46f1c2a14f78b466f0a7f382bacb0c129a29438`, 3,707 rows, 155 distinct Author values, 28 columns, latest Year 2018. The commitment declares 47 studies and 2,262 rows, with SHA-256 `ce54a50ecc4eba87d9df5ce99db93eddcbf3c1f3243765481d21cb2340c76713` over nonce plus holdout bytes. The source and holdout were not refetched for this reader task, so their matching bytes and metadata remain carried observations from the original records, not a new external validation. [5] [7]

The seal fixes bytes; it does not make a public source secret. Phase A says its splitting session read every row, no effect-size summary was made, and Phase B should use a different session or receive only the record and anchor CSV. Phase C records that predictions were made by another session and that scoring was performed by the Phase A session after sealing. The Phase C owner decisions already classify two non-holdout, out-of-read-set reads as procedural deviation rather than exposure, and leave crowding NOT RECORDED. This report does not reopen those recorded decisions or infer independent-family validation. [5] [9]

## Actual stacked relationships and ordering

All six PRs remain open and non-draft at final resync. The named base refs below were read independently of each PR's historical API base SHA. [1] [8] [9] [10] [11] [12]

| PR | Current named base and live SHA | Original head SHA | Observed relationship |
|---|---|---|---|
| #330 | `main` — `36337153b4795eaf9600a94a30b9ab005609ab1f` | `c214387351987aaf3992a9bb0482e4e49a33d87b` | Phase A; ancestor of every downstream head listed here. |
| #331 | `claude/forest-holdout-phase-a` — `c214387351987aaf3992a9bb0482e4e49a33d87b` | `73055c1e090602756724e09e5ee7096bb50968d2` | Adds predictions, Phase B code and seal. **NOT_FOR_MERGE**, stated in body as well as title. |
| #332 | `claude/forest-holdout-phase-b` — `73055c1e090602756724e09e5ee7096bb50968d2` | `7bec3751b3cd39177b730400e8fa4461c80514a7` | Reveal/scoring imports Phase B functions unchanged. Its current head adds a dated correction to the original Phase C record. |
| #333 | `claude/forest-holdout-phase-c` — `7bec3751b3cd39177b730400e8fa4461c80514a7` | `066f4dcbc9e3527eed5ef2a7681384e3e9056aa7` | Finder uses Phase B fit; ancestry stops at original Phase C `7a10271784e66655a18e33015c32b3f76c372ef6`, not current #332 head. |
| #334 | `claude/forest-holdout-phase-c` — `7bec3751b3cd39177b730400e8fa4461c80514a7` | `c0a7d77c04eff06a00658a79eec4e8e19febddf5` | Sorter plus #333, merged by `3c56ffc16bf56c7afcd619d40ecf17d3377dccf8`. Both #333 files remain byte-identical. Also lacks the later #332 correction. |
| #335 | `claude/denominator-sorter` — `c0a7d77c04eff06a00658a79eec4e8e19febddf5` | `124bff1ec7007b363daea0dd0007fe25ac709b58` | Descendant of #334; exploration and next-holdout design. Body also explicitly says **NOT to be merged**, beyond the register's STACKED classification. |

Thus #331 depends on #330, #332 depends on #331, and #333/#334 originally branch from Phase C; #334 now also contains #333, and #335 follows #334. This is an ancestry/dependency map, **not permission to merge the chain**. A straightforward merge-through route would cross #331's explicit prohibition. The owner must choose any later landing route; no branches were retargeted, resynced or repaired here.

The append-only correction at current #332 head narrows its original claim that every indented line was script-produced. Neither #333 nor #334 contains that commit; #335 and #339 likewise inherit their older Phase C record. The scoring code did not change in that correction. Preserve both the old record and the correction when any owner-authorized downstream work proceeds. [9]

The chain bodies also underdescribe later additions. #334 now contains four changed files and twelve report sections, rather than the two-file independent sorter described at its start. #335 now contains six files; its preserved STOPPED FungalRoot attempt is followed by a successful API-retrieval/join record and subsequent exploratory analyses. It is not accurate to describe current #335 as still entirely blocked on the original fetch attempt. Those are documentary observations only; this reader did not execute its network fetches or analyses. [11] [12]

## Historical dependency and scoped supersession check

Phase A's method citation is not to the latest #329 file. Its SHA-256 `40e5a753e4a9b142919bac9e987e430745200588d50b620f67c9ab355f85da45` matches the actual historical blob at commit `9de4402596fdcf7a46693040fee3b62b6fd32ecc`. Current #329 head `d56be76874b9f1bc22ee6778e33062738a8730e0` has SHA-256 `dbe1cd2e3912c1be917c80a3bf47d6c32d229662ad28d93fb15e9b61e4a8d8eb`. The historical citation is retrievable and must not silently be replaced by the newer version. #329 remains unmerged, but no code in data-only #330 requires its file to be present or merged first. [5] [13] [15]

Current main has no `forest-model-ledger/holdout/` files and no scoped forest-ledger changes since #330's merge base. All PRs numbered above #330 were screened by actual GitHub changed-path lists. #339 is the relevant overlap: #330 is an ancestor, and its four paths are byte-identical at #339's head. #339 explicitly says its branch starts from #334, its merge order is after #334, and it is not for merge. Those observations establish continuation, not supersession. No other inspected newer changed-path list supplies a replacement Phase A implementation. [3] [16]

Preflight also names draft #260 because its historical diff includes `data_sources.yaml`. Inspection at #260 head `07030205cb1d853995a83ccd01c4fba7c32218e9` finds that file byte-identical to current main, not a competing new retrieval record. The overlap notification is retained, but a shared path alone is not evidence of a competing change or superseder. [17]

## Checks and unresolved facts

The repository's current `tools/agent_preflight.py` was read and run against a detached, untouched snapshot of original #330 head, after fetching refs. It returned **HOLD**: G1 behind current main by 16 commits; G5 missing all six required routine trailers on each of the five original commits. It also noted legacy branch naming and overlapping branches/PRs. These are exact current-tool observations about an older PR, not permission to rewrite its original history. Full output is `evidence/pr-330-preflight.txt`. [18]

The read-only manifest ran on current main: `VERDICT: FAIL checks=1514 failed=5`; raw output is preserved, without treating this broad lister as a test of Phase A. The scoped ledger checker ran on both current main and original #330 head and returned **FAIL, 24 failures**, with **byte-identical full outputs**. The PR's assertion of the same failure set on both sides is confirmed at these SHAs. No model runs, re-seals, Phase C recomputation, whole-repository audit or CLAIM_TABLE falsifier execution was performed.

Rules read: register first, then AGENT_ROUTINE.md; root CLAUDE.md's governing spine, forest entry and conventions; root AGENTS.md, AUDIT_CONTRACT.md and EXIT_CONTRACT.md; scoped forest-model-ledger CLAUDE.md, WORK_ORDER.md and README.md; available preflight. No root CONTRIBUTING file or deeper holdout/toolkit CLAUDE.md, AGENTS.md or CONTRIBUTING rules were found. Relevant rule files are unchanged between the original head and current main.

**OBSERVED:** current state, source blobs, full diff, exact ancestry, live base refs, local CSV/checker/preflight results. **DERIVED:** downstream containment is not demonstrated supersession; the current Phase C append-only correction is absent from older descendant heads. **PROPOSED:** VOID—no repository change proposed by this reader. **OPEN:** owner landing decision; external source/seal revalidation and actual execution of downstream analyses were not performed. **FALSIFIER:** a changed live ref/state, a verified replacement commit on main, or contrary ancestry/blob comparison would change the corresponding row.

Agent: Manus. Model: unknown. Session: https://manus.im/app/7CHpscabHrc1asY69WMNwg. Scope: WO-R1 unit r1-08, Simulators #330 and required companion/dependency evidence only. Writes: local REPORT.md, RESULT.json and evidence outside tracked trees. No GitHub mutation, commit, branch creation, comment, PR edit, merge, close, readiness action or code repair. Both the independent clone and detached original-head worktree have clean tracked status. Originals and downloaded evidence are preserved.

## References

[1]: https://github.com/JinnZ2/Simulators/pull/330 "Original PR 330 current state and body"
[2]: https://api.github.com/repos/JinnZ2/Simulators/git/ref/heads/main "Live main reference read through authenticated gh"
[3]: https://github.com/JinnZ2/Simulators/commit/36337153b4795eaf9600a94a30b9ab005609ab1f "Frozen current main commit"
[4]: https://github.com/JinnZ2/Simulators/pull/330/files "Full current PR 330 changed-file diff"
[5]: https://github.com/JinnZ2/Simulators/blob/c214387351987aaf3992a9bb0482e4e49a33d87b/forest-model-ledger/holdout/HOLDOUT_A.md "Frozen Phase A record including dated follow-up"
[6]: https://github.com/JinnZ2/Simulators/blob/c214387351987aaf3992a9bb0482e4e49a33d87b/forest-model-ledger/ledger/data_sources.yaml "Frozen retrieval provenance change"
[7]: https://github.com/JinnZ2/Simulators/blob/c214387351987aaf3992a9bb0482e4e49a33d87b/forest-model-ledger/holdout/anchor_studies.csv "Frozen anchor data checked locally"
[8]: https://github.com/JinnZ2/Simulators/pull/331 "Phase B seal PR explicitly not for merge"
[9]: https://github.com/JinnZ2/Simulators/blob/7bec3751b3cd39177b730400e8fa4461c80514a7/forest-model-ledger/holdout/HOLDOUT_C.md "Current Phase C record and append-only correction"
[10]: https://github.com/JinnZ2/Simulators/pull/333 "Missing-column finder stacked companion"
[11]: https://github.com/JinnZ2/Simulators/blob/c0a7d77c04eff06a00658a79eec4e8e19febddf5/forest-model-ledger/holdout/EXPLORE_DENOMINATOR_GROUPS.md "Actual current sorter record including finder import and later sections"
[12]: https://github.com/JinnZ2/Simulators/blob/124bff1ec7007b363daea0dd0007fe25ac709b58/forest-model-ledger/holdout/EXPLORE_NEXT_STEPS.md "Current next-steps record preserving failed attempt and successful retry"
[13]: https://github.com/JinnZ2/Simulators/blob/9de4402596fdcf7a46693040fee3b62b6fd32ecc/tools/density_vs_closure_sampling.md "Historical method version matching the Phase A hash pin"
[14]: https://github.com/JinnZ2/Simulators/actions/runs/45058372918/job/137318565040 "Historical successful check returned by current PR status query"
[15]: https://github.com/JinnZ2/Simulators/pull/329 "Current method PR with newer version and retained historical hashes"
[16]: https://github.com/JinnZ2/Simulators/pull/339 "Newer continuation containing Phase A and explicitly ordered after PR 334"
[17]: https://github.com/JinnZ2/Simulators/blob/07030205cb1d853995a83ccd01c4fba7c32218e9/forest-model-ledger/ledger/data_sources.yaml "Draft PR 260 shared path identical to current main"
[18]: https://github.com/JinnZ2/Simulators/blob/36337153b4795eaf9600a94a30b9ab005609ab1f/tools/agent_preflight.py "Current read-only preflight used against original head"
