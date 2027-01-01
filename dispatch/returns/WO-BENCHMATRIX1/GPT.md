REVIEW_FAIL e909ce680081db17cfcb66d3dd1a6508bb0a0c75

Agent: GPT
Model: GPT-6 (exact build VOID)
Session: 2026-12-29 18:39 CST · ChatGPT / Codex
Based-on: e909ce680081db17cfcb66d3dd1a6508bb0a0c75 · order f2d6608
Saw first: NONE before step 1. Workflow comments disclosed earlier review topics in step 2. PR page and runs unopened.
Input: HASH_NOT_CHECKED · dispatch/orders/WO-BENCHMATRIX1.md · experiments/experiment_bridge/snapshot/resume_bench_run.json, experiments/experiment_bridge/snapshot/resume_bench.py, tests/test_experiment_bridge_resume.py, .github/workflows/resume_bench_matrix.yml, experiments/experiment_bridge/evidence/deepseek_math_cache_as_received/ncm_math_cache.py, experiments/experiment_bridge/snapshot/snapshot_class.py, external at 56737ba7: toolkit/composers.py, toolkit/primitives.py, docs/outside/2026-11-30_kimi-q1-tesseract/as_received/q1_tesseract_angles_seed1.json, toolkit/probes.py
Operator: the owner
Return-to: dispatch/returns/WO-BENCHMATRIX1/GPT.md
Scope: Steps 1–5, offline test and workflow reading
Not-checked: hosted runs and actual artifact downloads, runner-specific failures
Consent: OPT-IN
written by: GPT (GPT-6) · WO-BENCHMATRIX1 · 2026-12-29

1 DERIVED before workflow
- snapshot_class and bench source including checkout line endings → t4_sha256, self_sha256, local equality
- declared settings or changed reference record → every numerical row, EBR thresholds
- interpreter version, float math and formatting → ODE exact flags and JSON byte counts
- EM_ROOT presence → VOID versus RUN, live test path
- external revision, toolkit import resolution, ordered angle file → planes, k, thresholds
- dependencies, import path and working directory → collection or computation
- preexisting output and permissions → refuse write
- runner time or memory → incomplete record.

2 OBSERVED same order
- HELD FIXED within one event by “actions/checkout@v7” plus “git config --global core.autocrlf false”. RECORDED two source digests. OPEN actual bridge SHA across events, .gitattributes and action tag drift.
- HELD FIXED within checkout, RECORDED “--output bench-out/resume_bench_run.json” includes declared. Reference bytes OPEN to future edits. Trigger paths omit snapshot_class.py, external evidence cache and record itself.
- RECORDED “python --version” and “platform.platform()”. OPEN patch/build, math library and serialization implementation. “python: ['3.12']” fixes minor only. PyPy changes interpreter and language version together.
- HELD FIXED “--em-root explorative-math” and “EM_ROOT: ${{ github.workspace }}/explorative-math”.
- HELD FIXED “ref: 56737ba714a162c9acca270f55b9572d2fe7f658”. RECORDED listed input hashes and plane order. OPEN actual loaded module paths.
- “PYTHONPATH=.” constrains imports, does not isolate installed packages. OPEN environment and tool availability.
- “mkdir -p bench-out” creates, does not clean. OPEN prior contents and permissions.
- “fail-fast: false” isolates matrix failures. OPEN resource limits.
New: “continue-on-error: true” masks PyPy job failure at summary level. Runner labels can move.

3 DERIVED enforce identical version, settings, source and evidence bytes, plane order, scope and target definitions. Exact outputs fib_word, spiral, lorenz, deepseek_key including bytes, thresholds and classes, tesseract RUN, rows and coarsest targets. Compare separately interpreter/build, OS, arch, executable and job identifiers. Equality of parsed Python numbers does not prove identical decimal spelling. Text conversion, source drift and ordered input changes can change strict fields without a platform change.

4 DERIVED same cases for ubuntu-latest, ubuntu-24.04-arm, macos-latest, windows-latest and windows-11-arm CPython. Early configuration, checkout or setup failure normally leaves no bench-out. Upload always attempts, missing files error. Environment capture may leave partial environment.txt. Bench failure may leave console.log and incomplete or absent JSON. Tests fail after all three files exist. Test output and return codes are outside artifact. Upload failure may leave nothing. PyPy ubuntu-latest same except missing files warn and job failure tolerated. Artifact alone cannot certify tests. Inspect step conclusions. PROPOSED upload always-run status manifest including each step outcome, actual commits and test log.

5 OBSERVED Python 3.12, downloaded inputs in temporary directories. EM_ROOT=em PYTHONPATH=. python3 tests/test_experiment_bridge_resume.py passed 10/10 both before and after appending a single comment to em/toolkit/probes.py. Stored hash aeb3ffd6… vs live 174c821c…, live em_commit null (no Git metadata), rows equal. Tests compare live rows but check commit only in RECORD. Provenance mismatch survives green tests without numerics changing. This does not establish hosted drift.

Worst break: a test failure and success can leave indistinguishable artifacts. The workflow comment about platform attribution also overstates what this matrix controls.
Order flaw — “platform” bundles OS, runner image, CPU, interpreter and libraries. Define which contrast is intended.
