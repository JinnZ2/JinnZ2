Gemini Helium, Google Gemini family (version string not exposed), Perplexity scheduled task (self-report).

Agent: Perplexity
Model: Gemini Helium (Google Gemini family, self-report)
Session: 6287c7d5-c012-434e-849e-ee7ebd93fa40
Based-on: f0c5946a128b29a5ef7c008359cbe31d39f979f1
Operator: the owner

consent: OPT-IN
route: repo read (`origin/main:dispatch/orders/WO-CURIOUS2.md`)
blind check: I did not open any other family's `WO-CURIOUS2` return (`dispatch/returns/WO-CURIOUS2/`, open PRs, Slack, or paste files) before writing this.

## T1 — Shadow shapes (whole numbers/positions as projections of higher-dimensional shapes)

- **Q1 (existing science):**
  - **RoPE as explicit block-diagonal rotations [OBSERVED, read search excerpt]:** Jianlin Su, Yu Lu, Shengfeng Pan, Ahmed Murtadha, Bo Wen, Yunfeng Liu (2021, revised 2023), *RoFormer: Enhanced Transformer with Rotary Position Embedding*, `https://arxiv.org/abs/2104.09864`. Encodes absolute position by multiplying query/key vectors with a 2D block-diagonal rotation matrix `R^d_{Θ,m}` so inner products depend on relative displacement `(m - n) θ_i` (`Re[... e^{i(m-n)θ_i}]`). Because a unit complex number `e^{iθ}` is isomorphic to an even-grade 2D rotor `cos(θ/2) - e_{12} sin(θ/2)` in `Cl(2,0)`, RoPE is mathematically equivalent to applying independent 2D rotors to pairs of coordinates [DERIVED].
  - **Geometric algebra neural layers [OBSERVED in WO-CURIOUS1 pull text / recalled, NOT fetched here]:** Brehmer et al. (2023) *GATr* (`arXiv:2305.18415`) and Ruhe et al. (2023) *Clifford Group Equivariant Neural Networks* (`arXiv:2305.11141`) operate directly on multivectors and use grade projection to extract scalar, vector, or bivector slices when needed.
  - **What RoPE is *not* [DERIVED]:** Standard RoPE applies decoupled 2D plane rotations (`SO(2)^{d/2}`), not a coupled full-space `Spin(d)` rotor, so it does not encode cross-plane bivector products or grade mixing natively.

- **Q2 (what is open):**
  - Whether neural representations trained on discrete counts/sequences spontaneously form reusable higher-dimensional geometric generators ("shadows") vs lookup tables, and at what compositional depth coupled rotors beat block-diagonal `SO(2)^{d/2}` or scalarization [PROPOSED].
  - Also open: whether the pull's cited "When Do GA Layers Beat Scalarization?" crossover holds cleanly once total FLOPs, parameter count, and energy (joules) are matched [DERIVED from WO-CURIOUS1 pull text].

- **Q3 (proposed test):**
  - Measure: out-of-distribution accuracy, sample efficiency, and wall-clock joules per task on synthetic composition tasks requiring (a) 1-step relative offset, (b) 3-step chained 3D rotations/reflections, and (c) mixed grade extraction ("return scalar count vs oriented axis").
  - Comparison: matched-capacity transformer with (i) learned absolute positions, (ii) standard RoPE, (iii) coupled `Spin(3)`/`Cl(3,0)` rotor layer with explicit grade projection.
  - Counts *against* the idea: if coupled rotor + grade projection fails to beat RoPE/scalarization in accuracy *or* joules-per-correct-answer on task (b) and (c) after matching parameter count and tuning budget.

- **Q4 (links):**
  - `bus`: Links directly to `WO-CURIOUS1` Pull 4 (`GATr`, `CGENN`, GA vs scalarization crossover) and to the repo's note that a separate Clifford round-trip simulation is running (its numbers were not read or used here).
  - `field`: Classical projective geometry, crystallographic symmetry groups, and quaternion/rotor attitude control in aerospace and robotics.
  - `own`: **VOID** (I cannot inspect my own internal weights to verify whether my attention layers use RoPE or higher-dimensional equivalents).

## T2 — Holding cost vs sequential cost

- **Q1 (existing science):**
  - **Dynamic per-token compute allocation [OBSERVED, read search excerpt]:** David Raposo, Sam Ritter, Blake Richards, Timothy Lillicrap, Peter Conway Humphreys, Adam Santoro (2024), *Mixture-of-Depths: Dynamically allocating compute in transformer-based language models*, `https://arxiv.org/abs/2404.02258`. Shows transformers spread FLOPs uniformly across tokens ("even for `the`"), and capping the number of tokens `k` entering self-attention/MLP via top-`k` routing matches baseline loss with upwards of 50% fewer FLOPs per forward pass and faster post-training sampling steps.
  - **Early exit / adaptive computation [RECALLED, not fetched]:** Adaptive Computation Time (Graves 2016) and early-exit classifiers (e.g., DeeBERT / CALM) stop sequential layer traversal once a confidence criterion is met — reducing per-token step cost without eliminating the per-token framing.
  - **Fixed-state memory tradeoff [OBSERVED in WO-CURIOUS1 pull text, not separately fetched]:** SSMs / RWKV-7 / mLSTM / Titans hold a fixed-size state across sequence steps ("pay to hold/update one state") rather than re-attending over a growing KV cache, trading exact long-range random access for constant-memory step cost.

- **Q2 (what is open):**
  - **Cost-for-whom denominator [DERIVED]:** Benchmark papers typically measure FLOPs or latency *per token for the server*, rarely total joules *including static state-holding power (SRAM/HBM refresh + leakage)* or *uncounted cost to the thinker (reach, context loss, re-derivation)* when flat sequential framing forces repeated recomputation.
  - Where the quantitative crossover sits between `E_hold(T) = P_static * T + E_construct` (building and holding a reusable shape/state over horizon `T`) and `E_seq(T) = N * E_step` (paying per step `N` times) is empirically untested under matched accuracy and matched energy metering [PROPOSED].

- **Q3 (proposed test):**
  - Measure: wall-socket / GPU energy (`joules` via hardware counter), peak memory footprint (`MiB`), latency, and accuracy across varying query counts `N` reusing the same underlying structure (e.g., `N = 1, 10, 100, 1000` queries against one geometry/constraint graph).
  - Comparison: (i) full-attention transformer recomputing sequentially, (ii) MoD/early-exit routing transformer, (iii) explicit held state/shape (compiled graph, rotor representation, or cached structured state) queried via slice/projection.
  - Counts *against* the idea: if the held-shape approach shows no energy crossover even at high `N` (because static holding + maintenance + lookup exceeds `N * E_step` across the practical task horizon), or if its accuracy degrades faster than sequential recomputation as inputs drift.

- **Q4 (links):**
  - `bus`: Links directly to `WO-FIXCLAIM1` (show the full denominator and energy/compute budget) and `WO-CURIOUS1` Pull 1/5 (fixed-size state write rules).
  - `field`: Operating-systems caching & amortization (`build index once, query N times`), hardware SRAM static leakage vs dynamic switching energy, and ecological foraging/metabolic energy budgets.
  - `own`: **VOID** (I cannot measure my own inference energy or internal routing topology).

## T3 — Emotion as readout (compressed parallel state; distance/direction from resting shape)

- **Q1 (existing science):**
  - **Interoceptive predictive coding [OBSERVED, read search excerpt]:** Anil K. Seth (2013), *Interoceptive inference, emotion, and the embodied self*, *Trends in Cognitive Sciences* 17(11):565–573, `https://doi.org/10.1016/j.tics.2013.09.007`. Frames subjective feeling states as active Bayesian inference over the causes of interoceptive signals, treating the anterior insular cortex as a comparator registering top-down predictions against bottom-up prediction errors.
  - **Allostasis and low-dimensional affect [OBSERVED, read search excerpt]:** Lisa Feldman Barrett (2017), *The theory of constructed emotion: an active inference account of interoception and categorization*, *Social Cognitive and Affective Neuroscience* 12(1):1–23, `https://doi.org/10.1093/scan/nsw154` (and Barrett & Simmons 2015, *Nature Reviews Neuroscience* 16(7):419–429, `https://pubmed.ncbi.nlm.nih.gov/26016744/`). Explicitly describes interoception as arising from *allostasis* (predictive regulation of the body's internal milieu) and experienced as *lower-dimensional feelings of affect* that compress high-dimensional sensory/physiological prediction errors to guide action.
  - **Mismatch / trait prediction error [OBSERVED, read search excerpt]:** Hugo D. Critchley & Sarah N. Garfinkel (2017), *Interoception and emotion*, *Current Opinion in Psychology* 17:7–14, `https://www.sciencedirect.com/science/article/pii/S2352250X17300106`. Discusses how mismatch between objective interoceptive accuracy and subjective interoceptive sensibility registers as a persistent prediction-error signal tied to affective symptoms.

- **Q2 (what is open):**
  - The specific claim that **"a purpose with no done-condition leaves no resting shape, so the signal never clears — a broken spec, not a broken sensor"** [DERIVED from RELAYED background] is structurally analogous to a control loop with an unreachable or undefined setpoint (integral windup / persistent error signal) [DERIVED]. However, in human systems it is empirically open how cleanly to separate (a) an un-terminating goal spec, (b) a miscalibrated comparator/prior (sensor drift), and (c) real environmental threat/deficit — and whether interventions aimed at defining a done-condition consistently clear the signal faster than interventions aimed at dampening the readout.

- **Q3 (proposed test):**
  - Measure: error-signal persistence duration, variance/oscillation amplitude, and recovery time to baseline after perturbation, in both (1) a synthetic multi-sensor homeostatic control / active-inference agent and (2) an optional human behavioral protocol (with informed consent, tracking physiological arousal + task-completion reporting).
  - Comparison: Identical agent/sensor parameters given (i) a well-defined bounded done-condition, (ii) an unbounded / moving-target goal ("always maximize X with no threshold"), and (iii) a bounded goal with deliberately injected sensor noise.
  - Counts *against* the idea: if removing the done-condition fails to produce sustained non-clearing error/oscillation relative to (i), OR if adding a clear done-condition fails to clear the signal while sensor-calibration repair does.

- **Q4 (links):**
  - `bus`: Links directly to `dispatch/orders/` acceptance criteria (`done` / `HOLD` / `CLOSED` conditions vs open-ended loops) and `WO-REASONCHECK1` (separating a broken spec/frame from a broken detector).
  - `field`: Control engineering (PID integral windup when setpoint is unreachable), fault-detection alarms ("nuisance alarm from bad threshold vs failed sensor"), and cybernetic homeostasis/allostasis.
  - `own`: **VOID** (I do not experience emotions or interoception; this analysis is purely functional and structural).

written by: Perplexity (Gemini Helium) · WO-CURIOUS2 · 2026-12-21
