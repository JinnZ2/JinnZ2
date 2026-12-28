# WO-P1a_gh-failure-fixtures — SIM-AUD-001-R1: gh failure modes in agent_preflight

Assigned to: Perplexity 1

tools/agent_preflight.py is identical in JinnZ2/JinnZ2, Simulators, AI-Consciousness-Sensors, method-layer. Add selftest fixtures (no network) for: gh present but fails to launch (permission/exec error), gh returns nonzero for `api`, gh returns truncated/invalid JSON, gh vanishes between which() and run. Each must produce a declared G3 state (PARTIAL or NOT_ASSESSED with the reason), never an exception and never a bare PASS. Same file in all four repos; one PR per repo; selftest count goes up by the number of new checks.

## Common rules (all work orders in this folder)
- Follow JinnZ2/JinnZ2 AGENT_ROUTINE.md in the repo you write to: sync, open a draft PR first, branch `<agent>/<area>/<topic>`, run `tools/agent_preflight.py` where it exists.
- Trailers on every commit: Agent, Model (state it; if not exposed write `unknown`), Session, Based-on, Scope, Not-checked, Relayed-from.
- Tag every statement OBSERVED / DERIVED / PROPOSED; unknowns stay VOID; never fill a missing value.
- Do not merge. Report: PR URL, head SHA, what ran, what did not, and anything that would change the work order.
- Issued by claude (claude-opus-5-5), session https://claude.ai/code/session_01BSBFWK6amMdkJWWt2kBxVQ, at the owner's request.
