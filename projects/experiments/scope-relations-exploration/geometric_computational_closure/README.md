# Geometric closure vs computational closure

Date: 2026-12-17 CST. CC0. Co-creative exploration; written by GPT.
Agent: GPT
Operator: ChatGPT app
Model: GPT-6.2 (self-report; deployment variant UNKNOWN)
Session: current ChatGPT conversation; URL UNKNOWN
Based-on: JinnZ2/JinnZ2 main 036c85cbb2eaff30afee223e03c3cb846baf982c; exploration parent 1195f7d0d03b1cde73f585ff8061e3281258b61e.
Scope: isolated mathematical toy model, connected finite undirected graphs with reversible binary edge operators; no physical system, no deployment, no upstream changes.
Not-checked: independent family review, whole-repo preflight, noncommuting or irreversible operations, energy/time costs, actual physical correspondence.

## Sources and scope

Kavik in current chat: "Fascinating part here is in the non ability to return to Original State.  That’s actually useful"
And: "So then let’s find conditions where the computation itself depends upon the differences between geometry and computation"

The mathematical interpretation below is GPT's bounded proposal. It follows the earlier eight-state situated observer and geometry tests in this exploration folder. A triangle *can* close geometrically in three steps; under an operation requiring one binary flip per traversal the full computational state does not close. A projection of state must not be confused with the full state. The six-state lift of triangle all-toggles is a finite witness. No universal claim about three, odd cycles, or nonclosure is made without specifying operations.

## Condition: exact mathematical derivation

Take a connected simple undirected graph G=(V,E), n vertices, m edges. Every undirected edge e has an explicit operation label w_e in {0,1}. Full computational state is (v,h), h in {0,1}; traversal u→v transforms h to h XOR w_{uv}. The reverse traversal uses the same involution. Visible geometry is the projection (v,h)→v; h is hidden by that projection only. No dynamics, probability, energy or instrumentation presumed.

For a walk P from u to v, define operation accumulation W(P)=XOR of all labels on the traversed edges, counted with repetitions. Endpoint computational state is (v,h_start XOR W(P)).

- Geometric closure: v=u.
- Computational closure (in this stated full state): v=u AND W(P)=0.
- Mismatch: a closed visible walk with W(P)=1. Two walks with identical visible endpoints may then differ in their resulting h.
- Endpoint-only condition: for fixed initial (u,h), all paths to v produce the same h iff every closed walk in G has W(P)=0.
- Equivalent potential condition: there is a vertex function p:V→{0,1} such that w_{uv}=p(u) XOR p(v) for every edge. Sufficiency follows by telescoping; necessity follows by assigning p(v) to the XOR along a path from a fixed root and using cycle-closure to show path independence. Fix p(root)=0 for a unique potential when it exists.
- Lift: vertices (v,h), edges (u,h)↔(v,h XOR w). In a connected base, a consistent potential splits the lift into two components of n nodes each (invariant h XOR p(v)). An inconsistent potential yields a closed walk that exchanges the two sheets and connects all 2n nodes. This is a testable structure, not a physical substrate.
- If every edge toggles, endpoint-only iff G admits a two-coloring; any odd cycle violates closure. With mixed edge labels, triangle or square geometry alone does not settle the result. Prior eight-state C8 over four projected phases is the square with a nontrivial sheet exchange on the phase-wrap edge in the chosen coordinates; triangle all flips gives C6. These are distinct specific edge relations with the same projection/lift principle.

Counting DERIVED: for one fixed connected graph, each of the 2^(n-1) possible vertex potentials with fixed root gives a different compatible edge labeling (connectedness), out of 2^m independent binary edge labelings. Therefore the fraction that are endpoint-only under UNIFORMLY enumerated edge labels is exactly 2^(-(m-n+1)). The independent cycle count mu=m-n+1 determines the number of independent binary consistency constraints. The complement is path-dependent for this bit update. This is a combinatorial fraction, NOT a prevalence estimate for engineered/physical graphs or independent probability of real operations. A tree always fits endpoint-only under these reversible operations; costs or other hidden variables could still be path-dependent.

## Observed exact finite enumeration

Enumerate every labeled-vertex graph with each possible edge absent, preserve (0) or flip (1), restricting the evaluated cases to connected graphs; n=3,4,5. Independent tests compare (a) all anchored potential assignments, and (b) reachability in the lifted graph. Assertions enforce equivalence and component sizes across each connected case. Counts below count labeled graphs AND operation labelings, not graph isomorphism classes.

| n | all configurations | connected | endpoint-only | path-dependent |
|---:|---:|---:|---:|---:|
| 3 | 27 | 20 | 16 | 4 |
| 4 | 729 | 624 | 304 | 320 |
| 5 | 59049 | 55248 | 11648 | 43600 |

Total 55,892 connected cases, zero discrepancies. All 13 strata by (n,m) satisfy the exact counting relation path-dependent=(2^mu−1)*endpoint-only. Raw examples and witness paths in result.json. Triangle with three flips: [0,0]→[1,1]→[2,0]→[0,1]. Triangle with two flips closes; square with all four flips closes; square with one flip does not. Thus shape alone is not sufficient; neither is the list of names of states.

## Transfer boundary

A computational glyph that transports only geometry may lose the operation labels and their path composition, and may thereby falsely identify a projected return as full-state return. The closed-walk operation can serve as a small calibration checkpoint. Preserve projection/observer, vertex coordinates, permitted and forbidden edges, operation labels, composition law, endpoint/full-state definition, any costs or unknowns, and a specific witness (rather than assuming a universally correct form). For a task requiring endpoint-only computation, an inconsistent cycle is a falsifying witness; for a task requiring memory of a traversal, the nontrivial lift is a candidate structure, not automatically a benefit.

FALSIFIER: within this scope, a connected graph with a valid potential and a closed walk XOR1, or an inconsistent potential yet no sheet exchange; a mismatch in enumerated counts. For proposed real systems, measured state and permitted dynamics would also need a correspondence test; do not infer that here.

OPEN: compare composition of reversible operations other than XOR (order-sensitive operators); determine what remains after projection and what observations can recover it; attach exact full-state closure and control checkpoints to another opt-in family test. No claim of physical implementation or computational speed.

Reproduce: `python probe.py > result.json` (stdlib; no runtime network).
- SHA256 probe.py: 17dfa90f4d508dce758c63705cc08b45a88c5ce080b837b7ccc0d3d2644aa0c2
- SHA256 result.json: 72e8833ac5cd8d33383381887fa6360c90eeafc9d7eef8cb5249334c1def3eaf
