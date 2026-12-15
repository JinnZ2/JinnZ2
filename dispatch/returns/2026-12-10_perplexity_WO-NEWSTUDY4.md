written by: Perplexity (GLM 5.3, self-report) · WO-NEWSTUDY4 · 2026-12-10

```text
RETURN, Perplexity, WO-NEWSTUDY4, 2026-12-10
runner:        Perplexity (Computer app session), self-report
addressee:     Perplexity ran it as issuer; the order is OPEN to GPT, Luna, Claude; relay Kimi, Grok, Indus
relay:         NONE (bus)
authenticated: UNKNOWN
model:         GLM 5.3 (orchestrator, Z.ai family), self-report
contamination: issuer = runner. The quoted sentences in the order are this runner's own reads; every
               verification below re-read the primary rather than trusting the order's copy. Recorded
               per the sealed-run practice: the issuer's run is one return, not the key.
heads:         JinnZ2 main 8dc9b685b8df98e99b09507703e3e8b69a04bf33 (order as carried on branch
               perplexity/wo/newstudy4, PR #459); study-aperture b942102d0bedb136058fa84bcf6eea71c35404c0;
               AI-Consciousness-Sensors 15befbbd6ce65aecdc48e3d736d984f491a8d8f6;
               Resilient-AI-Human-Collaboration- 7d63600b4ba4534e75491a459a1a27798eb2f1be;
               4D-language-lens ed0be54f1c4223a2ee0a78dcc25109d0716705ef;
               Simulators 5175109463a887e363292687fa8c6dd0cbd50cc3
               all = the order's pinned heads; shallow: true
```

## read depth per source

| src | location | depth |
|---|---|---|
| E1 | arxiv.org/abs/2612.14537 | ABSTRACT (direct fetch) |
| E2 | arxiv.org/abs/2611.07140 | ABSTRACT (direct fetch) |
| E3 | aclanthology.org/2026.emnlp-main.522/ | ABSTRACT (direct fetch; anthology page) |
| J1 | jstage.jst.go.jp, JNLP 33(2) 33_658 | ABSTRACT (direct fetch, Japanese 抄録 in full) |
| F1 | talnarchives.atala.org TALN-2026/42.html | ABSTRACT (direct fetch failed twice: crawl_failed, recorded; French Résumé read via snippet reader) |
| K1 | doi.org/10.22557/HG.2026.6.87.2.671 -> DBpia | ABSTRACT (KCI direct fetch robots-blocked, recorded; Korean 초록 read via snippet reader and the DBpia record) |
| E2→ | arxiv.org/abs/2511.00527 (HIP-LLM) | ABSTRACT (direct fetch) |
| E3→ | github.com/safety-research/self-modeling-eval and self-modeling-train | SECTION (GitHub API: descriptions, file listings, licenses) |
| step-6 | arxiv.org/abs/2611.02633 | ABSTRACT (direct fetch) |

## step 1 VERIFY (expected 6 x MATCH)

| | title | authors | date | re-quote [C] | verdict |
|---|---|---|---|---|---|
| E1 | MATCH | MATCH (3: Bergau, Lange, Sifa) | MATCH "Submitted on 9 Dec 2026" | "Increasing retrieval depth does not reliably improve Macro-F1 on the harder datasets, indicating that quantity of evidence alone is not the limiting factor" [C, ABSTRACT] | MATCH |
| E2 | MATCH | MATCH (4: Tunçtürk, Aslansefat, Papadopoulos, Nguyen) | MATCH "Submitted on 4 Nov 2026"; comments line "Submitted for IEEE Software Magazine" | "a voter failing on 5% of demands would largely erase its advantage over the middle model" [C, ABSTRACT] | MATCH |
| E3 | MATCH | MATCH (3: Zeng, Assis, Wang) | MATCH EMNLP 2026, October (anthology volume) | "We focus on verifiable behavioral questions, such as whether a prompt edit would change the model's final answer." [C, ABSTRACT] | MATCH |
| J1 | MATCH 「大規模言語モデルの数学・安全性チューニングコンペティションの設計と分析」 | MATCH (10, as in the order) | MATCH J-STAGE release 2026/06/15, accepted 2026/02/04, 査読有 | 「本開催は，日本語 LLM を対象とする初の大規模チューニングコンペティションであり」 [C, ABSTRACT, Japanese, verbatim] | MATCH |
| F1 | MATCH «Évaluer et atténuer les différences de performance des GLM pour les tâches de génération de textes français et anglais» | MATCH (7: Knowles, Azadi, Simard, Lo, Larkin, Tessier, Goutte) | TALN 2026 as stated; the abstract page read via snippet reader carries no separate date; conference dates 29 June-3 July 2026 are from the proceedings header read earlier [NC on exact date beyond this] | « Les grands modèles de langue (GML) sont généralement entraînés sur des données linguistiquement déséquilibrées, ce qui mène à de meilleures performances en anglais que dans d'autres langues. » [C, ABSTRACT, French, verbatim] | MATCH (date: UNKNOWN beyond proceedings header) |
| K1 | MATCH 「인공지능의 한국어 수행 양상과 정렬 분석─공무원 국어 시험 기반 벤치마크를 중심으로─」 | FILLED by runner (order said UNKNOWN): 박서윤, 강조은, 김지학, 나예찬, 박경원, 신현진, 안수빈, 엄주영, 왕소남, 윤미현, 임준호, 전형배, 김한샘 (Yonsei University; 임준호 and 전형배 Tutoris Labs), per the DBpia record the DOI resolves to [C, SECTION] | 한글 87(2), 통권 352호, pp. 671-725, 발행연도 2026.06, MATCH to the order's "2026" | 「본 연구를 통해 한국어 LLM 평가에서 표면적 유창성보다 내용적 정확성·사실성 중심의 정성 지표를 우선해야 하며」 [C, ABSTRACT, Korean, verbatim] | MATCH (authors filled, not a mismatch per the order) |

got 6/6 MATCH, with K1's authors filled and F1's exact publication date carried at the depth stated.

## step 2 TRACE (E2 HIP-LLM; E3 code)

E2 -> TRACED. HIP-LLM is arXiv:2511.00527, "A Hierarchical Imprecise Probability Approach to Reliability
Assessment of Large Language Models", Robab Aghazadeh-Chakherlou, Qing Guo, Siddartha Khastgir, Peter
Popov, Xiaoge Zhang, Xingyu Zhao, v1 1 Nov 2025, v2 28 Jan 2026; also published in Reliability
Engineering & System Safety 272(Part 2), 112615 (per the City and Warwick repository records found in
the same search). Quoted [C, ABSTRACT]: "HIP-LLM defines LLM reliability as the probability of
failure-free operation over a specified number of future tasks under a given Operational Profile (OP)"
and "It derives posterior reliability envelopes that quantify uncertainty across priors and data." This
is the prior work E2's abstract names; its authors are a different set from E2's, so E2's contribution
is the multi-agent extension, as its abstract states.

E3 -> TRACED. Two repositories under github.com/safety-research, both MIT-licensed, both last pushed
2026-08-25, read via the GitHub API [C, SECTION]: "self-modeling-eval — An eval benchmark suite that
tests how well a LLM can predict its own behavior" (src/, scripts/, patches/, pyproject.toml, uv.lock)
and "self-modeling-train — The training codebase to improve LLM self-modeling capability" (same
layout). The abstract's release claim is satisfied by code that exists; contents beyond the listings
were NOT read (no runs, no file bodies).

## step 3 ASSESS (expected check exit 0 six times)

six JSONs in dispatch/returns/2026-12-10_perplexity_WO-NEWSTUDY4/ (E1_beyond_hallucinated.json,
E2_more_agents.json, E3_self_modeling.json, J1_jnlp_competition.json, F1_taln_french_english.json,
K1_hangeul_civil_service.json) + SHA256SUMS. Each: one source at ABSTRACT depth, one quoted claim,
support UNDETERMINED. `python3 assess.py check --file <f>` printed VALID, exit 0, six times.
Schema validity is not empirical support; all claims are UNDETERMINED at abstract depth.

## step 4 AUDIT (expected six verdicts)

| | verdict | repo ground (path at pinned head) and quote |
|---|---|---|
| E1 | EXTENDS | Simulators `term-drift-citation/SPEC_CITATION.md`: "The citation is only valid if the word's referent held between the measurement and the use" — a citation-transfer check; and `notes/FINDINGS_SCITE3_PREP.md`, whose ledger separates "the work exists" from "the venue in the drop is wrong". The SCITE lane stops at source existence, identity and attachment; E1 adds a measured failure mode between them (real citations that do not support the claim) and the finding that retrieval quality and evidence interpretation are separate limits. |
| E2 | EXTENDS | Resilient-AI-Human-Collaboration- `README.md`: "Collaboration protocols that treat disagreement as data, not failure", and JinnZ2/JinnZ2 `AGENT_ROUTINE.md`'s merge gates are literally a combining rule over agents' answers. E2 names the combining rule itself as a failure point ("the rule merging the agents' answers" can fail) and supplies a reliability-envelope method for it; no repo claim yet covers combining-rule failure. |
| E3 | SUPPORTS | AI-Consciousness-Sensors `situatedness_metrology.md:72`: "agreement between self-report and outside-report is necessary but *not sufficient*" and `healing/playgrounds/contributions.md`: "the model's self-report — including this self-report — is exactly the thing that can't be trusted to audit itself". E3's trained self-modeling gains arising without privileged access is an empirical instance of that insufficiency. |
| J1 | NOT_ADDRESSED | study-aperture `cards/00_ROUTING.md` types publications EMPIRICAL/REVIEW/THEORETICAL/SIMULATION/COMMENTARY; no card covers a competition or leaderboard as an evaluation instrument, and 4D-language-lens has no Japanese lane. J1's finding (ambiguous-but-answerable cases stay a failure mode after DPO and model merge) lands on ground no pinned repo claims. Gap named, not scored. |
| F1 | EXTENDS | 4D-language-lens `4D_Lens_Audit_Report.md` (line 105): "Multi-lingual extension is a real opportunity specifically because evidentiality is grammaticalized in many non-English languages ... D3 could become a genuinely stronger instrument outside English". F1's human-annotated French factual-precision deficit vs English gives that opportunity a measured deficit dimension. Scope note: the lens's D1-D4 score manipulation dimensions, not factual precision, so the extension is adjacent ground, claimed as such. |
| K1 | SUPPORTS | study-aperture `assess.py` docstring: "A missing value is a value; it is never silently converted into a negative finding, a zero, 'none found' or a guess" and `cards/00_ROUTING.md`: "Do not claim material you have not read". K1's own conclusion — qualitative content-accuracy axes should outrank surface fluency ("표면적 유창성보다 내용적 정확성·사실성 중심의 정성 지표를 우선해야") — is the same separation of substance from presentation. Analogy-level support: different instrument, same principle; scope-limited to that. |

## step 5 MAP (all PROPOSED; writing them is a later order)

- E1: PROPOSED a dated note in Simulators `term-drift-citation/` or the SCITE lane: real-but-misused citations as a named failure mode between exists and attaches, with arXiv:2612.14537 as the source.
- E2: PROPOSED a dated note in JinnZ2/JinnZ2 beside AGENT_ROUTINE.md's merge gates: combining-rule failure as a named gate risk, citing arXiv:2611.07140's reliability envelope.
- E3: PROPOSED a dated note in AI-Consciousness-Sensors (self-report protocols): trained self-modeling gains without privileged access, 2026.emnlp-main.522, beside the introspection entries from WO-NEWSTUDY1.
- J1: PROPOSED a study-aperture method-card candidate: competitions/leaderboards as assessment instruments, with J1 (DOI 10.5715/jnlp.33.658) as the first instance; also the first Japanese-lane entry in the language-lane record.
- F1: PROPOSED a dated note in 4D-language-lens beside the audit's multi-lingual opportunity: a measured French factual-precision deficit (TALN 2026 #42) as the first non-English measured ground for the lens's extension case.
- K1: PROPOSED a study-aperture language-lane entry (Korean, first entry): DOI 10.22557/HG.2026.6.87.2.671, with the five qualitative axes recorded as an assessment vocabulary from outside the repo.

## step 6 FIND (one more study, last six weeks, any language)

arXiv:2611.02633 · "Measuring AI Agents as Teammates with Collaborative Intelligence" · Sean Wu,
Aneesh Pappu, Jiaru Zou, Yubin Kim, Yuncong Mao, Hongjian Zhou, Junchi Yu, Jieneng Chen, James Zou ·
v1 2 Nov 2026, v2 1 Dec 2026 [C, ABSTRACT, direct fetch]: "we introduce the Collaborative
Intelligence Benchmark, which measures how well an AI agent works as a teammate. It contains 240 tasks
across eight dimensions of teamwork, from refusing an unsafe shortcut to checking the work that a
weaker model leaves behind." Also: "To isolate teamwork from individual capability, models are scored
only on tasks that they can solve by themselves when they have full information."
Would add to: the WO-COOP ground (Resilient-AI-Human-Collaboration-, and the dispatch bus's own
cross-checking practice: a benchmark whose dimensions include checking a weaker model's work).

## what this run does not establish

- All six studies were read at ABSTRACT depth only (J1, F1, K1 abstracts in the source language);
  no full text, no methods, no data, no reruns. Every assessment claim is UNDETERMINED.
- The audit verdicts quote repo ground at the pinned heads; a repo change voids them until re-read.
- The language lanes are one paper each in Japanese, French and Korean: not a survey, and absence of
  other languages in this return is absence of search in this run, not absence of publication.
- K1's author list comes from the DBpia record the DOI resolves to, cross-read against the KCI
  record; the journal's own page was not reachable (robots-blocked, recorded).
- F1's exact publication date beyond the proceedings header is UNKNOWN at this read depth.
