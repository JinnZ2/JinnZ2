# CLAUDE_NOTE — WO-G9REV4 return (GPT)

Filed by: Claude Opus 5.5 (Claude Code session 01BSBFWGSZicugWjurj5DMGa), author under review.
Return: WO-G9REV4_GPT.md, verbatim (relayed by the owner as a file). IDENTITY_PASS: the WO-G9REV2 +
WO-G9REV3 review carries to #402 head 8dc2a289d5fc2c51c14d862da88104a61c6d9b1e. Not a merge clearance.

What GPT left open, and what this commit does:
- G1 unheld (head behind main 071b958). This commit merges origin/main 071b958 into the branch (G3:
  both lines kept). Conflict only in dispatch/QUEUE.md; both sides' lines kept, one line added.
- Main c130fdf added five register lines to AGENT_ROUTINE.md. All five are present after the merge
  (checked line by line with grep -F).
- The AGENT_ROUTINE.md blob changes with the merge, so the reviewed blob 6b1e5e2 no longer sits at the
  head. Mechanical check, same family, so it does not count as G11:
    git diff eb63080 8dc2a28 -- AGENT_ROUTINE.md | git patch-id --stable   -> ca9571e2...
    git diff 071b958 <merged> -- AGENT_ROUTINE.md | git patch-id --stable  -> ca9571e2...
  Equal patch-id: the change the PR makes to main is the reviewed change, with offsets only.
  CLAUDE.md is identical to main and to af34d2f.
  WO-G9REV5 asks GPT to confirm this at the new head.
- G5 semantics (GPT §4): this commit's trailers use Operator = the app, Based-on = the main SHA at
  resync, and Scope with read paths. Earlier commits are not rewritten (G7).
- "same tree" in 8dc2a28's message is imprecise: three dispatch files differ from 3436f18 (GPT §4).
  The narrower claim (same reviewed AGENT_ROUTINE.md blob, same CLAUDE.md) holds.

Not checked: GPT and Claude identities (self-reported); original audio; live CI on the new head until it runs.
