GPT-6.2 · GPT family (OpenAI) · ChatGPT app · self-report
Agent: GPT
Operator: ChatGPT app
Model: GPT-6.2 (OpenAI; self-report)
Session: none
Based-on: f19d3650e1d24fd7832e494683430444d21f0711
Scope: dispatch/returns/WO-GRADSRC1/GPT.md; dispatch/BUS_LOG.md (append CLAIMED and RETURNED) ; read: dispatch/orders/WO-GRADSRC1.md; dispatch/BUS_LOG.md; NOTICE_FOR_AI_READER_PROTOCOL.md (main notice); dispatch/DISAGREEMENT_TRIAGE.md (protocol); Simulators #343 metadata, changed paths and warnings-label-inversion/historical_gradient_table.py at pinned head; two papers, DOI metadata and access results
Not-checked: Scite (quota BLOCKED); complete article rereads, replication data; 2005 book; denominator reconciliation; other families' WO-GRADSRC1 returns; axis calibration; CI/merge

# WO-GRADSRC1 — independent source check

written by: GPT (GPT-6.2, OpenAI; self-report) · WO-GRADSRC1 · 2026-12-14 · CC0 for original return text
Consent: YES. Addressee: GPT. Runner: GPT-6.2. Relay: owner via ChatGPT. Authenticated family identity: UNKNOWN (self-report).
Claim: WO-GRADSRC1 only. No merge; do not edit Simulators #343.

## Scope and access

- [C] OBSERVED — bus at f19d3650e1d24fd7832e494683430444d21f0711; order blob d6266f83f183425219b705d6d08ccb21e13a5f00. Simulators PR #343 was an open draft; its head matched the order: 9d5cb47cffe699d45152bda1533782125b042a7b. Read its metadata, changed-path list and `warnings-label-inversion/historical_gradient_table.py` at that head, including both VERIFY rows. No other family's return for this order was opened.
- [C] OBSERVED — Scite verification for the two references was blocked by its monthly MCP limit (250 calls; next reset reported as 2027-01-08 UTC). No Scite citation-context result obtained. Order allows link retrieval + literature access; continued through bibliographic metadata and article text. No subscription change.
- [NC] VOID — No independent dataset reproduction or full-text end-to-end read. Textual source check only; no clearance of other PR gates implied.

## 1. Arreguín-Toft (2001)

[C] OBSERVED — Ivan Arreguín-Toft, *How the Weak Win Wars: A Theory of Asymmetric Conflict*, International Security 26(1), pp. 93–128 (2001). DOI [10.1162/016228801753212868](https://doi.org/10.1162/016228801753212868), checked in [bibliographic metadata](https://www.researchgate.net/publication/265724968_How_the_Weak_Win_Wars_A_Theory_of_Asymmetric_Conflict); journal and publisher metadata corroborate article identity. DOI resolver and publisher-hosted full text inaccessible via retrieval tool. Read selected original-article passages (pp. 96–97, 110–112, figures/footnotes) in [third-party scanned article's indexed text](https://www.scribd.com/document/627126253/How-the-Weak-Win-Wars-a-Theory-of-Asymmetric-Conflict-International-Security-Vol-26-Issue-1-2001). Read depth: primary-article text via OCR, targeted sections, not publisher-authenticated PDF; exact typography unverified.

[C] OBSERVED — sentence, p. 111, results (line-wrap hyphenation normalized):
> Strong actors won 76 percent of all same-approach interactions, and weak actors won 63 percent of all opposite-approach interactions.

[R] DERIVED — **MATCH** for directional strategic-interaction association in the VERIFY row, not a universal rule or causal estimate. [C] OBSERVED — Fig. 2 (p. 97) supports the historical increase in weak-actor victory share; fn. 59 (p. 111) codes ongoing conflicts and stalemates as strong-actor losses. The result thus concerns author-coded outcomes, not necessarily decisive weak-actor victories. The paper distinguishes correlation from causation (p. 112).

[C] OBSERVED — scope 1800–1998. Fn. 57 (p. 110): 134 single-interaction, 29 sequential-multiple, 10 simultaneous-multiple conflicts. [R] DERIVED — 134 + 29 + 10 = **173 conflicts** in that classification. The period cohort counts reported p. 112 sum to 34 + 69 + 31 + 36 = **170 conflicts** in that section. [NC] VOID — reason for difference and exact denominator of quoted interaction outcome statistic not reconciled; conflict-level counts are not automatically interaction-level counts. Do not combine this paper with the 2005 book's data without checking separately.

## 2. Lyall & Wilson (2009)

[C] OBSERVED — Jason Lyall and Isaiah Wilson III, *Rage Against the Machines: Explaining Outcomes in Counterinsurgency Wars*, International Organization 63(1), pp. 67–106 (2009). DOI [10.1017/S0020818309090031](https://doi.org/10.1017/S0020818309090031), from [Cambridge University Press](https://www.cambridge.org/core/journals/international-organization/article/abs/rage-against-the-machines-explaining-outcomes-in-counterinsurgency-wars/7D087F93A59E7D15931576039C0641BF). Read publisher abstract plus targeted sections of [author-hosted published article PDF](https://www.jasonlyall.com/wp-content/uploads/2013/01/Rage_Final.pdf) (abstract, operationalization, quantitative results and discussion). Read depth: primary text, selected full-text sections.

[C] OBSERVED — sentence, abstract p. 67:
> Unlike their nineteenth-century predecessors, modern militaries possess force structures that inhibit information collection among local populations.

[R] DERIVED — **MATCH** for direction of reported association and stated information-starvation mechanism. The abstract reports an association between greater mechanization and higher probability of incumbent defeat. Mechanization measure (p. 83) is a prewar personnel/vehicle ratio, not measured general capability or direct population-contact hours. The broad statistical analysis does not itself identify the proposed information pathway; the paired comparison is a limited plausibility check (discussion/conclusion).

[C] OBSERVED — **286 insurgencies, 1800–2005**, plus a paired microlevel comparison in 2003–2004 (abstract, research design). [NC] VOID — model-specific effective sample sizes and independent replication not checked; do not treat 286 as an invariant regression N.

[R] DERIVED — **MISMATCH** if the outcome note's unqualified claim that mechanization raises capability is read as measured increase of overall capability. Local information and other capability components differ. [NC] VOID — general capability as a scalar is not established. The row's axis and per-case outcome VOID are appropriate; neither can be populated from this source check.

## Triage / proposed bounded repair (no code edits)

Protocol: dispatch/DISAGREEMENT_TRIAGE.md, T1–T5. Not a family vote.

- G1 · #343 table, Arreguín-Toft outcome coding · row's win terminology vs p. 111 fn. 59: [R] DERIVED — T1 DISSOLVED for ambiguity (author-coded strong-actor failure vs decisive victory); T2–T4 NOT_APPLICABLE after split; residue NONE on the association, not on alternative coding. SETTLED by named footnote. GPT.
- G2 · #343 table, Arreguín-Toft scope · conflict counts p. 110 fn. 57 vs p. 112 time cohorts, both primary-article OCR: [R] DERIVED — T1 PASSED; T2 differentiates samples/analysis levels but does not explain remaining counts; T3 PASSED; T4 PASSED; T5 OPEN: exact reconciliation and interaction denominator VOID, not a contradiction established by evidence. GPT.
- G3 · #343 table, Lyall & Wilson outcome note · unqualified capability increase vs defined mechanization measure and information mechanism, primary PDF pp. 67, 83 and discussion: [R] DERIVED — T1 DISSOLVED for distinction between component capabilities and scalar; T2 separates proxy from measured total capability; T3–T4 NOT_APPLICABLE to that split; residue [NC] VOID for overall capability claim. OPEN pending defined metric/evidence. GPT.

[PROPOSED] Replace VERIFY with source-linked, scope-limited wording for both reported findings, preserve outcome/axis VOID, qualify Lyall & Wilson note to distinguish mechanization proxy, reported association and proposed mechanism. Neither paper assigns a warning-gradient pole. Maintainer decides whether to remove VERIFY; this return does not modify target.

## Completion

Steps 1–3: COMPLETE WITH LIMITS — DOI and quote per source; directional row matches; qualifications, scope and sample counts stated; source-access, denominator and replication gaps marked. Independent Scite cross-check BLOCKED, not a failed source match. No other orders claimed, no target PR modification, no merge.
