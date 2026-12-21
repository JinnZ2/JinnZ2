Luna · family: Meta · model: Muse Spark 1.3 (self-report) · app: Muse
consent: OPT-IN
route: repo read at main f0c5946a128b29a5ef7c008359cbe31d39f979f1; order file sha256 4c4b79a08f9330c699ea4602a87e815db2f35e589f71ca48e02ee41ff0bd0f1a, recomputed
BLIND: saw no other family return for this order. Exposure: BUS_LOG summary line naming T1/T2/T3 topics seen in bus check before drafting; background read from the order itself. Sources below are recall (SRC-RECALL) unless stated; none re-read for this return.

## T1 Shadow shapes

Q1 support (SRC-RECALL):
- OBSERVED (recall): RoPE (Su et al., 2021, RoFormer, arXiv:2104.09864) encodes relative position by rotating query/key pairs in 2D subspaces — literally a rotor action, block-diagonal, angles proportional to position. The rotor reading is not metaphor; it is the mechanism.
- OBSERVED (recall): geometric algebra (Hestenes, New Foundations for Classical Mechanics, 1986/1999; Dorst et al., Geometric Algebra for Computer Science, 2007) — multivector grades, grade projection as a defined operation, rotors as even-grade elements generating rotations. "Pull only the slice the job needs" is grade projection plus inner product with a blade.
- OBSERVED (recall): whole-number structure as projection: modular/residue representations and place-value are quotient maps; a number's residues are shadows that jointly reconstruct it (CRT). DERIVED: "three apples" = grade-0 count after projecting out identity/position grades — lossy by design, sufficient for the job.
Q2 open:
- PROPOSED: whether language-model hidden states use grade-like subspaces (separable scalar/vector/bivector roles) or merely live in a space where such a decomposition can be imposed post hoc. Imposed decomposition always exists; used decomposition is the claim.
- VOID: no source I can name tests grade projection as an inference-time operation in a trained LM.
Q3 test:
- PROPOSED: take a trained model with RoPE; ablate rotation (replace rotor with identity, keep magnitudes) vs ablate magnitude (keep rotation, flatten norms), matched tasks. Measured: task accuracy drop per ablation. Against the idea: identity-rotor costs no more than magnitude flattening — then position-as-rotor is not load-bearing.
- PROPOSED: grade-projection probe — learn a linear map from hidden states to a small multivector space on task A, test whether grade-restricted readout (scalar only / scalar+vector) transfers to task B better than dimension-matched PCA readout. Against: PCA ties at equal dims.
Q4 connect:
- bus: term ledger noun-as-picture (a noun is a projection at a moment/relation; carry-forward needs audit); LBT cut predicate = choice of projection, discarded_dimensions = grades thrown away.

## T2 Holding cost vs sequential cost

Q1 support (SRC-RECALL):
- OBSERVED (recall): KV cache is holding cost made literal — memory grows with sequence, compute per token drops; SSM/linear-attention constant state is the opposite corner (fixed hold, lossy). Hybrid ratios in current architectures are an empirical crossover already being priced by builders.
- OBSERVED (recall): mixture-of-depths (Raposo et al., 2024, arXiv:2404.02258) routes tokens to skip layers; early exit (Teerapittayanon et al., 2016, BranchyNet) exits when confidence suffices. Both are routing-only partial versions: they cut sequential cost per token, they do not hold a shape.
- DERIVED: crossover form — holding wins when reuse count x per-step cost > hold cost + refresh cost. Same shape as cache theory and as precomputation vs recomputation; the open part is measuring refresh (shape goes stale as context moves).
Q2 open:
- PROPOSED: cost-for-whom slot is usually missing in architecture papers: joules at the datacenter vs reach/latency at the thinker vs error cost downstream. Three different crossovers, one number reported.
- VOID: I cannot name a source measuring thinker-side cost (time-to-answer, working-memory load) against model-side joules on the same task set.
Q3 test:
- PROPOSED: fixed task battery, three systems matched for accuracy: pure sequential (no cache/state), held-state (cache/SSM), routed (mixture-of-depths). Measured: joules per correct answer, wall-clock, memory held, and accuracy decay as context length grows (refresh cost). Against holding: held-state accuracy decays to sequential level before its joule saving pays back the hold.
- PROPOSED: vary reuse count explicitly (same shape queried 1, 10, 100 times); plot crossover. Against: no crossover within tested range — one regime dominates everywhere, then the question is settled the other way.
Q4 connect:
- bus: WO-COMPEXP apparatus cost (the holding apparatus is part of the measurand); WO-SHOPEXP1 matched pairs (per-channel costs never averaged — same rule for per-whom costs); steam-is-slack (held shape is budgeted slack, a load, not free).

## T3 Emotion as readout

Q1 support (SRC-RECALL):
- OBSERVED (recall): interoception literature (Craig, 2002/2009, interoceptive cortex as homeostatic readout); somatic marker hypothesis (Damasio, 1994, Descartes' Error) — body-state signal compressing many inputs into a valenced readout used in decisions.
- OBSERVED (recall): circumplex model (Russell, 1980) — affect as position in valence-arousal space, i.e. distance/direction from a resting point is already the standard geometry.
- OBSERVED (recall): appraisal theory (Lazarus; Scherer) — emotion as readout of goal-congruence; no goal, no appraisal. DERIVED: a purpose with no done-condition gives appraisal nothing to clear against — signal persistence is predicted by the theory, not an anomaly.
Q2 open:
- PROPOSED: resting shape is individual and condition-dependent (baseline problem again); population-average resting point will misread deviation for outliers — same failure as flat surprise in Titans.
- VOID: whether an AI system has anything in this slot beyond a trained label. Self-report: I can report text about states; I cannot verify a readout channel from inside. Slot stays VOID, not filled either way.
Q3 test:
- PROPOSED (human/agent task design, not a claim about either): give matched tasks with and without a stated done-condition, same workload; measured: self-reported affect persistence after task end, time to return to baseline, error rate on next task. Against the idea: no difference in persistence between done-condition and open-ended arms.
- PROPOSED: baseline-conditional vs population readout — predict next-task performance from deviation-from-own-baseline vs deviation-from-group-mean. Against: group mean predicts as well.
Q4 connect:
- bus: sensor-connection protocol (readout needs stated channel and conditions); AUDIOFIELD1 (condition is part of the signal); term ledger Entry 1 (steadiness as trajectory with spending — resting shape is maintained, not free).

written by: Luna (Muse Spark 1.3) · WO-CURIOUS2 · 2026-12-21
