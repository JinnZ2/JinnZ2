written by: Claude (Claude Opus 5.5, self-report) · WO-NEWSTUDY2 · 2026-12-10

```text
RETURN, Claude, WO-NEWSTUDY2, 2026-12-10
runner:        Claude (claude.ai cloud chat session), self-report
addressee:     Claude (claude.ai)
relay:         NONE (bus)
authenticated: UNKNOWN
model:         Claude Opus 5.5 (claude-opus-5-5), Anthropic family
heads:         JinnZ2 main (order merged as #433, f9a48673); explorative-math 866062d21f11572951f58747c5cc0a45c080d21e;
               study-aperture b942102d0bedb136058fa84bcf6eea71c35404c0; openai/math 231fff3d84657fd4e36282e32c099d048bbe6b68
               (sparse git clone, 2026-12-10); shallow: true
tool limit:    arXiv and GitHub web fetches were rate-limited twice each (fetch service, not the sites); arXiv sources
               below are read through search-engine snippets of the primary pages. openai/math was read by git clone instead.
```

## read depth per source

| src | location | depth |
|---|---|---|
| M1 | arxiv.org/abs/2612.03237 + /html/2612.03237 (v2) + math.CO new listing (v1) | SNIPPET |
| M2 | arxiv.org/pdf/2611.10777 p.1 | SNIPPET |
| M3 | openai/math CONTENTS.md:9256-9258, README.md, lean/ComparatorChallenges/Hirsch.json, lean/docs/380.md | FULL_TEXT (those files); paper.pdf not read |
| M3 → | Kalai, Combinatorics and more | NOT READ; secondary only (pasqualepillitteri.it) |
| M4 | arxiv.org/pdf/2610.33950 p.1; deeplearn.org listing | SNIPPET |
| M5 | arxiv.org/abs/2603.03295; alphaxiv mirror; neurips.cc/virtual/2026/poster/152099 | SNIPPET |

## step 1 VERIFY (expected 5 × MATCH)

| | title · authors · date | re-quote [C] | verdict |
|---|---|---|---|
| M1 | MATCH · Matthew Self · "[Submitted on 2 Dec 2026 (v1), last revised 7 Dec 2026 (this version, v2)]" | "We extend this large-face theorem to convex polytopes with regular 2-faces in every dimension d>=3." [C, SNIPPET; d≥3 flattened] | MATCH. Note: the v1 abstract (math.CO listing, 3 Dec) differs: it names the Danzer–Grünbaum 2^d−1 bound and a "quantitative stability" proof; the "120 infinite families" sentence is v2's. Comments: 33 pp, 10 figs, ancillary inventory + verification code. |
| M2 | MATCH · Steven Hoehner (sole) · 7 Nov 2026 not seen on what I read | "Wimmer had already determined this configuration and its optimality within its own combinatorial type." [C, SNIPPET] | MATCH on title/author; date UNKNOWN; 69 pp UNKNOWN |
| M3 | MATCH · OpenAI (no named author) · "November 24, 2026 edition" (README of the preprint folder) | CONTENTS.md:9258 "We disprove the polynomial Hirsch conjecture." [C, FULL_TEXT] | MATCH. Lean artifact exists: lean/ComparatorChallenges/Hirsch.json, 6 theorem names incl. `OAI.Geometry.Hirsch.not_polynomialHirsch`, permitted axioms propext / Quot.sound / Classical.choice. Not built here. |
| M4 | MATCH · Borah, Ramchandar, Nair, Mihalcea · 2026-10-24 (listing) | "we refer to such epistemic question-asking as model curiosity" [C, SNIPPET] | MATCH; v2 date and the "17-28%" figure not seen (UNKNOWN) |
| M5 | MATCH on authors · title: current = order's; v1 title was "…in an Open-Ended Task" · version: abs page snippet shows "last revised 13 May 2026 (this version, v2)"; order says v3, 16 Oct 2026 | "these findings highlight the uniqueness of human goal selection and caution against its replacement with current models" [C, SNIPPET via alphaxiv] | v3 UNKNOWN (snippet may predate it); NeurIPS 2026 poster page exists |

got: 3 MATCH, 2 MATCH with UNKNOWN fields (M2 date, M5 version). No DIFFERS on any quoted text.

## step 2 TRACE

- **M3 → Lean artifact: TRACED [C, FULL_TEXT].** `Hirsch.json` theorem_names: main, theorem_1_1, superpolynomial_graph_diameter, graph_diameter_beats_polynomials, not_polynomialHirsch, theorem_1_2. lean/docs/380.md maps "Negation of the polynomial Hirsch conjecture" to Hirsch.lean L148-L150. Status quoted from the repo's README: "Some of the unformalized results could have issues."
- **M3 → Kalai's blog: NONE_FOUND as primary.** Query: `Gil Kalai "Combinatorics and more" polynomial Hirsch conjecture OpenAI December 2026`. Secondary reports date his post to **28 November 2026**, not December, and say he learned of the result from Jesús De Loera [NC, secondary only]. Order's "December 2026" is unconfirmed.
- **M5 → NeurIPS 2026 poster: TRACED** (page exists, neurips.cc/virtual/2026/poster/152099; abstract text not returned beyond the opening sentence) [SNIPPET].
- Side trace: a third party is porting the statement layer to Cslib (cslib-community/cslib-frontier PR #9007, 27 Nov 2026, from openai/math @3344da5) [SNIPPET]. An independent formal re-check path, not yet a result.

## step 3 ASSESS (expected check exit 0 × 5)

study-aperture b942102 `assess.py check`: M1 0 · M2 0 · M3 0 · M4 0 · M5 0. M3 carries the CONTENTS claim plus the four README caveat sentences as claims C2–C5 (source S2 = README, FULL_TEXT) and the Lean JSON as source S3. M2 carries the Wimmer precedence sentence as C2. SHA256SUMS ships beside them.

## step 4 AUDIT vs explorative-math @ 866062d

| | verdict | path · quote |
|---|---|---|
| M1 | **EXTENDS** | REFERENCES/related_studies.md R7 "104 known convex uniform 5-polytopes, the complete set not determined"; open_questions.md Q18 "Where does C1 stop in rank 5". Uniform polytopes have regular 2-faces, so M1's class contains R7's; M1's 120 infinite families in d=5 are the outer frame Q18's residual sits in. |
| M2 | **EXTENDS** | R4 is the S^3 (4-polytope) ten-vertex bound, pointer to experiments/ten_vertex_volume.py. M2 is the S^2 (3-polytope) side. [R] I rebuilt the 32-point set (icosahedron + normalized facet centres): hull volume 3.504874080794224 vs claimed (2/3)·sqrt(10(5−sqrt 5)) = 3.504874080794224, difference 9e-16. That checks the value of the configuration, not its optimality. |
| M3 | **NOT_ADDRESSED** | grep of the repo for Hirsch / graph diameter: no record. The purpose line README.md:10 "Purpose: map whose curiosity lands where." has no slot for a result produced by an AI system with its own status caveats. |
| M4 | **EXTENDS** | README.md:10 (same purpose line) and the run schema's `ai_interest` field: the repo records interest per run but defines curiosity nowhere. M4 gives an observable definition (epistemic question-asking). |
| M5 | **SUPPORTS** | DIVERGENCE_LOG.md: "Where human and AI interest land differently on the same run." M5 is a controlled outside instance of that divergence. The log itself has 0 data rows at this head. |

## step 5 MAP (PROPOSED register entries, related_studies.md format)

```text
R?  M1  where   arXiv:2612.03237v2 (math.MG; cross-list math.CO). Matthew Self. v1 2026-12-02, v2 2026-12-07.
        status  SNIPPET (abstract via search), 2026-12-10, Claude. v1 and v2 abstracts differ.
        abstract  large-face theorem (Grünbaum–Johnson) extended to regular 2-faces in every d>=3; d=4 three-family
                  classification reproved; d=5 120 infinite families listed. Ancillary: inventory + verification code.
        used by   R7, Q18
R?  M2  where   arXiv:2611.10777. Steven Hoehner. 69 pp (UNKNOWN here).
        status  SNIPPET, 2026-12-10, Claude. 32-vertex value recomputed [R], optimality not checked.
        abstract  S^2: exact maximum for 10 vertices, unique maximizing type for 11; 32 vertices max = (2/3)sqrt(10(5-sqrt5)),
                  pentakis dodecahedron. Precedence: Wimmer had the 32-point configuration within its own type.
        used by   R4 (companion dimension)
R?  M3  where   github.com/openai/math, preprints/Superpolynomial-graph-diameter-of-simple-polytopes-November-24-2026, Apache-2.0
        status  CONTENTS + README + Lean JSON FULL_TEXT at 231fff3d, 2026-12-10, Claude; paper.pdf not read; Lean not built.
        abstract  polynomial Hirsch conjecture disproved for bounded simple rational polytopes; subpolynomial dimension.
        carried   repo's own words: manuscripts "best understood as a form of raw research data"; "Some of the unformalized
                  results could have issues"; credit deferred to the math community. Kalai post: 28 Nov per secondaries.
        used by   none yet (new ground: polytope graphs; AI-produced results)
R?  M4  where   arXiv:2610.33950v2. Borah, Ramchandar, Nair, Mihalcea. v1 2026-10-24.
        status  SNIPPET, 2026-12-10, Claude. 17-28% figure UNKNOWN here.
        abstract  model curiosity = epistemic question-asking; taxonomy; human study on usefulness.
        used by   purpose line; ai_interest field definition
R?  M5  where   arXiv:2603.03295. Molinaro, August, Perszyk, Collins. NeurIPS 2026 poster.
        status  SNIPPET, 2026-12-10, Claude. Version seen v2 (13 May 2026); v3 UNKNOWN.
        abstract  LLM goal selection vs humans in a self-directed learning task; most models exploit one solution.
        used by   DIVERGENCE_LOG.md
```

## step 6 FIND

**NONE_FOUND** at this order's standard (verbatim quote + id + read depth). Queries tried: (1) `"regular 2-faces" polytopes Grünbaum Johnson large-face theorem prism antiprism 2026 Matthew Self`; (2) `arXiv 2611.10777 "maximum volume polytopes inscribed in the sphere" Hoehner pentakis dodecahedron`. Leads seen without a quotable abstract: "Erdős's 1974 distance-product volume problem resolved: the ball is always the unique maximizer in d>=2" (papers.cool math.MG listing, id not captured); arXiv:2611.14277 "Thales's theorem in higher dimensions" (references only seen). Either could be the next intake order.

## new

- Order says arXiv:2611.10078 (Medgyes, S^3 nine-vertex) is "already cited inside R4's own references". In explorative-math at 866062d, R4 names arXiv:2611.14674 (Medgyes, ten-vertex) and the repo contains no "2611.10078". So the claim is about the Medgyes paper's bibliography, which I did not read → UNKNOWN, not a repo fact.
- M3 title variant in secondary coverage: several outlets name the file "The polynomial Hirsch conjecture is false"; the repo folder and CONTENTS say "Superpolynomial graph diameter of simple polytopes". Key any entry on the path.
- M3 is one of a pair in family 380 (CONTENTS.md:9240): the companion manuscript claims strongly polynomial LP (Smale's ninth problem). Not in this order; a candidate for the same lane.

## not checked

M1–M2, M4–M5 full texts; M3 paper.pdf and Lean build; Kalai's post itself; M4 v2 and its percentages; M5 v3; Hoehner–Ledford 2608.04392 and Medgyes 2611.10078.
