# Finite situated view and geometry selector

Status: EXPLORATION / executable finite specimen; not production selection logic, a physics claim, or a replacement for either upstream repository.
Date: 2026-12-16 CST. CC0; co-creative exploration, GPT writing.
Agent: GPT
Operator: ChatGPT app
Model: GPT-6.2 (self-report; deployment variant UNKNOWN)
Session: current ChatGPT conversation; URL UNKNOWN
Based-on: JinnZ2/JinnZ2 main 036c85cbb2eaff30afee223e03c3cb846baf982c; exploration draft parent cc1dc7a0272e55651910773ebba8b2d4bb840589.
Source: Mandala-Computing 107aebf4757780f0c15e330a0f85e59aefa8e662; Polyhedral-Intelligence 3b09b13de449a4b3e525f902f200603391a1d043.
Not-checked: full suites of either upstream, independent family review, physical instrument cost/feedback, continuous models, general geometric selection, whole-repository preflight or other PR overlaps. No change to upstream repositories; no merge or deployment.

## Why this is a separate specimen

Kavik pointed to Polyhedral-Intelligence to bring this exploration back toward computation. Its [REDO_SHAPE_SELECTION.md](https://github.com/JinnZ2/Polyhedral-Intelligence/blob/3b09b13de449a4b3e525f902f200603391a1d043/REDO_SHAPE_SELECTION.md) already records shape selection by applicable scope, shape validation, compounding, overlay of deviations, and admission of forms not in the starting set. It explicitly preserves wiring separately from points. Its four-dimensional shape pointer is a prior design intent, not established by that document.

OBSERVED upstream bridge test: fetched and verified Git object hashes of polyhedral_bridge.py (269f84b4cf3e5e127ca3c374f523d8b72e50a984), ontology/families.json (8390e0dc48d6c9b37a422b8cb50b72eb0514ed5f), ontology/principles.json (39cb2009199a8a22244465d27e8ebf57d8f9930d), equations/json/equation_index.json (6267c07db089518eecc061d2e69c747c73b1bab0), from the pinned Polyhedral-Intelligence head. Ran the actual encode() function on two dictionaries, identical description ("Eight-state geometry: topology, measurement, and symmetry") and tags FAM:MEASUREMENT, FAM:TOPOLOGY, PRIN:SYMMETRY. Both have 8 states and 12 edges; one contains ring+opposite flips and unknown observer/binary fields, the other square-by-bit edges and known observer/binary fields. Complete functional outputs (excluding timestamp) were identical, glyph ↕➝∞➝☆➝⧖, 20 equation hashes. Hence the text bridge cannot serve unmodified as the computational shape transport for these inputs. A dict without recognized text fields returned 20/20 and 12/12 "balanced", no flags; that is a draft output under its selection rule, not a demonstrated balance. Do not erase the text routing use or treat this as a full audit. Its keyword/ontology layer has a different scope.

The finite selector below is ADDITIVE, deliberately outside those upstream repos. No preference weight or narrative fit used for its exact task selection.

## Formal scope and procedure

State set S=Z/8Z. For p in S, the oriented difference is delta=(s−p) mod 8. Three kinds of explicit observation instrument, all scoped to S:
- C_p(s)=[0,1,2,1][delta mod 4], twice normalized coupling energy.
- R_p(s)=delta mod 4, signed relative phase.
- H_p(s)=floor(delta/4), relative binary half of the cyclic lift. H_p is a proposed movable reference instrument, NOT in general the actual fixed SAT read floor(s/4); H_0 agrees with that read.

For a set of views, partition S by the vector of their output values. A task defined as a target function T:S→labels fits iff every observation fiber is T-constant. Report a counterexample pair when it does not. Empty observation set gives all candidates; an inconsistent set gives empty candidates, not a manufactured result. Registered observer id, response convention, domain, and reference stay attached. Full-state reconstruction is one task, not a universal requirement.

Distinguish equivalence of partitions from equivalence of reading labels, actual cost or apparatus. Grouped 24 concrete views into seven discriminatory partition classes, preserving all concrete ids and formulas in results.json. Representatives C0,C1,R0,H0,H1,H2,H3; exhaustive 128 subsets, with inclusion-minimal fit sets per target. No energy/time costs measured; minimum cardinality is not an optimum for an actual device.

Separate movement selection: an operation is defined by a witness path and required invariant, or by both required AND forbidden transition relations. Positive reachability alone does not establish exact geometric equivalence. Four undirected legal-proposal graphs: ring C8, ring+antipodal flips, square phase × binary bit, K8 (root all proposals excluding self). Test all eight starts for each of three stipulated operations.

## OBSERVED / DERIVED

- Known relative reference with phase at p and binary at q: all 512 (p,q,s) triples reconstruct the unique s via candidate intersection. Naive phase+4*binary with both origin positions silently discarded yields 448 incorrect cases (87.5% of these equally enumerated cases, NOT an empirical rate for AIs or devices).
- Two scalar coupling views plus a relative binary view: 2048 odd phase-parity observer-pair cases, zero incorrect/ambiguous reconstructions; 1024 of 2048 even phase-parity cases remain ambiguous. Coupling-only all-eight-view counterexample pair [0,4].
- Candidate frontier example: C0=1 gives {1,3,5,7}; adding H0=1 gives {5,7}; adding C1=0 gives {5}. A partial answer stays a set; no extra weight assigned to a hypothesis.
- Phase task can fit R0 alone, or C0+C1, or H0+H1+H2+H3; whole-state task has 17 inclusion-minimal representative sets including R0+H0, C0+C1+H1, and ALL FOUR relative binary readings. Other sets remain in the result.
- Pure phase-preserving binary flip fits ring+flips, square×bit and K8 at every start; not ring. A four-step +phase loop at fixed binary fits square×bit and K8, not ring or ring+flips. A four-step positive cyclic lift toggling binary fits ring, ring+flips and K8, not square×bit. If the intended relation forbids excess transitions, K8 fails BOTH exact ring and exact square×bit tests in spite of positive witnesses for all operations. The fitting choice is task/constraint scoped.

## Four-dimensional observation code

The four H observers at p=0,1,2,3 collectively reconstruct the ring from binary readouts alone. Computed words for s=0..7 respectively: 0111, 0011, 0001, 0000, 1000, 1100, 1110, 1111. Eight of the sixteen four-bit words are in scope. The absent eight are not fabricated unknown states: they are invalid under these simultaneous deterministic reads of S (could indicate a different domain/read error if measured in some other setting). All eight invalid words and the two ambiguities caused by deletion of each of the four observer coordinates appear in results.json.

The code is an isometric embedding of the undirected ring shortest-path distance min((a−b) mod 8,(b−a) mod 8) into four-bit Hamming distance. All 64 pair comparisons, zero failures. Algebraic reason: consecutive positive ring steps flip one successive observer bit, cyclically; any path of <=4 consecutive steps flips distinct bits, and opposite endpoints differ in all four. Three unconstrained bits can label eight states, but their Hamming diameter <=3, so cannot preserve this ring metric of diameter 4. The fourth coordinate is needed for *this metric*, not for merely naming states. This is an eight-point cycle in a four-dimensional binary ambient space, not the full 4-cube, not a four-dimensional physical claim, not evidence for a universal preferred polyhedron. Hamming metric alone does not recover oriented movement rules or objective energies; retain those separately.

## Reproduction and continuity

[selector.py](selector.py) — exact finite code, Python 3 stdlib only. Run `python selector.py > results.json`. [results.json](results.json) carries the views with concrete observer ids, signatures, fit sets, candidates, graph edges, explicit positive witnesses and missing/forbidden edges, codewords/invalid words, limits and frontier. This is a structured transferable computation specimen; cross-family transfer NOT yet tested. The stdout JSON was generated by the final corrected script (one intermediate shell/code quoting error was fixed before the successful run).

SHA-256:
- selector.py: 3b3b3408ab8579c010caceb9263b237cd8dc082fd646ff9d647e788f95ed962f
- results.json: 59fa51627d94a056795335754bb7c8d93ef80c667d3d0eb02a0431eda6d97f82

FALSIFIER: any counterexample in stated S to a reported sufficient view set, reconstruction count, isometric distance equality or required/forbidden edge check. Test an alternative geometry or observation relation separately with its own scope; no claim of optimality across unlisted views. Cold transfer test: independent reader receives ONLY source state and result specimen (no chat narrative); must reconstruct a new anchored observation example, mark an ambiguous candidate set and a shape excluded by a forbidden edge. A broken reference, filled unknown or undetected invalid word falsifies the claimed transfer for that case.

Open: empirical cost/perturbation, uncertain instruments, physical analogues, extension to continuous domains, implementing scope-aware shape compounding across actual Family/Principle equations, independently reviewed retrofitting only if warranted. Keep the previous upstream record intact.
