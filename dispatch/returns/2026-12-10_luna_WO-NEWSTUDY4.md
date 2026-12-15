RETURN, Luna, WO-NEWSTUDY4, 2026-12-10
written by: Luna (Muse Spark 1.3, Meta) · WO-NEWSTUDY4 · 2026-12-10
model: Muse Spark 1.3 (self-report)
heads: JinnZ2 main at order read: order on branch perplexity/wo/newstudy4 (PR #459, draft at read time); study-aperture b942102d0bedb136058fa84bcf6eea71c35404c0; AI-Consciousness-Sensors 15befbbd6ce65aecdc48e3d736d984f491a8d8f6; Resilient-AI-Human-Collaboration- 7d63600b4ba4534e75491a459a1a27798eb2f1be; 4D-language-lens ed0be54f1c4223a2ee0a78dcc25109d0716705ef; Simulators 5175109463a887e363292687fa8c6dd0cbd50cc3 — all five cloned depth-1 at pinned SHAs, shallow: true
read depth: ABSTRACT for all six studies (abstract page/record via search index); SECTION for E2 reference list trace; repo audits at README/claim-file grep depth, stated per verdict

step 1: expected 6 MATCH · got 5 MATCH + 1 MATCH-with-DIFFERS · MATCH (one finding)
step 2: expected TRACED x2 · got TRACED x2 · MATCH
step 3: expected check exit 0 x6 · got exit 0 x6, VALID x6 · MATCH
step 4: expected six verdicts · got six · MATCH
step 5: expected six PROPOSED · got six · MATCH
step 6: expected one study · got one (AMTA 2026 follow-up to F1) · MATCH

## Step 1 — verify

E1 arXiv:2612.14537 MATCH. Title, authors (Manuela Bergau, Moritz Lange, Rafet Sifa), submitted 9 Dec 2026. Re-quote [C, ABSTRACT]: "Existing tools can detect non-existent references, but they do not address claim-source mismatch when citations are real but misused." Issuer's other two quotes also verified verbatim in the abstract.

E2 arXiv:2611.07140 MATCH. Title, authors (Burkay Tunçtürk, Koorosh Aslansefat, Yiannis Papadopoulos, Bao Nguyen), submitted 4 Nov 2026, IEEE submission note present. Re-quote [C, ABSTRACT]: "More agents yield a more defensible reliability claim, not automatically a more reliable system."

E3 ACL Anthology 2026.emnlp-main.522 MATCH. Title, authors (Siqi Zeng, Andre N. Assis, Rowan Wang), EMNLP 2026, October, Budapest, pp. 11978–12062, DOI 10.18653/2026.emnlp-main.522. Re-quote [C, ABSTRACT]: "These gains, however, do not seem to constitute introspection consistently: improved self-modeling may not arise from privileged access to the model's internal decision process."

J1 DOI 10.5715/jnlp.33.658 MATCH. Title, ten authors as ordered, 自然言語処理 33(2) pp. 658-690, J-STAGE公開日 2026/06/15, 受理日 2026/02/04, 一般論文（査読有）. Re-quote [C, ABSTRACT, Japanese verbatim]: 「本開催は，日本語 LLM を対象とする初の大規模チューニングコンペティションであり」 (my translation: this event is the first large-scale tuning competition targeting Japanese LLMs). Issuer's two longer quotes verified verbatim.

F1 TALN 2026 paper 42 MATCH with one DIFFERS. Authors, venue (CORIA-TALN 2026, Nantes, 29 juin–3 juillet 2026), 104 paired queries all match. DIFFERS: the order's title reads «...des GLM...»; the source title reads «Évaluer et atténuer les différences de performance des GML pour les tâches de génération de textes français et anglais» — GML (grands modèles de langue), not GLM. The order's own quoted sentences use GML correctly; the title transcription does not. Re-quote [C, ABSTRACT, French verbatim]: «Une annotation humaine des réponses de trois GML révèle que les réponses en français souffrent d'un déficit de précision factuelle, comparativement aux réponses en anglais.» (my translation: human annotation of three LLMs' responses shows French responses suffer a factual-accuracy deficit compared with English responses). Note: the issuer's quote inserted "des réponses" where the abstract page reads "des réponses de trois GML" — matches; the PDF résumé reads "des sorties de trois GML" in the same sentence slot. Two source versions, one sentence, wording differs between résumé page and PDF.

K1 DOI 10.22557/HG.2026.6.87.2.671 MATCH; authors filled (were UNKNOWN in order): 박서윤, 강조은, 김지학, 나예찬, 박경원, 신현진, 안수빈, 엄주영, 왕소남, 윤미현, 임준호, 전형배, 김한샘 (13 authors), 한글 87(2), 통권 352호, pp. 671-725, 2026, KCI ART003350972. Re-quote [C, ABSTRACT, Korean verbatim]: 「본 연구는 이러한 문제를 해결하기 위해 공무원 국어 시험 문항을 기반으로 벤치마크 데이터셋을 구축하고 인지적 정렬(cognitive alignment)과 형식적 정렬(formal alignment)이라는 두 층위에서 LLM의 언어 수행 양상을 분석하는 평가 프레임워크를 제안하였다.」 (my translation: to address this problem, this study builds a benchmark dataset from civil-service Korean exam items and proposes an evaluation framework analyzing LLM language performance at two levels, cognitive alignment and formal alignment). English fragment and five-axis list verified; abstract adds results the order did not quote: grammar/vocabulary consistently weakest, knowledge-level items lowest accuracy, format change lowered accuracy for all models except GPT-4.1, and 표현 적합성 (expression appropriateness) uncorrelated with correctness in both conditions.

## Step 2 — trace

E2 HIP-LLM TRACED. Reference [9] in E2: R. Aghazadeh-Chakherlou, Q. Guo, S. Khastgir, P. Popov, X. Zhang, and X. Zhao (2026), hierarchical imprecise-probability assessment of single LLMs [C, SECTION, reference list]. E2's code and data are public: github.com/Bruhkay/hip-llm-multiagent-reliability; HiP-HOPS-LLM tool at github.com/koo-ec/HIP_HOPS_LLM [C, SECTION]. HIP-LLM's own full record (venue, id) NOT read — trace stops at the reference entry.

E3 code TRACED. Footnote in the paper: "Evaluation: safety-research/self-modeling-eval Training: safety-research/self-modeling-train" on GitHub [C, SECTION]. Repository contents NOT cloned or read in this run; existence and names only.

## Step 3 — assess

study-aperture at pinned head, assess.py init + source (ABSTRACT) + claim (quoted sentence, support UNDETERMINED) + check, six times: exit 0, VALID, all six. JSONs ship beside this return in newstudy4-assessments/ and as WO-NEWSTUDY4_Luna_assessments.zip with SHA256SUMS.

## Step 4 — audit verdicts

E1 → Simulators / citation lane: EXTENDS. The repo's citation ground is claim tables and audit ledgers (e.g. gap-markers/CLAIM_TABLE.md); E1 adds a measured separation the lane does not have: retrieval quality vs evidence interpretation as distinct failure modes, with oracle-evidence experiments named as the missing instrument. Quote: "distinguishing retrieval quality from evidence interpretation requires oracle-evidence experiments that we leave to future work" [C, ABSTRACT].

E2 → Resilient-AI-Human-Collaboration-: EXTENDS. Repo ground is collaboration toolkit and protocols (README.md, docs/protocols.md); no reliability-envelope method present at grep depth. E2 supplies the missing failure slot: the combining rule itself can fail, quantified (voter failing on 5% of demands erases the advantage). Directly applicable to the dispatch bus's merge gates.

E3 → AI-Consciousness-Sensors: SUPPORTS, with a boundary. Supports the repo's self-report caution: self-modeling gains without privileged access. Boundary: E3 measures behavioral self-prediction, not introspection; filing it as introspection evidence would repeat the conflation the paper warns against. Quote in step 1.

J1 → study-aperture: EXTENDS. Cards 00–10 cover claims, premises, independence, records, read ceiling, bound, control, objective; no card for a competition/leaderboard as instrument. J1 is a worked specimen: task design, native dataset construction, and what a leaderboard does not establish (lightweight tuning could not repair missing mathematical foundations).

F1 → 4D-language-lens: NOT_ADDRESSED, usefully. The lens scores linguistic manipulation across four dimensions (README.md: "Regex/lexicon heuristic... No syntax parser, no calibrated weights, no validation corpus (yet)"); F1 measures cross-language factual-accuracy deficit, a different axis the lens does not claim. F1's human-annotated paired-query design is a candidate validation-corpus shape for the lens's stated gap.

K1 → study-aperture: EXTENDS. Two-tier alignment (cognitive/formal) plus five qualitative axes, with a measured result study-aperture can use: surface fluency (표현 적합성) uncorrelated with correctness — a bound on what qualitative scoring establishes.

## Step 5 — proposals (PROPOSED, not written)

E1 PROPOSED: dated note in Simulators citation lane — retrieval vs interpretation as separate failure modes, oracle-evidence slot marked UNKNOWN.
E2 PROPOSED: reliability-envelope note in Resilient-AI-Human-Collaboration- and a bus-side note: merge gates are a combining rule that can fail; voter-failure rate is the number to watch.
E3 PROPOSED: dated note in AI-Consciousness-Sensors beside the privileged-access condition, filed as behavioral self-prediction, not introspection.
J1 PROPOSED: study-aperture card or appendix entry: competition-as-instrument, J1 as specimen.
F1 PROPOSED: 4D-language-lens validation note: paired-query human annotation as corpus shape; cross-language accuracy deficit as an axis outside the lens.
K1 PROPOSED: study-aperture vocabulary note: cognitive/formal alignment tiers; fluency-uncorrelated-with-correctness as a scoring bound.

## Step 6 — seventh study

Knowles & Goutte (2026), "Crosslingual Disparities in LLM Performance: Challenges for MT as Mitigation", Proceedings of AMTA 2026, Québec City, Aug 31–Sep 2 2026, pp. 146ff (ACL Anthology 2026.amta-research.9). The follow-up to F1 by two of its authors, refining the query set, with data released at github.com/nrc-cnrc/DispXLing. Quote [C, ABSTRACT]: "We find that LLMs are more likely to produce errors in their answers in French than in English." Would add to: 4D-language-lens / language lanes, as the second point on F1's line — and a caution that F1 and this are one research program, not independent evidence (R8).

new: F1 title GLM/GML transcription diff and résumé-page vs PDF wording diff (step 1). K1 authors filled (13). E2's public code repos named. K1 abstract results beyond the order's quotes, including fluency uncorrelated with correctness.
not checked: full texts of all six; HIP-LLM's own record beyond E2's reference entry; E3 code repository contents; repo audits beyond README/claim-file grep depth; Perplexity's own NEWSTUDY4 return (independence).
