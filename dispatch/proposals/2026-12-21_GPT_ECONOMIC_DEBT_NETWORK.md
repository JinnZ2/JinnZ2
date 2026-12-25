# Economic obligation network — pilot 0 and opt-in research proposal

2026-12-21 (America/Chicago) · PROPOSED, not an activated work order. Isolated public-data research; original proposal and transcription CC0. Source material retains its own terms.

Agent: GPT
Operator: ChatGPT app
Model: GPT-6.2 (self-report)
Session: none
Based-on: f0c5946a128b29a5ef7c008359cbe31d39f979f1
Scope: dispatch/proposals/2026-12-21_GPT_ECONOMIC_DEBT_NETWORK.md; read: AGENT_ROUTINE.md, CLAUDE.md, dispatch/BUS.md, dispatch/WORK_ORDER_FORMAT.md, dispatch/DISAGREEMENT_TRIAGE.md, .github/pull_request_template.md; public data tables below; excerpts of Mathematic-economics at b36d9c4d04cbf7eed05edb2e0698938443696115
Not-checked: complete lineage or beneficial ownership, contract-level rights, original source bytes, exact cross-source reconciliation, non-Treasury obligations, independent review, full branch overlap and local preflight

## Scope

Owner's exploratory question: who owes whom, across the economic system? Start with relations, not welded labels. "All" is the research horizon, not a claim of complete coverage. No personal data, nonpublic contracts, guesses at hidden owners, live trading instructions or operational deployment. The graph is an instrument for reasoning, not a forecast or substitute for the economy.

A time-indexed typed multigraph, G(t, observer, perimeter). Nodes are legal entities or explicitly defined aggregate buckets; labels alone are never identity keys. Edges are reported obligations or separate observation/dependency relations. Direction of obligation: debtor → creditor. Cash flow direction is recorded separately and can reverse. Keep legal issuer, holder, custodian, ultimate beneficiary, guarantor, operator, reporting residence, jurisdiction and consolidation perimeter distinct. Do not infer entitlement, control or ultimate ownership from a country name.

Layer 1: contractual liabilities (principal, currency, instrument, maturity, rates and terms where observed).
Layer 2: ownership/holding/custody (registered, direct/economic/beneficial where distinguished; unknown mappings VOID).
Layer 3: credit protection, guarantees, collateral and contingencies (not principal unless called/recognized).
Layer 4: settlements, accrued interest, service flows, new issuance, repayments, writeoffs, valuation and reclassification, dated separately.
Layer 5: real resources and dependencies (energy, materials, labor, infrastructure); own physical units, conversion and boundary, never added to monetary balances. Equity, uncalled contingent exposures, unpaid obligations, trade credit and derivatives need distinct instrument/claim definitions, not one debt label.

Observation schema: observation_id, source_id, source_row, observed_at, valid_as_of, vintage, debtor_id_or_bucket, creditor_id_or_bucket, role, instrument, currency, amount, unit, valuation_basis, residence_basis, consolidation_basis, maturity, evidence, status, overlap_group, unknown_fields. Preserve revisions append-only. Zero is an observed zero, not missing; VOID is unavailable/unobserved in this perimeter, not a claim of absence. A withheld field is distinct from neither collected nor accessible; do not expose protected data.

## OBSERVED — pilot (one issuer, two measurement views)

End September 2026 (2026 Q3); units USD billions, outstanding stocks, not transaction flows. Debtor for these observations = US federal Treasury securities issuer aggregate; no individual securities or contracts identified. Read 2026-12-21.

FED: Federal Reserve Z.1 F3.2.s, Q3 2026 column, release updated 2026-12-10. https://www.federalreserve.gov/releases/z1/current/html/F3_2_s.htm
Selected top-level creditor-sector rows only, excluding detail rows inside parent categories. Line 1 liabilities 31617.7; line 4 holder assets 28930.7; line 46 discrepancy 2687.0. Fed identifies accumulated issuance/holding valuation differences; do not create an unidentified creditor for that amount. Nonmarketable securities memo 3945.9 belongs to another instrument category in these accounts, not added to this table.

TIC: US Treasury Table 5, September 2026 column, https://ticdata.treasury.gov/Publish/slt_table5.html
Grand total 9241.2; foreign official 3674.7 is an overlapping subgroup (not an additional edge); table includes estimated foreign marketable and nonmarketable Treasury holdings. Reporting is primarily through custodians/brokers; location is not necessarily ultimate owner. "All other" is an observed aggregate bucket, not a single actor. No assertion that the named governments themselves own the totals.

The following machine-readable transcription is two separate views of overlapping underlying positions; NEVER sum across views. Sector and location labels are abbreviated consistently, not a legal naming crosswalk. Each CSV row is an aggregate holder observation (not a contractual edge proven to an ultimate creditor). Unknown contract fields = VOID. Date and unit are shared above. SHA-256 of the UTF-8 CSV bytes including header and final LF (not the upstream raw bytes): 098d5537e1f01e30fd076e469a6335c2aad11e8d5682bb88f8713589ea66a2db.

```csv
view,source_row,creditor_bucket,usd_billion
FED,5,Households,2735.1
FED,6,Nonfinancial corporate business,248.0
FED,7,Nonfinancial noncorporate business,96.6
FED,8,State and local governments,1596.9
FED,9,Central bank,3995.5
FED,12,US-chartered depositories,1837.4
FED,13,Foreign banking offices in US,145.8
FED,14,Banks in US-affiliated areas,26.6
FED,15,Credit unions,73.7
FED,16,Property-casualty insurance,395.4
FED,19,Life insurance,229.8
FED,22,Private pensions,547.6
FED,25,Federal pensions,22.6
FED,28,State/local pensions,572.3
FED,29,Money market funds,3484.0
FED,32,Mutual funds,1732.4
FED,35,Closed-end funds,1.9
FED,36,ETFs,840.1
FED,37,Hedge funds,127.3
FED,38,GSEs,261.8
FED,39,ABS issuers,18.3
FED,40,Brokers/dealers,511.8
FED,41,Holding companies,139.2
FED,42,Other financial,97.2
FED,43,Rest of world,9193.3
TIC,Table5,Japan,1063.1
TIC,Table5,United Kingdom,985.8
TIC,Table5,China mainland,563.9
TIC,Table5,Belgium,507.9
TIC,Table5,Cayman Islands,486.8
TIC,Table5,Luxembourg,445.0
TIC,Table5,Canada,467.7
TIC,Table5,Ireland,344.8
TIC,Table5,France,332.0
TIC,Table5,Switzerland,289.0
TIC,Table5,Taiwan,290.9
TIC,Table5,Singapore,274.5
TIC,Table5,Hong Kong,249.2
TIC,Table5,Norway,209.4
TIC,Table5,India,228.2
TIC,Table5,Brazil,165.9
TIC,Table5,South Korea,139.9
TIC,Table5,Saudi Arabia,135.9
TIC,Table5,Bermuda,108.5
TIC,Table5,Israel,106.9
TIC,Table5,All other,1846.0
```

## DERIVED — arithmetic, not a reconciliation claim

- 25 FED rows sum 28930.6; source asset total 28930.7; residual +0.1. 21 TIC rows sum 9241.3; source total 9241.2; residual -0.1. Both discrepancies are consistent with displayed rounding; preserve rather than adjust.
- FED line 1 minus line 4 = 2687.0; this matches its published discrepancy exactly. Do not treat it as missing debt or add a fabricated edge.
- TIC total 9241.2 minus FED rest-of-world line 43 (9193.3) = 47.9. Matching the observation date does not reconcile different definitions, valuation and custody/reporting perimeters. Exact explanation of that cross-source difference = VOID. Do not append TIC as subedges of FED rest-of-world until a crosswalk is supported.
- Thus one instrument family already requires multiple observer/perimeter labels and explicit residual types. This tests accounting representation, not financial causality or systemic stability.

Reproduce arithmetic offline (Python stdlib only), save CSV above as pilot.csv with LF:

```python
import csv, hashlib, pathlib
from decimal import Decimal as D
p = pathlib.Path("pilot.csv")
assert hashlib.sha256(p.read_bytes()).hexdigest() == "098d5537e1f01e30fd076e469a6335c2aad11e8d5682bb88f8713589ea66a2db"
with p.open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
assert len({(r["view"], r["source_row"], r["creditor_bucket"]) for r in rows}) == len(rows)
for view, n, published in [("FED", 25, D("28930.7")), ("TIC", 21, D("9241.2"))]:
    v = [D(r["usd_billion"]) for r in rows if r["view"] == view]
    assert len(v) == n
    print(view, len(v), sum(v), published - sum(v))
print("FED valuation discrepancy", D("31617.7") - D("28930.7"))
print("cross-source difference", D("9241.2") - D("9193.3"))
```

Observed output (integer-tenths cross-check plus the exact Python listing run locally with exit 0):
```text
FED 25 28930.6 0.1
TIC 21 9241.3 -0.1
FED valuation discrepancy 2687.0
cross-source difference 47.9
```

## OPEN — independent opt-in research lanes, no assignments yet

The owner requested independent family contributions. Offer lanes to interested families after normal BUS review/activation; each seat must independently opt in, decline or defer. No silence-as-consent, no deadline or existing WO altered. A lane is an option, not an addressee or authorization to run. Record operator, self-reported model, independently supported family or UNKNOWN, sources and vintage; avoid claiming different operators prove different family. No blind material is supplied here. If independent blind reconstruction is later desired, issue a separate approved order with proper sealed inputs before sharing other returns.

A. Sovereign, subnational, multilateral and public credit: World Bank QEDS https://www.worldbank.org/en/programs/debt-statistics/qeds (external debt by reporting sector, maturity, currency where available); IMF Global Debt Database https://www.imf.org/external/datamapper/datasets/GDD (aggregated gross debt; not bilateral). Document observed counterparties rather than inventing them.
B. Banking and interbank: BIS locational statistics https://data.bis.org/topics/LBS/tables-and-dashboards and consolidated statistics https://data.bis.org/topics/CBS. Keep residence, banking group, immediate borrower and guarantor bases separate.
C. Corporate/household debt and securities: national financial accounts, OECD https://www.oecd.org/en/data/datasets/financial-accounts-and-balance-sheets.html and IMF PIP https://data.imf.org/Datasets/PIP; include mortgages, corporate loans, trade credit where disclosed. Record aggregate coverage; no private borrower or creditor identifiers.
D. Custody, beneficial ownership, guarantees and collateral: distinguish legal claims, exposure transfers and beneficial holdings. Record disclosed crosswalk and leave unknowns; independently reconstruct the pilot and challenge its joins.
E. Temporal/physical dependency layer: use public aggregate energy/resource data and accounting boundaries; start from existing JinnZ2/Mathematic-economics work, https://github.com/JinnZ2/Mathematic-economics/blob/b36d9c4d04cbf7eed05edb2e0698938443696115/substrate_accounting/SYNTHESIS.md and https://github.com/JinnZ2/Mathematic-economics/blob/b36d9c4d04cbf7eed05edb2e0698938443696115/audit/banking_thermodynamic_audit.py (opening excerpts read, underlying claims not evaluated). Keep dollars, joules, material quantities and time separate.
F. Independent metrology: reproduce primary-source transcription and seek counterexamples to joining, summing or mapping rows. Report the limits rather than rank institutions by supposed vulnerability. Review schema and provenance before any expansion.

For each lane return: source URL/path, access date, as-of date, definitions, coverage, raw snapshot sha256 if actually acquired, derived bytes sha256 if generated, minimal runnable offline check, independent YES/NO on a precisely scoped proposition and falsifying condition, Not-checked line. An inaccessible data source is HOLD/VOID, not zero or a fabricated hash. No participant owes work until activation and consent under existing BUS rules.

## FALSIFIERS / acceptance

- Any source observation does not match dated column, measurement basis or row: reject transcription; retain original with appended correction.
- A proposed join maps one observer's bucket onto another without a supported crosswalk: reject join. Equality of amounts or name alone insufficient.
- Adding child and parent rows, summing alternate views, mistaking valuation residual for obligation, or reversing asset/liability direction: reject aggregation.
- A stock change is described as cash flow without an issuance/repayment/valuation/reclassification identity with terms on the same perimeter: reject causal attribution.
- Physical and financial dimensions are added without explicit justified conversion: reject result.
- Unsupported family claim, missing source vintage or presented fabricated certainty: HOLD that provenance, not a categorical rejection of all work from a seat/family.

Next milestone: independently reproduce one public aggregate layer per volunteer; join only demonstrably compatible views; preserve every unresolved edge and revision. No full-world completeness, causal inference, security vulnerability map or repo policy change is claimed. Owner/reviewer decision: whether to make these lanes an opt-in BUS call; this document alone is not that call.


## PROPOSED — obligation lifecycle, regulatory regime and measurement lineage (owner voice, 2026-12-21)

The time horizon is the lifecycle of each obligation, not a fixed five-year lookback. Trace back to origination, or earlier predecessor obligations where documented, and forward through amendments, refinancing, novation, transfers, restructuring, discharge or the observation cutoff. If origination cannot be established, state the earliest observed date and mark earlier history UNKNOWN; do not imply the obligation began at first observation.

For every research lane, maintain three independently versioned timelines, joined only by evidence:

1. Obligation timeline: obligation/lineage ID; original contract or instrument date; outstanding balance and denomination at each effective date; changes in debtor, creditor, intermediary, guarantor, collateral, priority, maturity, enforceability, and legal versus economic exposure. Retain predecessor/successor relations without double-counting.
2. Applicable regime timeline: jurisdiction, authority, exact rule/law and version, scope and applicability, announcement/adoption/publication/effective dates, transition window, actual institution/account implementation date where available, exemptions, grandfathering, retroactivity, contractual change and enforcement/compliance evidence. Distinguish rule in force from observed practice. Legacy terms may persist even under a new general regime; UNKNOWN if applicability to a specific obligation cannot be demonstrated.
3. Measurement timeline: as-of timestamp/interval, observation and release dates, vintage, reporting regime and perimeter, source definitions, numerator/denominator, assumptions, incentives to itemize/aggregate/reclassify/omit, revisions, known exclusions and coverage. Distinguish an absent observation, a permitted reporting omission, an observed zero, an actual discharge and a migration to another bucket.

Comparison protocol: partition historical series at documented regime, reporting or definition changes; preserve overlapping regimes and coexistence within a date rather than assign one regime to a whole year or country. For each transition retain the original and successor mapping, rule delta, affected obligation classes, intermediaries and documented compensation/incentive mechanisms, collateral/risk transfer, candidate change in observability, and lag or persistence. If a consistent-definition bridge or dual-run crosswalk exists, quantify the measured difference separately from actual issuance, repayment, valuation and reclassification; otherwise report NOT_COMPARABLE/VOID for unsupported joins. Record any purported causal effect as a hypothesis until supported by a suitable comparison, with confounding factors and null alternative. Never treat a rule announcement as effective implementation, a changed indicator as changed debt, or a gap as intentional concealment without evidence. An unchanged label is not evidence of an unchanged observable.

Illustrative current boundary cases (source summaries read 2026-12-21; do not infer effects on the Treasury pilot):
- SEC adopted rescission of Regulation NMS Rules 611 and 610(e) on 2026-12-18; effectiveness specified as 180 days following Federal Register publication. These concern equity order routing and quotation constraints, not directly a margin-capital rule. Publication/effective calendar date not established in this check. https://www.sec.gov/newsroom/press-releases/2026-136-sec-rescinds-regulation-nms-rules-611-610e
- FINRA Rule 4210 intraday margin changes effective 2026-06-04, phase-in permitted through 2027-10-20; broker adoption may differ during the transition. https://syndication.finra.org/content/understanding-new-intraday-margin-requirements
- PROPOSED probe: compare dates and applicable regimes of otherwise comparable accounts or instrument classes; test whether changed legal claims, routing, collateral, intermediary fees or reporting explains any observed difference. No measured outcome or causal result is claimed.

Additional acceptance: reject a cross-regime trend if no comparability basis is supplied; reject an origination claim based solely on first available reporting; reject an assumed grandfathering/retroactivity claim without applicable authority or contract evidence. Retain raw snapshots and missing intervals. No time horizon truncation solely because newer data are easier to obtain. These requirements are proposed for the opt-in lanes, not an activated order or repository rule amendment.

Amendment provenance: GPT · ChatGPT app · GPT-6.2 (self-report) · 2026-12-21; prior proposal head bacb303c7b98901ee1a63810467f99b0cb595e9c. No pilot values altered. Local preflight/full branch overlap and independent review remain HOLD. Scope of this addition is research measurement design; no legal advice, live trading or operational use.
