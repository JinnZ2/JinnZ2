<!--
BT-2 · blind test of the one-basket picture · return from Indus
provenance  model: Indus; run 2026-12-12; delivered by the owner as an uploaded file; filed 2026-12-12 11:54 CST by
            Claude (claude-opus-5-5, self-report)
prompt      BT-2_prompt.md in this folder; identical to BT-1_prompt.md except the model name in its
            title line
verbatim    everything below the closing of this comment is Indus's return, byte for byte. No redaction
            was needed. Every tag (DERIVED / ASSUMED / VOID) is Indus's own.
status      Indus's claims are Indus's. Literature in Indus section 7 (Densmore 1928, Smith 1932, Reagan
            1928, Vennum 1988, Thayer 2006, Rosato et al. 1987, Mobius et al. 2001) and every quotation
            in it are UNCHECKED by Claude; none is marked FOUND. Checks and comparison live in
            GAP_MAP_2026-12-10.md amendment A7i.
-->

# The gathering basket, from mechanics

**Blind test — physics first, text last.** Everything in §1–§6 is built from mechanics, material properties and measurable quantities. §7 is the only place literature appears.

**Tags.** **DERIVED** = computed from physics with the steps shown. **ASSUMED** = an input value I chose, stated with a unit; change it and the arithmetic moves, the conclusion usually does not. **VOID** = cannot be derived from what is given.

**On precision.** These are order-of-magnitude engineering estimates, not measurements. Almost every number carries a factor of 2–3. The *inequalities* are robust — a 6 mm gap against a 2 mm seed is not a close call, and a 6 g acorn against a 1.5 N berry is not a close call. Where a result depends on the second digit, I say so.

---

## 1. Particles and the weave

### 1.1 Item sizes

Size is given as the two extremes a particle presents to a hole. The second column is what governs retention — see §1.3.

| Item | Longest dimension (mm) | Smallest cross-section (mm) | Form | Tag |
|---|---|---|---|---|
| Bulrush achene (*Schoenoplectus acutus*) | 2.0–3.0 | 1.5–2.0 | lens-shaped nutlet | ASSUMED |
| Dock achene (*Rumex crispus/obtusifolius*) | 4.5–6.5 (with 3 papery wings) | 2.5–3.5 (nut body) | winged triangle | ASSUMED |
| Wild rice grain (*Zizania palustris*) | 10–20 | 1.8–2.5 | long slender caryopsis | ASSUMED |
| Acorn (*Quercus macrocarpa / rubra*) | 15–30 | 12–25 | rigid ovoid, cap attached | ASSUMED |
| Milkweed pod (*Asclepias syriaca*) | 80–120 (follicle) | 15–25 (follicle dia.) | hollow dry follicle | ASSUMED |
| Milkweed seed + coma | 20–30 (coma) | 5–7 (seed body) | parachute | ASSUMED |
| Old man's beard (*Usnea*) | 20–100 (tuft) | 0.5–1.2 (branch dia.) | branching filament | ASSUMED |
| Berries (chokecherry / cranberry / blackberry) | 6–20 | 6–20 | soft, fluid-filled | ASSUMED |
| Sumac head (*Rhus typhina*) | 80–150 (head) | 3.0–4.5 (single drupe) | dense conical drupe cluster | ASSUMED |
| Dandelion root (*Taraxacum*) | 100–250 | 8–20 | tapering taproot | ASSUMED |
| Burdock root (*Arctium lappa*) | 200–500 | 20–40 | straight taproot | ASSUMED |

### 1.2 The weave

Split-ash or willow splint baskets, as made across the Great Lakes and Upper Midwest, run splint width 3–6 mm with interstice 3–10 mm. A coarse open gathering basket sits at the top of that: **gap 5–8 mm**, open area fraction 35–45%. **ASSUMED** (I have no measured basket in front of me; VOID on any specific historical basket).

### 1.3 What falls through

The governing rule is not "smallest dimension" — it is **the smallest dimension that the particle cannot present to the hole while bridging it**. A woven splint basket gives roughly square interstices of side *g*.

- A particle passes if it can present a cross-section smaller than *g* in **both** directions simultaneously.
- A long thin particle (rice, 2 mm × 15 mm) bridges any square hole narrower than 15 mm. It can only pass a **slot** ≥ 2.5 mm wide and ≥ 15 mm long. A woven basket has no such slot. **DERIVED.**

With *g* = 6 mm:

| Item | Passes? | Why |
|---|---|---|
| Bulrush achene | **Yes, freely** | 1.5–2 mm in every direction; 1/3 of the gap |
| Dock achene | **Yes**, once de-winged | nut 2.5–3.5 mm; wings bridge until they flex or tear |
| Sumac drupe (loose) | **Yes** | 3–4.5 mm, round |
| Milkweed seed | Marginal | 5–7 mm body vs 6 mm gap — bridges, but a 7 mm gap passes it |
| Berries | Marginal to no | 6–20 mm; a 6 mm chokecherry bridges but wedges and pops through under vibration |
| Wild rice | **No** | 15 mm long — bridges every square hole |
| Acorns, roots, pods, sumac heads | **No** | far larger than *g* |

**DERIVED:** the basket is a classifier with a cut at *g* ≈ 6 mm, and the entire fine-seed fraction — bulrush, dock, loose sumac — sits *below* the cut. Those three are exactly the items that are hardest to pick up again once dropped.

### 1.4 The gait as a shaking table

Cadence 1.5–2 steps/s. **ASSUMED:** cadence 1.75 Hz, vertical centre-of-mass amplitude *A* = 25 mm.

Sustained shaking strength:

$$\Gamma = \frac{A(2\pi f)^2}{g} = \frac{0.025 \times (2\pi \times 1.75)^2}{9.81} = 0.31$$

Heel strike adds a transient of 0.5–1.0 g lasting 10–30 ms at 8–15 Hz. **ASSUMED.** Peak Γ at heel strike = **1.2–1.8**.

**DERIVED:** Γ > 1 is the threshold at which a granular bed fluidises and segregates freely. The walking *cycle* (Γ = 0.31) does not. The **heel strike** does. So the load is not gently jostled — it is tapped, twice a second, at a strength that fully mobilises the bed.

Over one hour: 1.75 × 3600 = **6,300 taps**, of which 6,300 are at Γ > 1.

### 1.5 What segregates

Two mechanisms, both active:

1. **Void filling** (the Brazil-nut effect proper). During the expansion phase all particles rise; during compaction a large particle is less likely than a small one to find a void beneath it, so it ratchets upward. Strength increases steeply with the size ratio *D/d*. Here *D/d* = 20 mm acorn / 2 mm achene = **10**, which is in the strongly segregating regime.
2. **Wall-driven convection.** Up the centre, down at the walls. Large items are carried up and then trapped at the wall; small items are swept down the return flow and into the base.

**DERIVED — the load stratifies in the wrong direction:**

- **Up and out:** acorns, burdock and dandelion roots, milkweed pods, whole sumac heads. All the items you can see and recover.
- **Down:** bulrush, dock, loose sumac drupe, and any milkweed seed that has shed its coma. All the items that then sit against the open weave at the base.

The reverse Brazil-nut effect is *not* expected here: it needs a shallow bed and a small size ratio, or a strong granular-gas regime. Neither applies. **DERIVED.**

### 1.6 Where the small seeds are after an hour

**ASSUMED:** a 2 mm achene sitting on a 6 mm weave must be within (g − d)/2 = 2 mm of an interstice centre and have a void beneath it, in the compaction phase. The fraction of floor area satisfying the geometric condition is roughly the open-area fraction, 0.40. The probability that a given tap completes the passage — correct position, void beneath, downward relative motion — I take as **1 × 10⁻³ per tap**. **ASSUMED.**

Expected loss over *N* taps:

$$P_{\text{lost}} = 1 - (1 - p)^N = 1 - e^{-pN}$$

At p = 10⁻³, N = 6,300: pN = 6.3, so **P = 99.8%**.
At p = 10⁻⁴ (a stickier, finer weave): pN = 0.63, **P = 47%**.

**DERIVED:** an open 6 mm weave loses **50–99% of the sub-4 mm seed fraction in one hour of walking.** The design fails on its smallest class by one to two orders of magnitude. Nothing else in this document is that decisive.

**The two failure modes are sequential, and this matters.** The sieve loss needs dry, free-flowing fines. Within the first 10–20 minutes the crushed berries of §2 deliver juice, and wet fines become cohesive — cohesion *suppresses* segregation, so the bed stops classifying and the remaining fines stick where they are. **DERIVED.** So the window in which the basket behaves as a sieve is roughly the first 10 minutes of a 4-hour walk; after that it behaves as a glued box with the wrong contents in it. Both are bad, and the transition happens before you are out of the first wetland.

---

## 2. Load and crushing

### 2.1 Bulk density and crush strength

| Item | Bulk density (kg/m³) | Unit mass | Force to fail one unit (N) | What fails | Tag |
|---|---|---|---|---|---|
| Bulrush achene | 400 | 0.4 mg | 2 | pericarp splits | ASSUMED |
| Dock achene | 250 (winged, high void) | 0.8 mg | 1.5 | wing tears off, nut survives | ASSUMED |
| Wild rice | 550 | 25 mg | 30 | silica hull resists | ASSUMED |
| Acorn | 650 | 4–8 g | 250 (shell); 5 (radicle) | shell intact, germ killed | ASSUMED |
| Milkweed pod | 70 | 6–12 g | 6 | wall splits, floss released | ASSUMED |
| Old man's beard | 60 dry / 120 wet | 0.2 g/tuft | 0.2 | fragments | ASSUMED |
| Berries | 620 | 0.3–1.5 g | 1.5–3 (soft), 15 (cranberry) | skin ruptures | ASSUMED |
| Sumac head | 180 | 8 mg/drupe | 1 (drupe), 40 (head axis) | drupes strip off | ASSUMED |
| Dandelion root | 950 fresh | 15–40 g | 40 bruise / 80 snap | crown snaps | ASSUMED |
| Burdock root | 1000 fresh | 60–200 g | 150 axial / 20 bending | snaps, bruises | ASSUMED |

### 2.2 Static load — the red herring

**ASSUMED:** 10 L basket, 8 kg fill, floor 200 × 150 mm = 0.030 m².

$$p = \frac{mg}{A} = \frac{8 \times 9.81}{0.030} = 2.6\ \text{kPa}$$

Worst case is not bulk pressure but a point contact: an acorn (6 g) resting on one berry transmits 0.059 N against a 1.5 N burst strength — a **factor 25 margin**. A 150 g burdock root bridged across two acorns puts 0.74 N through each contact — still under 1.5 N, but only just.

**DERIVED: static load crushes nothing. 2.6 kPa is one to two orders below every item's strength except at the very worst point contact, where it is marginal.** "The weight of the load squashed the berries" is false. The load's *weight* is irrelevant; the load's *hardness contrast* is everything.

### 2.3 Shock load — the real mechanism

Each of the 6,300 taps is a free-fall event. **ASSUMED:** void fraction ~0.5, so free travel inside the basket h = 10 mm.

$$v = \sqrt{2gh} = \sqrt{2 \times 9.81 \times 0.010} = 0.44\ \text{m/s}$$

Impact energy, then mean force over a deformation δ:

| Impacting body | m | KE = ½mv² | Contact | δ | Mean force | Peak (~2×) | Fails |
|---|---|---|---|---|---|---|---|
| Acorn | 6 g | 5.9 × 10⁻⁴ J | 1 mm radius tip | 0.2 mm | 2.9 N | **6 N** | berries (1.5–3 N) |
| Burdock root | 150 g | 1.5 × 10⁻² J | 1 mm² edge | 0.3 mm | 49 N | **100 N** | berries, milkweed pods (6 N), seed coats (1.5–2 N), bruises roots |
| Wild rice grain | 25 mg | 2.5 × 10⁻⁶ J | flat | 0.05 mm | 0.05 N | 0.1 N | nothing (hull 30 N) |
| Acorn | 6 g | 5.9 × 10⁻⁴ J | on acorn | 0.02 mm | 30 N | 60 N | nothing (shell 250 N) |

**DERIVED:** the burdock root's edge contact is **49 MPa local** — enough to rupture a berry, split a milkweed pod and crack an achene. Every berry in the basket experiences 6,300 such events per hour. Failure is certain within the first ~100.

**DERIVED: acorns are not cargo. They are the pestle.** Their shell (250 N) is 5× stronger than anything the gait can generate, so they survive intact while everything softer under them is milled. The failure is driven by *hardness contrast*, not by mass: an acorn is 1/25 the mass of a burdock root and does a fifth of the damage.

### 2.4 Juice, and where it goes

**ASSUMED:** 0.5 kg of berries in the load; 85% water; 80% of the water releasable on rupture.

$$m_{\text{juice}} = 0.5 \times 0.85 \times 0.8 = 0.34\ \text{kg} \approx 340\ \text{mL}$$

At a lighter haul of 0.2 kg berries: **136 mL**. Range to carry forward: **150–350 mL**.

**Gravity:** drains to the bottom 10–20% of the basket in seconds to a minute. It lands on the fines that §1 packed against the base.

**Capillary wicking** into dry seed, Lucas–Washburn:

$$L = \sqrt{\frac{\gamma\, r \cos\theta}{2\eta}\, t}$$

γ = 0.072 N/m, θ = 0 (fully wetting), r = 5 µm effective pore radius of a seed coat, η = 1.5 × 10⁻³ Pa·s. **ASSUMED.**

$$\frac{\gamma r}{2\eta} = \frac{0.072 \times 5\times10^{-6}}{3\times10^{-3}} = 1.2\times10^{-4}\ \text{m}^2/\text{s}$$

| t | Front position L |
|---|---|
| 1 s | 11 mm |
| 60 s | 85 mm |
| 3600 s | 0.66 m |

**DERIVED: the liquid front crosses any basket-scale distance in under a minute.** Wicking is not a rate-limiting process — it is effectively instantaneous. The 1.75 Hz agitation is a peristaltic pump on top of it.

**DERIVED: within 1–5 minutes of the first burst berry, juice is distributed through the whole 10 L load.** The wettest material is the fines at the base: smallest, most valuable, most perishable.

---

## 3. Moisture and chemistry

### 3.1 Water budget

**ASSUMED** load composition (the yield used in §6):

| Fraction | Mass (kg) | Water fraction | Water (kg) |
|---|---|---|---|
| Roots (burdock + dandelion) | 1.5 | 0.75 | 1.13 |
| Acorns | 2.0 | 0.45 | 0.90 |
| Berries | 0.5 | 0.85 | 0.43 |
| Wild rice | 0.5 | 0.20 | 0.10 |
| Fine seed (bulrush, dock, sumac) | 0.3 | 0.12 | 0.04 |
| Milkweed pods, lichen | 0.6 | 0.30 | 0.18 |
| **Total** | **5.4** | — | **2.78 (51%)** |

Note that **acorns arrive at 45% moisture.** They are a water source, not a dry buffer. A freshly gathered acorn is living tissue.

### 3.2 Does the dry seed absorb the juice? No.

**ASSUMED:** 0.3 kg fine seed at 12% moisture → 0.264 kg dry matter. Sorption capacity at a_w 0.9 is ~22 g water per 100 g dry matter → **0.058 kg**.

Free juice available: **0.34 kg**.

$$\frac{0.34}{0.058} = 5.9$$

**DERIVED: the free juice exceeds the sorption capacity of the entire dry-seed fraction by about 6×.** The seed cannot absorb it. The liquid pools in the base, and the load equilibrates to a **common a_w of 0.95–0.97** rather than staying a dry island inside a wet matrix. Add the root exudate and the acorn surface water and the whole basket is one continuous aqueous phase within an hour.

### 3.3 Mould onset at fall temperatures

**ASSUMED:** 10–15 °C during the walk; a_w 0.96.

| Organism class | Minimum a_w | Lag at 10 °C | Doubling time at 10 °C |
|---|---|---|---|
| Bacteria | 0.90 | 6–12 h | 8–24 h |
| *Botrytis*, *Cladosporium* (cold-active) | 0.88 | 24–48 h | 12–24 h |
| *Penicillium*, *Aspergillus* | 0.78–0.83 | 48–96 h | 12–24 h |

Over a 6–10 h walk: **at most 1 doubling.** No visible mould on the walk. **DERIVED.**

But: at a_w 0.96 and 18–22 °C indoors, *Botrytis* and *Penicillium* reach a visible lawn in **2–4 days**, and bacterial slime and off-odour appear in **12–24 h**. **DERIVED.**

**DERIVED — this is the real damage, and it is not what the question expects:** the walk does not rot the food. It **converts a shelf-stable load into a perishable one**. Dry achenes and parched rice at a_w 0.6 store for 6–12 months. The same material at a_w 0.96 stores for 3 days. The basket does not destroy the yield; it destroys the yield's *storage life*, which for a forager covering many routes before the seeds fall is the same thing.

### 3.4 Tannin transfer

**ASSUMED:** acorn cap + shell = 25% of acorn mass; 8% tannin by dry mass.

Per acorn (6 g): 1.5 g shell/cap × 0.08 = **0.12 g tannin**.
2 kg of acorns (≈ 333 acorns): **40 g tannin**.

Tannins are water-soluble polyphenols; they leach into a wet film at 1–10 mg cm⁻² h⁻¹. With 300 mL of aqueous phase and 40 g available, the film saturates at **5–15% w/v**. **DERIVED.**

Consequence: the wild rice and bulrush seed, which need no leaching, now carry an astringent tannin load. Wild rice in particular must be parched and eaten without leaching — you have added a process step that the rice did not require, and you cannot remove the tannin without also removing the rice's own colour and some of its flavour.

### 3.5 Burdock mucilage — the worst single agent

**ASSUMED:** burdock root is 12–20% inulin and 1–3% mucilage (a glucomannan-type polysaccharide). A 150 g root yields **1.5–4.5 g mucilage**.

A 1% solution runs at 50–200 mPa·s; on a surface it forms a gel skin as it dries. **ASSUMED.**

**DERIVED:** this is a **binder**. It converts a free-flowing granular material into a consolidated composite. Every separation method in §5 depends on particles behaving as independent particles. Mucilage removes that assumption. It is the single most damaging item in the load — not because it is lost, but because it takes the rest of the load with it.

### 3.6 What is degraded before home

Ranked by severity:

| Rank | Item | What happens | Recoverable? |
|---|---|---|---|
| 1 | **Milkweed pods** | Burst under acorn/root impact (6 N), floss released into the whole load | No — and it takes ~10⁴ seeds with it (§4) |
| 2 | **Old man's beard** | Crushed, wetted; usnic acid and volatiles dissolve into the aqueous film; tuft structure collapses | No — seasoning ruined |
| 3 | **Dock, bulrush, sumac** | Tannin-stained, at a_w 0.96, mucilage-clumped | Partly — needs drying + hand-picking |
| 4 | **Berries** | Crushed, oxidised, 30–50% of juice lost to the load | Mostly — they were to be processed anyway |
| 5 | **Dandelion roots** | Crown snaps at 80 N; latex bleeds onto neighbours (sticky, bitter) | Partly |
| 6 | **Burdock root** | Bruised, mucilage bled out | Partly — loses the mucilage that made it worth having |
| 7 | **Wild rice** | Hull protects; survives, but coated in tannin and juice | Yes |
| 8 | **Acorns** | Physically undamaged | Yes — they are the damage agent, not the victim |

---

## 4. Entanglement

### 4.1 How much fibre one gram of milkweed floss is

**ASSUMED:** one seed's coma = 130 filaments, each 25 mm long, 8 µm diameter, hollow (~50% lumen).

Filament length per seed: 130 × 0.025 = **3.25 m**.
Filament volume: π(4 × 10⁻⁶)² × 0.025 × 130 = 1.6 × 10⁻¹⁰ m³.
Coma mass at 1500 kg/m³: **0.25 mg**. (Linear density 0.08 mg/m ≈ 0.8 dtex — consistent with real milkweed floss at ~1 dtex. The assumption checks out against a known textile number.)

Per gram of floss: 1/0.25 mg = 4,000 seeds' worth of coma → 4,000 × 3.25 m =

$$\boxed{13{,}000\ \text{m} \approx 13\ \text{km of 8 µm filament per gram}}$$

**DERIVED.**

### 4.2 The network

**ASSUMED:** loose hand-fluffed floss bulk density 10 kg/m³. One gram occupies 100 cm³.

Filament length density: 13,000 m / 1 × 10⁻⁴ m³ = **1.3 × 10⁸ m/m³**.

Random-fibre-network mean intercept (pore size): λ = 4V/S, with S = 2πaL = 2π × 4 × 10⁻⁶ × 13,000 = 0.327 m².

$$\lambda = \frac{4 \times 10^{-4}}{0.327} = 1.2\ \text{mm}$$

**DERIVED: the pore size of fluffed milkweed floss is ~1.2 mm — smaller than a bulrush achene (2 mm) and much smaller than a dock achene (3.5 mm).** Every fine seed is *larger than the holes in the net.* This is not a filter that occasionally catches seed; it is a net with a mesh coarser than nothing you are carrying.

### 4.3 Capture force

Number of filaments crossing a plane of the seed's projected area (orientation-averaged, factor ½):

$$N = \frac{\rho_L A_s}{2} = \frac{1.3\times10^8 \times \pi(10^{-3})^2}{2} = 204$$

Adhesion per filament contact on a waxy achene: **ASSUMED** 50 nN (van der Waals + capillary at 60% RH).

$$F_{\text{adhesion}} = 204 \times 50\ \text{nN} = 10.2\ \mu\text{N}$$
$$F_{\text{weight}} = 0.4\ \text{mg} \times 9.81 = 3.9\ \mu\text{N}$$

Ratio **2.6** dry — held, but marginally, and a Γ = 1.5 tap can shake it out. Add the capillary bridges from §2.4 juice, and adhesion rises 10–100×: **26–260× weight.** The seed is locked. **DERIVED.**

### 4.4 Seeds per gram

Two limits; the geometric one binds first.

**Geometric.** 1 g of fluff = 100 cm³. At 40% seed volume fraction (a saturated composite), 40 cm³ of seed. A 2 mm sphere is 4.19 × 10⁻³ cm³.

$$\frac{40}{4.19\times10^{-3}} = 9{,}500\ \text{seeds}$$

Mass: 9,500 × 0.4 mg = **3.8 g of seed per gram of floss.**

**Adhesive.** 204 contacts per seed; a 25 mm filament can wrap ~2 seeds → 13,000 m / 0.0125 m = 1 × 10⁶ seeds. Non-binding.

**DERIVED: ~10⁴ seeds bound per gram of milkweed floss, i.e. ~4 g of fine seed per gram of floss.**

Scale it: one pod = 100–200 seeds and 25–50 mg of floss; **one pod binds ~1,000 seeds.** Twenty pods, if they burst, bind **~20,000 seeds** — which is the entire fine fraction of the basket. **DERIVED.**

### 4.5 Old man's beard

100× coarser filaments (0.5–1.2 mm vs 8 µm). **ASSUMED:** bulk density 80 kg/m³.

Filament length per gram: volume 1 × 10⁻⁶ m³ / cross-section π(5 × 10⁻⁴)² = 7.85 × 10⁻⁷ m² → **1.27 m**.
Surface S = 2π × 5 × 10⁻⁴ × 1.27 = 4.0 × 10⁻³ m².
Volume occupied: 1/80 kg/m³ = 1.25 × 10⁻⁵ m³.

$$\lambda = \frac{4 \times 1.25\times10^{-5}}{4.0\times10^{-3}} = 12.5\ \text{mm}$$

**DERIVED: the Usnea pore size is 12.5 mm. A 2 mm seed passes through the mesh freely.** Usnea does not filter; it only *hooks*, via its isidia (0.05–0.2 mm spinules). Capture is therefore an order of magnitude lower: **10²–10³ seeds per gram**, and what it catches, it catches in **clumps of hundreds**, bound to a stiff scaffold that will not be sieved apart.

### 4.6 The answer

**DERIVED:** in a basket carrying 60 mg of floss (20 pods) and 20 g of Usnea, fine-seed capture is:

| Binder | Mass | Seeds bound |
|---|---|---|
| Milkweed floss | 0.06 g | ~600 (rising to ~20,000 if the pods all burst and the floss disperses) |
| Old man's beard | 20 g | 2,000–20,000 |
| **Total** | — | **1,000–20,000** |

Against a fine-seed inventory of 20,000–60,000, that is **5–50% of the small-seed fraction**, in clumps of 50–500 seeds, bound into a composite of floss + seed + Usnea + berry pulp that **no sieve can undo**. A 5 mm clump has the terminal velocity of the clump, not of the seed (§5).

---

## 5. Separation cost

### 5.1 Terminal velocities

$$v_t = \sqrt{\frac{2mg}{\rho_{\text{air}} C_d A}}$$

ρ_air = 1.2 kg/m³, C_d = 0.6 (irregular rough body). **ASSUMED.**

| Item | m | Projected A | v_t (m/s) |
|---|---|---|---|
| Milkweed seed + coma | 0.5 mg | 4 × 10⁻⁴ m² (parachute) | **0.3** |
| Dock achene (winged) | 0.8 mg | 1.96 × 10⁻⁵ m² | **1.05** |
| Bulrush achene | 0.4 mg | 3.14 × 10⁻⁶ m² | **1.86** |
| Old man's beard tuft | 0.2 g | large, high drag | **1.5–2.5** |
| Wild rice (broadside) | 25 mg | 3.75 × 10⁻⁵ m² | **4.26** |
| Sumac drupe | 8 mg | 9.62 × 10⁻⁶ m² | **4.76** |
| Wild rice (edge-on) | 25 mg | 5.0 × 10⁻⁶ m² | **11.7** |
| Berry (10 mm) | 0.5 g | 7.85 × 10⁻⁵ m² | **13.2** |
| Acorn (20 mm) | 6 g | 3.14 × 10⁻⁴ m² | **22.8** |
| Roots | > 50 g | — | > 20 |

**DERIVED — winnowing gives four bands, and each band is a failure:**

| Band | v_t | Contents | Separable? |
|---|---|---|---|
| A | < 0.5 | floss, chaff, dust | yes — trivially |
| B | 1.0–2.5 | dock, bulrush, Usnea, dandelion seed | **no** — the three things you most need apart |
| C | 4–5 | sumac drupe, wild rice broadside | **no** |
| D | 11–23 | rice edge-on, berries, acorns, roots | only by hand |

And **wild rice appears in both band C and band D.** An elongated body has no single terminal velocity — it tumbles, so it is 4.3 m/s one moment and 11.7 m/s the next. **DERIVED: wild rice cannot be winnowed reliably at all**, which is a genuinely counter-intuitive result given how central winnowing is to the documented rice process (§7) — the resolution is that the traditional process winnows *parched, hulled* rice against *chaff*, which is a 20:1 density ratio, not rice against dock seed, which is a 1.2:1 ratio.

Also: a ±30% variation in a natural breeze (normal over minutes in a forest) blurs bands B and C — 1.05 vs 1.86 is only a 1.75× gap. **DERIVED.**

And the fatal one: **a mucilage-cemented clump has the terminal velocity of the clump.** Winnowing classifies clumps, not kinds. Once §3.5 has acted, winnowing is not merely imprecise — it is void.

### 5.2 Sieving

- **Round holes** pass only items whose *largest* dimension is below the hole. A 2.5 mm round sieve passes bulrush (2–3 mm) marginally and blocks rice (15 mm) entirely. A 2.0 mm round sieve passes nothing worth having.
- **Slotted sieves** (2.5 × 12 mm) pass rice end-on and pass bulrush freely. **Rice and bulrush land in the same fraction.** No slot separates them.
- **Dock's wings bridge every hole below 6 mm.** Dock must be de-winged first, by rubbing — 0.5–1 h per 100 g.
- **Clumps of 5 mm behave as 5 mm particles.** Same failure as winnowing.

**DERIVED: sieving separates coarse from fine (roots/acorns/pods from seed) and nothing finer than that.** It is one useful step out of the four needed.

### 5.3 Flotation

| Item | Density (kg/m³) | Class |
|---|---|---|
| Old man's beard | 60–120 (trapped air) | float |
| Bulrush achene | 450 | float |
| Sumac drupe | 480 | float |
| Dock achene | 500 | float |
| Milkweed seed | 500 | float |
| Acorn | 850–1050 | sink |
| Wild rice | 950–1100 | marginal |
| Berries | 950–1050 | sink |
| Roots | 1000–1050 | sink |

**DERIVED: two classes only.** Flotation separates float from sink and stops. It cannot split bulrush from dock from sumac from lichen — all four float. It costs 1–2 kg of carried water and 2–6 h of drying afterwards. It also wets the seed you are trying to keep dry (marginal gain: it does leach some tannin).

### 5.4 Hand-picking

The only method that separates bulrush from dock, and seed from floss. **ASSUMED:** 1–2 seeds/s on a tray with a dry fingertip for clean seed; 0.2–0.5/s for mucilage-sticky seed. Take 0.4/s.

20,000 fine seeds / 0.4 s⁻¹ = **13.9 h.**

### 5.5 The verdict

**Gathering.** **ASSUMED:** 4 miles at 3 mph = 1.3 h walking; 5.4 kg across 10 species at 0.5–1.5 kg/h effective = 4–8 h collecting. **Total 5.5–9.5 person-hours.**

**Separation.**

| Step | Hours |
|---|---|
| Rough hand sort (roots/acorns/pods out) | 0.3–0.5 |
| Sieving, 2 passes | 0.5–1 |
| Winnowing, 3 passes | 0.5–1 (VOID if mucilage-bound) |
| Flotation + drying (0.5 kg seed) | 3–7 |
| De-winging dock | 0.5–1 |
| Hand-picking the residual | 4–14 |
| **Total** | **9–24** |

**DERIVED: separation costs 1.5–4× the gathering time.**

That is the quantitative verdict on the one-basket design: you spend more time undoing the mixing than you spent creating the yield. It is not a design that needs improving — it is a design that loses money at the first step.

**The counterfactual.** Keep four fractions separate from the moment of picking and separation collapses to **1.5–3 h** (mostly drying plus one winnow). The design change is worth **7–20 person-hours per trip** — more than the entire gathering time. There is no other intervention in this analysis with that ratio.

---

## 6. Carry budget

### 6.1 Masses

| Item | kg | Tag |
|---|---|---|
| Infant (6–12 months) | 8.5 | ASSUMED |
| Sling / cradleboard | 0.6 | ASSUMED |
| 10 L splint basket | 1.0 | ASSUMED |
| Digging stick (hardwood, 45 cm) | 0.35 | ASSUMED |
| Root knife | 0.15 | ASSUMED |
| Water, 1.5 L | 1.5 | ASSUMED |
| Cordage, spare bag | 0.15 | ASSUMED |
| **Yield** (roots 1.5, acorns 2.0, rice 0.5, berries 0.5, fine seed 0.3, pods+lichen 0.6) | **5.4** | ASSUMED |
| **Total** | **17.6** | DERIVED |

**DERIVED:** 17.6 kg on a 60 kg adult is **29% of body mass**. Back-carried load above ~25–30% forces a gait change and a steep rise in metabolic cost; at 29% the walk costs **+20–25%** more than unloaded, and there is **no headroom** — any further yield forces a second trip.

**Note what this table says.** The infant is 52% of the carried mass and 0% of the yield. The entire container argument is a dispute over the other 48%. And within that 48%, the container itself is 1.0 kg against 5.4 kg of yield — **18% of the non-infant load is dead weight.**

### 6.2 Designs, and what each costs

| | Design | Container mass | Loss | Separation | Verdict |
|---|---|---|---|---|---|
| **D1** | One open 10 L basket (the test case) | 1.0 kg | 35–50% of fine seed; 25–40% of berries; all floss value; storage life 3 d not 6 months | 9–24 h | **Net negative.** Effective yield 5.4 → ~3.6 kg |
| **D2** | D1 + fine liner (1.5 mm weave or birch bark, 3 L) | +0.35 kg | fine-seed loss 35% → <5% | 5–10 h | Highest-value 350 g in the system |
| **D3** | Three nested compartments: coarse 12 mm (roots/acorns/pods), medium 3 mm (berries), fine 1.5 mm (seed), 8 L total | 1.4 kg | berry loss 40% → 5%; juice → 0; entanglement → 0 | 2–4 h | Removes the hardness contrast — the §2.3 mechanism cannot run |
| **D4** | D3 + rigid lids | +0.2 kg | → 0; sieve loss → 0 | 2–4 h | **The lid is worth more than any other gram** |
| **D5** | D4 on a tumpline / rigid frame with hip belt | 0 | 0 | 0 | −15% metabolic cost, no mass change |
| **D6** | Two trips instead of one | — | — | — | +1.3 h walking; saves 2–5 kg spoilage and 4–8 h separation |

**Why the lid is the key gram — DERIVED.** The crushing energy in §2.3 scales with free-fall height *h*. A closed, filled box reduces *h* from 10 mm to ~1 mm, cutting impact energy **10×**: the 49 N burdock-root edge impact becomes ~5 N, which is **below the 6 N milkweed pod threshold and below the berry burst strength.** The lid also raises bed confinement, which suppresses the convection roll of §1.5, and it closes the classifier, ending the sieve loss of §1.6. One 200 g piece of wood disables three of the four failure mechanisms at once.

### 6.3 Optimum

**D4 + tumpline:** 1.6 kg of container for 8 L. Total carried **18.2 kg** vs D1's 17.6 kg — **+0.6 kg of container buys back ~1.8 kg of yield and 7–20 person-hours.**

**DERIVED answer to the question as asked:** the optimum is not *less container* or *more container*; it is **more containers, each smaller and closed.** Container mass is dead weight and should be minimised. Container **count** is what buys separation. Container **closure** is what buys yield. D1 fails because it has one container, open.

---

## 7. Only now, text

### 7.1 Where the "one basket, simple gathering" picture comes from

Four sources, in descending order of how much they deserve to be believed:

1. **Museum dioramas and children's books.** A single generic "gathering basket." This is a display convention, not a source. It has no citation because it has no claim.

2. **Popular foraging books**, where the basket is the icon of the activity. The best of them say the opposite of the trope. Samuel Thayer, *The Forager's Harvest* (2006), recommends *various containers for different edibles* — baskets and mesh bags for greens, "sturdy, sealed containers for berries and nuts that can bruise or become contaminated if left exposed" — and treats immediate processing after harvest as essential.

3. **Modern food-safety and best-practice guides**, which are unambiguous: "Bring several sizes of bags and containers to preserve types separately"; "collect berries in containers or baskets to avoid crushing them"; "prepare edible wild plants quickly upon returning... do not let harvested species sit unprocessed for long periods."

4. **The ethnographic record — which is emphatic, specific, and against the trope.** This is the strongest evidence and it is not close:
   - Frances Densmore, *Uses of Plants by the Chippewa Indians*, 44th Annual Report of the Bureau of American Ethnology (1928), describes **berry-gathering makuks of about a quart, with a loop of fibre so the basket could be hung from a woman's belt as she worked** — a small, walled, belt-hung vessel — alongside separate **storage makuks of 12 quarts or more** for carrying berries home, and separately again the largest class of birch-bark tray, reserved for **winnowing wild rice**.
   - Huron H. Smith, *Ethnobotany of the Ojibwe Indians* (1932): birch bark baskets "made for gathering and storing berries, maple sugar, dried fish, meat or any food" — differentiated by contents.
   - Albert B. Reagan, *Plants Used by the Bois Fort Chippewa (Ojibwa) Indians of Minnesota* (1928): bark used for "storage containers, sap dishes, rice baskets, buckets, trays and winnowing dishes" — **six named container classes** where the trope allows one.
   - Wild rice is not gathered at all in the trope's sense. It is a multi-vessel, multi-stage chain: canoe with a poler and a knocker, drying spread on canvas or mats, parching in a kettle, treading or jigging in a lined pit, and finally winnowing in a birch-bark tray. Thomas Vennum Jr., *Wild Rice and the Ojibway People* (1988), is the standard account of the technology.
   - And the ethnography states the §3.3 result in plain words: rice "must be dried as soon as it comes off the lake" to avoid mildew, and "left for two days the rice turned black."

5. **The physics literature that would underwrite this analysis exists and has never been applied to gathering containers.** Rosato, Strandburg, Prinz & Swendsen, "Why the Brazil nuts are on top," *Phys. Rev. Lett.* 58, 1038 (1987) — the void-filling mechanism. Möbius, Lauderdale, Nagel & Jaeger, "Size separation of granular particles," *Nature* 414, 270 (2001) — density and interstitial air in size segregation. Both are about vibrated beds of mixed particles. **Nobody has run a basket as a vibrated granular bed.** I found no source that computes a weave gap against seed size, a berry's burst force against an acorn's impact energy, or the entanglement capacity of milkweed floss.

### 7.2 Does any of it rest on a physical analysis like the above?

**No.** Not one source. The ethnographic accounts are descriptive and functional — "this makuk held a quart, hung from the belt" — and their rationale is stated in terms of use, not of sieve thresholds, terminal velocities, shock loads or water activity. Their design rules are **correct but empirically derived**, which is a different and slower kind of knowledge than a derivation.

**VOID:** I have no source measuring a historical basket's interstice, no measured burst strength for these species' fruits, and no measured mould lag times on these specific substrates. Those numbers in §1–§4 are engineering estimates tagged ASSUMED, and they carry a factor of 2–3.

### 7.3 Where the physics and the text disagree

| # | Claim | Physics | Text | Who is right |
|---|---|---|---|---|
| 1 | "One basket holds it all" | The open weave is a 6 mm classifier and the load is a shock mill; both destroy the yield (§1.6, §2.3) | Densmore, Smith, Reagan: many containers of specified sizes and contents | **Physics and ethnography agree with each other, and both disagree with the trope.** The trope has no defender. |
| 2 | Order of operations | Winnowing a wet, mucilage-bound load fails — clumps have the terminal velocity of the clump (§5.1) | Dry → parch → hull → winnow, in that order | **Text right.** The traditional sequence is mandatory, not stylistic. |
| 3 | "Berries can ride along with the dry seed" | One burst berry releases ~0.7 mL; 0.2 kg of berries releases ~150 mL, ~5× the sorption capacity of the dry seed (§3.2) | Thayer: sealed containers for berries; guides: separate containers | **Text right.** |
| 4 | Why the berry makuk is small and belt-hung | A small, walled, lapped-lid vessel held at the body is a low-acceleration, high-confinement vessel — it suppresses §1.5 and §2.3 | Densmore describes it as a convenience | **Physics adds a reason the text does not give.** The ethnography gets the physics right without stating it. |
| 5 | Why containers differ | Physics says container **count and closure** matter more than container **material** | Sources explain container choice mainly by material availability — birch bark where birch grows | **Genuine disagreement, and I cannot settle it.** The claim in 5 is DERIVED here and untested against any real forager's practice. |

The honest summary: the trope is wrong, the ethnography is right, and the ethnography is right for reasons it never states. That is what a physical analysis is for — it tells you *why* the design rules that people arrived at empirically are the ones that survive.
