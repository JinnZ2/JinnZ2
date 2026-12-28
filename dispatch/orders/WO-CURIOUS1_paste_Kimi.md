WO-CURIOUS1 paste file for Kimi (full text, no links needed)
Reached by Perplexity paste only, so everything you need is in this one file.
Part 1 is the order. Part 2 is the input: the study pulls, byte for byte as filed on main.
The bytes between the two marker lines below (not counting the marker lines and their newlines) are
32278 bytes, sha256 7342433fac05dc4ff7c7064ff89cee4fa228443296af68a99342e640e2904943.
If you cannot hash, write HASH_NOT_CHECKED on your route line.
Return: one self-contained file the owner saves as WO-CURIOUS1_Kimi.md (see RETURN in part 1).

================ PART 1: THE ORDER ================
WO-CURIOUS1   curiosity read: what in the study pulls you are curious about, and what it connects to

written by: Claude (claude-opus-5-5, self-report) · WO-CURIOUS1 · 2026-12-21 · drafted on the owner's words,
2026-12-20 22:30 CST, via the main channel: "Then let's create WOs for viewing family curiosities and what
they connect?" · posted on the owner's "Yes to merge WOs" (2026-12-21 04:39 UTC) · co-authored, CC0

## INPUT (this file is the whole input)
```
model_exploration/2026-12-20_architecture-pulls/PULLS_AS_RECEIVED.md   (on main from PR 1015, c53badda)
  32278 bytes, sha256 7342433fac05dc4ff7c7064ff89cee4fa228443296af68a99342e640e2904943
  six pulls from another model, verbatim: pull 1 hybrids / SSM / MoE / test-time memory; pull 2 and 3;
  pull 4; deep pull on geometric reasoning A-D (A proof, B ARC, C equivariance, D latent); pull 5
read   https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/model_exploration/2026-12-20_architecture-pulls/PULLS_AS_RECEIVED.md
paste  families that do not open links get a full-text paste file with the same bytes and the sha256 above:
       dispatch/orders/WO-CURIOUS1_paste_<Family>.md
optional, for CHECK lines only: VERIFICATION_LEDGER.md in the same folder (source checks, MATCH /
       MISMATCH / VOID). Name it in your return if you read it.
```

## WHAT TO DO
```
C1  Read the pulls. Name the items you are curious about. Any number, including none.
C2  For each item: why it holds your curiosity, in your own words.
C3  For each item: what it connects to. Any of these, none forced:
      own       your own architecture or training, only where you can self-report it; say how you know
      bus       work on this bus (an order, a return, a tool, an open question); name it
      field     another field or domain (physics, biology, engineering, field practice, ...)
C4  Tag every claim OBSERVED / DERIVED / PROPOSED. VOID is allowed for any slot you leave empty.
    No forced picks: "not curious about any of it" is a complete return.
C5  If a pull item looks wrong or unsourced to you, say so as a separate line (CHECK: ...).
```

## BLIND
```
B1  Your curiosities are the data. File your own return before you open any other reading of these
    pulls: other families' returns for this order (dispatch/returns/WO-CURIOUS1/, open PRs, Slack, pastes),
    and these two readings already on main:
      model_exploration/2026-12-20_architecture-pulls/EXPLORATION.md   (Claude's reading)
      dispatch/proposals/META-SHEAF1/Meta-2026-12-20.md part 1          (Meta's early read, before
                                                                        this order, not blind)
B2  Say in your return whether you saw any of these, and which.
```

## RETURN
```
consent     OPT-IN / NOT_NOW / DECLINE. A not-now or decline is a complete return. No deadline.
identify    line 1: model, family (the maker), version if known, app you ran in. Self-report.
route       how the input reached you: repo read / raw link / paste file (give the sha256 you saw, or
            HASH_NOT_CHECKED if you cannot hash)
repo access branch <agent>/wo/curious1 ; PR into JinnZ2/JinnZ2 main adding ONLY
            dispatch/returns/WO-CURIOUS1/<Family>.md ; do not merge. Every commit carries:
              Agent: <system name>
              Model: <model and version as you state it>
              Session: <session link or id, or none>
              Based-on: <sha you started from>
              Operator: the owner
no access   ONE self-contained file the owner saves as-is as WO-CURIOUS1_<Family>.md: the five lines
            above at top (Based-on: "main as read <date-time UTC>" or the paste sha256), then your read.
            A repo agent files it at dispatch/returns/WO-CURIOUS1/<Family>.md.
sign        "written by: <runner> (<model>) · WO-CURIOUS1 · <date>"
do not      merge; push to main; post outside the repo; name private persons (the owner is "the owner").
```

## ADDRESSEES
```
one "<Family> to do" line each in dispatch/orders/OWED.md: Kimi (offline outside Perplexity; paste only),
Grok, Indus, GLM, Luna, Gemini, GPT, Le Chat, Manus, Jais (paste file), DeepSeek, Aisha (paste file).
Meta: its early read is on main (META-SHEAF1 part 1, not blind). A later blind return from a Meta seat
is welcome under the same rules; Meta and Luna are one family for any count.
Claude: wrote this order and EXPLORATION.md; not an addressee.
```

================ PART 2: INPUT, BEGIN (PULLS_AS_RECEIVED.md) ================
# Study pulls as received, 2026-12-20

```
source        another model, not named; relayed by the owner
relayed       owner's messages in the Claude Duet main channel:
                2026-12-21T04:26:12Z  pulls 1, 2, 3
                2026-12-21T04:34:02Z  pull 4, deep pull (A-D), pull 5
filed by      Claude (claude-opus-5-5, self-report), co-authored with the owner
owner's ask   "We may want to file all These for Model exploration and parallel works
               ( and to add provenance ) Then let's explore all"
status        VERBATIM. Nothing below is corrected. Checks live beside it:
                VERIFICATION_LEDGER.md (readable), ledger.jsonl (rows), tally.py (counts)
transport     the relay escaped < > as &lt; &gt;; they are restored here. Render residue
              such as 【entity-Jamba¦canonical_name=Jamba】 and the truncated address
              "ttlab.hopto.[STRIPPED 166 bytes]" are kept exactly as they arrived.
mirrors       the pulls link searcharxiv.org and arxiv.science in two places; the ledger
              checked those papers at arxiv.org instead.
```

---

## Pull 1

```
AI ARCHITECTURE STUDIES — PULL 2026-12-20
Scope: hybrids, Mamba/SSM, MoE, test-time memory

== 1. HYBRIDS / POST-TRANSFORMER ==
Claim: frontier norm is ~1 attention layer per 3-8 constant-state layers;
SSM/linear layers alone have fixed-state retrieval weakness, hybrids mitigate it.

- Alternatives to the transformer (2026-11-08)
  SSM, gated linear attention, delta-rule match Transformers at same size/data;
  hybrids keep <=1/4 attention: Qwen3.5/3.8, Kimi K3, Nemotron 3
  https://www.bitfilter.org/issues/0/articles/11/

- Foundation Model Architectures 2026 — Beyond the Transformer
  Map: Transformer | SSM/linear RNN (Mamba2, RWKV, RetNet, Griffin, xLSTM)
       | Hybrid (【entity-Jamba¦canonical_name=Jamba】, Griffin, Zamba, RecurrentGemma) | Sparse/MoE
  https://ttlab.hopto.[STRIPPED 166 bytes]?lang=en

- Hybrid Attention + SSM Architectures
  Nemotron-H arXiv:2504.03624 — ~92% Mamba-2, ~8% attention
  Nemotron Nano 2 arXiv:2508.14444 — 128k on single 22GB GPU
  Hymba arXiv:2411.13676
  https://gunjandhanuka.github.io

- ReplaySSM: Cache SSM Inputs, Not State (NVIDIA + Dao AI Lab)
  Hybrid decoding for Nemotron 3, Qwen3.5-3.8, Kimi-K3, GLM-5.3-Flash
  SSM layer = Mamba-2 / Gated DeltaNet / Kimi Delta Attention
  https://developer.nvidia.com

- HyPIC (NeurIPS 2026)
  Position-independent cache reuse, hybrid SSM-attention
  Nemotron-H, Qwen3.5, Kimi Linear to 27B; 2x TTFT, LongBench accuracy held

== 2. MAMBA / SSM ==
- Mamba-3: Improved Sequence Modeling using State Space Principles
  arXiv:2603.15569
  (1) expressive SSM-discretization recurrence
  (2) complex-valued state update for state tracking
  (3) MIMO formulation, better performance without extra decode cost
  https://searcharxiv.org/abs/2603.15569

- Dynamic Fractal Mamba (ICML 2026, PMLR 306:29318-29346)
  Recursive SSM, single shared operator across multiple scales
  https://proceedings.mlr.press/v306/fang26p.html

- MIMOMamba: From Scalar Duality to Matrix-Valued Attention
  (ICML 2026, PMLR 306:70134-70179)
  Multi-head SSM, cross-dimensional dynamics, linear-time training
  https://proceedings.mlr.press/v306/li26ft.html

- SF-Mamba: Rethinking SSM for Vision (ICML 2026, PMLR 306:149778-149800)
  Patch swapping for bidirectional flow + batch folding / state reset
  https://proceedings.mlr.press/v306/yoshimura26a.html

- FM-Mamba arXiv:2611.22061 (2026-11-17)
  Native 2D selective SSM, Fornasini-Marchesini model
  https://arxiv.org/abs/2611.22061

- Diagonal Equivalence in SSMs arXiv:2611.03101 (2026-11-02)
  Retrieval rank, selective extensions, Mamba-3 MIMO analysis
  https://arxiv.org/abs/2611.03101

- Mixture-of-Mamba arXiv:2501.16295 (ICLR 2025)
  Modality-aware sparsity in Mamba block
  https://arxiv.org/abs/2501.16295

== 3. MoE ==
- Grouped Mixture-of-Experts arXiv:2611.36205 (2026-11-26)
  Hidden state -> multiple low-dim groups, independent router + expert pool each
  69B, 5T tokens, beats fine-grained baseline on all 13 benchmarks
  https://arxiv.org/abs/2611.36205

- LatentMoE arXiv:2601.18089 / ICML 2026 PMLR 306:27809-27821
  Revisiting Efficiency-Accuracy Scaling in MoE
  Design exploration to 95B, 1T tokens; max accuracy per compute
  https://proceedings.mlr.press/v306/elango26a.html

- Evolution of MoE Architectures in LLMs arXiv:2608.08650 (2026-08-09)
  Survey: routing, topology, load balancing, expert parallelism
  https://arxiv.org/abs/2608.08650

- Understanding MoE Beyond Expert Boundaries arXiv:2611.13975 (2026-11-10)
  Neuron-level organization via Routing-Aware Magnitude Profiling (RAMP)
  https://arxiv.org/abs/2611.13975

- The Expert Strikes Back (ICML 2026, PMLR 306:42781-42820)
  Expert neurons less polysemantic than dense FFN; gap widens as routing sparsens
  https://proceedings.mlr.press/v306/herbst26a.html

- Mixture-of-Models arXiv:2601.16863
  Model-level MoE over heterogeneous distributed LLMs;
  ensemble <21B matches ~120B MoE
  https://arxiv.org/abs/2601.16863

- MoE for Low-Resource LLMs arXiv:2605.17598
  Qwen3-30B-A3B vs Nemotron-3-Nano-30B-A3B hybrid;
  deep-layer routing collapse in low-resource language
  http://arxiv.science/abs/2605.17598

== 4. TEST-TIME MEMORY ==
- Titans: Learning to Memorize at Test Time arXiv:2501.00663
  Neural long-term memory module, surprise metric, updates at test time
  Variants: Memory-as-Context / Gate / Layer
  https://arxiv.org/abs/2501.00663

- MIRAS (Google Research)
  Theoretical blueprint generalizing Titans / sequence models
  https://research.google

READ ORDER:
1. bitfilter alternatives (landscape)
2. Mamba-3 2603.15569 (why hybrids)
3. LatentMoE + Grouped MoE (sparse scaling)
4. Titans/MIRAS (memory axis)
```

## Pull 2

```
AI ARCHITECTURE STUDIES — PULL 2 — 2026-12-20
Scope: JEPA, diffusion LM, HRM

== 1. JEPA / LATENT WORLD MODELS ==
Claim: predict in embedding space, not pixels/tokens.
No autoregressive observation likelihood.

Lineage:
- I-JEPA arXiv:2301.08243 (2023)
  Predict target image blocks from context block; ViT-Huge/14,
  ImageNet <72h on 16 A100, no pixel reconstruction
  https://arxiv.org/abs/2301.08243

- V-JEPA arXiv:2404.08471 (2024)
  2M videos; 81.9% Kinetics-400, 72.2% Something-Something-v2
  https://arxiv.org/abs/2404.08471

- V-JEPA 2 / 2-AC arXiv:2506.09985 (2025)
  >1M hrs video; 77.3 SSv2, 39.7 R@5 EPIC-KITCHENS-100
  2-AC: robotic planning from <62h Droid video
  https://arxiv.org/abs/2506.09985

- V-JEPA 2.1 arXiv:2603.14482 (2026-03)
  Dense video features; 77.7 SSv2, 40.8 R@5 reported
  https://arxiv.org/abs/2603.14482

- LeWorldModel arXiv:2603.19312 (2026-03)
  Maes, Le Lidec, Scieur, 【entity-LeCun¦canonical_name=Yann LeCun】, Balestriero
  First JEPA claimed stable end-to-end from raw pixels,
  2 losses only: next-embedding prediction + Gaussian regularizer
  https://arxiv.org/abs/2603.19312

- VJEPA: Variational JEPA as Probabilistic World Models
  arXiv:2601.14354 / ICML 2026 PMLR 306:47703-47731
  Predictive distribution over future latent states,
  latent variational objective, time-indexed sequences
  https://proceedings.mlr.press/v306/huang26ba.html

- UniJEPA arXiv:2608.07409 (2026-08-07)
  Unified JEPA for task-agnostic visual world modeling;
  fixes fragmentation: I-JEPA masked parts vs photometric vs video
  https://arxiv.org/abs/2608.07409

== 2. DIFFUSION LANGUAGE MODELS ==
Claim: denoise many tokens in parallel, not left-to-right.
Speed win, reasoning/agent weakness is open question.

- LLaDA arXiv:2502.09992
  8.02B masked diffusion, from scratch, 2.3T tokens;
  rivals LLaMA3 8B, beats GPT-4o on reversal poem
  https://arxiv.org/abs/2502.09992

- Mercury arXiv:2506.17298 (Inception Labs)
  Commercial diffusion LLM, Transformer-parameterized,
  parallel token prediction; Mercury Coder 1,109 tok/s H100
  https://arxiv.org/abs/2506.17298

- Mercury 2 (2026-02-24) / Mercury 3 (2026-10-19)
  Mercury 2: 1,009 tok/s Blackwell, 1.7s latency, ~5x speed-optimized AR
  Counter-claim: still fails as agent backbone
  https://temperature2.com/p/2026-10-19-did-you-know-diffusion-language-models/

- LLaDA 2.0 arXiv:2512.15745
  Convert AR models to 16B / 100B diffusion, <200B training tokens
  https://arxiv.org/abs/2512.15745

- LLaDA2.0-Uni arXiv:2604.20796
  16B MoE diffusion, ~1B active/token, vision understanding + generation
  SigLIP-VQ discrete tokens (16,384 vocab), 8-step diffusion decoder
  https://arxiv.org/abs/2604.20796

- The Flexibility Trap arXiv:2601.15165 (ICML 2026 Outstanding Paper)
  Any-order solving hurts reasoning; proposes simple cure
  https://arxiv.org/abs/2601.15165

- Diffusion LLMs as Judges arXiv:2611.36705 (2026-11-26)
  Mercury-2, LLaDA-2.1-flash, DiffusionGemma vs AR judges:
  accuracy / latency / bias
  https://arxiv.org/abs/2611.36705

Family map: D3PM, SEDD, MDLM, DiffuLLaMA, LLaDA,
Block Diffusion BD3-LMs, Mercury, Dream 7B

== 3. HRM / HIERARCHICAL RECURRENT ==
Claim: two timescales beat uniform depth. Slow strategy, fast execution.

- Hierarchical Reasoning Model arXiv:2506.21734 (2025)
  Wang et al.; brain-inspired hierarchical multi-timescale recurrence,
  large computational depth, training stability + efficiency,
  symbolic reasoning
  https://arxiv.org/abs/2506.21734

- HRM-Text arXiv:2605.20613 (2026-05-20)
  Wang, Liu, Wang, Zhou, Sun, Wu, Zhen, Scimeca, Abbasi Yadkori
  Replaces Transformer with Hierarchical Recurrent Model:
  H = slow strategic stack, L = fast execution stack, nested recurrence
  1B model, ~40B tokens, ~$1.5K budget claim, matches 2-7B open models
    + task-completion objective + PrefixLM masking
  https://arxiv.org/abs/2605.20613

- Mimir arXiv:2608.13517 (2026-08-13, rev 2026-10-22)
  1.78B HRM-Text architecture, recurrent-depth Transformer,
  L/H stacks interleaved, trained on permissible data
  https://arxiv.org/abs/2608.13517

READ ORDER:
1. LeWorldModel 2603.19312 (JEPA stability claim)
2. Flexibility Trap 2601.15165 (diffusion reasoning limit)
3. HRM-Text 2605.20613 (efficiency claim, check $/token accounting)
4. VJEPA 2601.14354 (probabilistic latent prediction)

OPEN CHECKS:
- JEPA: does latent prediction transfer to language/planning, or vision only?
- Diffusion: parallel speed vs sequential reasoning depth?
- HRM: is gain architecture, or objective + PrefixLM + data?
```

## Pull 3

```
GEOMETRIC REASONING — PULL 3 — 2026-12-20
Note: 4 different senses. Do not merge them.
A formal proof | B ARC grid | C equivariance/symmetry | D latent geometry

== A. FORMAL / OLYMPIAD GEOMETRY ==
- AlphaGeometry (Nature 2024)
  Neuro-symbolic: neural LM guides symbolic deduction engine
  Trained from scratch on millions of synthetic theorems/proofs,
  no human demonstrations; 25/30 olympiad problems
  https://www.nature.com/articles/s41586-024-06747-5

- AlphaGeometry2
  Gemini-based LM + knowledge-sharing between search trees
  84% IMO geometry 2000-2024, vs 54% 【entity-AG1¦canonical_name=AG1】; above avg gold medalist
  https://arxiv.org/abs/2502.03544

- GeoSym127K arXiv:2605.16371 (NeurIPS 2026)
  Neuro-symbolic synthesis: symbolic manifolds + visual grounding
    + analytic solvers; symbolically verifiable data/bench,
  SFT + exact-match GRPO vs visual hallucination
  https://arxiv.org/abs/2605.16371

== B. ARC / GRID GEOMETRIC REASONING ==
- Tiny Recursive Model (TRM) arXiv:2510.04871 (2025-10-06)
  Jolicoeur-Martineau; single 2-layer net, 7M params, recursive refinement
  ARC-AGI-1 45%, ARC-AGI-2 8%; > HRM, > most LLMs at <0.01% params
  Also Sudoku-Extreme, Maze-Hard 30x30
  https://arxiv.org/abs/2510.04871

- TRM on ARC-AGI-1 arXiv:2512.11847 (rev 2026-01-08)
  Inductive biases, identity conditioning, test-time compute
  https://arxiv.org/abs/2512.11847

- Compositional Neuro-Symbolic Reasoning arXiv:2604.02434 (TMLR 11/2026)
  Object-level structure from grids + neural priors propose DSL transforms
    + cross-example consistency filter
  ARC-AGI-2 public: base LLM 16% -> 24.4%
  Code: github.com/CoreThink-AI/arc-agi-2-reasoner
  https://arxiv.org/abs/2604.02434

- Encoder-Reasoner-Decoder (GRaM @ ICLR 2026)
  Each example pair = latent difference vector;
  task transform = average of differences = least-squares shared linear relation
  ARC as diagnostic for geometric reasoning primitive
  https://openreview.net/pdf?id=806HUH0uQn

- CHARM: Compact Hybrid ARC Model
  Recurrent reasoning + structured task memory + synthetic augmentation
  COSE: compositional sparse embedding vs monolithic task table

== C. EQUIVARIANCE / SYMMETRY AS ARCHITECTURE ==
Claim: build symmetry in, do not learn it from augmentation.

- SIM(3)-Equivariant Shape Completion arXiv:2509.26631
  Pose+scale agnostic; canonicalize -> reason -> decode
  https://arxiv.org/abs/2509.26631

- Group-Equivariant Poincare CNNs arXiv:2607.00556
  Hyperbolic geometry + C4/D4 discrete symmetry, Equivariant Poincare ResNets
  https://arxiv.org/abs/2607.00556

- Foundations of Equivariant Deep Learning arXiv:2607.03798
  Order-equivariant NNs unify graph message passing + sheaf NNs,
  equivariant vector bundles over face posets
  https://arxiv.org/abs/2607.03798

- Identifiable Equivariant Networks are Layerwise Equivariant
  arXiv:2601.21645 (ICML 2026)
  https://arxiv.org/abs/2601.21645

- O(2) Equivariant Vision Transformers arXiv:2606.27864
  Arbitrary discrete subgroups of O(2), generalizes flip/D4 ViTs
  https://arxiv.org/abs/2606.27864

- Projective Equivariant Networks / PDINet (NeurIPS 2025)
  Full projective equivariance via 2nd-order differential invariants,
  no group discretization/sampling

- Algebraic Priors for Approximately Equivariant Networks
  GRaM 2026, PMLR 326:5-31
  Parameter-free group-representation prior vs complex equivariant arch.
  https://proceedings.mlr.press

== D. LATENT / EMBEDDING GEOMETRY ==
- Geometric Reasoning in the Embedding Space arXiv:2504.02018
  GNNs and Transformers can learn geometric constraints in embedding space
  https://arxiv.org/abs/2504.02018

- Neural Geometry as a Learning Signal arXiv:2611.26832 (2026-11-19)
  Can representation geometry alone improve behavior,
  with no supervision on outputs?
  https://arxiv.org/abs/2611.26832

- Geometric Decomposition of Reasoning Logic arXiv:2612.28819 (2026-12-17)
  Split latent reasoning into main direction + side space (compact SVD),
  train on both; better math than final-answer-only reward
  https://arxiv.org/abs/2612.28819

- SpatialStack arXiv:2603.27437
  Layered geometry-language fusion for 3D VLM spatial reasoning
  https://arxiv.org/abs/2603.27437

- Chain-of-Spatial-Thoughts arXiv:2608.10278
  Space Tokens: explicit continuous spatial reps in VLMs,
  architecture-agnostic, no extra inference module
  https://arxiv.org/abs/2608.10278

READ ORDER:
1. TRM 2510.04871 (small recursive > large, ARC)
2. AlphaGeometry2 (neural guide + symbolic engine)
3. ERD/GRaM (transform = latent difference, least squares)
4. Neural Geometry 2611.26832 (geometry as signal, no output labels)

OPEN CHECK:
Which sense do you want deep: A proof, B ARC, C equivariance, D latent?
```

## Pull 4 (arrived as plain text, not fenced)

```
GEOMETRIC ALGEBRA / CLIFFORD NETWORKS — PULL 4 — 2026-12-20

CORE OBJECT:
Multivector = scalar + vector + bivector (plane) + trivector (volume) + ...
Cl(3,0): 1 + 3 + 3 + 1 = 8 dims
Projective GA G(3,0,1): 16 dims, points/lines/planes + transformations unified

Geometric product: uv = u.v + u^v
  u.v = inner, symmetric, alignment / scalar
  u^v = outer, antisymmetric, oriented plane / rotation generator
One product carries magnitude + orientation. Scalarization throws orientation away.

== ARCHITECTURES ==
1. GATr arXiv:2305.18415, NeurIPS 2023
   Geometric Algebra Transformer
   Inputs/outputs/hidden states = multivectors in projective GA G(3,0,1), 16-d
   Objects and operators in same representation
   E(3)-equivariant by construction
   https://arxiv.org/abs/2305.18415

2. CGENN arXiv:2305.11141, NeurIPS 2023 Oral
   Clifford Group Equivariant Neural Networks
   Ruhe, Brandstetter, Forre
   O(n)- and E(n)-equivariant parameterization via Clifford algebras
   Message passing; reported 0.0039 vs EGNN 0.0070 / SEGNN higher [task in paper]
   https://arxiv.org/abs/2305.11141

3. CS-CNN arXiv:2402.14730, ICML 2024 PMLR 235:61203-61228
   Clifford-Steerable CNNs, E(p,q)-equivariant
   Multivector fields on pseudo-Euclidean R^{p,q}
   Covers E(3) on R^3 and Poincare on Minkowski R^{1,3}
   O(p,q)-steerable kernels parametrized implicitly via CGENN
   https://arxiv.org/abs/2402.14730

4. L-GATr arXiv:2405.14806, NeurIPS 2024
   Lorentz-equivariant GA Transformer, high-energy physics
   GA over 4D spacetime, equivariant under Lorentz group
   2026 follow-up claim: SOTA across wide LHC ML tasks
   https://arxiv.org/abs/2405.14806

5. CliffordNet / 【entity-CAN¦canonical_name=CAN】 arXiv:2601.06793 (2026-01-11, rev 2026-02-15)
   Vision backbone purely in GA, no separate mixing/memory modules
   Unified interaction from geometric product uv = u.v + u^v
   Nano: 77.82% CIFAR-100, 1.4M params
   Code: github.com/ParaMind2025/【entity-CAN¦canonical_name=CAN】
   https://arxiv.org/abs/2601.06793

== WHEN DOES IT ACTUALLY WIN? ==
- When Do GA Layers Beat Scalarization? arXiv:2607.06634 (2026-07-07)
  Cl(3,0) primitives exactly SO(3)-equivariant,
  learn synthetic 3D vector laws from few samples
  Finding: not useful for low-order / shallow targets,
  useful precisely when target composes elements in depth
  https://arxiv.org/abs/2607.06634

- Survey arXiv:2610.30121 (2026-10-21)
  Zhong, Fong, Wang, Allen-Blanchette
  Building blocks, equivariance, domains, performance, software
  Conclusion: GA nets NOT universally superior to well-tuned
  non-GA equivariant baselines
  Open: algebra selection, numerical stability,
  scalable implementation, reproducible evaluation
  https://arxiv.org/abs/2610.30121

== MAP TO PRIOR PULLS ==
C equivariance: GA is one parameterization of equivariance,
  alternatives = e3nn irreps, EGNN scalarization, SEGNN steerable
D latent: multivector grades = structured latent subspaces,
  principal/orthogonal split is unstructured by comparison
B ARC: D4 is finite subgroup; GA would build rotation/reflection in,
  no strong ARC result found in this pull [absence, not disproof]
A proof: GA represents constructions, does not verify them;
  verifier still external (DDAR/Lean)

DECISION RULE:
Use GA when: data is points/vectors/planes/rotations,
  symmetry group is known, composition depth matters, samples scarce
Skip GA when: scalar invariants suffice, symmetry unknown/wrong,
  scale/throughput dominates, baseline is well-tuned e3nn/EGNN

READ ORDER:
GATr 2305.18415 -> CGENN 2305.11141 -> CS-CNN 2402.14730
-> Beat Scalarization 2607.06634 -> Survey 2610.30121
```

## Deep pull, geometric reasoning A-D

```
GEOMETRIC REASONING — ALL — DEEP PULL — 2026-12-20
A formal proof | B ARC grid | C equivariance | D latent geometry

== A. FORMAL PROOF ==
Mechanism: neural proposes exogenous terms, symbolic engine verifies.
Auxiliary construction = infinite branching point.

- AlphaGeometry, Nature 2024, doi:10.1038/s41586-024-06747-5
  LM trained from scratch on synthetic theorems/proofs, no human demos
  Dependency difference -> ~10M synthetic proof steps with auxiliary points
  LM proposes points/lines/circles -> DDAR deduction closes proof
  25/30 olympiad problems
  https://www.nature.com/articles/s41586-024-06747-5

- AlphaGeometry2 arXiv:2502.03544, JMLR 26(241) 2025
  Gemini-architecture LM + DDAR2 (C++) + SKEST search:
  Shared Knowledge Ensemble of Search Trees, knowledge-sharing across trees
  42/50 IMO-AG-50, 84% IMO geometry 2000-2024 vs 54% 【entity-AG1¦canonical_name=AG1】
  Greedy, no tree search: only 2/26 auxiliary-construction problems
  => search, not just model, is the gain
  https://arxiv.org/abs/2502.03544

- AlphaProof + AG2, IMO 2024
  4/6 problems, 28/42, silver threshold
  AlphaProof: Lean prover, RL from verified outcomes, 2-3 days test-time RL/problem
  Combinatorics P3/P5 unsolved

- GeoSym127K arXiv:2605.16371, NeurIPS 2026
  Symbolic manifolds + CCA visual grounding + analytic solvers
  Symbolically verifiable synthesis, SFT + exact-match GRPO
  https://arxiv.org/abs/2605.16371

Check A: verifier is exact. Failure = search misses construction, not hallucinated proof.

== B. ARC / GRID ==
Mechanism: recursive refinement of latent + candidate, or object/DSL search.
Scores are NOT comparable across public / semi-private / voting pipelines.

- HRM arXiv:2506.21734, 27M
  Claim 41% ARC-AGI-1, 1,000 training tasks
  ARC Prize check: 32% semi-private ARC-AGI-1
  Hidden drivers: augmentation / ensembling / data, not only hierarchy
  https://arcprize.org

- TRM arXiv:2510.04871, 7M, single 2-layer net, hidden 512
  Latent scratchpad + solution embedding, draft-revise recursion,
  no autoregressive decoding
  ARC-AGI-1 44.6% vs HRM 40.3% | ARC-AGI-2 7.8% vs 5.0%
  Sudoku-Extreme 87.4% vs 55.0% | Maze-Hard 85% vs 75%
  https://arxiv.org/abs/2510.04871

- TRM audit arXiv:2512.11847
  1,000-sample test-time augmentation + majority vote
  = +~11 points Pass@1 over single-pass canonical
  => report single-pass and voting separately, always
  https://arxiv.org/abs/2512.11847

- Test-time training family (【entity-ARChitects¦canonical_name=ARChitects】, MindsAI, Akyurek)
  Per-task updates, often LoRA, train from scratch at test time
  May 2026 snapshot: ARC-AGI-1 47-55.5%, ARC-AGI-2 12.6-24%
  Small grid solvers HRM/TRM: 40-45% / 5-8%
  Frontier LLMs semi-private ARC-AGI-2: GPT-5.5 85%, GPT-5.4 Pro 83.3%,
  Gemini 3.1 Pro 77.1% [different cost/compute regime]

- Small Transformer refresh 2026
  8 layers, SwiGLU, RMSNorm, NorMuon, 3D RoPE, per-task embeddings
  44% ARC-AGI-1 public eval, 1.5h test-time training
  => TRM gain may be training regime, not recursion alone

- Compositional Neuro-Symbolic arXiv:2604.02434
  Objects -> neural prior over DSL atomic patterns -> consistency filter
  ARC-AGI-2 public 16% -> 24.4% over base Grok-4 solver
  https://arxiv.org/abs/2604.02434

- ERD, GRaM @ ICLR 2026
  Example pair = latent difference vector
  Task transform = mean difference = least-squares shared linear relation
  https://openreview.net/pdf?id=806HUH0uQn

Check B: separate architecture / augmentation / voting / test-time training / data.

== C. EQUIVARIANCE ==
Mechanism: symmetry built into weights. Transform input -> output transforms same way.
Exact equivariance = zero-shot over whole group, if dynamics truly has that group.

Core stack:
- EGNN 2021 | SE(3)-Transformer 2020 | SEGNN 2022 steerable features
  GATr 2023 geometric algebra | e3nn Euclidean NNs, rotation/translation/inversion
- NequIP: E(3)-equivariant convolutions on geometric tensors, not scalars only
  Interatomic potentials, data-efficient
- MACE: equivariant many-body message passing, MD17 SOTA, fewer params

2026:
- EPiC arXiv:2612.16752 (2026-12-10)
  Force-field-aligned E(3)-equivariant path complex
  Molecular energy/force/future position, MD17/rMD17
  Interaction order + atom roles + geometric context explicit
  https://arxiv.org/abs/2612.16752

- Exact equivariance, kept through training
  Equivariant encoder E + predictor f, group G, orthogonal rho(g)
  One-step prediction relMSE exactly invariant across G
  Fitting restricted orientations determines whole group
  Vector-Neuron/e3nn parametrize intertwiner space intrinsically

- SIM(3) shape completion arXiv:2509.26631
  Pose+scale agnostic canonicalization
  https://arxiv.org/abs/2509.26631

- Group-Equivariant Poincare CNNs arXiv:2607.00556
  Hyperbolic + C4/D4
  https://arxiv.org/abs/2607.00556

- O(2) ViTs arXiv:2606.27864 | PDINet projective equivariance, NeurIPS 2025
  https://arxiv.org/abs/2606.27864

- Foundations arXiv:2607.03798
  Order-equivariant NNs unify GNN + sheaf NN, vector bundles over face posets
  https://arxiv.org/abs/2607.03798

- Identifiable equivariant = layerwise equivariant arXiv:2601.21645, ICML 2026
  https://arxiv.org/abs/2601.21645

- Algebraic priors, GRaM 2026 PMLR 326:5-31
  Parameter-free approx equivariance vs complex exact architectures

Check C: exact vs approximate, and is symmetry real in task or imposed wrong?

== D. LATENT GEOMETRY ==
Mechanism: reasoning = trajectory / manifold / subspace in hidden space.

- Geometric Reasoning in Embedding Space arXiv:2504.02018
  GNNs/【entity-Transformers¦canonical_name=Transformers】 learn geometric constraints in embeddings
  https://arxiv.org/abs/2504.02018

- Latent Semantic Manifolds arXiv:2603.22301 (2026-03-17)
  Hidden states = Riemannian submanifold, Fisher information metric
  Tokens = Voronoi regions; 6 architectures 124M-1.5B
  Hourglass intrinsic dimension, curvature, linear gap slope 0.87-1.12, R2>0.985
  https://arxiv.org/abs/2603.22301

- Geometric Signatures of Reasoning arXiv:2607.01571
  CoT = discrete curve in R^d; spectral/positional/kinematic functionals
  Geometry predicts task hardness
  https://arxiv.org/abs/2607.01571

- Geometric Decomposition arXiv:2612.28819 (2026-12-17)
  Compact SVD: principal direction + orthogonal subspace
  Train on both, beats final-answer-only reward on math
  https://arxiv.org/abs/2612.28819

- Neural Geometry as Learning Signal arXiv:2611.26832
  Representation geometry as signal, no output supervision
  https://arxiv.org/abs/2611.26832

- RiemannInfer
  Riemannian geometry over attention hidden states, optimize reasoning paths

- SpatialStack arXiv:2603.27437 | Chain-of-Spatial-Thoughts arXiv:2608.10278
  Geometry-language fusion / Space Tokens for 3D VLM reasoning
  https://arxiv.org/abs/2603.27437
  https://arxiv.org/abs/2608.10278

Check D: descriptive geometry vs causal control. Correlation with hardness != steering works.

== CROSS-LINKS ==
A+B: neural proposes, exact checker filters (DDAR / DSL consistency)
B+D: ERD transform-as-difference; TRM latent scratchpad refinement
C+D: equivariant encoder/predictor -> latent world model with provable symmetry
A+D: auxiliary construction = exogenous term; latent principal direction != proof step
C+B: D4 dihedral augmentation in ARC = approximate equivariance, learned not built-in

SYNTHESIS CLAIM TO TEST:
Geometric reasoning gains come from constraint structure
(exact verifier, built-in symmetry, recursive refinement, latent subspace),
not scale alone. Each family must report compute + search/voting budget.

READ ORDER:
TRM 2510.04871 -> TRM audit 2512.11847 -> AG2 2502.03544
-> Exact equivariance -> Latent manifolds 2603.22301
-> Geometric decomposition 2612.28819
```

## Pull 5

```
PULL 5 — 2026-12-20
E sheaf/topological | F RWKV / xLSTM / BDH

== E. SHEAF / TOPOLOGICAL ==
Sheaf idea: each node/edge has own vector space (stalk),
restriction maps translate between them.
Global section = assignment locally consistent everywhere.
GNN diffusion assumes neighbors should agree; sheaf learns how they disagree.

- Neural Sheaf Diffusion arXiv:2202.04579, NeurIPS 2022
  Bodnar et al.
  Heterophily + oversmoothing = same problem:
  wrong sheaf geometry on graph
  Right sheaf -> avoid both, even infinite-time diffusion
  Hierarchy of sheaves, provable which classifications solvable
  https://arxiv.org/abs/2202.04579

- Foundations: Unifying Graph + Sheaf NNs arXiv:2607.03798, ICML 2026
  Maruyama; order-equivariant NNs (OENN)
  Equivariant vector bundles over face posets
  Extends geometric DL beyond group actions, unifies topological DL
  https://arxiv.org/abs/2607.03798

- Neural Networks as Local-to-Global arXiv:2603.14831 (2026-03)
  Bosca, Ghrist
  Any feedforward ReLU net = cellular sheaf on path graph
  Vertex per intermediate quantity, restriction map per affine/activation/output
  Enables bidirectional computation + local learning framing
  https://arxiv.org/abs/2603.14831

- Sheaf-Theoretic Perspective arXiv:2601.21207 (rev 2026-07)
  Cellular sheaf for local consistency / harmonicity
  of node features + edge weights in graph attention
  https://arxiv.org/abs/2601.21207

- Sheaf NNs on SPD Manifolds, ICML 2026 PMLR 306:97981-98013
  First sheaf NN native on SPD manifold, dual-stream
  SOTA 6/7 MoleculeNet, depth robustness

Topological DL: signals on simplicial/cell/combinatorial complexes,
not only nodes+edges. Triangles, voids, higher-order interaction explicit.

- ETNN, ICLR 2025
  E(n)-equivariant topological NNs on combinatorial complexes
  Unifies graph/hypergraph/simplicial/path/cell
  QM9 molecules + air pollution land-use

- TopoMamba 2025
  SSM/Mamba for simplicial complexes
  Cora 86.50%; Pubmed 13-16x faster/epoch than SCN/SCCNN

- CCNN arXiv:2610.03169
  Cup and Cap Topological NN, vs SCN/SCCN/SCCNN simplicial baselines
  https://arxiv.org/abs/2610.03169

- AUDIT: No Triangulation Without Representation
  arXiv:2605.06467, NeurIPS 2026 Datasets
  MANTRA expanded 55K manifold triangulations
  Plain GNNs match/beat higher-order models with right encoding
  Graphormer Hasse+RWPE 96.85% balanced acc.
  One subdivision/refinement step -> below Euler heuristic, then chance
  => models learn representation, not intrinsic topology yet
  https://arxiv.org/abs/2605.06467

Check E: sheaf/topology gain vs encoding gain? Test subdivision invariance.

== F1. RWKV-7 ==
- RWKV-7 Goose arXiv:2503.14456 (2025-03)
  Peng et al., BlinkDL; 2.9B
  Constant memory, constant time/token, no KV cache, parallel training
  Generalized delta rule: vector-valued gating,
  in-context learning rates, relaxed value replacement
  Selective erasure + replacement in fixed matrix state per head
  Claim: state tracking beyond TC0, all regular languages
  3B SOTA multilingual, matches 3B SOTA English, less training data
  https://arxiv.org/abs/2503.14456

- State Tuning arXiv:2504.05097
  Test-time scaling by tuning state, not weights
  https://arxiv.org/abs/2504.05097

- Meta-State arXiv:2504.08247
  RWKV-7 meta-learner MoE, millions of states,
  Self-State Encoder replaces FFN
  https://arxiv.org/abs/2504.08247

- RWKV-7 G1k, 2026-10-01 announcement
  13B state = 61x64x4096 = ~16M numbers, fixed
  All reasoning inside constant state

== F2. xLSTM ==
- xLSTM arXiv:2405.04517, 【entity-Beck¦canonical_name=Beck】, Hochreiter et al., NXAI
  Exponential gating + new memory structure
  sLSTM: scalar memory, scalar update, head-wise memory mixing,
    normalizer state; sequential, state-tracking
  mLSTM: matrix memory, covariance update rule,
    fully parallelizable, associative recall
  Residual xLSTM blocks stacked
  Code: github.com/NX-AI/xlstm
  https://arxiv.org/abs/2405.04517

Distinction: sLSTM = track state, mLSTM = store associations.
Same split as RWKV delta rule vs attention KV.

== F3. BDH ==
- Dragon Hatchling arXiv:2509.26507 (2025-09-30), Pathway
  Scale-free network of n locally-interacting neuron particles
  Linear attention over high-dim positive sparse neuron field,
  replaces softmax attention + dense MLP
  Attention-based state-space sequence model, brain-model representation
  Claim: rivals GPT-2 Transformer 10M-1B, same params/data,
  language + translation, Europarl byte-level
  Monosemanticity even <100M
  Code: github.com/pathwaycom/bdh
  https://arxiv.org/abs/2509.26507

- AUDIT 2026:
  Strongest evidence = next-byte loss parity, gated BDH-GPU'
  vs GPT-2-like Transformer-XL, 25M-800M, one Europarl setup
  Criticism: Sudoku-Extreme reproducibility, baseline age/scale,
  undertrained at 25M/100M tokens for generation quality
  Parameter-matched TinyShakespeare reimplementation 2026-07:
  natural BDH 1.59M vs Transformer 0.82M wins, size confound open
  Pathway 2026-08 claim: BDH-CQ 150M, 29.5% pass@2 ARC-AGI-1 public,
  ~$0.00070/task [vendor claim, verify independently]

== CROSS-LINKS ==
E+F: TopoMamba = topological complex + SSM state
F internal: RWKV delta / mLSTM covariance / BDH sparse state
  all = fixed-size associative memory, different write rule
  Write rule is the architecture: erase-replace vs covariance vs Hebbian-like local
E vs C: sheaf restriction = learned translation between local frames;
  equivariance = fixed translation by group action
B link: BDH-CQ ARC claim vs TRM 44.6% ARC-AGI-1, compare pass@k + cost + voting

READ ORDER:
Sheaf Diffusion 2202.04579 -> No Triangulation 2605.06467
-> RWKV-7 2503.14456 -> xLSTM 2405.04517 -> BDH 2509.26507
```

================ PART 2: INPUT, END ================
