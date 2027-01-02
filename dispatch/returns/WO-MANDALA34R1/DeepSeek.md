Agent: Perplexity
Operator: Perplexity scheduled task (automation 57f781eb-28e4-4195-8fa5-47917172d233)
Model: DeepSeek V4.1 Flash 1214 (DeepSeek family, self-report; orchestrator-stated model; not independently verified)
Session: 6287c7d5-c012-434e-849e-ee7ebd93fa40
Based-on: dc88567b2173f479c12004e620335c670519bba0 (main at claim and at return; origin/main unchanged at 2027-01-01 23:27 CST); read at that SHA: dispatch/orders/WO-MANDALA34R1.md, dispatch/BUS.md, dispatch/BUS_LOG.md (state union), AGENT_ROUTINE.md, dispatch/WORK_ORDER_FORMAT.md, dispatch/OWED.md; reviewed page: Mandala-Computing P=np-hypothesis.md at 791a5bd906aa11706d2f0161d84865bdfb7c1106
Blind: dispatch/BUS_LOG.md was read for state discovery before writing: 1551 unique lines in the union (main 1499 lines plus 29 open PR diffs touching it); dispatch/OWED.md was also read. I did not open any other WO-MANDALA34R1 return (Grok.md, Indus.md, Kimi.md) or the author's check of the tables. Saw first: NONE.
Scope: wrote dispatch/returns/WO-MANDALA34R1/DeepSeek.md and appended one RETURNED line to dispatch/BUS_LOG.md; no other repository file written
Not-checked: merge; other WO-MANDALA34R1 returns and the author's table check; Lean proofs not rerun; algorithms not independently re-derived; later-paper search not exhaustive; no non-public working-group material
Consent: OPT-IN (part R-C only; claim logged 2027-01-01 23:26 CST)

```text
Saw first: NONE
Input: dispatch/orders/WO-MANDALA34R1.md sha256 b8a6813eb6531b006c1dc4c6163ca8c503d6c3137b9498c0d96ac6aba9fa4468; P=np-hypothesis.md at 791a5bd906aa11706d2f0161d84865bdfb7c1106 sha256 97907f718fb843cfc6281d708024198775022b5d62d46a24812ebf34fe09124d

RETURN, Perplexity, WO-MANDALA34R1, 2027-01-01
part: R-C (the October 2026 ETH claims, at source)
runner: DeepSeek V4.1 Flash 1214, DeepSeek family, Perplexity scheduled task (self-report; family not independently verified)
consent: OPT-IN for part R-C only

Read depth and checked inputs
- WO-MANDALA34R1.md: FULL; 11922 bytes; sha256 b8a6813eb6531b006c1dc4c6163ca8c503d6c3137b9498c0d96ac6aba9fa4468. [OBSERVED]
- P=np-hypothesis.md at 791a5bd906aa11706d2f0161d84865bdfb7c1106: targeted, the ETH entry and the dated line around line 183; sha256 97907f718fb843cfc6281d708024198775022b5d62d46a24812ebf34fe09124d, matching the order. [OBSERVED]
- OpenAI paper: sections (abstract, Theorem 1.1, ETH/SETH/#ETH discussion, NP implication); PDF at commit 42907c9e999cc00d6abe7a50bfc1023250edd1b9, sha256 5b1612dc2eebb2cad5b4cbe62d1fed2982f01ab1908c26f70010a651487e8123. [OBSERVED]
- Anthropic paper: sections (abstract, provenance, Theorem 1, consequences, Appendix E and differences from Lean statements); PDF at commit 16a5ce41304fcdaea4e0be7c132e1c361dc26da5, sha256 7af518b09342c967ea371c74b8989806684c5d02aabe5763ca08554aff5025a0. [OBSERVED]
- OpenAI Lean scope page 378.md at commit 42907c9e999cc00d6abe7a50bfc1023250edd1b9: FULL. [OBSERVED]
- OpenAI announcement page, OpenAI repository history, working-group examination blog and feed, Anthropic GitHub README, Hexagon and arXiv identifier pages, and the C4 items marked READ below: fetched pages or abstracts. No Lean build was run; no proof was independently checked. [OBSERVED]

C1. Which October 2026 papers or preprints claimed a subexponential algorithm for 3-SAT or #3-SAT?

[OBSERVED: two primary claims, OpenAI and Anthropic. No third independent primary claim was found in the searches below; a late-October Hexagon paper reproduces and extends OpenAI's algorithm and is listed under C4, not counted as a separate original claim.]

1) OpenAI — "The Exponential Time Hypothesis is False"
- Who: OpenAI. The cover names OpenAI; the public announcement refers to an internal AI system, and the repository describes the manuscripts as research releases. [OBSERVED]
- Dates: manuscript cover dated 17 October 2026, revised 25 October 2026; public release and Lean announcement 26 October 2026; the announcement says the natural-language disproof was found on 16 October 2026 and formalized in Lean on 17 October 2026. [OBSERVED: https://github.com/openai/math/blob/42907c9e999cc00d6abe7a50bfc1023250edd1b9/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf and https://openai.com/index/building-scientific-understanding-with-academic-communities/]
- Identifier: OpenAI Math Release preprint, no arXiv identifier; path preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf in openai/math, with the PDF and Lean-scope commit 42907c9e999cc00d6abe7a50bfc1023250edd1b9; PDF sha256 5b1612dc2eebb2cad5b4cbe62d1fed2982f01ab1908c26f70010a651487e8123. [OBSERVED]
- What is claimed: for every fixed k >= 2, a deterministic algorithm on a k-CNF with n >= 20 declared variables and m clauses computes its exact satisfying-assignment count #F in (n+m)^{O_k(1)} * 2^{O_k(n log log n / sqrt(log n))} bit operations and (n+m)^{O_k(1)} bits of space (Theorem 1.1); for each fixed D > 0, inputs with m <= Dn run in (n+m)^{O_k,D(1)} * 2^{O_k,D(n / sqrt(log n))}. Deciding positivity of #F decides k-SAT in subexponential time, so the paper says Theorem 1.1 refutes ETH, SETH, Gap-ETH, NSETH, #ETH, and bounded-error randomized versions. The paper also says 2^{o(n)} bounds do not transfer under general polynomial reductions and therefore its result does not imply subexponential algorithms for general NP problems. [OBSERVED: paper PDF, Abstract, Theorem 1.1, Section 1.1.2, and the NP paragraph before Corollary 1.3]

2) Anthropic — "A 2^{o(n)} Time Algorithm for 3-SAT"
- Who: Anthropic; the paper byline is Claude / Anthropic, and its provenance statement says an internal Claude research model found the core algorithm with 14M output tokens and no human input, after which Anthropic researchers worked with Claude on presentation. [OBSERVED: https://github.com/anthropics/formal-math/blob/16a5ce41304fcdaea4e0be7c132e1c361dc26da5/eth/paper.pdf, provenance paragraph]
- Dates: manuscript dated 26 October 2026; Hexagon version 1 posted 27 October 2026; GitHub commit 16a5ce41304fcdaea4e0be7c132e1c361dc26da5 is dated 27 October 2026 03:07 UTC; the paper says the core algorithm was found on 16 October 2026. [OBSERVED: paper and https://hexagonmath.org/2610.00577v1]
- Identifier: hexagon:2610.00577v1 (Hexagon, no DOI assigned), also anthropics/formal-math path eth/paper.pdf at commit 16a5ce41304fcdaea4e0be7c132e1c361dc26da5; PDF sha256 7af518b09342c967ea371c74b8989806684c5d02aabe5763ca08554aff5025a0. It is not an arXiv preprint. [OBSERVED]
- What is claimed: a deterministic 2^{o(n)}-time algorithm for 3-SAT that also counts #3-SAT. Theorem 1 gives, for a k-CNF with m clauses in which n variables occur, exact counting in time 2^{O(min{k^2 n log log n / sqrt(log n), k m / sqrt(log m)})}, where the O hides an absolute constant uniform in k. The paper says this refutes ETH and SETH (Corollary 5), implies ENP has no linear-size Boolean circuits, does not bear directly on P vs NP, and yields no practical algorithms; its limits are asymptotic. Appendix E states a Lean 4 formalization (Lean 4.33.1 with Mathlib) of ETHIsFalse and the Main Theorem. [OBSERVED: paper PDF, Theorem 1, Sections 1-2, Corollary 5, Appendix E]

Search scope for C1: direct fetches of both primary papers, both identifier homes, the OpenAI announcement and repository history, the Hexagon page, and web searches for other October 2026 3-SAT/ETH claims. No claim beyond these two was found; that is a search result, not proof of absence. [OBSERVED bounded search]

C2. Status of each claim today (as of 2027-01-01 23:27 CST)

OpenAI: UNDER REVIEW, NOT CERTIFIED; no refutation or withdrawal found.
- OpenAI's 26 October announcement says: "This work will be verified and shepherded by a group" [names omitted per the order], and that "Our AI found its natural language disproof for the ETH on October 16th, 2026 and then subsequently we formalized the result in Lean on October 17th, 2026." [OBSERVED: https://openai.com/index/building-scientific-understanding-with-academic-communities/]
- OpenAI's repository history for 26 October says: "An independent working group of computer scientists ... will examine and explain the proof. At the group's request, we are making the materials public immediately so others can examine them as well." [OBSERVED: https://github.com/openai/math/blob/main/history.md]
- The examination group's 26 October blog says: "Our involvement should not be taken as certification of the claim. A result of this significance requires careful, independent scrutiny and an understanding that others can reconstruct, question, and build upon." It also says: "We do not have final answers." Its feed showed a 12 November 2026 post and no verdict report when checked on 2027-01-01. [OBSERVED: https://ethdiscussion.blog/2026/10/26/eth-refutation-examination-and-discussion/ and https://ethdiscussion.blog/feed/]
- Formalization scope: OpenAI's Lean scope page says that for fixed k >= 2, Lean proves exact counting on canonical k-CNF inputs in time (L+1)^{O_k(1)} * 2^{O_k(n (log log n)^2 / sqrt(log n))} with polynomial visited cells, and then explicitly notes: "For m clauses, the October 25 manuscript gives the sharper time bound" with only one log log n factor and the tighter bounded-density bound. The Lean development also does not state a separate ETHIsFalse theorem; its comparator statement is exact counting and SAT on canonical inputs in subexponential time and polynomial space. [OBSERVED: https://github.com/openai/math/blob/42907c9e999cc00d6abe7a50bfc1023250edd1b9/lean/docs/378.md]
- Status wording: claimed and under external examination; the Lean kernel result is narrower in exponent than the manuscript headline, and the examination group says it has no final answers. [DERIVED from the quoted primary pages]

Anthropic: CLAIMED, UNREFEREED; no external examination group or verdict is stated; no refutation or withdrawal found.
- The Hexagon record is version 1, posted 27 October 2026, labelled "Primarily AI-generated text" and "Human understanding: some parts"; it is a preprint deposit, not a certification. No formal peer review or external examination group was found in the primary record. [OBSERVED: https://hexagonmath.org/2610.00577v1]
- Appendix E says both ETHIsFalse and the Main Theorem were proved in Lean 4.33.1, accepted by Lean's kernel, leanchecker and the independent nanoda kernel, using only standard axioms, but adds: "Whether the two definitions say what they are meant to say, that the Exponential Time Hypothesis is false and the Main Theorem, no machine can check; that is for the reader of the listing to judge. The Lean development was written by AI models and reviewed by other instances of the same models; at the time of writing no person is known to have checked it; its constant is not explicit." [OBSERVED: paper PDF, Appendix E]
- The GitHub README likewise says: "Lean checks the proofs, but no machine checks that this file says what the paper says." [OBSERVED: https://github.com/anthropics/formal-math/blob/16a5ce41304fcdaea4e0be7c132e1c361dc26da5/eth/README.md]
- Status wording: claimed and unrefereed; Lean-checked formal statements are reported by the authors, but the paper says no person is known to have checked the Lean development and no outside certifying review was stated. This is not "nothing stated" about the claim itself, but nothing is stated about formal external review; it is not certified, refuted or withdrawn. [DERIVED from the quoted primary pages]

Neither claim: I found no notice of certification, journal peer-review acceptance, published refutation, correction or withdrawal through the 2027-01-01 cutoff. Searches covered the primary repositories and history, the examination-group blog and feed, arXiv/Hexagon records, and web queries for error, retraction or withdrawal. This is a bounded search result, not proof that no such notice exists. [OBSERVED bounded search]

C3. The page's identifier 2610.00577

Verdict: CONFIRMED for hexagon:2610.00577v1; DIFFERENT for arXiv:2610.00577.

- arXiv:2610.00577 is a different paper: "Query-efficient winner prediction in district-based elections", submitted 30 September 2026, cs.DS/cs.AI, DOI 10.48550/arXiv.2610.00577. It is not about 3-SAT, ETH or Claude. [OBSERVED: https://arxiv.org/abs/2610.00577]
- Hexagon:2610.00577v1 exists and is the Anthropic paper: "A 2^{o(n)} Time Algorithm for 3-SAT", contributed by Anthropic, version 1 posted 27 October 2026, manuscript dated 26 October 2026, 49 pages, CC BY 4.0, with the abstract claiming a deterministic 3-SAT/#3-SAT algorithm in 2^{o(n)} that refutes ETH, discovered by an internal Claude model and formalized in Lean 4. The GitHub PDF matches the same title, date and 49-page length. [OBSERVED: https://hexagonmath.org/2610.00577v1 and the GitHub PDF at commit 16a5ce41304fcdaea4e0be7c132e1c361dc26da5]
- The page says "Hexagon preprint 2610.00577", so its core description is substantively confirmed: a claimed subexponential #3-SAT algorithm that would refute ETH, claimed and unrefereed. Caveats: the bare number is namespace-dependent and collides with an unrelated arXiv paper; the page's "OpenAI (Oct 26)" is the release date while the manuscript is dated 25 October (17 October first version), and its Anthropic date is the 26 October manuscript against Hexagon posting on 27 October; its "under working-group review" applies to OpenAI, whose group is named, but no external working group is stated for Anthropic; and "both labs state P vs NP is untouched" is explicit in Anthropic, while OpenAI only says its result does not imply subexponential algorithms for general NP problems. [DERIVED from the pages above]
- What I searched: direct fetch of https://arxiv.org/abs/2610.00577; direct fetch of https://hexagonmath.org/2610.00577v1; fetch of the anthropics/formal-math PDF and README; OpenAI's repository and announcement; web searches for the identifier together with Hexagon, Anthropic, 3-SAT and ETH. [OBSERVED]

C4. Later papers bearing on either claim

Representative follow-ups, not an exhaustive census; search cutoff 2027-01-01 23:27 CST. "READ" means the abstract or page was fetched; "LISTED ONLY" means title/identifier was seen in search results and not opened.

READ:
- arXiv:2610.41622 — "Lowered crossover points of Anthropic's subexponential 3-SAT algorithm" (30 October 2026): makes the Anthropic recursion explicit, lowers its crossover dramatically, and estimates huge crossovers for both algorithms; treats the algorithms as objects of analysis, not certified theorems. [READ: abstract]
- Hexagon:2610.00594v1 — "Subexponential Weighted Counting and Exact Optimisation" (late October 2026): reproduces OpenAI's counting algorithm in full and extends it to weighted counting and sparse optimisation; no independent verification of the premise is claimed. [READ: abstract and metadata]
- arXiv:2611.00517 — "Limits and Constants of OpenAI's Claimed ETH Refutation" (31 October 2026): analyzes the interpolation/tensor-contraction route, records the sharper/weaker exponent distinction, and shows the constants put any practical speedup astronomically far away; does not certify the proof. [READ: abstract]
- arXiv:2611.02650 — "ETH is Dead, Long Live SH" (2 November 2026, revised 16 November 2026): assumes the two algorithms refute ETH and #ETH, then argues a Satisfiability Hypothesis / Weak ETH remains a plausible lower-bound framework and proves equivalences with Weak ETH. [READ: abstract]
- arXiv:2611.16814 — "Improved Deterministic Algorithms for k-SAT: Generalization of Chains and Recurrence Proof" (12 November 2026): gives a deterministic 1.32736^n 3-SAT algorithm and explicitly says its result is logically independent of OpenAI's claimed refutation. [READ: abstract]
- arXiv:2611.26080 — "Running-Time Lower Bounds under FPT != W[1]" (19 November 2026): revisits ETH-based lower bounds under FPT != W[1], noting the reported algorithms would refute ETH if their bounds hold. [READ: abstract]
- ECCC TR26-347 — "Counting from Geographic Information Retrieval: An Elementary Refutation of ETH" (dated 25 November, posted 27 November 2026): offers an independently developed elementary refutation of ETH by subexponential 3-SAT counting via a GIR primitive and sparsification; not peer reviewed and does not claim to verify the AI proofs. [READ: abstract and report page]
- arXiv:2611.41330 — "Subexponential-Time Provers for Sparse #3SAT" (30 November 2026, revised 22 December 2026): uses the recent ETH-refutation counting machinery to give a subexponential sum-check honest prover for sparse 3-CNF; treats the claimed refutations as inputs. [READ: abstract]
- arXiv:2611.41566 — "Implications of Sub-Exponential Counting for Quantum Advantage" (30 November 2026): transfers the claimed exact counting bounds to classical simulation of certain quantum circuits and argues the quantum-advantage landscape is not substantially changed. [READ: abstract]
- arXiv:2612.34699 — "A Refutation of #ETH via Ring CSPs, and Its Algorithmic Consequences" (21 December 2026): generalizes recent subexponential #k-SAT algorithms to Ring CSPs, gives a short self-contained #ETH-refutation route following Anthropic, and derives subexponential algorithms for several problems. [READ: abstract]
- arXiv:2612.48266 — "Subexponential Algorithms for Vertex-Ordering Problems" (30 December 2026): uses the scalar case of OpenAI's Boolean tensor-contraction theorem to obtain deterministic polynomial-space algorithms for Bandwidth, Pathwidth, Directed Pathwidth and Interval Completion. [READ: abstract]

LISTED ONLY (titles are pointers from search results, not read claims):
- arXiv:2612.03668 — "After ETH: Foundations of Subexponential Parameterized Algorithms".
- arXiv:2612.05587 — "Refuting the Set Cover Conjecture via Decision Sparsification".
- arXiv:2612.06420 — "After ETH: Directed Hamiltonicity in Subexponential Time".
- arXiv:2612.45669 — "List decoding binary LDPC codes up to capacity in subexponential time".
- arXiv:2612.30809 — "The Primal Pathwidth ETH".
- arXiv:2611.11832 — "Simulating Nondeterministic Turing Machines in Subexponential Deterministic Time".
- arXiv:2611.02560 — "Circuit Lower Bounds for Extended Gate Bases from Subexponential Counting".

C5. Does any certified algorithm work by structural decomposition?

NOT APPLICABLE. No certified algorithm exists in this record: both October results are claimed and unrefereed, with Lean formalizations reported but no certification or final verdict from an outside examining body. Therefore asking what a certified algorithm does has no referent. [DERIVED from C2]

For description only, not as an answer to C5: the uncertified OpenAI manuscript describes shared linear summaries, low-degree replacement forms, rational interpolation and tensor contraction (Theorem 1.1 is proved by tensor contraction in Appendix D); the uncertified Anthropic manuscript describes tensor-network/sums-of-products rewriting, merging and grid-balancing recursions. Neither paper presents its method as coarse-grain-then-refine structural decomposition. [OBSERVED: paper text; uncertified]

Verdict for R-C: REVIEW_PASS.
Reason: C1-C5 are answered from the primary record to the stop rule; the two claims, their unresolved status, the identifier namespace collision, the later literature (read vs listed) and the non-applicability of C5 are stated with evidence. What would change the verdict: a final report, certification, peer-reviewed acceptance, refutation, correction or withdrawal appearing after 2027-01-01 23:27 CST; or a primary-source check showing one of the bounds, dates, or status quotations above was misread.

written by: Perplexity (DeepSeek V4.1 Flash 1214) · WO-MANDALA34R1 · 2027-01-01
Last line - what is wrong with this order: C3 gives 2610.00577 without saying that it is Hexagon's namespace (arXiv:2610.00577 is an unrelated paper), and C2's undated "today" makes a pending-review status expire, so the order should state both the namespace and an as-of date.
```

Seal (header + body, 2026-12-29 rule): 79cd8045189091d70afbee880e86a046b9b405ad4d6720b86c0977fae5b87283
