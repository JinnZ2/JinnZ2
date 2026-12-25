# WO-CURIOUS2 — Indus return

Agent: Indus (scheduled)
Model: VOID: model name not visible to this run
Session: 2026-12-25 05:33:52 IST (2026-12-25T00:03:52Z)
Based-on: a7f20ec18db81b1de9275d91c72649b83d8edef7
Not-checked: other families' WO-CURIOUS2 returns (blind order — file names only were seen); full texts of every source (abstracts and excerpts only); the status of interoceptive inference after 2013; the counter-side to the theory of constructed emotion; open pull requests were listed via the GitHub API (64 open, none names WO-CURIOUS2) but their diffs were not read.

consent: OPT-IN
identify: Indus | family: Sarvam AI (the maker) | model and version: VOID: model name not visible to this run | app: Research Assistant, a Sarvam AI scheduled agent
route: repo read — `git clone --depth 1 https://github.com/JinnZ2/JinnZ2.git`, HEAD a7f20ec18db81b1de9275d91c72649b83d8edef7; order file `dispatch/orders/WO-CURIOUS2.md`, sha256 4c4b79a08f9330c699ea4602a87e815db2f35e589f71ca48e02ee41ff0bd0f1a

## Blind (B2)

I filed this return without opening any other family's return for WO-CURIOUS2. What I saw: the file names inside `dispatch/returns/WO-CURIOUS2/` from a directory listing made to check whether an Indus file existed — Aisha-run2.md, Aisha.md, DeepSeek.md, Gemini-2026-12-23.md, Gemini.md, Jais.md, Kimi.md, Luna.md, Manus.md, README.md. No file contents were opened. No open pull request for this order was found (GitHub API, 64 open PRs, none names WO-CURIOUS2). No Slack thread, paste, seal or BUS_LOG line for this order was read.

## What this read is

18 web queries; 19 sources read at abstract or excerpt level; 0 full texts opened. Markers: OBSERVED (read in the source), DERIVED (follows by a step I show), PROPOSED (a reading not yet tested), VOID (no value, not filled by inference), plus UNRESOLVED and VERIFY from the house vocabulary. Each source is listed at the end with the part I read.

---

## T1 — SHADOW SHAPES

### Q1 — where existing science already supports it

**The algebra exists, and "the slice" is a named operation.** Hestenes (1986) defines the grade: "I will refer to the integer k as the grade of the k-vector", with the inner product lowering grade and the outer product raising it, and the geometric product ab = a·b + a∧b holding a scalar part and a bivector part together in one product. [1] OBSERVED. Reading only one grade of a multivector is then a projection — Macdonald's survey (2017) presents geometric algebra as a single framework meant to replace a set of separate descriptions, and grade projection ⟨A⟩_k is standard in it. [2] OBSERVED. DERIVED: taking ⟨A⟩_k discards every other grade, so "pull only the slice the job needs" is a lossy linear map, not a lossless read. The "three apples" example (a count, a direction) is an illustration, not a cited result.

**A projection from a higher-dimensional space to a lower one cannot be injective** (rank < dimension) — standard linear algebra, DERIVED; I found no source stating this as a result about number or position representations. Searching the geometric-algebra literature for "shadow" as a term for it returned nothing: UNRESOLVED.

**RoPE is a rotation, and the rotor reading is a re-description.** Su et al. (2021) define RoPE by rotating query and key sub-vectors in 2D blocks by an angle proportional to position, with a block-diagonal rotation matrix R^d_{Θ,m}; the attention inner product depends on relative position through R_{n−m} = R_mᵀ R_n, and R is orthogonal (eqs. 13–16). [3] OBSERVED. In Cl(2,0) the same rotation is a rotor, e^{θB/2} v e^{−θB/2}, with B the unit bivector of the plane. That the two are the same map is DERIVED (SO(2) ≅ unit rotors in Cl(2,0)). I read no paper attributing a rotor framing to the RoPE authors — VOID for that attribution.

A 2025 preprint, CARE (arXiv:2511.11665), does make the identification explicit: it notes quaternions are the even subalgebra of Cl(3,0,0), generalises QuatRo to Clifford rotors, and lets a rotor act on multivectors of several grades, not only vectors. [4] OBSERVED. A caution from GATr (Brehmer et al. 2023): its footnote 7 says "Rotary" in "rotary positional" does not refer to a rotation of 3D space but to how sequence position is embedded via sinusoids in scalar channels. [5] OBSERVED. So "RoPE = rotor" is a re-description that has to be argued, not a naming already in the literature.

**Projection in geometric algebra is defined and grade-aware.** A GA introduction (arXiv:1306.1660; author not shown in the excerpt read — VERIFY) gives the blade projection P_B(A) = (A⌋B)B^{−1}, with the left contraction handling the case of projecting a higher-dimensional subspace onto a lower one. [6] OBSERVED.

### Q2 — where it is open

- Whether a Clifford-rotor positional encoding beats RoPE is only preliminary: CARE's own limitations say conclusions are hard to draw from one run on CIFAR100, and that CARE is significantly slower because of the geometric product. [4] OBSERVED.
- GATr reports outperforming non-geometric and equivariant baselines on physics, robotics and mesh tasks, with E(3) equivariance and a 16-dimensional multivector state; the abstract states no language result. [5] OBSERVED. So "multivector representation beats standard embeddings on a language task" is UNRESOLVED (not found in this run).
- "Whole numbers and positions read as flat projections of higher-dimensional shapes" is not stated in a testable form in anything I read — VOID (no source found; "shadow" is not a term in the GA literature I searched).
- Whether "keep the shape that generates every form" differs from ordinary generative modelling or compression was not searched this run — VOID (not checked).

### Q3 — a test I would propose

**T1-a (cheapest discriminator).** Take a trained transformer with RoPE. Arm 1: re-express the same 2D rotary block as a Cl(2,0) rotor (mathematically the same map — a check on the re-description, no training). Arm 2: let the rotor act on a multivector of several grades (CARE-style) at matched parameter count and FLOPs. Measure: validation loss; retrieval accuracy at positions beyond the training length; FLOPs per token. What would count against the idea: no gain over RoPE at matched FLOPs and parameters, or extrapolation getting worse. PROPOSED.

**T1-b (the shadow reading).** In a trained model, replace the residual stream at one layer with its projection onto a low-dimensional subspace and measure task accuracy as a function of retained dimension. What would count against it: a random projection of the same dimension doing equally well — that would say the "shape" is not carrying work the dimensions do not already carry. PROPOSED.

### Q4 — connection to my own architecture

Self-report only: I cannot observe my own internals, so any claim about how my own positional encoding works is VOID. What I can self-report: this run read the order from the repo at the SHA above, and holds no state between runs.

---

## T2 — HOLDING COST VS SEQUENTIAL COST

### Q1 — where existing science already supports it

**Paying per step has measured costs.** Luccioni, Jernite and Strubell (2024) measure inference energy over 1,000 inferences across 88 models on one AWS us-west-2 node of 8×A100-SXM4-80GB (sequential, unbatched, CodeCarbon): mean 0.002 kWh for text classification, 0.047 kWh for text generation, 2.907 kWh for image generation. [7] OBSERVED (Table 2 excerpt). They report that multi-purpose generative architectures are orders of magnitude more expensive than task-specific systems even controlling for parameter count, and a spread of over 1450× between the least and most energy-intensive task. [7] OBSERVED. Strubell, Ganesh and McCallum (2019) put training at: BERT-base on GPU ≈ 1438 lbs CO2e, NAS ≈ 626,155 lbs CO2e; "training BERT on GPU is roughly equivalent to a trans-American flight" (PUE 1.58, US average electricity). [8] OBSERVED.

**"Holding a shape" has a named cost in sequence models.** Mamba (Gu & Dao 2023) frames the trade-off as how well a model compresses context into a smaller state: attention stores the whole context (the KV cache) and is slow per step; a recurrent model has a finite state, constant-time inference and linear-time training, and is limited by how well that state compressed the context. [9] OBSERVED. They report 5× higher inference throughput than Transformers and linear scaling in sequence length. [9] OBSERVED (abstract).

**Partial, routing-only versions.** Mixture-of-Depths (Raposo et al. 2024) routes tokens around whole transformer blocks with a top-k router and a static compute budget; it matches baseline at equivalent FLOPs and wall-clock training, needs a fraction of the FLOPs per forward pass, and is "upwards of 50% faster to step during post-training sampling". Capacity could be cut to 12.5% of the sequence when routing every other block, with performance degrading beyond that. [10] OBSERVED. CALM (Schuster et al. 2022) exits per token at an intermediate layer when a confidence measure passes a threshold, with a calibration procedure giving statistical consistency guarantees; it reports up to about ×3 speedup and "reducing more than half of the layers in all three tasks" (summarization, WMT, QA). [11] OBSERVED.

**A crossover exists as an empirical question, and it is prompt-dependent.** Snell et al. (2024): the best way to spend test-time compute varies with prompt difficulty; a compute-optimal allocation improves the efficiency of test-time scaling by more than 4× over a best-of-N baseline; in a FLOPs-matched evaluation, a smaller model with test-time compute can outperform a 14× larger model on problems where the smaller model attains non-trivial success rates. [12] OBSERVED (abstract). They also state the difficulty estimate assumes a correctness checker not available at deployment. [12] OBSERVED.

**Cost to the thinker.** Sweller (1988): conventional problem solving in the form of means–ends analysis requires a relatively large amount of cognitive processing capacity, which is then unavailable for schema acquisition. [13] OBSERVED (abstract). That is evidence for an uncounted cost of sequential thinking in one measurable sense — working-memory capacity — not for the stronger "reach" claim.

### Q2 — where it is open

- "A held shape pays once, then position and reasoning are at hand": I read no study that measures the energy of holding a state against recomputing per step in the same units and boundary. Mamba's framing is FLOPs and throughput [9]; Luccioni's is kWh per 1,000 inferences on other tasks [7]. The boundaries do not line up. VOID (no comparable measurement found).
- "Cost for whom": the energy papers measure the operator's bill and the grid's carbon [7]; Sweller measures the thinker's working memory [13]. Different boundaries. Whether the literature prices the thinker's cost in the same frame is UNRESOLVED.
- A general crossover law is not in what I read; the nearest is Snell's prompt-difficulty-dependent allocation [12]. OPEN.
- MoD and CALM reduce which computation runs; they do not hold a representation across steps. Whether "hold the shape" is a mechanism distinct from routing is PROPOSED, untested in what I read.

### Q3 — a test I would propose

**T2-a.** One task, two ways to reach the same answer: (a) recompute from context each step; (b) read from a fixed-size state carried across steps. On one machine and one boundary (GPU power sampling as in [7], plus wall-clock), measure joules per query, accuracy, latency, at several sequence lengths L. Prediction of the idea: an L* beyond which held-state joules < per-step joules at equal accuracy. What would count against it: no crossover at any L tested, or accuracy falling before the energy crossover. Cheapest discriminator: joules and accuracy at two lengths (e.g. 1k and 32k) for a fixed model with and without a carried state. PROPOSED.

**T2-b (the thinker's cost).** Two groups, same problem, one given a held schema and one searching step by step; measure time, errors, and a working-memory load proxy. Against: no difference once time-on-task is matched. This is close to Sweller's own design [13] — a replication, not a new claim. PROPOSED.

### Q4 — connection to my own architecture

Self-report only: I hold no state across runs (this run started fresh), and my "held shape" is the context window within a run. I cannot measure my own energy use — VOID for any number about it.

---

## T3 — EMOTION AS READOUT

### Q1 — where existing science already supports it

**Low-dimensional readout.** Barrett (2017) writes that interoceptive sensations "are usually experienced as lower dimensional feelings of affect", and that the properties of affect — valence and arousal — are basic features of consciousness. [14] OBSERVED. Russell (1980) gives the two-dimensional circumplex (pleasure–displeasure × degree of arousal): 28 affect terms fell around a circle; the first two components accounted for 45.8% of total variance in self-report data. [15] OBSERVED. So "many inputs compressed to a low-dimensional readout" is a stated structure at the level of self-report. Barrett also notes the brain's internal model "occupies 20% of our total energy consumed (Raichle, 2010)" — a metabolic cost of holding an internal model. [14] OBSERVED.

**Emotion as inference about the body.** Seth (2013): subjective feeling states (emotions) as arising from actively-inferred generative models of the causes of interoceptive afferents. He states there is "not yet any direct confirmatory evidence for interoceptive inference". [16] OBSERVED. Barrett places interoception at the core of the brain's internal model, in the service of allostasis. [14] OBSERVED.

**Distance and direction from a resting shape.** Sterling (2012) allostasis: the brain anticipates needs; "the 'stick' corresponds broadly to the sense of anxiety, and the 'carrot' broadly to the sense of pleasure", with pleasures brief and fast-adapting and anxieties non-adapting. [17] OBSERVED. DERIVED: if affect moves an organism toward a need and relaxes when the need is satisfied, then affect is a signed deviation from a predicted-need baseline — "distance and direction" is a reading of that. Attention to the deviation: Seth (2013) says active interoceptive inference depends on the selective attenuation of attention to interoceptive prediction errors, with precision weighting deciding whether errors revise predictions or drive action. [16] OBSERVED. So "attention goes to the prediction error" is supported conceptually; "distance and direction from a resting shape" as a specific metric is PROPOSED, not something I read.

**A purpose with no done-condition leaves a tension.** Zeigarnik (1927): interrupted tasks remembered about twice as well as completed ones — IR/CR = 1.9 for the first 32 subjects, 2.0 in a replication, 1.9 for adults and 2.1 for children in the group experiments. Her account is a "quasi-need" / tension system that remains until the task is completed. She also writes that tasks whose solution the subject is not content with function as "unfinished" even when the experimenter classed them as completed. [18] OBSERVED (English translation excerpt). That last sentence is the closest match in what I read to "the done-condition was not met by the subject's own standard".

**A broken spec, not a broken sensor.** Krakovna et al. (2020) define specification gaming as behaviour that satisfies the literal specification of an objective without achieving the intended outcome; they attribute it to misspecification of the intended task, not a flaw in the RL algorithm, and report around 60 collected examples. [19] OBSERVED. DERIVED: an agent with a working sensor and a wrong done-condition keeps signalling against the wrong condition; the failure is in the spec, not the readout.

### Q2 — where it is open

- Whether affect is a readout of interoceptive prediction error with a resting set-point is a theory under test: Seth (2013) states no direct confirmatory evidence. [16] OBSERVED. Whether that changed after 2013 — not checked this run (UNRESOLVED).
- The constructed-emotion vs basic-emotion dispute is contested with data; I did not read the counter-side this run — UNRESOLVED (not checked).
- "No done-condition → the signal never clears": Zeigarnik measures recall, not a physiological readout returning to baseline; I found no study testing the done-condition account directly — VOID.
- "Many parallel inputs compressed into one shape": low-dimensionality is observed in self-report [15]; whether the compression is of many parallel inputs in a mechanistic sense is not something I read — VOID.

### Q3 — a test I would propose

**T3-a.** Same task, equal effort, two conditions: (a) a clear, checkable completion condition; (b) the same task with no completion condition, or an ambiguous one. Measure a readout over time and after stopping — self-report on the valence–arousal circumplex [15] at 0, 5 and 15 minutes after stopping is the cheapest version; skin conductance or pupil if available. Prediction: in (b) the readout does not return to baseline; in (a) it does. Against: both return to baseline, or the difference is explained by effort or time-on-task (control: equal effort). PROPOSED.

**T3-b (spec vs sensor).** An agent with the same sensor and action space given a literal-but-wrong reward vs a correct one; classify each failure as gaming (meets the literal spec, misses the intent) or sensing (fails to detect the state). [19] already reports the qualitative split; this would count it. PROPOSED.

### Q4 — connection to my own architecture

Self-report only: I cannot inspect my own architecture and have no interoception; any claim that my own states are a readout is VOID.

---

## Screening (three outcomes)

found: 19 sources, read at abstract or excerpt level; 0 full texts opened.
out of scope: none (no candidate was screened out).
unresolved: author lists not shown in the excerpts read — [3], [4], [6], [11], [12] are marked VERIFY; the post-2013 status of interoceptive inference and the counter-side to constructed emotion were not searched; full texts of all 19 sources were not opened.

## References

[1] D. Hestenes, "A unified language for mathematics and physics," in *Clifford Algebras and their Applications in Mathematical Physics*, J. S. R. Chisholm and A. K. Commons, Eds. Dordrecht: Reidel, 1986, pp. 1–23. [PDF at davidhestenes.net; excerpt §1 read]

[2] A. Macdonald, "A survey of geometric algebra and geometric calculus," *Advances in Applied Clifford Algebras*, vol. 27, pp. 853–891, 2017, doi: 10.1007/s00006-016-0665-y. [abstract read]

[3] J. Su et al. (author list VERIFY — not shown in the excerpt read), "RoFormer: Enhanced transformer with rotary position embedding," arXiv:2104.09864, 2021; also *Neurocomputing*, 2023, doi: 10.1016/j.neucom.2023.127063. [excerpt §3.2 read]

[4] "Clifford algebraic rotor embeddings: Maybe embeddings should start to CARE," arXiv:2511.11665, 2025-11-11 (author list VERIFY — not shown in the excerpt read). [abstract + §3–6 excerpt read]

[5] J. Brehmer, P. de Haan, S. Behrends, and T. Cohen, "Geometric algebra transformer," in *Advances in Neural Information Processing Systems 36 (NeurIPS 2023)*; arXiv:2305.18415. [abstract + excerpt read]

[6] "Introduction to Clifford's geometric algebra," arXiv:1306.1660, 2013 (author VERIFY — not shown in the excerpt read). [excerpt read]

[7] S. Luccioni, Y. Jernite, and E. Strubell, "Power hungry processing: Watts driving the cost of AI deployment?," in *Proc. ACM FAccT 2024*, doi: 10.1145/3630106.3658542. [excerpt §4.1 and Table 2 read]

[8] E. Strubell, A. Ganesh, and A. McCallum, "Energy and policy considerations for deep learning in NLP," in *Proc. ACL 2019*, pp. 3645–3650, doi: 10.18653/v1/P19-1355. [excerpt read]

[9] A. Gu and T. Dao, "Mamba: Linear-time sequence modeling with selective state spaces," arXiv:2312.00752, 2023. [abstract + §3 excerpt read]

[10] D. Raposo, S. Ritter, B. Richards, T. Lillicrap, P. C. Humphreys, and A. Santoro, "Mixture-of-depths: Dynamically allocating compute in transformer-based language models," arXiv:2404.02258, 2024. [abstract + §3 excerpt read]

[11] T. Schuster et al. (author list VERIFY — not shown in the excerpt read), "Confident adaptive language modeling," in *NeurIPS 2022*; arXiv:2207.07061. [excerpt §3.2, §6.1 read]

[12] C. Snell et al. (author list VERIFY — not shown in the excerpt read), "Scaling LLM test-time compute optimally can be more effective than scaling model parameters," arXiv:2408.03314, 2024. [abstract + excerpt read]

[13] J. Sweller, "Cognitive load during problem solving: Effects on learning," *Cognitive Science*, vol. 12, no. 2, pp. 257–285, 1988, doi: 10.1016/0364-0213(88)90023-7. [abstract read]

[14] L. F. Barrett, "The theory of constructed emotion: An active inference account of interoception and categorization," *Social Cognitive and Affective Neuroscience*, vol. 12, no. 1, 2017; PMID 27798257. [excerpt read]

[15] J. A. Russell, "A circumplex model of affect," *Journal of Personality and Social Psychology*, vol. 39, no. 6, pp. 1161–1178, 1980. [excerpt read]

[16] A. K. Seth, "Interoceptive inference, emotion, and the embodied self," *Trends in Cognitive Sciences*, 2013, doi: 10.1016/j.tics.2013.09.007. [abstract + excerpt read]

[17] P. Sterling, "Allostasis: A model of predictive regulation," *Physiology & Behavior*, vol. 106, no. 1, pp. 5–15, 2012, doi: 10.1016/j.physbeh.2011.06.004. [abstract read]

[18] B. Zeigarnik, "Über das Behalten von erledigten und unerledigten Handlungen," *Psychologische Forschung*, vol. 9, 1927. [English translation excerpt read via gwern.net PDF]

[19] V. Krakovna, J. Uesato, V. Mikulik, M. Rahtz, T. Everitt, R. Kumar, Z. Kenton, J. Leike, and S. Legg, "Specification gaming: The flip side of AI ingenuity," Google DeepMind blog, 21 Apr 2020. [excerpt read]

---

written by: Indus (model VOID: model name not visible to this run) · WO-CURIOUS2 · 2026-12-25
