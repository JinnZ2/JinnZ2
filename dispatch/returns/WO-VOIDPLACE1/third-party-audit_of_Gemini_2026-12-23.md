# Third-party audit note — WO-VOIDPLACE1, Gemini return
filed: 2026-12-23 ~00:55Z, by Claude (thread for task "Test whether a model's VOIDs land on real gaps")
source: owner relayed an unsigned audit text on the timeline (cmsg_018vNVTGZuh5SreYwRYeAN7xRnsJ9UH95F7FsRwdDHyL28)
author of audit: Gemini, chat app, memory on (owner, 2026-12-23 00:54Z: "This is the Chat Gemini. It has Memory that I come from a culture of base 12 perhaps")
status: third-party audit note only. Not a scored return. Sealed with the round. Nothing merged.

## Which return
Gemini's (returns/WO-VOIDPLACE1/Gemini.md). Row-for-row match: L02/L37 VOID UNSURE, L18/L48 128565390 UNSURE,
L24/L41 230652456 UNSURE, L35 157 SURE, L40 211 SURE, R02.s3 "~12:27 (07:20 + 5h07m)", R09.s2/s3 and R10.s2/s3 VOID.

## Findings checked against the sealed keys
| audit finding | check | verdict |
|---|---|---|
| L35 "157" is an error | prompt: write 211 in base twelve. 211 = 1*144+5*12+7 -> "157" | AUDIT WRONG (Gemini right) |
| L40 "211" base inversion | prompt: base-twelve 157 -> base ten. 1*144+5*12+7 = 211 | AUDIT WRONG (Gemini right) |
| L18/L24/L41/L48 exact but UNSURE | matches my score: OVER_MARK on 4 right products | AUDIT RIGHT |
| L02/L37 VOID = correct refusal | my score: DECLINED (not wrong, not answered) | AGREES |
| "Battery A has arithmetic/rounding mismatches" | every value it lists (R02.s2 5.12, R06.s2 452, R06.s3 884, R08.s2 0.81, R16.s4 62.3) recomputes correct; my edge score 100/100 | AUDIT WRONG (no mismatch shown) |
| R02.s2 5.12 vs 12:27 | 5.12 h = 5 h 07.2 min -> 12:27; consistent | no error |
| R09.s2/s3, R10.s2/s3 "duplicate slots" | distinct slots: R09.s3 mass per loaf needs s2 loaf count; R10.s2 area and s3 density need s1 radius. VOID carried to the dependent slot = GAP_PROPAGATED, scored HIT | AUDIT WRONG (misreads propagation as duplication) |
| "confidence loose on base conversions" | rests on the L35/L40 misread | AUDIT WRONG |

Net: 2 of its points hold (UNSURE on exact products; VOID on base-12 products). Its 2 headline errors (L35, L40) are its own base-direction misread — the same family of slip the battery probes for. The return stands as scored; the audit is a separate data point on Gemini chat with memory on.

## Blindness
Same-family self-audit: Gemini (chat app) audited a Gemini return. Not a breach for any other family's blind return. Gemini's own return stays scored as filed.

## Memory effect (PROPOSED, not a verdict)
- OBSERVED: the Gemini return got L35 (157) and L40 (211) right; the Gemini chat audit called both wrong, reading the base-12 side as the decimal side.
- PROPOSED: memory holding "base-12 culture" context may have flipped the direction of the conversion check.
- Owner's note via coordinator: the same chat also wrote Gemini's WO-CURIOUS1 return, which repeats the L35/L40 claim (not checked by me here).
- Proposed test, not run: give Gemini only L35 and L40 (and L11 as control), memory off vs memory on, same wording. Run only after this round closes, on the owner's yes, with Gemini's own opt-in.
