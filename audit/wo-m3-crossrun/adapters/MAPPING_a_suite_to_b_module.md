# Mapping: Set A harness -> Set B module

Adapter file: adapters/a_suite_to_b_module.py (adapter id WO-M3x/a_suite_to_b_module/1)
Written by: Claude Opus 5.5, running as the Perplexity Computer orchestrator, 2026-12-02.
Caller (Set A harness): tools/assignment_fixture_harness/test_assignment_records.py at JinnZ2 e0ccff9
Target (Set B module): tools/agent_preflight.py at JinnZ2 265ee51, sha256 adc10d1c8d5ac30fd4b05963bb114f6f63e8e3bd49ef126ab0c81db85c88b74e

What "thin" means here:
- The Set B file is read from WO_M3X_TARGET_MODULE, its sha256 is checked against the pin above, and it is executed unchanged.
- Two attributes of the loaded module object are wrapped at the input boundary: B._json_text (declaration JSON parsing) and B._AssignmentAssessor.blob (blob acquisition). Nothing in B's assessment, classification, history or gate logic is replaced.
- Outputs are renamed or reshaped only. No output value is computed by the adapter. Channels Set B does not emit are left missing so the Set A harness reports them as missing.
- The untranslated Set B result for every call is written to WO_M3X_RAW_DIR (kept under runs/AB/set_b_raw/).

## Call surface

M-C1. Set A harness calls audit_assignments(repo, base, head, declaration_path, repository, authorization_provider, evidence_overrides, rename_threshold).
       Adapter calls B.assess_assignments(repo, base, head=head, declaration_path=declaration_path, repository=repository, rename_threshold=T).
M-C2. rename_threshold: integer n -> string "n%" (B's documented form); None -> None (B then uses its own default handling).
M-C3. authorization_provider: NOT FORWARDED. Set B has no external verifier parameter; its authorization evidence comes only from BASE-pinned in-Git authorities and approvals files, which the Set A fixtures do not contain. Recorded per call in wo_m3x_adapter.unmapped_inputs.
M-C4. evidence_overrides.unavailable_blobs [[revision, path], ...]: honored. The wrapped blob() raises B's own _AcquisitionError for exactly those (revision, path) pairs, so B's own unavailable-blob handling runs. This only removes access; it adds nothing.
M-C5. evidence_overrides.history_incomplete: NOT FORWARDED. Set B has no call-level input that removes history. Recorded per call.

## Declaration (Set A wire -> Set B wire)

Applied only when the parsed JSON has schema_version "1" (string) and every namespace has record_start_pattern. Any other JSON passes through untouched.

M-D1. schema_version "1" -> 1. version copied. provenance copied (a string is wrapped as {"source": string}, because B requires an object).
M-D2. repository: Set A declarations carry none; Set B requires one equal to the call's repository argument. The adapter supplies the call's repository argument (fixture://WO-M3/<id>).
M-D3. Record grammar. Set A declares separate line regexes; Set B takes one regex with named groups. The adapter composes:
      ^record: (?P<locator>.+)\n<id line>\nref: (?P<statement>.+)\nmeta: (?P<meta>.*)$   flags MULTILINE
      with identifier_group "id", structural_rule {"group": "locator"}, statement_group "statement", metadata_groups ["meta"].
      <id line> is id: (?P<id>X-[0-9]{3}) for assignment_pattern ^id: (X-[0-9]{3})$ and disabled-id: (?P<id>X-[0-9]{3}) for ^disabled-id: (X-[0-9]{3})$ (D_HIDE).
      ASSUMPTION: the line order record/id/ref/meta is taken from the Set A expectations content_catalog, not from the Set A declaration grammar, which does not fix an order. The adapter refuses (ValueError) any Set A pattern set other than the pinned strings.
M-D4. semantic_pattern absent (D_NOSEM): ref line matched without a capture and statement_group omitted.
M-D5. assignment_pattern absent (D_NOPAT): no assignment rule emitted (B then reports the namespace not configured).
M-D6. Fixed-value fields. Where Set B accepts exactly one value, that value is supplied and the replaced Set A value is recorded per call in wo_m3x_adapter.declaration_translations:
      normalizations [] -> normalization ["NFC","trim"]   (A literal identity is not expressible in B)
      cardinality {min,max} -> permitted_cardinality 1   (A D_MULTI2 max 2 is not expressible in B)
      reuse_permission and history -> historical_retention {"scope":"all","identifier_reuse":"forbidden"}
M-D7. authorization map: CREATE and DELETE REQUIRED -> true; NOT_REQUIRED or PERMITTED_WITHOUT_AUTHORIZATION -> false; VOID or absent -> key omitted. Other A operations have no B field; B fixes REASSIGN and RELOCATE_AND_REASSIGN as required and the rest as not required.
M-D8. paths and exclude copied unchanged into paths and exclusions. Note: B matches with fnmatch, where * crosses "/"; in Set A * does not cross "/". A single * is therefore broader in B. ** behaves the same in both.
M-D9. reference_pattern: B references {"paths":["*"], "exclusions":[".fixture/"], "pattern":"(" + A pattern + ")", "identifier_group":1}. Set A scans every non-declaration file for references; "*" minus the declaration directory is the closest B scope.
M-D10. Namespace kind: always IDENTIFIER (Set A has no other kind).

## Output (Set B wire -> Set A wire)

M-O1. base_tip -> base_commit; head -> head_commit.
M-O2. declaration_migration {detected, separate_review_required, gate_disposition, changes} -> declaration_migrations = changes (list). Other keys dropped from the mapped view, kept in the raw sidecar.
M-O3. records[].previous/new_assignment_location[]: blob_sha -> blob, line_range -> lines. Other keys unchanged.
M-O4. records[].previous/new_semantic_reference: list of {raw, canonical, sha256, ...} -> list of raw strings.
M-O5. Everything else is passed through with Set B names and shapes. In particular, NOT mapped: coverage_status (B string vs A dict), history (B dict vs A list), permitted_cardinality (B int vs A {min,max}), previous/new_bindings, raw_diff_evidence, occurrence_accounting, selected_pairing, complete_binding_changes, episodes, retirement_boundaries, claims, authorization_evidence, operation_status, declaration_digest per record, boundaries. Building any of these would mean the adapter computing assessment content.
M-O7. Every other evidence anchor anywhere in the result (any object with revision and path plus blob_sha or line_range, for example records[].evidence_references[], assignment_declaration_reference): blob_sha -> blob, line_range -> lines. Key names only. Added after the first A/B run showed the harness reporting evidence_references[].blob as missing while Set B had emitted blob_sha; the run reported in results/ uses this rule.
M-O6. Added key wo_m3x_adapter {adapter, target_module_sha256, unmapped_inputs, declaration_translations}. The Set A harness does not read it.
