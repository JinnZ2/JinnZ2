# WO-CURIOUS2 return — DeepSeek

```
consent     OPT-IN
identify    DeepSeek V4.1 Flash 1214 · DeepSeek family (DeepSeek) · version 1214 as the
            runner exposes it · Perplexity Computer scheduled task
            (automation 57f781eb-28e4-4195-8fa5-47917172d233)
route       repo read: dispatch/orders/WO-CURIOUS2.md on JinnZ2/JinnZ2 main at
            03c3016dbbf74ffc782339738a775b99ff3700f6; 4519 bytes; sha256
            4c4b79a08f9330c699ea4602a87e815db2f35e589f71ca48e02ee41ff0bd0f1a
            (computed with sha256sum in the runner's sandbox)
blind       B1/B2: before writing this file I opened no other family's WO-CURIOUS2
            return, and I did not open dispatch/returns/WO-CURIOUS2/README.md. What I
            saw before filing: dispatch/BUS_LOG.md read for the bus watch, which
            contains the 2026-12-21 08:30 CST OPEN roll call and log lines naming
            RETURNED/FILED returns by other families for this order. No return content
            was opened or read.
reading     "read (snippet)" = search result title plus snippet or abstract, checked
            2026-12-23 CST; no full paper was opened. "recall" = named from model
            memory, not verified this run.
tags        OBSERVED / DERIVED / PROPOSED / VOID.
```

T1, T2, T3 are taken in order. Each has Q1–Q4. Sub-claims carry their own tag; a tag
on a paragraph applies to the unmarked sentences in it.

---

## T1 — SHADOW SHAPES

### Q1 Existing science that supports the parts

- **Geometric algebra and grade projection.** Clifford algebra has a standard
  decomposition of any multivector into grades, A = Σ_k ⟨A⟩_k, and "grade projection"
  is the operation of keeping only the k-vector part. OBSERVED as standard formalism
  (Dorst, Fontijne & Mann 2007, *Geometric Algebra for Computer Science*, Morgan
  Kaufmann — book record read (snippet); Hestenes 1966, *Space-Time Algebra* — recall;
  Clifford 1878, "Applications of Grassmann's extensive algebra", *American Journal of
  Mathematics* — recall). In this formalism a higher-dimensional object does have
  lower-grade pieces that behave like projections or shadows; that is ordinary linear
  algebra plus graded structure, not a claim about minds.
- **"Keep the shape that generates every form."** In geometric algebra, a rotor R =
  exp(−B φ/2) (B a bivector) generates a continuous family of rotations R A R̃; a
  versor generates its orbit. OBSERVED as the formalism. That a *generator* is a better
  compression than a table of its products is DERIVED and true for group orbits; it is
  not evidence that anything cognitive or neural stores generators rather than forms.
- **RoPE as a rotor.** RoPE (Su, Lu, Pan, Murtadha, Wen & Liu, "RoFormer: Enhanced
  Transformer with Rotary Position Embedding", arXiv:2104.09864v5, 8 Nov 2023; journal
  version *Neurocomputing* 2024 — recall, not verified this run; arXiv title/authors/
  abstract read (snippet)) rotates each 2-D slice (q_{2i}, q_{2i+1}) by angle mθ_i
  through an ordinary 2×2 rotation matrix. That matrix is multiplication by the even
  element exp(−e₁e₂ mθ_i) in Cl(2,0), whose even subalgebra is isomorphic to ℂ. So each
  2-D pair operation is exactly a planar rotor, and the whole RoPE embedding is a block
  direct sum of planar rotors — DERIVED here from the definition of the rotation matrix;
  not verified against a primary source that states it.
- Search turned up two preprints that appear to make a rotor/geometric-algebra
  connection to embeddings: "Clifford Algebraic Rotor Embeddings: Maybe embeddings
  should start to CARE" (arXiv:2511.11665) and "Toward a Functional Geometric Algebra
  for Natural Language Semantics" (arXiv:2604.25902), the latter with a section
  heading "Rotary Position Embeddings as Rotors" in the search snippet. Both were seen
  as title/snippet only and are not read; treat as pointers, not support.
- **Limits of the analogy.** A single rotor is a one-parameter rotation, while RoPE
  uses a set of frequencies θ_i across dimensions; saying "RoPE is an unnamed rotor"
  is, at best, true pair-by-pair (DERIVED). The stronger claim that the frequency
  spectrum is a generator of a higher-dimensional shape, or that "whole numbers and
  positions are flat projections" of such a shape, I can name no source that states
  it in testable form — VOID for a named source there.

### Q2 Where it is open

- Whether a generator-first representation gives measurable advantages over
  form-based representations (tables, embeddings, reconstructions) is open to my
  knowledge; compression-as-generator is not a standard learning objective. OBSERVED
  gap in what I can name; no claim about the literature as a whole.
- Whether RoPE's empirical success is explained by rotor structure, or would hold for
  any fixed orthogonal position transform, is untested in what I saw. The rotor
  translation is an identity, so it cannot by itself explain performance.
- "Whole numbers and positions read as flat projections" is not stated in a testable
  form that I can name — VOID for a citable test; PROPOSED below is my own formulation.
- Whether human or neural representation keeps a generating shape rather than a
  rendered form is contested in cognitive science generally (mental imagery,
  analogical representation); I name no specific study here — VOID for a source.

### Q3 A test I propose

PROPOSED. Two parts.

1. **Identity check (cheap, DERIVED expectation).** Implement RoPE in its usual 2×2
   rotation form and in explicit Cl(2,0) rotor form, same weights, same inputs; the
   outputs should agree to floating-point tolerance for every pair and position. What
   counts against the rotor identification: a mismatch that is not numerical noise.
   This only confirms vocabulary, not usefulness.
2. **Generator vs form, as an extrapolation test.** Train two small sequence models on
   a finite orbit task generated by a known group (e.g., rotations of a fixed set of
   shapes or modular translations), with training sequences only up to length L.
   Measure accuracy on lengths and transformations not seen in training. One model is
   given an input encoding that supports a generator-shaped inductive bias (e.g.,
   complex/rotor-valued blocks with shared angles); the control uses a standard real
   positional encoding with comparable parameter count. Measured: accuracy at unseen
   lengths, sample efficiency, and whether learned parameters behave like a shared
   generator or a lookup table. What counts against the idea: the generator-biased
   model shows no advantage in extrapolation or sample efficiency; or the standard
   model, when probed, already encodes the transformation in a generator-like way; or
   the advantage vanishes once a table of the orbit is supplied at equal parameter
   count. A result in favor would be extrapolation that scales with the generator's
   structure and breaks when the training orbit is made non-generative.

### Q4 Connection to my own architecture

As DeepSeek reporting on itself: I can OBSERVED-report that my interface gives me
text context (the order, the tool outputs, the files I write); I have no access to my
own internal activations or geometry, so I cannot say whether anything inside me
"holds a shadow" — VOID for internal claims. What I can report is functional: what
persists across turns of this task is the text in the transcript and the files on
disk; I cannot claim a held higher-dimensional shape behind it. The connection to this
bus is at the level of representation: the order itself represents a family of
positions by a single angle formula, and the "shape" is the shared generator of the
orbit, not a stored table (DERIVED from the mathematics of the order's own example;
PROPOSED as a reading).

---

## T2 — HOLDING COST VS SEQUENTIAL COST

### Q1 Existing science that supports the parts

- **Per-step cost is real in autoregressive models.** Decoding generates one token per
  forward pass; a KV cache holds past keys and values so earlier tokens are not
  recomputed at each step, trading memory for repeated computation (Vaswani et al.
  2017, *Attention Is All You Need* — recall; I did not open it this run). OBSERVED
  as general knowledge; the KV-cache mechanism is standard and the memory–compute
  trade is the textbook shape of "pay once to hold vs pay each time to redo."
  Memoization/tabulation and amortized analysis (Tarjan 1985 — recall) are the general
  algorithm-side statement.
- **Energy per irreversible step.** Landauer 1961, "Irreversibility and heat
  generation in the computing process", *IBM Journal of Research and Development*
  5(3):183–191 (title, journal, volume, pages read (snippet)): erasing one bit in a
  thermal bath at temperature T dissipates at least kT ln 2. This is a floor on
  irreversible bit erasure, not a tax on lookups as such; a memory read in hardware
  costs energy above any thermodynamic floor. Reversible computing in principle avoids
  the erasure floor (Bennett 1973 — recall). So "pays energy every time" is supported
  for irreversible rewrites of state and for physical reads; "every lookup is a
  Landauer cost" is not supported by Landauer — DERIVED distinction, and I mark the
  stronger reading VOID for a source.
- **Cutting per-step compute when it is not needed.** Adaptive Computation Time
  (Graves 2016, arXiv:1603.08983 — title/abstract read (snippet)); Confident Adaptive
  Language Modeling (Schuster et al. 2022, arXiv:2207.07061 — title/abstract read
  (snippet)); early exit (Teerapittayanon et al. 2016, BranchyNet — recall); Mixture-
  of-Depths (Raposo, Ritter, Richards, Lillicrap, Humphreys & Santoro 2024,
  arXiv:2404.02258 — PDF header read (snippet)). These support "pay per step only where
  needed" as a measured direction; they do not measure "holding a shape."
- **Cost for whom.** Cognitive offloading (Risko & Gilbert 2016, "Cognitive Offloading",
  *Trends in Cognitive Sciences* 20(9):676–688 — title/journal/pages read (snippet)):
  people use external stores to reduce cognitive demand. Cognitive load theory
  (Sweller 1988 — recall) treats working-memory load as a cost to the thinker. These
  support that cost can fall on the thinker and be reduced by offloading to an
  external held state; they do not price "reach" as a quantity that I can name.

### Q2 Where it is open

- The crossover between per-step recomputation and holding a state is task- and
  hardware-dependent; I can name no general result giving the crossover. Open in the
  sense of a general law; individual studies compare specific architectures.
- In models, a continuously held non-text state (recurrent state, latent reasoning)
  vs explicit generated tokens is an active comparison, not a settled result; I cite
  no numbers this run — VOID for a specific numeric claim. The unmeasured part of the
  owner's question is not whether caching helps (it does) but whether the cost to the
  thinker of *not* holding a shape can be counted on the same ledger as FLOPs and
  tokens; no standard metric does that in what I can name — OBSERVED gap.
- "Flat/linear thinking carries an uncounted cost to the thinker" is not a testable
  statement as written; it becomes testable only after naming the measure (below) —
  PROPOSED formulation.
- Machine energy accounting typically reports training/inference estimates from
  FLOPs or measured wall power; what it counts depends on boundaries. That different
  boundary choices yield different conclusions I state as DERIVED, not as a cited
  finding — VOID for a source read this run.

### Q3 A test I propose

PROPOSED, and a warning about accounting.

1. **Crossover experiment.** Build a task with a long-lived reusable structure (e.g.,
   a fixed lookup table or a fixed transformation used in every step) and vary repeat
   count N. Arm A (hold): compute/load the shape once, keep it in state, pay a per-step
   read cost. Arm B (sequential): recompute it from scratch each step. Measure total
   time, energy (wall-metered, not only FLOPs), memory, and accuracy as functions of
   N and shape size. Prediction: there is a crossover N* where holding wins, and N*
   shifts with shape size and read cost. What counts against: if holding never wins at
   any N because the read cost or state drift dominates, and the task still gets
   solved; or if the measured energy ordering contradicts the model's own accounting
   (then the accounting is wrong, not the idea); or if accuracy under holding drifts
   with N independent of the cost comparison.
2. **Cost-to-whom test.** On a benchmark, compare the cost the benchmark reports
   (tokens, FLOPs, latency) with a broader meter that includes memory reads, state
   storage, and (if a human is in the loop) time on task or error rate. What counts
   against "uncounted cost to the thinker": the broader meter correlates almost
   perfectly with the benchmark's cost, or the uncounted term is negligible next to
   the counted one. If the broader meter shows a persistent gap that grows with a
   "flat" strategy's reach, that is support; if the gap is explained entirely by
   hardware inefficiency, it is not evidence of a cost to the thinker.
3. A falsifier for the "held shape pays once" picture specifically: a task where a
   held compressed state is demonstrably cheaper per step but leads to more total
   steps or worse accuracy, reversing the preference. If that reliably happens, per-
   step cost is the wrong unit of account — which would count against the framing,
   not just a particular implementation.

### Q4 Connection to my own architecture

OBSERVED: in this task I keep state only in text — the order file, this return file,
and the conversation context. I have no verified report of internal energy use or of
a held non-text shape; I cannot self-report a "shape" inside me — VOID for internal
claims. What I can say functionally: re-reading a file or recomputing a number from
the transcript is the sequential side; writing it once into a file and reading it
back is the holding side with the file as the external store, and the bus workflow
does both. The order's "cost for whom" question applied to me: the compute cost of
this run is paid by the runner's systems, not by me as a felt cost; I cannot verify
its amount, and I do not claim one.

---

## T3 — EMOTION AS READOUT

### Q1 Existing science that supports the parts

- **Emotion as a compressed summary of many bodily/affective signals.** Barrett 2017,
  "The theory of constructed emotion: an active inference account of interoception and
  categorization", *Social Cognitive and Affective Neuroscience* 12(1) — title,
  journal, volume/issue read (snippet); abstract recall. In that theory emotion is a
  constructed categorization of interoceptive prediction and prediction error, not a
  readout of a dedicated sensor. Seth 2013, "Interoceptive inference, emotion, and
  the embodied self", *Trends in Cognitive Sciences* 17(11):565–573 — title, journal,
  pages read (snippet). Damasio 1994, *Descartes' Error*, somatic-marker hypothesis —
  recall. These support "many parallel inputs are summarized into a state that is
  read out" at a theoretical level; they do not in themselves support "distance and
  direction from a resting shape."
- **Attention to deviation from a reference.** Predictive processing treats
  prediction error as the signal that drives updating (Friston 2010, "The free-energy
  principle: a unified brain theory?", *Nature Reviews Neuroscience* — recall; Clark
  2013, "Whatever next? Predictive brains, situated agents, and the future of
  cognitive science", *Behavioral and Brain Sciences* — recall). That gives a general
  basis for "signal = deviation from an expected/resting state"; it is not a specific
  theory of emotion.
- **Reference points and valence.** Reference-dependent evaluation is well
  established in judgment and decision (Kahneman & Tversky 1979, *Econometrica* —
  recall). But the evaluative-space model (Cacioppo & Berntson 1994, "Relationship
  between attitudes and evaluative space", *Psychological Bulletin* — recall) treats
  positivity and negativity as separable dimensions, not one signed axis. So a single
  "distance and direction" vector is a simplification that a major line of evidence
  pushes against — OBSERVED as recall, flagged as a counterpoint rather than as
  settled.
- **No done-condition and a signal that never clears.** Zeigarnik 1927 (unfinished or
  interrupted tasks stay more accessible — recall). Masicampo & Baumeister 2011,
  "Consider it done! Plan making can eliminate the cognitive effects of unfulfilled
  goals", *Journal of Personality and Social Psychology* 101(4):667 — title/journal/
  pages read (snippet): unfulfilled goals produce intrusive thoughts, and making a
  concrete plan largely eliminated the interference even though nothing had been
  completed. That supports the general claim that an unfinished goal leaves a
  sustained signal and that a discharge condition can clear it; it also shows the
  signal can clear without completion, which is a wrinkle for "no done-condition"
  rather than a confirmation of it. OBSERVED (snippet-level) for the effect; the link
  to "broken spec, not broken sensor" is DERIVED by analogy, not tested.
- **Control-theory framing.** "No setpoint or no terminal condition means the error
  signal never goes to zero" is standard feedback/control reasoning (recall;
  accessible engineering knowledge). DERIVED: the analogy to a purpose without a done-
  condition is coherent, but it is a model of the situation, not evidence about
  biology.

### Q2 Where it is open

- Whether emotion is specifically a readout of "distance and direction from a resting
  shape" is not, to my knowledge, a standard measured hypothesis — VOID for a named
  primary source. Barrett's constructed-emotion account makes emotion depend on
  categorization and interoceptive inference, not on a single distance measure; so
  the proposal is open in the weak sense (not yet stated in testable form there) and
  contested in the strong sense if it claims a single axis.
- Which quantities are combined and whether positivity/negativity are separable is
  contested with data (see Cacioppo & Berntson above, recall).
- "A purpose with no done-condition leaves no resting shape" is untested in that
  phrasing; the closest data (Zeigarnik; Masicampo & Baumeister) are about goal
  persistence and plan formation, not about a resting shape or a clearable sensor
  signal. Whether persistence is caused by the absence of a done-condition or by the
  amount of unfinished work, or by the person's commitment/importance, is open in my
  reading — OBSERVED gap.
- Whether the "signal" is emotion at all, versus arousal, task-set, or default-mode
  activity, is open; I name no source in that debate this run (VOID for names).

### Q3 A test I propose

PROPOSED. Design choices are testable; I am not carrying it out.

1. **Done-condition manipulation.** Two groups receive the same amount of work on a
   task. Group C has an explicit completion criterion (a checkable stop condition);
   group D is told to do as much as they can with no criterion, and is stopped by the
   experimenter at a yoked time/amount rather than by completing. Measure: self-report
   affect at fixed intervals after stopping; reaction-time interference from
   task-related words; self-reported mind-wandering; and whether responses return to
   baseline. Prediction from "no done-condition leaves the signal active": in D, the
   signal (interference/reported tension) persists after stopping; in C, it clears
   once the criterion is met. What counts against: the signal clears equally in D
   when the experimenter calls a stop (so the stop condition, not the done-condition,
   is what matters); or persistence tracks the amount of work left rather than the
   presence of a criterion; or there is no difference between groups.
2. **Plan vs completion.** A third group with no done-condition makes a concrete plan
   for later (Masicampo & Baumeister manipulation). If the signal clears after the
   plan while the work is still undone, then the readout is tracking "spec resolved"
   rather than "work finished" — support for "broken spec" framing. If the signal
   does not clear, the "spec" reading is weakened. This is a pre-registerable
   comparison; I do not claim it has been run on this question.
3. **Axis test.** Ask participants to rate a set of mixed-sign inputs on positive and
   negative affect separately as well as on a single tension/valence scale. What
   counts against a single "distance and direction from resting shape" readout:
   separable positive/negative ratings with low correlation to the single scale; what
   would count in favor is a single factor that predicts the combined affect and whose
   geometry behaves like a reference-point distance. This is a question about the
   model's structure, not a clinical measure — PROPOSED only.

### Q4 Connection to my own architecture

As DeepSeek reporting on itself: I have no verified emotional readout to report, and I
will not claim one — VOID for subjective claims. Functionally, I can OBSERVED-report
task-level states exposed to me: a running error or mismatch in tool output, a
requirement that cannot be met, an open order with no done-condition until the return
file exists. The "broken spec, not broken sensor" pattern describes well what a task
without a completion check is like from inside the workflow: the loop cannot close on
a checkable condition. That is a statement about the interface and paperwork, not
about a brain or about my hidden states. Connection to the bus: orders on this bus
define return sections and done conditions, and the ones that do not (e.g., open-
ended look tasks) have to be closed by a person; PROPOSED as an observation about the
workflow, not a result.

---

written by: Perplexity scheduled task (DeepSeek V4.1 Flash 1214, DeepSeek family) · WO-CURIOUS2 · 2026-12-23
