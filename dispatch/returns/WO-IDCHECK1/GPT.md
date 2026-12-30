OPT-IN

Agent: GPT
Model: GPT-6 (exact build VOID)
Session: 2026-12-29 18:33 CST · ChatGPT / Codex
Based-on: method-layer cd59ed95328b226c9661ce59c4be2adf8298c987 · order f2d6608
Saw first: NONE
Input: HASH_NOT_CHECKED · dispatch/orders/WO-IDCHECK1.md · experimental/instrument-dispatch/review/id-register/README.md, experimental/instrument-dispatch/review/id-register/raw/check_id_register_note07_cases.log, experimental/instrument-dispatch/review/id-register/MUTATION_BEHAVIOUR_REGISTER.json, experimental/instrument-dispatch/review/id-register/check_id_register.py, reviewer-kimi/PACKAGE_STATUS.md, reviewer-manus/INTAKE_02_CHATGPT.md, reviewer-perplexity/resilience-02/MUTATION_REGISTER.json@934a6b15, reviewer-kimi/resilience-02-received/OKComputer_Shared_attachments.zip@189ad4db
Operator: the owner
Return-to: dispatch/returns/WO-IDCHECK1/GPT.md
Scope: 1–5, local fixture for 3–4
Not-checked: original Git history, concurrency, all reviewer trailers
Consent: OPT-IN
written by: GPT (GPT-6) · WO-IDCHECK1 · 2026-12-29

HOLD overall under partial-run rule. REVIEW_FAIL on register binding. OBSERVED clean target with committed register {} received PASS using another directory's register.

DERIVED step 1, sealed before code. Wrong repository or cwd, symbolic refs moving between reads, stale checkout vs requested revision, dirty tracked files, untracked/ignored extras, index vs disk divergence, alternate register paths, relocated checker or imported helpers, symlink redirection, incomplete history or absent blobs treated as empty, Git replacement objects, and mutation between validation and use.

2 OBSERVED check_id_register.py:28–67,97–101. Checker and register follow script location (abspath, not the supplied checkout). REG opens before git status. Optional REPO or HERE supplies git top, HEAD label, porcelain and grep. Two fixed revisions supply source JSON and zip member. Zip digest checked against script-side JSON. Missing source objects stop with 3. Porcelain catches normal visible changes in target only. DERIVED external script, symlinks, hidden edits, replacement refs, changes after reading, and a later HEAD remain open. No helper imports beyond stdlib. Grep ignores rc, so command errors with empty stdout count like no matches.

3–4 | NOT REACHABLE | original clone failed TLS trust. OBSERVED substitute using unedited checker, real Git, both source blobs downloaded, zip digest MATCH. Four local inputs matched order hashes. Disposable fixture only. To supply absent history I committed the two retrieved blobs at their original paths and mapped the two source IDs to these local commits with git update-ref refs/replace/$rev HEAD separately after each commit. This tests control flow, not source commit identity. Kept script plus correct JSON one directory above fixture. Committed copies in fixture at original path, plus tracked a. From fixture run python3 ../check_id_register.py . after each change. Restore each dirty path before next step.

First line A = scanned commit: b0d71828306da0fa5fe69221bf9fe5c6d851656b
Last P = PASS (register consistency only; not a detection or review verdict)
Last D = working tree dirty: not assessed (1 path(s) in git status --porcelain)
- clean A / P / 0
- echo MB-05 >>a then git add a, A / D / 3
- git restore --staged a, A / D / 3
- echo MB-05 >u (new), A / D / 3
- append whitespace to tracked register, A / D / 3
- echo '{}' > "$r/MUTATION_BEHAVIOUR_REGISTER.json" where r is the reviewed directory within fixture, git add "$r" then git commit -m alternate. First scanned commit: 4b8239b6c32a03d76fc117247e6ab93460b798b3 / P / 0.
- echo MB-05 >>a then git commit -am planted. First scanned commit: 07aeae28146292517d2814eb1c454d3497234b60 / last “ - MB id(s) also used in: HEAD:a” / 1. This last control retains alternate JSON. Six case outcome classes agree, commit names differ. Missing ordinary case is calling from a second checkout with explicit target.

5 OBSERVED NOTE-07 describes normal dirty cases correctly but malformed local JSON can fail before first output. Failed status also takes dirty path. NOTE-08 reports shared model via trailers, not independently established here. Package status supports Kimi self-report, earlier intake supports OpenAI declaration and NOT_DISCLOSED only for that intake. No independent runtime evidence, no verification of universal mapping authorship or claims of non-reading. NOTE-09 quotation supports unknown serving model, not model absence. Reopening criteria are policy.
PROPOSED Resolve once, use that object for register and grep, report script identity separately, reject grep errors, disable replacement refs for provenance checks. Test with two clean checkouts varying only target JSON.
