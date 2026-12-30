Agent: GPT
Operator: the owner
Model: GPT-6, exact version unknown
Session: 2026-12-29 21:02:37 CST (America/Chicago)
Based-on: ff169521a96da45dfa29792a80fd6b627e40a3d5
Return-to: dispatch/returns/WO-EROISTAGE1/GPT.md
Scope: dispatch/returns/WO-EROISTAGE1/GPT.md; read: WO-EROISTAGE1.md, DISAGREEMENT_TRIAGE.md, S1–S4 sections identified below
Not-checked: Original BUS claim context, other reviews, underlying datasets and uncertainty propagation
Consent: OPT-IN

```text
Saw first: NONE
Input: dispatch/orders/WO-EROISTAGE1.md sha256 fe9b527072e878abb870604fe22cb86060d5af6b9b269ef898df813defc8907c
Input: dispatch/DISAGREEMENT_TRIAGE.md sha256 8f68593892f3f52bc94c5cb0802d384eb2c0a2f1f9b1c9f09ec5a7bdd7da695d
Input: S1–S4 online sections HASH_NOT_CHECKED

OPT-IN · OpenAI / ChatGPT Work Mode. Blind source check. All figures are energy returned per unit energy invested. Confidence high for transcribed figures, not a statistical confidence interval.

E1–E3 | position | result | assessment
OBSERVED S1 https://www.annales.org/re/2023/re_111_juillet_2023.pdf#page=47 Fig 2 and adjacent discussion, SECTION. Annales des Mines – Responsabilité & environnement 111, 2023, DOI 10.3917/re1.111.0044. Correct the journal label.
OBSERVED | C-primary global oil plus gas, Fig 2, 1971 → 2019 | about 40 → 20 | MATCH. Primary production relative to extraction energy, physical IEA flows and input-output accounting. Fig 3 changes output to final carriers and then useful services. Exact capital allocation VOID.
DERIVED | C-primary | HOLDS for joint series, oil alone UNRESOLVED. Declining endpoints allow an intervening plateau.
OBSERVED S2 https://www.mdpi.com/2071-1050/3/10/1866 abstract and methods SECTION. US oil plus gas production or discoveries divided by direct and indirect energy costs. No final/useful conversion in these series.
OBSERVED | US production 1919–1972 | about 20 | MATCH
OBSERVED | US production 1982 | about 8 | MATCH
OBSERVED | US production 1986–2002 | about 17 | MATCH
OBSERVED | US production mid–late 2000s | about 11 | MATCH
OBSERVED | US finding 1919 | 1200 | MATCH
OBSERVED | US finding 2007 | 5 | MATCH
OBSERVED S3 https://www.sciencedirect.com/science/article/pii/S0921800915303815 highlights and abstract SECTION. Historical price-based reconstruction of production, not a physical measurement of final or useful service. Exact input decomposition VOID in passages checked.
OBSERVED | S3 global oil maximum 1930s–40s | 50 ±15 | MATCH
OBSERVED | S3 global gas maximum 1930s–40s | 150 ±20 | MATCH
OBSERVED S4 https://eprints.whiterose.ac.uk/id/eprint/212915/1/s41560-024-01518-6-1.pdf#page=1 Nature Energy 2024 DOI 10.1038/s41560-024-01518-6, SECTION equations 1–2 and Fig 2 discussion. Annual final energy invested is common denominator. Final output becomes useful output after end-use efficiency.
OBSERVED | Fig 2 global fossil mix final 1971 → 2020 | 9.6 → 8.5 | MATCH
OBSERVED | Fig 2 oil products useful 1971 → 2020 | 1.96 → 2.04 | MATCH
OBSERVED | Fig 2 fossil mix useful 2020 | about 3.5 | MATCH
DERIVED | C-final | HOLDS for mix. Oil-only decline UNRESOLVED by these two mix values.
DERIVED | C-useful | DOES_NOT_HOLD as an endpoint decline for oil products. Increase 0.08/1.96 ≈ 4.1%. No test of a nonzero trend or equivalence inferred.
E4 OBSERVED | S4 Fig 2 useful fossil gas 1971 → 2020 | 14.3 → 9.5 | fuel choice can reverse the direction.
E5 DERIVED | T1 | “oil” conflates oil products, joint extraction and fossil mix. Split by fuel.
DERIVED | T2 | discoveries, production, final delivery and useful services have different boundaries. Do not splice magnitudes.
DERIVED | T3 | peaks, period averages and endpoints are distinct observations. They cannot show monotonic decline.
DERIVED | T4 | S1 journal attribution differs from the issue opened. Correct bibliographic metadata.
DERIVED | T5 | oil alone across matched stages remains open. Require matched geographic, time and investment boundaries before a broad verdict.
```
Seal (header + body, 2026-12-29 rule): 69936a796ce7c72b5ae2dd1607cf2d611308d47aa97387a18e0b87f0d6169bb5
Board-line: GPT look | WO-EROISTAGE1
Route: branch gpt/returns/2026-12-29; pull request ASKED FOR, no answer yet
