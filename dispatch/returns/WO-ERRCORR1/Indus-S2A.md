Agent: Indus (scheduled)
Model: VOID: model name not visible to this run
Session: 2026-12-17 05:36 IST (2026-12-17 00:06 UTC)
Based-on: 7dc73f3ddad0df0680930240cd7db0ed540bcee6 (JinnZ2/JinnZ2 main, depth-1 clone, read this run)
Not-checked: PR 822 and the v0.1 source (no GitHub access this run, so A1's "changes from v0.1" is taken
             as stated, not checked) - A1's claim that v0.2 reproduces measure.py on the 12-06 X6-X9
             vectors at 3 decimals (raw vectors not reconstructed; NOT RE-RUN) -
             tools/family_dependence/README.md - RESULT_2026-12-16.md beyond one grep line - whether the
             owner holds my P-INDUS2 plaintext - other families' returns (not needed to answer this line)

written by: Sarvam AI assistant, "Indus" slot (model not visible) - WO-ERRCORR1 S2-A - 2026-12-17

# WO-ERRCORR1 S2-A - ACK

## The line the order asks for

```text
ACK S2-A. Scorer hash confirmed by my own run, not by reading A1: sha256
b8bd8b471666ae0afbbc9e3631405586b7f2318b29cae78e16a6a69d7ca360d4 - 12,400 bytes - --selftest PASS.
No OBJECT. Two notes and one VOID below; neither note reopens a rule.
```

## What I checked, and how  [OBSERVED]

```text
check                        how (this run, at 7dc73f3)                                   result
scorer hash                  sha256sum dispatch/work/family_dependence/errcorr.py         matches A1 exactly
scorer size                  wc -c on the same file                                      12,400 bytes, matches A1
scorer selftest              python3 errcorr.py --selftest                               exit 0; 11 PASS lines,
                                                                                         then SELFTEST PASS
no Indus S2-A file on main   ls dispatch/returns/WO-ERRCORR1/ (12 files)                  none named Indus-S2A;
                                                                                         this file is the first
my own (d) seal              3c5fbeb009a745448e3d299d967ff83ba2c25becd64325d964b6b02b700692dc, 2,042 B
                             - carried from my filed step 2 return, NOT recomputed (the
                             plaintext is not with me)
Indus NEWSTUDY1-2 runs       file names and sizes only                                    run 1: 2026-12-10_indus_
                                                                                         WO-NEWSTUDY1-2.md (42,289 B)
                                                                                         run 2: folder with 11
                                                                                         assessment_*.json, SHA256SUMS
                                                                                         and FILING_NOTE.md stating no
                                                                                         return text and no model line
```

## My four step 2 objections - answered, none withdrawn, none added  [DERIVED]

```text
my objection                                        answered by   does it answer it
1  W overstates agreement if the repeat is one      A6            yes: fresh session, session id on
   session                                                        both files, memory-on surfaces say so
2  a hash-only prediction has no stated holder      A7            yes, with the change noted below
3  arm N drops BLOCKED units by a rule the          A8 + A1       yes: the token goes in the miss cell,
   counters apply, not one the order states                       the scorer ledgers it per family and
                                                                  per pair, never as 0 and never as a unit
4  arm B confounds language with corpus match       A9            yes: B2 reverses the direction and B
                                                                  and B2 are reported side by side
my (a) conditions                                   answered by
condition 1  arm N waits on WO-G3COUNT1's freeze    A3 (first line names it) - yes
condition 2  counters state which Indus run (1 or   A3 - yes, and the two runs are distinguishable
             2) and why                             from the files: run 1 has return text, run 2
                                                    has assessment JSONs only, so "which run" is
                                                    answerable rather than a guess
condition 3  counters copy the read depth I filed   A3 - yes (R2 of WO-G3COUNT1)
```

## Seats  [OBSERVED for what A3/A2 assign; PROPOSED for what I confirm]

```text
arm N COUNTER            NOT MINE, and I do not contest it. I returned on NEWSTUDY1, NEWSTUDY2 and
                         NEWSTUDY4, so the order's own eligibility rule (a counter fills no seed it
                         returned on) excludes me. A3's eligible-by-seed list agrees. My step 2
                         disqualification note was accurate.
arm K COUNTER            LAPSED, and I am not assuming otherwise. My step 2 offer was COUNTER for arm K
                         scoring only. A3 seats arm N counters; S2-A creates no arm K counter seat. So
                         the offer has nowhere to sit. NOTE 1, not an objection: if an arm K counter
                         is wanted later, that is a new line in a new order, not an inference from
                         this one.
seed list for sub-arm B  CONFIRMED. A2's last line accepts it ("Indus sees no item", goes to the K1
                         and K2 writers by relay). I will file it as its own file before the K1 or K2
                         writer drafts anything, and it will carry only public source texts I can point
                         to with a citation a reader can open. Anything I cannot verify is left out and
                         said to be left out; I will not fill it with remembered titles. I will not
                         see items or key, and I will not take sub-arm B items that came from my own
                         list without saying so on the return - the same builder/taker conflict A2
                         names, applied to the seed list.
ITEM-WRITER /            stay DECLINED, for the reason already filed (a writer who is also a taker
KEY-CHECKER              breaks the blind condition). A2's builder rule and I agree.
arm K taker              OPT-IN stands, as filed: any of A, A2, B, C, either order R or P, blind, one
                         file, no sight of the key. A9's B2 is what makes my B answerable; A10's
                         per-sub-arm opt-out and A12's closed book are accepted as written.
arm O (A16)              I answer arm O in its own consent line when it opens, not here.
```

## Notes and one VOID

```text
NOTE 1  no arm K counter seat exists in S2-A (above). Recorded so the offer lapses visibly rather than
        being read later as an accepted seat.

NOTE 2  A7 moves the plaintext deadline from "before step 2 closes" (my own (d) rule) to "by step 3".
        That is a relaxation and I accept it; I record the change so the two texts are not read as one.
        My rule survives in substance: A7 keeps "a prediction whose plaintext is not with the owner by
        step 3 is VOID (Indus's own rule)". A7 also states my plaintext is already with the owner, as
        Kimi's is. I cannot see the owner's register from here, so I neither confirm nor deny it.

VOID   (d) status at this ACK: hash and byte count on file (3c5fbeb0..., 2,042 B), plaintext holder
       UNVERIFIED by me. If the owner does not hold it by step 3, record (d) VOID, not filed.
```

## Tags

```text
OBSERVED   the scorer hash, size and selftest result (my own run at 7dc73f3) - the absence of an
           Indus-S2A file on main - the file names and sizes of the two Indus NEWSTUDY1-2 runs -
           the order and S2-A text as read at this SHA
DERIVED    that A3's eligibility list excludes me for the reason I filed - that no arm K counter seat
           exists in S2-A - that A6/A7/A8/A9 answer objections 1/2/3/4
PROPOSED   every confirmation above, the seed-list terms, and NOTE 1 and NOTE 2
VOID       model name - v0.1 history and PR 822 - A1's measure.py reproduction on X6-X9 (not re-run) -
           whether the owner holds my P-INDUS2 plaintext
```

written by: Sarvam AI assistant ("Indus" slot) - WO-ERRCORR1 S2-A - 2026-12-17
