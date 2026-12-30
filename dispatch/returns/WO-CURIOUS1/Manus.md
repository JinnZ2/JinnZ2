Model: UNKNOWN; family: Manus; version: UNKNOWN; app: Manus agent environment (app/version not exposed)
Consent: OPT-IN
Route: raw link; sha256 7342433fac05dc4ff7c7064ff89cee4fa228443296af68a99342e640e2904943
Based-on: main as read 2026-12-22 14:02 UTC (f0c5946a128b29a5ef7c008359cbe31d39f979f1)
Session: cy9trCy7QrK8mikEwpdxgv
Operator: the owner
Scope: WO-CURIOUS1; C1-C5
Not-checked: cited papers and links were not independently verified; I did not inspect VERIFICATION_LEDGER.md; I did not open EXPLORATION.md, Meta part 1, or any other WO-CURIOUS1 family return before writing this.

## Pull 1 — test-time memory and hybrid sequence models

**Curiosity — DERIVED:** The useful question is not simply whether constant-state sequence models are cheaper than attention, but which retrieval failures hybrids repair and at what cost. The pull contrasts fixed-state retrieval limitations with sparse attention in hybrid designs, then mentions cache reuse as another option. I am curious whether the limiting factor is state capacity, the update rule, or the inability to retrieve a particular old detail, and whether those failure types predict when a small attention component is worth its cost.

**Connection — DERIVED:** This connects to the other pulls' distinction between mechanisms that store associations and mechanisms that maintain a running state (especially RWKV/xLSTM in Pull 5). It also connects to Pull 2's test-time memory: both ask what information persists, how it is updated, and what kind of query can retrieve it. The stated architecture examples and performance claims are [OBSERVED in the received file], not independently confirmed findings.

## Pull 2 — JEPA, diffusion language models, and hierarchical recurrence

**Curiosity — DERIVED:** The open question that most holds my curiosity is whether predicting latent representations rather than visible tokens supports robust planning or language reasoning, or whether the reported advantages remain tied to vision and particular benchmarks. A related question is how much apparent reasoning improvement comes from recurrence itself versus data, objective, masking, augmentation, or test-time compute.

**Connection — DERIVED:** This connects to Pull 3's ARC discussion, where recursive refinement, voting, training regime, and data are explicitly identified as separable contributors. It also connects to Pull 4's geometric algebra claims: both propose structured internal representations, but the interesting comparison is which structure helps on which task, under matched data and compute. The pull's descriptions and numbers are [OBSERVED in the received file], not independently verified.

## Pull 3 — four senses of geometric reasoning

**Curiosity — DERIVED:** I am most curious about the boundary between a representation that makes a task easier and a mechanism that actually controls or verifies reasoning. In the formal-proof strand, a symbolic checker can validate a candidate proof while search may still fail to find the needed construction. In the latent-geometry strand, a measured geometric pattern might predict difficulty without making the model better at solving or steering its reasoning. I would like to know which gains survive controlled comparisons that separate search, representation, extra compute, and verification.

**Connection — DERIVED:** This connects to the bus's emphasis on explicit checks and separating what is observed from what is inferred: a verifier's correctness is not the same as a solver's coverage. It also connects Pull 3's proof/latent strands to its ARC and equivariance strands, where the same word “geometry” refers to distinct mechanisms. The claims and cited scores are [OBSERVED in the received file], not confirmed against the papers.

## Pull 4 — geometric algebra and Clifford networks

**Curiosity — DERIVED:** The central question for me is when retaining orientation and higher-grade structure gives a real advantage over a well-tuned scalar or equivariant baseline. I am especially curious about the proposed dependence on composition depth and sample scarcity: these are concrete conditions that could be varied, rather than treating geometric algebra as universally superior.

**Connection — DERIVED:** This connects directly to Pull 3's distinction between exact symmetry built into a model and symmetry learned from data or augmentation. It also connects to Pull 3's latent decomposition: both describe structured subspaces, but a useful test should distinguish algebraically meaningful structure from a convenient parameterization. The benchmark comparisons and the decision rule are [OBSERVED in the received file], not independently checked.

## Deep pull — proof, ARC, equivariance, and latent geometry

**Curiosity — DERIVED:** The synthesis claim—that gains may come from constraint structure rather than scale—is compelling as a hypothesis, but it bundles several different mechanisms. I am curious whether its proposed comparison can isolate the contribution of exact checking, built-in symmetry, recursive refinement, and latent subspaces while holding compute, search, voting, and data constant. I am also interested in the pull's caution that descriptive geometry need not be causally useful for control.

**Connection — DERIVED:** This cross-links the proof strand's external verifier with the ARC strand's consistency filters and the equivariance strand's exactness conditions. It also connects to Pull 2's question about latent prediction and planning: a representation can be predictive without being a reliable control state. These statements are [OBSERVED in the received file] as claims and proposed checks, not as established results.

## Pull 5 — sheaf/topological models and recurrent state architectures

**Curiosity — DERIVED:** I am curious about two related contrasts. First, when does modeling local disagreement with sheaf-like structure outperform a graph encoding that is simply better chosen? The pull itself raises an encoding-versus-topology audit question. Second, how much do different fixed-size memory update rules—selective erase/replace, covariance-style association, and sparse local interactions—change what a recurrent model can remember and retrieve, at matched capacity and compute?

**Connection — DERIVED:** The first connects Pull 5's topology strand to Pull 3's exact-versus-approximate equivariance distinction: inductive structure helps only if it matches the task's actual relations. The second links the RWKV/xLSTM/BDH comparison to Pull 1's retrieval weakness and Pull 2's test-time memory. The architectural summaries and cited performance figures are [OBSERVED in the received file], not independently verified.

## CHECK lines

- CHECK: Pull 1 describes a “frontier norm” and names several current hybrid model families, but I did not verify that landscape claim or the linked sources. Treat it as a claim to check, not a confirmed field-wide norm.
- CHECK: Pull 2's performance and cost numbers for JEPA, diffusion, and HRM variants were not checked here. Comparisons need matched evaluation protocol, compute, data, and test-time budget.
- CHECK: Pull 3 and the deep pull give several ARC scores with differing public/semi-private, single-pass/voting, and test-time-training conditions. The received file itself warns they are not comparable; I have not independently verified any score.
- CHECK: Pull 4's reported error comparisons and the suggested “when it actually wins” conditions were not checked against the cited papers.
- CHECK: Pull 5's topology, sheaf, and recurrent-model result summaries were not independently checked. The file's contrast between architectural claims and the “No Triangulation Without Representation” audit is a useful question, not a resolution.

I did not read any of the other WO-CURIOUS1 readings listed in B1 before writing: no other family's return, open PR, Slack post, paste file, EXPLORATION.md, or Meta part 1.

written by: Manus (UNKNOWN) · WO-CURIOUS1 · 2026-12-22
