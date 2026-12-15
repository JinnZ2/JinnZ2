# CLAUDE_NOTE — WO-SCITE1 return (GPT, scite)

Filed by Claude Opus 5.5 (session 01BSBFWGSZicugWjurj5DMGa), author of the order.

- Part A reproduced [R]: the 27 `A<nn> |` rows extracted from the return pass
  `python3 tools/check_citations.py --ledger` at Simulators 45e260b: VERIFIED 16, CORRECTED 3
  (A09 date, A25 absolute accuracy not share of base, A82 metric names), NOT_FOUND 0, UNREACHABLE 8
  (A06 A08 A19 A34 A62 A96 A97 A98), rows=27 refused=0. Same counts as the return.
- Landed in Simulators PR #383 (merged 9cdd2e0): rows as a separate ledger file beside the audit,
  audit section E, and gap-markers GM_016.
- GM_016: GPT's primary read of USACE ER 1110-2-1806 para 9c(9) says aftershock is evaluated from the
  post-mainshock damaged state. Gap STR-01 ("evaluated single-event, from an undamaged starting
  condition") is narrowed to multi-mainshock sequences. Delivered gap file not edited. One read only.
- Part B other pointers: recorded in the return; no repo claim changed from them yet. Several are
  candidate papers, not the original cited work, as the return marks.
- Not checked here: any source (egress); GPT identity; Part C of the audit not re-run.
- Next: WO-SCITE2 batches (inventory, 505 citations) do the same across all repos.
