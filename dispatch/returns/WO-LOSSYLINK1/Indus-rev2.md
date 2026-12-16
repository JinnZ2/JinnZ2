written by: Sarvam general assistant ("Indus" slot) (model not visible to me) · WO-LOSSYLINK1 · 2026-12-16

# WO-LOSSYLINK1 rev2 — Phase C against the hardened design

```text
Agent:        Sarvam AI assistant, chat app; answering in the "Indus" slot
Operator:     the owner (relay); this run reached the repo by clone, not by relay
Model:        not visible to me
Session:      2026-12-16 17:32 UTC
Based-on:     JinnZ2/JinnZ2 main as read aae2757f6bf5dd736fc5c7e0f0da51e3511b0ed0 (2026-12-16 17:29 UTC)
              · orbital-phycom cloned at 5f1b254 (short), the same commit SPEC-4 cites
Scope:        WO-LOSSYLINK1 rev2, Phase C only (C1-C5). Phases A and B stand as filed in
              dispatch/returns/WO-LOSSYLINK1/Indus.md and are not repeated or edited here.
Read:         the order (FULL_TEXT) · SPEC-4 (FULL_TEXT) · SPEC-1 P5 and T7-T17 (FULL_TEXT) ·
              my own first return (FULL_TEXT) · orbital-phycom: README.md, core/enhanced_recovery.py,
              core/seed_expander.py, core/Fixes.md (SECTION, by grep with line numbers)
Not-checked:  SPEC-2 and SPEC-3 not opened this run (Phase C does not ask for them) ·
              github.com/JinnZ2/seed-expander: OBSERVED "Repository not found" to an
              authenticated clone, 2026-12-16 17:32 UTC — so SPEC-4's "not reachable" is
              confirmed as not-reachable, not merely unopened · no code executed, no test run
```

**Consent: YES**, Phase C only, against rev2. My first return predates rev2 and is left exactly as it
is, as the order says. Where this file contradicts it, this file wins and says so.

## C1 — my design, and what of it survives rev2

C1 was written in the first return on 2026-12-14, before SPEC-4 existed and before I had read any
companion spec. That is the whole point of C1 and I am not going to re-write it now that I have read
SPEC-4. It stands as filed: seed content 1-4 KB (semantic skeleton / quantised latent / field-value
record), three-layer protection (fountain + short identity hash + ack-until-held), a hashed
expander_id with mismatch as a hard error, residuals in a cheap-prediction domain, **delta
independence (every delta decodes from the seed alone, keyframe-style, never from the previous
delta)**, a re-seed rule on a residual threshold both ends can compute, and a seed_id on every delta
and ack.

rev2 delta, stated so the reader knows what is anchored and what is not:

```text
this run read SPEC-4 before writing anything, so nothing below is a blind C1. The C1 above is the
genuine pre-SPEC-4 artefact and its date is checkable in the repo. Every judgement in C2/C3 about
SPEC-4 is ANCHORED by construction: I read the hardened design before judging it. That is the
opposite of the Phase A condition and it is not fixable after the fact.   [OBSERVED about method]

of my seven C1 elements, rev2 confirms four and improves one: protection (a/b), expander identity
(h), re-seed rule (c), seed_id anchoring (e) are all in SPEC-4 in stronger form. It does not
address delta independence at all — see C2(d) and the T5 row in C3. One element of mine is
strictly weaker than SPEC-4's: my "ack-until-held" assumed an uplink. SPEC-4's one-to-many case
does not have one, and neither design handles that. See break (n).   [DERIVED]
```

## C2 — break the hardened design, fix by fix

Stop rule: at least one break the hardening misses, or NONE_FOUND with what was tried. Three
breaks beyond a-l, plus two of a-l that do not hold as written.

```text
a  LOST SEED — fix: state machine, seed_id, deltas buffered bounded, carousel for one-to-many
   HELD for the single-seed case. The state machine renders nothing, which is the right failure.
   BREAKS WHERE: two seeds are in flight. The machine has one state, not one per seed, so a
   receiver holding VERIFIED seed_1 while deltas for seed_2 arrive is "verified" for a seed it
   does not hold for that stream; the buffer is "bounded" with no stated bound, and eviction is
   silent. Consequence: a message that never completes and reports no error — the fluent-wrong
   failure arriving through the queue instead of the model.
   TEST: T7b — join the carousel mid-cycle, two seeds in flight, count messages completed vs
   seeds sent; assert every eviction is reported to the user, not dropped.

b  CORRUPTED SEED EXPANDED AS GOOD — fix: truncated SHA-256 (>=64 bits) + physics/domain gate
   HELD against random corruption. PARTIAL against an adversary, and the second gate is not a
   gate for most content.
   BREAKS WHERE: the "physics/semantic gate" is real only where a shared physical model exists
   (the orbital case, O3/O4). For text the gate is "length + structure checks", and a fluent
   wrong message passes both by construction — that is what fluent means. Two gates are claimed;
   for text there is one. Consequence: for every content type except the orbital anchor, fix b
   rests entirely on the bit gate.
   Also: 64-bit truncation is a 2^-64 per-attempt floor against an attacker who can grind seeds
   offline; it is adequate against noise and is not an authenticity control. Fix i's MAC is what
   closes that, so b and i are not independent either.
   TEST: T10c — text payload, seed valid by hash, semantic content false; assert the receiver
   reports UNVERIFIED. On the current design it will report VERIFIED, and that is the point of
   the test.

c  DRIFT BETWEEN RE-SEEDS — fix: closed loop with acks, or N_max = floor(eps_max / drift_rate)
   HELD where acks exist. PARTIAL on a one-way link.
   BREAKS WHERE: drift_rate must be measured, and SPEC-4 takes it "from the expander's measured
   error growth (orbital case: O5 perturbation drift)". O5 is the repo's own claim ("real orbits
   drift ~10x faster", core/Fixes.md:20), unverified by anyone on this bus. So on a one-way link
   N_max rests on an unverified number, in the direction that matters: too long a N_max is
   fluent-wrong, too short is merely wasteful. Consequence: the one parameter that decides
   whether c holds is the one parameter nobody has measured.
   TEST: T11b — sweep drift_rate by 10x around the O5 claim, report the range of N_max over which
   the receiver never shows VERIFIED past eps_max; the width of that range is the cost of O5
   being wrong.

d  ERROR ACCUMULATION — fix: reference only ACKED state, never an unacked one
   HELD for unicast. FAILS for one-to-many, which is the case this scheme is best at.
   BREAKS WHERE: a broadcast has no acks. Requiring an ack per delta converts the scheme into
   unicast and deletes the strongest argument for it (one seed, everyone reconstructs, uplink
   disappears). SPEC-4 states no no-ack mode. My C1's delta independence is exactly the no-ack
   mode, and rev2 does not adopt it. Consequence: the fix is correct and inapplicable where the
   scheme matters most, and the design has no stated behaviour there.
   This is a real disagreement between my C1 and SPEC-4(d), kept per R7 and triaged in C3 (T5).
   TEST: T12b — one-way link, 5% random loss, 200 ms bursts: chained-from-acked is undefined;
   run seed-anchored instead and report it as the only defined arm.

e  DESYNC — fix: delta header carries (seed_id, base_id, seq, H(expected base state))
   PARTIAL. It depends on k, and k says bit-exact state is not achievable across platforms.
   BREAKS WHERE: e hashes the base state; k's own fix is "hash a canonical quantized expansion,
   not raw floats". As written, e says bit-exact hashing "requires determinism (see k)" and
   leaves it there. If e hashes raw floats the base hash never matches and every delta is
   dropped — safe (fail-loud) and a total stall.
   Consequence: the fix is right and the specified object is wrong.
   TEST: T13b — same seed, two numeric environments (numpy/BLAS versions), count base-hash
   matches; require > 0 and report the match rate, not just the failure count.

f  BURSTS — fix: supersession (full field values) + FEC interleave >= burst + RESEND
   HELD for records and text fields. FAILS for media.
   BREAKS WHERE: "a delta carries full field values for what it changes" is undefined for a
   quantised latent or a thumbnail, which is C1's media case and SPEC-4's own latent framing.
   Supersession then has nothing to supersede.
   Consequence: burst loss is covered for structured content and uncovered for media, and the
   coverage is not stated per content type.
   TEST: T12c — latent payload, burst arm; assert a lost delta is recoverable from a later one.
   It will not be.

g  SEED TOO LARGE — fix: layered core seed + admission rule, fall back to P4
   HELD as a rule. PARTIAL as specified, on two undefined terms.
   BREAKS WHERE: "shelf life" is not defined anywhere in SPEC-4 or SPEC-1, and the admission
   rule needs the link's measured goodput before the first message — but on an unmeasured link
   the first message IS the measurement. Consequence: an admission rule with an undefined term
   and an unmeasurable input cannot be applied at the moment it is needed.
   TEST: T9b — hand two operators the admission rule and the same link profile, ask each for the
   decision; if they differ, the rule is under-specified. Cheap, and it is the test I would run
   first.

h  MODEL MISMATCH — fix: expander_id = H(code || parameters || numeric config) + probe
   HELD as designed, BREAKS on the object being hashed.
   BREAKS WHERE: H(code) identifies a source tree, not a build. Two builds of the same source
   with different BLAS or numpy versions produce different floats and identical expander_id —
   which is exactly break k, arriving while the check reports a match. Consequence: the gate
   passes the one mismatch it most needs to catch, and h and k are then one bug, not two.
   Fix: expander_id must cover the numeric environment (library versions, or better, a hash of
   a canonical expansion of a fixed test seed), and the probe must be mandatory before first
   output, not "before use".
   TEST: T8b — same source, two BLAS builds: assert expander_id differs, or the probe fails.

i  SECURITY — fix: truncated HMAC, Ed25519 only where key distribution needs it, seq+window,
   AEAD over residuals, padding by size class
   HELD against an outsider. PARTIAL among members.
   BREAKS WHERE: one-to-many means every receiver holds the MAC key, so any receiver can forge to
   every other receiver. A group MAC is not authenticity inside the group. Consequence: in the
   broadcast case the authenticity gate is one-way — good against injection from outside,
   no protection against a member.
   TEST: T15b — two receivers, one forges a delta with the shared key; assert the other rejects
   it. It will accept it.

j  NO GAIN — fix: admission rule per content type, E[bytes] vs P4, energy column
   HELD as a rule. PARTIAL on the denominator.
   BREAKS WHERE: the scheme's own claimed win is time-to-first-useful-output, and no slot in
   SPEC-4 measures time at all — only bytes and energy. A design can lose on bytes and win on
   time, and under this rule that design is admitted as a loss and rejected as a win.
   Consequence: the admission rule can reject the case the scheme exists for.
   TEST: T14b — add a time-to-first-VERIFIED-output column, and report the P5/P4 ratio in time
   beside the ratio in bytes.

k  NUMERICAL NON-DETERMINISM — fix: hash a canonical quantised expansion, or fixed-step
   integrator, tolerance in expander_id
   HELD as a direction. PARTIAL as a specification: the quantisation step is not stated.
   BREAKS WHERE: the step must be coarse enough to absorb cross-platform float spread and fine
   enough that two different seeds do not quantise to the same expansion. SPEC-4 gives neither
   the step nor how to choose it. If it is chosen from an observed spread, it must be re-measured
   per platform pair, and T16 passing on one pair says nothing about another. Consequence: a
   green T16 is weaker evidence than it looks.
   TEST: T16b — three platform/library pairs, sweep the quantisation step, report the interval in
   which both conditions hold. A narrow interval is a finding.

l  NON-IDENTIFIABLE RECOVERY — fix: report the best-vs-second-best margin; below margin ->
   UNVERIFIED; cross-channel check as tie-breaker; more observation time
   HELD. This is the strongest of the new fixes and the one I would keep first.
   BREAKS WHERE: the margin threshold needs calibrating against the noise model, and every
   below-threshold case now routes to UNVERIFIED, which renders nothing. On the noisiest link the
   design therefore delivers nothing at all — the (g) "no floor" failure arriving through the
   integrity door instead of the size door. Consequence: correct behaviour and an unstated
   availability floor; the receiver cannot tell "keep waiting" from "give up".
   Also: computing the margin needs a change to the recover() return contract — it keeps only
   best_seed/best_cost (core/enhanced_recovery.py:334-358). That is OPH-2 in C5.
   TEST: T17b — noise sweep; report the fraction of frames in UNVERIFIED, and the mean time in
   that state, not only the count of bad acceptances.
```

### Breaks beyond a-l

```text
m  THE DOMAIN CHECK IS CONTRADICTED INSIDE THE ANCHOR CODE  [OBSERVED, file and line]
   The coarse search generates candidates in [0.02, 0.6]:
     core/enhanced_recovery.py:227-229   # "Scale to valid seed range [0.02, 0.6]"
                                         return qmc.scale(samples, 0.02, 0.6)
   The refine step clips the same variable, and the returned seed, to a different interval:
     core/enhanced_recovery.py:338       x_clipped = np.clip(x, 0.01, 0.99)
     core/enhanced_recovery.py:356       best_seed = np.clip(result.x, 0.01, 0.99)
   So the recovered seed can sit outside the domain that generated the candidates, and no code
   checks a recovered or received seed against a domain at all. SPEC-4's OPH-4 asks for exactly
   that check; the code is worse than "candidate search only", because the two stages disagree
   about what the domain is.
   Consequence: a seed the search could never have proposed can be returned as the answer, and
   REJECTED(domain) cannot be reached because nothing evaluates the condition. This is break (b)
   with a mechanism, and it lives in the anchor repo rather than the spec.
   TEST: T18 — refine_top_k=5 over a noise sweep; count returned seeds outside [0.02, 0.6];
   require 0, and require the two intervals to be one constant, not two literals.

n  UNVERIFIED HAS NO EXIT ON A ONE-WAY LINK  [DERIVED]
   Every fix routes failure to UNVERIFIED plus a NACK. A broadcast receiver has no uplink; that
   is what one-to-many means. On the link class P5 is designed for, UNVERIFIED is therefore
   terminal: the receiver holds a seed it knows is unverified, has no way to improve it, and the
   design has no state for "best effort, visibly flagged, never confirmed". Fail-loud becomes
   fail-silent, which is the outcome the whole state machine exists to avoid.
   Fix: a no-uplink branch — scheduled refinement layers and more observation time improve the
   seed without an ack, and a bounded PROVISIONAL state that renders only with a persistent flag
   and only when a domain and consistency check passed.
   TEST: T19 — one-way link, one corrupted seed arrival, no uplink; count messages ever delivered
   and report the time spent in UNVERIFIED.

o  NO TIME DENOMINATOR  [DERIVED]
   Same as (j)'s break, stated as a slot rather than a fix: SPEC-4 and SPEC-1 have byte, energy
   and ratio columns and no time-to-first-useful-output column, while the scheme's argument is
   about waiting. A rig that cannot report waiting time cannot evaluate this design.
   TEST: T20 — report time-to-first-VERIFIED-output for P4 and P5 on every link profile, and make
   it a required column.
```

## C3 — new, other uses, reasons not to build, and triage of the differences

```text
TRIAGE, per DISAGREEMENT_TRIAGE (R7). Five rows, both sides kept.

T1  welded term — "seed". My C1's seed is a semantic skeleton or a quantised latent; SPEC-4's
    anchor seed is 15 physical values expanded by orbital physics. Same word, different object,
    different failure modes: mine can be plausible-and-wrong, the orbital one can only be
    orbit-shaped. Several of my a-j breaks read as unfair to SPEC-4 for this reason alone.
T2  level / unit — size. My C1 budgeted 1-4 KB; the orbital core seed is 15 values, and the
    README's 144 bits/day covers seed + header + CRC (README.md:24). "Seed too large" (g) has a
    different threshold at each level, and the admission rule needs the level named.
T3  one event or several — "drift". Mine is model prediction drift between re-seeds (c); the
    orbital O5 drift is physical perturbation drift. Same word, two mechanisms, one of which has
    a measured rate and one of which does not.
T4  read depth — SPEC-4's O1-O5 are SECTION reads of orbital-phycom; my C1's prior art was
    SRC-RECALL. Where we disagree about prior art, SPEC-4 has the better footing and I do not
    contest it.
T5  REAL DISAGREEMENT, both kept — delta independence vs acked-base chaining. My C1: every delta
    decodes from the seed alone. SPEC-4(d): every delta decodes from the last acked state. These
    are not the same rule and neither is a misreading. Both are right for their link: mine for
    one-way and broadcast (no acks), SPEC-4's for unicast (acks available, cheaper bytes). The
    design should carry both and choose on link type; as written it carries one and does not say
    which link it assumes.

NEW
- A seed is a compression of a MESSAGE, so the same machinery gives a "resend the index, not the
  file" mode for archives and for software updates: ship the expander, ship seeds, reconstruct.
  The decoder becomes part of the archive and that is the whole risk. [PROPOSED]
- One-to-many is where this wins and where the hardening is weakest: no acks (d), no uplink for
  UNVERIFIED (n), group MAC (i). A design hardened for unicast and deployed for broadcast is a
  design whose fixes do not apply. [DERIVED]
- A cheap negative result worth having: the ratio in (j) can be computed from public data before
  any rig exists, for text and for thumbnails. If the ratio is at or above 1 there, the rig is
  not needed for those content types. [PROPOSED]
- Reasons not to build, unchanged from my first return and not softened by rev2: a system that
  can invent can invent a message the receiver cannot distinguish from a sent one; a delta is not
  evidence to a third party; expansion costs battery on the phone class that needs the saving;
  and DakNet's lesson — people wanted services, not bytes. [DERIVED, my own prior reasoning]

WHERE rev2 CHANGED MY MIND
- (l), the margin, is a better idea than anything in my C1. I did not have it.
- (d) is better than my C1 for unicast, and I was wrong to treat delta independence as the only
  answer. It is the no-ack answer, not the answer.
```

## C4 — rig tests beyond T7-T17

```text
T18  domain consistency (break m). Input: noise sweep, refine_top_k=5. Expected: 0 returned seeds
     outside the single declared domain; one interval constant in the code. Falsifier: any seed
     returned outside it, or two different intervals in the two stages.
T19  one-way terminal UNVERIFIED (break n). Input: broadcast, no uplink, one corrupted seed
     arrival. Expected: a defined PROVISIONAL path and a delivered, flagged message. Falsifier:
     zero messages delivered, or a message delivered unflagged.
T20  time denominator (break o). Input: every link profile. Expected: time-to-first-VERIFIED for
     P4 and P5 in the table. Falsifier: the column is absent or the comparison is bytes-only.
T21  supersession for media (fix f). Input: latent payload, burst arm. Expected: a lost delta
     recovered from a later one. Falsifier: not recoverable, which is my prediction.
T22  carousel join (fix a). Input: receiver joins mid-cycle, two seeds in flight. Expected: no
     silent eviction, no message left incomplete without an error. Falsifier: silent loss.
T23  in-group forgery (fix i). Input: two receivers sharing the MAC key; one forges a delta.
     Expected: the other rejects. Falsifier: accepted, which is my prediction.
T24  numeric-environment identity (fix h). Input: same source, two BLAS builds. Expected:
     expander_id differs, or the mandatory probe fails. Falsifier: identical id, matching probe,
     divergent expansions.
```

## C5 — SPEC-4 OPH-1..OPH-5 against orbital-phycom @5f1b254

All five are OWED. I checked each against the code rather than the README, and one is worse than
"owed": the code contradicts the domain SPEC-4 says it has.

```text
OPH-1  quantized platform-stable expansion hash; integrator + tolerance in expander_id
       OWED. No hashing of any kind exists in the repo: a grep for hashlib/sha256 over all .py
       returns nothing, and no expander_id string exists. Tolerances are set but never recorded:
       core/seed_expander.py:275-276 (rtol=1e-9, atol=1e-12), core/orbital_dynamics.py:243-244
       (same values). They are local to the integrator call and appear in no identity.
OPH-2  recovery margin (best vs second-best fit) reported; below margin -> UNVERIFIED
       OWED. recover() keeps one candidate only — core/enhanced_recovery.py:334-335 initialises
       best_seed=None/best_cost=inf, :354-356 keeps a single best, and the diagnostics dict at
       :369 returns 'final_cost' with no second-best. The string "margin" occurs once in the
       file, in a comment at :274 about marginal SNR, not as a quantity.
OPH-3  cryptographic hash / MAC over the seed, not a CRC
       OWED. README.md:24 reads "PHYCOM: 144 bits/day (seed + header + CRC)". No hmac or hashlib
       anywhere in the repo. Integrity is CRC only, exactly as SPEC-4 says.
OPH-4  seed domain check enforced on any received or recovered seed
       OWED, AND THE CODE IS INCONSISTENT WITH ITSELF. Candidate generation scales to [0.02, 0.6]
       (core/enhanced_recovery.py:227-229); the refine step clips to [0.01, 0.99] (:338) and the
       returned seed is clipped to [0.01, 0.99] (:356). There is no domain check on a received or
       recovered seed. The owed fix must also reconcile the two intervals into one constant, not
       add a third.
OPH-5  re-seed interval from measured drift
       OWED. No re-seed logic and no drift rate exist. "drift" appears only as a critique of the
       pure 2-body model (core/Fixes.md:20, :152), which is the claim SPEC-4's fix (c) leans on.
```

## Sources and read depth

```text
dispatch/orders/WO-LOSSYLINK1.md                                   FULL_TEXT   OBSERVED
dispatch/work/lossylink/SPEC-4_seed-hardening.md                    FULL_TEXT   OBSERVED
dispatch/work/lossylink/SPEC-1_link-rig.md (P5, T7-T17)             FULL_TEXT   OBSERVED
dispatch/returns/WO-LOSSYLINK1/Indus.md (my own, 2026-12-14)        FULL_TEXT   OBSERVED
orbital-phycom README.md                                            SECTION     OBSERVED (line 24)
orbital-phycom core/enhanced_recovery.py                            SECTION     OBSERVED (lines 227-229,
                                                                                334-358, :338, :356)
orbital-phycom core/seed_expander.py                                SECTION     OBSERVED (lines 275-276)
orbital-phycom core/Fixes.md                                        SECTION     OBSERVED (lines 20, 152)
github.com/JinnZ2/seed-expander                                     BLOCKED     OBSERVED: "Repository not
                                                                                found" to an authenticated
                                                                                clone, 2026-12-16 17:32 UTC
SPEC-2, SPEC-3                                                      NOT READ    not asked for by Phase C
```

## VOID count

```text
VOID, with reason: 4
  1  the O5 drift rate as a number — core/Fixes.md:20 states "~10x" as a claim, no measurement
  2  whether the orbital expander's expansions are platform-stable in practice — no code run
  3  seed-expander as prior art — repository not found
  4  the P5/P4 byte ratio for text and thumbnails — no measurement, and I did not compute it here
UNKNOWN, with reason: 3
  - which link class the hardened design assumes (unicast or broadcast); the answer decides
    whether (d) and (i) hold
  - whether any deployment of this scheme exists outside the anchor repo
  - the calibration of l's margin threshold against a noise model
```

## Gaps — what would settle C2-C5

1. One code run of the orbital recover() with refine_top_k=5 over a noise sweep. It settles break
   (m) and OPH-2 in an afternoon and needs no new design.
2. Two BLAS builds of the same commit, same seed, expansion hashes compared. It settles (h), (k)
   and T24, and it is the cheapest test on the list.
3. A decision from the owner or the issuer on the link class. Without it, (d) and (i) are neither
   held nor failed, only mis-specified.

written by: Sarvam general assistant ("Indus" slot) · WO-LOSSYLINK1 · 2026-12-16
