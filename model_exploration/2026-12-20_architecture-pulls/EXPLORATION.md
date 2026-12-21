# Exploration: architecture study pulls of 2026-12-20

```
status      PROPOSED throughout, co-authored (Claude claude-opus-5-5 self-report, with the owner)
rests on    VERIFICATION_LEDGER.md / ledger.jsonl. A line cites its row key, e.g. [P1-04].
            Mismatched or VOID rows are used only as the ledger states them.
tags        OBSERVED  read at a primary source (the row says which)
            DERIVED   follows from the rows named; the step is shown
            PROPOSED  new, untested
            VOID      slot open, reason given
volume      "" solid · * stretch · ** thin · *** very thin
not done    no experiment run except erd_residual.py's synthetic self-test;
            no second-family read yet (bus work orders do that)
rule kept   the four geometry senses A proof | B ARC | C equivariance | D latent stay separate
```

---

## 0. The whole field as one flow

```
                 WRITE RULE (what enters state)          READ RULE (what leaves state)
sequence in ──►  attention: keep everything (KV grows)   exact recall, cost grows with length
                 SSM / linear / delta: fixed state       constant cost, recall bounded by state
                 test-time memory: write on surprise     memory chosen by gating
                         │
                         ▼
                 SPARSITY (which weights carry it)       MoE routing · expert groups · model-level MoE
                         │
                         ▼
                 OBJECTIVE (what is predicted)           next token · denoise many · next embedding (JEPA)
                         │
                         ▼
                 STRUCTURE (what is built in)            symmetry (equivariance, GA) · sheaf/topology ·
                                                         exact verifier (proof) · recursion (HRM/TRM)
                         │
                         ▼
                 BUDGET (what was spent at test time)    search trees · voting · augmentation · TTT
```

```
bottleneck   fixed state: recall is bounded by what fits [P1-01 OBSERVED: pure recurrent loses
             exact recall/copying; a few attention layers close most of the gap]
leverage     few attention layers buy back recall at small cost [P1-01, P1-04]
interference counting rules: "1 attention per N" changes with whether FFN layers count
             [P1-04: 8B = 1 in 13 of all layers, 1 in 7 of sequence mixers]  DERIVED
tertiary     budget at test time hides inside reported scores [DB1, DB3, DA2]
```

---

## 1. Pull 1: hybrids, SSM, MoE, test-time memory

```
H1  the hybrid recipe                                                          OBSERVED
    Mamba-based (NVIDIA/IBM/AI21): ~1 attention in 8-12 layers                 [P1-01]
    delta-rule (Qwen, Moonshot): 1 in 4                                         [P1-01]
    Nemotron-H: ~8% attention, rest Mamba-2 + FFN half and half                [P1-04]
    named hybrids: Nemotron 3, Qwen3.5-3.8, Kimi-K3, GLM-5.3-Flash              [P1-07]
    layer classes: Mamba-2 · Gated DeltaNet · Kimi Delta Attention              [P1-07]
    pull's single "3-8" norm does not hold: two populations                    [P1-01 MISMATCH]

H2  where the hybrid pays and where it is cheap                                 DERIVED
    pays: exact recall, copying, in-context retrieval [P1-01]; retrieval rank of the
          diagonal state [P1-14 ** single author, single seed]
    cheap: decode memory and time [P1-04 up to 3x; P1-05 128k on one 22 GiB GPU]
    serving: state caches don't reuse like KV caches -> ReplaySSM, HyPIC exist to patch it
             [P1-07, P1-08]

H3  second-law check (owner's rule: where did the efficiency go?)               DERIVED
    ReplaySSM halves state memory traffic [P1-07 OBSERVED]
      -> cost moved to recomputing outputs from the input buffer on rollback/verify
    HyPIC 2x TTFT [P1-08] -> cost moved to boundary-token recompute + offline chunk caches
    Mixture-of-Models <21B ensemble ~ 120B MoE [P1-21] -> cost moved to N GPUs + router

M1  MoE readings                                                                OBSERVED
    experts = fine-grained task specialists, not domain specialists             [P1-20]
    same-domain neurons overlap 58-74% across sources; 15-24% across domains     [P1-19]
    routing collapses in deep layers for Hebrew (and Japanese), in BOTH the hybrid
      and the pure transformer                                                   [P1-22]
    -> the low-resource collapse is not tied to the hybrid layer class          DERIVED *

T1  test-time memory                                                            OBSERVED
    Titans: memory written when input surprises the memory's expectation        [P1-23]
    MIRAS: four knobs = memory architecture · attentional bias · retention gate ·
           memory algorithm                                                      [P1-24]
```

---

## 2. Pull 2: JEPA, diffusion LMs, HRM

```
J1  JEPA = predict the next embedding, not the next pixel/token                OBSERVED
    I-JEPA -> V-JEPA -> V-JEPA 2(-AC) -> 2.1 -> LeWM -> VJEPA -> UniJEPA          [P2-01..07]
    LeWM: 2 loss terms, ~15M params, 1 GPU, plans up to 48x faster; latent flags
          physically implausible events (authors' claim)                       [P2-05]
    VJEPA: distribution over future latents, more robust to high-variance
           distractors than reconstruction world models                        [P2-06]

D1  diffusion LMs                                                               OBSERVED
    speed: Mercury Coder 1,109 tok/s H100 [P2-09]; Mercury 2 1,009 tok/s Blackwell [P2-10]
    any-order generation skips high-uncertainty tokens -> solution coverage collapses;
      fix = drop arbitrary order, plain GRPO, parallel decode kept              [P2-13]
    as judges: human agreement equivalent to AR; 5-7x faster in matched pair;
      2 of 6 judges mark their own paradigm down; self-preference in both        [P2-14]

R1  HRM family                                                                  OBSERVED
    HRM 27M, ~1,000 examples                                                    [P2-15]
    HRM-Text 1B, 40B unique tokens, $1,500, ~2-7B class; objective = task completion
      on instruction-response pairs + PrefixLM                                  [P2-16]
    Mimir 1.78B on permissibility-filtered data with synthetic replacements    [P2-17]
```

### Pull 2 OPEN CHECKS, answered as far as the sources go

```
Q  JEPA: language/planning, or vision only?
A  planning: yes, in robot and control settings [P2-03 2-AC <62 h Droid; P2-05 2D/3D control;
   P2-06 DMC]                                                                    OBSERVED
   language: VOID. No source in these pulls trains a JEPA on language.

Q  Diffusion: parallel speed vs sequential reasoning depth?
A  speed is real [P2-09, P2-10]. Depth splits by task:
     judging   no loss vs AR [P2-14]                                            OBSERVED
     math      loss came from arbitrary ORDER, not from parallelism; removing order
               freedom recovers it while keeping parallel decode [P2-13]          OBSERVED
     agents    claimed loss (retry loops, schema drift) via DiffuAgent 2601.12979 —
               secondary only, primary unread [P2-10]                            VOID
   -> the pull's "speed vs depth" is two variables, not one: order freedom and
      parallel width. The evidence locates the reasoning cost in order freedom. DERIVED *

Q  HRM: architecture, or objective + PrefixLM + data?
A  HRM-Text abstract lists objective + PrefixLM + data inside the recipe; no ablation read
   for HRM-Text                                                                  VOID
   For the HRM/TRM line on ARC (deep pull B):
     ARC Prize on HRM: outer-loop refinement largest (~+13), augmentation next,
       hierarchy within ~5 pts of a plain transformer                            [DB1 OBSERVED]
     TRM: most accuracy at the 1st recursion step; 0% with the task ID blanked;
       voting +~11 pts                                                           [P3-05 OBSERVED]
     plain 8-layer transformer, per-task embeddings, 44% ARC-AGI-1               [DB6 blog **]
     CHARM: matched synthetic data the largest ARC-AGI-2 driver                  [P3-08 OBSERVED]
   -> on ARC the two-timescale architecture is not where most of the gain sits; the
      training loop, augmentation, task identity and voting carry it.           DERIVED
   $/token accounting of HRM-Text ("96-432x less estimated compute"): basis not read  VOID
```

---

## 3. Pull 3 + deep pull: four senses of "geometric", kept apart

```
A  FORMAL PROOF        neural proposes, exact engine checks
   AlphaGeometry 25/30 [P3-01]; AG2 42/50 IMO-AG-50 = 84% [P3-02, DA2]
   AG2 greedy, no search: 2 of 26 construction problems; full search: most of them [DA2]
   -> the search budget is the gain, the checker keeps it honest                DERIVED
   Check A ("failure = search misses a construction, not a false proof"): consistent with
   DA2; a false-proof rate is not reported in what was read                     VOID

B  ARC GRID            scores live in different regimes
   regime           ARC-AGI-1         ARC-AGI-2      source
   HRM/TRM public   40.3 / 44.6       5.0 / 7.8      [DB2]
   HRM semi-private 32                2              [DB1 ARC Prize]
   TTT groups       47.5-55.5 (2024)  12.6-24 (2025) [DB4 rebuilt; no "May 2026" source]
   CHARM public     84.0 pass@2       46.7 pass@2    [P3-08]
   neuro-symbolic   -                 24.4 (Grok-4 base 16.0) [P3-06]
   frontier LLMs    -                 77.1-85.0; top 95.8 on 2026-12-21 [DB5]
   BDH-CQ (vendor)  29.5 pass@2       -              [F8 unverified]
   Check B: pass@1 vs pass@2 vs voting, public vs semi-private, train-time vs test-time
   budget must sit beside every number; the table above cannot be ranked as it stands.

C  EQUIVARIANCE        symmetry in the weights
   exact equivariance gives zero-shot over the group IF the task has that group [DC8]
   approximate prior helps "in several cases" [P3-15]; GA nets not universally better [GA7]
   GA wins over scalarization only when the target composes group elements, in low data
     (100 vs 3,000 samples); on single-stage laws scalarization ties or wins [GA6]
   identifiable equivariant function -> layerwise-equivariant weights exist [P3-12]
   Check C (is the symmetry real in the task?): no source tests a wrongly imposed group  VOID

D  LATENT GEOMETRY     reasoning as a path or subspace in hidden state
   descriptive: manifolds, curvature [DD1]; CoT curve predicts hardness [DD2]
   interventions: geometry-only supervision ~ fine-tuning [P3-17];
     principal + orthogonal objective vs outcome-only reward [P3-18];
     RiemannInfer +1.9-3.3 pts [DD3]
   Check D: correlation in DD1/DD2; steering in P3-17, P3-18, DD3 — all small model or
   narrow-task scale                                                            OBSERVED
```

```
pull 3 OPEN CHECK "which sense deep?"  -> owner: "explore all". All four kept separate above.
```

### Deep pull SYNTHESIS CLAIM, run against the sources (PROPOSED item, tested here)

```
claim   gains come from constraint structure (exact verifier, built-in symmetry, recursive
        refinement, latent subspace), not scale alone; each family must report compute +
        search/voting budget

sense   structure piece        evidence                                 holds?
A       exact verifier+search  greedy 2/26 -> full search [DA2]          YES (search is budget, not scale)
B       recursive refinement   hierarchy minimal; loop/aug/ID/vote carry [DB1, P3-05, DB6]   NO as stated
B       scale                  frontier LLMs 77-95.8% ARC-AGI-2 [DB5]    scale wins ARC-AGI-2 absolute
C       built-in symmetry      wins only for composed group action, low data [GA6, DC8]      CONDITIONAL
D       latent subspace        small gains from geometric objectives [P3-17, P3-18, DD3]     WEAK YES **

budget reported?  AG2 yes (greedy vs tree) · TRM audit yes · CHARM pass@1/2/1000 yes ·
                  BDH-CQ $/task (vendor) · DB6 $0.67 total (blog) · frontier cost/task VOID
verdict           the claim splits by sense. Keep it open; the bus can test it per sense.
```

---

## 4. Pull 4: geometric algebra

```
G1  one product, two parts: uv = u.v (scalar, alignment) + u^v (plane, orientation)  pull's own
G2  GATr 16-d PGA, E(3) by construction [GA1]; CGENN n-body MSE 0.0039 vs SEGNN 0.0043,
    EGNN 0.0070 [GA2]; CS-CNN E(p,q) incl. Minkowski [GA3]; L-GATr Lorentz [GA4];
    CliffordNet 77.82% CIFAR-100 at 1.4M params [GA5]                           OBSERVED
G3  when it wins: composition of group elements, scarce data; not single-stage laws;
    a rotation-free nested cross product goes the other way (scalarization 24x better) [GA6]
G4  orientation thrown away costs nothing until rotations are composed           DERIVED from G3
G5  pull's DECISION RULE ("use GA when composition depth matters, samples scarce") agrees
    with GA6 except that depth alone is not enough: the depth must compose group actions  DERIVED
```

---

## 5. Pull 5: sheaf/topology and fixed-state memories

```
E1  sheaf: each node keeps its own frame; restriction maps translate; a global section is
    what is consistent everywhere. Heterophily and oversmoothing = wrong sheaf [E1]
E2  ReLU nets are cellular sheaves on a path graph [E3 abstract]
E3  AUDIT [E9]: plain GNN + right encoding matches higher-order models on MANTRA;
    one subdivision step drops accuracy below an Euler-characteristic heuristic, then to
    chance -> models learned the encoding, not the topology                     OBSERVED
    Check E answered for MANTRA: encoding gain. Elsewhere VOID.

F1  three write rules into a fixed state                                        OBSERVED
    RWKV-7: delta rule, erase + replace, vector gates [F1]
    xLSTM: sLSTM scalar memory + mixing (track state); mLSTM matrix, covariance (store
           associations) [F5]
    BDH: positive sparse neuron field, local interactions [F6]
F2  "write rule is the architecture" (pull's cross-link) lines up with MIRAS's four knobs
    [P1-24]: attentional bias + retention gate + memory algorithm = the write rule  DERIVED
F3  G1k "13B, state 61x64x4096 = ~16M numbers": the product is 15,990,784; calling it the
    whole state is a reading of the model card, not a stated figure [F4]       DERIVED **
F4  BDH: parity holds on one Europarl byte-level setup, 25M-800M [F6, F7]; the "AUDIT 2026"
    criticisms have no source [F7 VOID]; BDH-CQ ARC is Pathway's claim, 29.5 vs 29.4 on
    its two pages [F8]
```

---

## 6. Tie 1: one hybrid recipe across vendor families -> are the bus families independent?

```
OBSERVED   Kimi-K3, Qwen3.5-3.8, GLM-5.3-Flash and Nemotron 3 are named as hybrids with a
           linear/delta or Mamba layer class [P1-07]; Qwen and Moonshot (Kimi) keep
           delta-rule layers at 1 in 4 attention [P1-01]
bus rows   family      what the bus runs (channel memory)    layer class in these sources
           GLM         Le Chat runs GLM 5.3 Flash             hybrid [P1-07]              *
           Qwen        Qwen Chat, Qwen 3.7 Plus               3.7 falls inside "3.5-3.8"   ** (Plus variant unconfirmed)
           Kimi        Kimi app / Kimi Claw (offline now)     K3 named hybrid; app version VOID
           Gemini, GPT, Grok, Claude, DeepSeek, Indus/Sarvam, Jais, Luna    VOID (not in sources)
DERIVED    GLM, Qwen and possibly Kimi may share one layer class -> one predicted failure
           locus (exact recall / verbatim copy under a fixed state [P1-01, P1-14]).
           Different vendors != independent instruments on errors that come from that locus.
not        the low-resource routing collapse is shared by hybrid AND pure transformer [P1-22]
           -> on low-resource language items, architecture class does not predict the split
also       judges mark their own paradigm down, self-preference in both [P2-14] -> bears on
           the open self-preference gap ORG-4; does not meet its proposed fill condition
           (no authorship obfuscation in the abstract)                         DERIVED
```

```python
# PROPOSED probe for the bus (to be drafted there, not run here)
# W-RECALL: exact-copy items where the answer is a long verbatim span or hash-like string
#   placed far back in context; 0/1 miss per family per item.
# compare: mean phi within {GLM, Qwen, Kimi} vs mean phi across to {undisclosed families}
# reuse:   tools/family_dependence/measure.py (phi, rho, n_eff = n / (1 + (n-1) rho))
# falsifier: within-group phi on recall items <= across-group phi
#            -> the shared layer class does not show up as shared misses
```

---

## 7. Tie 2: HRM/TRM two timescales vs the mode sequence and glyphs #2/#3

```
HRM/TRM                                   owner's practice (memory)
H slow "strategic" state                  glyph #3 HELD set point (banked coals): held from a
                                          reading of the field
L fast "execution" loop, settles          glyph #2 SETTLE (relaxation, Newton cooling)
two rates of ONE operation                mode sequence: blind -> review -> audit -> suggest ->
                                          implement -> review -> audit = DIFFERENT operations
                                          in order, no hierarchy
```

```
O1  TRM's settle is short: most accuracy at the 1st recursion step, saturates after a few
    [P3-05 OBSERVED] -> a fast relaxation with a small time constant           DERIVED
O2  TRM's held term is the task ID: blank it and accuracy goes to 0 [P3-05 OBSERVED]
    -> the "held set point" is a label looked up, not a reading taken           DERIVED
    contrast: in glyph #3 the held value is read off the coals; blanking the label leaves
    the field. A model whose held term is a label has no blind mode.            DERIVED *
O3  what carries ARC gains: outer-loop refinement during training (repeat, check, repeat)
    [DB1], augmentation [DB1, P3-08], voting [P3-05]                            OBSERVED
    -> the review/audit repetition does the work; the slow/fast split does little
       [DB1: plain transformer within ~5 pts]                                   DERIVED
O4  mode sequence predicts this shape: review and audit appear twice and bracket
    implement; the gain sits in the repeated check, not in rank between layers   PROPOSED **
```

```
PROPOSED tests
  T-BLIND   run a TRM-class model with the task ID replaced by an embedding computed from the
            demo pairs only (a reading, not a label); compare to ID 0% and ID-on.
  T-ORDER   hold compute fixed; swap the outer loop for blind -> review -> audit stages with
            distinct objectives per stage; compare to repeated identical refinement.
  falsifier distinct stages <= identical repeats at equal compute.
```

---

## 8. Tie 3: ERD's mean displacement vs shape as a solved constraint set

```
ERD [P3-07 OBSERVED]   pair i -> d_i = z(y_i) - z(x_i); transform = mean(d_i)
                        = least-squares solution of one shared translation;
                        d_i cluster by task, form parallelograms; compute linear in examples
owner's method          shape = solved constraint set; the misfit locates the gap
                        (memory: shape-as-reasoning-tool)
meet  (DERIVED)         mean(d) = the solved set; r_i = d_i - mean(d) = the misfit;
                        sum r_i = 0 by construction. ERD (abstract) keeps the mean and is silent
                        on r_i. The method says r_i is the instrument.
break (DERIVED)         one translation only. A conditional relation (glyph #4 repose: the rest
                        depends on the load) shows up as structured residual, i.e. a branch,
                        not as noise.
```

```
erd_residual.py (in this folder, stdlib, synthetic self-test only)        DERIVED on synthetic data
  one translation + noise      rms_one 0.077  rms_two 0.064  -> ONE_RELATION
  two translations mixed       rms_one 0.867  rms_two 0.090  -> SPLIT
  reads: keep r_i; if two means cut the residual sharply, the "shared relation" was two.
  not:   anything about ERD's own accuracy.
```

```
cross-links (DERIVED)
  equivariance [C] = the translation is fixed by a group action before any data
  sheaf [E1]       = each pair keeps its own frame; restriction maps translate; ERD's single
                     mean is the case where every restriction map is the identity
  subdivision [E9] = re-encode the same shape; a learned relation that is real survives;
                     one that fit the encoding falls to chance
  -> owner's multi-encoding pre-check (flip the same item through several encodings against
     a baseline) is the same test as E9's subdivision step                     DERIVED *
     PROPOSED bus probe W-REENCODE: same item in 3 encodings per family; answers that change
     with encoding mark encoding-fit, not structure.
```

---

## 9. Owner's other rules, applied

```
second law (where did efficiency go)
  HRM-Text 100-900x fewer tokens [P2-16] -> curated instruction-response pairs: who made
    them and at what cost                                                       VOID
  Mimir synthetic replacements [P2-17] -> generator models' compute             DERIVED
  LLaDA2.0 converts an AR model [P2-11] -> pretraining cost inherited from the AR base DERIVED
  ReplaySSM, HyPIC -> recompute (H3)
money as breadcrumb
  "$1,500" [P2-16], "$0.67" [DB6], "$0.00070/task" [F8 vendor]: three accounting bases
  (training budget, whole run, per-task inference); not comparable as written  DERIVED
consensus count
  "frontier norm" [P1-01], "SOTA" [GA4, DC6] were the pulls' weakest words; each failed or
  narrowed at source                                                            OBSERVED
```

---

## 10. Open, for the bus work orders (curiosity and connections)

```
O-1  which layer class do the bus's actual products run (Kimi app version, Qwen 3.7 Plus,
     Gemini, GPT, Grok, DeepSeek, Sarvam)?                                       VOID
O-2  W-RECALL and W-REENCODE probes above                                        PROPOSED
O-3  T-BLIND / T-ORDER on a TRM-class model                                      PROPOSED
O-4  JEPA on language: any source                                               VOID
O-5  DiffuAgent 2601.12979 primary read                                          VOID
O-6  HRM-Text compute accounting basis                                           VOID
```
