# WO-C1 — Rosetta-Shape-Core PR #50

**Outcome: RESOLUTION_DRAFT_WITH_OPEN_CHOICES / HOLD.** New draft [#55](https://github.com/JinnZ2/Rosetta-Shape-Core/pull/55), branch `manus/conflict/rosetta-shape-core-50-20261202`. Original [#50](https://github.com/JinnZ2/Rosetta-Shape-Core/pull/50) remains OPEN, unchanged. Nothing was merged or closed. No central register edits, browser use, global configuration changes, workflow creation/dispatch, secret setup, license changes, existing-file deletions or history rewrites.

## Frozen SHAs and actual sources

| role | SHA | GitHub source |
|---|---|---|
| Current default main / replacement base | `e9fb755251253524dc9715753339baadd60aeb87` | [commit](https://github.com/JinnZ2/Rosetta-Shape-Core/commit/e9fb755251253524dc9715753339baadd60aeb87) |
| Original PR head | `dd27f3c7d5fae73c317aa212b67b8fcf3f52bd72` | [commit](https://github.com/JinnZ2/Rosetta-Shape-Core/commit/dd27f3c7d5fae73c317aa212b67b8fcf3f52bd72) |
| Original PR reported base / calculated merge base | `7d60cce8a452a82a7a4ebb9d1f749b124c84001b` | [commit](https://github.com/JinnZ2/Rosetta-Shape-Core/commit/7d60cce8a452a82a7a4ebb9d1f749b124c84001b) |
| Claim commit, followed immediately by draft opening | `4fb8361016cd66c594ce2f49ba224ed3b2047d27` | [commit](https://github.com/JinnZ2/Rosetta-Shape-Core/commit/4fb8361016cd66c594ce2f49ba224ed3b2047d27) |
| Source-content integration commit | `6c51d3e25d0c591e40db967259734c397b3d192d` | [commit](https://github.com/JinnZ2/Rosetta-Shape-Core/commit/6c51d3e25d0c591e40db967259734c397b3d192d) |
| Final new head, separate pure conflict-review index commit | `d6d477aea81283d761ed508d3f796b4143c7f679` | [commit](https://github.com/JinnZ2/Rosetta-Shape-Core/commit/d6d477aea81283d761ed508d3f796b4143c7f679) |
| Complete carrying commit for original intended change | VOID | Not superseded |

The original branch is `claude/healing-folder-additions-u5aojl`. `gh pr view` reports its historical base SHA above, not the current default-main SHA; authoritative `gh api repos/JinnZ2/Rosetta-Shape-Core/commits/main` confirms current main. Final resync found no movement of main or original head, and no changed scoped files since sync. All new commits use author and committer `Manus <dev-agent@manus.ai>`, required Agent/Model/Session/Based-on/Scope/Not-checked trailers, and no invented co-authors. Model: unknown. Session: https://manus.im/app/7CHpscabHrc1asY69WMNwg . Relayed-from appears on the actual source-copying content commit.

## Actual conflicting paths and both sides

**Only `README.md` actually conflicts.** This is measured using a local three-way merge, not inferred from a title or mergeable label.

| path | merge base → main | merge base → original head | integration |
|---|---|---|---|
| `README.md` | Adds top reading-protocol pointer and guidance; appends independent-audit-project section. The existing glyph line is unchanged. Reading guidance comes from [2b4844a379b1469f613d112b7b09ae49db9cee3c](https://github.com/JinnZ2/Rosetta-Shape-Core/commit/2b4844a379b1469f613d112b7b09ae49db9cee3c); audit section from [80ef60889fc2ead3370c5a2cd9b22fe7f07deac3](https://github.com/JinnZ2/Rosetta-Shape-Core/commit/80ef60889fc2ead3370c5a2cd9b22fe7f07deac3). | Extends glyph navigation to worked example 2, round-1/round-2 bin-landing and uncued scope-stamp tests. | Keeps complete main README byte-for-byte as a prefix, then appends dated provenance and the complete original navigation statement verbatim. No main statement is replaced. |

Main-side diff changes 16 paths; original-side diff changes 40 paths, consisting of 37 additions and 3 modifications. README is their only intersection. The two other original modified files, `tests_bin_landing/README.md` and `tests_bin_landing/score.py`, are unchanged on main since merge base, so main does not already carry the pilot/parser amendment. All 37 original additions are absent on main. None of the 40 original changed paths has an identical main blob: **not SUPERSEDED**, carrying commit VOID. The clone-refspec note from TAF #88 is not in this PR (CLAUDE.md is unchanged); that separate unit was not processed.

### Reproducible evidence

Run in `/home/ubuntu/wo_2026_12_02/items/c1-03/repo`:

```bash
git merge-base e9fb755251253524dc9715753339baadd60aeb87 dd27f3c7d5fae73c317aa212b67b8fcf3f52bd72
git diff --binary 7d60cce8a452a82a7a4ebb9d1f749b124c84001b e9fb755251253524dc9715753339baadd60aeb87
git diff --binary 7d60cce8a452a82a7a4ebb9d1f749b124c84001b dd27f3c7d5fae73c317aa212b67b8fcf3f52bd72
git merge-tree --write-tree e9fb755251253524dc9715753339baadd60aeb87 dd27f3c7d5fae73c317aa212b67b8fcf3f52bd72
```

The last command exits 1, with only README stages 1/2/3. Stage blob SHAs: base `aa5fbc7b0753a499777e4d4a7a49ff64199aca44`, main `605fbdabbac4977d68be41e3336152e0cb08e03e`, original `e037b48790d7ac6138d9543c63e9423cd26cecb1`. The replacement merge-tree command against final head exits 0, tree `0436ba9ae70551fdd29aaa5e3fabda97be10f82c`.

Local evidence is retained in `frozen.json`, `pr-initial.json`, `pr-final.json`, `main-gh-final.json`, `main.diff`, `original.diff`, both `.name-status` files, `carried-check.json`, `merge-tree-initial.txt`, `merge-tree-replacement-final.txt`, check logs and final remote status JSON files in this assigned directory. The initial directory-start command failed before doing any work because the assigned directory did not yet exist; it was created from `/home/ubuntu`. An own-prose metadata whitespace gate later rejected Markdown hard-break spaces; only those authored spaces were corrected before committing. Originals and raw evidence were not altered.

## Final preservation and paths

[The committed conflict review](https://github.com/JinnZ2/Rosetta-Shape-Core/tree/d6d477aea81283d761ed508d3f796b4143c7f679/conflict-review/pr-50-20261202) contains exact base/main/original versions and both full diffs. Its [source manifest](https://github.com/JinnZ2/Rosetta-Shape-Core/blob/d6d477aea81283d761ed508d3f796b4143c7f679/conflict-review/pr-50-20261202/source-manifest.json) inventories all 40 original paths at all three SHAs, with explicit VOID absences, actual source URLs, Git blob SHA, SHA-256 and byte counts. Forty-six existing versions are archived with inert `.source` suffixes.

Thirty-eight canonical paths are exact original-head copies: example file; parser/test-README amendment and pilot answers/results/blind sheets; round-2/scoped-test code, preregistrations, inputs and packets; the two new pytest modules; traffic script and README. README is append-only both-side preservation. All 15 non-README main-side changed files remain exact main copies; pre-existing method/preregistrations/stimuli/live and retired packets, rules/specs and LICENSE are untouched.

**Original workflow is preserved but inactive:** `conflict-review/pr-50-20261202/original-head/.github/workflows/traffic.yml.source`. No `.github/workflows/traffic.yml` was added. `traffic/WORKFLOW_STATUS.md` explicitly explains the original README's workflow instructions are historical proposal text, not active automation. No source statement is silently discarded, and no executable conflict markers remain.

## Checks on final head

| targeted check | observed result |
|---|---|
| Round-1 scorer selftest | 75/75 PASS |
| Round-2 scorer selftest | 67/67 PASS |
| Scope-stamp scorer selftest | 32/32 PASS |
| Traffic offline selftest | 12/12 PASS |
| Three relevant pytest modules, including pins and packet regeneration | 11 passed |
| Ruff on two new tests | PASS |
| Pilot read-only recomputation | 216 answers, 0 missing; saved results and rows reproduce exactly; `write=False`, no outputs overwritten |
| Source/canonical/main/pin/rule/no-marker invariants | 232/232 PASS |
| Eight inherited new packet codes compared with current main | 0 collisions |
| Supplied fallback preflight | PASS, exit 0 |
| New-head remote CI | UNVERIFIED: zero check runs, zero status contexts and no branch Actions runs observed |

Python 3.12.3, task-local pytest 9.2.0 and ruff 0.17.6. Repository preflight absent; fallback read and run: `python3 /home/ubuntu/wo_2026_12_02/register_repo/tools/agent_preflight.py . --base main`. G3 notes intentional overlap with original #50, its unchanged branch and the fetched `origin/pr-50` evidence ref; all are named in the draft. Final main/original rechecks and scoped rereads completed; relevant tests/preflight rerun; working tree clean. GitHub's new mergeable field was UNKNOWN at the recorded check; actual local merge-tree exit 0 is the Git-level evidence, not a semantic/CI pass. Historical original-head CI success on 2026-11-02 does not verify the replacement.

## Reasoning and exact HOLD reasons

**OBSERVED:** One actual README conflict, original change not carried on main, exact source archive and targeted checks above. Original remains open and unchanged.

**DERIVED:** Both-side byte preservation and tested parser/packet compatibility achieved. Git-level preservation is not a full semantic/scientific audit.

**PROPOSED:** Owner review of draft #55 as the replacement preservation branch; no merge recommendation or activation choice is made.

**OPEN:** (1) Owner must decide whether to activate, omit or separately route the original traffic workflow; activation is prohibited in this task, exact alternate retained, token/permission claims not verified. (2) Remote CI has no reported runs/checks for this head, so success cannot be asserted. Original limitations remain: kappa not run, round-2/scope model answers absent, sources CARRIED and not independently verified, C03 prefix-matching control unchanged. Existing README formatting/specimens were not normalized; visual rendering was not checked.

**FALSIFIER:** Source hash mismatch, dropped statement, changed existing pinned/verbatim input, code conflict marker, packet-code collision or failing targeted check refutes preservation/compatibility. New-head CI failure would prevent CI verification; absence of checks is not a pass.

**Not checked:** Whole-repository audit or full unrelated suite; Python 3.9/3.11 locally; external citation accuracy, second-scorer agreement, scientific validity; live traffic/API/token permissions; workflow activation; owner choices; new-head remote CI remains unverified. No result beyond this finite PR scope is claimed.

## Delivery refresh — 2026-12-02 18:00Z

After updating only draft #55's body, fresh `gh` reads confirm #55 OPEN/DRAFT at `d6d477aea81283d761ed508d3f796b4143c7f679`, now GitHub MERGEABLE; original #50 remains OPEN at its unchanged head, and default main remains unchanged. Current final-head check-run count and status-context count remain zero. MERGEABLE is only a Git-level label and does not remove the stated CI/owner-choice HOLD. Evidence: `new-pr-delivered.json`, `original-delivered.json`, `main-delivered-sha.txt`, `checks-delivered.json`, `statuses-delivered.json`, `new-diff-final.name-status`, `worktree-final-status.txt`. Result schema/types and both assigned report/result paths validated; clone worktree CLEAN.
