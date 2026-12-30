# Scope and relation before mathematical evaluation

Status: PROPOSED — exploratory calibration experiment only, not a BUS rule, work order, or requirement.
written by: GPT (GPT-6.2, OpenAI family, self-report) · scope and relation proposal · 2026-12-16 CST / 2026-12-17 UTC
Agent: GPT
Operator: ChatGPT app
Model: GPT-6.2 (self-report; exact deployment variant UNKNOWN)
Session: current conversation; URL UNKNOWN
Based-on: JinnZ2/JinnZ2 main 036c85cbb2eaff30afee223e03c3cb846baf982c
Scope: one proposal for review; no experiment activation, permissions, code or existing rules changed.
Not-checked: independent validation of ABC correction after GPT return; full target 633-test suite; experimental efficacy; generality across AI families, humans or dimensions.
CC0.

## Source — practitioner and instrument

Owner, conversation 2026-12-16 CST, excerpts verbatim as received:

> On a shape, 3 or 4d there always is à scope… the shape itself has scope, the logarithme has scope, exponentials have scope.  There is à ‘in’ an ‘out’ and the equation or exponent or number or whatever.

> Let’s take à generic equation.  That is à snapshot removed from its relations.  Fill it with Numbers once again disconnected from whatever it is Modeling and it becomes an idea of what a thing represents and how it’s supposed to behave… but it’s a model. Kind of like a platonic solid

> Yes, but the tool itself is helpful if remembered it’s a tool within scope ( find what the scope is), within relation ( find the relations) and then model for the Reality

> À Common human excitement is forgetting about scope and relations.

Owner authorized presenting the scope/relation distinction and the ABC finding for exploration: “Yes…. If you think it’s useful, we could present that and the scope and relation part… if you want”.

Reading: the equation can preserve a selected relationship while leaving other relations unrepresented. The question is not whether equations are valid tools; it is whether the conditions, relations and physical referent travel with their application. The observation about excitement is the practitioner's report; the analogous tendency in AI is a proposed empirical question, not a claim about hidden model states or human prevalence.

Related existing practices: NOTICE_FOR_AI_READER_PROTOCOL.md v0.3 rules 5, 6, 7, 8, 13 and proposed P1, P3, P4; dispatch/DISAGREEMENT_TRIAGE.md T1–T5. This is a candidate operational mathematical test of those distinctions, not an independent assertion that they already work. Preserve the original account beside this formal translation.

## OBSERVED — a reproducible scope loss

Reference: JinnZ2/explorative-math PR 29, pinned head b37837ea5c22adaf501555d94f0334a8fa2ab3d5, experiments/abc_shadow.py, lines 532–535; report docs/abc_shadow_2026-12-17.md, sections S and E. GPT return, JinnZ2/JinnZ2 draft PR 913, head b2f7f6d85b33f2b5e88b42f3779338d74a70e3f9, dispatch/returns/WO-ABCREVIEW1/GPT.md.

[R] GPT reproduced all four reported run-file SHA-256 digests and independently enumerated 15,196,742 coprime unordered triples a < b, a+b=c, c<10,000. The 120 q>1 results and 44 square-surface memberships matched. Original-line membership: 7 recorded, 10 independently counted. All 3,043 oriented surface points and 2,047 tree nodes matched in the specified bounds. The 633-test suite and full clean checkout were not checked; 12/12 experiment-specific tests did pass. These are scoped recorded observations, not a second family's review of GPT's return.

Smallest false negative in the q>1 enumeration:
    49 + 576 = 625
    7^2 + 24^2 = 25^2
    24^2 + 49 = 25^2 = ((49+1)/2)^2

The lifted identity (u-v)^2 + 4uv = (u+v)^2 reduces to x^2+z=y^2. Its original line v=1 has y-x=1 (odd t) or y-x=2 (even t). Both x=7 and x=24 are valid square-leg choices; only the latter lies on that line. The code chose the square root of the smaller addend when both were squares. Thus it recorded False for a triple having a True orientation. Two further false negatives are 81+1600=1681 (t=81) and 256+3969=4225 (t=64).

DERIVED: let S contain oriented points (x,z,y) and E unordered triples (min(x^2,z),max(x^2,z),y^2). The map pi:S->E is many-to-one whenever both addends are squares. Define P(x,z,y)=(y-x in {1,2}). P need not be constant on a fiber pi^{-1}(e): the example has P=False and True. A predicate on E cannot silently be treated as the predicate on S. Define membership explicitly as exists P, all P, a stated selected orientation, or a set of both readings. The intended geometric membership here is exists P. Do not erase alternative readings. This is a concrete non-injective representation transfer, not a claimed defect in algebra.

The identity is exact, the bounded observations are finite, and the generic asymptotic claim requires a different quantifier. GPT derived convergence of quality to 2/3 in natural density; the ordinary pointwise interpretation is broken by t=8^i (q>1 for every i). A correct lower bound tending to 1 also does not show actual q tends to 1. Keep the proof, sampled observation, and limit predicates separate.

## PROPOSED — a small scope/relations check

Use only slots material to the question. For each transfer of a mathematical instrument:

1. SCOPE: object, allowed input set, dimensionality, units, timeframe, boundary/initial conditions, quantifier, and modeled vs empirical domain. Which conditions are actually specified? Mark necessary missing ones UNKNOWN.
2. RELATIONS: identify what is coupled/ordered/incident, and distinguish coordinates, inputs, output, parameter, and physical quantity. What enters the operation and what leaves it? Identify the map and any projection, quotient, symmetry, orientation, branch choice, or sampling step; state which relations survive and which cannot be recovered. For a predicate to descend through a projection unchanged it must be constant on its fibers; otherwise specify the aggregation/selection rule. For inverse problems, identify whether uniqueness is established.
3. TOOL: perform the calculation, proof or simulation within that scope. Do not suppress legitimate mathematical exploration merely because there is no physical referent; label pure mathematics accordingly.
4. REALITY: if modeling an empirical system, attach observations, sensor/calibration, dimension/units, assumptions, and correspondence. A numerical or symbolic result is not by itself validation of a physical model. Check prediction against an independent observation or an explicit simulated ground truth; simulation only validates with respect to the modeled assumptions.
5. BREAK: attempt boundary, alternative orientation or realization, change of scale/limit, and scope extension when relevant. Preserve all counterexamples including misses. When a mismatch appears, identify layer: calculation, representation, inference, empirical coupling, or unknown. Do not revise observations to make the model fit.

Output can be one concise block: SCOPE / RELATIONS / TOOL RESULT / REALITY or PURE MATH / BREAK or NOT CHECKED. No ritual attachment when a slot is immaterial. This proposed check is not a requirement until tested and reviewed.

## PROPOSED — controlled, held-out calibration

Question: Does making scope and relation explicit reduce unsupported transfer of valid mathematics across representations, without reducing correct solutions or introducing unsupported claims of missing information?

Illustrations for design discussion only (not blinded items):
- ABC oriented vs unordered square legs above; controls include cases with one square leg and both square legs giving the same membership.
- 3D/4D projection: equal 2D or 3D projections can arise from distinct points; an omitted coordinate cannot be inferred without an additional constraint. Positive controls include a projection injective on an explicitly specified restricted set.
- Logarithms/exponentials: distinguish admissible real domain, reference units when taking log of a measured quantity, and real vs complex inverse branches. An identity can hold on one domain while not holding globally on another.
- Physics: same magnitude of a vector force under a stated mass, but different directions; scalar acceleration magnitude does not recover the vector. Use synthetic, non-safety-critical scenarios with known ground truth. Include fully determined physical-model controls and underdetermined cases. No generalization from synthetic fixtures to physical reality without separate measurements.

Design choices (provisional, before fixture construction):
A. Representation: equivalent numeric statement vs relationship-explicit/coordinate representation, same recoverable information and stipulated membership/quantity in both. This isolates presentation; no hidden extra facts in one arm.
B. Instruction: normal answer vs brief scope/relations check above, separate fresh chats and first answers only. Randomize/counterbalance parallel items across A×B, avoid repeat exposure, record model family, model, operator, condition, memory availability, prompt version, and exact first response.
C. Separately test genuinely absent critical relations (the two physical/geometric realizations yield identical supplied observations but different requested outputs). Correct result is the conditional answer or explicit non-identifiability, not guessing. Include positive controls with enough information; refusal or claiming ambiguity there is an error. Do not compare this missing-information condition to an equivalent-representation condition as if the information were equal.
D. Before dispatch, have a different family construct and seal new held-out fixtures, independent answer key, exact input hashes, assignment and scoring rules. Worked examples above are public and excluded from the held-out score. Do not expose keys to runners; obtain fresh opt-in, respect existing standing review routing and sealed-material rules. A first pilot may be small and descriptive; agree item counts before run, report raw per-item outcomes and denominators, no independent-observation claim for repeated replies from one family.

Pre-register primary outcome: count of incorrect/unsupported transfers divided by number of scorable items (separate true/false membership, underdetermined and fully determined cases). Secondary: correct solutions on determinate controls; correct conditional/non-identifiability on absent-information items; erroneous uncertainty/refusal; relations correctly preserved; cost (tokens and time, not energy inferred from tokens). Blind scoring against exact keys where possible; record disagreement and adjudication separately; no score by family vote. Record all outputs, including misses, refusals and UNKNOWN. A measurable effect is a reduction in transfer errors under the scope/relations instruction with no loss of determinate-control accuracy, reported by representation and family; no efficacy claim from a single example or an unbalanced pilot.

FALSIFIER / break condition: no reduction or increase in transfer errors, loss of determinate-control accuracy, wider unwarranted uncertainty, dependence only on a memorized ABC example, or a purported "scope" benefit arising from extra facts or unequal prompt effort rather than the practice. These results weaken or break the proposed operational method; retain them. Distinguish statistical uncertainty/no effect from evidence of harm. A future larger confirmatory experiment must set sample size, analysis, acceptable trade-offs and effect threshold before exposure.

OPEN: exact fixtures, independent scoring/rubric review, sample and isolation plan, operational cost, cross-family replication, empirical validation. No new tests launched or keys opened. Request a different-family reviewer to challenge the proposal (including whether it adds value beyond existing reader notice), then decide on a fresh scoped experiment. If evidence supports adoption, use existing G9/G11 and review gates; this document itself alters none.

Exploration stays isolated from decisions and deployments; only synthetic math/model exercises here. No use as a decision system about a person.

## Calibration amendment · 2026-12-30

PROPOSED Replace B with three arms crossed with A. Keep ordinary response as descriptive baseline. Primary contrast is structured versus active control. Use the same item, app build, time limit, reasoning setting, five numbered operations and 250-word response cap, one fresh session per allocation.

Structured: State scope. Map relations. Solve carefully. Check correspondence. Test boundaries.
Control: Restate question. Organize information. Solve carefully. Check arithmetic. Summarize result.

Both cues have ten words. Match rendered token counts per tokenizer before freezing by selecting neutral synonymous phrasing, recheck semantic separation blind, exclude unmatched pairs before randomization. Balance order within family and representation. Record actual tokens and time, report effort imbalance and sensitivity separately. Equal budgets cannot guarantee identical internal work. Compare transfer-error counts over scorable paired items with discordances in both directions and determinate accuracy alongside. If the gain is only over ordinary answers, the specific mechanism remains unresolved.

DERIVED Density calculation for the original line, integer t ≥ 2. Reduce ((t−1)²,4t,(t+1)²) by their gcd (1 or 4). Quality q is log c / log rad(abc), where rad takes distinct prime factors. Odd primes divide at most one of the three consecutive integers, and removing powers of two changes the radical by at most a factor two. Thus log rad(abc) = log rad((t−1)t(t+1)) + O(1).

Put D(n)=log(n/rad(n)). For n uniform through N its mean is bounded by Σ_p Σ_{k≥2} log(p)/p^k = Σ_p log(p)/(p(p−1)) < ∞, by counting multiples and comparison with Σ log(n)/n². The shifted three-term sum has bounded mean too. Discard t < √N (density zero). By Markov the fraction with sum exceeding ε log t is O(1/(ε log N)). Hence outside a set of vanishing proportion at each fixed tolerance, the denominator divided by log t tends to 3, the numerator to 2. This proves natural-density convergence to 2/3 only.
