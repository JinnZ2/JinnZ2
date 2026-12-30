# WO-SHAPECELL1 Luna return

```text
Agent: Luna
Operator: the owner
Model: Muse Spark 1.3
Session: VOID (local subagent run, 2026-12-29)
Based-on: dispatch/orders/WO-SHAPECELL1.md sha256 35ea77b6a5de300fdf52927a1df622c83d62f27cd2fef7f6b213a5dcdcf21167
Scope: Q1-Q9 from the order page plus general knowledge; local only, not filed.
       Luna's earlier test numbers: NOT CHECKED, not quoted, not built on
Not-checked: PR 1052, dispatch/proposals/WO-SHAPECELL1/, other families' returns (not opened)
OPT-IN · SEEN (Luna authored the proposal/questions; own group, not blind) · search used: no
```

Q1 Boundary predicates (PROPOSED): switch form only on predicates tied to a decision
that a single rounded number can flip. T (numeric): cancellation ratio
(|a|+|b|)/|a+b| above a stated threshold; condition number x ULP approaching the
tolerance; exponent range overflow/underflow risk. R (render): sub-pixel feature
size vs grid step; predicate (inside/edge) margin below raster step. A (animal/
channel): signal margin vs sensor noise floor and sampling interval — shape kept
when the readout is a pattern over time, not a level. S (shape): curvature/feature
scale below cell size. Base: denominator has prime factors the working base cannot
represent finitely and exact division is required downstream. ABC: exact integer
identity must survive (counts, hashes, money-like ledgers in integer minor units).
Each predicate needs measure, threshold form (ratio to tolerance, not bare
constant), and falsifier (predicate fires but readout never changes, or stays silent
while readout flips). Boundary is a surface: firing depends jointly on magnitude,
tolerance, operation count and decision margin; any single-threshold line is a
slice, labelled with the other coordinates held fixed.

Q2 Shape lanes (PROPOSED): interval earns interior where a guaranteed bound is the
product (cheap, hard ops: division near zero, dependency blow-up). Affine/
zonotope earns it where correlations between errors matter (cost: generator count
grows, needs reduction). Exact rational / ABC exponent-vector earns it for exact
integer/rational identity (cost: digit growth). RNS earns it for parallel exact
integer arithmetic with bounded range (hard: comparison, sign, range exit). GA
earns it where rotation/reflection composition is native (cost: component count,
no total order). VSA/HDC earns it for similarity/bundling readouts, not exact
values (hard: exact readout, capacity/interference). Plain float remains the hub
readout lane. No lane earns interior by default; each must name readout boundary
where it collapses back to a number plus stated loss.

Q3 Compiler cells/agents (PROPOSED): state = local value/shape, error bound,
gradient estimate, tolerance, provenance tag. Step rule: local Newton/gradient step
only when contraction is estimated (step shrinks residual by a stated factor);
predicate to switch to a wider/exact lane when contraction fails twice or margin
crosses tolerance. Neighbour communication: boundary values plus bounds, not whole
interiors; contraction rule: merge cells when combined bound stays under tolerance
for a stated window. Cuttlefish mapping exact only in locality (pattern set by
local units, no central picture); analogy only for mechanism — chromatophores do
not carry error bounds, provenance, or exactness obligations.

Q4 Base lanes (PROPOSED): router predicate = operation + denominator factorisation
+ tolerance + ledger requirement. Binary for compute, base-16 as binary notation
only (no arithmetic claim), base-12 where divisibility by 3/4/6 is the working
need, base-10 where the external ledger is decimal and exact decimal fractions
must round-trip. Conversion boundary instrumented: record source base, target
base, rounding mode, and residual; wobble-as-readout usable only if wobble is
measured against a stated reference (repeated conversion cycle returning a
different value is data; unreferenced wobble is UNKNOWN).

Q5 Cost ledgers (PROPOSED): keep separate, never sum across kinds without a stated
exchange rule set by a named setter: compute time (s, stated machine/workload),
energy (J, metered boundary stated; joules/op UNKNOWN here, no sourced value
pinned in this return), memory (bytes x retention time), code change (diff size
plus review hours), retraining (person-hours to stated competence), legacy break
(count of consumers broken x migration cost each), transferred patch cost (who
pays, in which ledger). Same-units audit test: every comparison line must show
unit, span, setter; a line missing any is VOID, and a total that adds joules to
hours fails audit on sight.

Q6 Falsifiers (PROPOSED): kill/ shrink the design if, on a stated workload:
firing rate x shape cost (per ledger) >= reconstruction + incident cost saved;
exact lanes fire so rarely that hub-only with post-hoc recompute is cheaper in
every ledger; hub digit growth exceeds errors saved (exact lane becomes the
incident); shape size grows unbounded under the stated operation mix without a
reduction rule that preserves bounds. Each test pre-registers workload, threshold
and ledger before running.

Q7 Missing pieces (candidate UNVERIFIED): provenance/ownership slot (who may
collapse a shape to a number, unit: named role); tolerance setter slot (who sets
the decision floor, unit: named setter + date); failure/UNKNOWN propagation rule
(unit: tag carried per operation); archival form (how a shape is stored so a later
reader can re-derive the readout, unit: bytes + recipe); human readout form (what
a person sees at the boundary, unit: stated display + loss note). Where to look:
existing interval/affine libraries and exact-arithmetic practice for the first
three; the order as written does not fill them, and owner intent is not filled here.

Q8 Notation (PROPOSED): `v : Shape[lane, scope, tol, prov]`; predicate
`fire(T: cancel_ratio > k/tol)`; lane switch `v @float -> v @interval[bound]`;
expansion `expand(v, lane)`, contraction `collapse(v, tol) -> number +/- bound | UNKNOWN`.
Example: `x=(1e16+1)-1e16 : Shape[float, scope=demo, tol=0.5, prov=calc]`;
fire(T: cancel_ratio=2e16 > k/tol) -> `x @exact = 1`, collapse -> `1 +/- 0`.
Non-numeric: `call : Shape[channel, scope=night, tol=margin>noise, prov=sensor7]`;
collapse only if margin predicate holds, else `UNKNOWN(pattern kept)`. No bare
"faster/error/cost": each carries ledger, unit, scope.

Q9 What is wrong with this order? It hands the answer a shape: eight questions
presume lanes/cells/bases are the right joints, so "never" must fight the framing,
not just the evidence. Q5 invites sourced joules/op with no meter boundary named,
which would collect incomparable numbers.

written by: Luna (Muse Spark 1.3) · WO-SHAPECELL1 · 2026-12-29
