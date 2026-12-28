# WO-R1 — Simulators #248 / method-layer #28

| Original PR | What it changes | What it depends on | Paired PR | Concrete owner decision/question | Newer superseding work |
|---|---|---|---|---|---|
| [Simulators #248][1] — **NEEDS_USER** | Adds `limit_basis`, target-gated `CalibrationRecord`, directional `safe_side`, error bands and deferred `ConfoundRecord` interpretation to the working instrument and tools copy; adds samples, known-answer cases and index/docs updates. Its later fuel-needed seed is `TARGET_MISMATCH/NOT_SCORED`. | Built on merged #243; base is `main`, not a stacked PR. Cross-repo delivery depends on companion parity. A relayed D6 says both extensions precede a separate port to method-layer's root form. | method-layer #28; shared core, **not byte-identical at current heads**. | Require the companion to carry the fuel-needed mismatch correction before treating this as a mirrored delivery, or intentionally retain two distinct instruments? The matching, precision-tolerance and range-HIT choices still need owner disposition. | **Scoped no confirmed superseder.** Current main still lacks these additions. #338 only changes a known-answer docstring; #342 and #249 change other registry entries. |
| [method-layer #28][2] — **NEEDS_USER** | Adds the same A1–A3 and `safe_side` core to `tools/gap_instruments.py` plus one README sentence; does not extend the distinct root `gap_instruments.py`. Its fuel seed remains tank level, `MATCH/HIT`, `safe_side=UNSTATED`. | Built on merged #24; base is `main`, not #248 or another stacked branch. Depends on resolving the companion mismatch; the relayed D6 places the root-form port after this pair. | Simulators #248; missing its later fuel correction. | Authorize alignment with #248's fuel-needed `TARGET_MISMATCH` seed, or intentionally preserve the tank-level instrument separately? Decide whether the unratified matching/tolerance/range-HIT rules are acceptable for this tools-copy delivery; the root-form port is separate. | **Scoped no confirmed superseder.** Current main's tools copy still lacks A1–A3. `d364a204…` only adds DESIGN BASIS comments to the distinct root form. |

Both originals were rechecked on 2026-12-02: GitHub reports **OPEN**, non-draft, mergeable and `clean`; neither has a merge timestamp or submitted PR review. Reader completion is not readiness, approval or a merge decision.[1] [2]

## Frozen original and current-main state

| Repository | Original head SHA | PR metadata base SHA | Independently checked current `main` SHA |
|---|---|---|---|
| JinnZ2/Simulators | `75b5f7f879ec9136496a44eb3a67e1317efa2971` | `0655e8be2d090030f8e568a8b68b36afdc98fbec` | `36337153b4795eaf9600a94a30b9ab005609ab1f` |
| JinnZ2/method-layer | `335dedb66f9cb9ce53bb3ef6da1799093e486984` | `365669b566b34f21ffc7ce85eee4c3b89315bbbe` | `c69e1758927fd0f3b70db21661c3e8e3f3708cd2` |

`RESULT.json` uses GitHub's current PR `base.sha` for `base_sha`. Both REST PR data and `gh pr view` returned those PR base objects; independent `gh api repos/.../branches/main` reads returned the newer default-branch tips above. These are preserved separately, not conflated. The initial and final PR heads, PR base objects and current-main tips were unchanged during this read. Neither original head is contained in its current main.[1] [2] [3] [4]

## Difference preserved, not repaired

| Frozen file | SHA-256 |
|---|---|
| Simulators #248 `gap-instruments/gap_instruments.py` | `9c20e7fbea1ac1cda6c8dc890870c37d050912ad9034271659685122bf26268f` |
| Simulators #248 `tools/gap_instruments.py` | `9c20e7fbea1ac1cda6c8dc890870c37d050912ad9034271659685122bf26268f` |
| method-layer #28 `tools/gap_instruments.py` | `c872b81e6835a9df54b9caff0fb530f36c24854ff7b054b3fdfd697960c10bef` |

The Simulators copies agree with each other. The method-layer copy agrees with the earlier Simulators revision before commit `75b5f7f879ec9136496a44eb3a67e1317efa2971`, not with the current head. Direct file comparison isolates the difference to the fuel seed and corresponding selftest expectations; the A1–A3 classes and scoring machinery otherwise agree. The exact delta is saved in `evidence/pair-byte-difference.diff`.[5] [6] [7]

| Actual seeded output, four rows per instrument | Simulators #248 | method-layer #28 |
|---|---|---|
| `CAL-FUEL` quantity | fuel needed for the trip | fuel tank level |
| Instrument quantity | fuel tank level | fuel tank level |
| Fuel target/outcome/safe side | `TARGET_MISMATCH / NOT_SCORED / OVER` | `MATCH / HIT / UNSTATED` |
| Fuel goal and buffer | stated | blank |
| Summary | 2 hits, 2 target mismatches, 2 not scored | 3 hits, 1 target mismatch, 1 not scored |
| Confidence versus hit rate | not computable; 0 of 2 scored rows state confidence | not computable; 0 of 3 scored rows state confidence |

Both preserve method divergence as `NO`, apart from outcome. The Simulators selftest also preserves the pre-rename tank-level HIT by constructing that old row. These are regression fixtures, not independent trip measurements.[5] [7] [8]

The PR bodies still say the copies are byte-identical at `c872b81e…0bef`, and Simulators' body still describes the older fuel HIT. Its current scoped README and samples show the newer mismatch, although the README's blanket byte-parity statement and its recorded “no goal” sentence have not caught up. This is observed documentation drift, not evidence that either instrument has been superseded.[1] [2] [8]

## Dependencies and unresolved owner facts

[Simulators #243][9] is actually merged, at `4c9983fe45e545d1556b1101a65eeb45c2412a51`; its head is `a46e1d049774a3ef1d89a76b3117396409638fb7`. [method-layer #24][10] is actually merged, at `a3cee02bb2b22ba9f9cc33bc99ead1f991d0d16c`; its head is `2fd0c0e0a6e40251857d224895cf839fe34abe1c`. Both prerequisite merge commits are ancestors of their current main. The original pair uses the same branch name in two different repositories, but each targets its own `main`; this is a mirrored cross-repo relationship, not a Git stack.[9] [10]

The sole #248 issue comment explicitly calls itself a relay from another session. It records the operator's underestimated-requirement risk direction and D6's pair-first order, followed by a port of A1–A3 into the reshaped method-layer root form. The later Simulators commit applies the fuel requirement reading. The comment is evidence of a recorded relay, not a fresh direct owner confirmation in this reader session. Do not reopen its already-recorded risk direction merely as a naming preference, or turn that historical order into current merge readiness.[11] [6]

The explicit choice table leaves normalized quantity-name equality, default tolerance from written precision and the nearest-end range HIT as choices. Minutes:seconds for `14:02` is recorded confirmed; directional risk is recorded corrected. The requirement-versus-level seed mismatch across the repos remains unresolved. `limit_basis` has no supporting-source field; confidence is absent from every seed; trip fuel burn is not measured. External EAST and calibration literature statements are carried by the originals and were not verified in this finite PR read.[8]

## Scoped supersession check and checks run

Current-main file reads show no `limit_basis`, `CalibrationRecord`, `ConfoundRecord` or `safe_side` additions in either tools copy or Simulators working copy. Simulators main has no later commits on the instrument paths after the PR metadata base; method-layer's only later scoped root change is the additive DESIGN BASIS header in `d364a2041bcf237469ddb207cceafde69dd0a891`, with no logic change.[12] [13] [14]

All current PR metadata was read for newer scoped references, and the fallback preflight compared the original changed paths with open PR files. Newer #249 and draft #342 overlap `tools/known_answer.py` but their actual diffs register optical/scope-audit metrics or rename shadowed wrappers for other instruments, not the two gap-instruments registrations. Merged #338 at `36337153b4795eaf9600a94a30b9ab005609ab1f` changes only a docstring count. None is a confirmed replacement for this pair.[15] [16] [17]

| Check | Actual result | Limit |
|---|---|---|
| Simulators manifest lister, without `--write` | `VERDICT: FAIL checks=1274 failed=5` | Static entry-point enumeration only; no whole-tree execution. |
| Simulators working-copy `--selftest` | exit 0, `selftest ok` | Own regression fixtures. |
| Simulators tools-copy `--selftest` | exit 0, `selftest ok` | Own regression fixtures. |
| method-layer tools-copy `--selftest` | exit 0, `selftest ok` | Own regression fixtures. |
| method-layer scoped `test_gap_instruments.py` | 26 tests, `OK` | Existing root-form tests plus tools-copy selftest; does not assert cross-repo parity. |
| Both instruments `--json` | produced the differing fuel rows above | Not independent measurements. |
| Fallback `agent_preflight.py`, both frozen original heads | **HOLD**, exit 1 | Informational checks of originals; no repairs authorized. |

The manifest failures are preserved verbatim in `evidence/Simulators-manifest.txt`: `anchor-position/normalize.py` declares redirect exit 1; `archive/instrument-index/build_index.py` and `archive/instrument-index/coverage.py` name missing archived `test_index.py`; `crediting-rate/archive/f168f79/crediting_rate_v2.py` names missing `crediting-rate/test_crediting_v2.py`; `instrument-index/coverage.py` names missing `instrument-index/test_index.py`. Their classification is not expanded into another work unit or a whole-repository audit.

Preflight HOLD reasons: Simulators is behind current main by 367 commits, with both-side changes in `CLAUDE.md`, `DISPATCH_QUEUE.md`, `README.md` and `tools/known_answer.py`; six original commits lack all six current routine trailers. method-layer is behind by 43 commits, with both-side changes in `README.md`; three original commits lack those trailers. Both original branch names are outside the current three-part convention. Simulators overlaps #249, #260 and #342 on index/registry paths; the full branch-overlap notes are preserved in `evidence/Simulators-preflight.txt`. These are not instructions to rewrite original history.

This is **as-documented plus narrowly as-run** for the assigned pair. Full suites, whole-tree runners, CLAIM_TABLE falsifiers, CI reruns and independent external-citation checks were not performed. #248's currently recorded smoke checks are successful historical runs; #28 has no status checks returned. A clean mergeability value and passing local fixtures are not owner approval.

## Reader provenance and reasoning

```text
Agent: Manus
Model: unknown
Session: https://manus.im/app/7CHpscabHrc1asY69WMNwg
Based-on: frozen original heads, PR base objects and current-main SHAs in the table above
Scope: local REPORT.md, RESULT.json and evidence only; read both originals, scoped files,
       applicable repository instructions and named prerequisite/newer overlap evidence
Not-checked: full suites; whole-tree execution; independent scientific citations;
             physical trip measurements; original-history repairs; owner readiness
```

OBSERVED: Both current originals are open, non-draft and have different fuel seeds. Prerequisites are merged. Current mains lack the extensions. Local scoped selftests pass their own fixtures; preflight holds.

DERIVED: The core is shared but the current pair is not a byte mirror. Pair-first order is a recorded relay; no named newer work replaces the scoped additions. Reader completion leaves both NEEDS_USER.

PROPOSED: VOID — no code or GitHub change is proposed or made by this reader.

OPEN: Owner disposition of intentional divergence versus alignment and of remaining matching/tolerance/range rules; future root-form port; independent source/measurement facts.

FALSIFIER: Fresh frozen heads with identical file hashes would overturn the current mirror-mismatch finding. A newer main/PR diff carrying or explicitly replacing these exact additions would overturn scoped no-confirmed-superseder. Direct later owner evidence could resolve the open decisions.

No GitHub mutation, tracked-file edit, branch creation, commit, push, review, comment, PR action or merge was performed. Both assigned clones are clean, detached at the original frozen heads. The central register was not edited. Local raw API responses, complete original diffs, comparison delta, check output and resync evidence remain under this unit's `evidence/` directory.

## References

[1]: https://github.com/JinnZ2/Simulators/pull/248 "Simulators original PR 248"
[2]: https://github.com/JinnZ2/method-layer/pull/28 "method-layer original PR 28"
[3]: https://github.com/JinnZ2/Simulators/commit/36337153b4795eaf9600a94a30b9ab005609ab1f "Simulators current main frozen tip"
[4]: https://github.com/JinnZ2/method-layer/commit/c69e1758927fd0f3b70db21661c3e8e3f3708cd2 "method-layer current main frozen tip"
[5]: https://github.com/JinnZ2/Simulators/blob/75b5f7f879ec9136496a44eb3a67e1317efa2971/gap-instruments/gap_instruments.py "Simulators frozen working instrument"
[6]: https://github.com/JinnZ2/Simulators/commit/75b5f7f879ec9136496a44eb3a67e1317efa2971 "Later fuel-needed correction"
[7]: https://github.com/JinnZ2/method-layer/blob/335dedb66f9cb9ce53bb3ef6da1799093e486984/tools/gap_instruments.py "method-layer frozen companion copy"
[8]: https://github.com/JinnZ2/Simulators/blob/75b5f7f879ec9136496a44eb3a67e1317efa2971/gap-instruments/README.md "Frozen additions, choices and open measurements"
[9]: https://github.com/JinnZ2/Simulators/pull/243 "Merged Simulators prerequisite"
[10]: https://github.com/JinnZ2/method-layer/pull/24 "Merged method-layer prerequisite"
[11]: https://github.com/JinnZ2/Simulators/pull/248#issuecomment-6456172244 "Explicitly relayed operator decisions D1 and D6"
[12]: https://github.com/JinnZ2/Simulators/blob/36337153b4795eaf9600a94a30b9ab005609ab1f/gap-instruments/gap_instruments.py "Current main without extensions"
[13]: https://github.com/JinnZ2/method-layer/blob/c69e1758927fd0f3b70db21661c3e8e3f3708cd2/tools/gap_instruments.py "Current main tools copy without extensions"
[14]: https://github.com/JinnZ2/method-layer/commit/d364a2041bcf237469ddb207cceafde69dd0a891 "Additive root-form DESIGN BASIS header"
[15]: https://github.com/JinnZ2/Simulators/pull/249 "Registry overlap, different instrument additions"
[16]: https://github.com/JinnZ2/Simulators/pull/342 "Draft registry wrapper cleanup, not a replacement"
[17]: https://github.com/JinnZ2/Simulators/pull/338 "Merged docstring-only registry correction"
