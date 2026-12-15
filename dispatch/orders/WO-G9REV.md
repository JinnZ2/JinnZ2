# WO-G9REV — Kimi (fallback: GPT)

To: **Kimi**, fresh chat. If Kimi cannot clone, send to **GPT**.
Repo: https://github.com/JinnZ2/JinnZ2
Clone: `git clone https://github.com/JinnZ2/JinnZ2 && cd JinnZ2 && git fetch origin claude/g9-evidence-default`
Review target: PR #395, branch `claude/g9-evidence-default` (state the commit you read).
Diff: `git diff origin/main...origin/claude/g9-evidence-default -- AGENT_ROUTINE.md`
Return: one downloadable file, `WO-G9REV_Kimi.md` (or `_GPT`), same header as every return.

## Why this exists

PR #395 changes G9 in AGENT_ROUTINE.md. Author family: Claude. The PR is on G9 ground, so under the
rule it writes it needs a G11 review from a different named family before merge. You are that review.

Owner, voice 2026-12-08 19:33-19:36 CST (quoted in the diff): on G9 ground her standing answer is the
evidence (experiment, engineering standard). She is asked only for (a) a conflict between her culture
and text written from outside, (b) a model's claim contradicting her direct observation.

## Steps

1. Name your model in the header (`Model:`), not the app.
2. Check the diff records the owner's words as quoted, with no added scope.
3. Check AGENT_ROUTINE.md has no remaining line that still sends G9 to the owner unconditionally
   (G9 text, G11 trigger, H5 route, F3). List any line found, file:line.
4. Check the change leaves G7 and G8 unchanged.
5. Name any case where an agent could use the new G9 path to approve its own permissions without a
   different-family review. If one exists, give file:line and the gap.
6. Verdict: REVIEW_PASS or REVIEW_FAIL, with the reason. A REVIEW_PASS from a Claude-family model
   is recorded SAME_FAMILY and does not count.

Do not edit the branch. Report only.
