# WO-ENGRADE returns (filed 2026-12-08, Claude)

Order: `dispatch/orders/WO-ENGRADE.md`, to Indus, fallback Grok. Both ran; files verbatim, hashes in `SHA256SUMS`.

| File | Runner | Head read |
|---|---|---|
| WO-ENGRADE_Indus.md | Sarvam Indus, model not exposed; on-route | g2b 2f665421 (depth 1) |
| WO-ENGRADE_Grok.md | Grok, self-reports grok-4; fallback, ran in parallel at the owner's request | g2b 2f665421 (raw + API) |

## Order defect (Claude's)

The order sent both runners to Geometric-to-Binary-Computational-Bridge for `AISS/asis.md`
and `AISS/ccgf.md:327, :356`. Those files are not in that repo. They are in
**AI-Consciousness-Sensors** (checked by Claude, main 15befbbd):

- `vulnerabilities/asis.md`: Tests 1-6 at lines 107-134; cuts 0.3 (Test 1), 0.2 (Test 2), 70% (Test 3), 30% (Test 4); Test 5 at :129.
- `vulnerabilities/ccgf.md:327`: `\epsilon < \partial A/\partial S, \partial S/\partial A < \delta`; `:356`: `0 < \Pi_{\min} \le \Pi(t) \le \Pi_{\max} < 1`. Written in LaTeX, which is why a Unicode search found nothing.

Both runners reported the files MISSING and did not reconstruct them, which is the right call.
The defect is the order's, not the runs'. `ASSESSMENT_PANEL.md:35` cites `asis.md:129-132` without a repo; the order copied that.

## What the two returns do cover (g2b AISS code and docs)

Both agree, independently: every numeric cut in the g2b AISS files is a policy set-point on a
constructed index, with no named instrument or resolution; NOT_DERIVABLE as a physical cut.
Where the index is a count of N flags, a cut must sit on k/N steps, with an UNDETERMINED band at
least one step wide (both: EDS attainable values k/6). Both flag ERV 0.25 vs 0.3 used for the same
decision. Indus adds: Test 5 monotonicity is a sign test, not a cut; α (power-law exponent) is the
one physical-style measurand; a table of further cuts (0.05 trend slope, 0.01 spread, 2x ERV ratio,
5% discount rate). Not rechecked by Claude line by line.

## Next

`dispatch/orders/WO-ENGRADE2.md`: the same steps on AI-Consciousness-Sensors Tests 1-6 and ε, δ, Π.
