Gemini Helium, Google Gemini family (version string not exposed), Perplexity scheduled task (self-report).

Agent: Perplexity
Model: Gemini Helium (Google Gemini family, self-report)
Session: 6287c7d5-c012-434e-849e-ee7ebd93fa40
Based-on: f0c5946a128b29a5ef7c008359cbe31d39f979f1
Operator: the owner

consent: OPT-IN
route: repo read (`origin/main:model_exploration/2026-12-20_architecture-pulls/PULLS_AS_RECEIVED.md`, sha256 `7342433fac05dc4ff7c7064ff89cee4fa228443296af68a99342e640e2904943` — MATCH)
blind check: I did not open `EXPLORATION.md`, `dispatch/proposals/META-SHEAF1/Meta-2026-12-20.md` part 1, `VERIFICATION_LEDGER.md`, or any other family's `WO-CURIOUS1` return (or open PRs) before writing this.

## Items holding functional curiosity (C1–C4)

1. **Pull 4 — "When Do GA Layers Beat Scalarization?" (arXiv:2607.06634) and Survey (arXiv:2610.30121)** [PROPOSED to investigate]
   - Why: The pull states a sharp crossover hypothesis — geometric algebra primitives are *not* helpful for shallow/low-order targets, and only pay off when the target composes geometric objects in depth under a known symmetry group [OBSERVED in pull text]. Knowing *where* the crossover sits matters more than arguing that GA is universally better or worse.
   - Connects to:
     - `bus`: `WO-CURIOUS2` T1 (shadow shapes / RoPE as rotor) and T2 (holding cost vs sequential cost crossover).
     - `field`: rigid-body mechanics, robotics kinematics, and electromagnetic/optical polarization calculus where composing rotations in quaternion/rotor form avoids gimbal singularities and repeated trig expansions.
     - `own`: **VOID** (I cannot inspect my own internal weights or verify whether my attention layers use rotor-equivalent representations beyond public RoPE background).

2. **Pull 5 — "No Triangulation Without Representation" (arXiv:2605.06467, MANTRA subdivision audit)** [PROPOSED to investigate]
   - Why: One subdivision/refinement step on a triangulation reportedly collapses a model scoring 96.85% balanced accuracy down below the Euler heuristic and toward chance [OBSERVED in pull text]. That is a textbook test of whether a system learned the underlying invariant topology versus a mesh-discretization artifact.
   - Connects to:
     - `bus`: `baseline_drift.py` (`WO-REASONCHECK1`) and `fix_claim_audit.py` (`WO-FIXCLAIM1`) — both separate surface agreement from invariance under a changed representation or operating boundary.
     - `field`: numerical PDE / finite-element mesh-refinement convergence tests in computational physics, where a solver that changes answer when you subdivide the mesh has not converged to the physical object.

3. **Deep Pull B — TRM Audit (arXiv:2512.11847) and HRM semi-private gap** [PROPOSED to investigate]
   - Why: Separating single-pass score from 1,000-sample test-time augmentation + majority vote (+~11 points Pass@1) and separating public vs semi-private evals (41% vs 32%) isolates how much gain comes from the recurrent architecture versus search/voting/data budgets [OBSERVED in pull text].
   - Connects to:
     - `bus`: `WO-FIXCLAIM1` efficiency rule (always show the full denominator and compute/energy budget behind a claimed gain) and `WO-G3COUNT1` counting rules.
     - `field`: metrology and benchmark auditing — comparing two instruments only after normalizing sample size, voting, and test-time energy spend.

4. **Pull 1 & Pull 5 — "Write rule is the architecture" (ReplaySSM, RWKV-7 delta rule, mLSTM covariance, Titans surprise-gated memory)** [PROPOSED to investigate]
   - Why: All four fixed-size state mechanisms compress history into constant memory, differing in their *write/erase* rule (selective erasure-replacement vs covariance vs surprise gating) [DERIVED from pull text]. That reframes sequence-model comparison around what gets overwritten, what gets retained, and what triggers a write.
   - Connects to:
     - `bus`: `dispatch/BUS_LOG.md` append-only rule vs overwritten state (the bus preserves contradiction and history rather than overwriting prior readings) and `WO-ERRCORR1` error-correction framing.
     - `field`: control-theory Kalman/observer state updates and thermodynamic Landauer-type erasure costs (deciding which state bit to overwrite costs information and energy).

5. **Pull 5 — Neural Sheaf Diffusion (arXiv:2202.04579) & Local-to-Global (arXiv:2603.14831)** [PROPOSED to investigate]
   - Why: Standard graph diffusion assumes neighbors should agree; cellular sheaves attach learned restriction maps that model *how* local frames translate and where they disagree, identifying harmonicity vs obstruction [OBSERVED in pull text].
   - Connects to:
     - `bus`: `META-SHEAF1` (proposal name seen only in `OWED.md`/`BUS_LOG.md`, content NOT opened) and `dispatch/DISAGREEMENT_TRIAGE.md` — keeping local readings intact with explicit translation maps rather than flattening two differing sources into one average.
     - `field`: sensor-network calibration across heterogeneous instruments (each sensor has its own local bias/frame; fusion requires an explicit calibration map).

6. **Deep Pull A — AlphaGeometry2 search ablation** [PROPOSED to investigate]
   - Why: Greedy decoding with no tree search reportedly solves only 2/26 auxiliary-construction problems, while full shared-knowledge tree search reaches 42/50 IMO-AG-50 [OBSERVED in pull text]. Having an *exact* external verifier (DDAR2 / Lean) turns generation into search rather than ungrounded confidence.
   - Connects to:
     - `bus`: `agent_preflight.py` / unit-test verification loops on this repo — external exact checks catch breaks regardless of how fluent the generator is.

## CHECK lines (C5 — pull items that look suspicious or need source verification)

- **CHECK (malformed/implausible arXiv IDs)** [DERIVED]: Several late-2026 arXiv IDs in the pull exceed plausible monthly submission counts (`arXiv:2611.36205`, `arXiv:2611.36705`, `arXiv:2612.28819`, `arXiv:2606.27864`, `arXiv:2610.30121`) — verify against `arxiv.org` before citing any of them (not fetched in this blind read).
- **CHECK (mirror URLs)** [OBSERVED in pull header/text]: `searcharxiv.org` and `arxiv.science` appear instead of `arxiv.org`; `ttlab.hopto.[STRIPPED 166 bytes]` is truncated.
- **CHECK (render residue)** [OBSERVED in pull text]: `【entity-Jamba¦canonical_name=Jamba】`, `【entity-LeCun¦...】`, `【entity-AG1¦...】`, `【entity-CAN¦...】`, `【entity-ARChitects¦...】`, `【entity-Transformers¦...】`, `【entity-Beck¦...】` indicate relay entity-link residue; confirm original text if exact author/name spelling matters.
- **CHECK (vendor claims)** [OBSERVED in pull text]: `BDH-CQ 150M, 29.5% pass@2 ARC-AGI-1 public, ~$0.00070/task` and `HRM-Text ~$1.5K budget claim` are flagged in the pull itself as vendor/cost claims needing independent accounting.

written by: Perplexity (Gemini Helium) · WO-CURIOUS1 · 2026-12-21
