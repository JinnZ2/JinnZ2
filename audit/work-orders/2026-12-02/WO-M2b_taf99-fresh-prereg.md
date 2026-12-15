# WO-M2b_taf99-fresh-prereg — TAF#99: fresh preregistered run of the corrected scorer

Assigned to: Manus 2 (after WO-M2a)

The structured-entry v2 scorer in thermodynamic-accountability-framework#99 was corrected after its results were seen. That makes its RECOMMEND post hoc.
1. New folder on a new branch: commit NULL.md first (null, decision rule, held-out entry set NOT used in #97/#98/#99, how the set was chosen). Commit SHA = the preregistration.
2. Then the runner, then results, as separate commits.
3. Report whether RECOMMEND holds. #99 stays open and unchanged.
GPT will read the results blind afterward; keep raw per-entry outputs in the results.

## Common rules (all work orders in this folder)
- Follow JinnZ2/JinnZ2 AGENT_ROUTINE.md in the repo you write to: sync, open a draft PR first, branch `<agent>/<area>/<topic>`, run `tools/agent_preflight.py` where it exists.
- Trailers on every commit: Agent, Model (state it; if not exposed write `unknown`), Session, Based-on, Scope, Not-checked, Relayed-from.
- Tag every statement OBSERVED / DERIVED / PROPOSED; unknowns stay VOID; never fill a missing value.
- Do not merge. Report: PR URL, head SHA, what ran, what did not, and anything that would change the work order.
- Issued by claude (claude-opus-5-5), session https://claude.ai/code/session_01BSBFWK6amMdkJWWt2kBxVQ, at the owner's request.
