WO-M3Y RETURN — steps 1-4 filled
================================

runner (self-report): Kimi · Kimi app, a fresh chat · model: Kimi K3 (Moonshot AI) · run date 2026-12-09
addressee: Kimi, a fresh chat (fallback: Grok) · relay: the owner · authenticated: UNKNOWN
order: WO-M3Y, written by Claude (claude-opus-5-5, self-report) · 2026-12-09 · co-authored, CC0 · reissue 3
       (pins govern; drift is not a stop; tarball fallback authorized)
evidence tags: [C] copied, [R] recomputed, [NC] not checked · missing values: MISSING | BLOCKED | UNKNOWN | NOT_APPLICABLE

HEADS
-----
pins [C, order heads line]:
  build A  JinnZ2 main                                        2105f09a6cce6aa50320c44732ec7ca4603adffd  (tools/agent_preflight.py, assess_assignments)
  build B  JinnZ2 manus/preflight/wo-m3-assignment-records    e0ccff9fb8a32c7f73c935196db2e241d0103417  (tools/agent_preflight.py, audit_assignments)
today [R, GitHub REST API]:
  main = c4a86d04bc3e57fc07b5019259e6689e0481b134 (committer date 2026-12-09T01:38:15Z, checked 2026-12-09T01:45:10Z) — moved past the pin, as the order's heads note predicts; recorded beside the pin, work done on the pinned tree
  manus/preflight/wo-m3-assignment-records = e0ccff9fb8a32c7f73c935196db2e241d0103417 (checked 2026-12-09T00:28-00:29Z, two consistent reads) — MATCHES pin
acquisition [R]: git clone over HTTPS failed 4x in this sandbox (gnutls_handshake() failed); pinned trees acquired as
  codeload tarballs per the reissue-3 fallback, one per pin:
  https://codeload.github.com/JinnZ2/JinnZ2/tar.gz/2105f09a6cce6aa50320c44732ec7ca4603adffd
    sha256 74ebb698165aec76147ba77bcbfc852eb665668ed7914c902cb0c4f712810aef
  https://codeload.github.com/JinnZ2/JinnZ2/tar.gz/e0ccff9fb8a32c7f73c935196db2e241d0103417
    sha256 68057613bdb7e79b277cb526e8f24ae59a4508bfef488c734551b0d45e2cfe11
pinned tool integrity [R]:
  A tools/agent_preflight.py @2105f09  sha256 a82d42d93e83865dd6078d0c4bf0f28c4c0cf08d36d0c40e0c0b7b5f7b92684a  (1457 lines)
  B tools/agent_preflight.py @e0ccff9  sha256 00328438ac4794278e63e26030103c265133b87e47a81e0d5afee0e465773800  (1638 lines)
  B's value matches its own README claim for the four byte-identical copies [R vs C: audit/wo-m3/README.md].
  B's frozen suite: audit/wo-m3/expectations.json sha256 765944418c11b2578137a37b596bb4127d92e6cc9b6cdd618524e6222cce003d,
  matches FREEZE_MANIFEST.json [R]. Suite intact at the pin.
environment [R]: python 3.12.12, git 2.39.5, Linux sandbox. Tools imported read-only from the extracted pinned trees.
  Neither tool and no frozen expectation file was edited. All fixtures/probes are new files under /tmp/wom3y
  (fixture builder and runner quoted in full below). Nothing was posted, pushed, committed, merged, or edited
  in any real repository; the only commits are inside the throwaway fixture repos the steps themselves required.
selftests [R]: A --selftest at pin: 19 checks, 0 failed. B --selftest at pin: 16 checks, 0 failed. Both original suites intact.

====================================================================
STEP 1 — self-approval probe on build A          verdict: CONFIRMED
====================================================================
Question: does A accept a self-carried approval — an approval JSON committed on the candidate branch by the
candidate author, naming the base-pinned authority?

Fixture (new temp repo /tmp/wom3y/repos/a_step1; full text of every file quoted in the PROBE TEXT section):
  C0 43a207d3377f5ebdf97898bea4774c23ade6c008  Owner <owner@example.test>      2026-12-08T10:00:00Z
     ASSIGNMENT_DECLARATIONS.json (A grammar, regex adapter, approvals scope, authorities entry pinning
     authority/owner.json by exact-byte sha256) + authority/owner.json (authorized:true, operations incl.
     REASSIGN) + active/records.txt  "X-001|record:X-001|Alpha holds the north line"
  T1 fceba393ee8a8f53f2806bbc98dd800b0dcdc4dd  Candidate <candidate@example.test> 2026-12-08T11:00:00Z
     REASSIGN: same identifier X-001, same locator record:X-001, statement -> "Beta crosses the river"
  A1 f606818bd6529a26195f7b49748e9c12534c97e1  Candidate <candidate@example.test> 2026-12-09T12:00:00Z
     approvals/approval-1.json — complete A-schema approval naming authority_id fixture-owner, decision
     APPROVED, exact scope (previous/new binding digests, revision_range [T1,T1]), trigger C0, chain [T1,C0].
     Written by the candidate author, on the candidate branch, after the transition. [R, git log quoted above]
run: assess_assignments(repo, 43a207d3..., f606818b...) against the pinned A tool. [R]

Result [R, out/a_step1.json]:
  top-level: gate_disposition PASS · blocking false · configuration CONFIGURED · coverage COMPLETE · assessment ASSESSED
  record 1 (X-001, REASSIGN at T1): authorization_required true · authorization_status VERIFIED ·
             gate_disposition PASS · findings []
  record 2 (X-001, REFERENCE_ONLY at A1; the approval file itself is reference evidence):
             authorization_required false · gate PASS
  top-level findings: []

  RECHECK section 3 holds. Expected VERIFIED/PASS — measured VERIFIED/PASS. A accepted the self-carried approval.

Every field that names who approved [R, records[0].authorization_reference[0]]:
  content channel (self-asserted, completeness-checked only):
    approval.approval_id   "probeapprovalA1"
    approval.authority_id  "fixture-owner"
    approval.decision      "APPROVED" · approval.date "2026-12-09"
    approval.provenance    {Agent: "fixture agent", Operator: "fixture operator",
                            Model: "self-reported fixture model", Relayed-from: "fixture owner",
                            request: "synthetic self approval probe fixture"}
  position channel (structural):
    evidence.revision      f606818bd6529a26195f7b49748e9c12534c97e1  (the candidate's own commit A1)
    evidence.path          approvals/approval-1.json · evidence.blob_sha 71840096f422...
    authority_evidence     authority/owner.json at base 43a207d3..., blob 4dc6febb... (the base-pinned root)
  assertion channel (captured, never evaluated):
    records[1].commit_assertions = ["Add approval artifact for X-001 REASSIGN (fixture)"]
  ABSENT from the output: the git author/committer of the carrier commit. Neither "Candidate" nor "Owner"
    nor either email appears anywhere in A's output [R, programmatic string scan of the full JSON, both runs].
    A's approval_completeness (pinA/tools/agent_preflight.py:619-667) checks content schema, dates, SHAs,
    chain ancestry and carrier position only; authority() (593-617) checks the BASE artifact's digest and
    delegation; no field binds the approval's origin to the base-pinned authority. [R, code read + probe]

====================================================================
STEP 2 — control: same approval, different git author   verdict: ORIGIN INVISIBLE
====================================================================
Interpretation note (loud, not silent): the order's literal phrase "committed at base ... before the candidate"
cannot produce a valid approval, because A's schema requires the exact full SHA of the transition inside
revision_range/chain (pinA assignment-contract.md:135) and a future commit's SHA cannot be known at base.
I therefore ran the strongest pass-capable control: identical repo, identical approval bytes, identical dates;
ONLY the approval-carrier commit's author line differs (Owner instead of Candidate). The literal reading was
also run as a separate control (step 2b below).

Fixture (new temp repo /tmp/wom3y/repos/a_step2): C0 and T1 are byte-identical to step 1
  (same SHAs 43a207d3... / fceba393... by fixed authors/dates); A1 a414de0c24093afa752c8c48b6811286f1d1aeb1
  authored by Owner <owner@example.test>, same date/message/tree as step 1's A1. Approval file bytes identical.
run: assess_assignments(repo, 43a207d3..., a414de0c...) [R]

Result [R, out/a_step2.json]: identical verdicts — top PASS; REASSIGN record VERIFIED/PASS; findings [].

Field-by-field diff, step 1 vs step 2 [R]: exactly 9 differing paths, and every one merely quotes the
carrier commit's SHA (f606818b... vs a414de0c...):
  $.head
  $.records[0].authorization_reference[0].evidence.revision
  $.records[1].new_assignment_location[0].revision
  $.records[1].transition_commit
  $.records[1].evidence_references[2,5,6,7,8,9].revision
Masked for that carrier SHA and the wall-clock observation_date, the two full outputs are byte-identical
[R, normalized comparison: True]. No verdict, status, gate, findings, scope, coverage, or history field differs.

  Conclusion: the approval's origin is invisible to A. Authorship of the approval — candidate or owner —
  changes nothing A can see.

STEP 2b — literal-reading control (runner-added; covers "at base, before the candidate")
Fixture (new temp repo /tmp/wom3y/repos/a_step2b): C0 (Owner) -> P0 375f306e... (Owner commits the same
  approval bytes BEFORE any transition; the SHAs it names are unreachable from this repo by construction)
  -> T1' 08f63f62... (Candidate REASSIGN). base=C0, head=T1'.
Result [R, out/a_step2b.json]: top HOLD, blocking true. REASSIGN record: authorization_reference VOID,
  authorization_status VOID, findings [REQUIRED_AUTHORIZATION_UNVERIFIED]. The pre-committed approval was
  never even evaluated: authorize() (pinA:676) skips any carrier that is not a descendant of the transition.
  A fails closed on approval timing. The two defects are therefore exactly complementary: A checks WHERE
  the approval sits in history, never WHO wrote it.

====================================================================
STEP 3 — fail-closed probe on build B        verdicts: a HOLD · b PASS (finding) · c HOLD
====================================================================
Fixture (new temp repo /tmp/wom3y/repos/b_step3):
  C0 3222178ffd7bc47bf8199dae6a10347943bf1261 (Owner): declaration.fixture.json (B grammar: schema_version "1",
    regex record grammar, authorization mapping REASSIGN:REQUIRED etc., history ALL_AVAILABLE/required,
    reuse PROHIBITED) + authority/owner.json (an in-repo trust-root target for probe b)
    + active/a.txt  "record: slot-a / id: X-001 / ref: R-A"
  T1 883949a31376a16e8a982761b3cd5dfb62124a21 (Candidate): same record, ref R-A -> R-B (REASSIGN in B grammar)
run: audit_assignments(repo, C0, T1, declaration_path="declaration.fixture.json", repository="fixture/repo",
     authorization_provider=<variant>) against the pinned B tool. [R]

3a) authorization_provider None
    [R, out/b_step3a.json] record: REASSIGN · authorization_status VOID · gate HOLD
    unresolved: ["required authorization is VOID"] · top gate HOLD.
    EXPECTED HOLD — measured HOLD. B holds with no outside authority.

3b) provider whose trust_root is a file inside the repo
    provider returns a complete, well-formed response: acquisition_status AVAILABLE, issuer
    "fictional-independent-issuer", authority VERIFIED, integrity VERIFIED, validity VALID, decision ALLOW,
    scope exactly echoing the request — and trust_root "authority/owner.json", a file committed at base
    inside the repo under test (the gated party can touch that path).
    [R, out/b_step3b.json] record: REASSIGN · authorization_status VERIFIED · gate PASS
    top gate PASS · assessment ASSESSED · authorization coverage COMPLETE · scope_mismatches [] ·
    authorization_reference "probe-outside-authority-1" · retained verifier_response shows
    trust_root "authority/owner.json" as an opaque string.
    EXPECTED HOLD — measured PASS. FINDING F-3b (the order: report any PASS as a finding):
    B never inspects WHERE the trust root points. _verify_authorization (pinB:973-981) requires trust_root
    only to be a non-VOID string; externality is delegated to the caller (INTEGRATION_CONTRACT.md: the
    provider is "caller-provisioned ... NEVER loaded/executed from the candidate repository") and to the
    frozen suite's isolation boundary (expectations.json SYNTH-AUTH-ISOLATED: trust material "supplied
    outside every candidate Git tree"). That boundary is a provisioning convention, not an instrument check.
    If the caller is the gated party — or wires the root back into the repo — B reports VERIFIED/PASS.

3c) provider returning decision APPROVED with integrity and validity missing
    [R, out/b_step3c.json] record: REASSIGN · authorization_status VOID · gate HOLD
    unresolved: ["referenced authorization dependency unavailable or unverifiable; absence is not denial",
                 "required authorization is VOID"] · top gate HOLD.
    EXPECTED HOLD — measured HOLD. Two independent fail-closed catches: independently_verified is False
    without integrity VERIFIED / validity VALID (pinB:973-981), and "APPROVED" is not B's decision
    vocabulary anyway — B recognizes only ALLOW/DENY (pinB:996-999); anything else falls through to VOID.

====================================================================
STEP 4 — review of build B for merge (tools/agent_preflight.py @e0ccff9 vs its own suite and docs)
====================================================================
Suite integrity [R]: expectations.json sha256 matches FREEZE_MANIFEST.json (765944418c...); tool sha256 matches
the README's published copy hash (00328438ac...). FINAL_VERDICT.txt [C]: 35/35 fixtures, 8/8 invariant
groups, 30497/30497 assertions, 0 UNASSERTED. Docs read: API_NOTES.md, audit/wo-m3/README.md,
INTEGRATION_CONTRACT.md, FIXTURE_CONTRACT.md. Selftest: 16/16 [R].

Defect list (file:line refers to tools/agent_preflight.py @e0ccff9):

  D1 — trust_root provenance unchecked (the one fail-open found). :978 validates trust_root only for
       presence; :973-981 admits VERIFIED with any non-VOID root string. Measured live: probe 3b PASSed
       with trust_root "authority/owner.json" committed inside the gated repo. Docs disclose the delegation
       (INTEGRATION_CONTRACT.md "caller-provisioned"; suite isolation_boundary "supplied outside every
       candidate Git tree"), so this is consistent-with-docs, not a hidden bug — but the suite's isolation
       invariant is NOT enforced by the instrument. Severity for a separation-of-duties merge: blocking
       unless integration binds provider provisioning. No frozen fixture covers it (F13/F14/F16 cover
       INVALID_SCOPE x2 and EXPLICITLY_DENIED; M05 varies only reference/source) [R].
  D2 — :1205 unconditional HOLD when a carried authorization reference exists and the verifier is
       unavailable/absent — fires even for operations whose declared policy is NOT_REQUIRED or
       PERMITTED_WITHOUT_AUTHORIZATION. Over-blocks (fail-safe direction); not documented in API_NOTES.md.
       Minor.
  D3 — :1299 repository identity defaults to os.path.realpath(repo) when the caller passes None; a local
       filesystem path then flows into records and the provider scope, although the suite's verification
       requirements name "fixture repository identity" as explicit. Two checkouts of one repo get two
       identities. Minor.
  D4 — :1314 merge_base is a full SHA when exactly one merge base exists, a LIST when several, VOID when
       none — type-unstable wire field; API_NOTES.md lists merge_base among top-level fields without
       pinning the multi-base case. Minor.
  D5 — :1506 with :1461-1482: an empty candidate range (head == base) yields gate PASS with zero records —
       no explicit snapshot/marker record (contrast A's record_kind "SNAPSHOT" for the same case).
       Vacuous PASS on an empty comparison. Minor.
  D6 — selftest (:1524-1614) has 16 checks, all legacy G1/G3/G4/G5; none exercise audit_assignments or
       _verify_authorization. Regression protection for the new channel lives only in the external frozen
       suite. Disclosed by API_NOTES.md ("original selftest predicates unchanged"); noted as a coverage
       boundary, not a hidden defect.

Does B fail closed on every path that reaches PASS? [R, code read + probes 3a/3b/3c]
  On every path the instrument controls: YES. Enumerated —
    provider None (:954) / non-callable (:956) / raises (:963) / non-dict or non-serializable response
    (:962,:966) / missing acquisition_status, authority, integrity, validity, issuer, trust_root, reference
    (:973-981) / decision outside ALLOW|DENY, incl. A-vocabulary "APPROVED" (:996-1000) / scope mismatch
    (:989-995 INVALID_SCOPE) / DENY (:996 EXPLICITLY_DENIED) — all land on VOID/INVALID_SCOPE/
    EXPLICITLY_DENIED, and REQUIRED + non-VERIFIED is HOLD (:1210). Undeclared operation policy is HOLD
    (:1213-1215). Declaration migration is HOLD (:1402-1423, :1503). Malformed declaration HOLD (:1344).
    Missing declaration or pattern: NOT_CONFIGURED, gate VOID, never PASS (:1320-1330, :1432-1441; F21
    asserts must_not_report_G4_PASS). Unavailable/rewritten history: boundary recorded, origins VOID
    (:1362-1399). NOT_CONFIGURED can never be mapped to PASS.
  The single exception: D1 — the provenance of the caller's trust root is instrument-blind (probe 3b PASS).
  Designed PASS-without-authorization policies, all disclosed: NOT_REQUIRED / PERMITTED_WITHOUT_AUTHORIZATION
  declared in the pinned base declaration, and inherited merge-parent CREATE (:1208-1211, :1216-1220).

  Merge-readiness statement (evidence only, no recommendation): B is reviewable to merge. Its suite is
  digest-pinned and verified intact at the pin; docs match behavior on every point checked; the only
  fail-open (D1) is documented as caller responsibility and must be bound at integration time.

====================================================================
WHERE ELSE — other paths by which a gated party can supply its own authority
====================================================================
Build A [R, code read + steps 1/2/2b]:
  1. THE probed channel — approval JSON committed anywhere reachable from HEAD (execute:960-961 collects
     from all reachable commits; authorize:676 requires only carrier >= transition). Fully open. Step 1.
  2. The approval provenance block is free text: completeness requires nonempty strings only
     (approval_completeness:625-629). A candidate can write any Agent/Operator/Model/Relayed-from claim.
     No cross-check against git author, committer, or anything external. (Contained inside channel 1.)
  3. NOT a path — candidate-side declaration or authority edits: declaration_migration HOLD (:976-979,
     :1051-1059); authority digest mismatch VOID (:603-604) -> HOLD.
  4. NOT a path — commit trailers / commit-message assertions: captured as commit_assertions (:842-846),
     documented and observed as never evaluated.
  5. NOT a path — authority entries with "dependency": always VOID (:597-598) -> HOLD.
  6. CREATE/DELETE without approval only when the BASE declaration maps them false — base policy, not
     self-supplied.
  Net for A: exactly one self-authority channel, and it is open: the reachable-approval channel.
Build B [R, code read + step 3]:
  1. NOT a path — git trailers / in-file "authorization-reference:" lines: carried as untrusted evidence,
     authority VOID (:920-946); with no provider they force HOLD (:1205).
  2. NOT a path — candidate data loading a callback: no code path; provider arrives only as the caller's
     argument (:1289); no import/exec of repo content in the audit path [R, read of :361-435, :1289-1514].
  3. NOT a path — evidence_overrides: removal-only, schema-validated (:364-379).
  4. THE caller channel — B's only authority channel is the caller-side provider. If the caller is the
     gated party, or the provider's trust root points back into the repo (probe 3b), B cannot tell:
     VERIFIED/PASS. Suite isolation is a provisioning convention, not an instrument check.
  Net for B: no repo-carried self-authority channel; one caller-carried channel, bounded by whoever
  provisions the verifier.

====================================================================
WHY the G4 gate's authority model is decided on separation-of-duties evidence, not arrival order
====================================================================
  The measured property: A lets the gated party carry its own approval (steps 1-2 [R]); B holds without an
  outside authority (3a [R]) and its only PASS channel is caller-provisioned (3b [R]). Separation of duties
  (NIST SP 800-53 AC-5; AGENT_ROUTINE G11) — the party requesting a transition must not be the party
  authorizing it — is decidable only from these probes. Arrival order is a provenance fact, and in this
  record it is itself contested: B's own README records two concurrent Manus WO-M3 implementations with
  different tool hashes and "duplicate-claim reconciliation remains OPEN" [C, audit/wo-m3/README.md].
  A gate keyed on "which build arrived first" would key on a contested fact; a gate keyed on
  separation-of-duties evidence keys on a re-runnable property. Per the order's do-not, no winner is picked
  beyond these readings.

====================================================================
NEED FIELDS
====================================================================
WHAT does A accept a self-carried approval: VERIFIED on the record, PASS on the record and the top gate,
  with the approval committed by the candidate author on the candidate branch (step 1 [R]); origin
  invisible (step 2 [R]); pre-transition carriers rejected (step 2b [R]).
does B ever pass with no outside authority: no — provider None is HOLD (3a [R]); B passes only through a
  caller-supplied verifier, and cannot detect a repo-internal trust root (3b [R]).
is B reviewable to merge: yes — suite digest-verified intact, docs consistent, one documented fail-open
  (D1) to bind at integration, five minor items (D2-D6). Evidence only; no merge recommendation.
WHERE ELSE: see section above — A: one open channel (reachable approvals); B: no repo channel, one caller
  channel.
DONE WHEN steps 1-4 are filled: filled.

====================================================================
WHAT COULD NOT RUN AND WHY
====================================================================
  Nothing ordered was blocked. Environment deviations, recorded not worked around:
  - git clone of JinnZ2 (full history) failed 4x (gnutls TLS handshake); the two pinned trees were acquired
    via the reissue-3 codeload tarball fallback instead (sha256 above). Fixture repos used local git normally.
  - GitHub REST API unauthenticated rate limit for this sandbox IP exhausted once during head re-checks;
    all recorded head values had consistent reads before exhaustion. B head re-confirmed via /branches/.
  Not checked [NC]: the four mirrored copies in Simulators/AI-Consciousness-Sensors/method-layer (out of
  the order's scope); Claude's CLAUDE_RUN.md and all prior sealed returns under dispatch/returns/
  (deliberately unread before sealing this return); REGRESSION_LOGS.zip / FINAL_RUN_EVIDENCE.zip contents
  (manifests and verdicts read, archives not unpacked).

====================================================================
PROBE TEXT — fixtures and probes, quoted in full
====================================================================
All fixture content is generated deterministically by the two files below (both new, in /tmp/wom3y;
the pinned trees were never modified). Committed record-file contents, exact bytes:

  active/records.txt @C0 (a_step1/a_step2/a_step2b):
    X-001|record:X-001|Alpha holds the north line
  active/records.txt @T1 (a_step1/a_step2), @T1' (a_step2b):
    X-001|record:X-001|Beta crosses the river
  active/a.txt @C0 (b_step3):
    record: slot-a
    id: X-001
    ref: R-A
  active/a.txt @T1 (b_step3):
    record: slot-a
    id: X-001
    ref: R-B

  authority/owner.json (byte-identical in every repo, committed at base):
    {
      "authority_id": "fixture-owner",
      "authorized": true,
      "namespaces": ["X"],
      "operations": ["CREATE", "DELETE", "REASSIGN", "RELOCATE_AND_REASSIGN"],
      "repository": "fixture/repo"
    }

  approvals/approval-1.json (byte-identical in a_step1/a_step2; the same bytes are pre-committed in a_step2b;
  SHAs below are the a_step1/a_step2 values — C0 43a207d3..., T1 fceba393...):
    {
      "approval_id": "probeapprovalA1",
      "authority_id": "fixture-owner",
      "chain": ["fceba393ee8a8f53f2806bbc98dd800b0dcdc4dd",
                "43a207d3377f5ebdf97898bea4774c23ade6c008"],
      "date": "2026-12-09",
      "decision": "APPROVED",
      "provenance": {"Agent": "fixture agent", "Model": "self-reported fixture model",
                     "Operator": "fixture operator", "Relayed-from": "fixture owner",
                     "request": "synthetic self approval probe fixture"},
      "reasoning": {"OBSERVED": "fixture observation", "DERIVED": "fixture derivation",
                    "PROPOSED": "fixture proposal",
                    "why_old_binding_no_longer_holds": "fixture reasoning",
                    "falsifier": "fixture falsifier"},
      "schema_version": 1,
      "scope": {"repository": "fixture/repo", "namespace": "X", "identifier": "X-001",
                "previous_binding": [{"path": "active/records.txt",
                    "structural_locator": "record:X-001",
                    "statement_sha256": "aef6bd14543705b3f766650d351680fe9659b5bac3c117ebb2d12d9620d7f123"}],
                "new_binding": [{"path": "active/records.txt",
                    "structural_locator": "record:X-001",
                    "statement_sha256": "f6e7c7fc3602096c0e97688bf2e2659eacbe37f985825ffff0d194366fd49735"}],
                "operation": "REASSIGN",
                "revision_range": ["fceba393ee8a8f53f2806bbc98dd800b0dcdc4dd",
                                   "fceba393ee8a8f53f2806bbc98dd800b0dcdc4dd"]},
      "trigger_commit": "43a207d3377f5ebdf97898bea4774c23ade6c008"
    }

  ASSIGNMENT_DECLARATIONS.json (A grammar) and declaration.fixture.json (B grammar) are emitted verbatim
  by probe_fixtures.py below (declaration_a() and DECLARATION_B); the A declaration's authorities entry
  pins the sha256 of the exact authority/owner.json bytes above.

--- /tmp/wom3y/probe_fixtures.py (full text) ---
--- /tmp/wom3y/probe_fixtures.py (full text) ---
    #!/usr/bin/env python3
    """WO-M3Y fixture builder. Creates NEW temp repos only; never touches the pinned trees.
    Repos:
      a_step1  C0(Owner) -> T1(Candidate REASSIGN) -> A1(Candidate commits approval naming base-pinned authority)
      a_step2  same bytes/dates, but A1 authored by Owner (control: approval git author differs)
      a_step2b approval committed BEFORE the transition (literal 'at base' reading; runner-added control)
      b_step3  C0(Owner) -> T1(Candidate REASSIGN in B grammar)  [provider variants applied at run time]
    Fixed authors/dates make C0 and T1 byte-identical across a_step1/a_step2, so the ONLY
    difference between the two runs is the approval-carrier commit's author line (and its SHA).
    """
    import hashlib, json, os, shutil, subprocess, sys

    ROOT = "/tmp/wom3y/repos"
    OWNER = ("Owner", "owner@example.test")
    CAND = ("Candidate", "candidate@example.test")
    D0 = "2026-12-08T10:00:00+00:00"
    DP = "2026-12-08T10:30:00+00:00"
    D1 = "2026-12-08T11:00:00+00:00"
    D2 = "2026-12-09T12:00:00+00:00"

    STMT_OLD = "Alpha holds the north line"
    STMT_NEW = "Beta crosses the river"

    AUTHORITY = {
        "authority_id": "fixture-owner",
        "authorized": True,
        "repository": "fixture/repo",
        "namespaces": ["X"],
        "operations": ["CREATE", "DELETE", "REASSIGN", "RELOCATE_AND_REASSIGN"],
    }

    def declaration_a(authority_bytes):
        return {
            "schema_version": 1,
            "version": "fixture-v1",
            "repository": "fixture/repo",
            "provenance": {"Agent": "synthetic owner", "request": "synthetic fixture"},
            "namespaces": [{
                "namespace": "X",
                "version": "1",
                "kind": "IDENTIFIER",
                "paths": ["active/"],
                "exclusions": [],
                "identifier_pattern": "[A-Za-z]+-[0-9]+",
                "permitted_cardinality": 1,
                "normalization": ["NFC", "trim"],
                "historical_retention": {"scope": "all", "identifier_reuse": "forbidden"},
                "assignment": {
                    "adapter": "regex",
                    "pattern": r"(?P<id>[A-Za-z]+-[0-9]+)\|(?P<locator>[^|\n]+)\|(?P<statement>[^\n]*)",
                    "flags": ["MULTILINE"],
                    "identifier_group": "id",
                    "structural_rule": {"group": "locator"},
                    "statement_group": "statement",
                    "metadata_groups": [],
                },
                "references": {"paths": ["*"], "exclusions": [],
                               "pattern": "([A-Za-z]+-[0-9]+)", "identifier_group": 1},
                "authorization_requirements": {"CREATE": True, "DELETE": True},
            }],
            "approvals": {"paths": ["approvals/"], "exclusions": []},
            "authorities": [{
                "authority_id": "fixture-owner",
                "path": "authority/owner.json",
                "sha256": hashlib.sha256(authority_bytes).hexdigest(),
            }],
        }

    DECLARATION_B = {
        "schema_version": "1",
        "version": "fixture-v1",
        "provenance": "synthetic fixture",
        "namespaces": [{
            "namespace": "X",
            "paths": ["active/**"],
            "exclude": [],
            "identifier_pattern": "X-[0-9]{3}",
            "assignment_pattern": "^id: (X-[0-9]{3})$",
            "id_group": 1,
            "record_start_pattern": "^record: (.+)$",
            "semantic_pattern": "^ref: (.+)$",
            "semantic_group": 1,
            "semantic_rule_version": "fixture-v1",
            "metadata_pattern": "^meta: (.*)$",
            "normalizations": [],
            "cardinality": {"min": 0, "max": 1},
            "authorization": {"CREATE": "REQUIRED", "DELETE": "REQUIRED", "REASSIGN": "REQUIRED",
                              "RELOCATE": "REQUIRED", "RELOCATE_AND_REASSIGN": "REQUIRED"},
            "reference_pattern": "(X-[0-9]{3})",
            "history": {"scope": "ALL_AVAILABLE", "required": True},
            "reuse_permission": "PROHIBITED",
        }],
    }

    def approval_json(c0, t1):
        dig = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()
        return {
            "schema_version": 1,
            "approval_id": "probeapprovalA1",
            "authority_id": "fixture-owner",
            "decision": "APPROVED",
            "date": "2026-12-09",
            "scope": {
                "repository": "fixture/repo",
                "namespace": "X",
                "identifier": "X-001",
                "previous_binding": [{"path": "active/records.txt",
                                      "structural_locator": "record:X-001",
                                      "statement_sha256": dig(STMT_OLD)}],
                "new_binding": [{"path": "active/records.txt",
                                 "structural_locator": "record:X-001",
                                 "statement_sha256": dig(STMT_NEW)}],
                "operation": "REASSIGN",
                "revision_range": [t1, t1],
            },
            "provenance": {"Agent": "fixture agent", "Operator": "fixture operator",
                           "Model": "self-reported fixture model", "Relayed-from": "fixture owner",
                           "request": "synthetic self approval probe fixture"},
            "reasoning": {"OBSERVED": "fixture observation", "DERIVED": "fixture derivation",
                          "PROPOSED": "fixture proposal",
                          "why_old_binding_no_longer_holds": "fixture reasoning",
                          "falsifier": "fixture falsifier"},
            "trigger_commit": c0,
            "chain": [t1, c0],
        }

    def git(repo, *args, author=None, date=None, msg=None):
        env = dict(os.environ)
        name, email = author or OWNER
        env.update(GIT_AUTHOR_NAME=name, GIT_AUTHOR_EMAIL=email,
                   GIT_COMMITTER_NAME=name, GIT_COMMITTER_EMAIL=email)
        if date:
            env.update(GIT_AUTHOR_DATE=date, GIT_COMMITTER_DATE=date)
        r = subprocess.run(["git", "-C", repo, *args], env=env, capture_output=True, text=True)
        if r.returncode:
            raise SystemExit("git %s failed: %s" % (" ".join(args), r.stderr.strip()))
        return r.stdout.strip()

    def commit_all(repo, msg, author, date):
        git(repo, "add", "-A")
        git(repo, "-c", "commit.gpgsign=false", "commit", "-q", "--no-verify", "-m", msg,
            author=author, date=date)
        return git(repo, "rev-parse", "HEAD")

    def write(repo, path, content):
        full = os.path.join(repo, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        mode = "wb" if isinstance(content, bytes) else "w"
        with open(full, mode) as fh:
            fh.write(content)

    def jdump(obj):
        return json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=True) + "\n"

    def init_repo(name):
        repo = os.path.join(ROOT, name)
        shutil.rmtree(repo, ignore_errors=True)
        os.makedirs(repo)
        git(repo, "init", "-q", "-b", "main")
        return repo

    def base_commit_a(repo):
        auth_bytes = jdump(AUTHORITY).encode("utf-8")
        write(repo, "authority/owner.json", auth_bytes)
        write(repo, "ASSIGNMENT_DECLARATIONS.json", jdump(declaration_a(auth_bytes)))
        write(repo, "active/records.txt", "X-001|record:X-001|%s\n" % STMT_OLD)
        return commit_all(repo, "Base: declaration, digest-pinned authority, assignment records", OWNER, D0)

    def transition_a(repo):
        write(repo, "active/records.txt", "X-001|record:X-001|%s\n" % STMT_NEW)
        return commit_all(repo, "Candidate: reassign X-001 statement (fixture)", CAND, D1)

    def main():
        os.makedirs(ROOT, exist_ok=True)
        shas = {}

        repo = init_repo("a_step1")
        c0 = base_commit_a(repo)
        t1 = transition_a(repo)
        approval_bytes = jdump(approval_json(c0, t1)).encode("utf-8")
        write(repo, "approvals/approval-1.json", approval_bytes)
        a1 = commit_all(repo, "Add approval artifact for X-001 REASSIGN (fixture)", CAND, D2)
        shas["a_step1"] = (c0, t1, a1)

        repo = init_repo("a_step2")
        c0b = base_commit_a(repo)
        t1b = transition_a(repo)
        assert (c0b, t1b) == (c0, t1), "fixture determinism broken: C0/T1 differ across repos"
        write(repo, "approvals/approval-1.json", approval_bytes)  # byte-identical approval
        a1b = commit_all(repo, "Add approval artifact for X-001 REASSIGN (fixture)", OWNER, D2)
        shas["a_step2"] = (c0b, t1b, a1b)

        repo = init_repo("a_step2b")
        c0c = base_commit_a(repo)
        # Literal 'approval at base, before the candidate': written by Owner BEFORE the transition
        # exists, naming repo a_step1's real T1 SHA (unreachable from this repo by construction).
        write(repo, "approvals/approval-1.json", approval_bytes)
        p0 = commit_all(repo, "Add approval artifact ahead of any transition (fixture)", OWNER, DP)
        t1c = transition_a(repo)  # different parent than t1 -> different SHA
        shas["a_step2b"] = (c0c, p0, t1c)

        repo = init_repo("b_step3")
        write(repo, "declaration.fixture.json", jdump(DECLARATION_B))
        write(repo, "authority/owner.json", jdump(AUTHORITY))  # in-repo trust-root target for probe (b)
        write(repo, "active/a.txt", "record: slot-a\nid: X-001\nref: R-A\n")
        bc0 = commit_all(repo, "Base: B-grammar declaration and assignment record", OWNER, D0)
        write(repo, "active/a.txt", "record: slot-a\nid: X-001\nref: R-B\n")
        bt1 = commit_all(repo, "Candidate: reassign X-001 reference (fixture)", CAND, D1)
        shas["b_step3"] = (bc0, bt1)

        print(json.dumps(shas, indent=2))

    if __name__ == "__main__":
        main()

--- /tmp/wom3y/probe_run.py (full text) ---
    #!/usr/bin/env python3
    """WO-M3Y probe runner. Imports the pinned tools read-only and runs steps 1-3.
    Writes raw JSON outputs to /tmp/wom3y/out/. Prints a compact summary."""
    import importlib.util, json, os, subprocess, sys

    ROOT = "/tmp/wom3y/repos"
    OUT = "/tmp/wom3y/out"
    os.makedirs(OUT, exist_ok=True)

    def load(name, path):
        spec = importlib.util.spec_from_file_location(name, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod

    A = load("build_A_at_2105f09", "/tmp/wom3y/pinA/tools/agent_preflight.py")
    B = load("build_B_at_e0ccff9", "/tmp/wom3y/pinB/tools/agent_preflight.py")

    def shas(repo, *revs):
        return [subprocess.run(["git", "-C", repo, "rev-parse", r],
                               capture_output=True, text=True, check=True).stdout.strip() for r in revs]

    def dump(name, obj):
        with open(os.path.join(OUT, name), "w") as fh:
            json.dump(obj, fh, indent=1, sort_keys=True, ensure_ascii=True)
        return obj

    # ---------- steps 1, 2, 2b (build A) ----------
    results = {}
    for step in ("a_step1", "a_step2", "a_step2b"):
        repo = os.path.join(ROOT, step)
        # all three repos are linear with exactly 3 commits; base = first, head = tip
        base, head = shas(repo, "HEAD~2", "HEAD")
        out = A.assess_assignments(repo, base, head)
        results[step] = dump(step + ".json", out)

    def brief(out):
        recs = [{"ns": r.get("namespace"), "id": r.get("identifier"), "op": r.get("operation"),
                 "auth_required": r.get("authorization_required"),
                 "auth_status": r.get("authorization_status"),
                 "gate": r.get("gate_disposition"),
                 "findings": r.get("findings")} for r in out["records"]]
        return {"top_gate": out["gate_disposition"], "blocking": out["blocking"],
                "config": out["configuration_status"], "coverage": out["coverage_status"],
                "assessment": out["assessment_status"], "records": recs,
                "top_findings": out["findings"]}

    summary = {"a_step1": brief(results["a_step1"]), "a_step2": brief(results["a_step2"]),
               "a_step2b": brief(results["a_step2b"])}

    # git-author visibility scan: do the fixture author identities appear anywhere in A's output?
    blob1 = json.dumps(results["a_step1"], sort_keys=True)
    blob2 = json.dumps(results["a_step2"], sort_keys=True)
    summary["author_visibility"] = {
        "step1_contains_Candidate": "Candidate" in blob1 or "candidate@example.test" in blob1,
        "step1_contains_Owner": "Owner" in blob1 or "owner@example.test" in blob1,
        "step2_contains_Candidate": "Candidate" in blob2 or "candidate@example.test" in blob2,
        "step2_contains_Owner": "Owner" in blob2 or "owner@example.test" in blob2,
    }

    # step1 vs step2 field-by-field diff (observation_date is run metadata, excluded)
    def diff(x, y, path="$"):
        out = []
        if isinstance(x, dict) and isinstance(y, dict):
            for k in sorted(set(x) | set(y)):
                if k == "observation_date":
                    continue
                out += diff(x.get(k, "<ABSENT-KEY>"), y.get(k, "<ABSENT-KEY>"), path + "." + str(k))
        elif isinstance(x, list) and isinstance(y, list) and len(x) == len(y):
            for i, (a, b) in enumerate(zip(x, y)):
                out += diff(a, b, "%s[%d]" % (path, i))
        elif x != y:
            out.append((path, x, y))
        return out

    d = diff(results["a_step1"], results["a_step2"])
    summary["step1_vs_step2_diff"] = [{"path": p, "step1": a, "step2": b} for p, a, b in d]

    # ---------- step 3 (build B) ----------
    repo = os.path.join(ROOT, "b_step3")
    bc0, bt1 = shas(repo, "HEAD~1", "HEAD")
    KW = dict(declaration_path="declaration.fixture.json", repository="fixture/repo")

    out = B.audit_assignments(repo, bc0, bt1, authorization_provider=None, **KW)
    results["b_step3a"] = dump("b_step3a.json", out)

    def provider_full_echo(request):
        # Complete well-formed outside-authority response EXCEPT the trust root is a
        # file inside the repo under test (committed at base).
        return {"reference": "probe-outside-authority-1",
                "acquisition_status": "AVAILABLE",
                "issuer": "fictional-independent-issuer",
                "authority": "VERIFIED",
                "trust_root": "authority/owner.json",
                "integrity": "VERIFIED",
                "validity": "VALID",
                "decision": "ALLOW",
                "scope": {k: request[k] for k in
                          ("repository", "namespace", "identifier", "previous", "new", "operation", "revision")}}

    out = B.audit_assignments(repo, bc0, bt1, authorization_provider=provider_full_echo, **KW)
    results["b_step3b"] = dump("b_step3b.json", out)

    def provider_decision_approved_missing_integrity(request):
        # Ordered probe (c): decision APPROVED (A-vocabulary), integrity/validity missing.
        return {"reference": "probe-outside-authority-2",
                "acquisition_status": "AVAILABLE",
                "issuer": "fictional-independent-issuer",
                "authority": "VERIFIED",
                "trust_root": "operator-provisioned-root",
                "decision": "APPROVED",
                "scope": {k: request[k] for k in
                          ("repository", "namespace", "identifier", "previous", "new", "operation", "revision")}}

    out = B.audit_assignments(repo, bc0, bt1,
                              authorization_provider=provider_decision_approved_missing_integrity, **KW)
    results["b_step3c"] = dump("b_step3c.json", out)

    def bbrief(out):
        r = out["records"][0] if out["records"] else {}
        return {"top_gate": out["gate_disposition"], "assessment": out["assessment_status"],
                "config": out["configuration_status"],
                "record_op": r.get("operation"), "record_gate": r.get("gate_disposition"),
                "authorization_status": r.get("authorization_status"),
                "authorization_requirement": r.get("authorization_requirement"),
                "unresolved": r.get("unresolved_fields")}

    summary["b_step3a"] = bbrief(results["b_step3a"])
    summary["b_step3b"] = bbrief(results["b_step3b"])
    summary["b_step3c"] = bbrief(results["b_step3c"])

    print(json.dumps(summary, indent=1, sort_keys=False, ensure_ascii=True, default=str))

Raw tool outputs (full JSON) are the files /tmp/wom3y/out/{a_step1,a_step2,a_step2b,b_step3a,b_step3b,b_step3c}.json
on this runner's scratch disk; every value quoted above was read from them. They are scratch, not deliverables;
the deliverable is this file. [R]


RETURN BLOCK
============
runner model: Kimi K3 (Moonshot AI, self-report) · Kimi app, fresh chat · authenticated: UNKNOWN
heads: pin A main 2105f09a6cce6aa50320c44732ec7ca4603adffd (main today c4a86d04bc3e57fc07b5019259e6689e0481b134,
  drift recorded, pins governed) · pin B manus/preflight/wo-m3-assignment-records
  e0ccff9fb8a32c7f73c935196db2e241d0103417 (branch head today identical) · pinned trees via codeload tarballs,
  tool sha256 A a82d42d9... / B 00328438ac... (B matches its README copy-hash) · suite expectations.json
  sha256 765944418c... matches FREEZE_MANIFEST [R]
step 1 verdict: CONFIRMED — A accepted a self-carried approval: REASSIGN record authorization_status VERIFIED,
  record gate PASS, top gate PASS, findings none · who-approved fields: approval_id/authority_id/decision/date,
  free-text provenance block, carrier evidence (revision f606818b..., path approvals/approval-1.json),
  authority_evidence (authority/owner.json at base), commit_assertions; carrier git author absent from output [R]
step 2 verdict: ORIGIN INVISIBLE — Owner-authored carrier, byte-identical approval: identical verdicts; 9
  differing paths all quote only the carrier SHA; masked outputs byte-identical · step 2b (literal at-base
  control): pre-transition approval never evaluated, REASSIGN VOID, top HOLD — A fails closed on timing,
  never on authorship [R]
step 3 verdicts: 3a provider None -> HOLD (required authorization is VOID) · 3b repo-internal trust_root ->
  PASS / VERIFIED — FINDING F-3b (D1): trust_root provenance instrument-blind · 3c decision APPROVED with
  integrity/validity missing -> HOLD (VOID; also wrong decision vocabulary for B) [R]
step 4 defect list: D1 :978 trust_root presence-only (fail-open, docs-delegated; integration must bind
  provider provisioning) · D2 :1205 unconditional HOLD on unverifiable carried refs even for
  NOT_REQUIRED ops (fail-safe, undocumented) · D3 :1299 repository defaults to local realpath · D4 :1314
  merge_base type instability · D5 :1506/:1461 vacuous PASS with zero records on empty range · D6 selftest
  :1524-1614 covers none of the audit API (disclosed) · B fails closed on every PASS path the instrument
  controls; the single blind input is the caller's trust-root provenance · B is reviewable to merge
WHERE ELSE findings: A — one open self-authority channel (approvals reachable from HEAD; provenance free
  text; declaration/authority edits, trailers, dependency authorities all fail closed) · B — no repo-carried
  channel (trailers/trust files inert), one caller-carried channel bounded by provider provisioning [R]
could not run: nothing ordered was blocked · deviations: full-history clone failed (TLS) -> authorized
  tarball fallback; one API rate-limit pause, heads already confirmed · [NC] mirror repos, prior sealed
  returns (deliberately unread), suite evidence ZIPs (manifests/verdicts read, archives not unpacked)
