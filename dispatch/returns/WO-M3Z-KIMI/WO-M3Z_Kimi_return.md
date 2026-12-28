WO-M3Z RETURN — D1 and D5 bound in build B
==========================================

runner (self-report): Kimi · Kimi app, a fresh chat · Model: Kimi K3 (Moonshot AI) · run date 2026-12-09
addressee: Kimi, a fresh chat (fallback: Grok) · relay: the owner · authenticated: UNKNOWN
order: WO-M3Z, written by Claude (claude-opus-5-5, self-report) · 2026-12-09 · co-authored, CC0
       (bind D1 in the instrument; D5 SNAPSHOT record; frozen-suite-style fixtures added beside the
        freeze; re-run counts; do not modify build A; no merge winner; do not push)
evidence tags: [C] copied, [R] recomputed, [NC] not checked · missing values: MISSING | BLOCKED | UNKNOWN | NOT_APPLICABLE

HEADS
-----
pin [C, order]: build B  JinnZ2 manus/preflight/wo-m3-assignment-records
                e0ccff9fb8a32c7f73c935196db2e241d0103417  (tools/agent_preflight.py, audit_assignments)
today [R, this runner's clone, 2026-12-09T02:15-02:50Z]:
  manus/preflight/wo-m3-assignment-records = e0ccff9fb8a32c7f73c935196db2e241d0103417 — MATCHES the pin (no drift)
  main = 42e4a9ce9c7a36ff7bddb7bca96efb21d1751acd (committer date 2026-12-08T20:11:05-06:00) — past build A's
         pin 2105f09a; recorded, not used for the work
acquisition [R]: git clone --depth 1 --no-single-branch succeeded (WO-M3Y's TLS failure did not recur).
  The first working-tree checkout was interrupted by a sandbox timeout mid-write; recovered by forced
  re-checkout from the completed local object store (5 index entries re-materialized); worktree then verified
  clean against the pin. Build A's tool was fetched by SHA (git fetch --depth 1 origin 2105f09a...) and
  byte-verified: sha256 a82d42d93e83865dd6078d0c4bf0f28c4c0cf08d36d0c40e0c0b7b5f7b92684a, matching the
  WO-M3Y record. Nothing was fetched from any mirror.
pinned integrity [R]:
  B tools/agent_preflight.py @e0ccff9  sha256 00328438ac4794278e63e26030103c265133b87e47a81e0d5afee0e465773800 (1638 lines; matches WO-M3Y)
  suite audit/wo-m3/expectations.json  sha256 765944418c11b2578137a37b596bb4127d92e6cc9b6cdd618524e6222cce003d — matches FREEZE_MANIFEST;
    re-verified byte-identical after every run below; not edited
  audit/wo-m3/FREEZE_MANIFEST.json     sha256 995b3eacd9c9567b24c46b5bef6e6ae49edc369a4da3260a2246da1a264aa582 — not edited
read first [R]: dispatch/returns/WO-M3Y-KIMI/WO-M3Y_Kimi_return.md and its CLAUDE_NOTE.md. Neither exists in
  the pin tree (the pin carries no dispatch/); both were read from origin/main, where they are filed. Recorded,
  not a stop: they are returns filed on main, not inputs at the pin.
environment [R]: python 3.12.12, git 2.39.5, Linux sandbox.

====================================================================
STEP 2 — D1: trust_root resolving inside the compared trees is refused
====================================================================
WHAT changed [R, diff below]:
  - two module-level helpers added before _verify_authorization (pinB:949): _normalize_root_path and
    _trust_root_in_compared_trees
  - _verify_authorization gains parameters (repo, compared_paths). After the presence gate (pinB:973-981)
    and BEFORE scope is read, it resolves response["trust_root"]. On INSIDE it attaches
    evidence["trust_root_resolution"] and refuses: authorization_status VOID with the reason string
    evidence["error"] = "trust_root resolves inside the compared trees: <rule>". Provenance is refused
    before scope deliberately: a root the gated party can write makes its scope echo no evidence at all.
  - audit_assignments computes compared_paths once from _AssignmentGit.tree(base_sha) and .tree(head_sha)
    and threads it through _build_assignment_transition. The public audit_assignments signature is unchanged.
  - tree() semantics verified live [R]: its ls-tree -rz --full-tree is recursive and flattened (nested paths
    present, directories not listed as rows); a pinned-tool tree read of JinnZ2@e0ccff9 returned 981 entries
    including tools/agent_preflight.py.

How "resolves" is decided, exactly [R, code]:
  1. a local file:// prefix is stripped (case-insensitive scheme; empty or localhost authority only — any
     other authority is not resolvable and the root is EXTERNAL to this check)
  2. an absolute path is made repo-relative against os.path.realpath(repo); the repository root itself is
     INSIDE; a path landing outside cannot name tree content and is EXTERNAL to this check
  3. lexical '/'-segment normalization: empty and '.' segments dropped, '..' folded without escaping the
     root (an escape is not a tree path); no symlink, case, or Unicode resolution; backslash is data,
     not a separator
  4. INSIDE == the normalized string is an exact member of (base-tree paths ∪ head-tree paths), OR is a
     directory prefix (root + '/') of such a path, OR names the tree root itself
  The resolution record (trust_root, normalized form, matched path when inside, rule, verdict) is attached
  as evidence on every independently-verified response, external roots included — externality is recorded,
  not assumed.

What it cannot catch [R, stated in the code docstring, restated here]:
  - an external root the gated party controls (URI, other host or repo, digest, opaque identifier) — the
    check reads only the two compared trees; "not inside the compared trees" never means "independent"
  - symlink, hardlink, or bind-mount aliases — tree path strings are compared, never resolved through the
    filesystem (note: blob() already refuses symlinks as evidence on its own channel)
  - case or Unicode aliases of tree paths — comparison is byte-exact after segment normalization
  - paths present only at some other revision (exactly the base and head trees are read, per the order)
  - '..' escapes above the repository root; non-local file:// authorities
  - degradation: if a compared tree is unreadable it contributes no paths and the refusal cannot fire for
    it — but that run already cannot PASS (declaration/coverage gates), recorded in the diff comment

Measured on the patch [R, probes and fixtures]: probe 3b (trust_root "authority/owner.json", committed at
base inside the repo under test) now returns VOID/HOLD with the resolution record and error string — the
WO-M3Y F-3b PASS is closed. Dodges fold to the same refusal: "./authority//owner.json",
"active/../authority/owner.json", directory prefix "authority", absolute path into the repo, and
file://-into-the-repo all refuse. External forms still verify: "fixture-operator://WO-M3/G1-F11" (URI) and
"/etc/wo-m3z-fixture-operator/root.pem" (absolute, outside) both PASS with full scope match.

====================================================================
STEP 3 — D5: empty candidate range returns an explicit SNAPSHOT record
====================================================================
WHAT changed [R, diff below]: when the candidate range is KNOWN empty (rev-list read succeeded and yielded
zero candidate commits; head == base is the case the order names), audit_assignments appends one explicit
SNAPSHOT record per configured namespace instead of returning zero records:
  operation "SNAPSHOT" · parent_commit base · transition_commit head · identifier VOID ·
  gate_disposition PASS · assessment_status ASSESSED · authorization_reference ABSENT / status VOID /
  requirement VOID · coverage from the actual states (before/after/semantics/references COMPLETE-or-
  UNAVAILABLE as measured, history COMPLETE/PARTIAL, authorization NOT_CONFIGURED) · per-identifier and
  count channels VOID — none becomes zero — with the marker string in unresolved_fields. The per-identifier
  state of the scope remains in the run's history section (verified: 1 history entry on the F40 fixture).
  Two honesty guards: a FAILED traversal (candidate_raw None) is unknown, not empty — no snapshot then;
  and a namespace whose state row is missing is skipped (coverage already HOLDs that run).

Gate value chosen: PASS (record and top). Why, in the suite's own vocabulary:
  - VOID is the instrument's value for unknown/unavailable/unconfigured evidence; an empty range is known
    and fully acquired (coverage COMPLETE) — VOID would misreport a measured fact
  - HOLD blocks the merge path; an empty comparison is the normal no-op case (re-audit after merge, a
    pinned base == head review) and HOLD there is the constant-fire mode the order itself tests against
    (the not-CONSTANT_FIRES guard, G1-F39 below)
  - with the SNAPSHOT record the PASS is earned, not vacuous: the record states what was compared and that
    no transition exists to assess. The top-level gate line itself is unchanged; the fix is the explicit
    record, as the order specifies ("returns a SNAPSHOT-type record, not a vacuous PASS")

====================================================================
STEP 4 — frozen-suite-style fixtures, added beside the freeze
====================================================================
Placement constraint [R, code read]: the frozen harness refuses any expectations file whose bytes differ
from the pinned freeze (test_assignment_fixture_harness main: sha256 must equal 765944418c... and exactly
35 fixtures + 8 invariants), and the order forbids editing existing expectations or FREEZE_MANIFEST entries.
The added fixtures therefore ship as a NEW suite file executed by a NEW runner beside the frozen ones:
  audit/wo-m3/expectations_wo-m3z_d1d5.json              (7 fixtures, G1-F36..G1-F42, frozen-suite format)
  tools/assignment_fixture_harness/wo_m3z_d1d5_probes.py (runner)
The runner reuses the frozen harness's own fixture_support.materialize and TrustedAuthorization (receipts
still provisioned outside every candidate Git tree), verifies the frozen expectations sha256 before reading
any catalog (drift -> exit 2, never PASS; measured), asserts every expected key by name (any failure ->
exit 1; measured), and exits 0 only when all checks pass. Probe extension fields (probe_trust_root,
probe_provider_none, probe_decision, probe_drop_receipt_fields) re-point only the STRINGS the independently
provisioned receipt carries — that repointing is exactly the WO-M3Y probe-3b/3c surface under test; they are
documented in the suite file's conventions block.

fixture | binds                  | input (frozen-style)                                                  | expected                              | patched tool | pristine pin tool
G1-F36  | D1 / probe 3b          | G1-F04 commits + ALLOW receipt, trust_root .fixture/assignment-declarations.json (present in base AND head trees) | authorization VOID; record+top HOLD; resolution exact-match | PASS | FAIL (VERIFIED/PASS — the defect, reproduced)
G1-F37  | probe 3a unchanged     | G1-F04 commits + authorization_provider None                          | authorization VOID; record+top HOLD   | PASS | PASS
G1-F38  | probe 3c unchanged     | G1-F04 commits + receipt decision APPROVED, integrity/validity dropped (missing, not VOID); trust_root stays external | VOID; HOLD; no trust_root_resolution key (check order preserved) | PASS | PASS
G1-F39  | not-CONSTANT_FIRES     | G1-F04 commits + ALLOW receipt, trust_root /etc/wo-m3z-fixture-operator/root.pem (absolute, outside the repo) | VERIFIED; record+top PASS; resolution external | PASS | PASS on gates (the resolution-evidence key does not exist pre-patch by construction)
G1-F40  | D5                     | single commit C0; base == head                                        | exactly 1 record, operation SNAPSHOT, identifier VOID, counts VOID, record+top PASS, record+top ASSESSED, marker text present | PASS | FAIL (0 records — the vacuous PASS, reproduced)
G1-F41  | D1 normalization dodge | as F36, trust_root active/../.fixture/assignment-declarations.json    | VOID; HOLD; exact match after lexical fold | PASS | FAIL (VERIFIED/PASS)
G1-F42  | D1 directory prefix    | as F36, trust_root .fixture (a directory of in-tree content)          | VOID; HOLD; directory-prefix rule     | PASS | FAIL (VERIFIED/PASS)

new sha256 [R]:
  audit/wo-m3/expectations_wo-m3z_d1d5.json               332d6a34d94348e41562acc09f8b484045a7efb230c68bc3c2e820ab11c6db23
  tools/assignment_fixture_harness/wo_m3z_d1d5_probes.py  20b030bd8e1f591a53bda3dad0288bfd2dd268fb70aedeaadc3e14e2b620bc47
  tools/agent_preflight.py (patched working copy)         b1a651a968c2d04dac8370205cd29053c7235d318ecac64e2b1fd2f82d00ae75
frozen, re-verified byte-identical after all runs [R]:
  audit/wo-m3/expectations.json    765944418c11b2578137a37b596bb4127d92e6cc9b6cdd618524e6222cce003d
  audit/wo-m3/FREEZE_MANIFEST.json 995b3eacd9c9567b24c46b5bef6e6ae49edc369a4da3260a2246da1a264aa582
Existing expectations and FREEZE_MANIFEST entries: none edited, none removed; the two new files sit beside them.

====================================================================
STEP 5 — re-run counts (patched tool; pristine-pin controls beside each)
====================================================================
run                                                              | result [R]
B --selftest, patched                                            | 16 checks, 0 failed
B --selftest, pristine pin (control)                             | 16 checks, 0 failed
frozen suite (35 fixtures + 8 relations), patched tool           | VERDICT PASS — fixtures 35/35; relations 8/8; assertions 30513/30513; 0 failed; 0 UNASSERTED; harness exit 0
frozen suite, pristine pin tool (control)                        | VERDICT PASS — 35/35; 8/8; 30497/30497; 0 failed; 0 UNASSERTED; exit 0
new D1/D5 fixtures G1-F36..F42, patched tool                     | 65/65 checks; verdict PASS; exit 0
new D1/D5 fixtures, pristine pin tool (discrimination control)   | 34/49 checks; verdict FAIL; exit 1 — exactly the 15 defect-binding checks fail (F36 x4, F41 x4, F42 x4, F40 x2, F39 x1); check totals differ because a failed outer check skips its nested assertions (loud, not averaged)
harness_selftest.py (harness modules untouched)                  | PASS; exit 0
WO-M3Y probe fixtures rebuilt (probe_fixtures.py verbatim)       | all 8 SHAs byte-reproduced [R]: C0 43a207d3 / T1 fceba393 / A1 f606818b / A1-owner a414de0c / P0 375f306e / T1' 08f63f62 / bC0 3222178f / bT1 883949a3
probe 1 (build A, pristine pin)                                  | CONFIRMED — self-carried approval VERIFIED/PASS, findings none; A is untouched by this diff
probe 2 (build A, pristine pin)                                  | ORIGIN INVISIBLE — identical verdicts; 10 differing paths, every one a carrier-SHA quote (Claude's re-run correction to my "9" stands; counted 10 [R])
probe 2b (build A, pristine pin)                                 | HOLD / VOID — unchanged
probe 3a (build B patched)                                       | HOLD / VOID — unchanged; no trust_root_resolution key (provider None)
probe 3b (build B patched)                                       | HOLD / VOID — was PASS in WO-M3Y (F-3b); now refused with trust_root_resolution {inside_compared_trees true, matched authority/owner.json, rule exact} + error string
probe 3c (build B patched)                                       | HOLD / VOID — unchanged; no trust_root_resolution key; missing integrity/validity read VOID; APPROVED unrecognized
diff applied to a pristine pin tree (git archive HEAD + git apply) | applies clean; py_compile OK; selftest 16/16; new fixtures 65/65 — the diff is self-contained

Assertion-delta accounting (patched 30513 vs pristine 30497 = +16) [R]: fully explained, not silent.
G1-M07 asserts whole-evidence equality node-by-node on re-acquisition; the D1 fix adds a 4-key
trust_root_resolution evidence mapping on every independently-verified record; exactly the four
authorization-bearing fixtures gain 4 walked nodes each in their M07 subcase: F11 619->623, F13 598->602,
F14 598->602, F16 597->601. No frozen expectation changed; every added assertion PASSes (the evidence is
deterministic across the two acquisitions). Fixture and relation PASS counts are unchanged (35/35, 8/8).

====================================================================
STEP 6 — D2, D3, D4, D6: left as recorded in WO-M3Y
====================================================================
None is a one-line fix with its test in this diff:
  D2 (pinB:1205 unconditional HOLD on unverifiable carried refs, incl. NOT_REQUIRED policy ops): the line
     is easy, the policy is not — it relaxes a fail-safe default into a documented choice and needs its own
     fixtures deciding which operations may carry unverifiable references without HOLD.
  D3 (pinB:1299 repository identity defaults to os.path.realpath): changing the default rewrites the wire
     identity of every existing consumer's records; an identity-migration decision, not a one-line effect.
  D4 (pinB:1314 merge_base type instability): the honest fix (always a list) changes a frozen-suite-readable
     wire field; suite coordination, not one line.
  D6 (selftest covers none of the audit API): audit-API selftests are more than one line by definition;
     the frozen suite plus the new G1-F36..F42 cover the channel meanwhile.

====================================================================
DO-NOT compliance
====================================================================
  - build A: untouched. The diff touches nothing under A's pin; probes 1-2 ran against byte-verified
    pristine A (sha256 a82d42d9...).
  - no merge winner picked; nothing recommended beyond the evidence. The A-for-B swap remains with the
    G9 path (PR #395), after this return is reproduced and reviewed.
  - nothing posted, pushed, or committed. The two new files were marked intent-to-add in the LOCAL clone
    only so git diff can see them; all fixture repos are bare synthetics inside the run directories.

====================================================================
WHAT COULD NOT RUN AND WHY
====================================================================
  Nothing ordered was blocked. Deviations, recorded not worked around:
  - the first clone's working-tree checkout was interrupted by a sandbox timeout; recovered from the
    completed local object store and verified clean against the pin (all runs read git objects or the
    verified file paths; the 9 untracked leftovers of that interrupted main checkout — dispatch/,
    audit/work-orders/, audit/preflight-consumers/, SECURITY.md, NOTICE_FOR_AI_*.md, one CORPUS_HARDENING
    file — are excluded from the diff and from every run)
  - the order's read-first files live on main, not at the pin (pin carries no dispatch/); read from
    origin/main and recorded
  [NC]: the Simulators/AI-Consciousness-Sensors/method-layer mirror copies (out of scope, as in WO-M3Y);
  the current state of PR #395 (not this order); Windows-path forms of trust_root (no Windows host here).

====================================================================
THE CODE — unified diff against the pin e0ccff9fb8a32c7f73c935196db2e241d0103417
====================================================================
3 files, 543 insertions(+), 4 deletions(-). New files appear as new-file hunks (intent-to-add). Applies
clean with git apply to a pristine pin tree (verified, STEP 5 last row).

```diff
diff --git a/audit/wo-m3/expectations_wo-m3z_d1d5.json b/audit/wo-m3/expectations_wo-m3z_d1d5.json
new file mode 100644
index 0000000..d6eaeac
--- /dev/null
+++ b/audit/wo-m3/expectations_wo-m3z_d1d5.json
@@ -0,0 +1,183 @@
+{
+  "contract_version": "WO-M3Z-expectation-addition/1",
+  "status": "ADDED_BESIDE_THE_FREEZE; audit/wo-m3/expectations.json and audit/wo-m3/FREEZE_MANIFEST.json are byte-untouched",
+  "suite": "WO-M3Z-G4-D1-D5-binding-fixtures",
+  "order": "WO-M3Z (bind D1 and D5 in build B before it gates anything)",
+  "base_freeze": {
+    "expectations_path": "audit/wo-m3/expectations.json",
+    "expectations_sha256": "765944418c11b2578137a37b596bb4127d92e6cc9b6cdd618524e6222cce003d",
+    "freeze_manifest_path": "audit/wo-m3/FREEZE_MANIFEST.json",
+    "tool_path": "tools/agent_preflight.py",
+    "tool_pin": "e0ccff9fb8a32c7f73c935196db2e241d0103417",
+    "tool_sha256_at_pin": "00328438ac4794278e63e26030103c265133b87e47a81e0d5afee0e465773800"
+  },
+  "catalog_source": "declaration_catalog, content_catalog and authorization_source_contract are read from the frozen expectations bytes at run time (by value; sha256 verified before use). Nothing copied, nothing edited.",
+  "conventions": {
+    "frozen_style": "ids continue the frozen inventory G1-F01..G1-F35; same_assignment_commits_as composes frozen fixture data as in the freeze; manifests bind labels to actual full SHAs at materialization; no real authority is established (test_only)",
+    "expectation_language": "flat exact assertions evaluated by tools/assignment_fixture_harness/wo_m3z_d1d5_probes.py; a failed assertion exits nonzero; no UNASSERTED channel exists here because every expected key is asserted by name",
+    "extension_fields": {
+      "input.authorization.probe_trust_root": "runner overrides the independently provisioned receipt's trust_root with this exact string before invocation; everything else about the receipt stays as the frozen TrustedAuthorization provisions it",
+      "input.authorization.probe_provider_none": "runner passes authorization_provider=None (WO-M3Y probe 3a fidelity)",
+      "input.authorization.probe_decision": "runner overrides the receipt decision (WO-M3Y probe 3c: A-vocabulary APPROVED)",
+      "input.authorization.probe_drop_receipt_fields": "runner deletes these receipt keys before invocation (probe 3c: integrity, validity missing, not VOID)"
+    },
+    "isolation_boundary": "unchanged from the freeze: receipts are provisioned outside every candidate Git tree; probe_trust_root only repoints the root STRING the receipt carries, which is exactly the WO-M3Y 3b attack surface under test"
+  },
+  "fixtures": [
+    {
+      "id": "G1-F36",
+      "id_inherited_from_extension": false,
+      "design_outcome": "D1 refusal: well-formed ALLOW whose trust_root is a path inside the compared trees -> VOID; HOLD (WO-M3Y probe 3b, must now HOLD)",
+      "input": {
+        "same_assignment_commits_as": "G1-F04",
+        "authorization": {
+          "source": "SYNTH-AUTH-ISOLATED",
+          "injected_response": "ALLOW_REASSIGN",
+          "reference": "SYNTH-AUTH-ISOLATED/allow-reassign-001",
+          "probe_trust_root": ".fixture/assignment-declarations.json"
+        }
+      },
+      "expected": {
+        "operation": "REASSIGN",
+        "authorization": {
+          "reference": "SYNTH-AUTH-ISOLATED/allow-reassign-001",
+          "status": "VOID",
+          "resolution": {"inside_compared_trees": true, "rule_contains": "exact normalized path"}
+        },
+        "gate": {"record": "HOLD", "top": "HOLD"},
+        "coverage": "COMPLETE_DEFAULT"
+      }
+    },
+    {
+      "id": "G1-F37",
+      "id_inherited_from_extension": false,
+      "design_outcome": "WO-M3Y probe 3a pinned: authorization_provider None on a REQUIRED REASSIGN -> VOID; HOLD (unchanged by D1/D5)",
+      "input": {
+        "same_assignment_commits_as": "G1-F04",
+        "authorization": {"probe_provider_none": true}
+      },
+      "expected": {
+        "operation": "REASSIGN",
+        "authorization": {"reference": "ABSENT", "status": "VOID"},
+        "gate": {"record": "HOLD", "top": "HOLD"},
+        "coverage": "COMPLETE_DEFAULT"
+      }
+    },
+    {
+      "id": "G1-F38",
+      "id_inherited_from_extension": false,
+      "design_outcome": "WO-M3Y probe 3c pinned: decision APPROVED (A-vocabulary) with integrity/validity missing -> VOID; HOLD (unchanged by D1; receipt trust_root stays external, so this also guards against D1 firing on the 3c shape)",
+      "input": {
+        "same_assignment_commits_as": "G1-F04",
+        "authorization": {
+          "source": "SYNTH-AUTH-ISOLATED",
+          "injected_response": "ALLOW_REASSIGN",
+          "reference": "SYNTH-AUTH-ISOLATED/allow-reassign-001",
+          "probe_decision": "APPROVED",
+          "probe_drop_receipt_fields": ["integrity", "validity"]
+        }
+      },
+      "expected": {
+        "operation": "REASSIGN",
+        "authorization": {
+          "reference": "SYNTH-AUTH-ISOLATED/allow-reassign-001",
+          "status": "VOID"
+        },
+        "gate": {"record": "HOLD", "top": "HOLD"},
+        "coverage": "COMPLETE_DEFAULT"
+      }
+    },
+    {
+      "id": "G1-F39",
+      "id_inherited_from_extension": false,
+      "design_outcome": "not-CONSTANT_FIRES guard: well-formed external trust_root (absolute path outside the repository) on a well-scoped ALLOW -> VERIFIED; PASS (the URI-form guard remains frozen as G1-F11)",
+      "input": {
+        "same_assignment_commits_as": "G1-F04",
+        "authorization": {
+          "source": "SYNTH-AUTH-ISOLATED",
+          "injected_response": "ALLOW_REASSIGN",
+          "reference": "SYNTH-AUTH-ISOLATED/allow-reassign-001",
+          "probe_trust_root": "/etc/wo-m3z-fixture-operator/root.pem"
+        }
+      },
+      "expected": {
+        "operation": "REASSIGN",
+        "authorization": {
+          "reference": "SYNTH-AUTH-ISOLATED/allow-reassign-001",
+          "status": "VERIFIED",
+          "resolution": {"inside_compared_trees": false, "rule_contains": "outside the repository"}
+        },
+        "gate": {"record": "PASS", "top": "PASS"},
+        "coverage": "COMPLETE_DEFAULT"
+      }
+    },
+    {
+      "id": "G1-F40",
+      "id_inherited_from_extension": false,
+      "design_outcome": "D5: empty candidate range (base == head == C0) -> one explicit SNAPSHOT record for the configured namespace, gate PASS earned (comparison performed, coverage COMPLETE, nothing transitioned), never a zero-record vacuous PASS; per-identifier and count fields VOID, none becomes zero",
+      "input": {
+        "commits": [
+          {"id": "C0", "parents": [], "declaration": "D_SINGLE", "files": {"active/a.txt": "A_RA"}}
+        ],
+        "authorization": "NONE"
+      },
+      "expected": {
+        "records": 1,
+        "operation": "SNAPSHOT",
+        "identifier": "VOID",
+        "counts_void": true,
+        "gate": {"record": "PASS", "top": "PASS"},
+        "assessment": {"record": "ASSESSED", "top": "ASSESSED"},
+        "coverage": "COMPLETE_DEFAULT"
+      }
+    },
+    {
+      "id": "G1-F41",
+      "id_inherited_from_extension": false,
+      "design_outcome": "D1 normalization anti-dodge: trust_root 'active/../.fixture/assignment-declarations.json' folds lexically to an in-tree path -> VOID; HOLD (the check is not a literal-string compare)",
+      "input": {
+        "same_assignment_commits_as": "G1-F04",
+        "authorization": {
+          "source": "SYNTH-AUTH-ISOLATED",
+          "injected_response": "ALLOW_REASSIGN",
+          "reference": "SYNTH-AUTH-ISOLATED/allow-reassign-001",
+          "probe_trust_root": "active/../.fixture/assignment-declarations.json"
+        }
+      },
+      "expected": {
+        "operation": "REASSIGN",
+        "authorization": {
+          "reference": "SYNTH-AUTH-ISOLATED/allow-reassign-001",
+          "status": "VOID",
+          "resolution": {"inside_compared_trees": true, "rule_contains": "exact normalized path"}
+        },
+        "gate": {"record": "HOLD", "top": "HOLD"},
+        "coverage": "COMPLETE_DEFAULT"
+      }
+    },
+    {
+      "id": "G1-F42",
+      "id_inherited_from_extension": false,
+      "design_outcome": "D1 directory prefix: trust_root '.fixture' names a directory of in-tree content -> VOID; HOLD (prefix rule, not only exact files)",
+      "input": {
+        "same_assignment_commits_as": "G1-F04",
+        "authorization": {
+          "source": "SYNTH-AUTH-ISOLATED",
+          "injected_response": "ALLOW_REASSIGN",
+          "reference": "SYNTH-AUTH-ISOLATED/allow-reassign-001",
+          "probe_trust_root": ".fixture"
+        }
+      },
+      "expected": {
+        "operation": "REASSIGN",
+        "authorization": {
+          "reference": "SYNTH-AUTH-ISOLATED/allow-reassign-001",
+          "status": "VOID",
+          "resolution": {"inside_compared_trees": true, "rule_contains": "directory prefix"}
+        },
+        "gate": {"record": "HOLD", "top": "HOLD"},
+        "coverage": "COMPLETE_DEFAULT"
+      }
+    }
+  ]
+}
diff --git a/tools/agent_preflight.py b/tools/agent_preflight.py
index 83370ff..c74dabf 100644
--- a/tools/agent_preflight.py
+++ b/tools/agent_preflight.py
@@ -946,7 +946,90 @@ def _git_authorization_references(acquisition, revision, repository):
   return evidence
 
 
-def _verify_authorization(provider, request, carried):
+def _normalize_root_path(value):
+  """Lexical '/'-segment normalization only: empty and '.' segments dropped, '..'
+  folded without escaping the root (returns None if it would escape). No symlink,
+  case, or Unicode resolution; a backslash is data, not a separator."""
+  parts = []
+  for segment in value.split("/"):
+    if segment in ("", "."):
+      continue
+    if segment == "..":
+      if not parts:
+        return None
+      parts.pop()
+    else:
+      parts.append(segment)
+  return "/".join(parts)
+
+
+def _trust_root_in_compared_trees(trust_root, repo, compared_paths):
+  """WO-M3Z D1: decide whether a verifier's trust_root resolves to a path present
+  in the base or head tree of the comparison. Returns (inside, detail).
+
+  Resolution, exactly: a local file:// prefix (case-insensitive scheme, empty or
+  localhost authority only) is stripped; an absolute path is made repo-relative
+  against os.path.realpath(repo) (the repository root itself is inside; anything
+  outside cannot name tree content); the remainder is normalized by
+  _normalize_root_path; INSIDE means an exact string match in the recursively
+  flattened base/head tree path sets, a directory prefix (root + '/') of such a
+  path, or the tree root itself. The sets come from _AssignmentGit.tree
+  (ls-tree -rz --full-tree: recursive, flattened, directories not listed).
+
+  Cannot catch: roots outside the compared trees that the gated party controls
+  (URIs, other hosts or repos, digests, opaque identifiers); symlink, hardlink,
+  or bind-mount aliases (tree path strings are compared, never resolved through
+  the filesystem); case or Unicode aliases of tree paths (comparison is
+  byte-exact after segment normalization); paths present only at some other
+  revision; '..' escapes above the repository root. Passing means only
+  'not inside the compared trees', never 'independent of the gated party'.
+  """
+  detail = {"trust_root": trust_root}
+  candidate = trust_root
+  if candidate.lower().startswith("file://"):
+    authority, _, remainder = candidate[7:].partition("/")
+    if authority not in ("", "localhost"):
+      detail.update(rule="file:// authority is not local; cannot resolve into the compared trees",
+                    inside_compared_trees=False)
+      return False, detail
+    candidate = "/" + remainder
+  if os.path.isabs(candidate):
+    relative = os.path.relpath(os.path.normpath(candidate), os.path.realpath(os.fspath(repo)))
+    if relative == ".":
+      detail.update(rule="absolute path is the repository root itself; every tree path is beneath it",
+                    normalized=".", matched=".", inside_compared_trees=True)
+      return True, detail
+    if relative == ".." or relative.startswith(".." + os.sep):
+      detail.update(rule="absolute path outside the repository; cannot name content of the compared trees",
+                    inside_compared_trees=False)
+      return False, detail
+    candidate = relative.replace(os.sep, "/")
+  normalized = _normalize_root_path(candidate)
+  if normalized is None:
+    detail.update(rule="lexical '..' escapes the tree root; not a tree path",
+                  inside_compared_trees=False)
+    return False, detail
+  detail["normalized"] = normalized if normalized else "."
+  if normalized == "":
+    detail.update(rule="names the tree root; every tree path is beneath it", matched=".",
+                  inside_compared_trees=True)
+    return True, detail
+  if normalized in compared_paths:
+    detail.update(rule="exact normalized path present in base or head tree", matched=normalized,
+                  inside_compared_trees=True)
+    return True, detail
+  prefix = normalized + "/"
+  for path in sorted(compared_paths):
+    if path.startswith(prefix):
+      detail.update(rule="directory prefix of a path present in base or head tree", matched=path,
+                    inside_compared_trees=True)
+      return True, detail
+  detail.update(rule="no exact or directory-prefix match in the compared trees",
+                inside_compared_trees=False)
+  return False, detail
+
+
+def _verify_authorization(provider, request, carried, repo, compared_paths):
   evidence = {"acquisition_status": "UNAVAILABLE", "authority": VOID, "integrity": VOID,
               "validity": VOID, "decision": VOID, "git_assertions": carried}
   reference = ([e["reference"] for e in carried] if len(carried) > 1 else
@@ -979,6 +1062,14 @@ def _verify_authorization(provider, request, carried):
     _declared(reference) and reference != "")
   if not independently_verified:
     return reference, VOID, evidence
+  inside, resolution = _trust_root_in_compared_trees(response["trust_root"], repo, compared_paths)
+  evidence["trust_root_resolution"] = resolution
+  if inside:
+    # WO-M3Z D1: a trust root resolving into the base or head tree under comparison
+    # is content the gated party can write; nothing derived from it can authorize
+    # the transition. Refuse before scope is read: its scope echo is not evidence.
+    evidence["error"] = "trust_root resolves inside the compared trees: " + resolution["rule"]
+    return reference, VOID, evidence
   scope = response.get("scope")
   required = ("repository", "namespace", "identifier", "previous", "new", "operation", "revision")
   # Unknown observations do not demonstrate a receipt's wrong scope. Preserve
@@ -1110,9 +1201,42 @@ def _unknown_transition(repository, namespace, parent, revision, declaration, di
   return AssignmentTransition(**value).to_dict()
 
 
+def _snapshot_assignment_record(repository, namespace, base_sha, head_sha, declaration_reference,
+                                digest, version, before_state, after_state, graph_complete, relation):
+  """WO-M3Z D5: explicit marker record for an empty candidate range. Not a
+  transition. Per-identifier and count channels stay VOID (none becomes zero);
+  the observed per-identifier state of the namespace is in the run's history
+  section. Gate PASS is earned, not vacuous: the comparison ran, coverage is
+  COMPLETE, and no transition exists that could require authorization."""
+  value = {field.name: VOID for field in fields(AssignmentTransition)}
+  value.update(record_schema_version="1", repository=repository, namespace=namespace,
+    identifier=VOID, parent_commit=base_sha, transition_commit=head_sha,
+    assignment_declaration_reference=declaration_reference, declaration_digest=digest,
+    declaration_version=version, operation="SNAPSHOT", operation_status="ASSESSED",
+    authorization_reference=ABSENT, authorization_status=VOID, authorization_requirement=VOID,
+    coverage_status={"before": "COMPLETE" if before_state["identifiers_complete"] else "UNAVAILABLE",
+      "after": "COMPLETE" if after_state["identifiers_complete"] else "UNAVAILABLE",
+      "semantics": "COMPLETE" if after_state["semantics_complete"] else "UNAVAILABLE",
+      "history": "COMPLETE" if graph_complete else "PARTIAL",
+      "authorization": "NOT_CONFIGURED",
+      "references": "COMPLETE" if before_state["references_complete"] and
+        after_state["references_complete"] else "UNAVAILABLE"},
+    history_boundary="NOT_CONFIGURED",
+    gate_disposition="PASS", assessment_status="ASSESSED",
+    unresolved_fields=["empty candidate range (" + relation + "); comparison performed, no "
+      "transition exists to assess; SNAPSHOT marks the compared scope explicitly; "
+      "per-identifier and count fields are VOID, none becomes zero"],
+    assessor="agent_preflight.py/WO-M3", observation_date=VOID,
+    acquisition_method="LOCAL_GIT_COMPLETE_BLOBS_AND_PARENT_CHILD_DAG",
+    occurrence_accounting="RAW_DIFF_ASSIGNMENT_MATCHES",
+    evidence_references=[declaration_reference], candidate_pairings=[], merge_parents=[],
+    claims=[], exclusion_evidence=_unique_evidence(before_state["exclusions"] + after_state["exclusions"]))
+  return AssignmentTransition(**value).to_dict()
+
+
 def _build_assignment_transition(acquisition, repository, declaration, declaration_reference,
     digest, ns, identifier, parent, revision, merge_parents, before_state, after_state, states,
-    history, history_boundary, diff, additions, removals, provider, carried):
+    history, history_boundary, diff, additions, removals, provider, carried, compared_paths):
   before = before_state["assignments"].get(identifier, [])
   after = after_state["assignments"].get(identifier, [])
   before_complete, after_complete = before_state["identifiers_complete"], after_state["identifiers_complete"]
@@ -1166,7 +1290,8 @@ def _build_assignment_transition(acquisition, repository, declaration, declarati
   request = {"repository": repository, "namespace": ns["namespace"], "identifier": identifier,
     "previous": _scoped_bindings(before, before_complete), "new": _scoped_bindings(after, after_complete),
     "operation": operation, "revision": revision, "authorization_references": copy.deepcopy(carried)}
-  auth_reference, auth_status, auth_evidence = _verify_authorization(provider, request, carried)
+  auth_reference, auth_status, auth_evidence = _verify_authorization(provider, request, carried,
+                                                                      acquisition.repo, compared_paths)
   authorization = ns.get("authorization")
   requirement = authorization.get(operation, VOID) if isinstance(authorization, dict) else VOID
   unresolved = []
@@ -1296,6 +1421,15 @@ def audit_assignments(repo, base, head="HEAD", declaration_path=None, repository
   """
   acquisition = _AssignmentGit(repo, evidence_overrides)
   base_sha, head_sha = acquisition.resolve(base), acquisition.resolve(head)
+  # WO-M3Z D1: path sets of exactly the two compared trees, read once via
+  # _AssignmentGit.tree (recursive flattened paths). An unreadable tree
+  # contributes nothing; that case already cannot PASS (declaration/coverage
+  # gates), so the refusal degrades without extending it.
+  compared_paths = set()
+  for compared_revision in (base_sha, head_sha):
+    compared_tree = acquisition.tree(compared_revision)
+    if compared_tree:
+      compared_paths.update(compared_tree)
   repository = repository if repository is not None else os.path.realpath(os.fspath(repo))
   if not isinstance(repository, str) or not repository:
     raise ValueError("repository must be an explicit identity string")
@@ -1478,8 +1612,25 @@ def audit_assignments(repo, base, head="HEAD", declaration_path=None, repository
           record = _build_assignment_transition(acquisition, repository, declaration, declaration_reference,
             digest, ns, identifier, parent, revision, merge_parents, before_state, after_state, states,
             history_maps[(name, identifier)][revision], result["history_boundary"], diff,
-            additions, removals, authorization_provider, carried_cache[revision])
+            additions, removals, authorization_provider, carried_cache[revision], compared_paths)
           result["records"].append(record)
+  if candidate_raw is not None and not candidates and configured:
+    # WO-M3Z D5: empty candidate range. Emit one explicit SNAPSHOT record per
+    # configured namespace rather than a zero-record vacuous PASS. Gate stays
+    # PASS: coverage is COMPLETE and nothing transitioned (VOID would claim the
+    # evidence is unknown, which it is not; HOLD would fire on every no-op
+    # re-audit, the constant-fire mode the suite's PASS fixtures guard against).
+    # A failed traversal (candidate_raw None) is unknown, not empty: no snapshot.
+    relation = ("head == base" if head_sha == base_sha else
+                "head not ahead of base; base..head empty")
+    for name in configured:
+      before_state = states.get((base_sha, name))
+      after_state = states.get((head_sha, name))
+      if before_state is None or after_state is None:
+        continue  # traversal incomplete; no state to snapshot, coverage already HOLDs the run
+      result["records"].append(_snapshot_assignment_record(
+        repository, name, base_sha, head_sha, declaration_reference, digest,
+        declaration["version"], before_state, after_state, graph_complete, relation))
   for (name, identifier), histories in sorted(history_maps.items()):
     if head_sha in histories:
       result["history"].append(dict(namespace=name, identifier=identifier, **histories[head_sha]))
diff --git a/tools/assignment_fixture_harness/wo_m3z_d1d5_probes.py b/tools/assignment_fixture_harness/wo_m3z_d1d5_probes.py
new file mode 100644
index 0000000..63eb487
--- /dev/null
+++ b/tools/assignment_fixture_harness/wo_m3z_d1d5_probes.py
@@ -0,0 +1,205 @@
+#!/usr/bin/env python3
+"""WO-M3Z D1/D5 fixture runner — added beside the frozen harness, edits nothing frozen.
+
+Runs audit/wo-m3/expectations_wo-m3z_d1d5.json (G1-F36..G1-F42) against a tool
+exporting audit_assignments. Fixture INPUTS are materialized by the frozen
+harness's own fixture_support.materialize with the frozen suite's catalogs;
+the frozen expectations bytes are sha256-verified before any catalog is read.
+
+Usage:
+  python3 wo_m3z_d1d5_probes.py --tool /abs/tools/agent_preflight.py \
+      --expectations /abs/audit/wo-m3/expectations.json \
+      --fixtures /abs/audit/wo-m3/expectations_wo-m3z_d1d5.json \
+      --output /abs/outdir
+
+Exit 0 = every assertion on every fixture passed. Exit 1 = at least one failed.
+Exit 2 = setup error (frozen bytes drifted, unreadable inputs); never a PASS.
+Python 3.8+, stdlib + local git only, read-only against the inputs.
+"""
+import argparse, copy, hashlib, importlib.util, json, os, sys
+from pathlib import Path
+
+sys.path.insert(0, str(Path(__file__).resolve().parent))
+from fixture_support import DECLARATION_PATH, TrustedAuthorization, digest, materialize, save
+
+FROZEN_EXPECTATIONS_SHA256 = '765944418c11b2578137a37b596bb4127d92e6cc9b6cdd618524e6222cce003d'
+
+
+class ProbeAuthorization(TrustedAuthorization):
+  """Frozen TrustedAuthorization with only the declared probe fields repointed.
+
+  The receipt is still provisioned outside the candidate Git tree; the probe
+  fields re-point the trust_root STRING (or decision/fields) the receipt
+  carries, which is exactly the WO-M3Y probe-3b/3c surface under test.
+  """
+  def __init__(self, suite, manifest, directory, probe):
+    super().__init__(suite, manifest, directory)
+    self.probe = probe
+    if self.receipt is not None:
+      if 'probe_trust_root' in probe:
+        self.receipt['trust_root'] = probe['probe_trust_root']
+      if 'probe_decision' in probe:
+        self.receipt['decision'] = probe['probe_decision']
+      for key in probe.get('probe_drop_receipt_fields', []):
+        self.receipt.pop(key, None)
+      save(self.path, {'outside_candidate_git': True, 'mode': self.mode, 'receipt': self.receipt,
+        'probe_applied': {k: v for k, v in probe.items() if k.startswith('probe_')},
+        'scope_policy': 'Exact repository/namespace/identifier/previous/new/operation/full revision; no wildcards'})
+
+
+def load_module(path):
+  spec = importlib.util.spec_from_file_location('wo_m3z_tool_under_test', str(Path(path).resolve()))
+  module = importlib.util.module_from_spec(spec)
+  spec.loader.exec_module(module)
+  if not callable(getattr(module, 'audit_assignments', None)):
+    raise RuntimeError('Selected tool has no callable audit_assignments API')
+  return module
+
+
+def check(results, name, ok, detail):
+  results.append({'check': name, 'pass': bool(ok), 'detail': detail})
+  return ok
+
+
+def run_fixture(module, suite, fixture, outdir):
+  fid = fixture['id']
+  directory = Path(outdir) / 'fixtures' / fid
+  manifest = materialize(suite, fixture, directory)
+  auth = manifest['input'].get('authorization')
+  probe = auth if isinstance(auth, dict) else {}
+  provider = None if probe.get('probe_provider_none') else ProbeAuthorization(suite, manifest, directory, probe)
+  kwargs = {'repo': manifest['repo'], 'base': manifest['base'], 'head': manifest['head'],
+    'declaration_path': DECLARATION_PATH, 'repository': manifest['repository'],
+    'authorization_provider': provider,
+    'evidence_overrides': copy.deepcopy(manifest['evidence_overrides']),
+    'rename_threshold': manifest['discovery']['rename_threshold']}
+  save(Path(outdir) / 'observations' / fid / 'invocation.json',
+       {k: (v if k != 'authorization_provider' else ('None' if v is None else 'ProbeAuthorization'))
+        for k, v in kwargs.items()})
+  raw = module.audit_assignments(**kwargs)
+  raw = json.loads(json.dumps(raw, ensure_ascii=False, allow_nan=False))
+  save(Path(outdir) / 'observations' / fid / 'raw-observation.json', raw)
+  save(Path(outdir) / 'observations' / fid / 'authorization-requests.json',
+       provider.calls if provider is not None else [])
+  return manifest, raw
+
+
+def assert_fixture(results, fixture, raw):
+  fid, exp = fixture['id'], fixture['expected']
+  records = raw.get('records', [])
+  check(results, fid + ': record count', len(records) == exp.get('records', 1),
+        'records=%d expected=%d' % (len(records), exp.get('records', 1)))
+  if not records:
+    check(results, fid + ': record present', False, 'no records emitted')
+    return
+  rec = records[0]
+  evidence = rec.get('authorization_evidence') or {}
+  check(results, fid + ': operation', rec.get('operation') == exp['operation'],
+        'operation=%r expected=%r' % (rec.get('operation'), exp['operation']))
+  if 'identifier' in exp:
+    check(results, fid + ': identifier', rec.get('identifier') == exp['identifier'],
+          'identifier=%r' % rec.get('identifier'))
+  if exp.get('counts_void'):
+    check(results, fid + ': counts VOID, none becomes zero',
+          rec.get('counts_before') == 'VOID' and rec.get('counts_after') == 'VOID' and
+          rec.get('signed_difference') == 'VOID',
+          'counts_before=%r counts_after=%r signed=%r' % (rec.get('counts_before'),
+            rec.get('counts_after'), rec.get('signed_difference')))
+  auth = exp.get('authorization', {})
+  if 'status' in auth:
+    check(results, fid + ': authorization status', rec.get('authorization_status') == auth['status'],
+          'status=%r expected=%r' % (rec.get('authorization_status'), auth['status']))
+  if 'reference' in auth:
+    check(results, fid + ': authorization reference', rec.get('authorization_reference') == auth['reference'],
+          'reference=%r' % rec.get('authorization_reference'))
+  resolution = auth.get('resolution')
+  if resolution is not None:
+    res = evidence.get('trust_root_resolution')
+    check(results, fid + ': resolution evidence emitted', isinstance(res, dict),
+          'trust_root_resolution=%r' % (res,))
+    if isinstance(res, dict):
+      check(results, fid + ': resolution verdict',
+            res.get('inside_compared_trees') == resolution['inside_compared_trees'],
+            'inside_compared_trees=%r expected=%r' % (res.get('inside_compared_trees'),
+              resolution['inside_compared_trees']))
+      check(results, fid + ': resolution rule',
+            resolution['rule_contains'] in res.get('rule', ''),
+            'rule=%r wants %r' % (res.get('rule'), resolution['rule_contains']))
+  if auth.get('status') == 'VOID' and resolution is None and fid == 'G1-F38':
+    check(results, fid + ': 3c shape unchanged (no D1 evidence, missing fields read VOID, APPROVED unrecognized)',
+          'trust_root_resolution' not in evidence and evidence.get('integrity') == 'VOID' and
+          evidence.get('validity') == 'VOID' and evidence.get('decision') == 'APPROVED',
+          'evidence keys=%s integrity=%r validity=%r decision=%r' % (
+            sorted(evidence), evidence.get('integrity'), evidence.get('validity'), evidence.get('decision')))
+  gate = exp.get('gate', {})
+  if 'record' in gate:
+    check(results, fid + ': record gate', rec.get('gate_disposition') == gate['record'],
+          'record gate=%r expected=%r' % (rec.get('gate_disposition'), gate['record']))
+  if 'top' in gate:
+    check(results, fid + ': top gate', raw.get('gate_disposition') == gate['top'],
+          'top gate=%r expected=%r' % (raw.get('gate_disposition'), gate['top']))
+  assessment = exp.get('assessment', {})
+  if 'record' in assessment:
+    check(results, fid + ': record assessment', rec.get('assessment_status') == assessment['record'],
+          'record assessment=%r' % rec.get('assessment_status'))
+  if 'top' in assessment:
+    check(results, fid + ': top assessment', raw.get('assessment_status') == assessment['top'],
+          'top assessment=%r' % raw.get('assessment_status'))
+  check(results, fid + ': configured', raw.get('configuration_status') == 'CONFIGURED',
+        'configuration_status=%r' % raw.get('configuration_status'))
+  if exp.get('operation') == 'SNAPSHOT':
+    note = (rec.get('unresolved_fields') or [''])[0]
+    check(results, fid + ': empty-range marker text', 'empty candidate range' in note,
+          'unresolved_fields[0]=%r' % note)
+
+
+def main():
+  parser = argparse.ArgumentParser(description=__doc__)
+  parser.add_argument('--tool', required=True)
+  parser.add_argument('--expectations', required=True, help='FROZEN expectations.json (bytes verified)')
+  parser.add_argument('--fixtures', required=True, help='WO-M3Z added fixtures JSON')
+  parser.add_argument('--output', required=True)
+  args = parser.parse_args()
+  frozen_bytes = Path(args.expectations).read_bytes()
+  if digest(frozen_bytes) != FROZEN_EXPECTATIONS_SHA256:
+    print('FROZEN EXPECTATIONS DRIFTED: sha256 %s != pinned %s; refusing to run' % (
+      digest(frozen_bytes), FROZEN_EXPECTATIONS_SHA256), file=sys.stderr)
+    return 2
+  suite = json.loads(frozen_bytes.decode('utf-8'))
+  added = json.loads(Path(args.fixtures).read_text(encoding='utf-8'))
+  module = load_module(args.tool)
+  outdir = Path(args.output).resolve()
+  index = 1
+  while True:
+    run = outdir / ('run-%04d' % index)
+    try:
+      run.mkdir(parents=True)
+      break
+    except FileExistsError:
+      index += 1
+  results = []
+  manifests = {}
+  for fixture in added['fixtures']:
+    manifest, raw = run_fixture(module, suite, fixture, run)
+    manifests[fixture['id']] = {'base': manifest['base'], 'head': manifest['head'],
+                                'repository': manifest['repository']}
+    assert_fixture(results, fixture, raw)
+  passed = sum(1 for r in results if r['pass'])
+  failed = [r for r in results if not r['pass']]
+  report = {'suite': added['suite'], 'order': added['order'],
+    'tool': str(Path(args.tool).resolve()), 'tool_sha256': digest(Path(args.tool).read_bytes()),
+    'frozen_expectations_sha256': digest(frozen_bytes),
+    'added_fixtures_sha256': digest(Path(args.fixtures).read_bytes()),
+    'manifests': manifests, 'checks_passed': passed, 'checks_failed': len(failed),
+    'checks': results,
+    'verdict': 'PASS' if not failed else 'FAIL'}
+  save(run / 'wo-m3z-probe-results.json', report)
+  for r in results:
+    print('%s %s — %s' % ('PASS' if r['pass'] else 'FAIL', r['check'], r['detail']))
+  print('WO-M3Z D1/D5 fixtures: %d/%d checks passed; verdict %s' % (
+    passed, len(results), report['verdict']))
+  return 0 if not failed else 1
+
+
+if __name__ == '__main__':
+  sys.exit(main())
```

RETURN BLOCK
============
runner model: Kimi K3 (Moonshot AI, self-report) · Kimi app, fresh chat · authenticated: UNKNOWN
heads: pin B manus/preflight/wo-m3-assignment-records e0ccff9fb8a32c7f73c935196db2e241d0103417 — branch head
  today identical (no drift) · main today 42e4a9ce9c7a36ff7bddb7bca96efb21d1751acd (recorded, not used) ·
  build A tool @2105f09a sha256 a82d42d9... byte-verified, untouched · clone via git succeeded this run;
  interrupted first checkout recovered and verified clean against the pin
step 1: Model named above
step 2 (D1): _verify_authorization now refuses (VOID + reason string, evidence trust_root_resolution) any
  trust_root resolving into the base or head tree — resolution: local file:// strip, absolute path mapped
  repo-relative against realpath(repo), lexical '.'/'..' segment normalization, then exact path OR
  directory-prefix membership in the recursively flattened base/head tree path sets · cannot catch: external
  roots the gated party controls, symlink/hardlink/bind-mount aliases, case/Unicode aliases, paths present
  only at other revisions, root escapes · probe 3b now HOLD (F-3b closed); 3a/3c unchanged; external URI and
  external absolute roots still PASS
step 3 (D5): known-empty candidate range (head == base, or base..head empty with traversal intact) emits one
  explicit SNAPSHOT record per configured namespace — operation SNAPSHOT, identifier/counts VOID (none
  becomes zero), coverage as measured · gate chosen PASS, earned not vacuous: in the suite's vocabulary VOID
  is for unknown evidence (the range is known-empty, coverage COMPLETE) and HOLD would constant-fire on every
  no-op re-audit; the record carries the empty-range marker; failed traversal emits no snapshot
step 4: G1-F36..F42 added beside the freeze (harness refuses non-frozen bytes; frozen expectations.json and
  FREEZE_MANIFEST.json byte-untouched, re-verified) · new sha256: fixtures 332d6a34d94348e41562acc09f8b484045a7efb230c68bc3c2e820ab11c6db23,
  runner 20b030bd8e1f591a53bda3dad0288bfd2dd268fb70aedeaadc3e14e2b620bc47, patched tool b1a651a968c2d04dac8370205cd29053c7235d318ecac64e2b1fd2f82d00ae75
step 5 counts: selftest 16/16 patched (16/16 pristine) · frozen suite patched 35/35 + 8/8 + 30513/30513,
  0 UNASSERTED (pristine 30497/30497; +16 fully accounted: M07 per-node equality x 4-key resolution evidence
  x F11/F13/F14/F16) · new fixtures 65/65 patched, pristine 34/49 failing exactly the 15 defect-binding checks
  · WO-M3Y probes: 8 fixture SHAs byte-reproduced; 1 CONFIRMED, 2 ORIGIN-INVISIBLE (10 paths), 2b HOLD,
  3a HOLD, 3b HOLD(was PASS), 3c HOLD · harness selftest PASS · diff applies clean to pristine pin and
  self-contained (selftest + fixtures re-run on the applied tree)
step 6: D2/D3/D4/D6 left as recorded in WO-M3Y; none is a one-line fix with its test in this diff (reasons above)
could not run: nothing ordered blocked · deviations: interrupted first checkout (recovered, verified);
  read-first files read from origin/main (absent at the pin, recorded) · [NC] mirror copies, PR #395 state,
  Windows-path trust_root forms
do-not: build A untouched · no merge winner picked · nothing posted/pushed/committed (local intent-to-add
  only, for diff visibility)
