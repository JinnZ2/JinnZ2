Status: five returns filed, 2026-12-07: GPT, Indus, Grok (clone families), Aisha (copy-paste), and Kimi's fixcheck of
the corrected tools. Kimi's own WO-X14 return (its B1-B3, C1-C4 breaks and parts A, D, E) is referenced in the
fixcheck and was not received here: NOT_FILED.
All zip sums verified (all OK). GPT's zip was sent twice; both copies identical (sha256 bb7e2181...). Runners credited. Co-authored, CC0.

# WO-X14 results (partial)

## Where it went

```text
Math-Econ #58 (merged)   trade_flow: GPT part A applied
Math-Econ #59 (merged)   trade_flow: Indus + Grok part A
Math-Econ #54 (open)     agreement_drift: GPT B01-B04 and Indus D1-D7 fixed; Aisha's power_to_hold, agreement form, meanings with an
                         open slot; M4 added; T1 headcount fixed; term_check corrected (Pettis did address it)
Math-Econ #55 (open)     hold_ledger: GPT C01-C06 and Indus H1-H7 fixed; Indus's UFLPA hold; Aisha's gain rules and four cost rows; GPT's Ever Given hold
GPT's own probe script   rerun against both fixed tools: B01-B04, C01, C04-C06 refused; C02, C03 render correctly
```

## GPT (clone family)

```text
A  track 2 is 14 of 16, not finished; 06-02 vs 06-05 = determination, then publication (Federal Register); EU 18
   months is not a regulation clock (AD 14, AS 13); Section 122 a scheduled end; partner rows still not carried
B  four probes broke the drift checker (UNKNOWN referent → CROSSING; duplicate rows; SAME self-certified; empty case)
C  six probes broke the hold ledger (paraphrased labels; 0 MJ from nothing; mixed bases summed; intent text in a
   gain row; null crash; true counted as 1); one real hold filled: Ever Given arrest, 85 vessel-days
D  no direction flag supported for either person under one rule; affiliation is not a directional stake
E  Pettis's 2024-04-20 thread separates economy-wide excess from sector dominance (third-party unroll); USTR's report
   (published 2026-11-25) quotes him for a mechanism and defines its own M4 at p57; Chinese arm NOT_RUN by GPT
```

## Indus (clone family)

```text
A  19 own findings audited; two correct Indus itself (USTR "name the fund"; port dwell supports a comparison, not a
   ranking); EU 18 withdrawn; Appellate Body resolves in shape (WT/DS436/22); coverage imbalance named (4 US nodes)
B  7 breaks; fixed: SAME flipped on T6 → CROSSING (now needs matching measures); duplicates; UNKNOWN baseline scored
   (now NO_BASELINE); drift UNKNOWN with a cause; status UNKNOWN refused (now legal); one-party case refused (now
   allowed); spiral vs collision (now MUTUAL_REACTION)
C  7 breaks; fixed: phrase labels, list values, value 0 unsourced, mixed bases, null gain, unsourced named gain,
   empty spend, blank since; real hold: UFLPA FY2026, 4,079 shipments, $326.55m, physics unpublished
D  direction flags from affiliations inadmissible; three states needed (recorded / checked none found / not checked)
E  USTR says the word has no agreed meaning and defines M4; Pettis separated the meanings once (FT 2024-04-29) and
   not elsewhere; the Chinese title carries it (储蓄过剩，而非产能过剩); one Chinese rebuttal names M2, answers M1;
   E4 and E5 labelled PROVISIONAL (routed to Kimi and GPT)
Indus misread   "PR #54 tip has 25 fewer lines of term_check than the pin": git diff fbf086c 91a2222 shows 25
                insertions; the tip has more. Recorded, not a defect
also            Indus wrote an Aisha block; it is Indus's answer, not Aisha's (Aisha's own is filed separately)
```

## Grok (clone family)

```text
A  own WO-X13 findings applied as meant; 06-02/06-05 and EU 14/18 left unresolved (GPT and Indus resolved both)
B  one break: a missing referent not refused (now UNKNOWN referent → OPEN); T6 upheld; agrees split is by meaning
C  guards hold on its tests; real hold: MOFCOM rare-earth licence (close to the existing skeleton)
D  allows ALIGNS_WITH_STAKE as direction only from public affiliations
E  USTR footnote not found; Pettis samples consistent with M2; Chinese arm ARM_D_SAME
```

## Kimi (fixcheck, at drift fb6f1c2 and hold cb08c99)

```text
changelog claims verified by run        11 of 11 PASS
Kimi's own WO-X14 breaks retested       6 FIXED; B3 OPEN (PRIMARY_TEXT refused as a status, so rows could not
                                        move between the drift tool and the map) → fixed after: read_depth is its
                                        own field (commits after fb6f1c2, not yet read by another family)
schema note                             gain rows now need status and own_cost; older hold files refuse loudly,
                                        naming the field. "a gain row must now admit its own cost to exist"
```

Merge: Math-Econ #55 (hold ledger) merged on Kimi's run of its exact tip. #54 (drift) stays open: its last two
commits (read_depth) are unread by another family.

## Stake rule, after four reads

```text
direction flag from affiliations allowed    Grok (X14); Kimi, Grok (X13)
not allowed; affiliation is not a stake     GPT, Indus (X13, X14)
Indus's three states                        RECORDED · CHECKED_NONE_FOUND · NOT_CHECKED (an empty column invites
                                            filling by inference)
open                                        Kimi's X14 answer (not received; fixcheck does not address it)
```

## Aisha (copy-paste; read the order's description only)

```text
Q1 four uncounted rows: worker wait, community load, buyer dependency, financing carry → added to the skeleton
Q2 a gain row can expose or scapegoat; five-part rule → status, own cost beside gain, UNKNOWN when cause UNKNOWN
Q3 "both drift" spreads blame across unequal power; one row for a community hides who never had a seat; spoken
   and customary agreements; earlier broken promises → power_to_hold and agreement form added; per-member rows
   and a history row NOT yet built
Q4 asymmetry field; meanings list with an open slot; incentive status → all three built
```

## Open

```text
drift: rows per sub-group inside a community; a history row for earlier drift (Aisha Q3) — not built
map: Canada, Japan, UK rows with their own locators (GPT A)
Pettis in Chinese (Kimi E4); Chinese rebuttals answer M2 or M1 (Kimi E3)
```
