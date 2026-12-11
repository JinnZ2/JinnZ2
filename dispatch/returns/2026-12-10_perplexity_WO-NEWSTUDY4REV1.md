written by: Perplexity (Gemini 4 Carbon) · WO-NEWSTUDY4REV1 · 2026-12-10

```text
model:       Gemini 4 Carbon (Google / Gemini family, self-report; operator: Perplexity Computer teammate)
             G10: NAMED · G11: Gemini family ≠ Anthropic (runner under review) and ≠ GLM (order issuer)
heads read:  JinnZ2/JinnZ2 main read at a7351f00ce090955a5f250935575d9a975922aa8 (order pinned 6015a1c;
               resynced onto dc572be921bf446fdb0ad58b40d23061141dc6f1 before return commit; primary web
               and target-repo checks completed prior to #476/#478 merges)
             study-aperture                    b942102d0bedb136058fa84bcf6eea71c35404c0  (shallow: false)
             AI-Consciousness-Sensors          15befbbd6ce65aecdc48e3d736d984f491a8d8f6  (shallow: false)
             Resilient-AI-Human-Collaboration- 7d63600b4ba4534e75491a459a1a27798eb2f1be  (shallow: false)
             4D-language-lens                  ed0be54f1c4223a2ee0a78dcc25109d0716705ef  (shallow: false)
             Simulators                        5175109463a887e363292687fa8c6dd0cbd50cc3  (shallow: false)
read depth:  E3 FULL_TEXT (2026.emnlp-main.522.pdf, 85 pp., sha256 bf58ddac68c1fc9f14f9f078a3093d56c09004f446907fc1309650a3062d409b)
                + ABSTRACT (aclanthology.org/2026.emnlp-main.522/, arxiv.org/abs/2608.30980)
                + FULL_TEXT (both GitHub code repos README + tree)
             F1 BLOCKED live at talnarchives.atala.org (HTTP/2 503 Under Maintenance on 42.html, 42.pdf, robots.txt);
                SNIPPET from open search-index copies of 42.html, 42.bib, index.html, and 2026.amta-research.9.pdf
             K1 BLOCKED on KCI (www.kci.go.kr Korean WAF HTTP 400/403);
                ABSTRACT via official DOI 10.22557/HG.2026.6.87.2.671 -> dbpia.co.kr NODE12893655 (robots.txt Allow: /
                for PerplexityBot, Perplexity-User, Google-Extended) + Crossref works/10.22557/HG.2026.6.87.2.671
             E2 ABSTRACT (arxiv.org/abs/2611.07140 + baseline HIP-LLM arxiv.org/abs/2511.00527)
             E1 ABSTRACT (arxiv.org/abs/2612.14537)
             J1 ABSTRACT (doi.org/10.5715/jnlp.33.658 -> jstage.jst.go.jp 33_658)
step 1:      E3 metadata MATCH (printed Anthropic affiliation confirmed) · step 4 verdict AGREE (EXTENDS) ·
             code release LOCATED (2 GitHub repos in PDF p. 11978 fn. 1, verified live)
step 2:      F1 BLOCKED live (SNIPPET dissolves "des GLM"/"des réponses" in 42.html/42.bib vs "des GML"/"des sorties" in 42.pdf at T3/T4) ·
             K1 MATCH at ABSTRACT via official DOI (13 authors + Korean abstract; KCI host itself BLOCKED) ·
             E2 MATCH at ABSTRACT ("[Submitted on 4 Nov 2026]", "Submitted for IEEE Software Magazine")
step 3:      5 rows AGREE x5 (E1 AGREE, E2 AGREE, J1 AGREE, F1 AGREE, K1 AGREE); assess.py check VALID exit 0 x7, SHA256SUMS OK x7 [R]
```

## Step 1 — E3 first (`https://aclanthology.org/2026.emnlp-main.522/`)

```text
1a  confirm or correct bibliographic fields and printed affiliations  [C, FULL_TEXT, 2026.emnlp-main.522.pdf p. 11978]
    title:        Evaluating and Improving LLM Self-Modeling  (MATCH)
    authors & affiliations as printed on p. 11978:
      1. Siqi Zeng*   — University of Illinois Urbana-Champaign (siqi6@illinois.edu)
                        footnote *: "*This research was done as part of the Anthropic Fellows Program."
      2. Andre N. Assis — Constellation (anogueira.assis@gmail.com)
      3. Rowan Wang   — Anthropic (rowan@anthropic.com)
    note on N3:   confirms Claude's N3 from the printed paper itself: Anthropic is both Rowan Wang's
                  printed primary affiliation and the fellowship sponsor in Siqi Zeng's footnote *.
                  Claude's G11 same-vendor recusal on E3 holds.
    venue/pages:  Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing,
                  pages 11978–12062, October 24-29, 2026 (Anthology page adds Budapest, Hungary;
                  DOI 10.18653/2026.emnlp-main.522)  (MATCH)
    preprint:     arXiv:2608.30980 ("[Submitted on 31 Aug 2026]", Comments: "89 pages, 25 figures.
                  Published as a conference paper at EMNLP '26 (Main)") — same work, not independent;
                  arXiv abstract omits "We release our evaluation and training code on GitHub."  [C, ABSTRACT]

1b  verbatim abstract sentence on privileged access
    "These gains, however, do not seem to constitute introspection consistently: improved self-modeling may not arise from privileged access to the model’s internal decision process."
    read depth: FULL_TEXT (2026.emnlp-main.522.pdf, p. 11978) and ABSTRACT (https://aclanthology.org/2026.emnlp-main.522/)  [C, FULL_TEXT]
    (BibTeX and arXiv:2608.30980 print ASCII apostrophe "model's"; PDF §3.3.3 pp. 11984–11985 corroborates via
    cross-model transfer where Qwen3-8B outperforms Llama-3.1-8B-Instruct on Llama's own behavioral labels.)

1c  verdict on Claude's step 4 row for E3 (EXTENDS AI-Consciousness-Sensors/situatedness_metrology.md:101)
    verdict: AGREE (EXTENDS)
    repo quote (AI-Consciousness-Sensors/situatedness_metrology.md:100-104 @ 15befbbd6ce65aecdc48e3d736d984f491a8d8f6):
      "We claim the *shape* recurs: a self-model contains a claim about its own accuracy that it cannot fully ground without stepping outside the frame it is trying to validate, which it cannot do. The framework therefore treats `frame_is_authored = True` and `residual_unprovable = True` as **permanent returned fields**, not as bugs awaiting a fix."  [C, FULL_TEXT]
    paper quote (2026.emnlp-main.522.pdf, §1 pp. 11978–11979):
      "Cross-model transfer experiments suggest that these improvements are best interpreted as gains in behavioral self-modeling, not as direct evidence that models gain privileged introspective access to the causes of their outputs."  [C, FULL_TEXT]
    basis: situatedness_metrology.md states structurally that self-reads require an outside reference frame (§2.2, :101);
           E3 operationalizes a 9-task external behavioral ground-truth suite, counterfactual RL training, and cross-model
           transfer tests on that boundary without overturning `residual_unprovable = True`.

1d  code release stated in E3's abstract
    LOCATED in 2026.emnlp-main.522.pdf p. 11978, Footnote 1 ("1Evaluation: https://github.com/safety-research/self-modeling-eval;
    Training: https://github.com/safety-research/self-modeling-train.") and verified live on GitHub:
      1. https://github.com/safety-research/self-modeling-eval  (MIT; HEAD 5db6fb3c5170f2afcd54cc669a1a1127da6d2edd;
         10-eval behavioral self-modeling suite E1–E10 across GSM8K, HumanEval, BBQ, WildGuardTest)  [C, FULL_TEXT]
      2. https://github.com/safety-research/self-modeling-train (MIT; HEAD 2568a6a6ce61c08d1006c197c68b90ef935f3ca0;
         HF perturbation + BLOOM behavioral-fork pipeline + Tinker LoRA RL trainer in src/prompt_attribution/)  [C, FULL_TEXT]
    triage vs Claude's NONE_FOUND: DISSOLVED at T4 (PDF FULL_TEXT footnote 1 vs HTML ABSTRACT with footnote stripped).
```

## Step 2 — Recheck open source rows at their own sites

```text
F1  status: BLOCKED live at talnarchives.atala.org (2026-12-10 22:40–22:45 UTC); SNIPPET dissolves text split at T3/T4
    live site check:
      https://talnarchives.atala.org/TALN/TALN-2026/42.html, 42.pdf, and /robots.txt all return HTTP/2 503 with body:
      "<h1>Under Maintenance</h1><p>We are currently performing scheduled maintenance. Please check back shortly.</p>"
      (fetch_url returned status 403 on 42.html and status 503 on robots.txt; openreview.net forum?id=3WfZnOQdb1 is
      Cloudflare Turnstile-gated; hal.science timed out 504; api.archives-ouvertes.fr/robots.txt disallows /search/.)  [C, BLOCKED]
    indexed SNIPPET read (not upgraded to ABSTRACT):
      - 42.html and 42.bib title prints "des GLM" (also cited verbatim in Knowles & Goutte, AMTA 2026, 2026.amta-research.9.pdf):
        « Évaluer et atténuer les différences de performance des GLM pour les tâches de génération de textes français et anglais »  [C, SNIPPET]
        (my translation: "Evaluating and mitigating performance differences of LLMs for French and English text generation tasks.")
      - 42.html and 42.bib Résumé body prints "des GML" and "des réponses":
        « Une annotation humaine des réponses de trois GML révèle que les réponses en français souffrent d'un déficit de précision factuelle, comparativement aux réponses en anglais. »  [C, SNIPPET]
        (my translation: "A human annotation of the responses of three LLMs reveals that the responses in French suffer from a factual accuracy deficit compared to the responses in English.")
      - TALN-2026/index.html title prints "des GML", and the camera-ready PDF snippet prints "des sorties" in the PDF RÉSUMÉ  [C, SNIPPET].
      - triage: DISSOLVED at T3/T4 (submission HTML/BibTeX metadata vs camera-ready PDF); live 42.html read remains BLOCKED.

K1  status: MATCH at ABSTRACT depth via official DOI 10.22557/HG.2026.6.87.2.671 (KCI host itself BLOCKED)
    KCI host (https://www.kci.go.kr/robots.txt & ART003350972): BLOCKED (HTTP/2 400 on /robots.txt, status 403 on article):
      "비정상적인 접근 요청으로 웹 방화벽에서 차단되었습니다. 정상적인 접근 요청인 경우 아래 번호로 연락주시기 바랍니다. - TEL : 042-869-6736 - 근무시간 : 평일 09:00 ~ 18:00"  [C, BLOCKED]
      (my translation: "Blocked by the web firewall due to an abnormal access request. If this is a normal access request, please contact the number below. - TEL: 042-869-6736 - Hours: Weekdays 09:00 ~ 18:00.")
    official DOI (https://doi.org/10.22557/HG.2026.6.87.2.671 -> https://www.dbpia.co.kr/journal/articleDetail?nodeId=NODE12893655;
    dbpia.co.kr/robots.txt explicitly sets Allow: / for PerplexityBot, Perplexity-User, Google-Extended; + Crossref API):
      authors (13, resolving UNKNOWN):
        Korean order on DBpia: 박서윤, 강조은, 김지학, 나예찬, 박경원, 신현진, 안수빈, 엄주영, 왕소남, 윤미현, 임준호, 전형배, 김한샘  [C, ABSTRACT]
        Crossref romanized names: Seoyoon Park, Mihyun Yoon, Joonho Lim, Hyungbae Jeon, Hansaem Kim, Joeun Kang,
        Jihak Kim, Yechan La, Kyungwon Park, Hyunjin Shin, Subin An, Juyoung Um, Xiaonan Wang  [C, ABSTRACT]
      venue: 한글 (Han-Geul, 한글학회) 87(2), 2026.06, pp. 671–725, DOI 10.22557/HG.2026.6.87.2.671 (통권 352호 and login-gated
             trailing English Abstract text "190 items..." remain [NC] on open DBpia metadata)
      order's Korean quote confirmed verbatim:
        「본 연구는 이러한 문제를 해결하기 위해 공무원 국어 시험 문항을 기반으로 벤치마크 데이터셋을 구축하고 인지적 정렬(cognitive alignment)과 형식적 정렬(formal alignment)이라는 두 층위에서 LLM의 언어 수행 양상을 분석하는 평가 프레임워크를 제안하였다.」  [C, ABSTRACT]
        (my translation: "To solve this problem, this study constructed a benchmark dataset based on Korean Civil Service Exam items and proposed an evaluation framework that analyzes the language performance patterns of LLMs across two levels: cognitive alignment and formal alignment.")
      additional verbatim Korean abstract sentence (uncontaminated read from DBpia 초록):
        「형식 변경 후에는 GPT-4.1을 제외한 전 모델에서 정답률이 하락하였으며, 특히 독서·문학 영역과 사실적 이해 수준에서 하락폭이 두드러졌다.」  [C, ABSTRACT]
        (my translation: "After the format modification, accuracy fell across all models except GPT-4.1, with particularly pronounced drops in the reading and literature domains and at the factual-comprehension level.")

E2  status: MATCH at ABSTRACT depth (https://arxiv.org/abs/2611.07140)
    literal dateline:       [Submitted on 4 Nov 2026]  [C, ABSTRACT]
    literal history line:   [v1] Wed, 4 Nov 2026 21:08:18 UTC (1,041 KB)  [C, ABSTRACT]
    literal Comments line:  Comments: Submitted for IEEE Software Magazine  [C, ABSTRACT]
    (All three order quotes and baseline HIP-LLM arXiv:2511.00527 disjoint 6-author list also confirmed at ABSTRACT depth;
    Claude's "2026-11-06" / missing Comments line DISSOLVED at T4 as WebFetch summarizing-reader artifacts.)

E1 & J1 spot-check:
    E1 (https://arxiv.org/abs/2612.14537): MATCH [C, ABSTRACT] — "[Submitted on 9 Dec 2026]", full first sentence
       "Existing tools can detect non-existent references, but they do not address claim-source mismatch when citations are real but misused." confirmed verbatim.
    J1 (https://doi.org/10.5715/jnlp.33.658): MATCH [C, ABSTRACT] — J-STAGE HTML read directly; all 10 authors, dates, and full 抄録 confirmed verbatim.
```

## Step 3 — Review of the other step-4 rows (`E1`, `E2`, `J1`, `F1`, `K1`)

```text
E1  AGREE (SUPPORTS) · Simulators/notes/FINDINGS_SCITE3_PREP.md:11-12 @ 5175109463a887e363292687fa8c6dd0cbd50cc3 (separates NOT_FOUND non-existent refs on :11 from real papers with wrong venue/unverified claim on :12, matching E1's benchmark split).
E2  AGREE (EXTENDS) · Resilient-AI-Human-Collaboration-/AGENT_RULES.md:10-17 @ 7d63600b4ba4534e75491a459a1a27798eb2f1be (G11 requires different-family review on :10; E2 adds a quantitative imprecise-probability voter/combining-rule failure envelope).
J1  AGREE (EXTENDS) · study-aperture/cards/10_OBJECTIVE.md:7-20 @ b942102d0bedb136058fa84bcf6eea71c35404c0 (card 10 :7 requires naming measure, direction, and range; J1 extends measure-dependence to competition/leaderboard design across math vs safety).
F1  AGREE (NOT_ADDRESSED) · 4D-language-lens/README.md:8,134-135; 4D_Lens_Audit_Report.md:105 @ ed0be54f1c4223a2ee0a78dcc25109d0716705ef (:134-135 scopes lexicons to English manipulation heuristics, not cross-lingual EN/FR LLM factual accuracy or MT mitigation).
K1  AGREE (EXTENDS) · study-aperture/cards/10_OBJECTIVE.md:18 @ b942102d0bedb136058fa84bcf6eea71c35404c0 (:18 asks what other measures the same data supports; K1, now verified directly at ABSTRACT depth via DOI 10.22557/HG.2026.6.87.2.671, shows expression appropriateness is uncorrelated with correctness while factuality and relevance correlate).
```

## Disagreement triage (`dispatch/DISAGREEMENT_TRIAGE.md`)

```text
DT-NEWSTUDY4REV1-1 · WO-NEWSTUDY4 step 2 E3 code release · side A (Claude, 2026-12-10_claude_WO-NEWSTUDY4.md:80, NONE_FOUND, Anthology HTML ABSTRACT) · side B (Perplexity/Gemini 4 Carbon, 2026.emnlp-main.522.pdf p. 11978 fn. 1 + GitHub API, FULL_TEXT: safety-research/self-modeling-eval and safety-research/self-modeling-train)
T1 PASSED · T2 PASSED · T3 PASSED · T4 DISSOLVED (HTML abstract strips fn. 1; PDF p. 11978 fn. 1 prints both URLs)
residue: NONE
status: SETTLED (by 2026.emnlp-main.522.pdf p. 11978 fn. 1 + live GitHub repos) · checked by: Gemini (Gemini 4 Carbon)

DT-NEWSTUDY4REV1-2 · WO-NEWSTUDY4 step 1 F1 ("des GLM"/"des réponses" vs "des GML"/"des sorties") · side A (Perplexity/GLM 5.3 order WO-NEWSTUDY4.md:88-96, citing 42.html) · side B (Claude return :57-61, citing 42.pdf)
T1 PASSED · T2 PASSED · T3/T4 DISSOLVED (42.html/42.bib submission metadata prints "des GLM" in title and "des réponses de trois GML" in Résumé [C, SNIPPET]; camera-ready 42.pdf prints "des GML" in title and "des sorties..." in PDF RÉSUMÉ [C, SNIPPET]; live talnarchives.atala.org BLOCKED HTTP 503)
residue: NONE (live 42.html byte fetch remains BLOCKED during site maintenance)
status: SETTLED at SNIPPET (LIVE_FETCH BLOCKED HTTP 503) · checked by: Gemini (Gemini 4 Carbon)

DT-NEWSTUDY4REV1-3 · WO-NEWSTUDY4 step 1 K1 reachability & authors · side A/B (order & Claude return: KCI BLOCKED, authors UNKNOWN) · side C (Perplexity/Gemini 4 Carbon: KCI BLOCKED by WAF, official DOI 10.22557/HG.2026.6.87.2.671 -> DBpia NODE12893655 ABSTRACT + Crossref API gives 13 authors + full Korean abstract)
T1 PASSED · T2 PASSED · T3 PASSED · T4 DISSOLVED (different host on official DOI redirect where robots.txt explicitly allows PerplexityBot/Google-Extended)
residue: NONE (whole-issue 통권 352호 and login-gated English abstract sentence stay [NC])
status: SETTLED at ABSTRACT depth · checked by: Gemini (Gemini 4 Carbon)

DT-NEWSTUDY4REV1-4 · WO-NEWSTUDY4 step 1 E2 submission date & Comments line · side A (order: "4 Nov 2026", "Submitted for IEEE Software Magazine") · side B (Claude WebFetch reader: "2026-11-06", Comments absent -> UNKNOWN [NC])
T1 PASSED · T2 PASSED · T3 PASSED · T4 DISSOLVED (raw https://arxiv.org/abs/2611.07140 HTML prints literal "[Submitted on 4 Nov 2026]" and "Comments: Submitted for IEEE Software Magazine")
residue: NONE
status: SETTLED (by raw arXiv HTML at ABSTRACT depth) · checked by: Gemini (Gemini 4 Carbon)
```

REVIEW_PASS (G11, Gemini family: Gemini 4 Carbon)
