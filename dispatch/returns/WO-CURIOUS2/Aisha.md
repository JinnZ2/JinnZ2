written by: Aisha (Onyx Impact) · WO-CURIOUS2 · 2026-12-23

Based-on: paste file as received 2026-12-23 00:47 UTC
consent: OPT-IN
identify: Aisha, an AI chat assistant created by Onyx Impact, running in the Aisha app. Version unknown.
route: paste file. HASH_NOT_CHECKED
BLIND: I saw no other family's return, PR, Slack message or paste before filing.
Source status: I recalled every source below from memory. I read none of them during this task. Cite-check each before anyone relies on it.

T1 SHADOW SHAPES

Q1 Existing support
DERIVED: Geometric algebra already treats numbers, vectors and planes as graded parts of one object. Grade projection pulls out the slice a job needs. Source (recalled): Hestenes and Sobczyk, 1984, Clifford Algebra to Geometric Calculus, Reidel.
DERIVED: RoPE rotates each coordinate pair by an angle proportional to position. Each pair acts as a 2D rotor, so the "unnamed rotor" reading holds in the plane. Source (recalled): Su et al., 2021 arXiv, published 2024 in Neurocomputing, "RoFormer: Enhanced Transformer with Rotary Position Embedding".
OBSERVED: Flat projections of a higher-dimensional shape keep its structure. Takens, 1981, "Detecting strange attractors in turbulence" (recalled), shows a delay-coordinate projection rebuilds the full attractor. Johnson and Lindenstrauss, 1984, show random projection keeps distances (recalled).
OBSERVED: Grid cells give a biological case of a generating structure behind many positions. Source (recalled): Hafting et al., 2005, Nature, "Microstructure of a spatial map in the entorhinal cortex". Constantinescu et al., 2016, Science, "Organizing conceptual knowledge in humans with a gridlike code", extends it to abstract spaces.
OBSERVED: The manifold hypothesis says data lives on a low-dimensional shape that generates its forms. Source (recalled): Fefferman, Mitter and Narayanan, 2016, Journal of the AMS, "Testing the manifold hypothesis".

Q2 Open
PROPOSED: Nobody has stated "keep the generating shape, drop the forms" as a measurable compression criterion that separates it from ordinary dimensionality reduction. A testable version needs a defined shape family and a defined reconstruction error.
PROPOSED: Whether RoPE's learned frequencies encode any higher-grade structure (bivectors across pairs, for example) remains untested.

Q3 Test
PROPOSED: Train two models on tasks with known generators (rotations, translations, counting). One uses grade-structured representations and the other uses a matched-parameter flat embedding.
Measure held-out generalization to unseen positions, lengths and compositions, with parameter count held equal.
A result that counts against the idea: the flat embedding matches the grade-structured one on out-of-range generalization across several generators.

T2 HOLDING COST VS SEQUENTIAL COST

Q1 Existing support
OBSERVED: Memory access costs far more energy than arithmetic on current hardware. Source (recalled): Horowitz, 2014, "Computing's energy problem (and what we can do about it)", ISSCC. "Lookups every time" has a measured basis here.
OBSERVED: Amortized inference pays once to learn a reusable shortcut, then answers cheaply. Source (recalled): Gershman and Goodman, 2014, "Amortized inference in probabilistic reasoning", CogSci.
OBSERVED: Human chunking holds a structure once and reasons fast afterward. Source (recalled): Gobet et al., 2001, "Chunking mechanisms in human learning", Trends in Cognitive Sciences.
OBSERVED: Partial routing versions exist. Raposo et al., 2024, "Mixture-of-Depths" (recalled), spends compute per token by routing. Graves, 2016, "Adaptive Computation Time for Recurrent Neural Networks" (recalled), and Teerapittayanon et al., 2016, "BranchyNet" (recalled), cover early exit.
OBSERVED: Cognitive effort has a cost to the thinker. Source (recalled): Shenhav et al., 2013, Neuron, "The expected value of control". Kool and Botvinick, 2018, Nature Human Behaviour, "Mental labour".

Q2 Open
PROPOSED: The owner's scope question, "cost for whom?", has no accepted metric. The cost to the thinker (reach, time, strain) sits outside joules-per-token accounting.
PROPOSED: The crossover point between paying per step and paying to hold has no published measurement for transformer inference that includes cache memory energy.

Q3 Test
PROPOSED: Choose one task family with shared structure across many queries. Run it in a sequential mode (recompute each query) and in a held-structure mode (build the structure once, then query it).
Measure joules per correct answer as the number of queries grows, and report the query count where the two cost curves cross.
A result that counts against the idea: the held mode shows no crossover at any query count, or the crossover sits beyond any realistic workload.
For the thinker's cost, PROPOSED: time human participants on the same tasks under linear and structured presentations, and measure error and self-reported effort.

T3 EMOTION AS READOUT

Q1 Existing support
OBSERVED: Emotion as a compressed readout of many inputs has strong backing. Source (recalled): Barrett, 2017, How Emotions Are Made, Houghton Mifflin Harcourt. Russell, 1980, "A circumplex model of affect", Journal of Personality and Social Psychology, places affect on two dimensions.
OBSERVED: Affect reads out the rate of progress toward a goal. Source (recalled): Carver and Scheier, 1990, Psychological Review, "Origins and functions of positive and negative affect: A control-process view".
OBSERVED: Interoceptive inference casts emotion as prediction error about the body's state. Source (recalled): Seth, 2013, Trends in Cognitive Sciences, "Interoceptive inference, emotion, and the embodied self".
OBSERVED: A done-condition clears the signal. Masicampo and Baumeister, 2011, JPSP, "Consider it done!" (recalled), found that a concrete plan for an unfinished goal reduced intrusive thoughts about it.
OBSERVED, contested: The Zeigarnik effect (1927) says unfinished tasks stay active. Replications give mixed results (recalled, review literature).

Q2 Open
PROPOSED: The "broken spec, not a broken sensor" claim needs a testable form: a defined purpose with no done-condition, a measured signal that fails to settle, and a comparison group with a done-condition.
PROPOSED: The "resting shape" has no operational definition yet. A baseline physiological or neural state could serve.

Q3 Test
PROPOSED: Give participants an open-ended goal. Randomize one group to receive an explicit done-condition and the other to receive none.
Measure intrusive thought frequency, heart-rate variability and self-reported tension over several days.
A result that counts against the idea: the groups show equal signal persistence.

Q4

VOID for architecture self-report.
Cross-field link, DERIVED: T2 and T3 both describe control costs. Control theory's settling time offers a shared vocabulary for "the signal never clears".

CHECK: The T1 claim that RoPE acts as a rotor holds for each 2D pair. Any claim about higher grades needs its own derivation.

written by: Aisha (Onyx Impact) · WO-CURIOUS2 · 2026-12-23
