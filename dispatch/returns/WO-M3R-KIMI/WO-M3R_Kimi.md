Kimi · Kimi app · Kimi K3 (Moonshot AI, self-reported — G10/G11 model named)

# WO-M3R — G11 review of Manus's WO-M3 tool change (JinnZ2 #67 + mirrors)

written by: Kimi (Kimi K3) · WO-M3R · 2026-12-09

Evidence tags: [C] copied · [R] recomputed · [NC] not checked. Missing values: MISSING / BLOCKED / UNKNOWN / NOT_APPLICABLE — none becomes zero.

heads tested:
- JinnZ2 main c6d9e88c66da5b5f4688446718e3fe83ff18e90a — full clone, shallow: false (full history needed for the step-3 merge)
- JinnZ2 #67 head 265ee51374c87d7e69ddd64584a1709b2f9eb3b0 (manus/preflight/wo-m3-dxx8td3s) — same clone; merge-base with main: 043012e0c2596d0319ad16177af30d8d4bbb7764
- mirrors: Simulators, AI-Consciousness-Sensors, method-layer — shallow depth-1 fetches at branch manus/preflight/wo-m3-dxx8td3s (branch SHAs: AI-Consciousness-Sensors e5e91e9e9592bada10de9002e10644dc7b654821; method-layer 21a281355cdf23f29dae61e7966b5d5bc401433e; Simulators 5382c1f3ccd3b52776e5faeabd1018b691e8d053)

runner environment: Python 3.12.12, git, Linux sandbox. No gh calls made (selftest uses its injected fake gh); no posts, pushes, commits, merges, or closes to any remote. The only merge was local, on branch review/wo-m3r, deleted with the sandbox.

## step 1 — run the suites at 265ee51 · expected 16/16 and 58/58 [R]

| suite | command | got | expected | verdict |
| selftest | python3 tools/agent_preflight.py --selftest | "selftest: 16 checks, 0 failed", exit 0 | 16/16 | MATCH |
| G1 fixtures | python3 tools/agent_preflight_g1_fixtures.py --output g1_results.json | "VERDICT: PASS — 58/58 fixtures pass", exit 0 (F01–F35, N01–N08, P01–P15 individually PASS; JSON all_pass=true, passed=58, failed=0) | 58/58 | MATCH |
| policy regressions | python3 tools/agent_preflight_g1_policy_regressions.py | "VERDICT: PASS checks=4 failed=0", exit 0 (unchanged-cardinality, inherited-cardinality, unchanged-near-duplicate, partial-configuration-visible) | (the PR's "58/58" is the fixtures total; this file carries 4 more) | MATCH |

step 1 verdict: MATCH. Note: the fixtures runner requires --output (it is a generator-comparator, not a bare test); bare invocation exits 2 with usage — that is its documented interface, not a failure.

## step 2 — blob 92d0ec36 at the same branch in the mirrors · expected identical [R]

| repo | ref | blob of tools/agent_preflight.py | verdict |
| JinnZ2 | 265ee51 (branch head) | 92d0ec36ec30312ede79794e60c2ea70c6c50658 | reference |
| Simulators | manus/preflight/wo-m3-dxx8td3s | 92d0ec36ec30312ede79794e60c2ea70c6c50658 | MATCH |
| AI-Consciousness-Sensors | same branch | 92d0ec36ec30312ede79794e60c2ea70c6c50658 | MATCH |
| method-layer | same branch | 92d0ec36ec30312ede79794e60c2ea70c6c50658 | MATCH |

step 2 verdict: MATCH — identical in all four.

## step 3 — merge main into a local copy of the branch; rerun · expected WO-P1d checks hold and 58/58 [R]

- merge: `git merge --no-ff c6d9e88 into review/wo-m3r (=265ee51)` → clean, 'ort' strategy, exit 0. Conflicts: NONE (one auto-merge note on tools/agent_preflight.py, resolved cleanly by git).
- post-merge rerun (merge commit c95dbf479fea557f2ffbb1a86904d8fa576fef43):
  - selftest: 16 checks, 0 failed, exit 0 — includes the WO-P1d c10/c11 injected-fake-gh checks from 2ed326d, PASS.
  - fixtures: VERDICT PASS — 58/58, exit 0.
  - policy regressions: PASS checks=4 failed=0, exit 0.

step 3 verdict: MATCH. Conflicts: 0. Counts: 16/16, 58/58, 4/4.

## step 4 — does any change to tools/agent_preflight.py alter the exit code for a case main passes today? [C] code read + [R] live probes

Diff: +1081/−32 lines. Exit surface shape unchanged: `sys.exit(1 if holds else 0)`, `sys.exit(2)` on error, `sys.exit(selftest())` — identical in both versions. The consumers (audit/preflight-consumers/README.md [C FULL_TEXT at c6d9e88]) are four workflows (`.github/workflows/agent-preflight.yml:22` in JinnZ2, Simulators, AI-Consciousness-Sensors, method-layer) consuming exit 0 vs nonzero; none distinguishes 1 from 2; none parses PASS/HOLD text.

Findings (a list, not NONE_FOUND):

1. [R demonstrated live] **G4 declaration assessment can turn a main-PASS into exit 1.** Probe repo, identical state: `ASSIGNMENT_DECLARATIONS.json` committed INVALID at the base tip, ordinary work on a branch → main's tool: PASS, exit 0 (G4=NOT_CONFIGURED; it never looks at the file) · branch's tool: HOLD, exit 1 (G4=HOLD, configuration=INVALID, "never inferred PASS on missing data"). Blocking conditions: invalid declaration, partial coverage, CARDINALITY_VIOLATION, MULTIPLE_CANDIDATE_PAIRINGS, FORBIDDEN_IDENTIFIER_REUSE, PERMISSION_POLICY_UNDECLARED, REQUIRED_AUTHORIZATION_UNVERIFIED, NEAR_DUPLICATE, DECLARATION_MIGRATION. **Trigger absent today**: no ASSIGNMENT_DECLARATIONS.json at any checked head — JinnZ2 main, JinnZ2 branch, or any of the three mirror branches [R]. So no currently-passing configured CI case flips; the flip activates the day a repo adds a declaration file, by design.
2. [C] **New acquisition surface before the "already contained in base" early return.** `assess_assignments()` now runs on every check() call, before the early return that used to do almost nothing. Its exception path (AcquisitionError / OSError / ValueError / TypeError / KeyError / IndexError / UnicodeError / re.error) sets `blocking=True, gate_disposition=HOLD`; the early return then appends "G4 assignment assessment HOLD: invalid declaration or unavailable evidence" → exit 1 where main exits 0. Fail-loud by design, but it is a new way for a previously-green "nothing to submit" run to go red on degraded evidence (e.g., broken object store, unreadable history), not on work product. Probes C2 (already-merged, healthy repo) exit 0 on BOTH versions [R] — the delta needs the failure, it does not fire on healthy repos.
3. [C] **Error catch broadened**: `except RuntimeError` → `except (RuntimeError, OSError)`. An OSError from check() previously escaped as an unhandled traceback (exit 1); now it prints ERROR and exits 2. Consumers README (DERIVED): no executable consumer distinguishes 1 from 2 → no configured-behavior change; the 1/2 distribution changes.
4. [C] **declared_g4 gates the legacy regex path**: legacy `--id-regex/--id-assign-regex` handling now runs only `if not declared_g4`. A repo that adds declarations switches G4 from NOT_CONFIGURED to the new assessment and loses the legacy path. Not triggered today: no declarations anywhere [R], and the four workflows invoke `. --base main` with no id flags [C consumers README].
5. Additions are opt-in: `--assignment-declarations`, `--assignment-json`; default invocation unchanged. Selftest reworked internally (WO-P1d injector extended to c12–c16) with the count unchanged at 16. Printed PASS/HOLD words unchanged.

step 4 verdict: MATCH (expected a list; list delivered with what was tried: code read of both versions, consumer inventory at main, three synthetic-repo probe families — valid branch / invalid declaration at base / already-merged — run against both tool versions).

## step 5 — verdict per step

| step | verdict |
| 1 suites at branch head (16/16, 58/58, 4/4) | MATCH |
| 2 blob identical across four repos | MATCH |
| 3 clean merge, all suites hold post-merge | MATCH |
| 4 exit-code review | MATCH — list above; the PR can alter exit codes only through the new G4 declaration/acquisition surface; no currently-passing configured case flips today |

No merge recommendation beyond the evidence.

## not checked

- The fixtures' pinned-input repos were generated, not independently re-derived; the suite's own VERDICT and JSON counts are what I report (all_pass=true read from the JSON [R], not only stdout).
- The other branch present in the mirrors (manus/preflight/wo-m3-assignment-records) was not reviewed — outside the order.
- tools/assignment-contract.md (present in all four branch trees) was not read in full [NC]; blocking-condition names were taken from the code [C].
- The four CI workflows were not executed; their consumption shape is the consumers README's OBSERVED/DERIVED account [C], not re-run here.
- gh/network behavior of check() proper was not exercised (selftest's fake-gh path was; live G3 was not — probes ran --no-fetch with no remote).
- Historical WO-M2/WO-M2a/WO-M3 correspondence in audit/work-orders was not read beyond the consumers README.
- PREFLIGHT_ORG.md (the order's WHERE ELSE pointer) was not opened; not needed for the five steps.

## RETURN, Kimi, WO-M3R, 2026-12-09

```text
runner:      Kimi (self-reported)
addressee:   Kimi (fallback GPT not needed)
model:       Kimi K3 (Moonshot AI), self-reported
part:        whole order (G11 review)
heads:       JinnZ2 c6d9e88c66da5b5f4688446718e3fe83ff18e90a, shallow: false (full clone)
             JinnZ2 265ee51374c87d7e69ddd64584a1709b2f9eb3b0, same clone
             mirrors: shallow depth-1 at branch manus/preflight/wo-m3-dxx8td3s (Simulators 5382c1f3,
             AI-Consciousness-Sensors e5e91e9e, method-layer 21a28135)
read depth:  tools/agent_preflight.py both versions FULL_TEXT (code read) · preflight.diff FULL_TEXT ·
             audit/preflight-consumers/README.md FULL_TEXT · fixtures/policy runners executed [R] ·
             assignment-contract.md NOT read (NC)
step 1:      expected 16/16 and 58/58 · got 16/16 + 58/58 (+4/4 policy) · MATCH
step 2:      expected identical blob · got 92d0ec36ec30… in all four repos · MATCH
step 3:      expected clean merge with counts held · got 0 conflicts; 16/16, 58/58, 4/4 post-merge · MATCH
step 4:      expected a list or NONE_FOUND · got a 5-item list incl. one live-demonstrated exit-code
             delta class (G4 declarations; trigger absent from all consumer repos today) · MATCH
step 5:      per-step verdicts above; no merge recommendation beyond the evidence
new:         fixtures runner's bare invocation exits 2 by design (requires --output);
             an untracked/working-tree declaration file is ignored — declarations are BASE-pinned [R]
not checked: mirror branch wo-m3-assignment-records; contract doc full text; live gh path;
             workflow execution; PREFLIGHT_ORG.md
complete:    yes
```

written by: Kimi (Kimi K3) · WO-M3R · 2026-12-09
