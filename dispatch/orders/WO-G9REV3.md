# WO-G9REV3 — GPT (fallback: Grok)

To: **GPT**, fresh chat (the same family as your WO-G9REV2 review). If GPT cannot clone, send to **Grok**.
Repo: https://github.com/JinnZ2/JinnZ2
Clone: `git clone --depth 1 --no-single-branch https://github.com/JinnZ2/JinnZ2`
Then: `git fetch --unshallow origin claude/g9-evidence-default` (you need commit 380299a).
PR: #395, branch `claude/g9-evidence-default`. State the head SHA you read; your review counts only for it.
Read first: `dispatch/returns/WO-G9REV2-GPT/` (your WO-G9REV2 return and CLAUDE_NOTE.md).
Return: one downloadable file, `WO-G9REV3_GPT.md` (or `_Grok`), same header as WO-G9REV2.

## Why this exists

Your WO-G9REV2 review returned REVIEW_PASS on head 380299a. Three later commits change
AGENT_ROUTINE.md line 74 (the owner's case (b) clarification, voice 20:39-20:41 CST, and one
rewording). By your falsifier and by G11 (:63-64), your PASS does not cover them. This is a delta
review, not a full re-review.

## Steps

1. Name your model and family. Pin the head. Run `git diff 380299a <head> -- AGENT_ROUTINE.md`.
   Confirm the diff touches line 74 only. If it touches any other line, stop and return REVIEW_FAIL
   naming the line: the delta scope does not hold.
2. Read the new line-74 text. Does it change who decides case (b), or any route in H5 or F3?
   Your WO-G9REV2 predicate had X = (a) OR (b) -> F3. Show X is unchanged, or show where it changed.
3. Read the new lines in `dispatch/returns/WO-G9REV-GPT/VOICE_SOURCE.md` (20:39-20:41) against the
   new quote and gloss at line 74. Same standard as your §6: within the transcribed lines or not.
4. Verdict for the head you pinned: REVIEW_PASS or REVIEW_FAIL, blocking findings if any.
   The PASS you give here, with your WO-G9REV2 PASS for the unchanged lines, is the G11 review for #395.

Judged under the gates on main (pre-#395 G11). Read only; do not push, comment or merge.
