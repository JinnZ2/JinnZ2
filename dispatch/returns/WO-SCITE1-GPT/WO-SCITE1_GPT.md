# WO-SCITE1 — GPT independent return

runner: GPT (ChatGPT)  
model: GPT-6.2 (self-reported)  
family: GPT / OpenAI  
Scite used: **Y** — live Scite literature searches and body-text retrieval  
date: 2026-12-08 CST (2026-12-09 UTC)  
pin: JinnZ2/Simulators main = `45e260bb34f6b88fc3b53a5bf2bff3fab96cfa1f`  
license: CC0 (this audit, not underlying publisher material)  
repository action: read only; no push, comment, merge, or repository write.

## Scope and disposition

The requested clone resolved to exactly the specified SHA; origin/main in that clone did not move from the pin. All 27 Part A rows were looked up, re-filled, and passed the repository's own syntax/state validator: **16 VERIFIED, 3 CORRECTED, 8 UNREACHABLE, 0 NOT_FOUND**. Part B is a partial source-identification/read audit, not a coverage proof. Every requested claim ID was inspected, but some bibliographic pointers cannot be recovered, and not every source asserted in GM_015 was individually reached. Details and residuals below.

Scite searches came first, then source records, full-text/excerpt retrieval, or publisher/institutional links as needed. Query counts are per-row relevant retrieval attempts, including shared searches and unsuccessful attempts; shared queries are counted for each row they serve, not as unique server calls. Counts were manually reconstructed from the retrieval sequence. Primary depth means an original source's actual relevant body passage was read (including indexed full-text body excerpts); abstract-only and search-result table snippets are not primary. Existence is separate from claim comparison. An indexed paper can exist while the exact claim stays UNREACHABLE. Citation tallies are Scite's classified statement counts, not numbers of distinct citing papers and not scientific verdicts. “—” means no tally returned or no matching Scite record, not zero. Original references and source links are not replaced by candidate papers without explicit labeling.

## Part A — replacement ledger

The following are the 27 replacement lines in the requested 11-field format. Header is explanatory; the validated input consisted of the lines beginning with A followed by digits.

```text
id | rep | sec | cite | claim | reached | queries | exists | says | found | depth
A06 | P | P4.1 | arXiv 2609.13478 | six fusion tensors totaling 32.8M parameters | Y | 14 | Y | UNSEEN | Six tensors confirmed in Appendix C.2 and Table 6 caption; exact 32.8M total not recovered from indexed table text. | primary
A08 | P | P1 | arXiv 2609.13478 | notes match v1 (50.4/60.0); v2 reports 47.8/64.0 | Y | 8 | Y | UNSEEN | v1 mirror abstract reports 50.4/60.0; Scite body and latest mirrored listing report 47.8/64.0; exact v2 label not independently retrieved. | secondary
A09 | P | P1 | arXiv 2609.13478 | published Sep 30, 2026 | Y | 6 | Y | DIFFERS | Mirrored submission history: first submission 11 Sep 2026; later listing 30 Sep 2026 describes a revision; journal publication not established. | secondary
A16 | P | P1 | inha.ac.kr | title "Tokenization and Architecture Jointly Allocate Component Roles in Time Series Transformers" | Y | 6 | Y | MATCH | Exact paper title in Scite record arXiv 2611.31730 and Inha AI center notice of 13 Oct, line 150; original cited URL not reached. | secondary
A19 | P | P1 | viterbischool.usc.edu 2026/10 | "Confirmed verbatim" | Y | 2 | Y | UNSEEN | USC article line 32 says a surrogate could evaluate over 1,000 road configurations per second; exact report quotation is not reproduced in ledger, so verbatim comparison impossible. | primary
A25 | P,C | P3.6,P6,C4.3 | arXiv 2609.06986 | general capability ~13% merged LoRA vs ~28% orthogonal LoRA; >40 pts below base | Y | 9 | Y | DIFFERS | Appendix E.9: merged LoRA 13.0% and 13.4% absolute four-benchmark accuracy; O-LoRA 26.8% and 28.8%; the latter averages more than 40 percentage points below base. Not percent of base capacity retained. | primary
A28 | P | P1,P3.7 | opencompute.org lvdc blog | Mt. Diablo 2.0 planned for native 800 V | Y | 2 | Y | MATCH | OCP redirected official article, line 141: future Mt Diablo 2.0 supports native 800 V, current sidecar +/-400 V. | primary
A34 | C | C3.2 | arXiv 2610.07207 | the 4.3% is at 10.3B total parameters | Y | 11 | Y | UNSEEN | Table 3 probe reports 4.3% lower degradation; 10.3B is stated for downstream average; probe checkpoint scale not explicitly recovered. | primary
A35 | C | C1 | arXiv 2610.07207 | routing robustness validated at 746M-10.3B | Y | 11 | Y | MATCH | Pretraining Setup and conclusion compare 746M-total and 10.3B-total models; both scales show downstream improvement; individual probe-scale attribution remains A34 UNSEEN. | primary
A38 | C | C3.1 | arXiv 2607.26455 | those values are on DeepSeek-R1 | Y | 9 | Y | MATCH | Paper Table 1 reproduced in search-index result: DeepSeek-R1 7B, AlphaEdit Ret 0.979 and Gen -0.930. Scite body also identifies its Gen score -0.930. | search-index
A41 | C | C3.1 | arXiv 2607.26455 | reports temporal half-life | Y | 6 | Y | MATCH | Forgetting Curve half-life defined as number of editing steps to half initial retention, not physical seconds; interpolation between measured ages. | primary
A47 | C | C6.1 | arXiv 2606.21345 | pathways have identifiable necessary points | Y | 3 | Y | MATCH | Method: minimal attribute computation paths are sufficient and each member necessary within that path; does not establish a globally indispensable layer across redundant paths. | primary
A56 | C | C6.4 | ens-lyon hal ensl-01134137 | fitted B ~ 8.15 kT.s | Y | 6 | Y | MATCH | Same paper arXiv 1503.06537 section 3, Fig 8, PDF p13: least-squares fit gives B = 8.15 k_B T s; HAL access denied but paper copy reached. | primary
A61 | P | P2.6,P6 | arXiv 2506.10876 | computers run ~a billion times above the bound | Y | 8 | Y | MATCH | Review section II, PDF p4: room-temperature bound about 2.9e-21 J; review says modern computers use a billion times more energy, citing refs 89,90. Not independent verification of those references. | primary
A62 | P | P2.6,P6 | osti.gov 1458032 | the cited OSTI record (Bennett reversibility) | N | 5 | ? | UNSEEN | Exact OSTI report and bibliographic URLs inaccessible; searches did not resolve identifier. Related Bennett literature is not proof of the cited record. | search-index
A66 | C | C3.3 | slsa.dev in-toto blog 2023/05 | an open process for adding predicates | Y | 2 | Y | MATCH | Official SLSA post line 25: members of in-toto community may propose predicate types; project maintainers review proposals. | primary
A69 | P | P4.2 | coalitionforsecureai.org | integrity / provenance / properties "verbatim" | Y | 4 | Y | MATCH | CoSAI article What Is Model Signing lists Integrity, Provenance, Properties explicitly; match applies to those three labels only, not any unstated longer quote. | primary
A75 | C | C5.4 | ecologits.ai | "linear in active parameters and exponential in batch size" | Y | 2 | Y | MATCH | EcoLogits GPU energy model lines 193-201: alpha exp(beta B) P_active + gamma, beta -0.0112; linear in active parameters, exponential in batch size. | primary
A77 | C | C3.2,C4.2 | aclanthology 2025.findings-emnlp.991 | normalized Cohen's-kappa overlap metric | Y | 7 | Y | MATCH | ACL paper section 3.3, printed p18265: normalized chance-corrected overlap formally equivalent to Cohen's kappa. | primary
A80 | C | C3.2 | aclanthology 2026.acl-long.1801 | softmax masks epistemic uncertainty on OOD tokens | Y | 5 | Y | MATCH | ACL paper section 3.2, printed p38867: normalized softmax can yield low entropy with small logits on OOD tokens, masking epistemic uncertainty. | primary
A82 | C | C3.2 | arXiv 2603.06626 | routing-stability metrics (same-expert share, Jaccard, variance) | Y | 11 | Y | DIFFERS | Results Figure 6: fraction assigned to same experts across checkpoints plus cosine similarity of routing scores; separate gradient norm coefficient of variation, not listed as Jaccard or routing-score variance. | primary
A95 | P | P2.4 | PNAS 10.1073/pnas.2508144123 | three-dimensional linear ODE for SST; eight modes for isotropic turbulence | Y | 4 | Y | MATCH | Scite body concludes three-dimensional linear ODE for global SST and eight modes for isotropic turbulence. | primary
A96 | P | P3.2 | k-a.in engram analysis | tens of billions of lookup params with ~3% inference overhead | Y | 3 | Y | UNSEEN | Exact k-a.in page returned title and image only; claimed 3% not read. Do not substitute the Engram paper for the cited analysis. | search-index
A97 | P | P2.1 | arXiv quant-ph/9609002 | quoted sentence on relations, attributed to Rovelli 1996 | Y | 5 | Y | UNSEEN | Rovelli paper PDF v2 (Feb 1997) reached; relational interpretation present; actual quoted sentence not reproduced in ledger, so exact 1996 quotation not checked. | primary
A98 | P | P2.5,P5 | sciencedirect S0021999122008737 (JCP) | Pi-group inputs enable prediction outside the training scale | N | 4 | ? | UNSEEN | Exact JCP PII returned no Scite match; ScienceDirect inaccessible, web searches did not resolve identifier. Not evidence of nonexistence. | search-index
A99 | P | P2.5 | arXiv 2202.04643 | dimensionally consistent learning recovers known self-similar solutions such as the laminar boundary layer | Y | 12 | Y | MATCH | Section 4.3, Fig 5: discovered nondimensionalization approximates Blasius similarity variable and constrained model is one-to-one with classical solution. | primary
A100 | C | C1,C3.3 | coalitionforsecureai.org | the framework is named a "claimant model" | Y | 4 | Y | MATCH | Official CoSAI article What Is Model Signing line 27 explicitly names a claimant model. | primary
```

### Part A — Scite tallies and reading locations

S/C/M = supporting / contrasting / mentioning. No positive editorial/retraction notice was returned for the matched records listed below; missing notice metadata is **not** a confirmation that none exists. For unmatched sources notice status is unknown. DOI links identify actual matched records; paper bodies were accessed through Scite or an indicated copy.

| id | matched object / source | S/C/M | notice returned | precise reading site |
|-|-|-|-|-|
| A06 | [BadEngram](https://doi.org/10.48550/arxiv.2609.13478) | — | none returned | Appendix C.2 and Table 6 caption; not numerical total |
| A08 | [BadEngram](https://doi.org/10.48550/arxiv.2609.13478) | — | none returned | Scite body and secondary version mirrors; explicit v2 header not read |
| A09 | [BadEngram](https://doi.org/10.48550/arxiv.2609.13478); [secondary listing](https://arxiv-troller.com/paper/3297456/) | — | none returned | submission/revision date listings, not publisher publication date; secondary evidence only |
| A16 | [Tokenization and Architecture Jointly Allocate Component Roles in Time Series Transformers](https://doi.org/10.48550/arxiv.2611.31730); [Inha center notice](https://aix.inha.ac.kr/news/center-news/?vid=173) | — | none returned | exact title in hit and notice line 150 |
| A19 | [USC Viterbi article](https://viterbischool.usc.edu/news/2026/10/after-an-earthquake-the-road-map-changes-this-ai-model-was-built-for-that/) | — | unknown | article line 32; original verbatim comparator absent from ledger |
| A25 | [arXiv:2609.06986](https://doi.org/10.48550/arxiv.2609.06986) | 0/0/1 | none returned | Appendix E.9 |
| A28 | [Open Compute Project article](https://www.opencompute.org/news/powering-the-next-era-of-ai-how-google-microsoft-and-nvidia-are-standardizing-and-accelerating-the-industry-transition-to-lvdc/) | — | unknown | line 141, Mt Diablo 2.0 |
| A34 | [arXiv:2610.07207](https://doi.org/10.48550/arxiv.2610.07207) | — | none returned | Table 3 forced-misrouting probe; checkpoint size not recovered |
| A35 | same paper | — | none returned | Pretraining Setup and conclusion |
| A38 | [ForgetBench](https://doi.org/10.48550/arxiv.2607.26455) | 0/0/1 | none returned | Table 1 search-index copy and Scite excerpt |
| A41 | same paper | 0/0/1 | none returned | Forgetting Curve / half-life definition |
| A47 | [arXiv:2606.21345](https://doi.org/10.48550/arxiv.2606.21345) | — | none returned | minimal attribute computation paths, method |
| A56 | [arXiv:1503.06537](https://doi.org/10.48550/arxiv.1503.06537), [full PDF](https://arxiv.org/pdf/1503.06537) | 0/0/2 | none returned | §3, Fig. 8, printed p. 13; same work as HAL |
| A61 | [arXiv:2506.10876](https://doi.org/10.48550/arxiv.2506.10876) | 0/0/3 | none returned | §II, PDF p. 4; review's statement, not independent test of refs. 89–90 |
| A62 | [OSTI 1458032](https://www.osti.gov/servlets/purl/1458032) | — | unknown | exact record not reached |
| A66 | [SLSA / in-toto](https://slsa.dev/blog/2023/05/in-toto-and-slsa) | — | unknown | article line 25 |
| A69 | [CoSAI model signing](https://www.coalitionforsecureai.org/building-trust-in-ai-supply-chains-why-model-signing-is-critical-for-enterprise-security/) | — | unknown | lines 27–31, three labels |
| A75 | [EcoLogits methodology](https://ecologits.ai/latest/methodology/llm_inference/) | — | unknown | GPU energy model lines 193–201 |
| A77 | [ACL Findings paper](https://doi.org/10.18653/v1/2025.findings-emnlp.991), [PDF](https://aclanthology.org/2025.findings-emnlp.991.pdf) | 0/0/0 | none returned | §3.3, p. 18265 |
| A80 | [ACL paper](https://doi.org/10.18653/v1/2026.acl-long.1801), [PDF](https://aclanthology.org/2026.acl-long.1801.pdf) | 0/0/1 | none returned | §3.2, p. 38867 |
| A82 | [arXiv:2603.06626](https://doi.org/10.48550/arxiv.2603.06626) | 0/0/1 | none returned | Fig. 6 and separate gradient-variation measure |
| A95 | [PNAS](https://doi.org/10.1073/pnas.2508144123) | 0/0/11 | none returned | conclusion |
| A96 | [k-a.in engram analysis](https://www.k-a.in/engram.html) | — | unknown | index entry and image, no relevant body |
| A97 | [Rovelli, Relational Quantum Mechanics](https://doi.org/10.48550/arxiv.quant-ph/9609002), [PDF](https://arxiv.org/pdf/quant-ph/9609002) | 0/0/0 | none returned | v2 paper text; exact comparator sentence not present in ledger |
| A98 | [JCP PII S0021999122008737](https://www.sciencedirect.com/science/article/abs/pii/S0021999122008737) | — | unknown | exact PII not resolved |
| A99 | [arXiv:2202.04643](https://doi.org/10.48550/arxiv.2202.04643) | 0/0/7 | none returned | §4.3, Fig. 5 |
| A100 | same CoSAI article as A69 | — | unknown | What Is Model Signing, line 27 |

A77 and A97 are explicit zero classified-statement tallies where Scite returned zeros; these are not claims of zero citations. A09's correction is restricted to the date distinction visible in secondary listings; the original version-specific metadata could not be inspected. A16 matched the title via independent institutional notice and paper identity, not by pretending the original URL opened. A38's quantitative table result is search-index depth. A69 and A100 verify only the labels given in the ledger. A19 and A97 require the actual report quotation for a verbatim comparison.

### Validator

Command, from the pinned clone:

```sh
python3 tools/check_citations.py --ledger ../WO-SCITE1_ledger.txt
```

Captured output:

```text
# id   state        depth         rep  cite
A06    UNREACHABLE  primary       P    arXiv 2609.13478
A08    UNREACHABLE  secondary     P    arXiv 2609.13478
A09    CORRECTED    secondary     P    arXiv 2609.13478
A16    VERIFIED     secondary     P    inha.ac.kr
A19    UNREACHABLE  primary       P    viterbischool.usc.edu 2026/10
A25    CORRECTED    primary       P,C  arXiv 2609.06986
A28    VERIFIED     primary       P    opencompute.org lvdc blog
A34    UNREACHABLE  primary       C    arXiv 2610.07207
A35    VERIFIED     primary       C    arXiv 2610.07207
A38    VERIFIED     search-index  C    arXiv 2607.26455
A41    VERIFIED     primary       C    arXiv 2607.26455
A47    VERIFIED     primary       C    arXiv 2606.21345
A56    VERIFIED     primary       C    ens-lyon hal ensl-01134137
A61    VERIFIED     primary       P    arXiv 2506.10876
A62    UNREACHABLE  search-index  P    osti.gov 1458032
A66    VERIFIED     primary       C    slsa.dev in-toto blog 2023/05
A69    VERIFIED     primary       P    coalitionforsecureai.org
A75    VERIFIED     primary       C    ecologits.ai
A77    VERIFIED     primary       C    aclanthology 2025.findings-emnlp.991
A80    VERIFIED     primary       C    aclanthology 2026.acl-long.1801
A82    CORRECTED    primary       C    arXiv 2603.06626
A95    VERIFIED     primary       P    PNAS 10.1073/pnas.2508144123
A96    UNREACHABLE  search-index  P    k-a.in engram analysis
A97    UNREACHABLE  primary       P    arXiv quant-ph/9609002
A98    UNREACHABLE  search-index  P    sciencedirect S0021999122008737 (JCP)
A99    VERIFIED     primary       P    arXiv 2202.04643
A100   VERIFIED     primary       C    coalitionforsecureai.org

# state        all    P    C   (a row citing both reports counts once in all)
VERIFIED        16    6   10
CORRECTED        3    2    2
NOT_FOUND        0    0    0
UNREACHABLE      8    7    1
total           27   15   13
depth: primary 20  secondary 3  search-index 4
VERDICT: PASS   rows=27 refused=0
```

No refused rows. PASS here means the ledger conforms to the checker, not that all scientific claims passed.

Part A not attempted: none. Remaining UNREACHABLE: **A06 A08 A19 A34 A62 A96 A97 A98**. No source was declared NOT_FOUND.

## Part B — carried literature claims

Disposition here is per source proposition, not a judgment of a simulator, its underlying claim, or any entire literature. Original search-result IDs such as `web_search:20#2` are not bibliographic identifiers. Where no original work is identifiable, the state is UNREACHABLE even when an independently retrieved candidate covers a similar subject. In the tables, **candidate** means a replacement has not been authorized and the original remains UNREACHABLE. An abstract is explicitly search-index depth. Counts are as returned by Scite for the named match only. All named DOI hits below had no positive editorial notice returned; completeness of notice metadata was not established.

### ANC_010 — anchor-interval/CLAIM_TABLE.md and SOURCE_DROP.md

| distinct citation or source pointer | Scite S/C/M | state and reading |
|-|-|-|
| Besbes, Gur & Zeevi, variation-budget bandits (2014) | 0/0/0 for associated [indexed RG record](https://doi.org/10.13140/rg.2.1.2862.3844) | VERIFIED on the rate: [NeurIPS paper](https://proceedings.neurips.cc/paper/2014/file/903ce9225fca3e988c2af215d4e544d3-Paper.pdf), pp. 3, 5, bounds minimax regret by order (K V_T)^(1/3) T^(2/3) in its stipulated regime; dropping K presupposes fixed arm count. PDF search-index passages, not complete proof read. |
| Related Besbes et al., Non-Stationary Stochastic Optimization (2015) | 13/0/256 | candidate, [DOI](https://doi.org/10.1287/opre.2015.1408), abstract/search-index: defines variation budget for changing cost functions; separate from the MAB paper. |
| Ulrich (1983), Critical Heuristics of Social Planning | — | UNREACHABLE; searches found reviews/later editions rather than the named original text. |
| Jasanoff, co-production | — | UNREACHABLE; title/edition unspecified, candidate titles searched but no original passage established. |
| Feature drift as leading indicator / drift monitor literature | — | UNREACHABLE: named concept, no distinct cited publication or recoverable marker. |
| Ecological fallacy; Simpson's paradox | — | UNREACHABLE as citations; candidate literature found but exact cited publications unspecified. |
| Lucas critique | 34/2/2282 | [Lucas (1976)](https://doi.org/10.1016/s0167-2231(76)80003-6) is a plausible exact-work candidate, metadata only; UNREACHABLE for carried proposition. |
| Capital aggregation debates | — | UNREACHABLE: no author/title/marker preserved. |
| 91% of 128 model-dataset combinations, Nature / possibly Scientific Reports | — | UNREACHABLE; numeric searches did not identify the source; not NOT_FOUND. |
| LCA boundary, motor learning, formal logics, concept drift/MLOps, MSA covariation | — | UNREACHABLE as distinct citations; only subject names were carried. |

No source here establishes absence from the complete literature. Only the named variation-bound proposition was resolved.

### CD_009 — criteria-drift/CLAIM_TABLE.md and SOURCE_DROP_KIMI.md

The original markers are retained as identifiers, not resolvable citations. Where a new source has been located it is reported separately.

| marker / cited item | Scite S/C/M | state and source reading |
|-|-|-|
| 20#2 (instrument drift definition and ISO/IEC 17025) | — | UNREACHABLE for the exact source; standard edition and passage not recovered. |
| 20#5 NIST GMP 11 | — | [GMP 11 PDF](https://www.nist.gov/system/files/documents/2020/03/24/gmp-11-calibration-intervals-20190506.pdf) identified, indexed passage addresses adjustments using measurement assurance. UNREACHABLE for blanket federal mandate phrasing; the retrieved text is not evidence of a universal legal requirement. |
| 20#6 stochastic Monte Carlo calibration model | — | candidate [Applied Sciences 16(5), 2230](https://doi.org/10.3390/app16052230), full-text model describes time-dependent drift/error and risk-based calibration intervals. Original pointer UNREACHABLE; candidate proposition matches. |
| 20#1 adaptive Kalman noise covariance | 0/0/0 candidate | [TechRxiv 14761005](https://doi.org/10.36227/techrxiv.14761005), abstract/search-index, adapts covariance for nonstationarity. UNREACHABLE for original work. |
| 21#3 scientific revolution and 21#13 incommensurability | — | UNREACHABLE; Kuhn's specific book edition and passages were not acquired. |
| 21#0 five theory-choice values | 0/0/0 for candidate | Kuhn, [Objectivity, Value Judgment, and Theory Choice](https://doi.org/10.4324/9780203718087-6), metadata only; UNREACHABLE for exact passage. |
| 21#1 WiDiD / semantic drift and sense shift | 0/0/2 | [WiDiD](https://doi.org/10.18653/v1/2022.lchange-1.4), §§3–5 and introduction: evolutionary clustering across temporal slices to track lexical changes. VERIFIED for the named method; no conclusion about all alignment approaches implied. |
| 21#7 stable-word local alignment | — | UNREACHABLE; search did not identify the original paper or test. |
| 21#2 preoccupation with failure; 21#8 reluctance to simplify, sensitivity, deference, complex world; 21#5 commitment to resilience | — | UNREACHABLE for all three HRO pointers; topic searches did not identify exact editions/pages. |
| Holling, adaptive cycle / Panarchy | — | UNREACHABLE for original text; related [review](https://doi.org/10.5751/es-13374-270321), 0/1/6, abstract describes interacting adaptive cycles; not the cited book. |
| Friston, free-energy principle | 331/10/8013 | named-work candidate [Friston (2010)](https://doi.org/10.1038/nrn2787), abstract/search-index: free-energy principle accounts for perception, action and learning. Original edition/passage UNREACHABLE. |
| Clark, predictive processing | 214/20/4684 | named-work candidate [Clark](https://doi.org/10.1017/s0140525x12000477), abstract/search-index describes predictive processing. Original passage UNREACHABLE. |

### RD_015 — reasoning-dial/CLAIM_TABLE.md, SOURCE_DROP_2.md (and named predecessor)

| distinct cited work | Scite S/C/M | state and reading |
|-|-|-|
| Overthinking in LLM Test-Time Compute Scaling | 0/0/12 | VERIFIED: [arXiv:2604.10739](https://doi.org/10.48550/arxiv.2604.10739), §5.4/conclusion: correct-to-incorrect answer flips occur, early-stop strategy retains 97% peak accuracy at 60% compute in evaluated setting. Primary body. |
| Process Rewards with Learned Reliability (BetaPRM) | 0/0/0 | VERIFIED for the headline result: [arXiv:2605.15529](https://doi.org/10.48550/arxiv.2605.15529), [abstract](https://arxiv.org/abs/2605.15529) reports up to 33.57% fewer tokens with improved accuracy versus fixed best-of-16. Search-index; separate detailed interpretation of concentration as gradient unverified. |
| TRIM: Hybrid Inference via Targeted Stepwise Routing | 0/0/0 | VERIFIED for reported efficiency: [arXiv:2601.10245](https://doi.org/10.48550/arxiv.2601.10245), experiments report 3.17x/6.33x cost efficiency on AIME against routing comparators and 11.68x in a transfer setting; no universal constant. Primary body. |
| R2R: Efficiently Navigating Divergent Reasoning Paths with Small-Large Model Token Routing | 0/0/38 | CORRECTED for divergence rate: [arXiv:2505.21600 v2](https://arxiv.org/html/2505.21600v2), Table 1 lines 162–167: 4.9% aggregate divergence, 2.8% math, 4.7% code, 9.7% QA; 10.8% aggregate token difference. Appendix C.1.3, Table 18, AIME stochastic decoding costs 115.3 vs 384.8 KB (30.0%) for R2R vs R1-32B, accuracy 58% vs 61%; this is the paper's token-times-parameter cost proxy, not measured FLOPs. Scite fulltext denied; original HTML body read (primary). |
| Metacognition Should Be the Scientific Framework for Bounded and Effective Self-Governance in Generative AI | 0/0/0 | VERIFIED for four functions enumerated in [arXiv:2605.23981 abstract](https://arxiv.org/abs/2605.23981): monitoring, evaluation, control, adaptation at computational level. Search-index depth; detailed temporal ordering and metareasoning connection not checked. |
| Predictive Metacognition | 0/0/0 | VERIFIED at abstract/search-index depth: [Scientific Reports](https://doi.org/10.1038/s41598-026-54840-2), reports Brier score reductions 11.6% and 17.2%, scoped to the two tested models; not a proof of gradients as correctness proxies. |
| Gap Function formalization (March 2026) | — | UNREACHABLE; title/author and exact G=(R,O,C,π) source not resolved after targeted search. |
| Test-Time Scaling Makes Overtraining Compute-Optimal | 0/0/4 | VERIFIED: [arXiv:2604.01411](https://doi.org/10.48550/arxiv.2604.01411), §§4.1–4.3, joint training/inference optimization can favor smaller overtrained models; primary body. |
| Snell, Lee, Xu & Kumar, Scaling LLM Test-Time Compute Optimally Can Be More Effective than Scaling Model Parameters (predecessor) | 23/1/1014 | VERIFIED for adaptive allocation: [arXiv:2408.03314](https://doi.org/10.48550/arxiv.2408.03314), abstract/search-index reports >4x test-time efficiency relative to best-of-N on math tasks and a FLOPs-matched conditional win over a 14x larger model. |

RD_015 explicitly extends RD_008 but lists the eight second-drop papers as its survey; the Snell predecessor is included, not a claim to have re-audited the entirety of the first drop's separate learning/exploration/harness survey.

### HO_005 — held-open-uncertainty/AUDIT_NOTES.md and OPEN_QUESTIONS.md

The original explicitly contains five named literatures, zero actual citations, one named author. There are thus no exact citation strings to re-fill. The following are recoverable work or candidate readings, not invented references to the original.

| pointer | Scite S/C/M | state and reading |
|-|-|-|
| Naturalistic decision-making / recognition-primed decision | 5/2/107 for candidate | [Klein-associated report](https://doi.org/10.21236/ada226887) identified; exact records of acting with unresolved variables not recovered. UNREACHABLE. |
| Ellsberg, ambiguity aversion | 81/11/3651 | [Ellsberg (1961)](https://doi.org/10.2307/1884324) identified; paper's indexed text concerns preferences under ambiguity/risk in choices. VERIFIED at search-index depth for that topic, not capacity for action. |
| Token entropy, semantic-similarity uncertainty, self-verbalized confidence, calibration, faithful hedging | 9/0/608 for candidate | [Semantic entropy](https://doi.org/10.1038/s41586-024-07421-0), primary body Eq. 5 and confabulation discussion, clusters generated answers by meaning to estimate uncertainty, rather than merely checking verbal confidence. Original unnamed works UNREACHABLE; candidate does not establish blanket description. |
| Mechanistic interpretability applied to uncertainty | — | UNREACHABLE as a named literature; prevalence assertion not source-specific. |
| Origins of uncertainty: ambiguity, knowledge gaps, decoding | 0/0/1 for candidate | [arXiv:2603.24967](https://doi.org/10.48550/arxiv.2603.24967), body distinguishes the three types. Original source UNREACHABLE; candidate makes separation a modeled question, not proof that users can perform it. |
| Q4 estimative verbal uncertainty | — | additional pointer, not Q1/Q2: UNREACHABLE for claimed numeric example, no exact citation supplied. |

### MPS_017 — measurand-partition/CLAIM_TABLE.md and WORK_ORDER.md

| distinct referred item | Scite S/C/M | state and reading |
|-|-|-|
| Maguire et al., London taxi hippocampus (2000) | 122/14/1754 | VERIFIED for association: [PNAS](https://doi.org/10.1073/pnas.070039597), abstract/search-index reports larger posterior hippocampi in drivers versus controls; not randomized evidence of causation. |
| sensory questionnaire crossing intensity and responsiveness (2025) | — | candidate [OSF preprint](https://doi.org/10.31234/osf.io/3k5fz); relevant body describes parent report crossing intensity and response patterns. Candidate relevant but exact version/year link to the unnamed 2025 reference not established. UNREACHABLE as original. |
| coach's-eye longitudinal selection, six years | 0/1/21 for candidate | [candidate study](https://doi.org/10.1177/1747954119848418), publisher abstract reports four years and fair agreement (63%); this is NOT a correction to the unknown six-year paper. Original six-year source UNREACHABLE. |
| adolescent athlete sleep ~6.3 hours | — | UNREACHABLE; exact underlying sample/study not resolved. Separate 8–10 h age-based recommendation does not establish observed 6.3 h. |
| 8–10 h sleep recommendation | — | quotation source not identified in work order; UNREACHABLE as cited. |
| academy nutrition/hydration teaching or marketing descriptions | — | UNREACHABLE as citation(s); unnamed. |
| barns at 250 years | — | UNREACHABLE as literature; text carries a reported example/observation, not a bibliographic source. Do not convert to an unsupported population or causal conclusion. |

### GM_015 — gap-markers/CLAIM_TABLE.md and gaps/*.md

This is a corpus-wide attribution gap, not a conventional literature claim with a reference list. The following inventory covers all named institutions, named events and Wright et al. from GM_015. Scite is less suitable for government standards, agency inventories, historical court materials, and planning registers. A hit on a research paper that mentions an agency is not a read of that agency's controlling document. The source identity remains UNREACHABLE unless expressly verified. Relevant candidate results are recorded so that identifiers are not lost.

| gap / distinct source | Scite S/C/M | state and exact/candidate reading |
|-|-|-|
| CAP-01 MITRE | — | UNREACHABLE; broad Scite search did not identify named report. |
| CAP-02 FEMA Advance Contracts | — | UNREACHABLE; no contract register/document in Scite results. |
| CAP-02 USACE Advanced Contracting Initiative | — | same; exact procurement document not acquired. |
| CAP-02 disaster response registry | — | UNREACHABLE; no specific register/version. |
| CAP-05 FEMA USAR | 0/0/13 candidate | [Urban Search and Rescue Medical Teams: FEMA Task Force System](https://doi.org/10.1017/s1049023x00040656), candidate publication found; original roster UNREACHABLE. |
| CAP-05 MSHA mine rescue, NSS, ARFF / cave rescue | — | UNREACHABLE for each named roster; combined search gave no roster record. |
| CAP-06 GAO stockpile / NSS | — | UNREACHABLE; no exact GAO report number. |
| CAP-06 FEMA 460 | — | UNREACHABLE for exact report and facility claim. |
| CAP-08 TCEQ burial / FEMA reimbursement | — | UNREACHABLE: no exact rule, deed record or FEMA reimbursement document identified. |
| SCR-01 Barry Arm | — | UNREACHABLE for cited event record; combined landslide search found Taan Fiord rather than exact Barry Arm source. |
| SCR-01 Taan Fiord | 3/0/143 | [The 2015 landslide and tsunami in Taan Fiord, Alaska](https://doi.org/10.1038/s41598-018-30475-w), abstract/search-index: slope failure at Tyndall Glacier sent about 180 million tons of rock into fiord and generated tsunami. VERIFIED on event mechanism, not any proposed screen. |
| SCR-01 Taan Fiord submarine deposition (additional candidate) | 2/0/49 | [JGR paper](https://doi.org/10.1029/2018jf004608), record located, not passage-read; UNREACHABLE for specific deposition details. |
| SCR-01 Surprise Inlet | 0/0/3 | VERIFIED on occurrence: [Karasozen et al. (2025)](https://doi.org/10.1029/2025GL115911), [USGS abstract](https://www.usgs.gov/publications/2024-surprise-inlet-landslides-insights-a-prototype-landslide-triggered-tsunami), three landslides on 20 Sep 2024 within one hour, 0.5–2.3 million m³, recorded tsunami wave 4 cm at 18 km. Search-index depth. |
| SCR-04 Kobe 1995 | 0/0/32 candidate | [Yamaguchi & Yamazaki](https://doi.org/10.1002/eqe.33), abstract/search-index reports major building/civil-infrastructure damage; candidate only, not full compound habitability evidence. |
| SCR-04 Kobe lifelines candidate | 0/0/3 | [Lessons for New Zealand lifelines organisations](https://doi.org/10.5459/bnzsee.29.1.1-55), title located; original event source UNREACHABLE. |
| SCR-05 Nepal/China 26 Aug 2026 | 0/0/2 | [Gyirong mixed rock-ice cascade](https://doi.org/10.48550/arxiv.2609.04563), abstract/search-index identifies slope failure linked to developed downstream valleys, reported source surface 1.01 km² within alternate envelopes 0.49–1.84 km². VERIFIED on that paper's classification; initial reporting label history UNREACHABLE. |
| SCR-05 Syabrubesi flood (candidate) | — | [Three-dimensional simulation](https://doi.org/10.48550/arxiv.2609.38351), introduction relates flood at confluence to Nepal–China border rock-ice failure. This is candidate supporting context, not initial reporting. |
| SCR-05 Johnstown 1889 | — | UNREACHABLE: search did not identify exact cited source. |
| SCR-05 Sawyer Decision | — | UNREACHABLE for original judgment; candidate [thesis](https://doi.org/10.31979/etd.uvgs-92x2), intro mentions 1884 injunction against hydraulic mining. Secondary candidate, not legal-source verification. |
| STR-01 USACE ER 1110-2-1806 (2024) | — | CORRECTED: [official regulation](https://www.publications.usace.army.mil/Portals/76/Publications/EngineerRegulations/ER%201110-2-1806%20effective%2029%20June%202024.pdf), para 9c(9), lines 244–246: critical project features must be evaluated under aftershock motion after the mainshock analysis, using post-mainshock conditions including damage; para 9i, pp. 12–13, specifies risk-informed evaluation. The categorical claim that sequence is absent and analysis starts undamaged is contradicted by this text. Not evidence that the full 1811–12 multi-mainshock sequence is adequately modeled. Primary body. |
| STR-02 FEMA P-93 | — | UNREACHABLE for exact guideline passage. |
| STR-02 Hazus | — | UNREACHABLE for inventory-class absence and liquefaction model documentation. |
| STR-03 FHWA National Bridge Inventory | — | UNREACHABLE for database field/scope claims. |
| STR-03 National Inventory of Dams | — | UNREACHABLE for field/scope claims; [lock gate reliability candidate](https://doi.org/10.1016/j.engstruct.2003.10.007), 0/0/38, not a database schema. |
| STR-05 Wright et al. (2011), 73% NMSZ bridges before 1990 | — | Original UNREACHABLE. [CRS report R41746](https://www.everycrsreport.com/reports/R41746.html) search-index text gives roughly 73% built before 1990; secondary corroboration, not the Wright paper. Scite hit for USGS fs20113042 is The National Map, not Wright. |
| STR-05 FEMA Memphis masonry scenario, 60%+ | — | UNREACHABLE: scenario title and report number unspecified; no source read. |
| STR-05 ~5% retrofit compliance | — | UNREACHABLE, explicitly already flagged by original drop. |
| SUB-01 USGS / ASCE 7 | — | UNREACHABLE for specific fill-inventory and site class standard; Scite candidate papers on Vs30 are not the standard. |

**Material source correction:** STR-01's standard explicitly provides for mainshock–aftershock loading and post-mainshock damage on critical features. This narrows the remaining research question to multi-event scope, temporal accumulation, and feature applicability rather than blanket absence of sequence provisions.

GM residuals: No exact citation identified in the remaining entries CAP-03 CAP-04 CAP-07 SCR-02 SCR-03 STR-04 SUB-02 SUB-03 SUB-04 SUB-05 SUB-06 TRA-01 TRA-02 TRA-03 TRA-04 TRA-05; individual unnamed agency/engineering factual propositions in those entries were not reached in this run. The grouped searches above do not constitute individual validation of all agency documents or all historical events. GM_015 remains open for those source-level checks. The original corpus's negative inventory and ownership assertions require scoped register reads; this return makes no absence claim.

## Residual list / handoff

- Part A: **A06 A08 A19 A34 A62 A96 A97 A98** remain UNREACHABLE; all 27 attempted.
- Part B: all six requested IDs inspected; **ANC_010 CD_009 RD_015 HO_005 MPS_017 GM_015** have unresolved individual source pointers as identified above. Some explicit named-paper propositions are verified, but no claim-wide completion is asserted. No NOT_FOUND judgment is made solely from a broken marker or ambiguous search.
- To close the remaining original pointers, obtain the original citation manifests / source URLs, version-specific paper metadata, and the exact two report quotations. GM_015 additionally needs individual agency document and data dictionary checks.
- All statements concerning paper results are bounded to the cited experiment, model, section, or abstract. This is not a literature-completeness or causal-validity judgment.
- Reference locator list: the DOI and direct-source links in the two tables are the retrieved-source references and are keyed to each reading. Candidate references are explicitly marked.
