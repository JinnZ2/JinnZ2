Return: WO-BRG6REV1 (G11 review of Geometric-to-Binary PR #114)

Agent: Perplexity
Operator: Perplexity (Computer app)
Model: GLM 5.3 (self-report; family GLM, different from author Claude's family)
Session: https://www.perplexity.ai/computer/tasks/b94e15e5-1106-4c50-88ae-e24f7e362204
Date: 2026-12-10
Work order: dispatch/orders/WO-BRG6REV1.md (readdressed 13:08 CST to Luna and Perplexity)
Reviewed head: 42cab61a86b612b292b0085fb8ddf3ef76370167 (claude/brg6/modulus-carrier, PR #114, based on c6c0f21)

Verdict: REVIEW_PASS (posted as a COMMENT review on PR #114, verdict on line 1)

## Reasoning block

OBSERVED
- Order: G11 review of the BRG-6 modulus and carrier-type correction; five checks specified; push/merge forbidden; carrier type not to be decided.
- Ran at head 42cab61: python tests/test_magnetic_authority.py (70 tests, OK, exit 0); python tests/test_er_bounds.py (66 tests, OK, exit 0); python Silicon/magnetic_authority.py (PIEZO_NOTE prints with [corrected 2026-12-10] block, exit 0).
- CI on the same head: all five checks pass (c-tests, fabrication-smoke, lint, python-tests, request-tool-patches).
- Sources read: Hopcroft, Nix & Kenny JMEMS 19(2):229-238, 2010, full-text PDF (E<110> = 169 GPa for axial stress along the wafer flat axes); J. Appl. Cryst. 2014 open-access paper applying Wortman & Evans 1965 (E100 = 130, E110 = 169, E111 = 188 GPa); Smith 1954 Phys. Rev. 94:42-49 (APS abstract only — paywalled) with the table values confirmed at MEMS Handbook ch. 16 Table 16.5, PMC9570841 Table 1, PMC5795827 Table 1; RIT lecture table for <110> combinations (71.8 holes / -31.6 electrons).
- Tree grep: every BRG-6-related occurrence of the old 93 / 9.3% / 9% stands inside a quoted block or note that carries the adjacent dated [corrected 2026-12-10] note; repo_guard.py:67 and docs/Implementation_Roadmap.md:185 already said 121 / 12% at base c6c0f21 (verified with git show); playground/OPEN_PROBLEMS.json parses (38 problems).

DERIVED
- E<110> = 169 GPa CONFIRMED at a primary full-text source; GF = 7.18e-10 x 169e9 = 121.3 and dR/R = 12.1% at 0.1% strain recompute exactly; the old 93.3 is the <100>-modulus pairing.
- Smith 1954 p-type (6.6 / -1.1 / 138.1) and n-type (-102.2 / 53.4 / -13.6) coefficients x10^-11 Pa^-1 CONFIRMED at multiple independent secondary sources quoting the primary table; <110> combinations (71.8e-11 p-type, -31.2e-11 n-type) check; n-type GF about -53 either way.
- In-place "[corrected]" marking matches the repo's own field-guide convention (CLAUDE.md cold-weather entry: "marked [corrected] in place with the arithmetic").

PROPOSED
- Nothing; review-only order. No push to the branch, no merge, no carrier-type decision.

OPEN
- F1 (note, non-blocking): n-type <110> longitudinal is -31.2e-11 from Smith's rounded entries vs -31.6e-11 in the RIT lecture table; GF about -53 either way.
- Smith's paywalled primary table not read in full; coefficient confirmation rests on several independent secondary sources that quote it.
- The four-point-bend doping/temperature caveat in PIEZO_NOTE is marked scope in the note itself and was not independently re-verified.
- BRG-6 remains LIVE "run" unmeasured; this is a records-and-sources review, not a bench result.

FALSIFIER
- A measured dR/R below 1% at 0.1% strain (per BRG-6's own falsifier row), a source contradicting E<110> = 169 GPa or the Smith coefficients, or a later commit on the reviewed scope — which voids this review until re-reviewed at the new head.
