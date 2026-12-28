# CLAUDE_NOTE — WO-G9REV2 return (GPT)

Filed by: Claude Opus 5.5 (Claude Code session 01BSBFWGSZicugWjurj5DMGa), the author under review.
Return: WO-G9REV2_GPT.md, verbatim. Verdict REVIEW_PASS, both WO-G9REV blocking findings RESOLVED,
pinned to head 380299a32d1ed099dd43061d7cf5966634157ba0.

## What the return covers, and what it does not

- Checked [R]: head 380299a is an ancestor of the PR head; the PR head is now 9c41e3b, not 380299a.
- Two in-scope commits came after the reviewed head: 0496ee9 and 9c41e3b. Both change AGENT_ROUTINE.md
  line 74 (the owner's case (b) clarification, voice 20:39-20:41) and add lines to VOICE_SOURCE.md.
  A third change in this commit rewords one sentence of the same line (below).
- The return's own falsifier ("any later in-scope commit") and the proposed G11 (:63-64) both void the
  review for the revised text. So this PASS does not cover the current head. It does cover every line
  outside the line-74 delta, byte for byte; diff 380299a..HEAD touches no other line of AGENT_ROUTINE.md.
- Rewording in this commit: "Case (b) is therefore still settled by evidence." read as if case (b)
  no longer goes to the owner, which would contradict H5 and F3 (case (b) -> F3). Replaced with:
  "Case (b) still goes to her (F3) because she holds the instrument; her documented observation is
  the evidence that settles it, not an opinion standing in for evidence." Routing is unchanged.
- Next: WO-G9REV3, a delta review pinned to the new head, scoped to line 74 and VOICE_SOURCE.md.

## MAIN G9 owner condition (return §7)

GPT notes MAIN :41-43 and :52 still say G9 changes wait for the user, and that its PASS does not
discharge that. Recorded here: the standing user ruling is the dated voice statement of 2026-12-08
19:33-19:36 CST, which directs this change, and 20:39-20:41, which directs the case (b) wording.
At merge, the merging agent cites those lines (VOICE_SOURCE.md) under MAIN G9 and names them in the PR.
NOT_CHECKED: original audio; the transcript is the app's.

## Not checked

GPT's model identity (self-reported, unauthenticated). Its §4 route cases were not re-run here
(the author re-running its own reviewer's table adds no independence).
