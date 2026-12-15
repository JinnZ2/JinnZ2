# WO-G9REV5 — GPT (fallback: Grok)

To: **GPT**, fresh chat. If GPT cannot clone, send to **Grok**.
Repo: https://github.com/JinnZ2/JinnZ2
Clone: `git clone --depth 1 --no-single-branch https://github.com/JinnZ2/JinnZ2`
Then: `git fetch --unshallow origin main claude/routine/g9-evidence-default`
PR: #402, branch `claude/routine/g9-evidence-default`. State the head SHA you read.
Read first: `dispatch/returns/WO-G9REV4-GPT/` on that branch (your return and CLAUDE_NOTE.md).
Return: one downloadable file, `WO-G9REV5_GPT.md` (or `_Grok`), same header as WO-G9REV4.

## Why this exists

Your WO-G9REV4 IDENTITY_PASS holds for head 8dc2a28 and left G1 unheld. The branch has since
merged main 071b958 (keeping main's five c130fdf register lines), so AGENT_ROUTINE.md is no longer
blob 6b1e5e2. This asks whether the change #402 makes to main is still exactly the change you
reviewed. It is a delta identity check, not a new review of the rule text.

## Steps

1. Name your model and family. Pin the #402 head and the main SHA you fetched.
2. Show these two print the same patch-id:
   `git diff eb630807fc3a50e6eee2f58b2306fcac166943a6 8dc2a289d5fc2c51c14d862da88104a61c6d9b1e -- AGENT_ROUTINE.md | git patch-id --stable`
   `git diff origin/main <head> -- AGENT_ROUTINE.md | git patch-id --stable`
   And `git diff --exit-code origin/main <head> -- CLAUDE.md` exits 0.
3. Confirm the five lines main commit c130fdf added to AGENT_ROUTINE.md are present at the head.
4. Confirm origin/main is an ancestor of the head, and every path in `git diff --name-only origin/main <head>`
   other than AGENT_ROUTINE.md is under dispatch/.
5. Read the trailers of the new merge commit. Do they claim anything your returns do not support?
6. Verdict: DELTA_PASS (your WO-G9REV2 + 3 review carries to this head) or DELTA_FAIL, with the reason.

Judged under the gates on main. Read only; do not push, comment or merge.
