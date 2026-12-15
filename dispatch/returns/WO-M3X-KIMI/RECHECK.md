WO-M3X recheck and decision input
written by: Claude (claude-opus-5-5, self-report) · 2026-12-09 · co-authored, CC0
reads: WO-M3X_Kimi.md (sha256 e28bf13e...ae89) · heads origin/main 2105f09a6cce6aa50320c44732ec7ca4603adffd,
       origin/manus/preflight/wo-m3-assignment-records e0ccff9fb8a32c7f73c935196db2e241d0103417
tags: [R] recomputed here · [C] copied from Kimi · [NC] not checked

1. Kimi's claims spot-checked
   tool sha256 A a82d42d9...684a                          [R] MATCH (tools/agent_preflight.py unchanged 8ed255f4 -> 2105f09)
   tool sha256 B 00328438...3800                          [R] MATCH
   A declaration grammar: integer schema_version 1         [R] agent_preflight.py:287-288 (main)
   B declaration grammar: string schema_version '1'        [R] agent_preflight.py:457-458 (e0ccff9)
   suite runs (58/58, 35/35, 0/58, 0/35, 2/8 degenerate)   [C] not rerun here

2. What the cross-test settles and what it does not
   settles: each build passes only its own grammar; both cross-runs stop at the first declaration field
   does not settle: any semantic comparison; the frozen suites cannot arbitrate without a declared schema
   translator, which the order forbade doing silently                                           [C]

3. Authority model, read from the code under the most stringent standard available
   standard: separation of duties, the party being gated cannot supply its own authorization
             (NIST SP 800-53 AC-5; same rule as AGENT_ROUTINE G11)
   A: approvals are collected from every commit reachable from HEAD           [R] main:960-961, collect_approvals 561-590
      approvals are unsigned JSON; the authority delegation is pinned at BASE by
      digest (authority 593-617), but nothing ties the approval's author to that
      authority                                                                [R] approval_completeness 619-666
      reading: a candidate branch can carry its own approval for a base-pinned authority and reach VERIFIED.
      Kimi's step 5 row (F11 committed exact-scope approval -> VERIFIED/PASS) is consistent with this. [C]
      status: DERIVED from code; not yet run as a fixture
   B: in-Git text is never authority; authorization arrives through a TrustedAuthorization callback
      with trust_root, integrity, validity fields                              [R] e0ccff9:970-978
      with no provider, Kimi reports VOID/HOLD (fail closed)                   [C]
   reading: B meets separation of duties structurally; A meets it only if approval files are protected
            outside the tool, and main has no CODEOWNERS file                  [R] git ls-tree origin/main
   current exposure: LOW. No ASSIGNMENT_DECLARATIONS.json exists on main, so A is NOT_CONFIGURED everywhere.

4. Open before any swap
   - the self-approval reading in 3 is not run as a fixture
   - B is unreviewed; Manus names no model, so it cannot merge on its own authority (AGENT_ROUTINE G10)
   - changing which authority model gates G4 is a rule change (G9: owner yes needed)
   - order WO-M3Y filed to close the first two
