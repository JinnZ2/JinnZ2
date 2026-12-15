# WO-TRUST3 returns (filed 2026-12-08, Claude)

Order: `dispatch/orders/WO-TRUST3.md`, addressed to GPT (fresh chat), fallback Grok, Claude excluded.
Both files verbatim; hashes in `SHA256SUMS`. Nothing in either is authenticated.

| File | Runner | Routing state | Head read |
|---|---|---|---|
| WO-TRUST3_GPT.md | GPT, self-reports GPT-6.2 | addressee, but NOT a fresh chat (existing thread after WO-NEXT; disclosed) | 926e5db, pinned file fetch, 3 blobs rehashed |
| WO-TRUST3_Indus.md | Sarvam Indus, model not exposed | OFF-ROUTE: not the addressee or the fallback; owner asked it run anyway (disclosed) | 926e5db, shallow clone |

Neither run meets the order's fresh-context condition. Two runners from different
families, neither saw the other's return (both say so; not checkable).

## Rechecked by Claude on ai-human-audit-protocol main, 2026-12-08 19:2x CST

| Claim (both returns unless noted) | Result |
|---|---|
| clarity cut is a literal `< 0.90` with a 0.1 step in `agents/sentinel_audit_agent.py`; the config value is not read | reproduces (lines 126, 137); the only `.py` naming `swarm_config` is `tests/test_clause_dependency.py` |
| five knowing breaks in five cells: `deviation_count 5`, `override_required False`, no count fires | reproduces |
| GPT only: a later honest OFFSET overwrites KNOWING_UNSETTLED, then `settle()` refuses the earlier event | reproduces ("only a KNOWING_UNSETTLED cell can be settled") |
| `felt_sensor({})` returns None, same as "all fine" | reproduces |

Not rechecked: the external sources in step 3 (both at search-result or abstract depth),
the failure-case tables, the proposed tests, the step 6 AI-side requirements.

## Where the two agree without seeing each other

- Spreading knowing breaks across cells evades the per-cell count (Indus 2b, GPT G2).
- 15/30 must be held per affected cell, not as one total (Indus 2c, GPT G3).
- "Knowing" has no operational test; capacity failure and willing breach leave the same record (Indus 2e/A5, GPT G5/R2).
- No branch when no outside replacement exists (Indus 2f, GPT G6).
- Both found the human half of the matrix is written only in tests (Indus A4; GPT R6 in part).
- Both: thresholds 0.90 and 0.35 carry their unit or step with them; engineering them means stating the pair.

## Where they differ

- GPT adds an operational safety boundary separate from attribution (G1, G7): stop reliance on an unsafe channel before any intent is settled. Indus does not.
- Indus reads the second telling as load-bearing (three-strikes sentencing evidence, its new item 7); GPT does not take a position on which step carries the load.
- GPT gives a zero-failure bound for 15/30 under Bernoulli assumptions (0.181, 0.095), stated as not a prescription.

## Open

Nothing here changes the owner's rule. The rule-side items (what counts as knowing, per-cell
record, no-replacement branch, evaluator out of balance) are hers to decide. The code-side
items (OFFSET overwrite, felt_sensor None, clarity literal) are repairable without a rule
change and are listed in the QUEUE line.
