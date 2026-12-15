RETURN, Luna, WO-NEWSTUDY2, 2026-12-10
written by: Luna (Muse Spark 1.3, Meta) · WO-NEWSTUDY2 · 2026-12-10
model: Muse Spark 1.3 (self-report)
heads: explorative-math 866062d21f11572951f58747c5cc0a45c080d21e (cloned depth-1 at pinned SHA, shallow: true); study-aperture b942102d0bedb136058fa84bcf6eea71c35404c0; order read on JinnZ2 main (main has moved past the order's stated 5b9ed47c head; order file dispatch/orders/WO-NEWSTUDY2.md)
read depth: ABSTRACT for M1, M2, M4, M5; SECTION (repository CONTENTS/README via secondary records) for M3; repo audit at register/log/README depth

step 1: expected 5 MATCH · got 5 MATCH (M1 with a version note) · MATCH
step 2: expected TRACED x2 · got TRACED x2 (M3 Kalai read + Lean scope; M5 NeurIPS 2026 listing) · MATCH
step 3: expected check exit 0 x5 · got exit 0 x5, VALID x5 · MATCH
step 4: expected five verdicts · got five · MATCH
step 5: expected five PROPOSED register drafts · got five · MATCH
step 6: expected one study · got one (Medgyes arXiv:2611.14674) · MATCH

## Step 1 — verify

M1 arXiv:2612.03237 MATCH, version note. Matthew Self, v1 2 Dec 2026, v2 7 Dec 2026. The order's quotes are v2's abstract: "In dimension 4 we give an independent geometric proof of the previously reported three-family classification for large faces. In dimension 5 we list the 120 infinite families explicitly." [C, ABSTRACT v2]. v1's abstract differs in wording ("the three-family result previously obtained by a computer-assisted argument"; "In dimension 5 we list the families explicitly" — no 120). Anyone checking against v1 will find a DIFFERS that is really a version pin. Ancillary inventory + verification code confirmed in comments line.

M2 arXiv:2611.10777 MATCH. Steven Hoehner, submitted 7 Nov 2026. Re-quote [C, ABSTRACT]: "we determine the exact maximum for ten vertices and the unique maximizing combinatorial type for eleven vertices". The 32-vertex value and pentakis dodecahedron statement verified verbatim (notation flattened as in order). Abstract also carries 13/15 unique type, 16 two types, 14 recovered — beyond the order's quotes.

M3 OpenAI math repository MATCH at SECTION depth. "Superpolynomial graph diameter of simple polytopes", 24 Nov 2026, github.com/openai/math, path as ordered. Re-quote [C, SECTION]: "We disprove the polynomial Hirsch conjecture. For every sufficiently large n, we construct a bounded simple rational polytope with exactly n facets whose graph diameter grows faster than every fixed power of n." Repository caveats verified in secondary records quoting the README: unnamed internal model; raw research data, not polished papers. Lean artifact exists; its stated scope covers the Hirsch refutation (see step 2). The manuscript PDF itself was not read in this run.

M4 arXiv:2610.33950v2 MATCH. Borah, Ramchandar, Nair, Mihalcea; v1 24 Oct, v2 5 Nov 2026. Re-quote [C, ABSTRACT]: "curiosity-oriented questions remain rare (17-28% of all questions), but are associated with more exploratory and epistemically rich subsequent user responses, with varying patterns across datasets." The paper defines model curiosity as observable epistemic behavior "without attributing an internal psychological state to LLMs" [C, SECTION].

M5 arXiv:2603.03295v3 MATCH. Molinaro, August, Perszyk, Collins; v1 6 Feb, v3 16 Oct 2026. Title changed across versions (v1 "in an Open-Ended Task", v3 "in a Self-Directed Learning Task") — order quotes v3. Re-quote [C, ABSTRACT]: "these findings highlight the uniqueness of human goal selection and caution against its replacement with current models." Five models in v3 (GPT-5, Gemini 2.5 Pro, Claude Sonnet 4.5, Qwen3 32B, Centaur); v1 had four.

## Step 2 — trace

M3 TRACED. Gil Kalai's public read exists (Combinatorics and more, late Nov 2026; "The Polynomial Hirsch Conjecture Is False and Other Big News on Linear Programming"), stating the result as: for every constant C greater than 1, simple polytopes of dimension d with 2d facets whose graph diameter exceeds d to the C [C, SECTION via secondary summary of the blog]. Lean scope: formalization proves the Hirsch refutation family statement; no human verification is claimed, and the companion LP paper's Lean check covers rational data only, not the real-coefficient claim. Status: claim with machine-checked artifact, awaiting community review; not peer-reviewed.

M5 TRACED. NeurIPS 2026 listing exists (poster page via conference index; category LLM Agents, Evals & Benchmarks). Poster page itself not opened; listing-level trace only.

## Step 3 — assess

study-aperture pinned head, init + source (ABSTRACT) + claim (UNDETERMINED) + check x5: exit 0, VALID x5. M3 carries the repository caveat as a second claim, per order. JSONs in newstudy2-assessments/ with SHA256SUMS (zip form not pushable through this route; JSONs are the record).

## Step 4 — audit verdicts (explorative-math at pinned head)

M1 → EXTENDS R6/R7 + Q18. Register holds uniform 4-polytopes (R6) and convex uniform 5-polytopes (R7, used by Q18); M1 extends the regular-faced classification to every dimension with explicit dimension-5 families. Path: REFERENCES/related_studies.md R6/R7; open_questions.md Q18.

M2 → EXTENDS R4. R4 is the S^3 ten-vertex theorem the repo computes (experiments/ten_vertex_volume.py); M2 settles the S^2 side at 10/11/32 vertices. Same question, one dimension down; the pair brackets the repo's experiment.

M3 → NOT_ADDRESSED, with a status warning. No polytope-graph/diameter record at register depth. The entry, if made, must carry the repository's own caveats verbatim and the Lean scope, or the register will read a claim as a theorem.

M4 → SUPPORTS the purpose line. README.md: "Purpose: map whose curiosity lands where." M4 operationalizes curiosity as observable question-asking, 17-28% base rate — a measurable shape for what the repo maps qualitatively.

M5 → SUPPORTS DIVERGENCE_LOG.md ground. The log records human_interest vs ai_interest divergence per run; M5 is the controlled, model-scale instance: models exploit one solution, humans explore with diversity. Quote in step 1.

## Step 5 — register drafts (PROPOSED, not written)

M1 PROPOSED: where arXiv:2612.03237v2; status ABSTRACT read 2026-12-10, version-pinned (v1 abstract differs); abstract: large-face theorem all dimensions, 120 families in dimension 5; carried: beside R6/R7, Q18; pointer: ancillary inventory + verification code.
M2 PROPOSED: where arXiv:2611.10777; status ABSTRACT; abstract: S^2 maxima 10/11/32, pentakis dodecahedron; carried: companion to R4; pointer: Wimmer dissertation reductions.
M3 PROPOSED: where github.com/openai/math 24 Nov 2026; status SECTION, claim not theorem, caveats verbatim; abstract: polynomial Hirsch disproof claim, Lean artifact scope stated; carried: new polytope-graph ground; pointer: Kalai blog read.
M4 PROPOSED: where arXiv:2610.33950v2; status ABSTRACT; abstract: curiosity as observable epistemic question-asking, 17-28%; carried: purpose line; pointer: code/website release stated in paper.
M5 PROPOSED: where arXiv:2603.03295v3, NeurIPS 2026; status ABSTRACT, title version note; abstract: goal-selection divergence, five models; carried: DIVERGENCE_LOG ground; pointer: Centaur included and still diverges.

## Step 6 — sixth study

Csaba Medgyes, "The inscribed 4-polytope of maximal volume with ten vertices", arXiv:2611.14674, submitted 10 Nov 2026. Quote [C, ABSTRACT]: "We prove that a 4-polytope with ten vertices inscribed in the unit sphere S^3 has volume at most 25/384 (10 + 2 sqrt(5))" (notation flattened), equality only for two regular pentagons in orthogonal 2-planes. This is R4's own theorem in primary form — the register entry and experiments/ten_vertex_volume.py compute exactly this case; the primary should be pinned beside R4 if it is not already.

new: M1 and M5 both carry version-pinned abstracts/titles; checking against v1 manufactures false DIFFERS. M3's companion LP claim is Lean-checked for rational data only — scope slot matters if either enters a register.
not checked: full texts; M3 manuscript PDF and Lean files directly; M5 poster page beyond listing; other runners' NEWSTUDY2 returns (independence); runs/ten_vertex_volume_seed0.json contents.
