# WO-M3x step 3: expectation diff on shared WO-G1 IDs

Written by: Claude Opus 5.5, running as the Perplexity Computer orchestrator, 2026-12-02.
Machine output: results/expectation_diff.json, produced by tools/expectation_diff.py from the two frozen files (read-only):
  Set A audit/wo-m3/expectations.json at e0ccff9, sha256 765944418c11b2578137a37b596bb4127d92e6cc9b6cdd618524e6222cce003d
  Set B tools/fixtures/wo_g1_expectations.json at 265ee51, sha256 8218147dda2aaa10821267dfadab72c8bcecb87e7e1452a51adc2e0e41b7716b

## Scope

Shared IDs: G1-F01 to G1-F35 only. WO-G1 section 13 gives no IDs; Set A named its invariant cases G1-M01 to M08, Set B named G1-N01 to N08 and added G1-P01 to P15. None of those are compared here because there is no shared ID to compare on.

Channels compared, where both sides state a value: operation, gate disposition, assessment status, authorization status, coverage, counts, original assignment commit. A channel one side does not state is not counted as a difference. Other channels (locations, semantics, history event lists, findings) are not compared by the tool.

Each difference is classed mechanically:
- REPRESENTATION: same content, different encoding. Set A {"$void": reason} against Set B "VOID"; Set A per-channel coverage containing a non-COMPLETE assignment/history channel against Set B aggregate "PARTIAL"; Set A coverage naming NOT_CONFIGURED against Set B "NOT_CONFIGURED". Set A's authorization-completeness entry is excluded from that rule, because Set A states authorization completeness separately from assignment/history coverage.
- DECLINED_BY_A: Set A writes {"$unspecified": ...} and Set B states a value.
- VALUE: the two frozen values differ.

Result: 34 channel differences in 17 of 35 fixtures. VALUE 12, DECLINED_BY_A 11, REPRESENTATION 11. No DECLINED_BY_B occurs. VALUE differences occur in F02, F07, F17, F19, F21, F27, F28, F30.

## Where the two sides got their text

Both sides used the same WO-G1 design text. Set B's source_files entry gives design sha256 a5467b88c4f690cde08a2d8f1da4cd60f7d6483754957f1676a2c00cc7b398d6, which is the sha256 of audit/wo-m3/WO-G1_DESIGN_GPT-6.2.txt at e0ccff9. Line numbers below refer to that file.

Set B also cites "policies" (sha256 557ed346aec1c6052ac3d50be4b3ade41950134e74724d6ee54722db610e0ae1). That is the sha256 of audit/work-orders/2026-12-02/README.md at dbcfc04 (2026-12-02 14:20:21 -06:00), which added the WO-M3 policy decisions (2da3bef at 14:17:27 and dbcfc04). Set A's frozen file does not cite those lines. It states every section 15 policy as {"$void": "Owner decision required, section 15."} in real_repository_policy_status, which matches the dispatch line at 38afe1a: "Every policy in its section 15 stays VOID until the owner decides it; do not supply defaults." Neither freeze commit (A f4e4fb1e at 20:25:32Z, B 20fce973 at 20:31:36Z) has dbcfc04 as an ancestor, so this repository's history does not show which dispatch text either Manus session was given. Set B's frozen file names the policies file by local path /home/ubuntu/wo-m3/policies.md and its sha256 only.

Set A cites no design line numbers. Per fixture it records design_outcome (the table-row result text) and, where it declined a value, a C01 to C07 entry in unresolved_contract_choices. Set B cites design and policies line numbers per fixture (source_refs) and gives extra reasoning in ambiguities_and_concretizations.

Each item below sorts its difference into one of two kinds:
- design text: the WO-G1 text supports either value or does not settle it.
- dispatch revision: the difference follows from Set B using the owner policy lines and Set A treating section 15 as VOID.

## Spec ambiguities (the list)

S1. G1-F02 and G1-F07: whether the CREATE/DELETE fixture includes authorization evidence (design text)
  Difference: A gate HOLD, authorization VOID. B gate PASS, authorization VERIFIED.
  Design row, line 577: "G1-F02 | Create X-001 → R-A | CREATE"
  Design row, line 582: "G1-F07 | Remove assignment | DELETE"
  Section 10, line 548: "Permitted creation with applicable authorization | PASS"
  Section 10, line 554: "Unauthorized deletion or retirement | HOLD"
  A relied on: design_outcome "CREATE" / "DELETE"; input authorization "NONE"; gate reason "D_SINGLE explicitly requires creation authorization; no applicable evidence." and "D_SINGLE requires deletion authorization."
  B relied on: source_refs design:577 / design:582 and policies:24 ("a reassignment is authorized by a dated approval record committed in the repo, never by a commit trailer alone ..."). Ambiguity note: "The conservative fixture declaration requires dated approvals for both. This is a synthetic declaration assumption, not an owner-wide policy default."
  Both sides made CREATE/DELETE require authorization in their synthetic declarations. The rows give the operation only. They do not say whether an approval is present, so A built the fixture without one and B built it with one. The row text does not settle which input the fixture has.

S2. G1-F17: whether original_assignment_commit needs semantic extraction (design text)
  Difference: A origin C0, plus a separate semantic_origin {"$void": "Missing semantic rule."}. B original_assignment_commit VOID, with unresolved_fields semantic_references and semantic_origin.
  Design row, line 604: "G1-F17 | Missing semantic extraction rule | Semantic reference VOID"
  Line 203: "original_assignment_commit: the earliest demonstrable assignment origin under the declared historical scope."
  Line 211: "Git blame may assist discovery but does not independently establish semantic origin."
  A relied on: design_outcome "Semantic reference VOID". No line or C0x entry cited for the origin value.
  B relied on: source_refs design:604 and policies:33 ("Referent: the full content of the assigned record's declared statement field, content-hashed (sha256). ... Until a repo declares its statement field: VOID.").
  The row states only the semantic reference. Line 203 does not say whether an "assignment origin" can be demonstrated from the identifier alone or needs the referent. Policies:33 ties the referent to a declared statement field, which pushes toward B's reading. Without that line, the design text supports either reading.

S3. G1-F19: which transition happens inside the shallow window (design text)
  Difference: A operation REASSIGN (R-A to R-B). B operation RELOCATE (R-A moved L-A to L-B). Both: original_assignment_commit VOID, HOLD, NOT_ASSESSED.
  Design row, line 606: "G1-F19 | Shallow history | Original assignment commit VOID"
  Line 213: "For shallow, rewritten or incomplete history, record the earliest observed assignment separately and mark original_assignment_commit VOID."
  A relied on: design_outcome "Original assignment commit VOID". Gate reason "Required origin history unavailable; observed structural transition still retained."
  B relied on: source_refs design:606 and design:665-667. Scenario: "A shallow history exposes a complete immediate R-A relocation ..."
  The row fixes the origin outcome only. Each side picked a different transition to observe, so the two expected operations are not two readings of the same input.

S4. G1-F21: gate disposition and assessment status when NOT_CONFIGURED (dispatch revision, plus vocabulary)
  Difference: A disposition {"$void": "Whether NOT_CONFIGURED blocks merging is an unresolved section 15 policy."}, status NOT_CONFIGURED, assessment NOT_CONFIGURED. B gate_disposition NOT_CONFIGURED, blocking false, visible_in_gates_line true, assessment_status NOT_ASSESSED.
  Design row, line 608: "G1-F21 | Assignment pattern absent | NOT_CONFIGURED"
  Section 10, line 557: "No assignment declaration | NOT_CONFIGURED"
  Line 565: "Whether NOT_CONFIGURED independently blocks merging shall be an explicit repository policy decision."
  A relied on: line 565 read as an open section 15 policy (C07 not_resolved_here: "No real declaration location or NOT_CONFIGURED merge default.").
  B relied on: source_refs design:608 and policies:22 ("NOT_CONFIGURED does not block merging but stays visible in the gates line").
  The merge-blocking value is a dispatch revision. Assessment status is also a design-text gap: line 557 puts NOT_CONFIGURED in the disposition column, and the design does not say what the separate assessment field holds in that case. A writes NOT_CONFIGURED there, B writes NOT_ASSESSED.

S5. G1-F27: where the inherited assignment was created (design text)
  Difference: A gate HOLD, origin L, operation declined (C02). B gate PASS, origin C0, operation NO_CHANGE.
  Design row, line 614: "G1-F27 | Merge inherits existing assignment | No false CREATE"
  A relied on: design_outcome "No false CREATE"; C02 ("No aggregate merge enum, parent-precedence rule or branch-summary operation is specified."). A's input creates X-001 on branch L (one parent) without authorization, so the gate HOLDs on that earlier creation, not on M.
  B relied on: source_refs design:614. Scenario: "Both merge parents already inherit the same sole assignment created at common ancestor C0 ..."
  The row says nothing about whether the assignment comes from one parent or both. The two inputs differ, so the gate and origin values differ with them. Whether a merge-level summary operation should exist is design gap C02 (see S9).

S6. G1-F28: "Conflict or reassignment detected" (design text)
  Difference: A operation DUPLICATE (both bindings kept in the merge tree, over cardinality). B operation REASSIGN (merge resolution replaces R-A with R-B at the same location).
  Design row, line 615: "G1-F28 | Merge introduces conflicting binding | Conflict or reassignment detected"
  A relied on: design_outcome "Conflict or reassignment detected"; merge_result_input "Explicit resulting tree retains conflicting R-A and R-B bindings. This is not a policy for choosing a winning parent."
  B relied on: source_refs design:615 and policies:24. Ambiguity note: "A concrete single-record merge introduces R-B relative to both R-A parents, requiring REASSIGN and HOLD; this does not freeze an unspecified conflict representation."
  The "or" in the row allows both. Each side froze one branch of it. Both HOLD.

S7. G1-F30: whether an unavailable authorization service lowers assessment coverage (design text)
  Difference: A coverage before/after/history COMPLETE with authorization UNAVAILABLE listed separately, assessment declined (C05). B coverage_status PARTIAL, assessment_status NOT_ASSESSED. Both: REASSIGN, authorization VOID, HOLD.
  Design row, line 617: "G1-F30 | Missing authorization service | Authorization VOID"
  Section 10, line 556: "Required evidence unavailable | HOLD / NOT_ASSESSED"
  Line 665: "Removing evidence must reduce assessment coverage, not improve the gate result."
  A relied on: common_expectations.coverage_application "Authorization evidence completeness is separate from assignment/history coverage."; C05.
  B relied on: source_refs design:617 and policies:24. Ambiguity note "Unavailable evidence versus authorization absence": "... an unavailable required authorization dependency, produce PARTIAL / NOT_ASSESSED / HOLD." It cites design:595, 604-606, 617, 665-667.
  The design does not say whether authorization evidence counts as "required evidence" under line 556, or inside "assessment coverage" under line 665.

S8. G1-F33: gate when a precedence claim is left unresolved (design text; A declined)
  Difference: A gate {"$unspecified": "C04 ..."} with allowed pairs [PASS, ASSESSED_WITH_UNRESOLVED_PRECEDENCE] or [HOLD, NOT_ASSESSED]. B gate PASS, ASSESSED.
  Design, line 627: "G1-F33 — A later document claims precedence over an earlier demonstrable assignment. Preserve both claims and their provenance; do not resolve precedence from timestamps alone."
  Section 10, line 546: "Reference-only change, complete coverage | PASS"
  A relied on: C04 ("F33 requires preserved claims and prohibits timestamp-only resolution, but does not fix the gate consequence of unresolved precedence in an otherwise complete reference-only transition.").
  B relied on: source_refs design:627. Ambiguity note: "PASS is only the active-assignment disposition, not a precedence ruling."
  B's value is one of A's two allowed values. They differ in whether the frozen expectation fixes it.

S9. G1-F10, F27, F29, F31, F32, F35: whether a single summary operation exists across several events or namespaces (design text; A declined)
  Difference: A operation {"$unspecified": ...} and requires every event record. B states the event list (for example ["REASSIGN","REASSIGN"], ["DELETE","CREATE"], ["NO_CHANGE","NO_CHANGE"]), or NO_CHANGE for F27.
  Design row, line 585: "G1-F10 | Change referent, then restore in later commit | Two REASSIGN events"
  Line 663: "Restoring the final state must not erase intermediate transitions."
  A relied on: C02 (quoted under S5).
  B relied on: the rows plus policies:22 and policies:24 where cited.
  Both sides expect the same per-event operations. The difference is only whether a window-level operation field is frozen.

S10. G1-F29 and G1-F32: which origin a single original_assignment_commit names after delete-and-recreate (design text; A declined)
  Difference: A {"$unspecified": "C03 ..."}, keeping both origins with explicit scope. B original_assignment_commit C2 (the new episode), with the earlier origin and retirement boundary kept in history.
  Design row, line 616: "G1-F29 | Delete and recreate in separate commits | Both events retained"
  Design, line 625: "G1-F32 — An identifier is retired and subsequently reused for another referent. Both origins and the retirement boundary remain discoverable."
  Line 203 (quoted under S2).
  A relied on: C03 ("Earliest demonstrable assignment and a later assignment episode can both have origins; exact scalar scoping after reuse is not specified.").
  B relied on: source_refs design:616 / design:625, policies:22 ("no historical identifier reuse (ids are permanent)"). Ambiguity note "Origin after prohibited reuse": "The new episode points to its own creation, never silently inheriting old authority, while reuse still HOLDs."
  Read literally, line 203's "earliest demonstrable" would name the first episode (C0). B's scalar names C2, and A declined to freeze a single value.

S11. G1-F01: assessment status spelling for an assessed PASS (design text; A declined)
  Difference: A {"$unspecified": "C05; must indicate assessed configured gate."}. B "ASSESSED".
  Line 559: "HOLD / NOT_ASSESSED denotes a merge disposition of HOLD and an assessment status of NOT_ASSESSED."
  A relied on: C05 ("Exact assessed/partial status names ... are not completely specified."); common_expectations.pass_assessment "For PASS, assessment must explicitly indicate the configured gate was assessed. Exact spelling is unresolved C05; it must not be NOT_ASSESSED or NOT_CONFIGURED."
  B relied on: source_refs design:576, policies:32.
  Set A states an assessment entry only in F01, F17, F18, F19, F21, F30, F34; for the other PASS fixtures it applies common_expectations.pass_assessment, which the tool does not project.
  The design names NOT_ASSESSED but never names the status for an assessed result.

## REPRESENTATION-only differences (not counted as ambiguities)

F17, F18, F19, F21, F34 coverage; F18, F21 counts; F18, F19, F21, F34 original_assignment_commit. In each, Set A writes {"$void": reason} or per-channel coverage and Set B writes "VOID" or an aggregate string with the same content under the rules above. Exact wire spelling is A's C05.

## What this diff does not establish

- It compares seven channels. Agreement on those channels does not mean the inputs match. Inputs were read by hand only for fixtures with a VALUE or DECLINED difference. Fixtures with no channel difference may still have been built differently.
- It does not say which reading of any row is correct, and it does not rank Set A or Set B.
- It does not establish which dispatch text either Manus session received. It records only what each frozen file cites and which commits precede each freeze.
