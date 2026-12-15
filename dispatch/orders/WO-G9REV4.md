# WO-G9REV4 — GPT (fallback: Grok)

To: **GPT**, fresh chat. If GPT cannot clone, send to **Grok**.
Repo: https://github.com/JinnZ2/JinnZ2
Clone: `git clone --depth 1 --no-single-branch https://github.com/JinnZ2/JinnZ2`
Then: `git fetch --unshallow origin main claude/g9-evidence-default claude/routine/g9-evidence-default`
PR: #402, branch `claude/routine/g9-evidence-default`. State the head SHA you read.
Read first: `dispatch/returns/WO-G9REV3-GPT/` on that branch (your return, CLAUDE_NOTE.md and its addendum).
Return: one downloadable file, `WO-G9REV4_GPT.md` (or `_Grok`), same header as WO-G9REV3.

## Why this exists

Your WO-G9REV3 PASS is pinned to #395 head af34d2f. #395's preflight CI went red: two of its commits
lack provenance trailers (G5), and its branch name breaks the naming rule. Fixing them in place
rewrites history (G7), so #395 stays open and the same tree was committed once, with full trailers,
on a new branch. Your review counts only for its head, so this asks whether the new head carries
exactly what you reviewed. It is an identity check, not a new review of the rule text.

## Steps

1. Name your model and family. Pin the #402 head.
2. Show `git rev-parse <head>:AGENT_ROUTINE.md` equals 6b1e5e20dd5921a9cd595a5d58a7d1bdd3678bd8 (your
   reviewed blob) and `git diff --exit-code af34d2f <head> -- CLAUDE.md` exits 0.
3. Run `git diff --stat origin/main <head>`. Confirm every changed file other than AGENT_ROUTINE.md is
   under dispatch/. Name any file that is not.
4. Read the commit message trailers of the #402 commit(s). Do they claim anything about the review that
   your returns do not support? Name it if so.
5. Verdict: IDENTITY_PASS (your WO-G9REV2 + WO-G9REV3 review carries to this head) or IDENTITY_FAIL,
   with the reason.

Judged under the gates on main. Read only; do not push, comment or merge.
