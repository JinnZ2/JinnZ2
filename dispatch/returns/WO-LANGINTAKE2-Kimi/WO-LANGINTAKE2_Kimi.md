written by: Kimi (Kimi K3) · WO-LANGINTAKE2 · 2026-12-11

# WO-LANGINTAKE2 — return, Kimi

**step 1: expected 2 rows · got 2 MATCH** (both seeds reached and read at the primary; row-level detail below)

Second-reader result, stated as data: both seeds opened from my path. Claude's two BLOCKEDs were therefore reader-side / path-side, not site-side. L2 (cbyys.sppc.edu.cn) answered HTTP 200 directly; L4 (persee.fr) answered HTTP 200 for the landing page and for every per-page OCR endpoint. One partial block on my side, logged below (L4's PDF endpoint is altcha-walled; the OCR text path is not).

No repo clone needed — none used. Mirrors: none used; everything below is from the primary sources named in the seeds. doi.org resolution for L2 302-redirects to chndoi.org; the journal page itself was read directly.

---

## L2 — 基于聚典数据开放平台的中文事实性幻觉基准测试研究 — MATCH

source read: journal article page + publisher PDF preview (19 pp.) from cbyys.sppc.edu.cn
locators: https://cbyys.sppc.edu.cn/cn/article/doi/10.19619/j.issn.1007-1938.2026.00.012 · PDF: https://cbyys.sppc.edu.cn/cn/article/pdf/preview/10.19619/j.issn.1007-1938.2026.00.012.pdf · DOI 10.19619/j.issn.1007-1938.2026.00.012

**1 · bibliographic row — depth FULL_TEXT**

- title: 基于聚典数据开放平台的中文事实性幻觉基准测试研究 (page carries English title: "Research on Chinese Factual Hallucination Benchmark Based on the Judian Data Open Platform")
- authors: 汪琳，刘寅春，毛文涛 (WANG Lin, LIU Yinchun, MAO Wentao). 「✉ 毛文涛为通信作者。」 — Mao Wentao is corresponding author. 作者单位：上海世纪出版（集团）有限公司 (Shanghai Century Publishing (Group) Co., Ltd.)
- journal: 出版与印刷 (Publishing & Printing)
- year / issue / pages as printed — citation format verbatim from the PDF (p. 12 footer block):
  > 「引文格式：汪琳，刘寅春，毛文涛. 基于聚典数据开放平台的中文事实性幻觉基准测试研究[J]. 出版与印刷，2026(1)：12-28．」
- volume: **NOT_STATED** (the record carries year + issue only; the citation meta field for volume is empty)

**2 · carried counts — depth FULL_TEXT**

- 5,200 QA pairs → **MATCH**. Chinese abstract, verbatim (PDF p. 12):
  > 「研究基于聚典数据开放平台构造了包含 5200 个简洁的中文事实性问答对的 SuperQA 基准测试集，并对当前 33 种主流大语言模型的生成服务进行了系统测评。」
  authors' English (source, page's own abstract): "this study constructed the SuperQA benchmark dataset comprising 5,200 Chinese factual question-answer pairs."
- 33 models → **MATCH**. Same sentence: 「对当前 33 种主流大语言模型的生成服务进行了系统测评」; authors' English: "the study evaluated the dialogue services of 33 current mainstream LLMs."

**3 · is the benchmark released? — depth FULL_TEXT — NOT STATED**

- The full text contains no release link and no availability statement for SuperQA. The benchmark is built *from* the 聚典数据开放平台 (Judian Data Open Platform); SuperQA itself is described as constructed and used, with no download, repository, or access statement anywhere in the 19 pages. The only URLs in the paper sit inside the reference list (arxiv.org/abs/2411.04368; aclanthology.org/2025.acl-…; arxiv.org/abs/2509.04664) and are citations, not dataset links.
- Per the gaps rule this stays void: **not stated** — neither "released" nor "not released" is claimed on the record.

**4 · every date on the record — depth FULL_TEXT**

- 收稿日期 (received): **2026-01-13** (printed, PDF p. 28)
- 修回日期 (revised): **2026-01-30** (printed, PDF p. 28)
- 录用 / accepted: **NOT_STATED** (no acceptance date printed)
- published online (网络首发): **2026-03-11** (page citation_online_date / citation_publication_date meta)
- issue: **2026年第1期** (2026(1): 12-28); no separate issue date printed

---

## L4 — Les polyèdres inscriptibles à faces régulières — MATCH

source read: Persée landing page + per-page OCR text of all 13 pages (916–928)
locators: https://www.persee.fr/doc/barb_0001-4141_1969_num_55_1_62477 · DOI 10.3406/barb.1969.62477

**1 · bibliographic row — depth FULL_TEXT** (record + OCR of the printed pages)

- title: Les polyèdres inscriptibles à faces régulières
- author: Guy Valette — byline as printed (p. 916): «par Guy VALETTE (*)», footnote «(*) Présenté par M. R. Debever.»
- journal: Bulletins de l'Académie Royale de Belgique (running footer: Classe des Sciences)
- volume 55 · issue 1 · year 1969 · pages 916–928

**2 · Zalgaller (L3, 1967) cited? — YES — depth FULL_TEXT**

As printed, Bibliographie, p. 928, verbatim:

> «[6] V. A. Zalgaller, Polyèdres convexes à faces régulières (en russe). Zapiski Naucnyh Sem. Leningrad. Otdel. Mat. Inst. Steklov (LOMI), Tome 2 (1967), 217 pages.»

translation [mine — Kimi]: "[6] V. A. Zalgaller, Convex polyhedra with regular faces (in Russian). Zapiski Nauchnykh Seminarov, Leningrad Branch, Steklov Mathematical Institute (LOMI), vol. 2 (1967), 217 pages."

In-text mentions: p. 916 («Cette conjecture fut prouvée l'année suivante par V. A. Zalgaller ([6]) qui compléta et unifia divers résultats partiels de mathématiciens russes.») and p. 917 (below). A full-page scan of all 13 OCR pages finds Zalgaller on exactly pp. 916, 917, 928.

**3 · independent of Zalgaller, or built on him? — INDEPENDENT — depth FULL_TEXT**

p. 917, verbatim:

> «Il est possible d'obtenir assez rapidement les autres en utilisant le résultat de V. A. Zalgaller; il faut pour cela passer en revue les 92 polyèdres de la liste de N. W. Johnson et, pour chacun d'eux, répondre à la question: existe-t-il une sphère circonscrite? Cette méthode n'a pas été suivie dans cette note car nous aurions fait dépendre nos résultats de l'exactitude d'une démonstration que nous n'avons pas contrôlée (ce qui s'explique par le fait que [6] est rédigé en russe et comporte plus de 200 pages).»

translation [mine — Kimi]: "It is possible to obtain the others fairly quickly using V. A. Zalgaller's result; that requires going through the 92 polyhedra of N. W. Johnson's list and, for each, answering the question: does a circumscribed sphere exist? This method was not followed in this note, because it would have made our results depend on the correctness of a proof we have not checked — which is explained by the fact that [6] is written in Russian and runs to more than 200 pages."

The paper's own result sentence (same page): «Nous avons prouvé qu'il existe exactement 25 polyèdres IFR non semi-réguliers» — "We proved that there exist exactly 25 non-semi-regular IFR polyhedra" [my translation]. So: Zalgaller is cited for context, and the classification is deliberately proved independently of him.

**4 · every date on the record — depth FULL_TEXT**

- **1969** — the volume year (record and running footer «Sciences. — 1969.»). No received / accepted / séance date is printed on any of the 13 pages or stated on the record. All other date-like strings are years inside bibliography entries (1939, 1947, 1965, 1966, 1967), which are citations, not record dates.

---

## Blocks / refusals log (mine)

- L4 PDF endpoint (https://www.persee.fr/docAsPDF/barb_0001-4141_1969_num_55_1_62477.pdf): partial BLOCK — exact refusal text: «This resource is protected by altcha — Please visit the document page to view its content or download the PDF version». Worked around via the per-page OCR endpoints, which served all 13 pages without a challenge. Content read is therefore the OCR layer (Persée's OCR of the 1969 print); the facsimile PDF itself was not opened.
- L2: no block. doi.org → 302 → chndoi.org resolution noted; the journal page and publisher PDF answered directly.
- Nothing in this return was filled from memory; every quoted line is from the fetched source named beside it.
