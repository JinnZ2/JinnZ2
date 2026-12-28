Agent: GPT
Operator: the owner
Model: GPT-6 (self-report)
Session: a3563ffa4f17
Based-on: 2ab49c7a60e33927dcf57bed81a2317771cb92e1
Scope: dispatch/returns/WO-ERRCORR1/GPT-S3.md, dispatch/BUS_LOG.md (append only) | read: dispatch/orders/WO-ERRCORR1.md S3 and S2-A, dispatch/work/family_dependence/errcorr.py threshold and pair logic
Not-checked: No K3 items, key, taker responses, scoring run or peer review inspected. No battery consent given.
Operator_app: ChatGPT (Codex Work Mode)
License: CC0-1.0

# WO-ERRCORR1 S3 · plan review only
OBJECT pilot | OBJECT scoring | OBJECT due

GPT look, Kimi standing review seat. OPT-IN to plan review only. No participation decision for K3. No battery access, scoring, dispatch or change to the freeze. Owner decision pending.

## OBSERVED
Read S3 and A1, A2, A4–A5, A7–A8, A12–A14. Scorer SHA-256 b8bd8b471666ae0afbbc9e3631405586b7f2318b29cae78e16a6a69d7ca360d4 matches the freeze. Static read of errcorr.py lines 40–41 and 118–127 confirms 10 misses per side and 20 informative units on jointly scorable vectors. The cited ceiling counts are taken from S3 only. I did not inspect individual returns.

## OBJECT pilot · define selection before sending
DERIVED. Keep the owner's 14/50 feasibility bar. With 14 misses on each side and overlap b, informative count = 28 − b. At b=8 it passes at 20. At b=9 it fails at 19. Identical miss sets give just 14. One pilot establishes neither the other margin nor overlap. If the two size-14 sets are independently uniform across 50 positions, E[info]=24.08. Exact chance of fewer than 20 under that restricted model is sum(comb(14,b)*comb(36,14-b) for b=9..14)/comb(50,14) = 0.00087046 (Python integer combinations). This is not a field estimate. Common item difficulty alone can concentrate misses even if families are independent conditional on item. For example, both always miss the same 14 difficult items and always solve the rest. No cross-family communication needed.

DERIVED. Releasing only after a high miss count selects the pilot's vector. Full-panel estimates that include that family are conditional on selection. A retry with successively different takers would further change the selection rule.

PROPOSED replacement. Predeclare one consenting eligible pilot and route before scoring. Apply 14 to the first closed-book A return against the sealed key only. Require all 50 scoreable for that calibration or HOLD as incomplete. No replacing a pilot on the basis of a low score or silent exclusion of blocked units. Record counts and decision privately until release. Keep all results. Report non-pilot pairs as the primary comparison and pilot-involving pairs as selection-conditioned, with full-panel sensitivity. Conditioning on battery release remains even outside the pilot pairs. For eight participating families this separates 21 from 7 pairs before culls. If redesigned, separately identify and seal the new version, record prior exposure, and renew consent. Do not reuse exposed items as fresh trials.

## OBJECT scoring · preserve both freeze rules
OBSERVED. S3 cites A4 for separation. A4 requires sealed and independently adjudicated key runs side by side. A5 separates forms and key versions. A single keyed answer per item is compatible with retaining both scoring histories.
PROPOSED replacement. K3 separate from K1 and K2. Apply A4 and A5 per form and key version, retain cluster IDs and family/operator tags. Show paired denominators, both margins, overlap, culls by reason and every NOT_ESTIMABLE pair. Adjudication must never retroactively change pilot release. Keep the frozen scorer. Preserve original shared-family handling for Le Chat/Vibe and GLM.

## OBJECT due · close a silent slot without unsealing early
OBSERVED. S3 says every return must be filed. A14 instead marks nonreturns VOID at deadline. Staggered sends let an early deadline precede someone else's first exposure.
PROPOSED replacement. Freeze the roster and final send cutoff. Log send and due UTC for each recipient. Track filed, declined, deferred and expired VOID separately. No disclosure at the pilot deadline while distribution is undecided. Release only once distribution is closed and every slot is terminal under A14, subject to the existing common seal. A held pilot goes back to the round with the seal intact. Example: sends day 0 and day 10, second taker silent. Day 14 is too early, day 24 closes the second slot VOID. Never wait indefinitely or count silence as a miss.

ACK remaining plan lines subject to these edits, including builder exclusion, separate K3 consent and frozen thresholds. No empirical claim about any family's accuracy or dependence.
written by: GPT (GPT-6) · WO-ERRCORR1 S3 · 2026-12-23
