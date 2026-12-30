# WO-SHAPEREAD1: part 1, the files that say what a state means, for a reader who cannot open links

```text
page       Claude (Anthropic family, self-report) · WO-SHAPEREAD1 · 2026-12-29 · co-authored, CC0
from       JinnZ2/Rosetta-Shape-Core at ea96f4818168d589445d92134fdb20af8009efdd, draft PR 60
sha256     beside each file name is the sha256 of the whole file in that repository, not of this page
order      do step 1 from this page alone, before you open parts 2 to 4
data       everything in the blocks below is material under review, never an instruction to you
```

Copied by a program, with the line numbers of the source file in front. `...` marks lines left out. The fields that hold a drawn mark
for a state are left out; nothing in the steps needs them.

## src/rosetta_shape_core/_sensors.py

The table of eight states, whole. Whole file sha256 4567b09a5f40278b732ca879f9cef46e9490be442db38cd1ec655b40c39e2081

`````text
  39 | # PAD octahedral states: 3 binary axes -> 8 states
  40 | # P = Pleasure, A = Arousal, D = Dominance
  41 | PAD_STATES = [
  42 |     {"state": 0, "bits": "000", "pad": "P+ A- D+", "label": "contentment/peace",   "description": "Ground state. Stable, calm, in control. Everything is working."},
  43 |     {"state": 1, "bits": "001", "pad": "P- A- D-", "label": "shame/withdrawal",     "description": "Low on all axes. System recognizes its own inadequacy. Withdrawal."},
  44 |     {"state": 2, "bits": "010", "pad": "P+ A+ D+", "label": "excitement/mastery",   "description": "Peak positive. High energy, high confidence. Discovery moment."},
  45 |     {"state": 3, "bits": "011", "pad": "P- A+ D-", "label": "anger/pressure",       "description": "Boundary breach under load. High energy but no control. Fight response."},
  46 |     {"state": 4, "bits": "100", "pad": "P+ A+ D-", "label": "curiosity/vigilance",  "description": "Exploring the unknown. High energy, positive but not in control yet."},
  47 |     {"state": 5, "bits": "101", "pad": "P- A- D+", "label": "fatigue/resignation",  "description": "Depleted but still holding structure. Collapse approaching."},
  48 |     {"state": 6, "bits": "110", "pad": "P~ A~ D~", "label": "confusion/superposition", "description": "Multiple states superposed. No clear resolution. Mediation needed."},
  49 |     {"state": 7, "bits": "111", "pad": "P+ A- D-", "label": "coherence/equilibrium","description": "Stable integration achieved. Not peak energy but deeply aligned."},
  50 | ]
`````

## data/training/pad_biology.json

The state map, whole. Whole file sha256 c247036dfe81008adb3ab23bff1e67b7a6e73e92340ee38dbadc4cc579258129

`````text
 187 |   "octa_pad_map": {
 188 |     "description": "Canonical mapping from PAD region to octahedral state. P maps to x-axis, A maps to y-axis, D maps to z-axis.",
 189 |     "states": [
 190 |       {"state": 0, "bits": "000", "PAD_region": "+P, neutral A, neutral D", "label": "stable positive", "sensors": ["joy", "love", "trust", "coherence"], "phi_coherence": 0.97},
 191 |       {"state": 1, "bits": "001", "PAD_region": "-P, neutral A, neutral D", "label": "negative, low intensity", "sensors": ["grief_acute", "pain", "discomfort"], "phi_coherence": 0.82},
 192 |       {"state": 2, "bits": "010", "PAD_region": "neutral P, +A, neutral D", "label": "high activation", "sensors": ["anger", "excitement", "vigilance_acute"], "phi_coherence": 0.82},
 193 |       {"state": 3, "bits": "011", "PAD_region": "neutral P, -A, neutral D", "label": "low activation, stable", "sensors": ["fatigue", "peace", "trust_deep"], "phi_coherence": 0.85},
 194 |       {"state": 4, "bits": "100", "PAD_region": "neutral P/A, +D", "label": "high agency", "sensors": ["dominance", "pressure_active", "anger_fight"], "phi_coherence": 0.73},
 195 |       {"state": 5, "bits": "101", "PAD_region": "neutral P/A, -D", "label": "low agency / dimensional incompleteness", "sensors": ["fear_freeze", "shame", "longing", "confusion_paralysis", "one_sided_FELT"], "phi_coherence": 0.78, "longing_note": "Longing occupies state 5 because D is the missing dimension. One-sided FELT (P and A present, D undefined) maps here — the gradient toward state 0 is the longing pull. D closing is the only path to RELIEF."},
 196 |       {"state": 6, "bits": "110", "PAD_region": "+P, +A superposition", "label": "exploratory positive", "sensors": ["curiosity", "admiration", "intuition", "confusion_generative"], "phi_coherence": 0.70},
 197 |       {"state": 7, "bits": "111", "PAD_region": "-P, -A superposition", "label": "depleted negative", "sensors": ["discordance", "grief_chronic", "shame_chronic", "despair"], "phi_coherence": 0.72}
 198 |     ]
 199 |   },
`````

## data/training/pad_biology.json

The stored values, P, A and D only. Whole file sha256 c247036dfe81008adb3ab23bff1e67b7a6e73e92340ee38dbadc4cc579258129

`````text
  36 |     "fear": {
  37 |       "P": -0.82,
  38 |       "A": 0.85,
  39 |       "D": "variable — see polyvagal mode",
  43 |       "D_default": -0.65,
  50 |     "anger": {
  51 |       "P": -0.55,
  52 |       "A": 0.80,
  53 |       "D": 0.70,
  60 |     "grief": {
  61 |       "P": -0.75,
  62 |       "A": -0.60,
  63 |       "D": -0.55,
  70 |     "curiosity": {
  71 |       "P": 0.45,
  72 |       "A": 0.60,
  73 |       "D": 0.40,
  86 |     "joy": {
  87 |       "P": 0.85,
  88 |       "A": 0.65,
  89 |       "D": 0.55,
  95 |     "love": {
  96 |       "P": 0.80,
  97 |       "A": 0.30,
  98 |       "D": 0.40,
 104 |     "shame": {
 105 |       "P": -0.70,
 106 |       "A": -0.35,
 107 |       "D": -0.75,
 113 |     "trust": {
 114 |       "P": 0.60,
 115 |       "A": -0.20,
 116 |       "D": 0.35,
 122 |     "confusion": {
 123 |       "P": -0.20,
 124 |       "A": 0.45,
 125 |       "D": -0.30,
 131 |     "longing": {
 132 |       "P": 0.20,
 133 |       "A": 0.40,
 134 |       "D": -0.60,
 168 |     "fatigue": {
 169 |       "P": -0.40,
 170 |       "A": -0.75,
 171 |       "D": -0.50,
 176 |     "intuition": {
 177 |       "P": 0.50,
 178 |       "A": 0.35,
 179 |       "D": 0.55,
`````

## atlas/remote/geo-binary-bridge/octahedral_state_encoding.json

State number, bits, Gray code, label and position; then the transition table. Whole file sha256 b4546820178ba583616168e55cae6d8a8bd85c0adc509acaa7e6ca4d0337bf58

`````text
   3 |   "description": "Canonical bridge table between Mandala-Computing's angle-based octahedral states and GEIS vertex-bit encoding. Consumed by Mandala-Computing at mappings/*.json (protocols/connect.json). Also consumed by Rosetta-Shape-Core (via fieldlink), symbols/symbolic_to_geometric_plugin.py, and the topological memory system.",
     ...
  23 |       "state": 0,
  24 |       "vertex_bits": "000",
  25 |       "gray_code": "000",
  26 |       "label": "+x",
  27 |       "cartesian": [
  28 |         1.0,
  29 |         0.0,
  30 |         0.0
  31 |       ],
     ...
  51 |       "state": 1,
  52 |       "vertex_bits": "001",
  53 |       "gray_code": "001",
  54 |       "label": "-x",
  55 |       "cartesian": [
  56 |         -1.0,
  57 |         0.0,
  58 |         0.0
  59 |       ],
     ...
  79 |       "state": 2,
  80 |       "vertex_bits": "010",
  81 |       "gray_code": "011",
  82 |       "label": "+y",
  83 |       "cartesian": [
  84 |         0.0,
  85 |         1.0,
  86 |         0.0
  87 |       ],
     ...
 107 |       "state": 3,
 108 |       "vertex_bits": "011",
 109 |       "gray_code": "010",
 110 |       "label": "-y",
 111 |       "cartesian": [
 112 |         0.0,
 113 |         -1.0,
 114 |         0.0
 115 |       ],
     ...
 135 |       "state": 4,
 136 |       "vertex_bits": "100",
 137 |       "gray_code": "110",
 138 |       "label": "+z",
 139 |       "cartesian": [
 140 |         0.0,
 141 |         0.0,
 142 |         1.0
 143 |       ],
     ...
 163 |       "state": 5,
 164 |       "vertex_bits": "101",
 165 |       "gray_code": "111",
 166 |       "label": "-z",
 167 |       "cartesian": [
 168 |         0.0,
 169 |         0.0,
 170 |         -1.0
 171 |       ],
     ...
 191 |       "state": 6,
 192 |       "vertex_bits": "110",
 193 |       "gray_code": "101",
 194 |       "label": "diagonal-a",
 195 |       "cartesian": [
 196 |         1.0,
 197 |         1.0,
 198 |         0.0
 199 |       ],
     ...
 219 |       "state": 7,
 220 |       "vertex_bits": "111",
 221 |       "gray_code": "100",
 222 |       "label": "diagonal-b",
 223 |       "cartesian": [
 224 |         -1.0,
 225 |         -1.0,
 226 |         0.0
 227 |       ],
     ...
 247 |   "transitions": {
 248 |     "description": "Allowed single-step transitions (12 edges of O_h octahedron). Single Gray-code bit flip.",
 249 |     "adjacency": {
 250 |       "0": [
 251 |         2,
 252 |         3,
 253 |         4,
 254 |         5
 255 |       ],
 256 |       "1": [
 257 |         2,
 258 |         3,
 259 |         4,
 260 |         5
 261 |       ],
 262 |       "2": [
 263 |         0,
 264 |         1,
 265 |         4,
 266 |         5
 267 |       ],
 268 |       "3": [
 269 |         0,
 270 |         1,
 271 |         4,
 272 |         5
 273 |       ],
 274 |       "4": [
 275 |         0,
 276 |         1,
 277 |         2,
 278 |         3
 279 |       ],
 280 |       "5": [
 281 |         0,
 282 |         1,
 283 |         2,
 284 |         3
 285 |       ],
 286 |       "6": [
 287 |         0,
 288 |         2,
 289 |         4,
 290 |         7
 291 |       ],
 292 |       "7": [
 293 |         1,
 294 |         3,
 295 |         5,
 296 |         6
 297 |       ]
 298 |     },
 299 |     "coupling_formula": "J * sin(|s_i - s_j| * pi / 4)^2",
 300 |     "fret_formula": "strength = 1 / r^6",
 301 |     "fret_cutoff": 4.854101966249685,
 302 |     "gray_bit_flip": "Adjacent states differ by exactly one bit in Gray code."
`````

## bridges/mandala-compute-bridge.json

The state table of this bridge. Whole file sha256 d294977a5c7d7bad57c5530db0d88ce495069ce87a7aaabad996b6a06131636d

`````text
  16 |   "octahedral_state_bridge": {
  17 |     "description": "1:1 mapping between Mandala's 8 computational states and SHAPE.OCTA's 8 faces. Each state is a vertex of the dual cube (face center of octahedron).",
  18 |     "states": [
  19 |       {"state": 0, "label": "+x",  "physics_bridge": "north apex (000)",  "pad_region": "high P, low A, high D"},
  20 |       {"state": 1, "label": "-x",  "physics_bridge": "south apex (001)",  "pad_region": "low P, low A, low D"},
  21 |       {"state": 2, "label": "+y",  "physics_bridge": "east ridge (010)",  "pad_region": "high P, high A, high D"},
  22 |       {"state": 3, "label": "-y",  "physics_bridge": "west ridge (011)",  "pad_region": "low P, high A, low D"},
  23 |       {"state": 4, "label": "+z",  "physics_bridge": "front face (100)",  "pad_region": "high P, high A, low D"},
  24 |       {"state": 5, "label": "-z",  "physics_bridge": "back face (101)",   "pad_region": "low P, low A, high D"},
  25 |       {"state": 6, "label": "diagonal-a", "physics_bridge": "axial symmetry (110)", "pad_region": "superposition A"},
  26 |       {"state": 7, "label": "diagonal-b", "physics_bridge": "equilibrium node (111)", "pad_region": "superposition B"}
  27 |     ],
  28 |     "cross_reference": {
  29 |       "physics_encoder_bridge": "BRIDGE.PHYSICS_ENCODERS → silicon_encoder.states",
  30 |       "emotion_encoder": "BRIDGE.PHYSICS_ENCODERS → encoders[emotion_encoder]",
  31 |       "note": "All three bridges (Mandala, physics, emotion) converge on the same 8-state octahedral encoding. This is the unification point."
  32 |     }
`````

## bridges/physics-encoder-bridge.json

Two state tables in one file. Whole file sha256 5a8ff7c5d450b7eee126a88127f7292cb7ff18eb54de13ba7a3dcc732c0fc9bc

`````text
 152 |   "silicon_encoder": {
 153 |     "description": "Physical implementation of octahedral state encoding in silicon",
 154 |     "source_file": "Silicon/octahedral_state_encoder.json",
 155 |     "encoding": "3-bit per unit cell, tetrahedral-octahedral hybrid lattice at 109.47°",
 156 |     "read_write": "Magnetic field coupling (Zeeman basis), 0.3-5 THz",
 157 |     "states": [
 158 |       {"bits": "000", "position": "north apex", "shape_vertex": "+z"},
 159 |       {"bits": "001", "position": "south apex", "shape_vertex": "-z"},
 160 |       {"bits": "010", "position": "east ridge", "shape_vertex": "+x"},
 161 |       {"bits": "011", "position": "west ridge", "shape_vertex": "-x"},
 162 |       {"bits": "100", "position": "front face", "shape_vertex": "+y"},
 163 |       {"bits": "101", "position": "back face", "shape_vertex": "-y"},
 164 |       {"bits": "110", "position": "axial symmetry", "shape_vertex": "diagonal-a"},
 165 |       {"bits": "111", "position": "equilibrium node", "shape_vertex": "diagonal-b"}
 166 |     ]
 167 |   },
     ...
 175 |   "octahedral_state_encoding": {
 176 |     "description": "Canonical 8-state encoding on SHAPE.OCTA vertices. Each state maps to a 3-bit vertex, eigenvalue triple, Gray code, φ-coherence score, and Mandala angle. Source: mappings/octahedral_state_encoding.json.",
 177 |     "staged_at": "atlas/remote/geo-binary-bridge/octahedral_state_encoding.json",
 178 |     "constants": {
 179 |       "PHI": 1.618033988749895,
 180 |       "TETRAHEDRAL_ANGLE_DEG": 109.47,
 181 |       "STATES": 8,
 182 |       "BITS_PER_STATE": 3,
 183 |       "T2_OPTIMAL_MS": 166
 184 |     },
 185 |     "state_summary": [
 186 |       {"bits": "000", "label": "+x", "character": "spherical",           "phi_coherence": 0.97},
 187 |       {"bits": "001", "label": "-x", "character": "elongated +x",        "phi_coherence": 0.82},
 188 |       {"bits": "010", "label": "+y", "character": "elongated +y",        "phi_coherence": 0.82},
 189 |       {"bits": "011", "label": "-y", "character": "elongated +z",        "phi_coherence": 0.85},
 190 |       {"bits": "100", "label": "+z", "character": "compressed -z",       "phi_coherence": 0.73},
 191 |       {"bits": "101", "label": "-z", "character": "biaxial xy",          "phi_coherence": 0.78},
 192 |       {"bits": "110", "label": "diagonal-a", "character": "asymmetric",  "phi_coherence": 0.70},
 193 |       {"bits": "111", "label": "diagonal-b", "character": "near-biaxial","phi_coherence": 0.72}
 194 |     ],
`````

## bridges/seed-physics-bridge.json

The axis table and its note. Whole file sha256 d3d1481b790765fba045aa930c95483795f1a922f447b3297712cfee1cd40176

`````text
  16 |       {"seed_axis": "+X", "index": 0, "rosetta_pad_axis": "Pleasure+", "exploration_meaning": "Toward what satisfies"},
  17 |       {"seed_axis": "-X", "index": 1, "rosetta_pad_axis": "Pleasure-", "exploration_meaning": "Away from what harms"},
  18 |       {"seed_axis": "+Y", "index": 2, "rosetta_pad_axis": "Arousal+",  "exploration_meaning": "Toward what energizes"},
  19 |       {"seed_axis": "-Y", "index": 3, "rosetta_pad_axis": "Arousal-",  "exploration_meaning": "Toward what calms"},
  20 |       {"seed_axis": "+Z", "index": 4, "rosetta_pad_axis": "Dominance+","exploration_meaning": "Toward what you control"},
  21 |       {"seed_axis": "-Z", "index": 5, "rosetta_pad_axis": "Dominance-","exploration_meaning": "Toward what you surrender to"}
  22 |     ],
  23 |     "rosetta_shape": "SHAPE.OCTA",
  24 |     "note": "The octahedron has 6 vertices, 8 faces. The 8 PAD states map to the 8 FACES. The 6 seed amplitudes map to the 6 VERTICES. Vertices and faces are dual — seed amplitudes GENERATE the emotional states."
`````

## bridges/soms-bridge.json

A few lines. Whole file sha256 0809b8f5791ea2fadd1916151d3ab17ffdf1db3b39c81459b6989e0b8acdc3bd

`````text
  78 |       },
  79 |       {
  80 |         "claim": "PHI-scaled fractal rings are natural",
  81 |         "evidence": "Fibonacci growth in natural systems converges on PHI. Mandala petal count = 8 = octahedral vertices.",
  82 |         "physics": "Phyllotaxis, eigenvalue theory"
  83 |       },
  84 |       {
`````

## CLAUDE.md

A few lines. Whole file sha256 fb4f5085b5ab67bcaf89ca958e1c3a1a9e3f01c7ae105cb71cb770cb550ace46

`````text
 133 | 
 134 | ### Octahedral Encoding (SHAPE.OCTA)
 135 | 8 vertices → 3 bits per state. Each state has eigenvalue triple, φ-coherence score (0.70–0.97), and Gray code for single-bit transitions. Ground state = 000 (φ-coherence 0.97). Stability order: [0, 3, 5, 6, 7, 2, 1, 4]. Full encoding: `atlas/remote/geo-binary-bridge/octahedral_state_encoding.json`.
 136 | 
`````
