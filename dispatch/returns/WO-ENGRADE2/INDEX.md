# WO-ENGRADE2 returns — index

Order: dispatch/orders/WO-ENGRADE2.md. Target: AI-Consciousness-Sensors at 15befbbd6ce65aecdc48e3d736d984f491a8d8f6
(vulnerabilities/asis.md Tests 1-6, ccgf.md:327 (epsilon, delta), ccgf.md:356 (Pi), asis-continued.md).

| Runner | File | Routing | Status |
|---|---|---|---|
| Indus | WO-ENGRADE2_Indus.md | on route | full pass |
| Grok | WO-ENGRADE2_Grok.md | fallback, ran in parallel | every cut NOT_DERIVABLE, bands UNDETERMINED |

Hashes in SHA256SUMS.

## Claims rechecked by Claude on origin/main (2026-12-08)

- asis.md:91: validity is an iff on A1-A6 ("valid and actionable IF AND ONLY IF"). Reproduces.
- asis.md:16 (A1): constraint is dTrust/dt bounded and continuous. asis.md:26 (A2): C(a) and C(b) disjoint.
  Tests 1 and 2 do not test these constraints. Reproduces Indus's finding.
- asis.md:440 "Equation Defect Score" vs asis-continued.md:54 "Emergent Dissonance Score": one acronym, EDS, two quantities. Reproduces.
- asis.md:445: D_i in {0, 1}, binary flags. Reproduces.
- Bhatia-Davis on [0,1] data: VMR <= 1 - mu. Random search gives max VMR 0.3 at mu 0.7 and 0.2 at mu 0.8.
  Test 1's 0.3 cut cannot be crossed once mean Trust >= 0.7. Reproduces.

## Indus findings not rechecked here (carried)

- The six tests are applicability checks, not quality cuts.
- Test 2: 0.2 = 2.8 s_r/|C| needs s_r <= 7.14% of mean, about 32 runs.
- Test 3 has an escape clause. Test 4 cannot fail (open-set denominator; effective cut 33-50% at small n).
- Test 5 is a sign test, not a slope test. Test 6 should be a loading budget.
- epsilon/delta is dimensionally incoherent; proposed replacement: loop gain L = (dA/dS)(dS/dA), 0 < L < 1.
- Pi: Pi_min > (k-1)/(2n), plus a setpoint is needed.
- The 3-of-6 rule needs an UNREAD state.
- asis.md is canonical for Tests 1-6; the g2b ASSESSMENT_PANEL is commentary.

All replacements are PROPOSED. Owner voice 19:33 CST: they are settled by evidence, proven by experiment to engineering grade, not by owner preference. Gap: no experiment has run any replacement yet; a work order is owed. Nothing in ACS is edited by this filing.
