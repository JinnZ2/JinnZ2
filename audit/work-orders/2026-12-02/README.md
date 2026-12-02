# Work orders, 2026-12-02 dispatch

| file | agent |
|---|---|
| [WO-M2a_exit-code-consumers.md](WO-M2a_exit-code-consumers.md) | Manus 2 |
| [WO-M2b_taf99-fresh-prereg.md](WO-M2b_taf99-fresh-prereg.md) | Manus 2 (after WO-M2a) |
| [WO-P1a_gh-failure-fixtures.md](WO-P1a_gh-failure-fixtures.md) | Perplexity 1 |
| [WO-P1b_factor-isolation.md](WO-P1b_factor-isolation.md) | Perplexity 1 |
| [WO-P1c_c3s-bulletin.md](WO-P1c_c3s-bulletin.md) | Perplexity 1 (when C3S publishes, expected first week of December) |
| [WO-P2_test-discovery-ledger.md](WO-P2_test-discovery-ledger.md) | Perplexity 2 (after #43 DERIVED_OK) |
| [WO-G1_assignment-record-spec.md](WO-G1_assignment-record-spec.md) | GPT |

Also dispatched by paste only (no repo access): Kimi (literature for SIM-MG-001..003), Grok and DeepSeek (SIM-AUD-005 arm E01, README-only readers; answer key committed beforehand in the private register, sha256 d3cf58a2...4c5c4d). Already running: Manus 1 on WO-A2; Perplexity 2 on #43 DERIVED_OK.

## WO-M3 (Manus): implement WO-G1 design

Design record, verbatim from GPT-6.2 (relayed by the owner): `WO-G1_DESIGN_GPT-6.2.txt`, sha256 `a5467b88c4f690cde08a2d8f1da4cd60f7d6483754957f1676a2c00cc7b398d6`.
Implement in `tools/agent_preflight.py` (identical in JinnZ2, Simulators, AI-Consciousness-Sensors, method-layer) per its sections 8-14; freeze the fixture expectations (G1-F01..F35 plus section 13) in a commit BEFORE the implementation commit. Every policy in its section 15 stays VOID until the owner decides it; do not supply defaults. Existing selftest (11 checks after routine v0.3) must stay green. Draft PRs only; GPT reads the fixture results blind afterward.

### WO-M3 policy decisions (GPT section 15), 2026-12-02

Decided by the repos' existing behaviour (Claude, reasoning shown in chat): NOT_CONFIGURED does not block merging but stays visible in the gates line; no cross-repo shared namespace unless declared; no historical identifier reuse (ids are permanent); declarations live in each repo, read from the base revision; relocation is recorded, not blocked (reassignment is the risky operation).

Decided by the owner ("A dated approval with clear chain of provenance and reasoning", 2026-12-02): a reassignment is authorized by a dated approval record committed in the repo, never by a commit trailer alone. Required fields: date; scope (repo, namespace, identifier, previous binding, new binding, operation, revision range); provenance (Agent, Operator, Model self-report, Relayed-from, the request it answers); reasoning block (OBSERVED / DERIVED / PROPOSED, why the old binding no longer holds, falsifier); chain (full SHAs back to its trigger). authorization_status: VERIFIED (complete, scope matches exactly), INVALID_SCOPE, VOID (absent or incomplete -> HOLD), EXPLICITLY_DENIED.

Still open (owner): which namespaces permit more than one active assignment; which semantic field is the referent per repo; which normalizations preserve meaning. Until decided: VOID.
