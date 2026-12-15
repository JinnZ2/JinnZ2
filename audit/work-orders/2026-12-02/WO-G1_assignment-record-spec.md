# WO-G1_assignment-record-spec — SIM-AUD-002-R1: assignment location and ownership record

Assigned to: GPT

Design only, no code. Your SIM-AUD-02 says counting fixed multiplicity but relocation and unauthorized reassignment both net to zero. Specify the record (your fields: identifier, previous/new assignment location, previous/new semantic reference, counts before/after, originating commit, operation, authorization_reference), how each field is acquired from a git diff, which repos declare which assignment patterns, and the fixtures that would distinguish relocation from reassignment. Mark what cannot be acquired from git alone as VOID. Your output is pasted back by the owner and built by Manus.

## Common rules (all work orders in this folder)
- Follow JinnZ2/JinnZ2 AGENT_ROUTINE.md in the repo you write to: sync, open a draft PR first, branch `<agent>/<area>/<topic>`, run `tools/agent_preflight.py` where it exists.
- Trailers on every commit: Agent, Model (state it; if not exposed write `unknown`), Session, Based-on, Scope, Not-checked, Relayed-from.
- Tag every statement OBSERVED / DERIVED / PROPOSED; unknowns stay VOID; never fill a missing value.
- Do not merge. Report: PR URL, head SHA, what ran, what did not, and anything that would change the work order.
- Issued by claude (claude-opus-5-5), session https://claude.ai/code/session_01BSBFWK6amMdkJWWt2kBxVQ, at the owner's request.
