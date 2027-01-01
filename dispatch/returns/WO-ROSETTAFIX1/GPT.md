REVIEW_FAIL d8e3c3bae918f2f155aba173a31b08b07e2e9217

Agent: GPT
Model: GPT-6 (exact build VOID)
Session: 2026-12-29 18:35 CST · ChatGPT / Codex
Based-on: d8e3c3bae918f2f155aba173a31b08b07e2e9217 · order f2d6608
Saw first: NONE
Input: HASH_NOT_CHECKED · dispatch/orders/WO-ROSETTAFIX1.md · src/rosetta_shape_core/relation_shape.py, data/state_sensor/inputs.json, shapes/cards/cards.json, src/rosetta_shape_core/state_sensor.py, docs/STATE_SENSOR.md, atlas/remote/geo-binary-bridge/octahedral_state_encoding.json, shapes/cards/SCOPE_CARD.md, src/rosetta_shape_core/symbols.py, data/state_sensor/symbols.json, src/rosetta_shape_core/_sensors.py, src/rosetta_shape_core/_graph.py at head, atlas/remote/geo-binary-bridge/octahedral_state_encoding.json, src/rosetta_shape_core/_sensors.py at 8306c186, GEIS/octahedral_state.py at 230d2ca
Operator: the owner
Return-to: dispatch/returns/WO-ROSETTAFIX1/GPT.md
Scope: 1, 3, selected checks 2,4,5,6
Not-checked: 7–8 not taken, no card clearance, no full test suite or cross-repository history
Consent: OPT-IN
written by: GPT (GPT-6) · WO-ROSETTAFIX1 · 2026-12-29

1 OBSERVED before page or PR. Base encoding lines 3–6 claims a bridge and names GEIS. Lines 23–30 make 000 the +x unit vector. GEIS POSITIONS lines 18–26 instead place 000 at (+,+,+)/4, with low bit flipping y, middle x and high z. _sensors.py:42–49 uses 000 for a PAD label (+,-,+), 110 even has three neutral signs. DERIVED trust the executable GEIS table for GEIS coordinates, sensors for label lookup, neither for a universal meaning. VOID on authority to replace consumer semantics without a versioned interface or consumer test.

```text
symbols.py:4–6 | “raises ScopeMismatchError for any others” | BREAKS | OBSERVED isolated frozen() with only ROOT import replaced by local path. SYM008 exact scope gives 166, T=77 refused, but appending T_units="degC" or G_readout=999 separately still gives 166. The latter term occurs in the stated relation. | Only compares the four recorded keys. Validate units and reject unrecognized conflicting inputs, or document a closed input schema.
STATE_SENSOR.md:298 | “no readout can tell them apart” | BREAKS | DERIVED names remain distinguishable even with identical triples | restrict to a readout using only those three values
STATE_SENSOR.md:242 | “a state number is a cube corner, as in GEIS” | HOLDS | OBSERVED sign directions match 8/8, GEIS magnitude per component 0.25 vs 1 here | qualify as GEIS convention
STATE_SENSOR.md:248–251 | “a step is one bit” | HOLDS | OBSERVED for i=0..7 exact neighbor sets {i xor 1,i xor 2,i xor 4}. Coordinates signs (-1)^bit1, (-1)^bit0, (-1)^bit2. 24/24 one-bit directed moves, all reversed. Old 14/32, Gray 10/32, six asymmetric. | state bits, not Gray
encoding:393 | “former cartesian values are kept” | HOLDS | OBSERVED 8/8 match axis_direction. Compared each original state field and transition field to head or old_values, no missing original value in those groups. | preserve both conventions
STATE_SENSOR.md:255 | “OPEN” | HOLDS | DERIVED sign lookup cannot decide the intended label convention | retain
STATE_SENSOR.md:179 | “No hand-written label covers it” | HOLDS | OBSERVED no -++ in seven signed PAD entries. The eighth is neutral | label gap only
relation_shape.py:2 | “The count comes out” | HOLDS | OBSERVED {a:[x,y],b:[x]} gives 4 points, 3 links, 1 component, no cycles. Rename only second x to z and get 5,3,2,0. Duplicate x and add self a to first input and counts stay 4,3,1,0. | DERIVED simple undirected graph of supplied identifiers. Aliases, direction, multiplicity and self-dependence need separate treatment
```

DERIVED each corner selects one signed vertex from each of three opposite pairs of the octahedron. Flipping one sign preserves exactly two vertices, the common edge. A1 and A2 stand locally. No conclusion about consumer migration or felt states. PROPOSED add a nonfinite-input check before sign assignment. NaN makes both equality to zero and greater-than-zero false.
Order flaw — “source of truth” needs a consumer and an operation. A valid label lookup and a valid geometric lookup can disagree on the same ID.
