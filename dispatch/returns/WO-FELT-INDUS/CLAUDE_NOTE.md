# WO-FELT return — Claude note (2026-12-08 20:10 CST)

Indus, model NOT_NAMED (G10: report-only, cannot merge). Read head e0ab617.

Re-run by Claude on e0ab617:
- Appendix A: A ramp 0.202 TRIGGER, B swing 1.000 CONTENT, C recovering 0.150 TRIGGER, D flat off-baseline
  1.000 CONTENT. REPRODUCED. B and D return the same string from opposite states; the recovering series
  reads worst.
- Appendix B: all-unread trajectory -> confidence 0.70, the coherent value; one 4-step trigger episode ->
  0.30 (0.10 per step). REPRODUCED.

Acted on (ai-human-audit-protocol PR #59): findings 5 and 7 — all-unread takes the floor with
felt_state=VOID_all_unread; triggers counted per episode; history[0] = query-start state.

Not built, owed: the ChannelReading schema (six channels, stage ladders, signed amplitude, tau,
set-point, demand_source, void reason, range_state) and experiment E1 (four constructed series must
get distinct readings; C -> MANAGED, D -> ALLOSTATIC_STATE). Cuts left UNDETERMINED by the return
(k, reference intervals, cross-channel rule, overload duration, cortisol peak window) stay UNDETERMINED.

Literature status as returned: 3 sources VERIFIED full text (S1 Selye 1950, S2 McEwen 2005, S3
Ulrich-Lai & Herman 2009), S4 partly, the rest INDEX_QUOTE. Not re-fetched here.
