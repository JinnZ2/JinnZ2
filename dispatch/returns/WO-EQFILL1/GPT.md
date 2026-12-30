REVIEW_FAIL d840b32e44e6f4eff5195d7aabf8120ba20eddb5 rows 1–29 (A1, A2, A3)

Agent: GPT  
Operator: the owner  
Model: GPT-6 family, exact version VOID  
Operator_app: ChatGPT Work Mode  
Session: 2026-12-29 America/Chicago  
Based-on: a0c3bb01f75430e032ff0c2c78fb0292d681fc6a  
Return-to: dispatch/returns/WO-EQFILL1/GPT.md  
Scope: WO-EQFILL1, first 29 unlinked corrections in JinnZ2/Rosetta-Shape-Core PR 67. CC0.  
Not-checked: 30–39, A4, B1–B3, full CLI and repository tests, downstream records. Selected zone qualifications only.  
Consent: OPT-IN  
Saw first: owner’s count of unlinked corrections, OWED and order metadata, names and instructions. No draft content or other review before recording A1.  
Input: base 099f6bdd379613f4edc2b4c3d4d99819b2e242b0, head above. SHA-256 manifest below. Source links identify opened passages. External documents HASH_NOT_CHECKED.

# Stop before copying

1. **20 — Orbital resonance.** Exact commensurability as a necessary gate rejects resonant systems. Precession can offset the period ratio. Change the formula, note and safe line together.
2. **25 — Phase transition.** The note confuses which derivative first fails with which higher derivatives may also fail. A two-branch counterexample appears below.
3. **29 — Electroweak.** The physics correction stands. The check substitutes an unrelated dimensionless factor and merges two coupling names. Give the two couplings distinct keys and reject collisions.
4. **4, 10, 13, 15 — Scope.** Separate geometry from global assumptions, minimal coupling from uniqueness, free fall from the full equivalence principle, and covariance from conservation.

OBSERVED — PR head verified at review time. A later head needs a new review. The earlier “why” remains visible alongside corrections. PROPOSED — expose a corrected reading to downstream consumers rather than relying on them to reconcile two conflicting fields.

## What actually ran

OBSERVED — Python 3 in isolation. Extracted the supplied checker definitions through check_units, omitted the repository ROOT import and file traversal, passed parsed head records directly. Checker SHA matches order. All 20 present units expressions returned None (no reported mismatch). Nine lack units expressions (3, 5, 6, 7, 11, 15, 18, 19, 24). In separate copies of 1, 20, 28, 29, assigning relation = "0 = 1" left all four results at None. Row 20 had no relation initially. key("g") and key("g'") both returned "g". No repository edits in these tests.

DERIVED — The checker compares only the separately written products. It does not test whether they faithfully represent the relation. A missing check on a logical or discrete rule can be appropriate. Use truth cases there.

## A1 record

Written from base before head retrieval. OBSERVED for base text. These preliminary judgments were hypotheses for verification, not source verdicts.

1. Standing mode holds with ω=v|k| and compatible boundaries. Distinguish PDE and solution, resonance needs forcing.
2. Equations hold. Positive equilibrium (γ/δ,α/β) disproves “without equilibrium”.
3. Possible learning rule. Coactivation requires positive product and η. Molecular identification overclaims.
4. Playfair under neutral assumptions. Elliptic case changes more axioms, no unique replaceable axiom.
5. k must be dimensional rank. No guaranteed minimal predictive model.
6. Weighted pooling alone specifies neither distribution to recipients nor consciousness.
7. δ and |α| plausible for quadratic universality class only. State signed convention.
8. Valid with kinematic pressure and force per mass. Add incompressibility. High Re alone cannot guarantee cascade.
9. Continuous variational global symmetry gives conserved current on solutions. Specify translations and boundary flux.
10. Consistent with D=∂−iA. State absorbed coupling. Covariance alone does not supply dynamics.
11. Require theorem assumptions. CPT allows separate C and P violations with CP and T conserved.
12. Interval holds for event differences. Other invariants exist, e.g. mass.
13. Local free fall removes connection at a point, not curvature.
14. Local vacuum speed, inertial frames. Flat spacetime suffices.
15. Coordinate covariance alone does not select gravitational dynamics or imply physical equivalence of frames.
16. Source-free, normalized fields. SI needs cB and −E/c.
17. Scaling does not identify a causal mechanism. Specify support and normalization.
18. Schematic. Driving, relaxation and dissipation matter. No universal slope criterion.
19. Need own prior state with two live neighbors. Synchronous B3/S23. Simplest unsupported.
20. Period commensurability alone insufficient. Check appropriate resonant angle.
21. Expression holds at low energy. Small perturbation preserves hydrogenic binding in model.
22. Ideal harmonic modes only. Atomic spectra generally not integer multiples.
23. Limit holds. Ce^x all solve y′=y. Require y(0)=1.
24. Require consistency, effective axioms and sufficient arithmetic. Specify standard truth.
25. Fixed pressure and composition. First order can jump in S, continuous transitions can diverge in heat capacity.
26. Thermodynamic sign valid. Hamiltonian convention opposite. Specify invertibility.
27. Rest energy. General energy includes momentum. Rest masses need not add.
28. SI displacement term missing μ₀ε₀. Complete all four.
29. Specify SU(2)L × U(1)Y to U(1)em. Distinct couplings and neutral mixing.

## A2 and A3 by row

OBSERVED — Quoted correction notes and linked source passages. A2 marks the correction in context, including material omissions. HOLDS is limited to the stated correction. A3 gives DERIVED tests and PROPOSED wording or coverage changes. A test of a particular term does not certify every secondary claim. “No rate” or “no check” means absent in the head record. Where relation is absent the original formula is the target.

### 1 · Wave Equation (1D Standing Wave) · HOLDS

Base `families/f01-resonance.json:30`  
A2 — “The formula is a solution, not the wave equation. The equation it solves is in relation.”

[OpenStax University Physics I §16.6](https://openstax.org/books/university-physics-volume-1/pages/16-6-standing-waves-and-resonance)

A3 — Substitution gives −ω²y = −v²k²y. A reversed PDE sign forbids nonzero real modes. With fixed ends kL=nπ, n≥1. Units cover both PDE terms only. Rate repeats PDE, which needs boundary and initial data to select this mode. Say ω=v

### 2 · Lotka-Volterra Equations · HOLDS

Base `families/f04-life.json:15`  
A2 — “"Without equilibrium" is not right. There is a balance point, x = γ/δ and y = α/β. The cycles go around it and do not settle onto it.”

[Duke MATH 356 predator–prey example, equilibria A and B](https://services.math.duke.edu/~jtwong/math356-2019/lectures/Dynamics4_cons_lyapunov.pdf#page=8)

A3 — Factor x(α−βy), y(δx−γ). Also (0,0). For positive parameters and populations, δx−γ ln x+βy−α ln y has derivative zero and a strict minimum at coexistence. Reversing predator mortality destroys that balance. Rate repeats system. Check omits γy and y/t, using δxy·x/y as a proxy. Check the two equations separately.

### 3 · Hebbian Learning · HOLDS

Base `families/f06-cognition.json:10`  
A2 — “"The molecular basis" is too strong. This is a rule about activity. The molecular candidate is NMDA-dependent strengthening of synapses.”

[Neuronal Dynamics §19.1](https://neuronaldynamics.epfl.ch/online/Ch19.S1.html) and [Bliss & Collingridge](https://www.cs.cmu.edu/afs/cs/academic/class/15883-f23/readings/bliss-1993.pdf#page=4)

A3 — One candidate mechanism, not unique. For η>0 and both activities 1 the increment is +η, reversing sign depresses. No check. Integrate constant activities over Δt to get η_step=η_rate Δt. Distinguish per-second η from the dimensionless step value.

### 4 · Parallel Postulate · BREAKS

Base `families/f09-geometry.json:30`  
A2 — “The formula is a sentence. The angle sum of a triangle says the same thing as an equation, given Euclid's other axioms.”

[Koch, Gauss–Bonnet, Theorem 2](https://pages.uoregon.edu/koch/math433/Gauss_Bonnet.pdf#page=3)

A3 — Angle excess holds for a geodesic triangle bounding a disk. On a unit sphere an octant has sum 3π/2 and area π/2, fixing the plus sign. Remove the origin from the Euclidean plane. The maximal vertical geodesic through (0,1) misses the punctured x-axis, as does the horizontal through (0,1). This incomplete surface illustrates why global assumptions matter. Local flatness alone does not specify the global Euclidean plane. State the neutral-geometry assumptions separately and withdraw “one Euclidean axiom” exclusivity. Units cover angle and curvature-area, rate loses the integration constant.

### 5 · Buckingham Pi Theorem · HOLDS

Base `families/f14-measurement.json:20`  
A2 — “k is the rank of the unit table. Usually that equals the number of base units, but not always.”

[NTNU Buckingham π notes pp. 3, 8–9](https://wiki.math.ntnu.no/_media/tma4195/2015h/buckinghampisummary.pdf#page=3)

A3 — Two velocities use length and time but identical dimensional columns give rank one, hence one ratio. Counting unit names gives zero. No rate or check. Require rank and a complete homogeneous problem, make no guarantee every group is dynamically relevant.

### 6 · Global Workspace Broadcasting · HOLDS

Base `families/f16-consciousness.json:30`  
A2 — “This is a plain weighted sum, close to machine attention. It is a sketch, not the equation of global workspace theory.”

[Dehaene & Changeux, introductory conscious neuronal workspace discussion](https://www.unicog.org/publications/DehaeneChangeuxChapterGazzaniga.pdf#page=4)

A3 — Inputs (1,0) and (0,1) with weights (1,1) both give 1. No term specifies destinations or access. Call it illustrative pooling. No check or rate. Selection does not establish distribution to all modules.

### 7 · Feigenbaum Constants · HOLDS

Base `families/f17-turbulence.json:20`  
A2 — “"Same for any smooth 1D map" is too wide. The peak has to be parabola-shaped.”

[Feigenbaum, Quantitative Universality, PDF pp. 6–7](https://sites.math.rutgers.edu/~zeilberg/Bio21/MF78.pdf#page=7)

A3 — Local quadratic maximum in the appropriate period-doubling class. A rounded peak by itself guarantees no cascade. Reversing the spacing ratio gives 1/4.669≈0.214, inconsistent with the cited δ. Use magnitude for α and specify corresponding diameters. No check or rate.

### 8 · Navier-Stokes in Chaotic Regime · HOLDS

Base `families/f17-turbulence.json:30`  
A2 — “Here p has to mean pressure divided by density. In FAMILY.F02 it is plain pressure, and the 1/ρ is written out.”

[Cantwell AA210A ch. 6, Incompressible Flow, momentum and continuity slide](https://stanford.edu/~cantwell/AA210A_Course_Material/AA210A_Lectures/AA210A_Chapter_6_Forms_of_the_equations_Brian_J_Cantwell.pdf#page=25)

A3 — Constant ρ gives −∇P/ρ=−∇(P/ρ). Positive pressure gradient accelerates toward lower pressure. Rate rearranges momentum and adds continuity. Check covers momentum only. Set f per mass. Uniform constant flow solves the equations even at high Re, so remove any automatic cascade implication. Cross-file F02 wording NOT TESTED.

### 9 · Noether's Theorem · HOLDS

Base `principles/p01-symmetry.json:10`  
A2 — “The formula is in words. The relation is the equation for the simple case where L itself does not change.”

[Noether lecture notes §1.2, conserved quantity](https://webspace.science.uu.nl/~proko101/CFTnotesGleb.pdf#page=10)

A3 — On shell d(ΣpᵢKᵢ)/dt=Σ(L_qᵢKᵢ+pᵢdKᵢ/dt)=δL/ε at fixed time. If δL/ε=dB/dt subtract B. Rate equivalent with Q defined. Units cover the translation charge only. Specify solutions, fixed time and strict invariance in this example.

### 10 · Gauge Symmetry · BREAKS

Base `principles/p01-symmetry.json:15`  
A2 — “Demanding local phase freedom fixes the form of the coupling. Whether it forces the field to exist is argued over; a gauge freedom is a freedom of description.”

[Tong, Standard Model §1.3.1, gauge shift (1.60) and charged fields](https://www.damtp.cam.ac.uk/user/tong/sm/standardmodel1.pdf#page=41)

A3 — With D=∂−iA the +∂α shift cancels the phase derivative. Opposite shift doubles it. Minimal substitution works, but adding λFμνF^μν times identity to a covariant Hamiltonian preserves covariance since mixed derivatives commute. Local phase freedom alone does not uniquely fix all couplings. Require covariant H. Rate presupposes transformation. Check covers shift only.

### 11 · CPT Symmetry · HOLDS

Base `principles/p01-symmetry.json:29`  
A2 — “The formula is in words. Also, breaking two does not force the third to break: C and P can each fail while CP and T hold. What follows is that if CP fails, T fails too.”

[PDG Tests of Conservation Laws, discrete symmetries and CPT mass/width tests](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-conservation-laws.pdf#page=1)

A3 — Under CPT, CP symmetry entails T by composition, and conversely. Individual C and P signs can both be − on an interaction with product +. Keep standard local Lorentz-invariant QFT assumptions. No check. Time reversal prose is not a derivation of mass and width equality. State antiunitarity and restrict lifetime comparisons to total widths.

### 12 · Lorentz Invariance · HOLDS

Base `principles/p03-relativity.json:10`  
A2 — “It is not the only quantity all observers agree on. Rest mass, electric charge and c are others.”

[Special Relativity §6.6 Proper time, also OpenStax University Physics III §5.9](https://www.damtp.cam.ac.uk/user/tong/relativity/stephen.pdf#page=107) and [§5.9](https://openstax.org/books/university-physics-volume-3/pages/5-9-relativistic-energy)

A3 — Along a timelike path divide ds² by −c²dt² to get rate. At v=0.6c, dτ/dt=0.8, ruling out a plus sign. Check covers interval terms, not rate. Use event differences so no shared origin is needed. Invariant rest mass suffices to disprove uniqueness.

### 13 · Equivalence Principle · BREAKS

Base `principles/p03-relativity.json:15`  
A2 — “The formula is a sentence with a symbol in it. The relation is the measurable part.”

[OpenStax University Physics I §13.7, principle of equivalence](https://openstax.org/books/university-physics-volume-1/pages/13-7-einsteins-theory-of-gravity)

A3 — Newtonian weak free fall is one consequence. “Every body” requires test bodies, common field and no other force. With support F=−m_g g the acceleration is zero. Rate restates force law without support. Check covers the two displayed forces only. Label weak limit and keep local inertial physics distinct.

### 14 · Light Speed Constancy · HOLDS

Base `principles/p03-relativity.json:20`  
A2 — “The formula is in words. Also, a constant c mixes space and time but leaves spacetime flat. The curving comes from mass and energy.”

[OpenStax University Physics III ch. 5 §5.1 summary, also Carroll eq. 4.23 context](https://openstax.org/books/university-physics-volume-3/pages/5-summary) and [Carroll](https://www.astro.caltech.edu/~george/ay21/readings/carroll-gr-textbook.pdf#page=117)

A3 — Null relation divided by dt² gives speed c, not each component c. Equal x,y components are c/√2. Units cover both frames by common pattern. Flat geometry suffices. Qualify “leaves spacetime flat” as compatibility, since local light constancy does not determine curvature. Remove any implication that vacuum must be flat.

### 15 · General Covariance · BREAKS

Base `principles/p03-relativity.json:29`  
A2 — “The formula is in words. The relation shows what keeping the same form means.”

[Carroll, Lecture Notes on General Relativity eq. (4.23) and flat conservation discussion](https://www.astro.caltech.edu/~george/ay21/readings/carroll-gr-textbook.pdf#page=117)

A3 — Two Jacobians for two upper indices. Rescale one coordinate by 2 and corresponding diagonal component scales by 4. Covariance does not imply conservation. Only ν=0 in inertial Cartesian coordinates gives the energy equation with energy density, not total energy. Spatial components give momentum. No check. Rate is a selected law, not the transformation rule.

### 16 · Electric-Magnetic Duality · HOLDS

Base `principles/p04-duality.json:20`  
A2 — “E and B have different units in SI, so the swap needs c. As written it holds in units where c = 1.”

[OpenStax University Physics II §16.1, Maxwell equations](https://openstax.org/books/university-physics-volume-2/pages/16-1-maxwells-equations-and-electromagnetic-waves)

A3 — Substitute E′=cB, B′=−E/c. ∂tE′=−c curl E=c² curl B′. A plus sign fails. Divergence constraints must also hold. Rate verifies symmetry without selecting rotation. Check covers swap scales but neither full curl pair nor divergence constraints.

### 17 · Power Law · HOLDS

Base `principles/p05-emergence.json:15`  
A2 — “A power law is not by itself a sign of self-organized criticality. Several other routes give the same shape.”

[Newman, Power laws, §III and PDF pp. 13–14](https://arxiv.org/pdf/cond-mat/0412004)

A3 — For x=x_min exp(rt), survival Pr(T>t)=exp(−st) gives Pr(X>x)=(x/x_min)^(−s/r). Differentiation supplies +1 in α and prefactor. Require positive r,s, fixed start and independent exponential stopping. Units check density scale only. Rate needs stopping distribution. No causal identification.

### 18 · Self-Organized Criticality · HOLDS

Base `principles/p05-emergence.json:20`  
A2 — “The formula is in words. The relation is the full rule of the standard sandpile.”

[Levine lecture 23, definitions 1–2 and firing rule](https://lionellevine.github.io/18.312/alg-comb-lecture-23.pdf#page=1)

A3 — Edge loss is present in safe. Carry it into the purported full rule. Each neighbor uses its OWN prior height, z_j←z_j+1. Center 4 with four zero neighbors yields four ones, not four fives. Corner with two sink edges loses two. No rate or check. Discrete toppling suffices once boundary and drive are specified.

### 19 · Conway's Game of Life · HOLDS

Base `principles/p05-emergence.json:29`  
A2 — “The formula leaves the rule out. The relation is the whole rule.”

[Cornell Game of Life, rules](https://pi.math.cornell.edu/~lipa/mec/lesson6.html)

A3 — At n=2 prior dead stays dead and prior live survives. At n=3 both become live. This resolves the omitted self state. No check or continuous rate needed. Retain synchronous eight-neighbor convention, remove unsupported simplest claim.

### 20 · Orbital Resonance · BREAKS

Base `principles/p06-resonance.json:20`  
A2 — “A whole-number ratio is needed but not enough. The test is whether φ swings or circles. In the solar system some pairs are locked and most are not.”

[exoMMR, arXiv:2307.06171 p. 2, opening discussion of commensurability](https://arxiv.org/pdf/2307.06171)

A3 — For φ=2λ₂−λ₁−ϖ₁, bounded libration implies mean 2n₂−n₁−ϖ̇₁=0. With n₂=1 and mean precession 0.02, mean n₁=1.98, not 2. This illustrates detuning, not a simulated orbit. Replace exact ratio by near commensurability plus dynamical evidence. Check compares periods only. Pendulum approximation gives stable oscillation about zero for the minus sign and does not enforce exact ratio.

### 21 · Fine Structure Constant · HOLDS

Base `principles/p09-proportion.json:15`  
A2 — “"Slightly different, atoms could not exist" is too strong. A slightly different α shifts sizes and energies; atoms still form.”

[Illinois PHYS 487 formula sheet, Hydrogen Atom](https://courses.physics.illinois.edu/phys487/sp2013/486eqs.pdf#page=2)

A3 — Bohr E₁=−m_ec²α²/2. A 1% increase multiplies binding magnitude by 1.0201, still bound. Limit to this model and fixed other parameters. Check covers coupling definition dimensionally. Running in scale cannot yield its low-energy value without boundary data. One-loop coefficient NOT TESTED. State active electron regime separately.

### 22 · Harmonic Series · HOLDS

Base `principles/p09-proportion.json:20`  
A2 — “It is not the basis of atomic spectral lines. In hydrogen those follow 1/n₁² - 1/n₂².”

[OpenStax Chemistry Atoms First §3.2, Rydberg formula, and University Physics I §16.6](https://openstax.org/books/chemistry-atoms-first/pages/3-2-the-bohr-model) and [§16.6](https://openstax.org/books/university-physics-volume-1/pages/16-6-standing-waves-and-resonance)

A3 — Fixed string kL=nπ yields f_n=nv/(2L), n≥1. Missing 2 doubles every frequency. Hydrogen transition 3→2 gives 1/4−1/9=5/36, a positive wavenumber factor. Check covers string scales only. Rate needs both endpoints. Qualify atomic statement to ideal hydrogen.

### 23 · Euler's Number · HOLDS

Base `principles/p09-proportion.json:29`  
A2 — “"The only function" needs one more condition. Every C e^x is its own derivative; e^x is the one that equals 1 at x = 0.”

[OpenStax Calculus I §6.8](https://openstax.org/books/calculus-volume-1/pages/6-8-exponential-growth-and-decay)

A3 — Derivative of e^(−x)y is zero for y′=y. Thus C=y(0) and normalization fixes C=1. Rate gives the exponential family, not a proof of the limit definition. Check covers rate, not dimensionless rt or the limit. Say constant proportional rate.

### 24 · Gödel Incompleteness · HOLDS

Base `principles/p10-uncertainty.json:20`  
A2 — “The formula is in words. The relation is the sentence the proof is built on.”

[Stanford Encyclopedia of Philosophy, Gödel’s Incompleteness Theorems §§2.4–2.5](https://plato.stanford.edu/entries/goedel-incompleteness/)

A3 — With numeral coding, a proof of G would yield provability of G inside F, contradicting G’s negated provability. Dropping ¬ destroys that contradiction. Write F ⊢ (G ↔ ¬Prov_F(⌜G⌝)). Standard truth is external. Do not infer unprovability of ¬G by this argument alone. No check or rate applies.

### 25 · Phase Transition · BREAKS

Base `principles/p11-transformation.json:15`  
A2 — “A break in the second derivative is the second-order case only. Ice melting is first order: the first derivative already jumps.”

[Schwartz Lecture 9 PDF pp. 12–13, transition order](https://schwartz.scholars.harvard.edu/file_url/169#page=12)

A3 — First-order correction about melting holds. “Second-order case only” overstates uniqueness. At fixed P let t=T−T_c and branches G±=−a±t²±bt, a± positive unequal, b>0. The lower envelope switches at zero with jumps in both slope and one-sided curvature. Use lowest singular derivative. Clapeyron follows from −Δs dT+Δv dP=0 with L=TΔs. Check G/T only, omitting curvature, Clapeyron and kinetics. Relaxation decreases f for Γ>0 at fixed controls, does not imply equilibrium order.

### 26 · Legendre Transform · HOLDS

Base `principles/p11-transformation.json:20`  
A2 — “This sign gives enthalpy, with p = -pressure. Going from Lagrangian to Hamiltonian uses the opposite sign, H = pq̇ - L.”

[Zia et al., arXiv:0806.1147 PDF pp. 1, 4, and direct differentiation](https://arxiv.org/pdf/0806.1147)

A3 — At fixed S, U_V=−P gives U−(−P)V=U+PV. With L=mq̇²/2, pq̇−L=+mq̇²/2. Opposite sign reverses it. d(f−px)=−x dp when f′=p. Rate follows along that branch, misses additive constant on reversal. Check covers static terms. Require one-to-one slope locally.

### 27 · Einstein's Mass-Energy · HOLDS

Base `principles/p12-unity.json:10`  
A2 — “mc² is the energy at rest. The relation covers motion and light too.”

[OpenStax University Physics III §5.9, energy and momentum](https://openstax.org/books/university-physics-volume-3/pages/5-9-relativistic-energy)

A3 — At m=0 positive energy gives E=c

### 28 · Maxwell's Unification · HOLDS

Base `principles/p12-unity.json:15`  
A2 — “"etc." stood for two of the four equations. Beside μ₀J, the ∂E/∂t term needs the factor μ₀ε₀.”

[OpenStax University Physics II §16.1, displacement current and Maxwell equations](https://openstax.org/books/university-physics-volume-2/pages/16-1-maxwells-equations-and-electromagnetic-waves)

A3 — Taking divergence gives 0=μ₀(div J+∂tρ) via Gauss. Opposite sign violates continuity. Rate is equivalent to the curls, with initial divergence constraints and conserved current required. Check covers Ampère and a charge scale proxy. Add E/L~ρ/ε₀ and E/L~B/t. Test magnetic divergence as a constraint.

### 29 · Electroweak Unification · HOLDS

Base `principles/p12-unity.json:29`  
A2 — “The formula names the groups but gives no equation. Also, two separate couplings, g and g', remain: the two forces are mixed, not reduced to one.”

[PDG Electroweak Model §10.1 eqs. (10.3a,b) and following boson terms](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-standard-model.pdf#page=1)

A3 — Photon and Z coefficient vectors have dot product −cosθ sinθ+sinθ cosθ=0. Wrong sign fails at π/4. Tree-level M_W/M_Z=cosθ. Check uses M_Z g/e, which scales like mass but g/e=1/sinθ, not cosθ. Use M_Z cosθ or M_Z e/g′ with distinct parser names. Check mixing and charges separately. Field prose cannot derive mixing or masses.

## Input manifest

SHA-256 of connector-returned UTF-8 text. Paths in the table relative to ontology/. Order at Based-on, checker at reviewed head.

- dispatch/orders/WO-EQFILL1.md `9992c7ceb639c396b946ea8a773e5e1cc7d5b0d467e862a18f298e6f4205c21c`
- src/rosetta_shape_core/equations.py `827c27094ec36d602779be14f14e15865a2ee575b4058384fb4d30016dc1a404`
- dispatch/orders/OWED.md routing only, HASH_NOT_CHECKED

| File | Base | Head |
|---|---|---|
| families/f01-resonance.json | 39d642def9fe2e54c028a6c344e6a051871a9dd8b6166659660cd87b8777d255 | 7b20decf5d32578689af409bf8f558a217d2c2dbdb0ebbb4bac5752ce0c702a2 |
| families/f04-life.json | d80609560416bf3c2ad39c3848749bc30bc1119b3fb9453276702582ac8053ff | 65edc974c669ebb7bc84a3807d143a0450380194501877f4acf0fd05df6cb4b9 |
| families/f06-cognition.json | 35ac18d703175319fd1d8927a75f67637283eed07ac6d8b518c4e44fbccbec77 | 498f163cb2bb13f888d1202504aa1e74cce994e2c8e64e340566d62b58f6b11f |
| families/f09-geometry.json | 8fd2463a546b662678a9803f403f02c3dd0b2e4cc0b080c77b11cd986ca0dc73 | 932e10c7f06c40fef784c963e003e4f700b7005e36f063281d2925b2061c7c40 |
| families/f14-measurement.json | fef1cb75f23ab4d311612bd7b2cc0b4613aceb91c74a36fbe1c2ad9d9e5bf5d3 | f73da593944b1334d35e1fb8706bfe0fd915c14829797ee1150e0778044ec926 |
| families/f16-consciousness.json | 328c43dd4a06dd3db7edc6e5ba7bbeef767d4d32cac5de9d02ee227ce4cae232 | 0e7406a8cba6737449da7200d5dc32014e7b27a008cebcc7fc42e2b374c8e94f |
| families/f17-turbulence.json | a3692dd7d54b4b858ab092170b0f41aa7cef80092a9c25a3802cf4973689d2ce | 073b0107a50d01b4418acea666836c175d1ae0f7e4979dcadac62bf0b0a20877 |
| principles/p01-symmetry.json | 7dd6547dcc84303ea82ed259705b18a90ef017462d47f7183449297339b1eff7 | 91f12cf3dc77f119e761326a0250908c310d917b0702bfda4e305189a7f142fd |
| principles/p03-relativity.json | f5e625208b16d5df4db00b96ce2f2872674b127a38e3ed405b00cf974926c76f | 559f64fc89ebbff7aa790e6f57ef9f6b2e5fb7d00c6da770f759c27f3dc911c9 |
| principles/p04-duality.json | 3f8addcd793bf753eefbbb35592dff2cf0a177b171aabd3c64420459a6deb03c | c683568e40f72f6bca6503c6a48cf884fd65f3a767463ddba3b2166706ed2fd8 |
| principles/p05-emergence.json | c445324d7b4f19a6739e268133e2a9e52de4f4fa8d74ba5c8411417ec72c72f1 | 3dc33cf3c5127a815eed62c7d4a51560d9dfd32efd52948e56c0ede17359fa04 |
| principles/p06-resonance.json | 30f5f48ffd38e3ba2abacbbdd8fe3545a5bf47a4ade77972a651b8afe00f9494 | 5e88067350f0eb0789af7425755fcd374871b2052a016bd06072d8de10e82c30 |
| principles/p09-proportion.json | 3a0afea03f2a57a6a88da9040903321e432891d6315c3d5becf98aecdc208a46 | 1a9f518b39871fa53a66408557e15de9334c584c95411e1b2d896cf7824e5f5c |
| principles/p10-uncertainty.json | d1d5459bb51b4c78395e849f39ed611b613eb7f292c4f83465258f7cf1be3498 | 9abaa8c3a73b104a8e86f324d94b6c938a6df644da9d21a5d8efcf3519f2866a |
| principles/p11-transformation.json | d11d2a6f4d67292e17e8106aa9827592b01ad06660804f7fb02ce883953b178b | 26bb2783033cf3d7503bb36ce6b322cf210833814013d6c624ae0b9b44067319 |
| principles/p12-unity.json | 7ae20f86fb30f50fcd9f3a0f9f1c689d34b4f58e30e9361b0218d370214b9791 | be719571deb9c5c0325133d2d0e1a420e6c7e651b9e3c9ec83283534ab3180a1 |

What is wrong with this order? “Does the rate form lead to it?” presumes a direction of inference. Ask whether it is equivalent, follows with stated data, supplies an independent model, or does not apply. A derivative can lose a constant and a symmetry can permit many dynamics.
