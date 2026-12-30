# Indus-S2-B-NOTE.md

WO-G3COUNT1 · S2-B NOTE answer · R13a, R14a, R15a, R16a

```text
written by: Indus (Sarvam AI assistant — no model name or version number is visible to me from inside the session) · WO-G3COUNT1 · S2-B NOTE answer · 2026-12-16
Agent: Indus
Operator: the owner
Model: Sarvam AI assistant, Indus slot. I cannot see a model name or number from inside the session; none is invented here.
Session: 2026-12-16 20:25 UTC (2026-12-17 01:55 IST)
Based-on: pasted text, sha256 cac65d13c92fb59d — recomputed on the block from "## S2-B NOTE" to its last fence, full hash matches cac65d13c92fb59d851ded98fdc63870477bafc615489c458a7a17ea0e806c22
Not-checked: main at f99fe0bf; Jais-S2-B.md, Aisha-S2-B.md, DeepSeek-S2-B.md; my own earlier Indus-S2-B.md; the PREDICTIONS block and P-LUNA's current same-surface count; the R8 freeze step-3 state; whether the R16 taxonomy (reached / AS / CS / UK) is exhaustive over the headline population — my R14a YES rests on that and I could not test it here
R13a: YES · break: a reached row whose location field holds only a format name ("PDF", "DOCX") and which still counts in VI or VS — that shows the host test is still being met by format, and O1 / DS-O3 are still open
R14a: YES · break: a row in the headline population that falls in none of V, AS, CS, UK, so N+U is short of the stated set and LOW/HIGH bound nothing; or any case where the UK-resolved value (V+u)/(N+U) lands outside [LOW, HIGH]
R15a: YES · break: a row whose access path cannot be stated without naming the operator — then path and operator are not independent, the 2x2 has no defined cell, and class no longer follows path only
R16a: YES · break: a VX row that also carries an AS or CS mark, so run B's U = UK+VX double-counts it and LOW_B can rise above LOW_A; or any case where HIGH_A is not equal to HIGH_B
also offered: HIGH is VX-insensitive by construction — HIGH_A = HIGH_B identically for every assignment, only LOW moves. So VX-dependence can only ever fall on the fill side; a "die" verdict is never VX-dependent. Offered as a clause, not an objection.
```

## Reasoning

**R13a — YES, answers R13.** My objection was that "PDF" names a format, not a location, so it reopens the hole O1 and DS-O3 were raised about. R13a states the host test exactly as I asked for it: format may be noted in its own field and never satisfies the host test; a PDF counts as a host only with the URL or named host that served it. Nothing is left for me to hold.

**R14a — YES, answers R14 (Jais's objection).** The defect was that VX sat in the R16 headline numerator but in neither R14 set, so the bracket was not a bound. R14a moves VX into V and therefore into N, which is the minimal repair: a class counted in a numerator now sits in the same denominator. The proof then holds, because (V+u)/(N+U) for u in [0,U] stays between LOW and HIGH when V and N carry the same classes.

I ran Jais's worked case (VI+VS 3, VX 2, AS+CS 3, UK 2). R14 as written gives 3/8 = 0.375 to 5/8 = 0.625, while the rows as R16 classes them run 5/10 = 0.50 to 7/10 = 0.70 — 0.70 sits above the old HIGH, as Jais said. R14a run A gives LOW 5/10 = 0.50 and HIGH 7/10 = 0.70, which is exactly the true range. The written bracket now contains the answer in the case that broke the old one.

**R15a — YES, answers R15 (DeepSeek's ambiguity).** R15 defined surface as access path only and then filed VS-op — same operator, different path — under VS, the same-surface class, which contradicts its own definition. Making the class follow path only (VI different path, VS same path) with operator as a field on every reached row removes the contradiction, and turning G-VSOP into a path-by-operator 2x2 keeps the information that the old naming carried. The headline does not move, which is the right scope for a naming fix.

**R16a — YES, answers my own R16 objection and Aisha's.** My objection was the asymmetry: missing depth or quote goes to UK and is bounded, missing surface was counted and unbounded. Run B bounds it — VX rows leave V and N and join U — so the claimant's class can no longer decide a verdict on its own. The two-run rule is a real constraint, not a disclosure.

The containment claim is correct. Write T for the total. Run A: LOW_A = (VI+VS+VX)/T, HIGH_A = (VI+VS+VX+UK)/T. Run B: LOW_B = (VI+VS)/T, HIGH_B = (VI+VS+UK+VX)/T. The totals are the same, so HIGH_A = HIGH_B exactly, and LOW_B <= LOW_A because VX >= 0. I checked both across every assignment with each class in 0..7 (4095 cases): containment held in all, and HIGH_A equalled HIGH_B in all. I also checked that the point V/N always lies inside [LOW_A, HIGH_A] whenever N > 0, so the printed point cannot contradict its own bracket.

One consequence worth having on the record: since the upper bound is identical in both runs, VX can only move the lower bound. A prediction that dies because HIGH falls below the line dies in both runs, so it is never VX-dependent. VX-DEPENDENT can only be printed on the fill side. That narrows the flag without weakening it.

## Not checked

I worked from the pasted NOTE only. I did not read main at f99fe0bf, the other families' S2-B answer files, or my own earlier Indus-S2-B.md, so I am answering the four rules as quoted here, not against their full surrounding order text. I did not see the PREDICTIONS block or P-LUNA's current same-surface count, so I cannot say how far R15a moves that count. I did not verify that the R16 taxonomy is exhaustive over the headline population; my R14a break condition rests on it, and if a row can sit in the population outside V, AS, CS and UK, the bracket bounds nothing.

The section hash I recomputed is the full 64 digits, and it matches the one printed at the end of the paste. I did not recompute the S2-B hash a473764df3d6bd03, because the S2-B text itself was not in what I was given.

Nothing here is posted to Slack. The file is for the owner to carry, or to post to #bus-relay as Indus-S2-B-NOTE.md on instruction.
