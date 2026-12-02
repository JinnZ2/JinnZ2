# Mapping: Set B runner -> Set A module

Adapter file: adapters/b_suite_to_a_module.py (adapter id WO-M3x/b_suite_to_a_module/1)
Written by: Claude Opus 5.5, running as the Perplexity Computer orchestrator, 2026-12-02.
Caller (Set B runner): tools/agent_preflight_g1_fixtures.py at JinnZ2 265ee51
Target (Set A module): tools/agent_preflight.py at JinnZ2 e0ccff9, sha256 00328438ac4794278e63e26030103c265133b87e47a81e0d5afee0e465773800

What "thin" means here:
- The Set A file is read from WO_M3X_TARGET_MODULE, its sha256 is checked against the pin above, and it is executed unchanged.
- The loaded module is registered in sys.modules before execution. Set A uses @dataclass, which looks the module up in sys.modules. Set B's runner execs the module into a bare namespace without registering it; that is the cause of the earlier refusal "'NoneType' object has no attribute '__dict__'", which happened before the runner's own assess_assignments check.
- One attribute of the loaded module object is wrapped at the input boundary: A._compile_declaration. Nothing in A's assessment, classification, history or gate logic is replaced.
- Outputs are renamed or reshaped. One value is computed (M-O5, a sha256 of A's own canonical string, because B's wire carries the digest and A's does not). Channels Set A does not emit are left missing so the Set B runner reports them.
- The untranslated Set A result for every call is written to WO_M3X_RAW_DIR (kept under runs/BA*/set_a_raw/).

## Call surface

M-C1. Set B runner calls assess_assignments(repo, base, head, declaration_path, repository, rename_threshold).
       Adapter calls A.audit_assignments(repo, base, head=head, declaration_path=declaration_path, repository=repository, authorization_provider=None, evidence_overrides=None, rename_threshold=T).
M-C2. rename_threshold "n%" -> integer n.
M-C3. authorization_provider: None. Set A's authorization comes only from an external callback; the Set B runner provides in-Git approvals/ and authority/ files, which Set A does not read. Set A therefore reports authorization UNAVAILABLE/VOID throughout.
M-C4. evidence_overrides: None. The Set B runner removes evidence physically in Git (deleted loose objects, shallow clone), which Set A observes directly.
M-C5. check(repo, base, fetch, branch, ..., assignment_declarations, assignment_json) -> A.check(repo, base, ..., assignment_declaration=assignment_declarations, assignment_report=assignment_json). Set A's check() default is assignment_declaration=None (NOT_CONFIGURED); Set B's default auto-discovers ASSIGNMENT_DECLARATIONS.json. The adapter passes Set B's default path explicitly.

## Declaration (Set B wire -> Set A wire)

Applied only when the parsed JSON has schema_version 1 (integer). Set A computes its declaration digest and anchor from the original bytes before compilation; the adapter changes only what is compiled.

M-D1. schema_version 1 -> "1". version and provenance copied.
M-D2. Top-level repository, approvals, authorities, required_commits: UNMAPPED (no Set A declaration field). Recorded per call.
M-D3. Record grammar. Set B's runner uses one regex (RECORD_PATTERN, flags MULTILINE+DOTALL) with groups id, statement, status, dated_note and structural_rule {identifier_prefix: "record:"}. The adapter decomposes it into Set A line regexes:
      record_start_pattern  ^BEGIN ([A-Za-z]+-[0-9]+)$
      assignment_pattern    ^BEGIN ([A-Za-z]+-[0-9]+)$   id_group 1
      semantic_pattern      ^statement<<<\n([\s\S]*?)\n>>>statement$   semantic_group 1
      metadata_pattern      ^((?:status|dated_note): .*)$
      semantic_rule_version "<declaration version>/<namespace version>"
      Set A's record extends from one record_start match to the next (or EOF), so a Set A record includes any lines after END up to the next BEGIN; Set B's record ends at END. The adapter refuses (ValueError) any other Set B grammar.
M-D4. statement_group absent (remove_semantic) -> no semantic_pattern. assignment absent (remove_assignment) -> no record_start/assignment/metadata patterns.
M-D5. Fixed-value fields. Where Set A accepts exactly one value, that value is supplied and the replaced Set B value is recorded per call:
      normalization ["NFC","trim"] -> normalizations []   (Set A literal identity; NFC+trim not expressible)
      historical_retention.scope "all" -> history {"scope":"ALL_AVAILABLE","required":true}
M-D6. historical_retention.identifier_reuse "forbidden" -> reuse_permission "PROHIBITED" (Set A field has choices; mapped value for value).
M-D7. permitted_cardinality 1 -> cardinality {"min":0,"max":1}. min 0 is the adapter's reading because Set B permits DELETE to zero.
M-D8. authorization_requirements: CREATE/DELETE true -> REQUIRED, false -> NOT_REQUIRED. Set B's fixed per-operation rules are written out: REASSIGN, RELOCATE_AND_REASSIGN REQUIRED; RELOCATE, NO_CHANGE, METADATA_CHANGE, REFERENCE_ONLY NOT_REQUIRED. Set A operations with no Set B rule (for example MULTIPLICITY_REDUCTION, DUPLICATE) get no entry, so Set A reads VOID. A namespace without an assignment rule gets an empty map.
M-D9. paths and exclusions -> paths and exclude: "dir/" (Set B prefix form) -> "dir/**"; "*" -> "**" (fnmatch * crosses "/"); literal paths unchanged. Patterns with ? or [ ] are refused.
M-D10. references.pattern -> reference_pattern. references.paths and references.exclusions: UNMAPPED. Set A scans every non-declaration file for reference_pattern, including approvals/ and authority/ files the runner writes. This is broader than Set B's declared reference scope.
M-D11. kind LABEL: Set A has no namespace kind. Default (WO_M3X_LABEL_NAMESPACE=keep): the LABEL namespace is passed as a Set A namespace with paths, reference_pattern and no assignment_pattern. Set A then reports "assignment acquisition not configured for: LABEL" and assessment_status NOT_CONFIGURED for the whole run.
       Variant (WO_M3X_LABEL_NAMESPACE=omit): the LABEL namespace is dropped from the compiled declaration. This variant was run separately and is labeled as such; it removes a declared namespace and is not the faithful mapping.
M-D12. claims: UNMAPPED (no Set A declaration field).

## Output (Set A wire -> Set B wire)

M-O1. base_commit -> base_tip; head_commit -> head.
M-O2. declaration_migrations (list) -> declaration_migration {"changes": list}. detected, separate_review_required and gate_disposition are not derived.
M-O3. history (list of per-identifier entries) -> history {"identifiers": list}. boundary and claims not derived.
M-O4. records[].previous/new_assignment_location[]: blob -> blob_sha, lines -> line_range; structural_locator X -> "record:" + X (Set B's declared structural_rule identifier_prefix, which Set A cannot express; Set A emits the record_start capture, the identifier). VOID left as VOID.
M-O5. records[].previous/new_semantic_reference: Set A list of raw strings -> list of {raw, canonical, extraction_rule, declaration_version, sha256}, taken from the matching Set A previous/new_bindings[].semantic_reference {raw, canonical, rule, rule_version}; sha256 = sha256(UTF-8 of Set A's canonical). This is the one computed value. Set A canonical is the literal raw string, so where Set B would have trimmed or NFC-normalized, the digests differ and the Set B runner sees that.
M-O6. assignment_declaration_reference and declaration_digest -> also exposed as declarations [{"assignment_declaration_reference": anchor (blob -> blob_sha, lines -> line_range), "declaration_digest", "version"}], so the runner's base-pinning check can find Set A's own anchor.
M-O7. Everything else is passed through with Set A names and shapes. NOT mapped: coverage_status (A dict vs B string), permitted_cardinality (A {min,max} vs B int), findings, blocking, previous/new_record_metadata, previous/new_binding (B sha256 bindings), reference_counts, authorization_required, configuration_status vocabulary, gates line wording in check() notes.
M-O9. Every other evidence anchor anywhere in the result (any object with revision and path plus blob or lines, for example records[].evidence_references[], bindings[].location, exclusion evidence locations): blob -> blob_sha, lines -> line_range. Key names only; structural_locator is prefixed only in assignment locations (M-O4) and history episode locations (M-O10).
M-O10. history episodes: origin_commit -> origin (rename); assignment_locations = location of each Set A episode binding whose location.revision equals the episode origin_commit (renamed per M-O4); semantic_references = the same bindings' semantic_reference shaped per M-O5. Set A's episode bindings list every revision in the episode, while Set B's episode locations are the original binding, so the adapter keeps the Set A bindings observed at Set A's own origin revision. Values are Set A's own; nothing is inferred. If origin_commit is VOID, no binding matches and both lists are empty.
       M-O9 and M-O10 were added after the first B/A run, and the origin-revision filter in M-O10 after the second, showed the runner rejecting every record's evidence_references (no blob_sha key) and every history episode (no origin key) although Set A had emitted the same content under its own names. The runs reported in results/ use these rules.
M-O8. Added key wo_m3x_adapter {adapter, target_module_sha256, declaration_translations, label_namespace_policy, unmapped_inputs}.
