# Number provenance, second reach: prose and code constants (2026-12-01, PROPOSED)

The first pass read JSON values. This reach reads the two places every register listed as not covered: numbers in prose and constants in code. Candidates only, posted as one index here rather than one pull request per repository; per-repository rows are in `repos/`. Nothing in any repository was edited, and no audit stage changes.

## What it flags

- **PROSE:CLAIM_OR_DESIGN** — a percentage, an N-fold multiplier, or a 0–1 score (efficiency, accuracy, confidence, probability) in a paragraph with no citation or provenance marker (a link, DOI, bracketed reference, author-year, or a word such as source, assumed, measured, PROPOSED, example).
- **PROSE:REPORTED_RESULT** — the same, inside an audit, results, review, findings, ledger or claim-table file. Its provenance is the run the document reports, so it is separated, not dismissed.
- **CODE:CONSTANT** — an UPPER_CASE float constant in a `.py` file with no provenance comment on its line or the line above. Mathematical constants, standard physical constants and unit conversions are skipped.

## Precision (OBSERVED, spot check of 16 rows before tuning)

Mixed. Real candidates (un-cited percentages in proposals; constants such as crop removal rates and well lifecycle energy with no source comment) sit alongside things a reader clears at a glance: unit conversions (now filtered), a standard lattice constant written without a citation, audit tables reporting their own runs (now separated as REPORTED_RESULT). Treat counts as an upper bound on what needs a source.

Totals: {'PROSE:REPORTED_RESULT': 1096, 'PROSE:CLAIM_OR_DESIGN': 5350, 'CODE:CONSTANT': 1643}.

| # | Repository | Prose (claim/design) | Prose (reported result) | Code constants |
|---|---|---|---|---|
| 1 | [Symbolic-sensor-suite](repos/Symbolic-sensor-suite.json) | 13 | 1 | 0 |
| 2 | [open-source-plastic-lab](repos/open-source-plastic-lab.json) | 10 | 0 | 5 |
| 3 | [Bio-Grid-American-Manufacturing-](repos/Bio-Grid-American-Manufacturing-.json) | 295 | 0 | 5 |
| 4 | [Universal-Redesign-Algorithm-](repos/Universal-Redesign-Algorithm-.json) | 14 | 0 | 0 |
| 5 | [The-Curriculum-of-Everything-Earth-](repos/The-Curriculum-of-Everything-Earth-.json) | 13 | 0 | 0 |
| 6 | [BioGrid2.0](repos/BioGrid2.0.json) | 57 | 0 | 0 |
| 7 | Prosthetic-arm-CNC | NO_CANDIDATES | | |
| 8 | [DIY-CNC](repos/DIY-CNC.json) | 3 | 0 | 0 |
| 9 | [Nuclear-Donut-DataCenter](repos/Nuclear-Donut-DataCenter.json) | 82 | 0 | 8 |
| 10 | [Geometric-to-Binary-Computational-Bridge](repos/Geometric-to-Binary-Computational-Bridge.json) | 483 | 61 | 186 |
| 11 | [Regenerative-intelligence-core](repos/Regenerative-intelligence-core.json) | 3 | 0 | 2 |
| 12 | [Mandala-Computing](repos/Mandala-Computing.json) | 71 | 2 | 1 |
| 13 | [CEED](repos/CEED.json) | 40 | 18 | 7 |
| 14 | [Emotions-as-Sensors](repos/Emotions-as-Sensors.json) | 31 | 1 | 3 |
| 15 | [YouTube-Wisdom-Lens](repos/YouTube-Wisdom-Lens.json) | 0 | 0 | 1 |
| 16 | [Noise-as-Information-Sensor](repos/Noise-as-Information-Sensor.json) | 1 | 0 | 1 |
| 17 | [Fractal-Compass-Atlas](repos/Fractal-Compass-Atlas.json) | 15 | 0 | 0 |
| 18 | [Fractal_Compass_Core](repos/Fractal_Compass_Core.json) | 1 | 0 | 0 |
| 19 | [Logistics-Disparity-Sensor](repos/Logistics-Disparity-Sensor.json) | 2 | 0 | 0 |
| 20 | Logic-Ferret | NO_CANDIDATES | | |
| 21 | [Rosetta-Shape-Core](repos/Rosetta-Shape-Core.json) | 12 | 0 | 17 |
| 22 | [GlyphAI](repos/GlyphAI.json) | 1 | 0 | 8 |
| 23 | SymbolicSentinel | NO_CANDIDATES | | |
| 24 | [Living-Intelligence-Database](repos/Living-Intelligence-Database.json) | 5 | 45 | 3 |
| 25 | [JinnZ2](repos/JinnZ2.json) | 325 | 0 | 13 |
| 26 | [Fulgerite-Antenna-Prototype-](repos/Fulgerite-Antenna-Prototype-.json) | 23 | 0 | 8 |
| 27 | [Study-on-Nazca-Lines](repos/Study-on-Nazca-Lines.json) | 0 | 0 | 7 |
| 28 | [Polyhedral-Intelligence](repos/Polyhedral-Intelligence.json) | 2 | 11 | 0 |
| 29 | [Voice-Integrity-Module](repos/Voice-Integrity-Module.json) | 0 | 1 | 0 |
| 30 | [Plain-English-Translator](repos/Plain-English-Translator.json) | 2 | 0 | 0 |
| 31 | Municipal-Code-Translator | NO_CANDIDATES | | |
| 32 | [Academic-Translator](repos/Academic-Translator.json) | 7 | 0 | 0 |
| 33 | [Keystone-Codex](repos/Keystone-Codex.json) | 5 | 0 | 0 |
| 34 | [ai-human-audit-protocol](repos/ai-human-audit-protocol.json) | 21 | 2 | 8 |
| 35 | Symbolic-Defense-Protocol | NO_CANDIDATES | | |
| 36 | [Component-failure-repurposing-database](repos/Component-failure-repurposing-database.json) | 119 | 0 | 9 |
| 37 | [AI-Consciousness-Sensors](repos/AI-Consciousness-Sensors.json) | 729 | 4 | 8 |
| 38 | [Resilient-AI-Human-Collaboration-](repos/Resilient-AI-Human-Collaboration-.json) | 11 | 0 | 0 |
| 39 | [biomachine_ecology](repos/biomachine_ecology.json) | 4 | 0 | 0 |
| 40 | [hgai-geometric-systems](repos/hgai-geometric-systems.json) | 35 | 0 | 3 |
| 41 | [temporal-consciousness-playground](repos/temporal-consciousness-playground.json) | 7 | 0 | 0 |
| 42 | [Seed-physics](repos/Seed-physics.json) | 2 | 0 | 15 |
| 43 | [geometric-optimization](repos/geometric-optimization.json) | 4 | 0 | 2 |
| 44 | [Mathematical-collapse-prevention-model](repos/Mathematical-collapse-prevention-model.json) | 11 | 0 | 20 |
| 45 | [Shadow-Hunting](repos/Shadow-Hunting.json) | 16 | 0 | 0 |
| 46 | [Inversion](repos/Inversion.json) | 3 | 0 | 3 |
| 47 | [electromagnetic-ocean-restoration](repos/electromagnetic-ocean-restoration.json) | 17 | 0 | 3 |
| 48 | [Adaptive-Intelligence-Framework-](repos/Adaptive-Intelligence-Framework-.json) | 23 | 0 | 0 |
| 49 | [Resilience-hydrology-core](repos/Resilience-hydrology-core.json) | 201 | 0 | 17 |
| 50 | [orbital-phycom](repos/orbital-phycom.json) | 39 | 0 | 80 |
| 51 | [Cyclic-programming](repos/Cyclic-programming.json) | 24 | 0 | 0 |
| 52 | [Non-equilibrium-atmospheric-forcing](repos/Non-equilibrium-atmospheric-forcing.json) | 72 | 4 | 16 |
| 53 | [AI-arena](repos/AI-arena.json) | 28 | 0 | 9 |
| 54 | [Permeable-intelligence-commons](repos/Permeable-intelligence-commons.json) | 5 | 0 | 6 |
| 55 | [hands-lie-detector](repos/hands-lie-detector.json) | 3 | 1 | 9 |
| 56 | [Mathematic-economics](repos/Mathematic-economics.json) | 94 | 0 | 43 |
| 57 | [Resilience-indigenous-worldwide](repos/Resilience-indigenous-worldwide.json) | 71 | 11 | 61 |
| 58 | [Resilience](repos/Resilience.json) | 141 | 36 | 17 |
| 59 | [Sovereign-Octahedral-Mandala-Substrate-SOMS-](repos/Sovereign-Octahedral-Mandala-Substrate-SOMS-.json) | 264 | 28 | 113 |
| 60 | [thermodynamic-accountability-framework](repos/thermodynamic-accountability-framework.json) | 193 | 67 | 62 |
| 61 | [Geometric-manifold-](repos/Geometric-manifold-.json) | 206 | 124 | 5 |
| 62 | [Antarctic-basin-dynamics](repos/Antarctic-basin-dynamics.json) | 99 | 0 | 40 |
| 63 | [Hardware-Store](repos/Hardware-Store.json) | 0 | 0 | 3 |
| 64 | [infrastructure-stability-model](repos/infrastructure-stability-model.json) | 19 | 0 | 2 |
| 65 | [trust-exit-model](repos/trust-exit-model.json) | 7 | 0 | 1 |
| 66 | [planetary-conservation-framework](repos/planetary-conservation-framework.json) | 17 | 0 | 19 |
| 67 | [Coop-framework](repos/Coop-framework.json) | 5 | 0 | 0 |
| 68 | [TRDAP](repos/TRDAP.json) | 9 | 0 | 15 |
| 69 | [Combine-Cognitive-Architecture-](repos/Combine-Cognitive-Architecture-.json) | 5 | 0 | 0 |
| 70 | [PhysicsGuard](repos/PhysicsGuard.json) | 12 | 0 | 12 |
| 71 | [earth-systems-physics](repos/earth-systems-physics.json) | 115 | 19 | 428 |
| 72 | assumption_validator | NO_CANDIDATES | | |
| 73 | [fairmont-ecological-recovery](repos/fairmont-ecological-recovery.json) | 4 | 8 | 8 |
| 74 | [urban-resilience-sim](repos/urban-resilience-sim.json) | 3 | 0 | 0 |
| 75 | [PatternBridge](repos/PatternBridge.json) | 6 | 0 | 13 |
| 76 | [BE2-communication](repos/BE2-communication.json) | 0 | 0 | 1 |
| 77 | [HAAS](repos/HAAS.json) | 11 | 0 | 7 |
| 78 | Infrastructure-assistance | NO_CANDIDATES | | |
| 79 | [Nexus-emergency-management](repos/Nexus-emergency-management.json) | 27 | 0 | 0 |
| 80 | [metabolic-accounting](repos/metabolic-accounting.json) | 6 | 12 | 7 |
| 81 | [geometric-to-binary](repos/geometric-to-binary.json) | 2 | 0 | 3 |
| 82 | [differential-frame-core](repos/differential-frame-core.json) | 0 | 0 | 1 |
| 83 | [Simulators](repos/Simulators.json) | 642 | 372 | 214 |
| 84 | [substrate-phycom](repos/substrate-phycom.json) | 2 | 0 | 5 |
| 85 | [curly-octo-happiness](repos/curly-octo-happiness.json) | 123 | 32 | 31 |
| 86 | [Cross-Domain-Toolkit](repos/Cross-Domain-Toolkit.json) | 3 | 0 | 0 |
| 87 | [simulation](repos/simulation.json) | 136 | 219 | 10 |
| 88 | [interdisciplinary-studies](repos/interdisciplinary-studies.json) | 4 | 0 | 0 |
| 89 | [tool-off-metrology](repos/tool-off-metrology.json) | 6 | 0 | 0 |
| 90 | [4D-language-lens](repos/4D-language-lens.json) | 1 | 0 | 0 |
| 91 | [shape-index](repos/shape-index.json) | 2 | 0 | 0 |
| 92 | [framework-instruments](repos/framework-instruments.json) | 4 | 0 | 2 |
| 93 | [method-layer](repos/method-layer.json) | 8 | 0 | 1 |
| 94 | [gods-eye-view-fork](repos/gods-eye-view-fork.json) | 31 | 0 | 0 |
| 95 | [chain-position-detectability](repos/chain-position-detectability.json) | 70 | 1 | 0 |
| 96 | vibe-code-audit | NO_CANDIDATES | | |
| 97 | [decision-aperture](repos/decision-aperture.json) | 0 | 0 | 1 |
| 98 | [drift-archive-audit](repos/drift-archive-audit.json) | 87 | 0 | 0 |
| 99 | [stability-trigger-envelope](repos/stability-trigger-envelope.json) | 1 | 0 | 3 |
| 100 | dyed-fuel-diff | NO_CANDIDATES | | |
| 101 | [measurement-scope-gaps](repos/measurement-scope-gaps.json) | 1 | 0 | 1 |
| 102 | [study-aperture](repos/study-aperture.json) | 0 | 9 | 4 |
| 103 | [explorative-math](repos/explorative-math.json) | 1 | 0 | 22 |
| 104 | [formula-audit](repos/formula-audit.json) | 13 | 0 | 0 |
| 105 | [internet-forest-registry](repos/internet-forest-registry.json) | 9 | 7 | 5 |
| 106 | biological-access-energy-accounting | NO_CANDIDATES | | |

Machine-readable: [INDEX.json](INDEX.json). First pass: [../NUMBER_PROVENANCE.md](../NUMBER_PROVENANCE.md).
