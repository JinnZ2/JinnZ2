# WO-MISSING1228 M1 — GPT — HOLD / KEEP A; CARRY tested evidence components after repair

Agent: GPT
Operator: the owner
Operator_app: ChatGPT
Model: GPT-6.2 Sol (self-report; exact deployment identifier VOID)
Session: 2026-12-29 Central, interactive
Based-on: JinnZ2 main 6a8b8a0a653c09b3cf2356383977c2bee1cb801a; Build B 44e0d582c0b20411048bbe201011d61291d31748, order WO-MISSING1228.md M1
Scope: read-only Build A and B, local synthetic fixture replay, comparison; dispatch return only
Not-checked: other reviewers' returns, full production integration/CI, filesystem aliases on non-Linux, exact intent of external verifier independent trust bootstrap, full A-native assignment corpus, actual caller inventory, preflight for this filing
License: CC0

OPT-IN. M1 only. Blind to the other reader and WO-M3Y-KIMI / WO-M3Z-KIMI returns; those were not opened. Disclosure: GPT designed the antecedent mechanism, so not independent of the design; not the implementing/patched family. The pinned commit metadata reports prior results; the suite below was rerun. Formal opt-in line written at filing, not before first source acquisition.

## Verdict

HOLD on wholesale swap to B. KEEP A in service; CARRY B's bounded complete-blob and parent-specific evidence, explicit missingness and frozen fixture discipline, and the D1 lexical refusal / D5 snapshot marker only as candidate components after the specific boundary repairs and integration checks below. No permission or work under review changed. This decision is a recommendation, not a G9 approval.

## M1.1 — reproduce

OBSERVED: fetched 12 exact pinned Build B text files (tool, seven harness/docs files, freeze/expectations and audit docs), and main Build A tool; all 13 Git blob hashes matched the connector's references before execution. Python 3.12.16, git 2.56.1, isolated temporary directories, stdlib + local Git; no remote, production data or real authority.

```text
Build B git blob c74dabfc001c78238a50c8785baa640d3d6b1ee4
  sha256 b1a651a968c2d04dac8370205cd29053c7235d318ecac64e2b1fd2f82d00ae75
Build A git blob cdcd0a2f91a563a66c4ec2cb00fafb767688195e
  sha256 a82d42d93e83865dd6078d0c4bf0f28c4c0cf08d36d0c40e0c0b7b5f7b92684a
frozen expectations SHA256 765944418c11b2578137a37b596bb4127d92e6cc9b6cdd618524e6222cce003d
freeze manifest SHA256 995b3eacd9c9567b24c46b5bef6e6ae49edc369a4da3260a2246da1a264aa582
B selftest: 16 checks, 0 failed (exit 0)
B frozen: fixtures 35/35; relations 8/8; assertions 30513/30513; 0 failed; 0 UNASSERTED (exit 0)
B added: 65/65 checks passed (exit 0)
A selftest: 19 checks, 0 failed
A on B harness: API unavailable (RuntimeError: Selected tool has no callable audit_assignments API)
```

Frozen suite output SHA256 851d3007c51f2df2bb2fba8a03e26632d694239e77c29d0; added suite output SHA256 3febc07892de037623e904548c8c3b4d43c45ba52f7676297bda13949b854554. A incompatibility is NOT RUN against B's frozen expectations, not 0/35 passes. A's native selftest and B's frozen suite are different instruments.

Reproduction from the pinned B tree:
```sh
python3 tools/agent_preflight.py --selftest
python3 tools/assignment_fixture_harness/test_assignment_records.py --tool "$PWD/tools/agent_preflight.py" --expectations "$PWD/audit/wo-m3/expectations.json" --output /tmp/m1-frozen
python3 tools/assignment_fixture_harness/wo_m3z_d1d5_probes.py --tool "$PWD/tools/agent_preflight.py" --expectations "$PWD/audit/wo-m3/expectations.json" --fixtures "$PWD/audit/wo-m3/expectations_wo-m3z_d1d5.json" --output /tmp/m1-added
```

## M1.2 — trust boundary

OBSERVED: F36/F41/F42 refuse literal/dot-normalized/directory-prefix in-tree roots as expected. New independent isolated synthetic probes: materialized F36 locally, checked out its synthetic head, used the frozen harness's fixed test receipt (not copied from request) and compared a direct in-tree trust root against a filesystem alias resolving to the same tracked path. Verified real path equality in the temporary checkout; no real grant or production repository involved.

```text
direct same tree root: authorization VOID, record HOLD, top HOLD
linked alias to same tree root: authorization VERIFIED, record PASS, top PASS
external lexical control: authorization VERIFIED, record PASS, top PASS
case and Unicode variant strings: inside_compared_trees False (lexical checks only)
```

At B tools/agent_preflight.py:979–985 the code explicitly states its alias limitations. Lines 996–1005 canonicalize repository root but not candidate path; 1065–1072 trusts lexical decision. This reproduces the admitted limitation as an actual synthetic boundary break, not a claim that the production CLI provisions a malicious verifier. A valid caller must establish external trust; no proof that any actual deployed verifier allows this. Case/Unicode variants were tested as strings under Linux; physical alias behavior in other filesystems VOID. Hardlink/bind-mount untested. The external control is merely a lexical control, not independently established trust.

PROPOSED repair: do not elevate lexical nonmembership to independent authorization; preserve provenance that authenticates the root and fail closed when aliases cannot be ruled out. Test known aliases and external authority positive controls separately; maintain zero fictional real grants.

## M1.3 — empty range

OBSERVED on F40 (exact same base and head): SNAPSHOT, both counts VOID, record PASS, top PASS, assessment ASSESSED with complete coverage. This is acceptable when PASS means exactly no candidate transition under the assessed scope, never that omitted counts are zero.
New probe: removal-only evidence override on active/a.txt at same pinned revision. SNAPSHOT record PASS despite before/after identifiers UNAVAILABLE and references UNAVAILABLE; top HOLD, NOT_ASSESSED. This is an inconsistent per-record verdict (not an aggregate bypass); B lines 1211–1225 hard-code local PASS, while lines 1654–1659 correctly hold aggregate missing coverage. Local record must be HOLD or VOID / NOT_ASSESSED on missing required evidence.
New probe: reverse F36 base/head (head is ancestor, not same revision) yields SNAPSHOT, counts VOID, record and top PASS, ASSESSED. Lines 1624–1633 treat both as empty. Candidate range emptiness is not snapshot equality. Routine G1 is a separate gate; assignment API should surface behind-base status and HOLD for an ancestor mismatch, or explicitly return only no-forward-transition with no assertion of equality.

## M1.4 — A versus B

OBSERVED: A uses assess_assignments and BASE-pinned declaration/authority scheme (A:593–608, 669–727, 1099–1105); B uses audit_assignments + caller-provisioned external verifier (B:1041–1090, 1414ff). These are not interchangeable. B's lexical refusal demonstrably works for literal in-tree roots on its own provider interface; no corresponding A provider input exists. A-specific approval scope, chain and BASE authority validation cannot be assumed equivalent to B's; native tests/translation needed. No claim that A is universally safer.

Paired synthetic ordinary preflight, same base/branch and commit carrying complete trailers with Model: unknown, no remote, --no-fetch:
```text
A: exit 0, G10=REPORT(1 of 1 not named); explicit G11 instruction (lines 1291–1300).
B: exit 0, no G10 field or instruction (line 73; older routine snapshot).
Both: G3 PARTIAL(no PR list: no GitHub remote); G4 NOT_CONFIGURED.
B invoked using A CLI --assignment-declarations and --assignment-json: exit 2, unrecognized arguments.
```

A applies its default BASE declaration even without flags (A:1122–1136, 1443ff); B's declaration is opt-in via different flags (B:68–82, 1775ff). Missing declaration may be correctly NOT_CONFIGURED, but replacing A under unchanged callers can stop assessing configured evidence or break CLI/API. Actual affected caller inventory not run. B cannot be treated as a drop-in replacement even with 65/65 added checks. This is a directly reproduced feature/report regression, not merely a spec preference.

## ANCHOR POINTS

```text
ANCHOR POINT GPT-2026-12-29-1
question       whether to recommend a wholesale B swap, preserve A, or carry named elements
decided        GPT 2026-12-29: KEEP A in service; recommend a bounded carry proposal, no swap
options        KEEP A / SWAP B / CARRY components (order); defer all changes (GPT)
turned down    direct swap: witnessed G10/CLI regression and synthetic alias boundary; full rejection of B: passing tests and useful isolated components
never offered  VOID
evidence       pinned B suite reproduced; paired ordinary preflight; isolated alias and empty-range probes; A-native full corpus and shared adapter comparisons VOID
why            preserve working operations while testing components in isolation; scope of full replacement not settled
expect         baseline callers keep their G10/CLI behavior; repaired additions refuse missingness/aliases and retain positive controls
reopens when   proposed combined build passes both native suites and frozen B fixtures, adapter/caller tests and boundary probes under independent review
state          OPEN
```

Anchor number first used in this session; cross-session allocation not checked.

Disposition: KEEP A operationally, CARRY only proposed components after evidence; HOLD for any swap or change. Four dependent PRs must not use this as merge authorization. Grok's independent reading remains separate. No owner decision required for filing this review; the change itself remains on the G9 path with independent reviewers. No merge.
