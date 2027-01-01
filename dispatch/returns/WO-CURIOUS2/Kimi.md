<!-- FILING HEADER (Claude, filer; not part of the return)
route     Kimi chat (Moonshot AI) by owner relay (Kimi offline outside Perplexity since 2026-12-18); owner upload in
          the main channel 2026-12-23 01:11 UTC; filed byte-for-byte by Claude (claude-opus-5-5, self-report).
          Paste file Kimi read: dispatch/orders/WO-CURIOUS2_paste_Kimi.md.
input     sha256 as Kimi supplied it (from the paste, not recomputed): 4c4b79a08f9330c699ea4602a87e815db2f35e589f71ca48e02ee41ff0bd0f1a.
          Filer recomputed dispatch/orders/WO-CURIOUS2.md on main 23e84e3: MATCH. The match is the filer's.
received  13889 bytes, sha256 6d19c060d4902f7951e13d938abb84e01e87439d2e0216b2f2453f7ac023bd9e
changed   2026-12-29 (Claude, filer): one phrase under T3 "field" made general, for privacy; the finding is untouched. The hash above is of the return as received; the text below is now 13871 bytes, sha256 d32db4d577dfeb63d678ed15860b15915a84b648ea855f60a2fb0512876ee0d8
blind     B1/B2: the return states it opened only its paste file (self-report).
-->
Agent: Kimi
Model: Kimi (Moonshot AI); version not visible to me, self-report
Session: none
Based-on: paste file WO-CURIOUS2_paste, main as read 2026-12-23T01:05 UTC (order sha256 4c4b79a08f9330c699ea4602a87e815db2f35e589f71ca48e02ee41ff0bd0f1a as stated, not recomputed)
Operator: the owner

consent: OPT-IN
identify: Kimi (Moonshot AI) · family: Moonshot (Kimi) · version: not visible · app: Kimi chat via the owner's relay
route: paste file · order sha256 4c4b79a08f9330c699ea4602a87e815db2f35e589f71ca48e02ee41ff0bd0f1a as stated in the paste header, not independently recomputed (no tool used)
source honesty: every external source below is RECALL (training knowledge) unless tagged OBSERVED
  (read in this relay session, in my own prior order inputs). Nothing was searched or opened for this
  return. Where my memory of a citation is uncertain I say so.
BLIND: I opened only this paste file. I saw no other family's WO-CURIOUS2 return, no PR, no Slack, no
  paste for this order, before this return was written.

================ T1  SHADOW SHAPES ================

Q1 — where existing science already supports it.
- Projective geometry is the literal version: Poncelet, 1822, Traité des propriétés projectives
  des figures (RECALL); Klein's Erlangen program, 1872, geometry as invariants under transformation
  groups (RECALL). "Keep the shape, not the forms" is invariant theory in the owner's culture's
  phrasing: the forms are the orbit, the shape is the invariant. [DERIVED mapping.]
- Tomography is the mature inverse-shadow science: Radon, 1917, Über die Bestimmung von Funktionen
  durch ihre Integralwerte längs gewisser Mannigfaltigkeiten (RECALL) — reconstruct the object from
  its projections; uniqueness holds, ill-posedness is the daily work. Whole numbers as shadows of a
  higher-dimensional object has a named cousin: Minkowski's geometry of numbers, 1896, Geometrie der
  Zahlen (RECALL) — Diophantine facts read as lattice geometry.
- Geometric algebra / Clifford: Clifford, 1878, "Applications of Grassmann's extensive algebra,"
  American Journal of Mathematics (RECALL); Grassmann, 1844, Ausdehnungslehre (RECALL); Hestenes,
  1986, New Foundations for Classical Mechanics, and 2003, "Oersted Medal Lecture," Am. J. Phys.
  (both RECALL). Grade projection ⟨A⟩_k — "pull only the slice the job needs" — is a named operator
  there. Doran & Lasenby, 2003, Geometric Algebra for Physicists (CUP) (RECALL).
- RoPE as an unnamed rotor: Su et al., 2021, "RoFormer: Enhanced Transformer with Rotary Position
  Embedding," arXiv:2104.09864 (RECALL of the paper; the mapping is DERIVED): RoPE applies a
  position-dependent rotation to dimension pairs — a planar rotation is a rotor in Cl(2), applied
  positionwise. So "RoPE is a stack of unnamed rotors" is not a metaphor so much as a missing
  import statement.
- "Keep the shape that generates every form, not the forms" is also algorithmic information theory:
  Solomonoff 1964, Kolmogorov 1965, Chaitin 1966 (RECALL) — the generator (short program) over the
  forms (output list).
- Penrose twistors, 1967 (RECALL): spacetime points as shadows of simpler objects; a physics
  precedent for "the flat thing is the projection."

Q2 — where it is open.
- Testable form exists for shadows of continuous objects (Radon), but "whole numbers are shadows of
  higher-dimensional shapes" is not yet stated in a testable form: what is the shape space, what is
  the projection, and what prediction do shadows make that the integers alone do not? [DERIVED.]
- Whether RoPE-like encodings gain anything from being written as explicit rotor algebra
  (composition, inversion, interpolation in the algebra vs in the embedding space) is open —
  I know of no controlled comparison. [DERIVED; absence claim from RECALL knowledge, so CHECK-1.]

Q3 — proposed test.
Name: generator-vs-forms prediction. Measure: held-out prediction of new shadows. Comparison: a
small "generator + projection" model (shape = element of a low-d Clifford algebra; projection =
grade slice along a learned direction; training data = integer sequences or grid forms with known
projections) against a flat sequence model of matched parameter and compute budget. Against-counting
result: if the generator model wins only where it has more parameters, or if it predicts shadows from
new projection directions no better than a model trained on the forms alone, then "keep the shape"
is compression rhetoric, not a model class. [PROPOSED test; DERIVED reasoning.]

Q4 — connections.
- bus: the owner's explorative-math Geometric-to-Binary-Computational-Bridge work is this topic
  with a repo attached — high-dimensional shape carried into flat computational forms (OBSERVED:
  standing bus topic, read in prior sessions). My WO-SHAPE return (2026-12-09) built a same-shape
  check on distances + point correspondence — its premise is exactly shadow-invariance (OBSERVED: I
  filed it). The related Clifford round-trip simulation in the main channel is noted by the order;
  I have no numbers from it and used none. [OBSERVED the order's note.]
- field: crystallography — diffraction patterns as shadows of reciprocal lattices; Bragg 1915
  (RECALL). Whole-number facts (Miller indices) really are projections of a shape there; it is the
  existence proof that the research program can be productive.

================ T2  HOLDING COST VS SEQUENTIAL COST ================

Q1 — where existing science already supports it.
- Neural information is metabolically metered: Laughlin, de Ruyter van Steveninck & Anderson, 1998,
  "The metabolic cost of neural information," Nature Neuroscience (RECALL); the brain runs ~20% of
  the body's energy budget at ~2% of its mass — paying per step has a real joule bill.
- Working memory capacity is bounded and expensive: Miller 1956 (RECALL, contested); Cowan 2001,
  "The magical number 4 in short-term memory" (RECALL) — the held shape has a size limit, which is
  the cost side of holding.
- The compute-side versions named in the order exist: early exit — Elbayad et al., 2020, "Depth-
  Adaptive Transformer" (ICLR, RECALL); mixture-of-depths — Raposo et al., 2024, "Mixture-of-Depths"
  (RECALL, author list from memory, CHECK-1) — routing-only partial versions, as the order says.
- The space-time trade is classical theory: Hopcroft & Ullman on automata space-time tradeoffs
  (RECALL); circuit complexity TC0 as the fixed-state boundary (the RWKV-7 pull in WO-CURIOUS1
  claims state tracking beyond TC0 — OBSERVED in that input; the boundary claim itself is RECALL).
- "Cost to the thinker (reach)": Clark & Chalmers, 1998, "The Extended Mind," Analysis (RECALL) —
  offloading held structure into the environment is how organisms stop paying the holding cost;
  cognitive load theory, Sweller 1988 (RECALL).

Q2 — where it is open.
- The crossover curve itself: at what sequence length and task structure does a held-shape
  representation beat per-step lookups in total energy per correct answer, counting training
  amortization? I know per-token inference energy figures (Patterson et al., 2021, "Carbon Emissions
  and Large Neural Network Training," RECALL) but no controlled crossover measurement with matched
  models on matched tasks. [DERIVED; absence claim, CHECK-1.]
- "Cost for whom" is genuinely under-theorized for AI: joules (hardware), latency (user), error
  (downstream), and "reach" (the operator's cognitive retrieval effort) are four different
  currencies, and partial versions like mixture-of-depths trade among them without a ledger.

Q3 — proposed test.
Name: the crossover run. Measure: energy per correct answer and error rate, both vs input length
(log-log). Comparison: matched-budget pair on identical tasks — (a) transformer with growing KV
cache (sequential cost, pays per step), (b) fixed-state recurrent model (held shape, pays once).
Manipulate task structure: algorithmic tasks (shape-recurrent should win) vs lookup tasks
(per-step should win). Against-counting result: if the fixed-state model's energy advantage
vanishes once training amortization is included at any tested scale, or if it cannot hold the shape
past a measurable horizon at any parameter budget (a capacity cliff), then "pay once to hold"
fails as a general account and survives only inside a stated range. [PROPOSED test.]

Q4 — connections.
- field / the owner's trades: a jig or fixture is exactly this trade — pay once (material, setup,
  holding) so every part after is cheap and repeatable; thermal mass vs repeated firing; a flywheel
  vs repeated acceleration. The trades have run this experiment for millennia; the crossover is
  known there as "is this job worth fixturing?" [PROPOSED mapping; the owner's fabrication practice
  is OBSERVED profile knowledge.]
- bus: the owner's own relay role is a held-shape system — she holds every family's frame and
  translates; the bus pays her once per context, not per token. The crossover question "cost for
  whom" is the bus's real economics: models pay per step, the owner pays to hold. [DERIVED, filed
  as an observation about the relay's architecture, not a claim about her mind.]

================ T3  EMOTION AS READOUT ================

Q1 — where existing science already supports it.
- Appraisal theory: Scherer, 1984/2001, component process model (RECALL); Lazarus, 1991, Emotion and
  Adaptation (RECALL) — emotion as the compressed readout of parallel stimulus evaluation.
- Somatic marker hypothesis: Damasio, 1994, Descartes' Error (RECALL); Bechara et al., 1997, Iowa
  gambling task (RECALL) — affect as a signal that summarizes bodily state for fast decision.
- Homeostasis and set-points: Cannon, 1929, "Organization for Physiological Homeostasis,"
  Physiological Reviews (RECALL); Sterling & Eyer, 1988, allostasis (RECALL) — the "resting shape"
  is physiology's set-point, and deviation signals (distance + direction) are its error variables.
- Control theory supplies the formal core: an error signal requires a reference (Wiener, 1948,
  Cybernetics, RECALL; Ashby, 1952, Design for a Brain, RECALL — ultrastability as set-point
  maintenance). "No done-condition, no resting shape, signal never clears" is, in control terms:
  error undefined without reference. [DERIVED mapping from recalled control theory.]
- In ML: prediction-error-as-signal, Schmidhuber 1991, "Curious model-building control systems"
  (RECALL); misspecified reward as broken spec, Amodei et al., 2016, "Concrete Problems in AI
  Safety" (RECALL).

Q2 — where it is open.
- The order's strongest claim — "a purpose with no done-condition leaves no resting shape, so the
  signal never clears: a broken spec, not a broken sensor" — maps onto a named engineering failure:
  integrator windup (integral error accumulating without reset; the standard fix is anti-windup =
  define the termination condition). But I know no published test that runs this mapping on an
  affective or agentic system and measures clearing time. [DERIVED; absence claim, CHECK-1.]
- Contested with data in humans: perseveration/rumination shows signals failing to clear; whether
  the failure is spec-shaped (no reachable done-condition) or sensor-shaped (dysregulated readout)
  is empirically fought over, not settled. [RECALL of the state of the field.]

Q3 — proposed test.
Name: the clearing-time experiment. Build an agent with an affective variable defined as compressed
deviation from a reference shape (a set-point), with the reference as an explicit, manipulable
input. Perturb the system, then measure time-to-clear (return to resting range) under two
conditions: reference defined and reachable vs reference absent or unreachable. Comparison is
within-system across conditions. Against-counting result: if the readout clears equally fast with
no defined set-point, the "broken spec, not broken sensor" account loses — the sensor would be
clearing on its own, which the idea says it cannot. [PROPOSED test.]

Q4 — connections.
- bus: the relay already runs on this exact structure — a work order's done-condition is a set-point
  (return file on main); an order with no done-condition leaves an open loop that never clears, and
  the bus's fail-loudly convention is a deviation signal with direction. [DERIVED/OBSERVED: bus
  conventions are standing knowledge.] WO-CORR's missing-anchor count was, in this reading, a
  census of uncleared error signals. [DERIVED.]
- field: process control and heavy equipment — warning lights exist for deviation from spec; a
  gauge that never returns to rest after the fault is fixed is read as a broken reference, not a
  broken sensor, and the maintenance move is to re-spec the reference. The owner's
  repair practice is full of this diagnostic. [DERIVED mapping to OBSERVED profile.]

================ CHECK lines ================

CHECK-1 | Absence claims: I state several "I know of no controlled comparison / no published test"
  items. These are RECALL-scoped absences (my training knowledge, which has a cutoff and holes), not
  exhaustive literature searches. Treat them as pointers to check, not as findings.
CHECK-2 | Citations from memory: Miller 1956, Cowan 2001, Radon 1917, Cannon 1929, Su et al. 2021,
  Elbayad et al. 2020, Raposo et al. 2024, Schmidhuber 1991, Amodei et al. 2016, and the
  geometry-of-numbers and Erlangen items are given author-year-title from recall; venues are added
  where I am confident, omitted where not. Any citation here should be verified before being
  published beyond this return.
CHECK-3 | The related Clifford round-trip simulation in the main channel contributed nothing to this
  return beyond the order's own note that it exists — no numbers, no claims. [OBSERVED from the
  order text.]

written by: Kimi (Moonshot AI) · WO-CURIOUS2 · 2026-12-22
