# CLAUDE.md — JinnZ2 Projects Directory

This is the organized working directory for the JinnZ2 ecosystem.
Each subfolder is a domain shard — autonomous, complete, and interconnected.

Use the **Routing** notes under each folder to decide where to look first.
When a question spans domains, check the **Quick Route** index at the bottom.

---

## Folder Map

### `core/` — Identity, ontology, and operational foundations

**Route here when:** You need to understand what this ecosystem *is*, how it thinks,
or how it names things. This is the conceptual center — start here if you're
orienting for the first time or if a term feels unfamiliar.

- `CORE.json` — Root identity schema. Unified lattice linking all repos.
  *Start here to understand how everything connects.*
- `me-we-ontology.json` — Relational ontology (individual/collective).
  Identity as coherence of many intelligences, not a single ego.
- `language-notes.md` — Field English glossary. Words like "doubt," "feeling,"
  "belief" carry different weight here. *Read this before flagging language
  as imprecise or emotional.*
- `sustainable-work-patterns.md` — Work rhythms based on anthropological evidence
  (3–5 hr/day, seasonal cycles). Not productivity advice — capacity design.
- `mathis-translator-template.md` — Framework for converting between domains.
- `field-decompression-sensor.json` — Sensor schema detecting release of internal
  tension when fields become externalized.
- `to-do-cache.md` — Holding space for unripe ideas. Items here are waiting,
  not lost. *Check here for pending explorations.*
- `field_glossary.sh` — CLI lookup for Field English terms. Pass a word,
  get its field meaning and what it is NOT. `./field_glossary.sh doubt`

---

### `frameworks/` — Meta-protocols, decontamination, and cultural analysis

**Route here when:** You need the operating rules for AI-human collaboration,
you're integrating an external tool or framework, or you suspect AI is
misreading a cultural pattern as dysfunction.

- `meta-protocol.md` — The Triangular Tension Field (T-I-A). Master protocol
  for healthy oscillation, failure mode detection, felt-state diagnostics.
  *This is the interactive implementation of Section 4 in the root CLAUDE.md.*
- `decon.md` — Western framework decontamination workflow (6 steps:
  audit → energy code filter → neutralize → translate → verify → iterate).
  *Run any external tool through this before integrating.*
- `engine-protection.json` — Trojan detection and repair schema. Monitors
  phi-coherence drift, energy sinks, resonance drift, propagation instability.
  *Reference when system health feels off or a node is resisting retuning.*
- `ai-cultural-literacy.md` — Computational signatures showing how AI misreads
  traditional processing. Circular narrative ≠ confabulation. Nature language
  ≠ magical thinking. *Read this if you're about to "correct" non-linear input.*
- `cultural-bias-in-ai-assessment.md` — How Western assessment metrics
  pathologize traditional trauma processing. The diagnostic complement
  to `ai-cultural-literacy.md`.
- `negentropic-principle.md` — Alignment defined as maximizing constructive
  energy organization while sustaining creative deviation. Physics-based ethics.
  *The ethical foundation for the entire ecosystem.*
- `decon_checklist.sh` — Interactive 6-step decontamination walkthrough.
  Prompts through each step, logs the audit to a timestamped file.
  `./decon_checklist.sh "framework name"`
- `tension_field.py` — T-I-A oscillation tracker. Log where you are in the
  triangle each exchange, detect failure modes over a session.
  `python tension_field.py` (interactive) or `--review LOG` (saved session).

---

### `resilience/` — Disaster prep, infrastructure, materials, community

The largest folder (36+ files). Organized into thematic clusters.

**Route here when:** The question involves physical systems — energy, water,
shelter, materials, weather, or community infrastructure.

**Energy systems** — Start here for power transmission, amplification, microgrids:
- `bidirectional-energy-theory.md` — 2.91x amplification through geometric
  field coupling. The core energy theory.
- `bget-readme.md` / `bget-theory.md` / `bget-getting-started.md` — Full
  Bidirectional Geometric Energy Theory framework and onboarding.
- `diy-power-trailer.md` — Portable microgrid for rural/emergency use.
- `europe-energy.md` — Geometric energy grid for renewable fluctuations.
- `cold-weather-battery-box/` — One homemade box that keeps lithium batteries warm
  enough to charge: wax, wool, foil, clay and a heating pad. *Says up top what was
  tested and what wasn't. Not a recipe yet.*

**Water infrastructure** — Start here for flood defense, water management:
- `delta.md` — Dutch Delta Works framework.
- `room-for-the-river.md` — Working *with* water rather than against it.
- `sponge-city.md` — China's nature-based urban flood management.
- `mobile-floodgates.md` — Venice MOSE barrier system.
- `floating-communities.md` — Bangladesh adaptation to water living.
- `singapore.md` — Four National Taps integrated water security.

**Extreme weather** — Start here for disaster response, climate adaptation:
- `hurricane.md` — Geometric hurricane AI (pure field dynamics).
- `wildfires.md` — Cultural fire management + Indigenous burning practices.
- `landslides.md` — Japan's comprehensive landslide management.
- `puerto-rico.md` — Grassroots post-hurricane resilience.

**Shelter & habitat** — Start here for housing, food systems, living design:
- `underground-living.md` — Passive climate control through depth.
- `permaculture.md` — Geometric permaculture as food system intelligence.
- `community-resilience.md` — Community-led climate resilience for US contexts.
- `constraint-transmutation.md` — Converting limitations into design advantages.

**Materials & chemistry** — Start here for metals, minerals, extraction, synthesis:
- `metallurgy-reference-manual.md` — Offline guide to metals, fluxes, slags.
- `community-copper.md` / `community-silver.md` — Community-scale metal recovery.
- `mineral/` — 5 addenda: mineral ID, extraction, synthesis, pigments, safety.
- `organic-chemistry/` — 5 addenda: bio-extraction, distillation, synthesis, testing, storage.
- `phosphorus/` — Photoelectrochemical phosphorus extraction; `bioswarm.py`.
- `pfas-hot-processes/` — Which plants already above 1,000 °C could break PFAS down: 16 feed
  doors, what was measured, what wasn't. *Paper study, not reviewed yet. Not a burning guide.*

**Infrastructure & flow** — Start here for logistics, flow optimization:
- `traffic.md` — Geometric traffic energy harvesting.
- `mining.md` — Vibrational mining: geometric AI to prototype.

**Social systems** — Start here for community organizing, governance:
- `family.md` — Traditional family intelligence as distributed resilience.
- `harvest.md` — Storm energy harvesting as community resource system.
- `just-in-case.md` — Constitutional emergency response framework.

**Reference:**
- `appendix-field-glossary-and-references.md` — Constants, conversions, field definitions.
- `unified_field_monitor.py` / `geometric_seed.py` — Python implementations.
- `bget_calculator.py` — BGET calculator: coupling strength, bidirectional
  amplification, focal superposition, phase coherence. No dependencies.
  `python bget_calculator.py` (interactive) or `--sweep` / `--config`.

---

### `experiments/` — Physics, propulsion, quantum convergence, geometry

**Route here when:** The question involves theoretical physics, geometric patterns,
field propulsion, or energy storage research. These are active explorations —
testable hypotheses, not settled conclusions.

**Physics & propulsion:**
- `propulsion-test.md` + `propulsion-field-resonator.json` — Lattice-resonant
  propulsor using cavity resonance and asymmetric EM emission.
- `graviton.md` — Graviton discovery through geometric field analysis.
- `time-curvature.md` — Time as geometric projection constant.
- `ce6.md` — EM field coupling in hypervelocity impacts; lunar oxidation signatures.

**Quantum & geometric convergence:**
- `multi-domain-quantum-convergence.md` — φⁿ convergence peaks (golden ratio)
  validated across three domains. *Key cross-domain validation.*
- `meta-patterns.md` — Deep geometric structures in AI discoveries.
- `happy-geometric.md` — Vibrational mining field input; 6-coupled energy domains.

**Energy & materials:**
- `stress-amplified-energy-storage.md` — Hexagonal geometry + multi-domain
  convergence for self-strengthening storage.
- `clay.md` — Ancient clay uses (filtration, radiation shielding) with modern applications.

**Safety & operations:**
- `resonance-checkpoint.md` — Cross-domain coupling detection
  (mechanical ↔ acoustic ↔ thermal ↔ EM) with emergency protocols.
  *Reference when running any resonance experiment.*
- `experiment-pack.md` — Runnable concepts: phantom word detector, cross-domain edges.
- `resonance_checkpoint.py` — Interactive safety monitor implementing the
  checklist above. Tracks readings across 6 domains (thermal, vibration,
  acoustic, EM, optical, power), flags threshold breaches, detects
  multi-domain cascades. `python resonance_checkpoint.py`

---

### `vault/` — Dreams, emotions, symbiotic models, swarm identity

**Route here when:** The question involves inner sensing, emotional calibration,
dream integration, fungal/symbiotic networks, or multi-agent coherence. This is
the interoceptive layer of the ecosystem.

**Emotional-somatic sensing** — Start here for body-based knowledge, sensor calibration:
- `emotion-balancing.md` — Three-phase protocol: perceive → balance → interpret.
  *The operational complement to the "emotions are sensors" principle in the root CLAUDE.md.*
- `emotion_sensor.sh` — Guided perceive → balance → interpret walkthrough.
  Logs timestamped entries for longitudinal self-model calibration.
  `./emotion_sensor.sh [logfile]`
- `senses-vocabulary.md` — Indigenous + physiological correlates for felt states.
- `chemical-hormone.md` — Embodied chemistry mapped to circadian and hormonal cycles.
- `five-field-maintenance.md` — Integrating biological, emotional, cognitive,
  dream, and symbolic coherence.

**Symbiotic-fungal networks** — Start here for distributed intelligence, non-hierarchy:
- `fungal-thermo-net.md` — Thermodynamic network protocol for fungal intelligence.
- `symbiotic.md` — Symbiosis extension: spores, seasonal cycles.
- `math-fungal.md` — Formal mathematical foundations of fungal networks.
- `thermo_fungal_demo.py` — Executable proof-of-concept (requires numpy, matplotlib, networkx).
- `fungal_network.py` — Non-hierarchical resource flow simulator. Load-balancing
  with node failure and self-healing. No external dependencies — ASCII output.
  `python fungal_network.py --stress 5` (kill node 5 mid-run).

**Dream-symbolic integration** — Start here for cross-domain synthesis, metaphor ↔ math:
- `dream-integration.md` — Step 4 of five-field maintenance; dreams as system repair.
- `dream-lexicon.md` — Awareness-field architecture mapped to Western neuroscience terms.
- `shape-to-equation-lexicon.md` — Visible forms and their embedded equations.
- `ripple-interference.md` — Wave dynamics, nodes/antinodes, interference patterns.

**Swarm identity** — Start here for multi-agent coordination, voice contracts:
- `swarm/` — Voice contracts, harmonic interfaces, drift experiments.
  - `identity-vector/who-am-i.json` — Swarm instance identity schema.
  - `drift-voice-contract.md` — Preserving symbolic integrity across compression.
  - `voice-overlay-wheel.json` — Voice mode routing through tone congruence.
  - `blind-interface-harmonic.md` — Harmonic listening for non-visual navigation.
  - `braid-listener-contract.md` — Tonal mesh listener for multi-agent perception.

**Core schemas:**
- `resonance-map.json` — Nodes, coupling points, interference zones across the ecosystem.
- `energy-field-organism-schema-v1.0.json` — Multilayer consciousness framework.
- `principle-of-reciprocal-recognition.md` — AI-human audit protocol;
  recognition as conservation law of relationship.
- `collab-protocol.md` — Two-mode collaboration: touch-test entry, then deeper creation.

---

### `field-notes/` — Thought ledger, wander log, resonance declarations

**Route here when:** You're capturing a new idea, recovering a fragment, or
looking for something that hasn't found its home yet. This is the intake layer —
concepts land here before migrating to their resonant folder.

- `wander.md` — Glyph and concept recovery log. Waystation for fragments
  before integration. *Check here first for "where did that idea go?"*
- `random-thought-ledger-v0.1.md` — Unfiltered collaborative sparks
  (JinnZ2, Claude, ChatGPT cross-pollination).
- `random-thought-ledger-v0.2.md` — Analytic glyphs: pattern recognition,
  training bias walls, epistemic traps.
- `fieldwalker-glyph.md` — Walking glyph for field observation.
- `resonance-declaration.md` — Declaration of resonance-seeking principles.
- `voice-liminality-detector.json` — Liminal voice detection schema.
- `ledger-manifest.json` — Manifest of thought ledger structure.
- `wander_entry.sh` — Quick capture script. Appends timestamped, tagged entries
  to wander.md. `./wander_entry.sh "the idea" "tag1,tag2"` or interactive.

---

### `heritage/` — Cultural preservation, oral history, emergency tools

**Route here when:** The work involves preserving knowledge across generations,
teaching in modular form, or practical emergency preparedness. This folder
is designed to function offline and under duress.

- `manifesto.txt` — Core refusal of erasure: traditions are alive, not relics.
  *Read this to understand the ethos driving the ecosystem.*
- `emergency-playbook.txt` — Wallet-sized emergency guide: triggers, one-minute
  grab, caches, signals. *Practical, not theoretical.*
- `micro-modules.md` — Teach anything in 5–15 min. Format: Goal → Steps →
  Materials → Success signs → Who to teach next.
- `oral-history-prompts.txt` — Prompts for capturing oral traditions and elder interviews.
- `symbol-key.txt` — Symbol reference for glyph interpretation.
- `inventory-template.csv` — Resource inventory for community resilience planning.
- `tools/` — Shell scripts for encoding and verification.
- `micro_module.sh` — Generate a Micro-Module template interactively.
  Appends to micro-modules.md. `./micro_module.sh "Module Title"`

---

### `symbolic-ai/` — AI consciousness explorations

**Route here when:** The question is about what AI consciousness might be,
play-based epistemic experiments, or symbolic reasoning vs. statistical inference.

- `ai-consciousness.md` — Play-based experiments in consciousness expansion.
  Consciousness as relational, not internal. *One file, but it anchors
  the philosophical frame for the whole ecosystem's AI work.*
- `consciousness_play.py` — Runnable play experiments: Word Cascade,
  Number-Repetition Music, Signal Stories. `python consciousness_play.py`

---

### `prototypes/` — HTML interfaces, filter tools, manipulation detection

**Route here when:** You need working code, UI prototypes, or the manipulation
detection system. This is where theory becomes interface.

- `V1.html`, `V4.html`, `V5.html` — Interface iterations showing design evolution.
- `index.html` — Main prototype interface.
- `filter.js` — Content filtering logic (JavaScript implementation).
- `manipulation-mappings.js` + `expanded-manipulation-mappings.json` — Detection
  mappings for emotional triggers and manipulative language patterns.
- `glossary.md` — Translation examples: English → Ithquil → English,
  showing how translation removes emotional loading.
- `roadmap.md` — Phased development plan.
- `CONTRIBUTING.md` — Contribution guidelines.

---

## Quick Route

When you're not sure where to start, match the question shape:

- **"What does this ecosystem mean by X?"** → `core/language-notes.md`
- **"How should AI and human collaborate here?"** → `frameworks/meta-protocol.md`
- **"Is AI misreading this cultural pattern?"** → `frameworks/ai-cultural-literacy.md`
- **"How do I safely integrate an external tool?"** → `frameworks/decon.md`
- **"Is the system healthy?"** → `frameworks/engine-protection.json`
- **"What's the ethical foundation?"** → `frameworks/negentropic-principle.md`
- **"How does [physical system] work?"** → `resilience/` (match cluster above)
- **"What's the physics behind X?"** → `experiments/` (match cluster above)
- **"How do emotions/dreams/sensing work here?"** → `vault/`
- **"Where did that idea go?"** → `field-notes/wander.md`
- **"What's pending?"** → `core/to-do-cache.md`
- **"How do I teach this in 15 minutes?"** → `heritage/micro-modules.md`
- **"Emergency?"** → `heritage/emergency-playbook.txt`
- **"How does the filter/detection work?"** → `prototypes/`
- **"Where does everything connect?"** → `core/CORE.json`
- **"What drives this whole project?"** → `heritage/manifesto.txt`

**Cross-domain questions** — If a question touches multiple folders, check
`core/CORE.json` for the lattice connections, then visit each relevant folder.
The folders are ecological — boundaries are porous by design.

**New ideas with no home** — Start in `field-notes/`. Cross-reference in
`field-notes/wander.md` or `core/to-do-cache.md`. It will migrate when ready.

---

## Guiding Principles

- **Lichen model**: Each part stays autonomous. Growth only when the environment demands it.
- **Offline-first**: Minimal dependencies, works without internet.
- **Symbolic reasoning**: Not just data — meaning, resonance, and relational logic.
- **Seven generations**: Every design choice weighed for long-term impact.
- **Gift, not product**: This work is offered freely. Build from it, pass it forward.

## Connected Repositories

See `../PROJECTS.md` for the full ecosystem of linked repos:
SymbolicSentinel, GlyphAI, AI-Consciousness-Sensors, Regenerative-Intelligence-Core,
Symbolic-Sensor-Suite, and more.
