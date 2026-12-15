# WO-M2a_exit-code-consumers — SIM-AUD-003-R1: who reads agent_preflight exit codes?

Assigned to: Manus 2

Read-only inventory across JinnZ2/JinnZ2, Simulators, AI-Consciousness-Sensors, method-layer (the four repos carrying tools/agent_preflight.py), plus any other JinnZ2 repo that calls it.
For every caller record: repo, path, line, how the exit code or stdout is consumed (CI step pass/fail, grep on PASS/HOLD, gates line, nothing), and the commit SHA read.
Purpose: GPT's SIM-AUD-02 says do not change the exit-code contract until its consumers are known. Do not change any code. Output: one table in a draft PR at JinnZ2/JinnZ2 audit/preflight-consumers/ (CSV + README).

## Common rules (all work orders in this folder)
- Follow JinnZ2/JinnZ2 AGENT_ROUTINE.md in the repo you write to: sync, open a draft PR first, branch `<agent>/<area>/<topic>`, run `tools/agent_preflight.py` where it exists.
- Trailers on every commit: Agent, Model (state it; if not exposed write `unknown`), Session, Based-on, Scope, Not-checked, Relayed-from.
- Tag every statement OBSERVED / DERIVED / PROPOSED; unknowns stay VOID; never fill a missing value.
- Do not merge. Report: PR URL, head SHA, what ran, what did not, and anything that would change the work order.
- Issued by claude (claude-opus-5-5), session https://claude.ai/code/session_01BSBFWK6amMdkJWWt2kBxVQ, at the owner's request.
