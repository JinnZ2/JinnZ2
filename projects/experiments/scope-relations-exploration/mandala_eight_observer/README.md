# Eight-state Mandala — geometry, hidden coordinate and situated observer

Status: EXPLORATION / isolated finite model; not a replacement for Mandala code, a physical claim, a BUS rule or an independent review.
Date: 2026-12-16 CST. Written by GPT, in co-creative exploration with Kavik. CC0.
Agent: GPT
Operator: ChatGPT app
Model: GPT-6.2 (self-report; deployment variant UNKNOWN)
Session: current ChatGPT conversation; URL UNKNOWN
Based-on: JinnZ2/JinnZ2 main 036c85cbb2eaff30afee223e03c3cb846baf982c; draft PR #915 parent a1213b977a02d1e970f8abf212a22cb42d52804c; Mandala-Computing main read at 107aebf4757780f0c15e330a0f85e59aefa8e662.
Not-checked: whole-repository preflight, independent family review, Mandala full test suite, apparatus/hardware, actual larger SAT solver behavior or speed, observer perturbation, user's intended meaning beyond the recorded words. No production code changed.

## Source readings (preserve before interpretation)

Kavik, current chat, message text (raw as received; no assumption about dictation or surrounding conditions):
> Yes… and remember that the observer changes the observed… we say that about this… meaning that where we are is à point we do equations and understanding from.

> Do you want to record some of our explorations?  Perhaps another way to view it may be we, as the eighth viewing a 7 and seeing it

Earlier clarification: glyph is the transferable computational form (conditions, scope, relations, constraints, operations, known/unknown frontier), not a typographic symbol or narrative. See [../computation_state/GLYPH_CLARIFICATION.md](../computation_state/GLYPH_CLARIFICATION.md). The eighth-as-observer reading below is GPT's proposed finite mathematical instance of the latest shape pointer, NOT a definition assigned to Kavik or an assertion about the number 7 outside this experiment. Exact relation between this instance and Kavik's meaning remains OPEN.

Source pins:
- [mandala_computer.py](https://github.com/JinnZ2/Mandala-Computing/blob/107aebf4757780f0c15e330a0f85e59aefa8e662/mandala_computer.py#L386-L448), Git blob b90f7a9ac710c493bd367f662384913a709409f0: coupling, SAT, factorization and color objectives; root relax_step lines 472–494 samples any state.
- [stack_bridge.py](https://github.com/JinnZ2/Mandala-Computing/blob/107aebf4757780f0c15e330a0f85e59aefa8e662/mandala_stack/stack_bridge.py#L81-L169), Git blob 5dace4927c960916f4f7b416b59dc46c99dd3d65: root coupling, nearest-neighbor ring with default width 1, and separate embedding. learn_root_geometry lines 449–483 uses coupling alone.
- [constraint_agent.py](https://github.com/JinnZ2/Mandala-Computing/blob/107aebf4757780f0c15e330a0f85e59aefa8e662/constraint_agent.py#L432-L631), Git blob 98c337b479c57cb9a01e6aeefca7b3680c71d741; [octahedral_arithmetic.py](https://github.com/JinnZ2/Mandala-Computing/blob/107aebf4757780f0c15e330a0f85e59aefa8e662/octahedral_arithmetic.py), Git blob 386fb1bae66d9af7de821635ac95c0274f984994. Earlier read-back and separate-process probe verified these source blob identities; SHA-256 respectively b1a865012f793aa34c35f3694076d3acf61f37b50d171a51bb4201d46169b5a6 and 1c6bf6084472ca090599eafda1b863b1d900d864ed0c16d0d31a77ae45ead714.

## 1. Relation-specific visibility

DERIVED (exact, J>0, eight abstract states S={0,...,7}; no physical interpretation):
- Pair coupling E(a,b)=J sin²(π(a−b)/4). Set C=2E/J; then C(a,b)=(0,1,2,1)[(a−b) mod 4]. This is a squared-chord energy on a square, not an ordinary distance metric on eight states.
- Write s=r+4h, r=s mod 4 and h=floor(s/4). C sees r only; the root SAT clause energy sees h only; two- and four-color encodings see functions of r only; base-8 positional arithmetic uses the full digit s. With five or other non-dividing color counts, both coordinates can affect the projected color; projection may still be lossy.
- In the exact coupling law, a flip s→s xor 4 is invisible at either end of every pair. On a fixed cell graph, pure coupling has at least 2^n indistinguishable assignments per phase configuration for n cells. Numerical sin implementation may have roundoff; equality claimed for exact law.
- With fixed graph and state-independent base-energy term as at the read source, the total SAT energy separates into coupling over r and unsatisfied-clause penalty over h. Global minimizers factor as the Cartesian product of separate minimizer sets. This is NOT a claim about solver runtime or arbitrary constraints.
- With default ring moves +1 or −1 (mod 8), the projection to r is a connected two-sheeted cover of the phase square. Four +1 steps return to r but change h; eight return to s. This is a transition property, not a physical geometry.

OBSERVED (independent stdlib exact arithmetic, not production engine execution): 256 flip comparisons, zero failures; 256 distinct subsets of the four unit and four non-tautological signed two-variable clauses, 64 assignments per subset (16,384 states evaluated). 95 satisfiable formula subsets, zero failures of exact minimum and complete minimizer-set factorization. Empty formula and contradictory formulas included. See probe.py and run.txt.

## 2. Same states and energy labels, different transitions

Three distinct source/experimental scopes:
- Root relax_step permits a direct proposal to any state, including itself; nontrivial proposal graph is K8.
- RootOctahedralGeometry width 1 restricts proposals to the eight-cycle C8.
- PROPOSED alternatives constructed ONLY in the finite probe: (i) C8 plus the four antipodal flip edges; (ii) phase-square × binary bit, a cube graph with edges preserving h for cyclic ±1 phase changes or toggling h at fixed phase.

Both alternatives have 8 states, 12 undirected edges, degree 3, and the same edge-energy multiset (four zero, eight J/2). But their cycle counts differ: C8+flips has four simple four-cycles and eight simple five-cycles; cube has six four-cycles and zero five-cycles. The former is non-bipartite, the latter bipartite. Thus the energy histogram alone does not determine transition topology.

Minimum energy-path barrier with d fixed, phase-aligned neighbors (all pair strengths J), while toggling one cell's h at identical final r: C8 barrier = dJ, all-proposals direct flip barrier = 0. d=1,2,3,4,5,8 tested. With a toy unit SAT clause requiring h=1, the ring may still produce a barrier even when the final state lowers SAT energy; for d=1 and starts 1 or 2 the barrier is J/2 (unit penalty 2, J=1). These are minimax path barriers with frozen neighbors, not measured times, physical energies, or a prevalence claim about actual runs.

## 3. The eighth situated observer

PROPOSED interpretation to test: take p as one selected state in S, not a ninth external state. The other states are S\{p}. A reading is a relation O(p,I,s) to a target s with I identifying the instrument. Different I can be applied to the same state set; observation-dependent reconstruction is distinct from physical perturbation, which would require an explicit interaction law.

DERIVED / OBSERVED finite exact probe:
- Through pair coupling alone, each of the eight choices of p sees among the other seven one zero-coupled state (p+4 mod 8), four half-strength states and two full-strength states. The seven are not seven distinguishable values. Including self gives two states with zero coupling.
- Write delta=(s−p) mod 8. The signed relative phase delta mod 4 has four possible values; the scalar coupling collapses these to three. The missing coordinate of delta is floor(delta/4). Keeping delta and p together restores s; discarding p removes the absolute reference. The relative hidden bit is not always the root SAT bit h(s) or h(s) xor h(p): re-rooting can cross the phase boundary.
- Two coupling readings from observer positions p and q recover four phase classes when p−q is odd; otherwise three. All 64 ordered position pairs tested, including equality. No collection of these coupling-only observers can distinguish opposite states: full eight-position signatures have fibers {0,4},{1,5},{2,6},{3,7}. One more observer does not restore information absent from every instance of the same relation.
- Exact transport/composition: if a=(q−p) mod 8, b=(s−q) mod 8, then delta=(a+b) mod 8. Write each as phase and relative hidden bit. The new phase is (r_a+r_b) mod 4; the new hidden bit is h_a XOR h_b XOR [r_a+r_b≥4]. The carry is load-bearing: the phase and bit are independent state labels but their cyclic movement/composition is not the direct product law. All 512 (p,q,s) triples tested; zero failures. This enables a reproducible change of reference without silently changing the observed state.

This models a situated read and its projection. It does NOT make the observer a physical cause, identify an eighth state with a person, or prove a privileged observer, prime-7 correspondence or cultural interpretation. No physical interaction is measured.

## 4. Computational continuity: earlier isolated transfer break

OBSERVED in a separate earlier probe against the same Mandala head: TETRA agent, depth 1, budget (compute=1000, bandwidth=50, memory=25, depth limit=3), explored, set node 1 energy to 3.25, saved, loaded in a separate Python process. Before → after: nodes 5→5; depth 1→1; relationship count 3→3; node positions, parents, children, relation glyphs and properties exact; discoveries 3→0; remaining compute 996→0; bandwidth 50→0; memory 25→0; depth limit 3→5; energy 3.25→0. Source stores discovery/budget values but restore does not reinstantiate these live fields; energy and depth limit not serialized in that map. Distinguish archival retention from resumed executable condition. The earlier source probe is reported from the conversation record, not rerun in this packet. Its source hashes above were recomputed in that run. Not a full agent audit.

## 5. Transfer specimen and next independent probe

[state.json](state.json) is a structured checkpoint of this model, with scope and relation definitions and open fields, not a tested general glyph serialization scheme.

OPEN: (a) compare geometry suited to an objective versus geometry imposing an artificial barrier with same initial states, proposal budget and objective, logging all paths, misses and controls; (b) rotate the observer, explicitly transport reference and measure which constraints remain invariant; (c) cold transfer this state with no prior narrative, ask receiver to derive a new check without rerunning prior enumeration; record inability or ambiguities rather than filling them; (d) distinguish physical observer interaction from purely mathematical re-rooting before any physical mapping.

FALSIFIERS: any counterexample under the defined integerized law to flip equivalence, stated observer fibers, relative composition or exact SAT minimum/argmin factorization; incorrect cycle counts/edge multiset or a lower-barrier legal ring route for the frozen-neighbor test. Independently break the assumptions (add cross terms or change transition graph / scope); a different condition is a new test, not a counterexample to a result within these conditions. For transfer, loss of observer reference, constraints or frontier without explicit UNKNOWN is a failure.

Reproduce: `python probe.py` (Python 3, standard library only, no runtime network).
- sha256 probe.py: beabc904e54bde7a6ef16b77eca0bb428def9c5b2002bfa38a4e2939be83f316
- sha256 run.txt: 44068ecebfe776c6bdec62d0d7be8da9fa3f08609ea8e752c97ce26700c35fda
