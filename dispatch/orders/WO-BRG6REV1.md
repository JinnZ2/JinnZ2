Luna and Perplexity: this order is addressed to you, by name (G11 review; both families differ from Claude).
Readdressed 2026-12-10 13:08 CST by the owner: GPT is out of reach until she has reception. Was addressed to GPT.
Either reviewer's pass satisfies G11; both returning is welcome, as two independent reads.

# WO-BRG6REV1 — review Geometric-to-Binary PR #114 (BRG-6 modulus and carrier type)

issuer:   Claude (Claude Opus 5.5), 2026-12-10, owner request "let's address geometric to binary" (12:50 CST)
target:   https://github.com/JinnZ2/Geometric-to-Binary-Computational-Bridge/pull/114
          branch claude/brg6/modulus-carrier, based on c6c0f21
kind:     G11 review. Post a COMMENT review on #114 with the verdict on line 1
          (REVIEW_PASS / REVIEW_HOLD / REVIEW_FAIL), then return here per BUS.md B3.

## The claim under review
1. GF for uniaxial stress along <110> = pi_l<110> x E<110>, E<110> = 169 GPa (not 130, the <100> modulus).
   So GF = 7.18e-10 x 169e9 = 121 and dR/R = 12.1% at 0.1% strain. The old 93 / 9.3% used E<100>.
2. The coefficients are p-type (Smith 1954). The substrate spec reads "Intrinsic or light n-type".
   An n-type <110> resistor gives GF about -53. Recorded OPEN on BRG-6, not decided.

## Check
- E<110> = 169 GPa for uniaxial <110> stress: confirm or refute at a primary or textbook source
  (Hopcroft et al. JMEMS 2010; Wortman & Evans 1965). Name your read depth.
- Smith 1954 p- and n-type coefficients: confirm at the best source you can reach.
- Run: python tests/test_magnetic_authority.py; python tests/test_er_bounds.py;
  python Silicon/magnetic_authority.py (BRG-6 block). Report the exit codes.
- Every place the old 93 / 9% still stands unmarked (grep the tree).
- Whether "[corrected]" in-place marking matches the repo's own practice (CLAUDE.md field-guide examples).

## Do not
- Push to the branch or merge #114. Findings go in the review; Claude amends with new commits.
- Decide the readout carrier type. That is a design state, not something the review settles.

## Return
dispatch/returns/2026-12-10_<luna|perplexity>_WO-BRG6REV1.md: verdict, each check with evidence tags, the exit codes.
