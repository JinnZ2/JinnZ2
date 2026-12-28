# WO-C2 — Keystone-Codex #12

## Outcome: NOT_ESTABLISHED

**The same Python 3.8 failure does not exist on the checked current main. The conditional floor-change PR was not opened.** PR #12 remains open and unchanged, including its original branch, commits, body and documentation bytes. No repository file was edited, no commit or push was made, and no PR was merged or closed.

The original failure was interpreter provisioning, not a Python traceback or dependency installation failure: `actions/setup-python@v5` could not find Python 3.8 for the Ubuntu 26.04 x64 runner. Main subsequently changed the runner to Ubuntu 24.04. A hosted run on the exact current main SHA successfully provisions genuine CPython 3.8.18, runs all seven CI commands and passes 135 tests. Independent local runs of the actual command sequence under genuine CPython 3.8.20, 3.10.22 and 3.12.3 also pass.

The supplied owner decision dated 2026-11-10 is acknowledged, but this work order authorizes the separate floor proposal only if **the same failure is established on current main**. That condition was not met. The older main configuration is not substituted for current main, and the docs-only nature of the original PR is not used as proof of a pre-existing failure.

## Frozen provenance

| Item | Value / authoritative source |
|---|---|
| Repository / original PR | [JinnZ2/Keystone-Codex #12](https://github.com/JinnZ2/Keystone-Codex/pull/12) |
| Agent / Model | Manus / unknown |
| Session | https://manus.im/app/7CHpscabHrc1asY69WMNwg |
| Current default main, initial and final | [`0ab22fe76b32c450dd556356ebc63caf9e7ee1e7`](https://github.com/JinnZ2/Keystone-Codex/commit/0ab22fe76b32c450dd556356ebc63caf9e7ee1e7) |
| Original PR base reported by GitHub | [`40ad71b698d16c7fa06bfe1630cda1d7aefab336`](https://github.com/JinnZ2/Keystone-Codex/commit/40ad71b698d16c7fa06bfe1630cda1d7aefab336) |
| Original PR head | [`8a539e70e249e0cda2f7c26080103161b5ba0970`](https://github.com/JinnZ2/Keystone-Codex/commit/8a539e70e249e0cda2f7c26080103161b5ba0970) |
| Original branch | `claude/reading-protocol` |
| Merge base of original head and current main | `40ad71b698d16c7fa06bfe1630cda1d7aefab336` |
| Historical CI synthetic merge checkout | `0ef34b8e8bed2e61ca6503a4564dde64956c35c6` (recorded in original job logs; not confused with the PR head) |
| Existing runner-pin change | [PR #13](https://github.com/JinnZ2/Keystone-Codex/pull/13), merged 2026-11-24; commit [`84fa7a0a1e584386d037885ba0d12ea9fc0fcb60`](https://github.com/JinnZ2/Keystone-Codex/commit/84fa7a0a1e584386d037885ba0d12ea9fc0fcb60) |
| Existing action upgrades | [`5a070d0d45de49acfee75a2e09f5b43b7c1d3761`](https://github.com/JinnZ2/Keystone-Codex/commit/5a070d0d45de49acfee75a2e09f5b43b7c1d3761), 2026-11-24 |
| New branch / new head / new PR | VOID — condition unmet; `manus/ci/keystone-python310-20261202` was not created |
| Carrying commit for original docs changes | VOID — no such claim is made; the runner-pin commit is not a carrying commit for #12 |
| Conflicting paths | Empty; this is a finite CI analysis, not a conflict-resolution proposal |
| Final explicit resync | 2026-12-02T17:25:19Z; main unchanged; preflight fetched again |

GitHub reads were made with the authenticated, preconfigured `gh` CLI. No login, browser, global Git/GitHub configuration change, workflow creation or further delegation was used. The clone is this item's own `repo/`; the central register was not edited. Writer author/committer would have been Manus `<dev-agent@manus.ai>` with the required trailers, but no commit was authorized by the measured outcome and none was made. No co-author or relayed-source attribution was invented.

Inputs were read in order: supplied triage register, then supplied `AGENT_ROUTINE.md`. Repository rules read: [`CLAUDE.md`](https://github.com/JinnZ2/Keystone-Codex/blob/0ab22fe76b32c450dd556356ebc63caf9e7ee1e7/CLAUDE.md), and the additional [`READ_ME_THIS_WAY.md`](https://github.com/JinnZ2/Keystone-Codex/blob/0ab22fe76b32c450dd556356ebc63caf9e7ee1e7/READ_ME_THIS_WAY.md) identified by README. A recursive rule-file search found no `AGENTS.md`, `CONTRIBUTING*` or additional CLAUDE files. No scoped file changed between the frozen main and final resync, so there was no changed scoped file to reread.

## Original failure and cancellations

Original run: https://github.com/JinnZ2/Keystone-Codex/actions/runs/43617313284

| Matrix job | Observed conclusion | Actual evidence |
|---|---|---|
| [3.8, job 132515096777](https://github.com/JinnZ2/Keystone-Codex/actions/runs/43617313284/job/132515096777) | FAILURE | Ubuntu 26.04.1, x64; setup-python failed before validation or any Python command ran. All seven application steps were skipped. |
| [3.10, job 132515096805](https://github.com/JinnZ2/Keystone-Codex/actions/runs/43617313284/job/132515096805) | CANCELLED | GitHub job metadata contains an empty step list. `gh run view ... --job 132515096805 --log` returns exit 1 with `log not found: 132515096805`; no invented execution or pass is assigned. |
| [3.12, job 132515096451](https://github.com/JinnZ2/Keystone-Codex/actions/runs/43617313284/job/132515096451) | CANCELLED | Genuine CPython 3.12.16 provisioned; validation passed; cancellation occurred in the falsification step. Its log ends with `The operation was canceled.` The remaining commands/tests were skipped. |

The exact 3.8 log error is:

```text
The version '3.8' with architecture 'x64' was not found for Ubuntu 26.04.
The list of all available versions can be found here: https://raw.githubusercontent.com/actions/python-versions/main/versions-manifest.json
```

The historical workflow had `runs-on: ubuntu-latest`, `actions/checkout@v4`, `actions/setup-python@v5`, and matrix `["3.8", "3.10", "3.12"]`. It did not override matrix `fail-fast`; the cancelled jobs are consistent with default fail-fast and the failed 3.8 setup. A cancelled job is not evidence that its tests fail or pass.

Source: [historical workflow frozen at the original PR head](https://github.com/JinnZ2/Keystone-Codex/blob/8a539e70e249e0cda2f7c26080103161b5ba0970/.github/workflows/ci.yml). Actual downloaded job logs, annotations and run metadata are retained in `evidence/original-*`. The aggregate log retrieval also failed because of the unavailable cancelled 3.10 log; its stderr is retained separately, not discarded.

## Current main directly contradicts the same-failure condition

Current workflow: https://github.com/JinnZ2/Keystone-Codex/blob/0ab22fe76b32c450dd556356ebc63caf9e7ee1e7/.github/workflows/ci.yml

It retains Python 3.8/3.10/3.12, pins `runs-on: ubuntu-24.04`, and uses checkout/setup-python v7. There is no dependency-install step, no package installation and no requirements/pyproject/setup runtime metadata discovered in this repository. The commands use the stdlib-only source directly. Runtime claims still say 3.8+ in `README.md:85`, `CLAUDE.md:75`, and the CI description in `CLAUDE.md:364–366`. These were inspected but deliberately not changed.

Hosted run on **the exact current main SHA**: https://github.com/JinnZ2/Keystone-Codex/actions/runs/46772038576, created 2026-12-01T23:40:44Z. Run metadata was refreshed again at final resync; all three matrix jobs are completed/success, not merely inferred from the title or a run-list snapshot. The downloaded 3.8 job log establishes Ubuntu 24.04, a real CPython 3.8.18 setup, all seven commands, and `Ran 135 tests in 18.615s` / `OK`. Its interpreter download was:

```text
https://github.com/actions/python-versions/releases/download/3.8.18-12303122501/python-3.8.18-linux-24.04-x64.tar.gz
```

Detailed job IDs, statuses, steps and actual job URLs are in `evidence/main-run-final.json`; full 3.8 output is in `evidence/main-job-python38.log`. This is direct hosted evidence of the actual CI command/dependency shape with genuine Python 3.8, in addition to the local runs below.

## Local genuine-interpreter reproduction

The diagnostic runner creates one isolated `git archive` copy of the frozen main per interpreter. It does **not** run falsification in the original clone, because that command writes the ledger and unknown registers. Those generated diagnostic copies, including all changes caused by the commands, remain under `diagnostics/` as evidence. The clean clone and originals are preserved.

Scoped install (exit 0; installer stdout/stderr retained):

```bash
UV_PYTHON_INSTALL_DIR=/home/ubuntu/wo_2026_12_02/items/c2-keystone/interpreters uv python install 3.8 3.10
```

Installer: `uv 0.13.7 (aarch64-unknown-linux-musl)`. CPython 3.8.20 and 3.10.22 distributions were installed under this item. uv automatically created two new `~/.local/bin` links; only those task-created links were moved into this item's `bin/`, preserving them and leaving no task-created interpreter links there. Commands are retained in `evidence/interpreter-install-command.txt`.

Run (exit 0; stdout/stderr/exit retained):

```bash
cd /home/ubuntu/wo_2026_12_02/items/c2-keystone
python3 run_diagnostics.py > evidence/diagnostic-runner.stdout 2> evidence/diagnostic-runner.stderr
```

The runner extracts the actual workflow `run:` commands from frozen main, prepends each genuine interpreter's `bin/` to PATH, removes inherited `PYTHONPATH`/`PYTHONHOME`, and executes each exact command with `/bin/bash -e -c`. No dependency was installed for the repository and no substitute smoke test was used:

```bash
python3 -m src validate
python3 -m src falsify
python3 -m src score
python3 -m src graph
python3 -m src timeline
python3 -m src analyze
python3 -m unittest discover -s tests -v
```

| Local interpreter | Exact executable | Command exits | Test result |
|---|---|---|---|
| CPython 3.8.20 | `interpreters/cpython-3.8.20-linux-aarch64-gnu/bin/python3` | All seven: 0 | 135 tests, 55.340s, OK |
| CPython 3.10.22 | `interpreters/cpython-3.10.22-linux-aarch64-gnu/bin/python3` | All seven: 0 | 135 tests, 30.895s, OK |
| CPython 3.12.3 | `/usr/bin/python3.12` | All seven: 0 | 135 tests, 27.966s, OK |

Per-version `identity.stdout` records complete `sys.version`, `sys.version_info`, executable, implementation, architecture, platform and sys.path. Each of the seven steps has separate `NN.stdout` / `NN.stderr` and a result entry containing actual argv, command, start/end timestamps, exit code and timeout state. All step limits were 300 seconds; none timed out. Falsified hypotheses are findings and their engine exits 0 deliberately; they are not reported here as CI failures.

Limits: local Ubuntu 24.04.5 aarch64 differs from the hosted x64 runner and uses different patch versions. The local runner does not emulate setup-python or the unavailable Ubuntu 26.04 interpreter. Hosted 3.8 evidence covers the actual current CI runner; local runs independently cover its application command sequence. Python 3.12 uses the preinstalled system interpreter rather than a hermetic venv. These are tests of unchanged main, **not tests of a new floor-change commit**, since no proposal was authorized.

## Preflight, final invariance and scope

No repo-specific `tools/agent_preflight.py` exists. The supplied fallback was read and run against this clone:

```bash
python3 /home/ubuntu/wo_2026_12_02/register_repo/tools/agent_preflight.py /home/ubuntu/wo_2026_12_02/items/c2-keystone/repo --base main
```

Result: **HOLD**, exit 1, exact sole hold: `on main: work belongs on a branch`. This is reported honestly: the clone is a read-only main checkout with no proposed commit, and the conditional work branch was intentionally not created. It is not a passing submission gate, not a CI failure, and no submission or merge is attempted. stdout/stderr/exit remain in `evidence/preflight.*`.

Final GitHub PR head, branch, title, body, commits, file list, state and draft status equal their initial values. The full original Git tree listing compared byte-for-byte with the final listing (cmp exit 0). The clone has empty `git status --porcelain` and `git diff --exit-code` returned 0. The original diff remains exactly two docs paths: added `READING_PROTOCOL.md` (11 lines) and README pointer (3 additions). Binary patch and original/final tree listings are retained. Current main stayed at the tested SHA; no scoped changes appeared on final fetch.

The only open PR found was #12. It touches README and READING_PROTOCOL, not the workflow. No overlap was silently resolved, no license or agent-rule file was edited, and no hash-pinned/verbatim content was overwritten. The specified `conflicting_paths` is empty.

## Reasoning slots

**OBSERVED:** Original 3.8 job fails in setup on Ubuntu 26.04 before Python runs. Original 3.10/3.12 jobs are cancelled. Current main contains the merged Ubuntu 24.04 pin. Current-main hosted 3.8 job passes under CPython 3.8.18; exact local CI commands pass under genuine 3.8.20/3.10.22/3.12.3. Original PR and branch remain unchanged.

**DERIVED:** The historical setup failure cannot be labeled an established failure of **current** main. Existing main changes already address the specific provisioning failure; successful execution is directly observed, not inferred from a docs-only diff. The work-order condition for the new floor draft is unmet.

**PROPOSED:** VOID — no new branch, code/config change or PR. Record `NOT_ESTABLISHED` for WO-C2 with these diagnostics, rather than `PREEXISTING_CI_FAILURE`.

**OPEN:** The supplied 3.10-floor owner policy remains a separately authorized-policy question; this conditional unit does not implement it after its prerequisite is falsified. Original #12 retains its stale historical failed/cancelled checks. This task does not update/rebase the original branch or trigger a rerun.

**FALSIFIER:** A hosted run on the frozen current-main workflow failing with the same Python 3.8 provisioning error, or an exact frozen-main command/dependency reproduction demonstrating that same failure, would overturn this outcome. A different failure, older configuration, or cancelled job alone would not.

## Not checked

No whole-repository audit; no documentation-merit review or decision to merge #12; no new floor-change commit exists to test; no emulator reproduction of the obsolete Ubuntu 26.04 setup failure; no original branch update or check rerun; no independent lookup of the supplied 2026-11-10 owner discussion; no merge-readiness claim. 3.10 cancelled-job logs are unavailable and that limitation is preserved. No unavailable local 3.10/3.12 test is concealed: both genuine interpreters were available and all commands were executed.

## Evidence navigation

- `RESULT.json`: requested technical result schema.
- `evidence/original-pr-initial.json`, `original-pr-final.json`, `original-pr.patch`, `original-head-tree*.txt`: original preservation.
- `evidence/original-run.json`, `original-job-*.log`, `original-job-*.stderr`, `original-annotations.json`: failure/cancellation evidence, including unavailable logs.
- `evidence/main-initial.json`, `main-final.json`, `main-run.json`, `main-run-final.json`, `main-job-python38.log`: exact current-main hosted evidence.
- `evidence/runner-pin-pr13.json`, `main-runner-pin-commit.json`, `original-workflow-api.json`, `main-workflow-frozen.yml`: relevant frozen configuration history.
- `run_diagnostics.py`, `evidence/local-diagnostics.json`, `evidence/main-python{38,310,312}/`: actual reproducible commands, interpreter identities, stdout/stderr and exits.
- `diagnostics/main-python{38,310,312}/`: preserved diagnostic sandboxes, including generated ledger/register outputs.
- `evidence/preflight.*`, `final-fetch.*`, `final-resync-preflight.log`: final verification and honest preflight HOLD.

### Hosted current-main job URLs

- Python 3.8: https://github.com/JinnZ2/Keystone-Codex/actions/runs/46772038576/job/143087771286 — SUCCESS; full log retained.
- Python 3.10: https://github.com/JinnZ2/Keystone-Codex/actions/runs/46772038576/job/143087771782 — SUCCESS; job/step metadata retained.
- Python 3.12: https://github.com/JinnZ2/Keystone-Codex/actions/runs/46772038576/job/143087771793 — SUCCESS; job/step metadata retained.

An auxiliary result validator initially failed because it used an incorrect expected field count. The corrected validator checks the exact supplied schema keys/types and the frozen hosted/local evidence, exit 0. Both attempts are retained in `evidence/validation-*`; no diagnostic or result was altered to obtain a pass.
