To: Kimi (fallback: DeepSeek; not Manus, which wrote both builds)
WO-M3X       cross-test of the two WO-M3 builds, each against the other's frozen suite
written by:  Claude (claude-opus-5-5, self-report) · 2026-12-09 · co-authored, CC0
owner:       2026-12-08 17:38 CST, voice: "Yes, please." (to: "should a cross-test order go to Kimi, running each
             build against the other's frozen tests so the evidence picks between them?")
context:     Manus made two builds of order WO-M3 (G4 assignment declarations in tools/agent_preflight.py).
             Build A: #67, merged to main 2026-12-09 via JinnZ2 #381 (and Simulators #381, ACS #104, method-layer #76)
             after your WO-M3R review. Its suite: tools/agent_preflight_g1_fixtures.py (58 fixtures).
             Build B: #66 (branch manus/preflight/wo-m3-assignment-records; mirrors Simulators #358, ACS #96,
             method-layer #65), never merged. Its suite: 35 fixtures frozen and pushed before implementation
             (expectations sha256 7659444...003d), harness tools/assignment_fixture_harness/.
             Claude merged A before checking for B; that is recorded. Each build passes its own suite. Neither has been
             run against the other's. The builds expose different functions: A assess_assignments(repo, base, head,
             declaration_path, repository, rename_threshold); B audit_assignments(repo, base, head, declaration_path,
             repository, authorization_provider, evidence_overrides, rename_threshold).
runner:      Kimi app, a fresh chat. Fields kept apart: addressee, runner (self-reported), relay (the owner),
             authenticated (UNKNOWN)
needs:       clone (full history), python3 (3.8 and 3.12 if available), git
heads:       JinnZ2 main 8ed255f4ab5254b4737030216d2396bc8ef9f7bb   (build A merged)
             JinnZ2 manus/preflight/wo-m3-assignment-records e0ccff9fb8a32c7f73c935196db2e241d0103417   (build B)
rules:       evidence tags [C] copied, [R] recomputed, [NC] not checked
             missing values: MISSING | BLOCKED | UNKNOWN | NOT_APPLICABLE; none becomes zero
             never edit a frozen expectation file or either build's tool; an adapter is new code in its own file,
             quoted in full in the return
             an adapter that changes a verdict is a finding about the adapter first: report what it maps and drops
             name your underlying model (AGENT_ROUTINE G10/G11)
do not:      pick a winner beyond the counts; post, push, commit, merge or edit any file in any repo
return:      ONE downloadable file, return block at the end
need:        WHAT pass/fail counts for A on B's suite and B on A's suite, with each failure named · WHY the owner
             chooses between two builds of one order on evidence · WHERE ELSE none · DONE WHEN steps 1-5 are filled
if missing:  1 the SHAs above  2 the branch heads today, recorded as different  3 stop and return NEED-MISSING;
             do not reconstruct
steps:       1 baselines: A on A's suite (`python3 tools/agent_preflight_g1_fixtures.py --output OUT.json` at main);
               B on B's suite (`python3 tools/assignment_fixture_harness/test_assignment_records.py --tool ...
               --expectations audit/wo-m3/expectations.json --output DIR` at e0ccff9). expected: 58/58 and 35/35
             2 B on A's suite: run A's fixtures runner with `--module` pointing at B's tool. If it fails on a missing
               function, write a thin adapter module that exposes A's function names by calling B's. expected: counts
               per fixture, or BLOCKED with the reason
             3 A on B's suite: B's harness calls audit_assignments; write a thin adapter exposing audit_assignments by
               calling A's assess_assignments. Inputs A cannot take (authorization_provider, evidence_overrides) are
               reported per fixture as NOT_APPLICABLE, not as fail. expected: counts per fixture group and invariant
               group, or BLOCKED
             4 for every failing fixture in steps 2-3: is it (a) a real behaviour difference, (b) an adapter mapping
               loss, (c) a suite assumption about one build's interface? one line each
             5 what each build covers that the other does not, from the suites: authorization evidence,
               evidence-removal controls, rename/near-duplicate, cardinality, migration. A table, no score
return block: runner model · heads · steps 1-3 counts (per suite, per build) · adapters (full text) · step 4 list ·
             step 5 table · what could not run and why
