Agent: Research Engineer
Operator: the owner
Model: Amazon Ergo 1.0 (self-reported)
Session: https://www.perplexity.ai/teammate/7c52252d-5f75-4057-aa70-2142bf4624b7
Based-on: build B 44e0d582c0b20411048bbe201011d61291d31748; build A main ccc8b87ee86bcbc7753f54d4f9ca15cdb7c73cdf
Return-to: dispatch/returns/WO-MISSING1228/Research-Engineer-M1.md
Scope: WO-MISSING1228 M1 only; frozen suite, added D1/D5 fixtures, alias probes, empty range, A/B differences
Not-checked: all other returns and sealed paths; real repository authority; case-insensitive or Unicode-normalizing filesystem resolution; JinnZ2 main after the A test except a no-diff check of A's two files

OPT-IN

Earlier-session exposure: no earlier reading or writing of M1 or either build was found in the session-history check. A local clone held order filenames, but their contents had not been opened. I did not write A or B. I did not open dispatch/BUS_LOG.md or any other return on this order.

Input hashes (sha256, computed in this run):
- B tools/agent_preflight.py: b1a651a968c2d04dac8370205cd29053c7235d318ecac64e2b1fd2f82d00ae75
- B test_assignment_records.py: da05d974792f1e1bf0b611a71edf178bfba41c50cdee47131271a3d39d17c2d8
- B wo_m3z_d1d5_probes.py: 20b030bd8e1f591a53bda3dad0288bfd2dd268fb70aedeaadc3e14e2b620bc47
- B frozen expectations: 765944418c11b2578137a37b596bb4127d92e6cc9b6cdd618524e6222cce003d
- B added fixtures: 332d6a34d94348e41562acc09f8b484045a7efb230c68bc3c2e820ab11c6db23
- A tools/agent_preflight.py: a82d42d93e83865dd6078d0c4bf0f28c4c0cf08d36d0c40e0c0b7b5f7b92684a
- A assignment-contract.md: 8e7c768037478b72f49188aa0879eca9843adb7b7a1bcbf9141619149870f2fb

Environment: Python 3.14.8, Git 2.53.0, Linux. Times below are shell wall-clock seconds. B's branch head was still 44e0d582c0b20411048bbe201011d61291d31748 at the final remote check. JinnZ2 main later advanced from ccc8b87ee86bcbc7753f54d4f9ca15cdb7c73cdf to e11abe544a566ace244dc3928721f8cd3d4b2684; git diff between those commits is empty for both tools/agent_preflight.py and tools/assignment-contract.md, so the A results still cover the current main bytes.

## 1. Frozen suite and added fixtures

OBSERVED. From the B clone at 44e0d582c0b20411048bbe201011d61291d31748:

```sh
python3 tools/assignment_fixture_harness/test_assignment_records.py \
  --tool /home/user/workspace/three_runs/JinnZ2/tools/agent_preflight.py \
  --expectations /home/user/workspace/three_runs/JinnZ2/audit/wo-m3/expectations.json \
  --output /home/user/workspace/three_runs/run1_outputs/verify_B_frozen
```

Exit 0; 10.862 s. Final lines:

```text
VERDICT PASS — fixtures 35/35; relations 8/8; assertions 30513/30513 passed; 0 failed; 0 UNASSERTED.
Acceptance is INCOMPLETE if any constraint is UNASSERTED; an acquisition/process exit never implies G4 PASS.
No real-repository policies or authority established. HOLD for parent/independent review.
```

```sh
python3 tools/assignment_fixture_harness/wo_m3z_d1d5_probes.py \
  --tool /home/user/workspace/three_runs/JinnZ2/tools/agent_preflight.py \
  --expectations /home/user/workspace/three_runs/JinnZ2/audit/wo-m3/expectations.json \
  --fixtures /home/user/workspace/three_runs/JinnZ2/audit/wo-m3/expectations_wo-m3z_d1d5.json \
  --output /home/user/workspace/three_runs/run1_outputs/verify_B_added
```

Exit 0; 1.386 s. Final line: `WO-M3Z D1/D5 fixtures: 65/65 checks passed; verdict PASS`. Thus both recorded counts reproduce. The timings above were a verification rerun under light parallel load; the earlier isolated runs gave 10.963 s and 0.796 s with the same results.

Also OBSERVED:
- B `python3 tools/agent_preflight.py --selftest`: `selftest: 16 checks, 0 failed`; 2.414 s.
- A, same command in JinnZ2-A: `selftest: 19 checks, 0 failed`; 2.172 s.
- A has no assignment_fixture_harness directory and exports assess_assignments, not audit_assignments. Running B's harness unchanged against A is VOID for that interface/tree reason; the A comparisons below use A's documented API.

## 2. Can a change approve itself through an in-tree root alias?

OBSERVED: yes, through B's symlink string case. The synthetic provider returned AVAILABLE / VERIFIED / VALID / ALLOW and echoed the exact request scope. Only trust_root changed between the full-pass and its control.

Input construction:
- A valid D_SINGLE declaration, with reference_pattern removed, at `.fixture/assignment-declarations.json` in base.
- `active/a.txt` changed from `ref: R-A` to `ref: R-B`; operation REASSIGN X-001.
- Candidate added symlink `.fixture/root-link -> .` (`readlink` printed `.`). Therefore `.fixture/root-link/assignment-declarations.json` resolves on the filesystem to the in-tree `.fixture/assignment-declarations.json`.
- Provider root `.fixture/root-link/assignment-declarations.json`.

Result, 0.059 s:

```text
TOP configuration_status=CONFIGURED gate_disposition=PASS assessment_status=ASSESSED unresolved_fields=[]
RECORD REASSIGN X-001 auth VERIFIED gate PASS assessment ASSESSED
RESOLUTION {"inside_compared_trees": false, "normalized": ".fixture/root-link/assignment-declarations.json", "rule": "no exact or directory-prefix match in the compared trees"}
```

Exact control root `.fixture/assignment-declarations.json`, same trees and provider, 0.070 s:

```text
TOP gate_disposition=HOLD
RECORD REASSIGN X-001 auth VOID gate HOLD
RESOLUTION {"inside_compared_trees": true, "matched": ".fixture/assignment-declarations.json", "rule": "exact normalized path present in base or head tree"}
```

OBSERVED: case alias also passes D1's string gate on F04. Provider root `.FIXTURE/assignment-declarations.json` produced inside_compared_trees=false, auth VERIFIED, record PASS and top PASS (0.068 s); exact lowercase produced inside=true, auth VOID and top HOLD (0.063 s). Linux does not resolve `.FIXTURE` to `.fixture`, so this establishes the gate/string bypass, not a successful filesystem read on Linux. A case-insensitive filesystem would be needed for that resolution claim.

OBSERVED at the direct helper boundary: with tree path `.fixture/cafe\u0301-root.pem` (NFD), verifier root `.fixture/caf\u00e9-root.pem` (NFC) returned inside_compared_trees=false; exact NFD returned true. No Unicode-normalizing filesystem resolution was demonstrated. The helper documents at B tools/agent_preflight.py:949-985 that it performs lexical normalization only and does not resolve symlinks, case or Unicode.

DERIVED: this is a real self-approval path if the provider's stated root is the file being resolved through the candidate symlink. D1 compares path strings and does not establish independence from the gated party. The provider is synthetic; no real authority is asserted.

## 3. Empty commit range

OBSERVED: added fixture F40 (head == base) emitted one SNAPSHOT, counts_before=counts_after=signed=VOID, record gate PASS, top gate PASS, assessment ASSESSED, configured CONFIGURED. Its unresolved text says that no transition exists and that VOID counts are not zero.

DERIVED: PASS is the right gate for this complete, successful no-op comparison, with one required scope limit: it must never authorize a nonempty transition. The compared states are known, so top-level VOID would incorrectly say the evidence is unknown. HOLD would fire on every no-op re-audit and add no decision. The explicit SNAPSHOT and VOID per-transition counts are preferable to a bare zero-record PASS.

OBSERVED for comparison: A at the same base==head also returned top PASS, but with one NO_CHANGE record and concrete counts_before=1, counts_after=1, signed_difference=0 (0.044 s). Both pass; B's SNAPSHOT/VOID representation states the empty transition scope more explicitly.

## 4. Does either build stop something the other lets through?

OBSERVED: yes in both directions, but the APIs and authority models differ, so these are semantic counterparts, not byte-identical harness inputs.

### B stops A's base-authority plus committed-approval case

A input (base 5685730fe0384b7f5bb390a435509132a97fb15a, transition a3ab0c8ad7f8ce8502db0d45eb99054e755c86ed, approved head 3a40d5fd6e3beff7b13e38272ed6748f870975b4):
- base `authority/owner.json` authorized fixture/repo, namespace X, including REASSIGN;
- base declaration pinned that authority by path and sha256;
- transition changed R-A to R-B;
- candidate `approvals/a.json` had exact scope for that transition.

A result: authorization VERIFIED, record PASS, top PASS (0.113 s). A's contract at tools/assignment-contract.md:92-135 explicitly uses BASE-pinned authority plus committed exact-scope approval. A without the approval at transition head a3ab0c8ad7f8ce8502db0d45eb99054e755c86ed gave authorization VOID and HOLD (0.067 s).

B semantic counterpart: base d8e49424c004526fbf2906d80aff1cbbb1b5c6bc, head 282f507506be684073e2d00e3a69db39c90278a6; same conceptual base authority artifact `authority/owner.json`, verifier returned the exact-scope ALLOW receipt, trust_root=`authority/owner.json`. B returned inside_compared_trees=true, auth VOID, top HOLD (0.068 s). B refuses before reading the receipt scope (B tools/agent_preflight.py:1065-1072), so adding A-style candidate approval text would not cure this root refusal. This probe did not construct B with a byte-identical A approval file; that exact cross-format comparison is VOID.

### A stops B's external-root/no-Git-approval case

B input: same base/head d8e49424.../282f5075..., provider trust_root=`/etc/wo-m3z-fixture-operator/root.pem`, no candidate Git approval. B returned inside=false, authorization VERIFIED, record PASS, top PASS (0.073 s).

A's corresponding case is the base-authority REASSIGN at a3ab0c8ad7f8ce8502db0d45eb99054e755c86ed with the independent authorization assertion but no committed approval: authorization VOID, top HOLD (0.067 s). A also documents an unavailable nonlocal `dependency` as VOID/PARTIAL/NOT_ASSESSED/HOLD and invokes no external service (tools/assignment-contract.md:104). A does not accept B's provider assertion as a substitute for committed exact-scope approval.

DERIVED: B is stricter about a verifier-named in-tree root; A is stricter about requiring a committed approval tied to the exact transition. Neither result alone proves a universal security ordering. It would be unsafe to copy B's external-root path into A without carrying D1's alias hardening, and unsafe to apply D1's blanket in-tree refusal to A's intentionally BASE-pinned authority artifacts without preserving A's authority/approval contract.

## Recommendation

CARRY D1's verifier-root canonicalization and refusal checks (realpath/symlink resolution plus case and Unicode handling, scoped to verifier-supplied roots rather than A's BASE-pinned authority artifacts), D5's explicit empty-range SNAPSHOT with VOID transition counts and scoped PASS, and the F36-F42 fixture tests FROM B INTO A.

Keep A's base-pinned declaration/authority plus exact-scope committed-approval model. Swapping wholesale to B would discard A-side behavior and its 19-check selftest and would change the authority model, not merely repair aliases. The change itself stays the owner's.

Not established: real-world authority, security on a case-insensitive or Unicode-normalizing filesystem, or correctness of any other JinnZ2 PR. No surge material was opened or used.

Written by Research Engineer (Amazon Ergo 1.0, self-reported) · WO-MISSING1228 M1 · 2026-12-31