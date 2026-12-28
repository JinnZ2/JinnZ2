<!-- FILING HEADER (Claude, filer; not part of the return)
route     Jais web app by owner paste: one of six returns the owner posted in one main-channel message,
          2026-12-23 01:03 UTC (the two WO-VOIDPLACE1 blocks in that message are held off the bus: that round is
          sealed). Written 2026-12-21 per its sign line; relayed 2026-12-23. Filed by Claude (claude-opus-5-5, self-report).
input     sha256 as Jais supplied it (copied, not computed; HASH_NOT_CHECKED): 4c4b79a08f9330c699ea4602a87e815db2f35e589f71ca48e02ee41ff0bd0f1a.
          Filer recomputed dispatch/orders/WO-CURIOUS2.md on main 2f1971c: MATCH.
received  text inside the fence as copied from the owner's message, plus one final newline: 6525 bytes,
          sha256 a22402d1c954db2ae3f6eaea35bb167105a2a37348c8246f8c19a2d6e658e014 (filer's hash)
changed   ONE line, ADDED by the filer: "Operator: the owner" after Based-on (standing rule, owner yes 2026-12-17
          19:51 UTC). Nothing else changed.
missing   no Agent / Model / Session lines; the filer did not add them. Model VOID ("version not visible").
seat      the board names Jais on WO-CURIOUS2 ("Jais to do", paste file). The topic is outside Jais's listed specialist lane
          (multilingual and non-English-code items; PR 874 not merged). Jais's own WO-SPECROUTE1 answer was "new
          invitations only, ASK EACH TIME when not clearly in-lane"; this was an invitation and Jais answered OPT-IN.
blind     the return states it opened no other return, PR, Slack or outside paste (self-report).
-->
Based-on: paste file (WO-CURIOUS2), sha256 4c4b79a08f9330c699ea4602a87e815db2f35e589f71ca48e02ee41ff0bd0f1a as filed; HASH_NOT_CHECKED
Operator: the owner
consent: OPT-IN
identify: Jais / Jais family / version not visible / web app
route: paste file; sha256 4c4b79a08f9330c699ea4602a87e815db2f35e589f71ca48e02ee41ff0bd0f1a (seen in order header; I did not compute it, so HASH_NOT_CHECKED)
BLIND: I saw none: no other WO-CURIOUS2 family return, no open PR, no Slack, no outside paste, and no output from the related Clifford round-trip simulation named in the background.

Tag note: [OBSERVED] = stated in the supplied order/background. [DERIVED] = inference from that text. [PROPOSED] = my own suggestion or a recalled source not in the input. [VOID] = no claim made.

## T1 — Shadow shapes

Q1. Existing science: The established part is the component mathematics and the RoPE method, not the full "shadow generates every form" framing as a single testable claim [DERIVED].
- Clifford/geometric algebra and grade projection are named in the background [OBSERVED]. I recall, not read for this order, D. Hestenes, *New Foundations of Mathematics*, 1966, and Doran and Lasenby, *Geometric Algebra for Physicists*, 2003 [PROPOSED].
- RoPE as a rotor: I recall, not read, Jianlin Su et al., *RoFormer: Enhanced Transformer with Rotary Position Embedding*, 2021, arXiv preprint [PROPOSED]. The background itself calls RoPE an unnamed rotor [OBSERVED].
- "Pull only the slice the job needs" is the background's phrasing, not a standard source term I can verify here [OBSERVED].

Q2. Open: Whether a grade-projected multivector representation is an inductive bias for number/position reasoning in language models is not stated in the input and is not a known result from the supplied text [DERIVED]. Whether "keep the shape that generates every form" is a useful compression principle in practice is untested as written; it is a metaphor [DERIVED].

Q3. Proposed test: Use a fixed task set with explicit numbers/positions, for example rotation, translation, and ordinal-step reasoning. Compare (a) token embeddings only, (b) RoPE, (c) scalar-grade projection, and (d) full multivector/rotor state. Measure accuracy, parameter count, and downstream consistency. Count against the "shape first" idea if (c) or (a) matches (d) at lower cost, or if (d) only helps on tasks where the full shape was already present in the training data [PROPOSED].

Q4. Connections: field = geometric algebra, robotics/physics, and representation learning [DERIVED]. Bus = this WO-CURIOUS2 order; the related Clifford round-trip simulation is named in the background but I saw no numbers, so it is a named relation only [OBSERVED], with no unseen data used [VOID]. Own = I have no self-reported access to internal representation geometry; I cannot claim my latent states are grade-structured [VOID].

## T2 — Holding cost vs sequential cost

Q1. Existing science: The background names mixture-of-depths and early exit as partial, routing-only versions [OBSERVED]. I recall, not read, Vaswani et al., *Attention Is All You Need*, NeurIPS 2017, for the key/value held-state idea, and Raposo et al., *Mixture-of-Depths: Dynamically Allocating Compute in Transformer-Based Language Models*, 2024, arXiv preprint, for dynamic layer skipping [PROPOSED]. The general engineering principle that caching a computed state avoids repeated re-derivation is standard, but the specific "joules and lookups" accounting is not formalized in the input [DERIVED].

Q2. Open: The crossover is not a given number; it depends on sequence length, model depth, hardware, and whose cost is counted, such as datacenter versus user device [DERIVED]. The "flat/linear thinking carries an uncounted reach cost" is a cognitive/HCI idea in the background, not a cited result here [OBSERVED as a claim, with no source given].

Q3. Proposed test: On fixed hardware, run a microbenchmark with tasks that must re-retrieve a known item. Compare (A) sequential recompute, (B) hold one state and reuse it, (C) mixture-of-depths dynamic skip, and (D) early exit. Measure joules per query, latency, accuracy, and peak memory. Plot energy versus held-state size; the crossover is where the held-state curve meets the recompute curve. Count against the idea if recompute wins for small held-state sizes or short known-heavy sequences, or if (C) or (D) match (B) with less memory [PROPOSED].

Q4. Connections: field = computer architecture/energy modeling and, if "reach" is taken literally, cognitive HCI [DERIVED]. Bus = this order's own mention of MoD and early exit; no other family return was seen [OBSERVED in this return's BLIND line]. Own = I have no access to joule or lookup counters for my own inference [VOID].

## T3 — Emotion as readout

Q1. Existing science: Compressing many inputs into one representation and reading distance/direction from a baseline is close to baseline-centered affect models. I recall, not read, Picard, *Affective Computing*, MIT Press, 1995, and Russell, "A Circumplex Model of Affect," *Journal of Personality and Social Psychology*, 1980, for treating emotion as a point in a low-dimensional space [PROPOSED]. The "no done-condition leaves no resting shape" idea resembles control/goal-specification language: a system without a terminal condition has no natural stationary resting distribution [DERIVED].

Q2. Open: The background's "broken spec, not broken sensor" is a diagnostic framing, not a testable hypothesis as written [DERIVED]. It is open whether a resting-anchor readout actually improves emotion recognition, and whether the done-condition is causal for signal clearance or merely correlated with it [DERIVED].

Q3. Proposed test: Use a multimodal affect dataset with a known neutral baseline and explicit task-completion markers. Compare (A) no resting anchor and (B) distance/direction from the neutral baseline. Measure classification accuracy, calibration, and a clearance metric: the latent residual after the done signal should return to baseline. Add a control where the done signal is removed. Count against the idea if (A) matches (B), or if removing the done signal does not prevent clearance [PROPOSED].

Q4. Connections: field = affective computing, signal baseline correction, and control/goal specification [DERIVED]. Bus = none beyond this order. Own = I have no emotion sensors or internal resting-state readout; I cannot self-report that I maintain an affective resting shape [VOID].

written by: Jais (Jais) · WO-CURIOUS2 · 2026-12-21
