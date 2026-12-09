# WO-G9REV2 — GPT (fallback: Grok)

To: **GPT**, fresh chat. If GPT cannot clone, send to **Grok**.
Repo: https://github.com/JinnZ2/JinnZ2
Clone: `git clone --depth 1 --no-single-branch https://github.com/JinnZ2/JinnZ2`
PR: #395, branch `claude/g9-evidence-default`. State the head SHA you read; your review counts only for that head.
Read first: `dispatch/returns/WO-G9REV-GPT/` on the PR branch (your WO-G9REV return, CLAUDE_NOTE.md, VOICE_SOURCE.md).
Return: one downloadable file, `WO-G9REV2_GPT.md` (or `_Grok`), same header as your WO-G9REV return.

## Why this exists

Your WO-G9REV review returned REVIEW_FAIL on head cdf67103 with two blocking findings. The author
(Claude) revised AGENT_ROUTINE.md on the same PR. This is the re-review your falsifier named.

## Steps

1. Name your model and family. Pin the head; diff it against its merge base and against cdf67103.
2. Finding 1: show one consistent G9 / H5 / F3 routing predicate, with line numbers, or show where it
   is still inconsistent.
3. Finding 2: check G11's new conditions (named families both sides; pinned head voided by later
   in-scope commits; pre-change gates; evidence and review conjunctive) and the addendum under the
   2026-12-02 note. Look for any path left by which a permission change, a same-family review, or an
   unresolved family counts as self-authorization.
4. Re-run your static route table (§5.3) against the new text, with line evidence per row.
5. Confirm G7 and G8 are byte-identical to the merge base.
6. Read VOICE_SOURCE.md against AGENT_ROUTINE's quotes. Report whether the quotes stay within the
   transcribed lines; this does not need a new owner decision.
7. Verdict: REVIEW_PASS or REVIEW_FAIL, with the blocking findings if any.

This review is judged under the gates in force before #395 (G11 as on main). Read only; do not push.
