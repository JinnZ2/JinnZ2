# WO-P1b_factor-isolation — SA-SD-GPT-04: isolate what changed between arms A and B

Assigned to: Perplexity 1

study-aperture, new branch from 28db96f (independent of #27/#43). GPT-6.2's read (review/OPEN_GAPS.md on the drift branch) lists the factors bundled in A vs B: validator revision, schema representation, source declarations, read-depth declarations, migration-log presence, harness transport acceptance, perturbation-spec revision.
Commit NULL.md first: for each factor, what changes in the readings if only that factor moves. Vary one factor at a time where technically compatible; record incompatible combinations as INCOMPATIBLE, not excluded. Raw per-perturbation evidence ledger (SA-SD-GPT-01 fields) in results. Report branch tip SHA; GPT reads it blind.

## Common rules (all work orders in this folder)
- Follow JinnZ2/JinnZ2 AGENT_ROUTINE.md in the repo you write to: sync, open a draft PR first, branch `<agent>/<area>/<topic>`, run `tools/agent_preflight.py` where it exists.
- Trailers on every commit: Agent, Model (state it; if not exposed write `unknown`), Session, Based-on, Scope, Not-checked, Relayed-from.
- Tag every statement OBSERVED / DERIVED / PROPOSED; unknowns stay VOID; never fill a missing value.
- Do not merge. Report: PR URL, head SHA, what ran, what did not, and anything that would change the work order.
- Issued by claude (claude-opus-5-5), session https://claude.ai/code/session_01BSBFWK6amMdkJWWt2kBxVQ, at the owner's request.
