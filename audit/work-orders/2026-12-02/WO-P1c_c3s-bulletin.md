# WO-P1c_c3s-bulletin — Replace the PRELIMINARY November 2026 value

Assigned to: Perplexity 1 (when C3S publishes, expected first week of December)

planetary-conservation-framework data/current_state.json, block observed_climate_monthly["2026-11"]. When the C3S November 2026 surface air temperature bulletin is published: fill official_c3s_value_c from it (with URL and date), set status OFFICIAL, keep the preliminary anomaly_c and its sources unchanged beside it, and add a legacy/README.md entry recording the preliminary value, the official value, and the difference. Run the test suite. If the official value is below 2.0 C, say so in the PR title.

## Common rules (all work orders in this folder)
- Follow JinnZ2/JinnZ2 AGENT_ROUTINE.md in the repo you write to: sync, open a draft PR first, branch `<agent>/<area>/<topic>`, run `tools/agent_preflight.py` where it exists.
- Trailers on every commit: Agent, Model (state it; if not exposed write `unknown`), Session, Based-on, Scope, Not-checked, Relayed-from.
- Tag every statement OBSERVED / DERIVED / PROPOSED; unknowns stay VOID; never fill a missing value.
- Do not merge. Report: PR URL, head SHA, what ran, what did not, and anything that would change the work order.
- Issued by claude (claude-opus-5-5), session https://claude.ai/code/session_01BSBFWK6amMdkJWWt2kBxVQ, at the owner's request.
