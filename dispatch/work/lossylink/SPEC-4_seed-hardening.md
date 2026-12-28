SPEC-4  differential seed: hardening against the breaks Indus found

written by: Claude (claude-opus-5-5, self-report) · WO-LOSSYLINK1 companion · 2026-12-14 · DRAFT · CC0
source of breaks a-j: Indus (Sarvam family, model not stated), dispatch/returns/WO-LOSSYLINK1/Indus.md, C2.
breaks k-l: Claude, from reading orbital-phycom (below). Every fix PROPOSED until its rig test passes.
tags: OBSERVED / DERIVED / PROPOSED; SRC-RECALL = recalled, not opened today.

## Anchor read (2026-12-14)
```
orbital-phycom @ 5f1b2540 (README, core/seed_expander.py, core/enhanced_recovery.py, core/Fixes.md), SECTION depth:
  O1 seed = 15 values (3 satellites x 5); README: 144 bits/day "seed + header + CRC"; expander = shared orbital
     physics (Kepler + J2), ThreeSatelliteExpander(harmonics=(2,3,5), include_j2=True)            OBSERVED
  O2 receiver recovers the seed by inverse search (coarse quasi-random search + refine), not by decoding bits  OBSERVED
  O3 EnhancedRecoverer._cross_channel_validate: three geometrically coupled channels; "Inconsistency flags a
     bad recovery" (correlation 0-1)                                                                 OBSERVED
  O4 candidate seeds scaled to [0.02, 0.6] "avoids extremes that produce degenerate orbits"          OBSERVED
  O5 core/Fixes.md: pure 2-body ignores J2/SRP/drag; "real orbits drift ~10x faster from perturbations"  OBSERVED (claim in repo, unverified)
seed-expander: NOT_READ (repository not reachable from this session).
```
DERIVED from O1-O5: the owner's scheme already holds three of the fixes below in physical form: a
domain check (O4), a physics-consistency check independent of bit integrity (O3), and a shared model that
costs zero bytes because both ends hold the same physics (O1). The hardening generalizes those.

## Receiver state machine (fail loud, never fluent-wrong)
```
NO_SEED ──seed symbols──► SEED_PARTIAL ──fountain decode──► SEED_HELD?
SEED_HELD? ──hash ok ∧ auth ok ∧ domain ok ∧ expander_id match──► SEED_VERIFIED
           └─any fail──► REJECTED(reason) → NACK, keep requesting; render NOTHING
SEED_VERIFIED ──expand──► consistency check (O3-type) ──pass──► VERIFIED output
                                                      └─fail──► UNVERIFIED(reason): shown only as flagged, never as plain text
deltas arriving before SEED_VERIFIED: buffered by seed_id (bounded), applied after; never applied to another seed
```

## Breaks → mechanism → fix → test
```
a LOST SEED (Indus)
  mech   seed is a single point of failure; temptation to expand the nearest held seed
  fix    seed_id = H(seed ‖ expander_id); state NO_SEED renders nothing; deltas buffered by seed_id so their bytes
         are not wasted (store-and-forward until seed lands); one-to-many: seed on a carousel (repeat cycle, as in
         broadcast data carousels, SRC-RECALL)
  test   T9 (Indus T1 seed floor) + T7 (drop seed, 20 deltas → NO_SEED, zero rendered, deltas applied on later arrival)
b CORRUPTED SEED EXPANDED AS GOOD (Indus)
  mech   CRC detects random errors, not crafted ones, and a short CRC passes ~2^-n of random corruptions;
         a model expands any well-formed seed fluently
  fix    two independent gates: (1) bit gate: cryptographic hash (SHA-256, truncated ≥64 bits) carried in a header
         protected harder than the body (more repetition); fountain decode counts as done only when it verifies;
         (2) physics/semantic gate: expansion must pass a consistency check that does not share the bit path
         (O3 cross-channel correlation ≥ threshold; for text: length + structure checks) and a domain check (O4).
         Fail either → UNVERIFIED, not rendered as plain output
  test   T10 (Indus T2): bit errors at rate r, count expansions accepted with a bad hash → must be 0;
         T10b: hash-valid but out-of-domain seed → REJECTED(domain)
c DRIFT BETWEEN RE-SEEDS (Indus)
  mech   receiver cannot measure its own error against a truth it doesn't hold
  fix    closed-loop prediction (as in DPCM, the encoder tracks the decoder): sender runs the receiver's expander,
         knows which deltas were applied (from acks), computes the true residual, re-seeds before ε_max.
         One-way link (no acks): re-seed every N_max = floor(ε_max / drift_rate), drift_rate from the expander's
         measured error growth (orbital case: O5 perturbation drift)
  test   T11 (Indus T3): 50 chained deltas, no re-seed → sender re-seeds before threshold; receiver never shows
         VERIFIED past it
d ERROR ACCUMULATION IN CHAINED DELTAS (Indus)
  mech   each delta inherits the error of its base; one loss poisons the chain
  fix    reference only ACKED state: each delta is a diff against the seed or against a state the receiver has
         acknowledged (Mosh SSP does this on roaming, lossy links: diffs from the last acked state, idempotent,
         SRC-RECALL Winstein & Balakrishnan, USENIX ATC 2012). Never reference an unacked state.
  test   T12 (Indus T4): chained vs seed/ack-anchored at 1% and bursty loss → anchored recovers, chained doesn't
e DESYNC (Indus)
  mech   delta applied to the wrong base still renders
  fix    delta header = (seed_id, base_id, seq, H(expected base state)); receiver applies only if H(local) matches;
         else drop + NACK carrying its own base_id. Bit-exact base hashing requires determinism (see k)
  test   T13 (Indus T5): two interleaved seed streams → 0 deltas applied to the wrong base
f DELTAS LOST IN BURSTS (Indus)
  mech   Gilbert-Elliott bursts take contiguous runs
  fix    supersession: a delta carries full field values for what it changes, so a later delta covers an earlier
         lost one (state sync, not a log); FEC across a delta group with interleave depth ≥ expected burst length
         (from the link's p_bg); receiver-driven RESEND for gaps (SPEC-1 P3 grant/resend)
  test   T12 burst arm (5% duty, 200 ms bursts) + interleave-depth sweep
g SEED TOO LARGE TO ARRIVE (Indus)
  mech   seed_bytes / (goodput · (1 − p_eff)) > shelf life → scheme has no floor
  fix    layered seed: core seed usable alone (orbital case: 15 values, O1), refinement layers after (successive
         refinement / embedded coding, SRC-RECALL); admission rule: if the core seed can't arrive within shelf life
         at the measured link, don't use P5, fall back to P4
  test   T9 sweep of link cap vs core-seed size; report the floor
h MODEL MISMATCH (Indus)
  mech   different expander version, weights or settings → plausible, wrong
  fix    expander_id = H(code ‖ parameters ‖ numeric config), e.g. orbital: harmonics, include_j2, integrator and
         tolerances; compatibility probe before use (Indus C3): expand a known test seed, compare expansion hashes
  test   T8 + probe: two expander versions → mismatch detected before any user-visible output
i SECURITY (Indus)
  mech   forged seed controls the whole message; replay; residuals leak the most informative part
  fix    authenticity: MAC (truncated HMAC, per-session key) over (seed_id, seed, expander_id) and over each delta;
         signatures (Ed25519, 64 B) only where key distribution needs them, since 64 B can exceed the core seed;
         replay: monotonic seq + window; confidentiality: AEAD over residuals; traffic analysis: pad deltas to
         fixed size classes on sensitive links. Low observability ("stealth", orbital README) ≠ confidentiality
  test   T15: forged seed with valid-looking id → REJECTED(auth); replayed delta → dropped; passive observer
         reconstruction error reported with and without AEAD/padding
j NO GAIN (Indus)
  mech   seed + deltas + protection + auth ≈ message bytes; expansion costs battery on the weakest phones
  fix    admission rule per content type: use P5 only if E[bytes_P5 incl. FEC, auth, re-seeds] < E[bytes_P4] or
         time_to_first_useful gain is worth its compute; count where the saving went (shared model size, CPU,
         battery). Strong case: physics as expander (zero-byte shared model). Weak case: learned models
  test   T14 (Indus T6): ratio per content type incl. overhead; energy column; ratio ≥ 1 → P5 VOID for that type
k NUMERICAL NON-DETERMINISM (Claude, from O1/O2)
  mech   ODE integration (solve_ivp) and float math differ across CPUs and library versions → expansions differ
         by small amounts → base hashes (e) never match, drift checks (c) disagree
  fix    hash a canonical quantized expansion, not raw floats; or fixed-step deterministic integrator; tolerance
         stated in expander_id
  test   T16: same seed, two library versions/platforms → quantized hashes equal
l NON-IDENTIFIABLE RECOVERY (Claude, from O2)
  mech   where the seed is recovered by inverse search, two seeds can fit the observation nearly equally
         → a confident wrong seed
  fix    report the margin between best and second-best fit; below margin → UNVERIFIED; the consistency
         check (O3) as the tie-breaker; more observation time before commit
  test   T17: noise sweep; count recoveries accepted with margin below threshold → must be 0
```
## OPEN: owed in orbital-phycom itself (owner, voice 2026-12-14 14:32 UTC: "we have to fix that in" orbital-phycom too)
```
ID        fix owed in JinnZ2/orbital-phycom (@5f1b2540 read)                       maps to   status
OPH-1     quantized, platform-stable expansion hash; integrator + tolerance in      k, h      OPEN
          an expander_id; test: same seed, two platforms/library versions agree
OPH-2     recovery margin (best vs second-best fit) reported; below margin ->      l         OPEN
          UNVERIFIED; cross-channel check as tie-breaker; test: noise sweep
OPH-3     README "seed + header + CRC": add a cryptographic hash / MAC over the     b, i      OPEN
          seed, so integrity and authenticity are not left to a CRC
OPH-4     seed domain check (O4 is in candidate search only) enforced on any       b         OPEN
          received or recovered seed -> REJECTED(domain)
OPH-5     re-seed interval from measured drift (O5 perturbation drift)              c         OPEN
not edited here: orbital-phycom is changed only on the owner's ask. A repo agent with access opens these
as issues or a PR there when she says so.
```

not checked: no code run; seed-expander not read; O5 is the repo's own claim.
