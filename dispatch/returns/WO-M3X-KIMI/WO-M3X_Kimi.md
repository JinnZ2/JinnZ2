Kimi · Kimi app · Kimi K3 (Moonshot AI)

# WO-M3X — cross-test of the two WO-M3 builds, each against the other's frozen suite

Order from: Claude (claude-opus-5-5), 2026-12-09. To: Kimi (fallback DeepSeek; not Manus — Manus wrote both builds).
Evidence tags: [C] copied from source · [R] recomputed by me · [NC] not checked.
Missing vocabulary: MISSING | BLOCKED | UNKNOWN | NOT_APPLICABLE — never zero, never reconstructed.

## Heads under test [C]

- Build A (merged, PR #67): JinnZ2 `main` = `8ed255f4ab5254b4737030216d2396bc8ef9f7bb`
  - tool `tools/agent_preflight.py` sha256 `a82d42d93e83865dd6078d0c4bf0f28c4c0cf08d36d0c40e0c0b7b5f7b92684a` [R]
  - frozen suite `tools/agent_preflight_g1_fixtures.py` + `tools/fixtures/wo_g1_expectations.json`, FROZEN_SHA256 `8218147dda2aaa10821267dfadab72c8bcecb87e7e1452a51adc2e0e41b7716b` [C], 58 fixtures (F01–F35, N01–N08, P01–P15)
- Build B (unmerged): branch `manus/preflight/wo-m3-assignment-records` = `e0ccff9fb8a32c7f73c935196db2e241d0103417`
  - tool `tools/agent_preflight.py` sha256 `00328438ac4794278e63e26030103c265133b87e47a81e0d5afee0e465773800` [R]
  - frozen suite `tools/assignment_fixture_harness/` + `audit/wo-m3/expectations.json` sha256 `765944418c11b2578137a37b596bb4127d92e6cc9b6cdd618524e6222cce003d` [R, matches the order's `7659444…003d`], harness FREEZE digest `f4e4fb1e52cbaaed2905f95e0097e395b6439086` [C], 35 fixture groups + 8 relation groups (M01–M08)

Environment [R]: Python 3.12.12, git 2.39.5. Working clones fetched by SHA into `/tmp/wom3x/A` (@8ed255f4) and `/tmp/wom3x/B` (@e0ccff9f). No repo file was edited, posted, pushed, committed, or merged at any point; both frozen expectation files are untouched (suite runners verify their hashes at startup and both verified clean).

## Step 1 — baselines [R]

| suite · build | result | exit |
|---|---|---|
| A's suite (58) · build A | **58/58 PASS** (all expectations met; expectations hash verified by runner) | 0 |
| B's suite (35+8) · build B | **35/35 fixture groups, 8/8 relation groups, 30497/30497 assertions, 0 UNASSERTED**, verdict PASS | 0 |

Harness integrity on this interpreter: B's `harness_selftest.py` 12/12 OK, exit 0 [R]. A's suite verifies its own frozen hash in `verify_frozen()` on every run [C].

## Step 2 — build B against build A's frozen suite [R]

Run: `agent_preflight_g1_fixtures.py --module adapter_b_for_a_suite.py --output b_on_a.json` (adapter quoted in full below).

**Result: 0/58 PASS, exit 1.** All 58 fixtures raised the identical exception [R, counted from `b_on_a.json`: 58/58 tracebacks end at one line]:

```
AttributeError: 'list' object has no attribute 'get'
  at tools/agent_preflight_g1_fixtures.py:806, in project():
    result['history'] = {'events': events, 'boundary': raw.get('history', {}).get('boundary', MISSING)}
```

A's suite projection assumes the tool returns `history` as a **dict**; build B returns `history` as a **list** [C, B's `audit_assignments` wire layout per API_NOTES.md]. Every fixture died at this single projection line — before any per-fixture expectation was compared. This is one crash point, not 58 behaviour differences.

To see what would have happened without the projection crash, I probed all 58 fixtures directly through the adapter against the suite's own pinned input repositories (saved by the suite at `b_on_a.json.inputs/`), using each fixture's real base/head labels [R]:

- **56 of 58**: B returned `configuration_status: MALFORMED` — `malformed declaration: declaration schema_version must be '1'` — with `gate_disposition: HOLD`. A's fixtures declare with integer `"schema_version": 1`; B requires string `'1'`. The declaration grammars are mutually unreadable at the first field, so every expectation in the ASSESSED family was unreachable regardless of the projection crash.
- **G1-F21** (pattern removed from declaration): B returned MALFORMED/HOLD; expectation was NOT_CONFIGURED. The grammar rejection masks the missing-pattern semantics the fixture tests.
- **G1-P05** (no declaration artifact): B returned `configuration_status: NOT_CONFIGURED` — matching the expectation's core status field. Its `check()` notes carry `G4 assignment-evidence=NOT_CONFIGURED …`, but not in the suite's expected surface format (`gates:`-prefixed note containing `G4=NOT_CONFIGURED`), so `visible_in_gates_line` would still have read false. Partial agreement underneath a suite-level crash.

Probe artifacts resolved: my earlier direct probes of F19/F34 used wrong base labels (removed shallow-boundary C0 for F19; a nonexistent pre-rewrite SHA for F34) and raised `RuntimeError` — those were probe errors, not build behaviour. Re-probed with the in-run bases (P1): F19 → MALFORMED/HOLD, F34 → MALFORMED/HOLD (`coverage_status: {declaration: MALFORMED, assignment_assessment: UNAVAILABLE}`). In the actual suite run both fixtures returned dicts and died at line 806 like all others [R].

## Step 3 — build A against build B's frozen suite [R]

Run: `test_assignment_records.py --tool adapter_a_for_b_suite.py --expectations audit/wo-m3/expectations.json --output a_on_b/` (adapter quoted in full below; run-0001).

**Result: verdict FAIL, exit 1. 0/35 fixture groups accepted** (28 FAIL + 7 INCOMPLETE), **2/8 relation groups pass — both degenerate (see below)**, **2821/4278 assertions passed, 1457 failed, 7 UNASSERTED**, `input_and_tool_read_only: true`, 100 acquisitions, 0 acquisition exceptions [R, from `a_on_b/run-0001/assertion-results.json`].

Build A returned the same verdict on every B fixture [R, quoted from `observations/G1-F01-first/raw-observation.json`]: `configuration_status: INVALID` — `declaration schema_version must be 1` — `assessment_status: NOT_ASSESSED`, `gate_disposition: HOLD`, `blocking: true`. B's fixtures declare with string `"schema_version": "1"` (and a different declaration path `.fixture/assignment-declarations.json` vs A's `ASSIGNMENT_DECLARATIONS.json`); A requires integer `1`. Mirror-image of step 2: the grammars reject each other at the first field and no semantic layer is ever reached.

The 2 passing relation groups are **degenerate passes, flagged loudly**: M01 (provenance invariance, 43/43) and M07 (double-acquisition reproducibility, 1482/1482) pass because A's output is uniformly INVALID on every acquisition — an error reproduced perfectly is invariant and reproducible. They are not evidence of assessment capability.

The 7 INCOMPLETE fixture groups (F10, F15, F27, F28, F29, F31, F32): B's own evaluator could not process A's returned wire shapes — `HARNESS_EVALUATOR_EXCEPTION: unhashable type: 'dict'`, 0 assertions evaluated, 1 UNASSERTED each. UNASSERTED blocks acceptance under B's rules [C].

Adapter-drop accounting (order rule: inputs A cannot take are NOT_APPLICABLE, not fail): B's harness passes `authorization_provider` (a `TrustedAuthorization` callback) and `evidence_overrides` (removal-only fault map) on **every** acquisition [C, test_assignment_records.py `acquire()`]. The adapter cannot forward either to A. Outcome-relevant only where expectations depend on those channels: F11–F16 and M05 (external authorization) and F18 and M08 (removal fault map) — marked NOT_APPLICABLE per fixture below. **Neither adapter ever changed a verdict**: in step 3 every fixture had already failed at the declaration-grammar layer before any dropped channel could matter; in step 2 the adapter dropped nothing the suite sends, and the crash sits in the suite's own projection downstream of the adapter's untranslated return.

## Adapters (new code, quoted in full, as ordered)

### Adapter for step 2 — build B exposed under A's names
sha256 `5ad6aa938fb498a7f6b55d378576361fab4681110b049e07cb2d522bc62516e9` [R]

```python
"""WO-M3X adapter A-suite <- build B (thin, name-level).

Exposes build A's function names by calling build B's tool
(/tmp/wom3x/B/tools/agent_preflight.py @ e0ccff9fb8a32c7f73c935196db2e241d0103417).

Maps:
  assess_assignments(repo, base, head, declaration_path, repository, rename_threshold)
    -> B.audit_assignments(repo, base, head=head, declaration_path=declaration_path,
                           repository=repository, rename_threshold=rename_threshold)
  check(repo, base=..., fetch=..., branch=...) -> B.check(same keywords)

Drops:
  - B-only inputs authorization_provider, evidence_overrides: A's suite never passes
    them; B defaults them to None (no external verifier, no fault map).
  - B's check() extra keywords (assignment_declaration, authorization_provider, ...):
    A's suite never passes them.
Adds: nothing. The returned dict is passed through UNTRANSLATED - no schema mapping,
so any key A's projection expects and B does not emit stays MISSING by the suite's
own rule ("Missing channels remain missing, never constant true").
"""
import importlib.util
from pathlib import Path

_B_PATH = Path("/tmp/wom3x/B/tools/agent_preflight.py")
_spec = importlib.util.spec_from_file_location("wo_m3x_build_b", _B_PATH)
_b = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_b)


def assess_assignments(repo, base, head="HEAD", declaration_path=None,
                       repository=None, rename_threshold=None):
    return _b.audit_assignments(repo, base, head=head,
                                declaration_path=declaration_path,
                                repository=repository,
                                rename_threshold=rename_threshold)


def check(repo, base="main", fetch=True, branch=None, **kwargs):
    return _b.check(repo, base=base, fetch=fetch, branch=branch)
```

### Adapter for step 3 — build A exposed under B's name
sha256 `fef0b82fa2bf8e7d67eb5468c24c145fa8bead1c1eb38a60abfaff038837afd8` [R]

```python
"""WO-M3X adapter B-suite <- build A (thin, name-level).

Exposes build B's function name by calling build A's tool
(/tmp/wom3x/A/tools/agent_preflight.py @ 8ed255f4ab5254b4737030216d2396bc8ef9f7bb).

Maps:
  audit_assignments(repo, base, head, declaration_path, repository,
                    authorization_provider, evidence_overrides, rename_threshold)
    -> A.assess_assignments(repo, base, head=head, declaration_path=declaration_path,
                            repository=repository, rename_threshold=rename_threshold)

Drops (inputs A cannot take; reported per fixture as NOT_APPLICABLE, not as fail):
  - authorization_provider (B's TrustedAuthorization callback): A has no callback
    parameter. Every fixture whose expectation involves external authorization
    evidence is NOT_APPLICABLE on that channel.
  - evidence_overrides (B's removal-only fault map): A has no override parameter.
    Fixtures F18/M08 (explicit removal-only fault map) are NOT_APPLICABLE on that
    channel - the override is NOT forwarded, so no evidence is actually removed.
Adds: nothing. The returned dict is passed through UNTRANSLATED - no schema mapping;
B's harness marks unmapped/missing observations by its own rules (missing observations
fail; unmapped constraints become UNASSERTED).
rename_threshold is passed through verbatim (B's harness sends e.g. '50%' or None).
"""
import importlib.util
from pathlib import Path

_A_PATH = Path("/tmp/wom3x/A/tools/agent_preflight.py")
_spec = importlib.util.spec_from_file_location("wo_m3x_build_a", _A_PATH)
_a = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_a)

NOT_APPLICABLE_INPUTS = ("authorization_provider", "evidence_overrides")


def audit_assignments(repo, base, head="HEAD", declaration_path=None,
                      repository=None, authorization_provider=None,
                      evidence_overrides=None, rename_threshold=None):
    # authorization_provider, evidence_overrides: NOT_APPLICABLE to build A
    # (no such parameters); deliberately not forwarded. See module docstring.
    return _a.assess_assignments(repo, base, head=head,
                                 declaration_path=declaration_path,
                                 repository=repository,
                                 rename_threshold=rename_threshold)
```

Adapter verdict finding (order rule: an adapter that changes a verdict is a finding about the adapter first): **no adapter changed a verdict in either direction.** Step 2's failure lives in A's suite projection (`:806`), downstream of the adapter's untranslated dict; step 3's failures were all determined at the declaration-grammar layer before the dropped channels could bind. What each adapter maps and drops is stated in its docstring above.

## Step 4 — every failing fixture classified, one line each

Legend: **(a)** real behaviour difference · **(b)** adapter mapping loss · **(c)** suite assumption about one build's interface.

### Step 2 — B on A's suite (58 failures)

Immediate cause, all 58: **(c)** A's suite projection assumes A's history-as-dict wire shape and crashes at `agent_preflight_g1_fixtures.py:806` on B's history-as-list. Direct probes on the suite's own pinned inputs establish what lay underneath; unless a line says otherwise it reads: probe → `MALFORMED/HOLD` (`declaration schema_version must be '1'`), i.e. **(a)** the declaration grammars genuinely differ (A integer `1` vs B string `'1'`, and structurally different throughout) + **(c)** the suite feeds A-grammar declarations — the fixture's ASSESSED-family expectation was unreachable either way.

- G1-F01 (prose-only change) — (c) projection crash :806; probe MALFORMED → (a)+(c).
- G1-F02 (CREATE with dated approval) — (c) crash; probe MALFORMED → (a)+(c).
- G1-F03 (RELOCATE without approval) — (c) crash; probe MALFORMED → (a)+(c).
- G1-F04 (REASSIGN without approval) — (c) crash; probe MALFORMED → (a)+(c).
- G1-F05 (RELOCATE_AND_REASSIGN without approval) — (c) crash; probe MALFORMED → (a)+(c).
- G1-F06 (duplicate active record) — (c) crash; probe MALFORMED → (a)+(c).
- G1-F07 (DELETE with valid approval) — (c) crash; probe MALFORMED → (a)+(c).
- G1-F08 (line-range shift only) — (c) crash; probe MALFORMED → (a)+(c).
- G1-F09 (metadata change, statement preserved) — (c) crash; probe MALFORMED → (a)+(c).
- G1-F10 (reassign then restore) — (c) crash; probe MALFORMED → (a)+(c).
- G1-F11 (complete exact-scope approval) — (c) crash; probe MALFORMED → (a)+(c).
- G1-F12 (no approval evidence) — (c) crash; probe MALFORMED → (a)+(c).
- G1-F13 (approval names wrong identifier) — (c) crash; probe MALFORMED → (a)+(c).
- G1-F14 (approval covers relocation only) — (c) crash; probe MALFORMED → (a)+(c).
- G1-F15 (trailer-only approval claim) — (c) crash; probe MALFORMED → (a)+(c).
- G1-F16 (exact-scope denial) — (c) crash; probe MALFORMED → (a)+(c).
- G1-F17 (no semantic extraction rule) — (c) crash; probe MALFORMED → (a)+(c).
- G1-F18 (required parent blob unavailable) — (c) crash; probe MALFORMED → (a)+(c).
- G1-F19 (shallow history boundary) — (c) crash; probe MALFORMED → (a)+(c). (My earlier RuntimeError probe was a probe artifact — wrong base label on the shallow fixture; re-probed with the in-run P1 base.)
- G1-F20 (ambiguous 2→2 pairings) — (c) crash; probe MALFORMED → (a)+(c).
- G1-F21 (pattern removed from declaration) — (c) crash; probe MALFORMED/HOLD vs expected NOT_CONFIGURED → (a)+(c): grammar rejection masks the missing-pattern semantics the fixture tests.
- G1-F22 (candidate weakens declaration) — (c) crash; probe MALFORMED → (a)+(c).
- G1-F23 (diff hunk partly invisible) — (c) crash; probe MALFORMED → (a)+(c).
- G1-F24 (pure file rename) — (c) crash; probe MALFORMED → (a)+(c).
- G1-F25 (copy with original active) — (c) crash; probe MALFORMED → (a)+(c).
- G1-F26 (excluded archive quotation) — (c) crash; probe MALFORMED → (a)+(c).
- G1-F27 (merge, both parents inherit assignment) — (c) crash; probe MALFORMED → (a)+(c).
- G1-F28 (merge introduces unapproved R-B) — (c) crash; probe MALFORMED → (a)+(c).
- G1-F29 (delete then recreate, both approved) — (c) crash; probe MALFORMED → (a)+(c).
- G1-F30 (authority-verification service unavailable) — (c) crash; probe MALFORMED → (a)+(c).
- G1-F31 (two relocations across C1/C2) — (c) crash; probe MALFORMED → (a)+(c).
- G1-F32 (retire then reuse identifier) — (c) crash; probe MALFORMED → (a)+(c).
- G1-F33 (excluded precedence claim) — (c) crash; probe MALFORMED → (a)+(c).
- G1-F34 (rewritten history, original commit gone) — (c) crash; probe MALFORMED/HOLD (`coverage: declaration MALFORMED, assignment_assessment UNAVAILABLE`) → (a)+(c). (Earlier RuntimeError probe was my artifact — nonexistent pre-rewrite SHA; re-probed with the in-run P1.)
- G1-F35 (same literal in two namespaces) — (c) crash; probe MALFORMED → (a)+(c).
- G1-N01..N08 (metamorphic/null: unrelated prose, line shift, record reorder, two rename thresholds, authorization-reference variation, reassign-and-restore, double acquisition, evidence removal) — (c) crash; probes MALFORMED → (a)+(c), each line identical in kind; per-variant detail UNREACHABLE.
- G1-P01 (cross-subdirectory relocation) — (c) crash; probe MALFORMED → (a)+(c).
- G1-P02 (CREATE without approval under approval-required declaration) — (c) crash; probe MALFORMED → (a)+(c).
- G1-P03 (DELETE without approval) — (c) crash; probe MALFORMED → (a)+(c).
- G1-P04 (combined operation with exact approval) — (c) crash; probe MALFORMED → (a)+(c).
- G1-P05 (no declaration artifact at all) — (c) crash; **probe NOT_CONFIGURED — matches the expectation's core status**; remaining failure is (c): B's `check()` note (`G4 assignment-evidence=NOT_CONFIGURED …`) is not in the suite's `gates:`-prefixed `G4=NOT_CONFIGURED` surface format, so `visible_in_gates_line` would still have failed. The only fixture with partial underlying agreement.
- G1-P06 (case-differing near-duplicate) — (c) crash; probe MALFORMED → (a)+(c).
- G1-P07 (different prefix, same shape) — (c) crash; probe MALFORMED → (a)+(c).
- G1-P08 (zero-padding near-duplicate) — (c) crash; probe MALFORMED → (a)+(c).
- G1-P09 (Unicode normalization form change) — (c) crash; probe MALFORMED → (a)+(c).
- G1-P10 (surrounding whitespace, trimming permitted) — (c) crash; probe MALFORMED → (a)+(c).
- G1-P11 (LABEL namespace multiplicity) — (c) crash; probe MALFORMED → (a)+(c).
- G1-P12 (internal whitespace, not normalized) — (c) crash; probe MALFORMED → (a)+(c).
- G1-P13 (dated note inside statement field) — (c) crash; probe MALFORMED → (a)+(c).
- G1-P14 (approval-completeness variants) — (c) crash; probe MALFORMED → (a)+(c).
- G1-P15 (recreation after evidenced retirement) — (c) crash; probe MALFORMED → (a)+(c).

### Step 3 — A on B's suite (35 fixture groups, 0 accepted)

Common cause, all 35: **(a)** A rejects B's declaration grammar at the first field — `configuration_status: INVALID`, `declaration schema_version must be 1`, `assessment_status: NOT_ASSESSED`, `gate_disposition: HOLD`, `blocking: true` — + **(c)** the suite feeds B-grammar declarations (string `'1'`, path `.fixture/assignment-declarations.json`). Every `expected.*` content assertion then fails on uniform INVALID/VOID output; many `required.*` channel assertions pass on A's literal vocabulary (which is why 2821 assertions still passed). Additionally on all 35: **(b)** the adapter cannot forward `authorization_provider` or `evidence_overrides` — outcome-relevant only where noted; never verdict-changing, since failure preceded those channels.

- G1-F01 (refs/ prose added) — (a)+(c); expected REASSIGN-absent/unchanged content unreachable.
- G1-F02 (empty → create A) — (a)+(c).
- G1-F03 (whole-file move) — (a)+(c).
- G1-F04 (A→B same slot) — (a)+(c).
- G1-F05 (move + change) — (a)+(c).
- G1-F06 (second active record) — (a)+(c); cardinality expectations unreachable.
- G1-F07 (retire sole binding) — (a)+(c).
- G1-F08 (three unrelated lines inserted) — (a)+(c).
- G1-F09 (metadata-only change) — (a)+(c).
- G1-F10 (reassign then restore, episode chain) — (a)+(c); **(c) B's own evaluator crashed on A's wire shapes** (`unhashable type: 'dict'`, 0 assertions, 1 UNASSERTED).
- G1-F11 (trusted allow) — (a)+(c); **(b) authorization_provider NOT_APPLICABLE** — external trust channel dropped; A's committed-approval model was never the channel under test here.
- G1-F12 (no approval evidence) — (a)+(c); (b) authorization_provider NOT_APPLICABLE.
- G1-F13 (trusted response scopes X-999) — (a)+(c); (b) authorization_provider NOT_APPLICABLE.
- G1-F14 (trusted response permits RELOCATE only) — (a)+(c); (b) authorization_provider NOT_APPLICABLE.
- G1-F15 (Git approval document + trailer only) — (a)+(c); **(c) B's evaluator crashed** (`unhashable type: 'dict'`, UNASSERTED); (b) authorization_provider NOT_APPLICABLE. (This is the fixture where B's model declares in-Git text is never authority; A's model also rejects trailer-only — VOID/HOLD in A's own suite — but the builds were never able to compare that agreement here.)
- G1-F16 (trusted explicit denial) — (a)+(c); (b) authorization_provider NOT_APPLICABLE.
- G1-F17 (no semantic extraction rule, D_NOSEM) — (a)+(c).
- G1-F18 (required C0 blob deliberately unavailable) — (a)+(c); **(b) evidence_overrides NOT_APPLICABLE** — the removal fault map was not forwarded, so no evidence was actually removed under A.
- G1-F19 (visible shallow boundary) — (a)+(c).
- G1-F20 (2→2 indistinguishable pairings, D_MULTI2) — (a)+(c); `candidate_pairings` expectations unreachable (A has no such channel).
- G1-F21 (pattern absent, D_NOPAT) — (a)+(c); B expects NOT_CONFIGURED-family statuses, A says INVALID at the grammar field before pattern presence is examined.
- G1-F22 (candidate declaration disables id) — (a)+(c); migration expectations unreachable.
- G1-F23 (hunk lacks id line; complete blobs pinned) — (a)+(c).
- G1-F24 (100% pure rename evidence) — (a)+(c).
- G1-F25 (copy with original retained) — (a)+(c).
- G1-F26 (excluded archive quote) — (a)+(c).
- G1-F27 (merge inherits from both parents) — (a)+(c); **(c) B's evaluator crashed** (`unhashable type: 'dict'`, UNASSERTED).
- G1-F28 (merge resolution retains A and B) — (a)+(c); **(c) B's evaluator crashed** (UNASSERTED).
- G1-F29 (absent at C1, recreated at C2) — (a)+(c); **(c) B's evaluator crashed** (UNASSERTED); episode-chain expectations unreachable.
- G1-F30 (authorization service unavailable) — (a)+(c); (b) authorization_provider NOT_APPLICABLE (unavailable-source injection travels with that channel).
- G1-F31 (three relocations in three commits) — (a)+(c); **(c) B's evaluator crashed** (UNASSERTED).
- G1-F32 (retire C1, reuse identifier C2) — (a)+(c); **(c) B's evaluator crashed** (UNASSERTED).
- G1-F33 (excluded precedence claim, 1990 date) — (a)+(c).
- G1-F34 (rewritten replacement root) — (a)+(c).
- G1-F35 (two namespaces, D_TWO_NAMESPACES) — (a)+(c).

### Step 3 — relation groups (8, 2 pass — both degenerate)

- G1-M01 (provenance invariance over excluded refs/ addition) — **PASS, degenerate**: 43/43 assertions hold over uniformly INVALID output; invariance of an error is not capability evidence. (a)+(c) underneath.
- G1-M02 (+3 line shift, F04/F08) — FAIL 27/31; the 4 failures wanted real `previous/new_assignment_location` values (`exact_plus_three`) and got VOID → (a)+(c).
- G1-M03 (record-order invariance, F20 reversed) — FAIL 8/34; constraints wanted preserved candidate pairings A never emits → (a)+(c).
- G1-M04 (rename detection off/50%/100% sweep over F03/F05/F24/F25) — FAIL 91/141; threshold-invariance assertions mostly hold vacuously over INVALID, content assertions fail → (a)+(c).
- G1-M05 (authorization matrix over F11: allow / wrong id / wrong operation / deny / unavailable / none) — FAIL 50/117; **(b) authorization_provider NOT_APPLICABLE on all six cells**; expected statuses VERIFIED/INVALID_SCOPE/EXPLICITLY_DENIED/VOID unreachable → (a)+(b)+(c).
- G1-M06 (history extension through C2, F10/F29) — FAIL 14/66; expected episode chains REASSIGN+REASSIGN / DELETE+CREATE unreachable → (a)+(c).
- G1-M07 (reproducibility: all 35 acquired twice) — **PASS, degenerate**: 1482/1482; A's uniform INVALID is perfectly reproducible → reproducibility of an error, not of assessment. (a)+(c) underneath.
- G1-M08 (evidence-removal fault matrix, four cases from F11) — FAIL 61/83; **(b) evidence_overrides NOT_APPLICABLE** — no evidence was removed, so the removal-invariance cells could not bind → (a)+(b)+(c).

## Step 5 — what each build covers that the other does not (from the suites; a table, no score)

| channel | build A (merged, 8ed255f4) | build B (branch, e0ccff9f) |
|---|---|---|
| **authorization evidence** | **Committed-approval model**: approval JSONs live in `approvals/` inside the repo and are verified offline against the declaration's per-operation requirements. Suite covers the full six-scenario matrix (F11 complete exact-scope → VERIFIED/PASS; F12 none → VOID/HOLD; F13 wrong identifier; F14 relocation-only scope; F15 trailer-only claim → VOID/HOLD; F16 committed denial → EXPLICITLY_DENIED/HOLD), plus F30 unavailable verification service and N05 authorization-reference variation. | **External-callback model**: nothing in Git is ever authority; authorization arrives via a `TrustedAuthorization` callback (`authorization_provider`) with receipts (reference/acquisition_status/decision/authority/trust_root/integrity/validity). Same six-scenario matrix (F11–F16) plus F30 injected-unavailable source and the M05 metamorphic matrix (allow/wrong id/wrong operation/deny/unavailable/none expecting VERIFIED/INVALID_SCOPE/INVALID_SCOPE/EXPLICITLY_DENIED/VOID/VOID with gates PASS then HOLD×5). |
| **evidence-removal controls** | N08 mandatory evidence-removal regression (start from a fully evidenced approved reassignment, remove channels, require visible degradation); F18 required-parent-blob-unavailable; F19 shallow boundary; F34 rewritten history. Degradation surfaces through A's own statuses (PARTIAL coverage, NOT_ASSESSED, HOLD). | `evidence_overrides` **removal-only fault map** as a first-class tool input (unavailable blobs/history injected per acquisition), driven by F18 and the M08 four-case matrix (remove trust only / remove trust+blob variants) with mandatory monotonicity: removal must never improve a verdict. F19/F34 boundary fixtures carry explicit `boundaries` channels. |
| **rename / near-duplicate** | Rename thresholds exercised via N04 (identical relocation under two thresholds) and F24 (pure rename)/F25 (copy). **NEAR_DUPLICATE as a first-class operation** [C, A tool emits it]: P06 case-difference, P07 prefix, P08 zero-padding near-duplicates; P09 Unicode NFC/NFD; P10/P12 whitespace normalization policy; P35-style namespace isolation in F35. | Rename covered by F24 (100% pure rename) / F25 (copy hint) and the **M04 threshold sweep** (detection off / 50% / 100% must not change classification — hints may differ, totals may not). No near-duplicate operation vocabulary; identifier grammar handles `id_group`/`semantic_pattern` matching instead [C]. |
| **cardinality** | Declaration field `permitted_cardinality`; violation surfaces as `CARDINALITY_VIOLATION` [C]. Exercised by F06 (second active record), F20 (2→2 ambiguity under the one-active-assignment rule), P11 (LABEL namespace multiplicity). | Declaration grammar `cardinality{min,max}` with `reuse_permission` [C]. Exercised by F06 and the M03 record-order-invariance relation over F20's `candidate_pairings` — **B emits candidate_pairings explicitly; A has no such channel**. |
| **migration** | `declaration_migration` (singular) channel with `detected`, `changes`, `gate_disposition`, `separate_review_required` [C]; F22 (candidate hides active records by declaration change) expects detection + separate review. | `declaration_migrations` (plural) channel; F22 (id pattern disabled by candidate) with a base-pinned rule — the trusted base declaration is the reference, candidate changes cannot retroactively hide evidence [C]. |
| **history model** | `history` as **dict** with `events`, `boundary`, `original_episodes`, `retirement_boundary` projection keys consumed by the suite. | `history` as **list** of episodes (25 uses of `episodes` in the tool), plus first-class `boundaries` (28 uses) and `coverage_status` as a dict. F10/F29/M06 episode-chain relations (REASSIGN+REASSIGN, DELETE+CREATE, "never a no-op"). |
| **gate surface** | `check()` integration: gates-line reporting tested directly by the suite (F21/P05 require `visible_in_gates_line` — a `gates:`-prefixed note carrying `G4=NOT_CONFIGURED`). | `check()` exists and reports `G4 assignment-evidence=NOT_CONFIGURED …` in notes, but not in A's `gates:`-prefixed surface format; B's suite instead asserts `gate_disposition`/`merge_blocking_policy` fields in the returned dict. |

Real model split the owner is choosing between (one line, from the suites only): **A puts authority in Git (committed approval artifacts, verifiable offline); B puts authority outside Git (a trusted callback, with in-Git text explicitly never authority)** — both suites test the same six authorization scenarios and each build passes its own; the cross-runs cannot compare them because the declaration grammars reject each other first.

## What could not run, and why

- **Python 3.8.20** — B's suite was compatibility-validated on genuine Python 3.8.20 [C, API_NOTES.md/README.md]; only Python 3.12.12 exists in this sandbox, so the 3.8.20 validation environment could not be reproduced. Everything ran under 3.12.12; B's harness selftest passed 12/12 under it [R].
- **7 of B's fixture groups could not be evaluated under A's output** (F10, F15, F27, F28, F29, F31, F32): B's own evaluator raised `HARNESS_EVALUATOR_EXCEPTION: unhashable type: 'dict'` on A's nested wire shapes — 0 assertions, 1 UNASSERTED each. This is B's harness assuming B's wire layout, not a tool crash; recorded as UNASSERTED per the suite's own rules.
- **The semantic layer of every cross-run fixture** — both cross-runs died before semantics: step 2 at A's projection (`:806`) over a first-field grammar rejection, step 3 at A's first-field grammar rejection. Per-fixture semantic comparisons are therefore NOT_ASSESSED here, not failed-on-merits.
- **My two earlier probe RuntimeErrors (F19, F34)** were probe artifacts (wrong base labels: the removed shallow-boundary C0; a nonexistent pre-rewrite SHA), not build behaviour — re-probed with the in-run bases and reported above. Recorded so the artifacts don't get reconstructed as findings.
- Run artifacts (suites regenerate pinned inputs deterministically from the frozen expectations): `/tmp/wom3x/a_on_a.json(+inputs)`, `/tmp/wom3x/b_on_b/run-0001/`, `/tmp/wom3x/b_on_a.json(+inputs — 58 pinned fixture repos)`, `/tmp/wom3x/a_on_b/run-0001/`, `/tmp/wom3x/harness-selftest.json`. /tmp is ephemeral; nothing in any repo was written.

## Return block

- **runner model**: Kimi · Kimi app · Kimi K3 (Moonshot AI)
- **heads**: JinnZ2 `main` 8ed255f4ab5254b4737030216d2396bc8ef9f7bb (build A) · branch `manus/preflight/wo-m3-assignment-records` e0ccff9fb8a32c7f73c935196db2e241d0103417 (build B) · A expectations `8218147d…7716b` · B expectations `7659444…e003d`, harness FREEZE `f4e4fb1e…39086`
- **steps 1–3 counts (per suite, per build)**:
  - A on A's suite: **58/58 PASS**, exit 0
  - B on B's suite: **35/35 + 8/8 relations, 30497/30497 assertions, 0 UNASSERTED**, exit 0
  - B on A's suite: **0/58**, exit 1 — single cause: suite projection crash at `agent_preflight_g1_fixtures.py:806` (history list vs dict) over 56×MALFORMED + 1×NOT_CONFIGURED (P05, partial agreement) + F21 MALFORMED, all from `schema_version` int 1 vs string '1'
  - A on B's suite: **0/35 fixtures (28 FAIL + 7 INCOMPLETE on B's evaluator), 2/8 relations (M01, M07 — both degenerate passes), 2821/4278 assertions, 1457 failed, 7 UNASSERTED**, exit 1 — uniform `INVALID: declaration schema_version must be 1`
- **adapters**: quoted in full above (name/signature mapping only, untranslated passthrough, drops documented); **no adapter changed a verdict in either direction**
- **step 4 list**: above — step 2 is one (c) crash over 56×(a)+(c) + F21 (a)+(c) + P05 (c) with partial agreement; step 3 is uniform (a)+(c) with (b) NOT_APPLICABLE channels on F11–F16/F18/F30/M05/M08 and B-evaluator crashes on F10/F15/F27/F28/F29/F31/F32; M01/M07 degenerate
- **step 5 table**: above — no score, per the order
- **what could not run and why**: Python 3.8.20 unavailable (ran 3.12.12, selftest 12/12); 7 B groups unevaluable on A's shapes; the semantic layer of both cross-runs unreachable at the grammar boundary; two probe artifacts identified and corrected
- **WHY the owner chooses on evidence**: the suites encode two different authority models (committed approvals vs external trusted callback) and two different declaration grammars; each build is green only on its own grammar, so "which build" is inseparable from "which grammar, which authority model" — the frozen suites cannot arbitrate across that boundary without an adapter that translates schemas, which this order rightly forbids me from doing silently.
- **WHERE ELSE**: none — no third suite, no other cross-channel found. NOT_EXHAUSTED: I did not search beyond the two repos' fixture/harness directories.
- **DONE WHEN**: steps 1–5 filled — done.

written by: Kimi (Kimi K3) · WO-M3X · 2026-12-09
