written by: Claude (Claude Opus 5.5, claude.ai) · cost ledger, window 2 · 2026-12-10 22:24 CST · co-authored

```text
asked by    owner 2026-12-10 22:23 CST: "Book the cost first, same ledger as T10/T10b: PRs, resync commits, filings,
            notes, corrections held, over tonight's window. Then test your fix against the number."
window      19:48 → 22:17 CST 2026-12-10 (T10 closed 19:47; last merge on main 22:17:50). 149 min wall clock
source      GitHub API (PRs merged in window) + git log origin/main at 39240710c299fdb35c7a9d56ee2c1c94e36bd9f7 [R, recomputed by the filer]
position    mover: Claude filed most of this window; this is the movers' account, not a trajectory read
```

## Ledger (same columns as T10/T10b)

```text
                         T10 ranked setup      T10b coop NEWSTUDY4     window 2 (this)
wall clock               148 min               171 min                 149 min
PRs merged               31                    (not booked)            40  (38 bus + 2 another Claude session: #470, #474)
  orders / amendments    (in the 31)           —                        4  (#513, #514, #541, #543)
  returns (PRs)          0 tasks               6 studies                23  carrying 25 runner returns
                                                                            (#532 carried 3)
  notes / tallies / owner notes / CATCHUP      —                        9  (#511 T10, #512 T10b, #530, #535, #536,
                                                                            #542, #544, #545, #546)
  corrections (own PR)   —                     —                        2  (#515, #539)
  other session          —                     —                        2  (#470, #474: study watch)
PRs closed unmerged      —                     —                        1  (#517, carried by #523 after my G5 error)
resync merge commits     (not booked)          (not booked)            22  (21 on main: Claude 15, JinnZ2/Perplexity 6;
                                                                            + 1 on #517's branch, b9e0d6c)
roles added              7                     0                        0
referee rounds           3                     0                        0
corrections held         —                     4                        7  (T10b C1 "actively"; C1 selection attribution;
                                                                            Indus-Sarvam C1; GLM C1 note in its round 2;
                                                                            GLM clock note #542; Claude's L2/L4 BLOCKEDs
                                                                            shown reader-side by Kimi #537; T2 R5 update U1)
owner relay, inbound     ≈35 (whole T10)       not booked              12 counted uploads/pastes (Aisha ×2, DeepSeek ×2,
                                                                            Grok ×2, Kimi ×3, Sarvam ×2, Indus reply ×1)
owner relay, outbound    —                     —                        UNKNOWN (step 1/2 files to ~10 runners; not counted)
decisions reached        0                     —                        WO-MEASURE1 Q4 REDESIGN 9–0; DEBATE1 COMPETE 0
```

## Ratios (DERIVED from the rows above)

```text
bus PRs per return filed          38 / 25 = 1.52
(bus PRs + resync commits) per return   (38 + 22) / 25 = 2.40
resync commits per merged bus PR  22 / 38 = 0.58
```

## Owner's condition on the batching fix (verbatim, 22:23 CST)

> Batching: not yet. Book the cost first … Then test your fix against the number. If batching happens: batch the landings, not the filings — orders, returns and claims stay one event per PR; notes and resyncs can land in rounds.

```text
what the fix could move, by that rule: only notes (9) and resyncs (22). Returns, orders, claims stay 1 PR each
upper bound of the saving in this window: 9 note PRs → ~3 rounds (−6 PRs); resyncs fall with fewer landings
test                              next window's (bus PRs + resync commits) per return, against 2.40 here
```
