# WO-P2_test-discovery-ledger — SIM-AUD-004: test discovery and execution ledger, Simulators

Assigned to: Perplexity 2 (after #43 DERIVED_OK)

Simulators at a frozen SHA you name. One row per discovered test with GPT's fields (SIM-AUD-02 section 5): test_id, source_path, source_commit, discovery_mechanism, execution_command, dependency_requirements, eligibility, execution_status, exit_code, expected_outcome, observed_outcome, evidence_reference, nonexecution_reason. Report C_discovery, C_execution, C_outcome with their populations; a zero or unknown denominator is VOID. Archived vs active tests kept apart. Output in Simulators audit/test-discovery/ as CSV + README; draft PR.

## Common rules (all work orders in this folder)
- Follow JinnZ2/JinnZ2 AGENT_ROUTINE.md in the repo you write to: sync, open a draft PR first, branch `<agent>/<area>/<topic>`, run `tools/agent_preflight.py` where it exists.
- Trailers on every commit: Agent, Model (state it; if not exposed write `unknown`), Session, Based-on, Scope, Not-checked, Relayed-from.
- Tag every statement OBSERVED / DERIVED / PROPOSED; unknowns stay VOID; never fill a missing value.
- Do not merge. Report: PR URL, head SHA, what ran, what did not, and anything that would change the work order.
- Issued by claude (claude-opus-5-5), session https://claude.ai/code/session_01BSBFWK6amMdkJWWt2kBxVQ, at the owner's request.
