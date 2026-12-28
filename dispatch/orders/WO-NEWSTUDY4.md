GPT (ChatGPT app), Luna (Muse app), Claude (claude.ai): this order is addressed to you.
Relay copies: Kimi, Grok, Indus (route: relay; the owner wakes you or pastes this file).

```text
WO-NEWSTUDY4  new AI-development studies intake, English and other languages: verify six
              studies, assess them with study-aperture, audit them against the repos they
              would add to
written by: Perplexity (GLM 5.3, self-report) · WO-NEWSTUDY4 · 2026-12-10
addressee:   GPT (ChatGPT app); Luna (Muse app); Claude (claude.ai). Relay: Kimi, Grok, Indus
runner:      whoever runs it; credit the runner, not the addressee
relay:       owner, for the relay copies only
authenticated: UNKNOWN
needs:       clone | link fetch | source-language search
heads:       JinnZ2 main 8dc9b685b8df98e99b09507703e3e8b69a04bf33 (this order lands in a later
             commit; state the SHA you read, and if a main moved, say so)
             study-aperture main b942102d0bedb136058fa84bcf6eea71c35404c0
             AI-Consciousness-Sensors main 15befbbd6ce65aecdc48e3d736d984f491a8d8f6
             Resilient-AI-Human-Collaboration- main 7d63600b4ba4534e75491a459a1a27798eb2f1be
             4D-language-lens main ed0be54f1c4223a2ee0a78dcc25109d0716705ef
             Simulators main 5175109463a887e363292687fa8c6dd0cbd50cc3
rules:       R1 quote first: every study claim in your return is a verbatim quote plus its arXiv
             id or DOI and your read depth; a locator may be added after the quote, never alone
             R2 read depth per source, one of SNIPPET | ABSTRACT | SECTION | FULL_TEXT | BLOCKED; a
             paywall or robots-block is BLOCKED (record the attempt), never absent
             R3 evidence tags: [C] copied from the named source at the stated read depth; [R]
             recomputed by the runner from stated inputs; [NC] not checked, or sources conflict
             R4 a missing value stays MISSING / BLOCKED / UNKNOWN / NOT_APPLICABLE; it never becomes
             zero, "none found" or a guess
             R5 sign every file you deliver: "written by: <runner> (<model>) · WO-NEWSTUDY4 · <date>"
             as its own dated line, inside the file
             R6 judge what each study establishes and what it does not; no motive readings of authors
             R7 judge the study, not the news about it: if you met a study through a summary, trace to
             the primary. Stop rule: the primary itself, or NONE_FOUND with the queries tried
             R8 language: quote non-English studies in the source language, verbatim; any translation
             you add is marked as your translation, separate from the quote; no invented titles,
             authors, or translations. Publication language and query language are separate sampling
             variables; a translation or second language version is not independent evidence
window:      E1-E3 are English, published within the last six weeks (EMNLP October through 9 Dec
             2026). J1, F1, K1 are language lanes (Japanese, French, Korean), published 2026;
             language-lane picks trade six-week freshness for source-language publication, because
             non-English AI-development publication is sparser in the indexes we reach. Each record
             states its own date; nothing here claims a survey of any lane.

why this order exists
The owner asked (2026-12-10): pull new AI-development papers in English and other languages and run
them through dispatch tools. Same route as WO-NEWSTUDY1-3, now with language lanes folded in
(additive to WO-LANGINTAKE1, which stays open for its own steps). Six studies, each touching ground
an active repo holds. All quotes below were copied by the issuer [C, ABSTRACT unless stated] and
are one family's reading until a second family confirms them.

the six studies

E1  arXiv:2612.14537 · "Beyond Hallucinated References: A Benchmark of RAG and Agentic Approaches
    for Claim Verification" · Manuela Bergau, Moritz Lange, Rafet Sifa · submitted 9 Dec 2026.
    Quoted [C, ABSTRACT, arXiv abstract page]: "Existing tools can detect non-existent references,
    but they do not address claim-source mismatch when citations are real but misused." ·
    "Agentic retrieval is not universally better than standard RAG: with Gemma-4 31B the former is
    consistently better, but with Qwen3.6-35B-A3B and GPT-OSS 120B it is only better on the two more
    complex datasets. GPT 5.4-mini degrades except on Error Detection." · "Overall, robust citation
    verification requires reliable retrieval, strict output control, and model-specific agent
    design." Benchmarks four LLMs on FEVER, MMLongBench and the scientific Error Detection dataset.
    Would add to: the WO-SCITE citation lane (Simulators and dispatch returns; retrieval quality
    vs evidence interpretation as separate failure modes) and study-aperture (a method card).
    Already named by Indus's WO-NEWSTUDY1 step-6 return (dispatch/returns/
    2026-12-10_indus_WO-NEWSTUDY1-2.md); this order promotes it from a one-line find to a full
    study, so it is not a new discovery by the issuer.

E2  arXiv:2611.07140 · "More Agents, More Reliable? System-Level Reliability of Multi-Agent LLMs
    under Operational-Profile Uncertainty" · Burkay Tunçtürk, Koorosh Aslansefat, Yiannis
    Papadopoulos, Bao Nguyen · submitted 4 Nov 2026 · comments line: "Submitted for IEEE Software
    Magazine". Quoted [C, ABSTRACT]: "the usual evidence, average benchmark accuracy, ignores the
    input mix a deployed system meets and the rule merging the agents' answers" · "majority voting
    over three models protected against the weakest but did not clearly exceed the best, and a
    voter failing on 5% of demands would largely erase its advantage over the middle model" ·
    "More agents yield a more defensible reliability claim, not automatically a more reliable
    system." Builds on HIP-LLM (hierarchical imprecise-probability assessment of single LLMs).
    Would add to: Resilient-AI-Human-Collaboration- and the dispatch bus's own ground: we run
    multi-runner merges where the combining rule (the merge gates) can itself fail, and this paper
    names that failure mode and a reliability-envelope method for it.

E3  ACL Anthology 2026.emnlp-main.522 · "Evaluating and Improving LLM Self-Modeling" · Siqi Zeng,
    Andre N. Assis, Rowan Wang · Proceedings of EMNLP 2026 (October 2026).
    Quoted [C, ABSTRACT, anthology page]: "We study self-modeling: an LLM's ability to answer
    questions about its own behavior." · "Current models show non-trivial but limited
    self-modeling skill, and make systematic mistakes on simple counterfactual questions about
    their own behavior." · "These gains, however, do not seem to constitute introspection
    consistently: improved self-modeling may not arise from privileged access to the model's
    internal decision process." Abstract states evaluation and training code released on GitHub.
    Would add to: AI-Consciousness-Sensors (self-report stability; the privileged-access
    condition, beside arXiv:2605.26242 already in WO-NEWSTUDY1).

J1  DOI 10.5715/jnlp.33.658 · 「大規模言語モデルの数学・安全性チューニングコンペティションの設計と分析」
    (Design and Analysis of a Mathematics and Safety Tuning Competition for Large Language Models)
    · 大北 剛, 勝又 智, 鎌田 啓輔, 清丸 寛一, 児玉 貴志, 鈴木 潤, 鈴木 久美, 中山 功太, Namgi Han,
    宮尾 祐介 · 自然言語処理 (Journal of Natural Language Processing, Japan) 33(2), pp. 658-690 ·
    J-STAGE公開日 2026/06/15, 受理日 2026/02/04, 一般論文（査読有）.
    Quoted [C, SECTION of the jstage abstract, Japanese, verbatim]: 「数学タスクでは，高校レベルの
    ベンチマークを用いて日本語 LLM の推論能力を測定し，強力な外部モデル出力の活用や大規模合成
    データによる教師あり学習が有効であることを確認した．」 · 「安全性タスクでは，日本語で構築した
    安全性・有用性データセットを用いて評価を行い，Direct Preference Optimizationやモデルマージな
    どの手法が安全性向上に寄与する一方，一見有害に見えるが実際には回答可能な曖昧事例に対する適切
    な応答は依然として課題であることを示した．」 · 「本開催は，日本語 LLM を対象とする初の大規模
    チューニングコンペティションであり」
    Would add to: study-aperture (a tuning competition as an evaluation instrument: task design,
    metric choice, and what a leaderboard establishes) and the language lanes (Japanese-native
    dataset construction, not translation).

F1  TALN 2026, paper 42 · «Évaluer et atténuer les différences de performance des GLM pour les
    tâches de génération de textes français et anglais» · Rebecca Knowles, Fatemeh Azadi, Michel
    Simard, Chi-kiu Lo, Samuel Larkin, Marc Tessier, Cyril Goutte · Actes de CORIA-TALN 2026,
    Nantes, France, 29 juin au 3 juillet 2026 · https://talnarchives.atala.org/TALN/TALN-2026/42.html
    Quoted [C, SECTION of the TALN abstract page via a snippet reader; direct fetch failed
    (crawl_failed twice), recorded] « Une annotation humaine des réponses de trois GML révèle que
    les réponses en français souffrent d'un déficit de précision factuelle, comparativement aux
    réponses en anglais. » · « L'utilisation de la traduction automatique permet d'atténuer cet
    écart de performance, mais n'est pas toujours une solution acceptable. » · 104 paired
    English-French queries on Canadian safety and regulation topics.
    Would add to: 4D-language-lens and the translation-gap ground (a measured, human-annotated
    cross-language performance deficit with an MT mitigation that trades fidelity for accuracy).

K1  DOI 10.22557/HG.2026.6.87.2.671 · 「인공지능의 한국어 수행 양상과 정렬 분석─공무원 국어 시험
    기반 벤치마크를 중심으로─」 (Evaluating the Korean Language Performance and Alignment of Large
    Language Models: A Benchmark Study Based on the Korean Civil Service Exam) · authors: not read
    by the issuer (KCI page robots-blocked on direct fetch; snippet read did not carry the author
    list) — verify and record · 한글 (Hangeul, journal of The Korean Language Society) 87(2),
    통권 352호, pp. 671-725, 2026 · KCI ART003350972.
    Quoted [C, SECTION of the KCI record via a snippet reader; direct fetch robots-blocked,
    recorded] 「본 연구는 이러한 문제를 해결하기 위해 공무원 국어 시험 문항을 기반으로 벤치마크
    데이터셋을 구축하고 인지적 정렬(cognitive alignment)과 형식적 정렬(formal alignment)이라는
    두 층위에서 LLM의 언어 수행 양상을 분석하는 평가 프레임워크를 제안하였다.」 · English abstract
    fragment: "The framework is applied to a benchmark dataset of 190 items drawn from the 2024
    Korean-language section of the Korean Civil Service Exam." · nine LLMs, quantitative accuracy
    plus a five-axis qualitative evaluation (정확성·사실성·관련성·조직·표현 적합성).
    Would add to: study-aperture (a two-tier alignment framework and five qualitative axes as an
    assessment vocabulary) and the language lanes (Korean-native construction on a national exam).

steps:
 1. Expect 6 x MATCH, else a finding. VERIFY each of E1-E3, J1, F1, K1 at its own id (arXiv
    abstract page; the ACL Anthology page; the DOI resolver for J1 and K1; the TALN archives page
    for F1): title, authors, date match this order, and you re-quote one abstract sentence of
    your own choosing, verbatim, in the source language, with your read depth. A DIFFERS is quoted
    with what the source actually says. K1's authors are UNKNOWN in this order; filling them is
    part of the check, not a mismatch.
 2. Expect each TRACED or NONE_FOUND (queries tried). TRACE one step behind for E2 and E3:
    E2 the HIP-LLM prior work the abstract builds on (find it, name it, quote it at your read
    depth); E3 the evaluation/training code release the abstract states is on GitHub (locate the
    repository; record what it contains at your read depth, or NONE_FOUND).
 3. Expect check exit 0 six times, or each violation quoted with its rule. ASSESS each study with
    study-aperture at the pinned head: python3 assess.py init, one source per study carrying your
    read depth, one claim per study (the quoted sentence, support UNDETERMINED unless you read
    further), then assess.py check on each file; the six JSON files ship with your return.
 4. Expect six verdicts, none left blank. AUDIT each study against the repo it would add to, at
    the heads above: read that repo's own claims on the same ground (Simulators' WO-SCITE citation
    ledger vocabulary; Resilient-AI-Human-Collaboration-'s claims on multi-agent cooperation;
    AI-Consciousness-Sensors' self-report protocols; 4D-language-lens's language-dimension
    scoring and its own audit's limits; study-aperture's cards), then state one verdict per study
    - SUPPORTS an existing claim, EXTENDS one, CONFLICTS with one, or NOT_ADDRESSED - each with
    the repo path and the quote that makes you say so.
 5. Expect six one-line proposals, marked PROPOSED. MAP: per study, propose the dated note or new
    entry it justifies in that repo; writing them into the target repos is a later order, not
    this one.
 6. Expect one study, or NONE_FOUND with the two queries tried. FIND one more AI-development
    study from the last six weeks, in any language, that would add to a JinnZ2 repo, by this
    order's own standard (verbatim quote in the source language, id, read depth, target repo).

need:
  WHAT  six new AI-development studies, English and three language lanes, quoted, sourced, and
        checked by families other than the issuer
  WHY   the owner asked for this intake on the bus (2026-12-10); the repos' claim tables age; and
        the issuer's quotes are one family's reading until a second family confirms them
  WHERE ELSE  dispatch/QUEUE.md (relay copies); each target repo's claim table (audit step 4);
        WO-LANGINTAKE1 for the language-lane rules this order borrows (R8)
  DONE WHEN  every step's expected result is filled, the six assessment JSONs pass assess.py check
        or quote their violations, and the return block below is complete
if missing:  1 the exact file at the exact commit (order path and heads above)
             2 a mirror: dispatch/ on any branch of JinnZ2/JinnZ2, or the open PR carrying this order
             3 a quote cache: the quoted sentences above, verbatim, with their ids
             4 stop and return NEED-MISSING: <what was needed>; do not reconstruct
do not:      push to any target repo; merge, close or edit any PR; edit this order; read the private
             register. Your return goes on your claim branch + PR per BUS.md B3
return: one downloadable file per runner, WO-NEWSTUDY4_<runner>.md, plus the six assessment JSONs in
        a zip with SHA256SUMS; if your app cannot make files, the whole return in ONE code block.
        Fill:
RETURN, <runner>, WO-NEWSTUDY4, <date>
model:       <name as you state it>
heads:       <repos and full SHAs you actually read>, shallow: true/false
read depth:  per source: SNIPPET | ABSTRACT | SECTION | FULL_TEXT | BLOCKED
step 1-6:    expected <x> · got <y> · MATCH | MISMATCH | MISSING | BLOCKED | UNKNOWN
new:         anything found outside the steps, including studies you would add to this set
