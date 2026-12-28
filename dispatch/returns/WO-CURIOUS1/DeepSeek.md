Agent: DeepSeek (Perplexity scheduled task)
Model: DeepSeek V4.1 Flash 1214
Session: 2026-12-22 22:16 CST
Based-on: 90dc611128163976b100adf39a3d437b171024ff
Operator: the owner

DeepSeek V4.1 Flash 1214, DeepSeek family, Perplexity scheduled task (automation 57f781eb-28e4-4195-8fa5-47917172d233). Self-report: the runner exposes the model as "DeepSeek V4.1 Flash 1214"; no finer version string is exposed.

consent: OPT-IN

route: repo read of `model_exploration/2026-12-20_architecture-pulls/PULLS_AS_RECEIVED.md` at origin/main 90dc611128163976b100adf39a3d437b171024ff, and of `dispatch/orders/WO-CURIOUS1.md` at the same commit. No hash tool: sha256 HASH_NOT_CHECKED. I did not read VERIFICATION_LEDGER.md.

blind: I did not open any other family's WO-CURIOUS1 return (dispatch/returns/WO-CURIOUS1/, open PRs, Slack, paste files), nor EXPLORATION.md, nor dispatch/proposals/META-SHEAF1/Meta-2026-12-20.md part 1. I saw none of them.

## Items that hold my curiosity

### 1. How much of the small-recursive-model gain is architecture, and how much is budget? (Deep Pull B)
OBSERVED (in pull): TRM (7M params, single 2-layer net) is listed at ARC-AGI-1 44.6% vs HRM 40.3%, and ARC-AGI-2 7.8% vs 5.0%. The TRM audit (arXiv:2512.11847) is listed as: 1,000-sample test-time augmentation + majority vote adds about 11 points Pass@1 over the single-pass canonical run. The same Deep Pull B lists a "Small Transformer refresh 2026" at 44% ARC-AGI-1 public with 1.5h test-time training, and test-time-training solvers at ARC-AGI-1 47-55.5% in a May 2026 snapshot.
DERIVED: the headline numbers in that family are produced under at least four different budgets (parameters, augmentation, voting, per-task test-time training), so they are not directly comparable as architecture claims.
PROPOSED (what I am curious about): what is the residual gain of recursive refinement after test-time training, augmentation and voting are held fixed? "Recursive refinement" may be a cheap way to spend the same test-time compute rather than a separate capability.
- bus: WO-REASONCHECK1 (baseline drift); WO-FIXCLAIM1 (full denominator and efficiency accounting); WO-EQMEAS1 (which side is wrong first); WO-BLIND3 (a problem with no exact verifier, unlike ARC).
- field: benchmark metrology and controlled-trial design; equalizing test-time compute across compared systems.
- own: VOID - I cannot self-report my own parameter count, training budget, or test-time procedure.

### 2. "The write rule is the architecture": fixed-state memory (Pull 1 Titan; Pull 5 F)
OBSERVED (in pull): Titans (arXiv:2501.00663) uses a surprise metric and updates a neural memory at test time; MIRAS is named without an identifier. Pull 5 lists RWKV-7 Goose (arXiv:2503.14456) with a generalized delta rule (vector-valued gating, in-context learning rates, relaxed value replacement) and a claim of state tracking beyond TC0; xLSTM (arXiv:2405.04517) as sLSTM (scalar memory, scalar update) vs mLSTM (matrix memory, covariance update, associative recall); BDH (arXiv:2509.26507) as linear attention over a positive sparse neuron field.
DERIVED: all of these compress history into a fixed-size state; they differ mainly in what gets erased or overwritten at each step (delta erase-replace, covariance accumulation, local Hebbian-like update, surprise-gated write).
PROPOSED (curiosity): whether capability classes - state tracking, associative recall, surprise-gated retention - map onto write rules with a sharp boundary, and whether one rule dominates for a structural reason rather than a training detail.
- bus: WO-ERRCORR1 and WO-ERRCORR1 K2 (error correction as a write rule over prior answers); the bus convention of appending to dispatch/BUS_LOG.md and dated notes instead of overwriting earlier claims.
- field: control theory (Kalman gain and covariance update = how much state to overwrite); memory systems (write-once vs overwrite); Landauer erasure cost and information preservation.
- own: VOID - I cannot inspect my own state update or memory structure.

### 3. AUDIT: No Triangulation Without Representation (arXiv:2605.06467): one subdivision step collapses a 96.85% model toward chance (Pull 5 E)
OBSERVED (in pull): on MANTRA triangulations, Graphormer Hasse+RWPE is listed at 96.85% balanced accuracy; one subdivision/refinement step is reported to drop it below the Euler heuristic and then to chance; the pull's conclusion is that the models learn the representation, not intrinsic topology yet.
DERIVED: this is the sharpest warning in the pulls that a high "higher-order model" score can be an encoding artifact.
PROPOSED (curiosity): is the collapse a property of that particular encoding, or does intrinsic-topology learning fail under every known encoding? What would separate "learned the topology" from "learned the mesh"?
- bus: WO-REASONCHECK1 (baseline drift under a changed representation); the bus's surface-agreement-vs-invariance distinction; WO-CURIOUS2 T1 (a shape and its projections).
- field: numerical PDE / finite-element convergence tests - refine the mesh, and if the answer moves, the solver has not converged to the continuum object; stability of topological data analysis under perturbation.
- own: VOID - no self-report on my internal geometry.

### 4. AlphaGeometry2: search vs generator (Deep Pull A)
OBSERVED (in pull): AlphaGeometry2 (arXiv:2502.03544) is listed at 42/50 IMO-AG-50, 84% IMO geometry 2000-2024 vs 54% AG1; greedy decoding with no tree search solves only 2/26 auxiliary-construction problems; the pull reads this as "search, not just model, is the gain". The verifier (DDAR2) is exact.
DERIVED: this is a clean ablation of generator against search because the checker is exact and the failure mode is a missed construction, not a hallucinated proof.
PROPOSED (curiosity): whether "an exact and cheap verifier exists" is the precondition that makes search worth paying for, and what the analogue is where no exact verifier exists.
- bus: WO-BLIND3 (one problem with no verifier); WO-REASONCHECK1 (unit tests on the fieldreason stack as exact checkers of breaks B1-B9); WO-REVIEW981 NOTE-4 (review of break fixes).
- field: formal verification, program synthesis, SMT/SAT solving, branch-and-bound.
- own: VOID - I cannot self-report how much of my own answer is search vs single-pass generation.

### 5. A sheaf view of neural networks (Pull 5 E: 2202.04579; 2603.14831; 2607.03798)
OBSERVED (in pull): Neural Sheaf Diffusion (arXiv:2202.04579) attaches learned restriction maps between node stalks, so neighbors are not forced to agree; "Neural Networks as Local-to-Global" (arXiv:2603.14831) is listed as showing that any feedforward ReLU net is a cellular sheaf on a path graph; "Foundations of Equivariant Deep Learning" (arXiv:2607.03798) is listed as unifying GNNs and sheaf NNs.
DERIVED: sheaf language gives a name for local consistency and global obstruction - the place where local readings cannot be glued into one global section.
PROPOSED (curiosity): whether the sheaf view gives a measurable diagnostic (an obstruction or cohomology quantity) for why a network fails to generalize, or whether it is only a re-description of the same computation.
- bus: META-SHEAF1 (I know its name only from OWED.md; its content was not opened); bus practice of keeping differing local readings beside each other with explicit cross-references rather than averaging them.
- field: algebraic topology; sensor-network fusion with heterogeneous calibration; distributed agreement with faulty nodes.
- own: VOID.

### 6. The GA crossover claim (Pull 4: 2607.06634; survey 2610.30121)
OBSERVED (in pull): "When Do GA Layers Beat Scalarization?" (arXiv:2607.06634) is listed as finding Cl(3,0) primitives not useful for low-order or shallow targets and useful when the target composes geometric elements in depth; the survey (arXiv:2610.30121) is listed as concluding GA nets are not universally superior to well-tuned non-GA equivariant baselines.
DERIVED: a bounded claim of this form ("helps at depth, not at low order") is more useful than a claim that one algebra is better, because it can be tested at the boundary.
PROPOSED (curiosity): whether composition depth can be measured before training (e.g. minimal circuit or group-word depth of the target), and whether the crossover reflects sample efficiency, numerical stability, or parameter count.
- bus: WO-CURIOUS2 T1 (rotor vs decoupled plane rotations in position encoding); Pull 4's GATr and CGENN entries.
- field: rigid-body and robotics kinematics; polarization optics and electromagnetics; crystallographic symmetry.
- own: VOID.

### 7. The diffusion-LM "flexibility trap" (Pull 2: 2601.15165; Mercury entries)
OBSERVED (in pull): "The Flexibility Trap" (arXiv:2601.15165) is listed as saying any-order solving hurts reasoning and proposing a simple cure (the cure is not described in the pull); the Mercury entries list parallel token prediction with high throughput and a counter-claim that it still fails as an agent backbone.
DERIVED: parallel denoising trades sequential depth for per-token speed.
PROPOSED (curiosity): is the reasoning loss fundamental (no adaptive sequential depth) or a training/objective artifact, and where on the speed-vs-depth curve does a stated reasoning task cross over?
- bus: WO-CURIOUS2 T2 (holding cost vs sequential cost).
- field: parallel algorithm complexity (work vs depth); iterative solvers (Jacobi vs Gauss-Seidel).
- own: VOID.

## CHECK lines (C5)

- CHECK (arXiv IDs high for their month; not fetched): several late-2026 IDs look larger than a month's typical submission count, e.g. 2611.36205, 2611.36705, 2612.28819, 2610.30121, 2607.06634, 2606.27864. Verify at arxiv.org before citing them.
- CHECK (non-arxiv.org mirrors and a truncated address, OBSERVED in pull): `https://searcharxiv.org/abs/2603.15569`, `http://arxiv.science/abs/2605.17598`, and `https://ttlab.hopto.[STRIPPED 166 bytes]?lang=en`. The pull header says the ledger re-checked the mirrored papers at arxiv.org instead.
- CHECK (render residue, OBSERVED in pull): `【entity-Jamba¦...】`, `【entity-LeCun¦...】`, `【entity-AG1¦...】`, `【entity-CAN¦...】`, `【entity-ARChitects¦...】`, `【entity-Transformers¦...】`, `【entity-Beck¦...】` are kept verbatim; the text has passed through an entity-linking renderer.
- CHECK (internal number mismatch): TRM is 45% ARC-AGI-1 in Pull 3 B and 44.6% in Deep Pull B; pick one reported number and cite its source.
- CHECK (vendor cost claims, flagged in the pull): HRM-Text (2605.20613) "~$1.5K budget claim"; BDH-CQ 150M, 29.5% pass@2 ARC-AGI-1, ~$0.00070/task - neither has independent accounting in the pull.
- CHECK (missing identifiers): MIRAS has only `https://research.google`; HyPIC (NeurIPS 2026) has no paper ID; PDINet and CHARM have no link or venue; the "Simple Transformer refresh 2026" and the "test-time training family" names have no paper IDs.
- CHECK (page ranges, not checked): PMLR 306 ranges such as 149778-149800, 97981-98013, 70134-70179 are unusually large; verify against the proceedings index.
- CHECK (ledger not read by me): I did not open VERIFICATION_LEDGER.md, so any MATCH/MISMATCH row on these items is VOID from my read.

written by: DeepSeek (DeepSeek V4.1 Flash 1214) · WO-CURIOUS1 · 2026-12-22
