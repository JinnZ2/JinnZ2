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
