# WO-ROSETTAGRAPH1: the graph's own lines, for step 2

**Stop here if step 1 of [the order](../../orders/WO-ROSETTAGRAPH1.md) is not written down yet.** These are the answers under review.

Printed from `core/rosetta.graph.json` in Rosetta-Shape-Core at `997ad9f0f1d7545110b89d80ef070499da602eb9` with its own reader. Claude (Anthropic family, self-report), 2026-12-29, CC0.

```text
->  one way          <->  neither end comes first          [link L...]  the link acts on another link
SAFE      the source says that what the link points at holds under this condition. Never that a structure is safe
BREAKS    the source says that it stops holding under this condition
UNKNOWN   nobody here has shown it
kinds     ties_to: the two share something · complicates: 'from' changes how 'to' holds, or stops it · creates: 'from', all of it
          together, makes 'to' · depends_on: 'from' cannot be read without 'to' · drives · gives_way_to
```

## Part A

```text
L0003  FAMILY.F01 (Resonance) <-> ties_to <-> PRINCIPLE.P06 (Resonance)
       when: a drive meets a natural frequency: P06 states it as a principle, F01 as equations
       SAFE, STATED, ontology/families/f01-resonance.json:37, ontology/principles/p06-resonance.json:34
L0013  FAMILY.F13 (Reaction) -> creates -> FAMILY.F04 (Life)
       when: the reaction network is autocatalytic; where the boundary to life lies is not stated
       UNKNOWN, STATED, ontology/families/f04-life.json:35, ontology/families/f13-reaction.json:35
L0023  PRINCIPLE.P05 (Emergence) -> creates -> FAMILY.F06 (Cognition)
       when: many simple units are networked: swarms, ant colonies, neural populations
       UNKNOWN, STATED, ontology/families/f06-cognition.json:38
L0033  FAMILY.F09 (Geometry) <-> ties_to <-> FAMILY.F20 (Topology)
       when: only what survives deformation is kept, not distance
       SAFE, STATED, ontology/families/f09-geometry.json:36
L0043  FAMILY.F11 (Engineering) -> creates -> PRINCIPLE.P11 (Transformation)
       when: the load goes past the yield point: the change does not reverse
       SAFE, STATED, ontology/families/f11-engineering.json:37
       note: The line calls yielding a phase transition. No source is given for that part.
L0053  FAMILY.F14 (Measurement) -> creates -> FAMILY.F16 (Consciousness)
       when: a system measures itself
       UNKNOWN, STATED, ontology/families/f14-measurement.json:38
L0063  FAMILY.F17 (Turbulence) -> creates -> PRINCIPLE.P05 (Emergence)
       when: simple rules run in turbulence and make new scales
       SAFE, STATED, ontology/families/f17-turbulence.json:37
L0073  FAMILY.F20 (Topology) -> complicates -> FAMILY.F09 (Geometry)
       when: a surface's total curvature is fixed at 2 pi times its Euler characteristic
       SAFE, STATED, ontology/families/f20-topology.json:35
       note: True in this form for a closed surface. The line doesn't say so.
L0083  PRINCIPLE.P03 (Relativity) -> creates -> FAMILY.F18 (Relativity)
       when: gravity and acceleration cannot be told apart locally
       SAFE, STATED, ontology/principles/p03-relativity.json:35
L0093  PRINCIPLE.P06 (Resonance) -> creates -> FAMILY.F16 (Consciousness)
       when: brain regions bind by resonating near 40 Hz; the text calls it a hypothesis
       UNKNOWN, STATED, ontology/principles/p06-resonance.json:37
L0103  FAMILY.F18 (Relativity) -> complicates -> PRINCIPLE.P09 (Proportion)
       when: a constant changes across space or time (tested with quasar light)
       UNKNOWN, STATED, ontology/principles/p09-proportion.json:35
L0113  PRINCIPLE.P01 (Symmetry) -> creates -> PRINCIPLE.P12 (Unity)
       when: a larger symmetry group is found that holds the smaller ones
       SAFE, STATED, ontology/principles/p12-unity.json:34
```

## Part B

Each name that begins with NOW says what that repository's files say now. What it says is under it.

```text
L0734  NOW.SHADOW_HUNTING.PHOTOSYNTHESIS (the 82 percent is an upper guess) -> complicates -> [link L0726: REPO.SHADOW_HUNTING ties_to ROSETTA], SYM011 (dipole energy transfer rate (FRET))
       when: Rosetta still says: the coupling gives 82 to 100 percent real efficiency
       BREAKS, STATED, JinnZ2/Rosetta-Shape-Core@8306c18:bridges/shadow-hunting-bridge.json:107, JinnZ2/Shadow-Hunting@d9f0510:README.md:106
       marked: explanation gap G18
       it says: Whether transfer over longer distances works in a living canopy is open. The 82 percent figure is a speculative upper bound.
L0744  NOW.LIVING_INTELLIGENCE_DATABASE.LOOPS (the cost sits in the loops) -> complicates -> [link L0716: REPO.LIVING_INTELLIGENCE_DATABASE ties_to ROSETTA]
       when: Rosetta still says: a list of 67 things, each with one name space
       BREAKS, STATED, JinnZ2/Rosetta-Shape-Core@8306c18:bridges/living-intelligence-bridge.json:5, JinnZ2/Living-Intelligence-Database@53c65be:README.md:125, JinnZ2/Living-Intelligence-Database@53c65be:docs/coordination_layer.md:63, JinnZ2/Living-Intelligence-Database@53c65be:docs/loop_topology_findings.md:38
       note: 183 are there now. The loop finding is marked there as a toy model that was reported, not measured.
       marked: explanation gap G18
       it says: Living things are held as how they relate. Coordination runs in loops through more than one body and the surroundings, and an observation can cut the loop.
L0754  NOW.GEOMETRIC_TO_BINARY_COMPUTATIONAL_BRIDGE.READINGS_AT_ONCE (one geometry read several ways at once) -> complicates -> [link L0714: REPO.GEOMETRIC_TO_BINARY_COMPUTATIONAL_BRIDGE ties_to ROSETTA], PROTO.PHYSICS_ENCODER (Domain Physics Encoder Pipeline)
       when: Rosetta still says: every signal goes down one path and comes out as three bits
       BREAKS, STATED, JinnZ2/Rosetta-Shape-Core@8306c18:bridges/physics-encoder-bridge.json:11, JinnZ2/Geometric-to-Binary-Computational-Bridge@230d2ca:bridges/state_graph.py:6, JinnZ2/Geometric-to-Binary-Computational-Bridge@230d2ca:bridges/state_graph.py:7, JinnZ2/Geometric-to-Binary-Computational-Bridge@230d2ca:bridges/ternary_field.py:9
       note: The bit path is still there and still the one every encoder has.
       marked: explanation gap G18
       it says: One input goes to every reader that asks for it: bits, three-way signs, chance, a field on a grid. No reading interferes with another, and they are gathered at the end.
L0764  NOW.SOVEREIGN_OCTAHEDRAL_MANDALA_SUBSTRATE_SOMS.TWO_PATHWAYS (discrete and continuous held at once) -> complicates -> [link L0717: REPO.SOVEREIGN_OCTAHEDRAL_MANDALA_SUBSTRATE_SOMS ties_to ROSETTA], SYM010 (coupling energy between two cells), SYM011 (dipole energy transfer rate (FRET))
       when: Rosetta still says: eight fixed orientations
       BREAKS, STATED, JinnZ2/Rosetta-Shape-Core@8306c18:bridges/soms-bridge.json:26, JinnZ2/Sovereign-Octahedral-Mandala-Substrate-SOMS-@0195d92:src/octahedral_physics.py:5, JinnZ2/Sovereign-Octahedral-Mandala-Substrate-SOMS-@0195d92:src/octahedral_physics.py:9
       marked: explanation gap G18
       it says: Each cell is held as an angle and as a set of states together, the way a protein holds its sequence and its fold. The problem decides which one leads.
L0774  NOW.AI_CONSCIOUSNESS_SENSORS.COUPLING (the coupling between nodes can fail while every node is fine) -> complicates -> [link L0705: REPO.AI_CONSCIOUSNESS_SENSORS ties_to ROSETTA]
       when: Rosetta still says: one sensor fires and everything stops until it clears
       BREAKS, STATED, JinnZ2/Rosetta-Shape-Core@8306c18:bridges/acs-consciousness-bridge.json:41, JinnZ2/AI-Consciousness-Sensors@631f7b0:substrate_aware_audit_v2.py:14, JinnZ2/AI-Consciousness-Sensors@631f7b0:substrate_aware_audit_v2.py:23
       marked: explanation gap G18
       it says: The audit reads single nodes, and also the links between them. A missed failure weighs more than a false alarm, so it fires early.
L0784  NOW.REGENERATIVE_INTELLIGENCE_CORE.RETURN (every end feeds a beginning) -> complicates -> [link L0707: REPO.REGENERATIVE_INTELLIGENCE_CORE ties_to ROSETTA]
       when: Rosetta still says: a list of seed kinds, one per solid, one of them repaired as binary states
       BREAKS, STATED, JinnZ2/Rosetta-Shape-Core@8306c18:atlas/remote/regen/seed_library.json:33, JinnZ2/Regenerative-Intelligence-Core@3044339:README.md:36, JinnZ2/Regenerative-Intelligence-Core@3044339:README.md:38
       note: Rosetta's file is marked planned. No file of that name is in the repo.
       marked: explanation gap G18
       it says: An agent takes in, acts, dissolves and leaves something that seeds the next. The repo calls this post-binary.
```

## Part C: every link that cites `ontology/families/f12-networks.json`

```text
L0008  FAMILY.F02 (Flow) <-> ties_to <-> FAMILY.F12 (Networks)
       when: the flow is routed over separate links (max-flow and min-cut)
       SAFE, STATED, ontology/families/f02-flow.json:38, ontology/families/f12-networks.json:37
L0012  FAMILY.F12 (Networks) -> complicates -> FAMILY.F03 (Information)
       when: information travels over a network: the wiring sets capacity, bottlenecks and reach
       SAFE, STATED, ontology/families/f03-information.json:38, ontology/families/f12-networks.json:35
L0045  FAMILY.F12 (Networks) -> creates -> PRINCIPLE.P05 (Emergence)
       when: enough links are present to pass the percolation threshold
       SAFE, STATED, ontology/families/f12-networks.json:36
L0046  FAMILY.F12 (Networks) <-> ties_to <-> FAMILY.F16 (Consciousness)
       when: a brain's wiring is read as a graph; the text reports correlation with function
       UNKNOWN, STATED, ontology/families/f12-networks.json:38
L0131  FAMILY.F12 (Networks) <-> ties_to <-> FAMILY.F15 (Navigation)
       when: VOID
       UNKNOWN, STATED, ontology/families/f12-networks.json:25, ontology/families/f15-navigation.json:25
       marked: explanation gap G01
L0132  FAMILY.F12 (Networks) <-> ties_to <-> PRINCIPLE.P07 (Continuity)
       when: VOID
       UNKNOWN, STATED, ontology/families/f12-networks.json:25
       marked: explanation gap G01
L0173  FAMILY.F12 (Networks) <-> ties_to <-> FIVE_FIELD.DREAM (dream)
       when: VOID
       UNKNOWN, STATED, ontology/families/f12-networks.json:5
       marked: explanation gap G02
```
