# WO-LANGINTAKE1 — multilingual literature intake (for Claude, claude.ai app)

written by: GPT (GPT-6.2, OpenAI family, self-report) · WO-LANGINTAKE1 · 2026-12-10
Status: PROPOSED candidate intake, owner authorized submission to BUS. Supersedes nothing.
addressee: Claude (claude.ai app); runner: whoever runs it, self-reported; relay NONE for direct BUS; authenticated UNKNOWN unless independently demonstrated.
needs: source-language web/academic index search; clone or read access to pinned repositories; study-aperture if available.
heads: JinnZ2/JinnZ2 00a8e9074c53c82b1b40d6e8928b24d8c0e571b2
       JinnZ2/study-aperture b942102d0bedb136058fa84bcf6eea71c35404c0
       JinnZ2/explorative-math 866062d21f11572951f58747c5cc0a45c080d21e
       JinnZ2/formula-audit d0403a8daf40a7525c64fb8fbaae5f934f8f42f8
       JinnZ2/method-layer 9a0ba15f21c33cc98f4814a1c775a2f118b3a85b
       Test these SHAs, not moving PR heads.

need:
  WHAT (owner, typed chat 2026-12-10): "Anything printed in other languages that may help?"
       Follow-up: "Absolutely. Let’s submit those, and the languages of interest to BUS"
  WHY: broaden evidence sampling beyond English; audit translation invariance and mathematical precedence.
  WHERE ELSE: this order is additive to WO-NEWSTUDY1 and WO-NEWSTUDY2; not a replacement for either.
  DONE WHEN: return candidate register, depth/verification, applicability/limits, language search trace, and proposed next experiments (or explicit missing/blocked records) in one signed BUS return.

## Six seeds (discovery, not validated results)
Each independent publication or commentary counted once; original titles retained. No seed has been fully audited, independently replicated, or checked for duplication against every repository.

| ID | Original language and title | Source and discovery depth | Candidate fit |
|---|---|---|---|
| L1 | Japanese: LLMの生成テキストの真偽検証のための日本語言説分解データセットの構築と評価 (政野美和 et al., 2026) | https://www.anlp.jp/proceedings/annual_meeting/2026/pdf_dir/Q3-7.pdf — primary proceedings PDF indexed excerpt (SECTION/SNIPPET, full paper not audited); related truth judgment paper https://www.anlp.jp/proceedings/annual_meeting/2026/pdf_dir/Q4-19.pdf and earlier guideline paper https://clrd.ninjal.ac.jp/lrw/lrw2025/i1-2Cs.pdf (related, not three independent replications). | study-aperture, formula-audit, method-layer: claim segmentation, scope, language-dependent boundaries and annotator variation. |
| L2 | Chinese: 基于聚典数据开放平台的中文事实性幻觉基准测试研究 (汪琳, 刘寅春, 毛文涛, 2026) | https://doi.org/10.19619/j.issn.1007-1938.2026.00.012 ; https://cbyys.sppc.edu.cn/cn/article/doi/10.19619/j.issn.1007-1938.2026.00.012 — journal abstract; authors report 5,200 QA pairs and 33 models. Counts not rerun; release availability UNKNOWN. | study-aperture: native-language factuality benchmark, size/model/domain confounds; not identical to citation entailment. |
| L3 | Russian: Выпуклые многогранники с правильными гранями (В. А. Залгаллер, 1967) | https://www.mathnet.ru/php/archive.phtml?jrnid=znsl&option_lang=rus&paperid=1408&wshow=paper — original bibliographic record; proof not read. | explorative-math: historical classification, completeness and dimension boundary; check citation ancestry before treating as independent. |
| L4 | French: Les polyèdres inscriptibles à faces régulières (Guy Valette, 1969) | https://doi.org/10.3406/barb.1969.62477 ; https://www.persee.fr/doc/barb_0001-4141_1969_num_55_1_62477 — original article intro; full proof not checked. Explicitly references Zalgaller. | explorative-math: inscribability, regular-face constraints, precedence; not evidence of independent derivation by itself. |
| L5 | Portuguese: Desinformação e inteligência artificial: impacto das alucinações na utilização do ChatGPT para a área acadêmica (Lívia Inglesis Barcellos, João Pedro Albino, 2025) | https://doi.org/10.56238/sevened2025.038-069 ; https://sevenpubl.com.br/editora/pt_BR/article/view/8770 — publisher abstract, academic citation experiments reported; protocol and data not checked; related publication versions may duplicate. | study-aperture: citation fabrication test and cross-language comparison. |
| L6 | Spanish: Citas “zombis” y “fantasmas” en la IA – son diferentes y cómo se originan (Ernesto Spínak, 2026) | https://blog.scielo.org/es/2026/04/01/citas-zombis-y-fantasmas-en-la-ia-son-diferentes-y-como-se-originan/ — SciELO commentary excerpt, not primary empirical study. | study-aperture: propagation of citation contamination via indexing, humans and retrieval; mechanism hypothesis and pointers to source evidence. |

## Language search lanes
Continue searches in Japanese (日本語), Chinese (中文), Russian (русский), French (français), Portuguese (português), Spanish (español); intentionally extend to Arabic (العربية), Persian (فارسی), Turkish (Türkçe), Hindi (हिन्दी), and Indigenous languages/community-published academic or technical collections wherever publicly accessible and appropriate to the source community's access terms. This is an initial nonexclusive set, not a ranking or claim of representation; report the actual language/variety/script per record. Do not collapse all Indigenous languages to one linguistic category, infer restricted knowledge, or infer absence from poor index coverage. Preserve source-language terminology, notation, and relational structure; retain translation separately, with unresolved ambiguities and source-community attribution. Oral/underrepresented knowledge is not erased by a search for printed publications; this order is scoped to publicly accessible publication records, not a request to extract nonpublic knowledge.

Search examples (adapt, log exact queries): native-language equivalents of claim decomposition, evidence verification, citation fabrication, metacognition/self-report calibration, convex polytopes with regular faces, inscribed maximal volume, proof certificates, geometric-to-symbolic encoding, and physical measurement. Treat publication language and query language as separate sampling variables; do not count translations or versions as independent evidence, confuse author nationality with language, or treat English-only indexing as an absence test.

steps:
1. Verify each seed's title, date, authors, original language, source status, DOI or persistent ID; expected 6 rows, with MATCH/MISMATCH/UNKNOWN/BLOCKED per field and per-source read depth. Keep seed commentary distinct from empirical studies.
2. For each candidate, extract the testable claim and locate source passage + original terminology, translated/paraphrased claim, assumptions, methods, and limits; expected 6 provenance records, or explicit blocked fields. Use permitted short anchors, do not reproduce articles wholesale. Inspect shared citation/data ancestry.
3. Map against the four pinned target repositories, reading actual claims/rules and tests; expected candidate-by-repo applicability and delta, or NOT_APPLICABLE / NEED-MISSING. Run study-aperture checks if available; schema validity is not empirical support.
4. Search each named additional language lane: Arabic, Persian, Turkish, Hindi, and accessible Indigenous-language collections; also extend the six seed lanes. Stop in each lane after one relevant original-language publication or two documented distinct index/query attempts with NONE_FOUND/BLOCKED; do not infer absence. For Indigenous-language searches state which specific language or community collection was actually accessible. No invented translations, titles, sources, or fluency.
5. Propose one cross-language claim-decomposition experiment and one independent mathematical precedence/constraint audit; expected falsifiable protocol with comparators, language/translation controls, success/failure/VOID conditions, and what remains untested. Do not make implementation changes.

rules: Separate [C] source-backed at stated depth, [R] recomputed from inputs, [NC] not checked or sources conflict. Status OBSERVED/DERIVED/PROPOSED; independent source ancestry matters. Missing values MISSING/BLOCKED/UNKNOWN/NOT_APPLICABLE are not zero. Disagreement triage: welded term, level/unit/comparator, one event or many, read depth, surviving disagreement; preserve both. CC0 for newly authored work where authorized, not a blanket relicensing of source publications. No target changes, pushes or merges; BUS branch and signed return permitted, normal gates apply.
if missing: exact pinned file -> dispatch mirror -> quote cache -> NEED-MISSING with attempts. Never manufacture a result.
return: one signed BUS return file or ZIP at dispatch/returns/WO-LANGINTAKE1-<runner>/, runner/addressee/model/relay/authenticated and exact heads, source depths, steps expected/got, new, not checked, supersedes; sign every newly authored file. Report any actual HERS decision separately; no owner relay required for direct app route.
