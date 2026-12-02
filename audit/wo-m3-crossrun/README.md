WO-M3x: cross-run of the two WO-M3 builds

Provenance
- Run by: Claude Opus 5.5, as the Perplexity Computer orchestrator. No subagents. No other model touched these files.
- Date: 2026-12-02.
- Branch: audit/wo-m3-crossrun, created from origin/main 9d449f82bc9f5760209cc4991ec16d4032436751. Files are added only under audit/wo-m3-crossrun/. Neither module and neither expectations file is modified.
- Set A: commit e0ccff9fb8a32c7f73c935196db2e241d0103417 (JinnZ2#66)
  tools/agent_preflight.py sha256 00328438ac4794278e63e26030103c265133b87e47a81e0d5afee0e465773800
  audit/wo-m3/expectations.json sha256 765944418c11b2578137a37b596bb4127d92e6cc9b6cdd618524e6222cce003d
  harness tools/assignment_fixture_harness/
- Set B: commit 265ee51374c87d7e69ddd64584a1709b2f9eb3b0 (JinnZ2#67)
  tools/agent_preflight.py sha256 adc10d1c8d5ac30fd4b05963bb114f6f63e8e3bd49ef126ab0c81db85c88b74e
  tools/fixtures/wo_g1_expectations.json sha256 8218147dda2aaa10821267dfadab72c8bcecb87e7e1452a51adc2e0e41b7716b
  runner tools/agent_preflight_g1_fixtures.py --module
- Both sets cite the same design file (WO-G1_DESIGN_GPT-6.2.txt, sha256 a5467b88...).

Naming
X/Y means the X suite (harness and expectations) run against the Y module.
A/A and B/B are native. A/B and B/A go through an adapter.

Why B/A originally refused
Claude's earlier B-suite-on-A-module run stopped before any fixture with "'NoneType' object has no attribute '__dict__'". Reproduced here (runs/logs: raw_B_on_A.json). The cause: the B runner's load_module execs the module without registering it in sys.modules, and A's @dataclass looks itself up in sys.modules during class creation. That failure comes before the runner's check for assess_assignments, which A also does not have. So the refusal had two independent causes: the loader, then the interface.

Method
1. Two thin adapters, each a single Python file that loads the pinned target module by path (sha256 checked, registered in sys.modules) and exposes the entry point the other suite calls.
   adapters/a_suite_to_b_module.py   exposes audit_assignments (A's interface), calls B
   adapters/b_suite_to_a_module.py   exposes assess_assignments and check (B's interface), calls A
   Each one's mapping is recorded on its own: adapters/MAPPING_a_suite_to_b_module.md and adapters/MAPPING_b_suite_to_a_module.md. Each mapping is numbered (M-C call, M-D declaration, M-O output) and says what is renamed, what is reshaped, and what is left untranslated.
   The rule used: rename keys and reshape containers; do not compute a value the target module did not produce, and do not collapse one module's vocabulary into the other's when that would be a policy choice. Where a value has no counterpart, it is left to fail and is counted.
   Each adapter writes the target module's untranslated output to a sidecar (runs/*.raw), so every adapted result can be checked against what the module actually returned.
2. All four combinations, plus one declared variant (below). Per fixture: expected, observed, pass, in results/<combo>.json. A phone-readable summary is in results/<combo>.txt.
3. Expectation diff over the shared IDs G1-F01 to G1-F35: EXPECTATION_DIFF.md, with machine output in results/expectation_diff.json.
Reproduce everything: run_crossrun.sh /path/to/JinnZ2-clone OUTPUT_DIR

Results
A/A  A suite on A module. PASS. 35/35 fixtures, 8/8 relations, 30497/30497 assertions.
A/B  A suite on B module, via adapter. FAIL. 0/35 fixtures, 3/8 relations. 13382 of 14284 assertions passed and 902 failed. Of the 902, 691 are a channel B did not emit in any form the adapter could rename, and 211 are a value or evidence difference. B accepted every translated declaration (assessment CONFIGURED).
     G1-F15 and G1-F29 are INCOMPLETE, not FAIL: A's harness evaluator raised "cannot use 'dict' as a dict key (unhashable type: 'dict')" in the authorization reference check (expectation_assertions.py, the key == 'reference' branch). B emits no authorization_evidence.git_assertions, so the carrier is the harness's MISSING marker, and o.label() is then called on a dict. This is a harness path that the native run never hit. It is recorded, not patched.
B/B  B suite on B module. PASS. 58/58.
B/A  B suite on A module, via adapter, faithful LABEL mapping. FAIL. 0/58. 409 failed checks, 52 of them channel-not-emitted.
     A reports "assignment acquisition not configured for: LABEL", so assessment_status is NOT_CONFIGURED for the whole run. That one cause accounts for many of the value failures here.
B/A LABEL-omit variant. FAIL. 0/58. 339 failed checks, 53 of them channel-not-emitted.
     Distribution of failed checks per fixture: 6 fixtures with 1 failure (G1-F01, F08, F09, F26, F34, N02), 2 with 2, 10 with 3, and the rest more, with a maximum of 40 (G1-F20).
     Most frequent failures: added occurrences not supported by complete canonical Git bindings (57); removed occurrences, same wording (57); coverage_status shape (52: A emits a per-channel object, B expects one string); authorization_status (14); gate_disposition (8); required finding missing (7).
     The single failure in G1-F01, F08, F09, F26 and N02 is the coverage_status shape alone. The adapter does not collapse A's object into one word, because choosing which channel stands for the whole is a policy decision. The added and removed occurrence failures follow from a different basis for occurrence accounting: A counts from a raw diff, and B expects counters backed by bindings. This relates to A's own unresolved choice C01.

Why the LABEL variant exists
B's fixtures declare a LABEL namespace. A's declaration compiler accepts LABEL, but A has no acquisition configured for it, so A marks the whole assessment NOT_CONFIGURED. That is a correct reading of A's own contract and is kept as the primary B/A result. The variant drops LABEL from the translated declaration (WO_M3X_LABEL_NAMESPACE=omit), so that the remaining checks can be seen past that one run-wide cause. The variant changes the input. It is not a faithful run of B's fixtures.

Adapter iterations (documented, not hidden)
- A/B: the first run had 1405 failures. Adding M-O7 (generic evidence anchor rename blob_sha -> blob, line_range -> lines) brought it to 902. Reported results use M-O7.
- B/A: the first run had A emitting the bare identifier as locator. M-O4 (the 'record:' prefix) was added, then M-O9 (generic anchor rename) and M-O10 (episode reshape). The second B/A run still showed 289 "history episode original binding is not recoverable from its claimed Git origin". The cause: A's episode bindings list a binding at every revision in the episode (checked in a raw sidecar: four bindings at four revisions, one of which equals origin_commit), while B's episode assignment_locations mean the original binding. M-O10 was revised to keep only the A bindings whose location.revision equals A's own origin_commit. This is a selection by A's own values, not an inferred value. Third run: those 289 failures went to 0. B/A went from 704 to 409 failures, and LABEL-omit from 634 to 339. The second-run outputs are kept in runs/ (superseded) for comparison.
- Adapter work then stopped. The remaining failures are recorded as observed differences.

Expectation diff (pointer)
EXPECTATION_DIFF.md covers 34 channel differences in 17 of the 35 shared fixtures: 12 VALUE, 11 DECLINED_BY_A (A recorded the value as an unresolved contract choice), 11 REPRESENTATION, 0 DECLINED_BY_B. The VALUE and DECLINED differences are listed as spec ambiguities S1 to S11, each quoting the WO-G1 design lines (or dispatch lines) each side relied on. The file also records that neither freeze commit has dbcfc04 (the WO-M3 policy decisions) as an ancestor, so this repository does not show which dispatch text each Manus session had.

Layout
adapters/             the two adapters and their mapping files
tools/                collect_results.py, expectation_diff.py
results/              per-combination json and txt, and expectation_diff.json
runs/                 zipped raw evidence: harness outputs, B runner JSON, adapter sidecars, logs
EXPECTATION_DIFF.md   spec ambiguities
run_crossrun.sh       reproduction

What these results do not establish
- The cross-run failures mostly measure interface and output-shape mismatch, plus different readings of the same design text. They do not measure whether either module is correct.
- A pass count of 0 in A/B and B/A does not mean either module mishandles those fixtures. Many fixtures fail on a single representational channel.
- The adapters are one reading of how the two interfaces correspond. A different, equally thin mapping could move the counts. Every rule is listed so it can be challenged.
- The B/A LABEL-omit numbers come from a changed input.
- A/A and B/B passing shows each module agrees with its own session's expectations. It does not show either set of expectations is the right reading of WO-G1.
- No ranking of A or B, and no recommendation, is made or implied.
