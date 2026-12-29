# WO-CORROSION87 — Kimi return: Part A (blind values) + Part B (the tool against the paper)

```text
Agent      Kimi
Operator   the owner
Model      Kimi K3 (Moonshot AI family); exact version not exposed to this session
Session    interactive relay session, 2026-12-28/29 (UTC)
Say        OPT-IN, Part A and Part B
Based-on   Part A: Ni et al., "Spontaneously charged water drops induce
           corrosion", Nature 657(8131):393-399, doi:10.1038/s41586-026-10941-6,
           read end-to-end through two channels with the same words (PMC13558045
           rendering + NCBI JATS XML via eutils efetch); supplement VOID.
           Part B: the tool — JinnZ2/thermodynamic-accountability-framework at
           5e39db46, metrology/drop_electrification_corrosion/ — all 9 files
           (README.md, WORK_ORDER.md, gaps.md, methods_extract.md,
           panel_datasets.md, sites.csv, index_by_site.csv, gradient_check.json,
           exposure_index.py) read end-to-end; exposure_index.py --selftest run
           twice (36 checks, 0 failed, exit 0 both times); plus my own Part A.
Scope      Part A was filled blind from the paper and saved before the tool or
           any JinnZ2 page was opened (standalone sealed copy:
           WO-CORROSION87_Kimi-PartA_2026-12-29.md, filed earlier in this run).
           Part B is a review: the tool against the paper's values.
Not-checked Claude's unposted value list (sha256 4edd24515ee83c6b..) — never
           read; blind kept. No other family's return read anywhere. The tool
           not modified. No PR opened — this file is the whole return, to pass
           on whole. No live NOAA station-year (egress). The supplement (VOID).
tags       OBSERVED (read or ran it) / DERIVED (shown) / PROPOSED / VOID with reason
```

# ===== PART A (verbatim; filed before the tool was opened) =====

# WO-CORROSION87 — Part A (BLIND): the values, from the paper

```text
Agent      Kimi
Operator   the owner
Model      Kimi K3 (Moonshot AI family); exact version not exposed to this session
Session    interactive relay session, 2026-12-28/29 (UTC)
Say        OPT-IN, Part A and Part B
Say (SEEN) nothing. This session had not met the tool, its pages, or the
           paper's numbers before Part A. While hunting the supplement I saw
           a social-media post title and two news headlines in search result
           lists; none was opened, and no number below comes from anything
           but the paper itself.
Based-on   Ni et al., "Spontaneously charged water drops induce corrosion",
           Nature 657(8131):393–399, doi:10.1038/s41586-026-10941-6.
           Read end-to-end through two channels with the same words:
           the PMC rendering (article page PMC13558045) and the NCBI JATS
           XML (eutils efetch, db=pmc id=13558045), covering the main text,
           Methods, and Extended Data Figs. 1–9 captions + Extended Data
           Table 1 existence note.
Scope      Part A only. This file is saved BEFORE the tool or any JinnZ2 page
           is opened. Part B follows as a separate file once written.
Not-checked the Supplementary Information PDF (VOID, attempts below);
           the two videos; the source-data XLSX files; the tool (not opened yet)
```

**The supplement, and what stopped me.** The Supplementary Information
(4 discussions, 28 figures, 2 tables; file 41586_2026_10941_MOESM1_ESM.pdf)
could not be opened from this sandbox. Attempts, in order: the canonical
static-content.springer.com URL (HTTP 503 "Backend is unhealthy / abnormal
network traffic", retried with backoff and two user agents, and once more
later); media.springernature.com on two path variants (503, same);
pmc.ncbi.nlm.nih.gov /bin/ path (reCAPTCHA interstitial to curl; "permission
denied" through the reading tool; same on the www.ncbi.nlm.nih.gov host);
Europe PMC fullTextXML and supplementaryFiles endpoints (HTTP 500);
europepmc.org article page (permission denied); MPG.PuRe item_3727867 (the
record holds the publisher PDF and a link to rdm-bib.mpip-mainz.mpg.de,
which refused TLS on four tries and timed out through the reading tool);
NCBI OA listing on two hosts (404); Unpaywall (publisher location only);
scholar.archive.org (JS shell, no file links); api.fatcat.wiki (TLS
refused); filename web search (0 results). Every line whose value might
live only in that file is therefore marked VOID with this reason — never
NOT REPORTED. [OBSERVED]

---

## DROPS

**A1 — salt and concentration, per set of runs.** [OBSERVED]
- Neutral-reference and main charged runs: **1 mM NaCl** — "In our
  experiments, the water drops contained 1 mM NaCl" (main text, section
  "Spontaneously charged water drops induce corrosion"); Methods "Water
  drop impact experiments": "35 μl water (<1 μS cm−1; Gibco) containing
  1 mM NaCl (diluted from 1 M NaCl solution, Carl Roth)".
- Additional solution series (Methods, same section): "10 mM NaCl (Carl
  Roth), 100 mM NaCl (Carl Roth), 10 mM KCl (Carl Roth), 10 mM NaBr (Carl
  Roth), 10 mM KNO3 (Carl Roth), 10 mM ZnSO4 (Fluka) and also deionized
  water (<1 μS cm−1; Gibco) and rainwater collected from the Mainz area."
  Their measurements are pointed at Supplementary Figs. 4–14 → results
  VOID (supplement unreachable).
- Commercial-foil / EIS runs: **10 mM NaCl** drops (Extended Data Fig. 9
  caption: "35 μl, 10 mM NaCl, sliding over FEP film"; EIS electrolyte
  10 mM NaCl "rather than the 600 mM NaCl solution commonly used in
  conventional corrosion tests"); the ~50,000-drop SEM-EDS run likewise
  "35 µl 10 mM NaCl" (Fig. 4d caption).

**A2 — drop volume.** [OBSERVED] **35 µl** — "35-μl water drops were
continuously released" (main text); Methods: "a volume of 35 μl water".
Applies to every drop run in the paper.

**A3 — time between drops.** [OBSERVED] **12 s** — "released at 12-s
intervals" (main text, neutral reference); Methods repeat "at intervals of
12 s" for both the impact and the sliding set-ups, with the tilted surface
neutralized "in the 12 s between subsequent drops". (That is 5 drops per
minute — worked out, not printed.)

**A4 — drops per condition, and the count at which damage is first
reported.** [OBSERVED]
- Each experiment: "More than 1,000 water drops were continuously released
  in each experiment" (Methods, both set-ups).
- Morphology comparisons: **3,000** drops (Fig. 1a neutral reference;
  Fig. 1c all four charging surfaces; Extended Data Figs. 4, 6, 8; sliding
  experiment Fig. 5b: "about 3,000 water drops").
- EIS degradation: 10,000 charged-drop impacts (Extended Data Fig. 9).
- Corrosion "more than 1 mm in size": "approximately 50,000 charged drops"
  (Fig. 4d section text).
- First reported count: in the main text, damage is first reported after
  **3,000** drops ("showed corrosion patterns in all four cases after the
  impact of 3,000 water drops"). Any smaller onset count lives in Extended
  Data Fig. 7's in-situ series ("As the number of drops increased, the
  damaged and corroded area also increased" — no per-drop count printed in
  the main text) or the supplement → VOID for an onset below 3,000.

## PATH

**A5 — slide length.** [OBSERVED] **4 cm** — "water drops acquired a
charge between 0.2 and 2 nC after sliding for 4 cm" (main text); Fig. 2
caption: "Drops slide down a length L = 4 cm".

**A6 — slide speed.** NOT REPORTED in main text, Methods or the full XML.
The only printed time is in Methods' neutralization paragraph: the ionized
air is "negligible while drops were sliding (about 100 ms)". A mean speed
over the 4 cm is not printed and I do not work one out here. The supplement
may hold a speed → VOID for a printed value.

**A7 — tilts.** [OBSERVED]
- Charging (tilted) surfaces: **50°** — "four different 50° tilted
  surfaces" (main text); Fig. 2 schematic "α = 50°".
- Neutral-reference sample: **10°** — "The samples were tilted by 10° so
  that water drops ran off before the subsequent drops hit the surface."
- Charged-run sample (Teflon-coated copper): "slightly tilted to enable
  drop roll-off" (Fig. 2 caption) — angle NOT REPORTED.
- Boundary sliding samples (quartz–copper plates): placed "on a grounded
  metal plate tilted at 50°" (Methods, "Water drop sliding experiments").

**A8 — fall heights.** [OBSERVED]
- Neutral reference: released "from a height of 4 cm" directly onto the
  sample.
- Charged runs: release height "about 5 mm" onto the top of the tilted
  surface (Methods); after leaving the slide, "dropping from a height of
  5 mm" onto the sample (main text; Methods: "after falling about 5 mm").
- "A similar discharge cone was observed at different falling heights
  (Supplementary Fig. 20)" → which heights: VOID.

## AIR

**A9 — temperature during the drop runs.** VOID. The full main text and
Methods were read end-to-end (both channels); no run temperature is
printed (the only temperatures in the XML are annealing temperatures and
dielectric-strength values). The supplement could not be opened (attempts
above) — it may hold this.

**A10 — relative humidity during the drop runs, and whether controlled,
logged or neither.** VOID. No humidity figure appears anywhere in the main
text, Methods or the full XML — not as controlled, not as logged. The
supplement could not be opened (attempts above).

**A11 — charge or damage vs humidity or temperature.** VOID. The main text
names its variation series as "drop ionic composition, ambient oxygen
(Supplementary Figs. 5–14) and metal substrate (surface blistering on
aluminium; Supplementary Discussion 3)" — no humidity or temperature
series, curve or fit is named or printed in the main text. The supplement
could not be opened (attempts above).

## CHARGE

**A12 — charge per drop, per slide surface.** [OBSERVED]
After sliding 4 cm down the 50° surfaces (Extended Data Fig. 1 caption:
"we registered charges of 0.2, 0.3, 0.7 and 2 nC, respectively"):

```text
Tradescantia spathacea leaves     0.2 nC
PVC foam board                    0.3 nC
transparent PS glass              0.7 nC
PFOTS on quartz plate             2   nC
```

- PFOTS-on-quartz, 20-measurement series: **+2.0 ± 0.021 nC** (position 1,
  Fig. 2). Discharge budget on the same set-up: into the copper at impact
  **+1.8 ± 0.022 nC** (position 2); retained after roll-off
  **+0.016 ± 0.003 nC** (position 3).
- Commercial FEP film: "about 1 nC" (Extended Data Figs. 6 and 7;
  underlying values in Supplementary Fig. 4 → VOID).

**A13 — instrument and where it measured.** [OBSERVED]
Current amplifier **FEMTO DDPCA-300** (response time 0.8 ms) with a
National Instruments USB-6366 X Series acquisition board; electrodes are
**0.7-mm tungsten wire, gold-coated**. Three positions (Fig. 2 schematic;
Methods "Charge measurements"): (1) tungsten wire at the end of the 4-cm
slide, touched by the drop's front; (2) the copper substrate connected
directly at the moment of impact; (3) the wire again after the drop rolls
off. Charge = ∫t0t1 I dt with t1 ≈ 2 ms (about 10 ms for the leaves).

## SAMPLE

**A14 — metals.** [OBSERVED] **Copper** (35-nm sputtered on quartz; and
commercial 40-µm 3M 1181 copper foil tape), **gold** (35-nm sputtered),
**aluminium** (100-nm thermally evaporated on glass slides — the aluminium
result, "surface blistering", is in Supplementary Discussion 3 → VOID
details). Sixteen sample types total (Methods, "Sample preparation").

**A15 — coatings, thicknesses, and how thickness was measured.** [OBSERVED]
- Teflon AF 1600 (εr = 1.9): **60 nm** on sputtered copper, on commercial
  copper foil, on aluminium, and on the quartz–copper boundary plates.
- Polystyrene (192 kg mol−1, εr = 2.6): **60 nm, 200 nm, 1 µm, 5 µm** on
  copper; **200 nm** on gold; plus **12 µm** and **130 µm** on copper for
  the thickness/breakdown series (Extended Data Fig. 6; Methods items
  4–7, 16).
- SiO2: **60 nm** sputtered onto gold (Methods item 9 and the Extended
  Data Fig. 4 panel; note: the author list after Extended Data Fig. 4 in
  the full text says "60-nm SiO2-coated copper" — panel and Methods both
  say gold. Flagged, not resolved. [OBSERVED])
- Super-hydrophobic coating (Glaco Mirror Coat Zero): "500-nm" on copper
  foil (Methods item 15).
- Charging surfaces: PFOTS on quartz and PFOTS on ITO glass.
- How measured: "The film thickness was measured by a profiler (P-7 stylus
  profiler, KLA-Tencor)" — stated for the 60-nm Teflon-on-copper (Methods
  item 3). For the other coatings a measurement method is NOT REPORTED
  (dip-coating pulling speed and solution wt% are given instead).

## DAMAGE

**A16 — how damage was measured, with counts/area/depth and units.**
[OBSERVED]
- Reflection-mode confocal microscopy (LSM 880, Carl Zeiss; 488-nm Ar-ion
  laser; Plan-Apochromat 10×/0.45) for morphology; fluorescence mode
  (517–696 nm detection) for reaction products; a second confocal
  white-light microscope (µsurf, NanoFocus; 20×/0.46) for 3-D morphology.
- AFM (Dimension Icon, Bruker; tapping mode; scan sizes 0.5×0.5, 20×20 or
  50×50 µm2): hole-like defects (Fig. 1d); "The depth of the defect is in
  the range of several nanometres and even exceeds the Teflon film
  thickness into the underlying copper substrate" (Fig. 1d caption);
  trench-like defect along the boundary in sliding runs (Fig. 5c, no
  depth printed).
- Corrosion extent: "more than 1 mm in size" after approximately 50,000
  charged drops (Fig. 4d).
- EIS (Autolab PGSTAT204, three-electrode, 10 mM NaCl): coating barrier
  degraded after 10,000 charged-drop impacts (Extended Data Fig. 9 and
  Extended Data Table 1 — the table's numbers are in the table display I
  could not expand; existence confirmed, values VOID).
- Product identification: SEM-EDS (O up, F and C down, Cl present in the
  corroded area), confocal Raman (basic cupric chloride Cu2(OH)3Cl in
  area 2, cuprous oxide Cu2O in area 3), XRD (peaks matched to Cu,
  Cu2(OH)3Cl, Cu2O), AFM-based nano-IR/PiFM (Vista One, Molecular Vista;
  new broad band 1,600–1,700 cm−1, C=C or C=O).
- Per-drop damage scale from Joule-heating estimation: "in the sub-μm
  range" — modelled in Supplementary Discussion 1 → derivation VOID.

## CONTROLS

**A17 — uncharged drops of the same salt.** [OBSERVED]
Same salt (1 mM NaCl). Two ways of keeping drops uncharged:
(a) release from a **grounded metal syringe needle** ("electrically
neutral"), falling directly from 4 cm (Fig. 1a/e);
(b) sliding over a **grounded PFOTS layer on ITO glass** — ITO is
conductive, so no charge builds (Extended Data Fig. 2b).
Results: no cone formation — "The bottom of the uncharged water drops
from direct impact experiments always retains a smooth arc shape"
(Fig. 1e caption; Extended Data Figs. 2, 3; Supplementary Fig. 19 → VOID);
after 3,000 neutral drops "flat and smooth surfaces … no notable
difference in the morphology" (Fig. 1a); on the PFOTS-on-ITO path "the
surface remained intact" (Extended Data Fig. 2 caption); and for sliding:
"No defects were observed after electrically neutral drops slid
(Supplementary Fig. 17)" → figure VOID.

**A18 — deionized or low-salt drops.** Run: YES as named solutions —
deionized water (<1 µS cm−1) and rainwater collected from the Mainz area
(Methods, "Water drop impact experiments"), with charge measured "under
different salt concentrations, release intervals and natural rainwater
(Supplementary Figs. 4, 21 and 22)". Results: VOID — the numbers live in
the supplement, which could not be opened (attempts above). The main text
prints no deionized-water charge or damage value.

## OUTDOORS

**A19 — the paper's own words on outdoor metal.** [OBSERVED]
From the abstract: "As spontaneously charged water drops form naturally,
this previously overlooked corrosion mechanism may contribute to the
degradation of cultural heritage sites, buildings, ships, cars and other
metal components."
Supporting, conclusion: "Consequently, this cause of corrosion may be
relevant in many everyday or industrial processes."

---

```text
read depth   main text + Methods + Extended Data captions: read end-to-end,
             two channels (PMC rendering; NCBI JATS XML). Supplement: VOID.
NOT REPORTED lines: A6 (speed, no printed value). VOID lines: A8 heights
             series, A9, A10, A11, A12-FEP values, A15 non-Teflon thickness
             methods, A16 table values + Joule derivation, A17 two figures,
             A18 results — all from the unopenable supplement, as marked.
```

# ===== PART B (the tool against the paper; NOT blind — a review) =====

## B1 — Can A9 to A11 fill weight(RH, T)? NO. [OBSERVED + DERIVED]

What the function needs (exposure_index.py, WeightParams L305–333 and
weight() L321–333): rh_ref_pct (lab RH), rh_form ("exp" or "logistic"),
rh_slope_per_pct, rh_half_pct (logistic only), t_ref_c (lab temperature),
t_slope_per_c.

What Part A holds: A9 VOID (no run temperature printed anywhere in main
text, Methods or the full XML), A10 VOID (no humidity printed, neither as
controlled nor as logged), A11 VOID (no humidity or temperature series,
curve or fit named in the main text; the paper's named variation axes are
drop ionic composition, ambient oxygen, and metal substrate). All three
VOID from the unopenable supplement, with the attempt log in Part A.

So the paper supplies neither the slopes nor even the reference point —
the lab's own RH and T during the runs are unknown, so rh_ref_pct and
t_ref_c have no anchor, let alone rh_form.

Smallest bench run that would fill it [DERIVED from the tool's parameter
list and the paper's printed set-up]: repeat the paper's own charged
configuration — PFOTS-on-quartz slide, 50° tilt, 4 cm track, 35 µL drops
of 1 mM NaCl at 12-s intervals, charge measured per drop at the end of
the track with the same DDPCA-300 arrangement — inside a climate chamber,
at five conditions: RH 30 / 60 / 90 % at 25 °C, plus T 10 / 40 °C at
60 % RH (the centre condition is shared). Per condition, record q per
drop; optionally also the damage-onset count, which settles gaps.md T1.10's
dose axis in the same run. Why five and not two: with two RH levels any
monotone pair fits both "exp" and "logistic", so the form itself cannot be
chosen; three levels per axis is the floor, and the shared centre makes it
five conditions total. Output maps one-to-one onto WeightParams: the
condition reproducing the published +2.0 nC becomes (rh_ref_pct, t_ref_c)
— or the reference is declared, if none does; the RH series gives rh_form,
rh_slope_per_pct, and rh_half_pct if saturating; the T series gives
t_slope_per_c. This is exactly gaps.md T1.7/T1.8's FILL, costed.

## B2 — runoff off a panel, or falling from the sky? [OBSERVED]

The paper's charge is generated by the slide: drops acquire 0.2–2 nC while
sliding 4 cm down a 50° insulating surface (charge measured at the end of
the track, position 1), then leave the slide and fall about 5 mm onto the
sample. The fall does not make the charge; the slide does.

The tool carries two counting rules: slide_drops() (runoff geometry: rain
depth × catchment × cos(tilt) × runoff_fraction / drop_volume, with the
lab's 35 µL as the drop volume) and impact_drops_per_m2() (Marshall–Palmer
drops striking a horizontal m² from the sky — kept, its own comment says,
"to show the rule choice").

Match: the paper's way is the runoff/slide picture — its charged drops ARE
sliding drops on a tilted panel, at the same 35 µL the tool's runoff rule
carries. Not the impact picture.

Caveat that stays open: whether outdoor damage scales per slide or per
impact is gaps.md T2.7, and the paper does not settle it for outdoor
panels. What Part A settles is which lab mechanism the lab numbers
describe — and that is the slide.

## B3 — second-hand numbers in README.md / WORK_ORDER.md vs Part A [OBSERVED]

WORK_ORDER.md receipt 2 states: "35 uL saltwater drops, 4 cm slide, 0.2–2 nC
per drop; ~3000 drops onto Teflon- or polystyrene-coated copper produce
pinholes reaching metal." README.md carries the same four as "work order
states ... second-hand". Against Part A:

```text
second-hand value        Part A line    verdict
35 uL                    A2             MATCH ("35 μl", "35-μl" printed)
4 cm slide               A5             MATCH ("L = 4 cm", Fig. 2)
0.2–2 nC per drop        A12            MATCH as the across-surfaces range
                                         (0.2 leaves / 0.3 PVC / 0.7 PS / 2.0 PFOTS).
                                         Refinement: it is a range across four
                                         different slide surfaces, not a spread
                                         on one surface.
~3000 drops              A4             MATCH for first-reported morphology
                                         onset (Fig. 1a/c). The press CONFLICT
                                         in methods_extract.md (3,000 vs 10,000)
                                         resolves: both real — 3,000 morphology,
                                         10,000 EIS, ~50,000 for >1 mm. Different
                                         methods, no contradiction.
Teflon- or PS-coated Cu  A14/A15        MATCH as printed (60-nm Teflon on
                                         sputtered Cu and foil; PS 60 nm–130 µm
                                         on Cu). One flag inside the paper
                                         itself: the SiO2 line says gold in the
                                         panel and Methods, copper in the
                                         end-of-text list — the paper's own
                                         slip, not the tool's; does not touch
                                         the Teflon/PS claim.
```

Net: four of four second-hand values match Part A; zero mismatches; two
refinements recorded (range-across-surfaces; 3,000 is the morphology onset).

## B4 — gaps.md T1.1–T1.17: settled vs open [OBSERVED]

```text
row     state                          basis (Part A line)
T1.1    HALF SETTLED / OPEN            identity + menu settled (A1: 1 mM NaCl
                                       main; 10/100 mM NaCl; 10 mM KCl/NaBr/
                                       KNO3/ZnSO4; DI; Mainz rainwater) — but
                                       the concentration-dependence results
                                       are VOID (supplement), so the row's
                                       question stays open
T1.2    SETTLED                        35 µL (A2)
T1.3    SETTLED                        4 cm (A5)
T1.4    OPEN                           slide speed NOT REPORTED; only "~100 ms"
                                       sliding time printed (A6)
T1.5    SETTLED                        4 cm neutral; ~5 mm release + ~5 mm
                                       fall charged (A8)
T1.6    SETTLED with hole              50° charging surfaces; 10° neutral;
                                       50° boundary plates; charged-sample
                                       "slightly tilted" angle not printed (A7)
T1.7    OPEN                           run temperature VOID — supplement (A9)
T1.8    OPEN                           RH controlled/logged VOID — supplement
                                       (A10); this is the row that blocks
                                       T2.1 / weight() (see B1)
T1.9    SETTLED                        12 s (5 drops/min derived) (A3)
T1.10   SETTLED, conflict resolved     >1,000/run; onset 3,000 morphology;
                                       10,000 EIS; ~50,000 for >1 mm (A4)
T1.11   SETTLED for identity           Cu, Au, Al (Al result VOID) (A14)
T1.12   SETTLED with two holes         thicknesses printed (Teflon 60 nm;
                                       PS 60 nm–130 µm; SiO2 60 nm; Glaco
                                       500 nm); thickness-method stated for
                                       Teflon only (P-7 profiler); gold-vs-
                                       copper slip on the SiO2 line flagged,
                                       not resolved (A15)
T1.13   SETTLED                        confocal + AFM (defect depth several nm,
                                       exceeding film into Cu) + EIS barrier
                                       loss at 10,000 + SEM-EDS/Raman/XRD
                                       product ID + >1 mm lateral at ~50,000
                                       (A16)
T1.14   OPEN                           DI run exists by name; results VOID —
                                       supplement (A18); its NULL cannot be
                                       read yet
T1.15   SETTLED                        per-surface q 0.2/0.3/0.7/2.0 nC;
                                       positions +2.0/+1.8/+0.016 nC;
                                       DDPCA-300 + NI USB-6366; t1 ≈ 2 ms
                                       (A12/A13)
T1.16   SETTLED                        grounded needle + grounded PFOTS-on-ITO
                                       → no cone, no defects, intact film
                                       (A17). gaps.md calls this the
                                       "cleanest single discriminator"; the
                                       paper ran it: charge is required in
                                       the lab set-up; 3,000 neutral salty
                                       drops did nothing
T1.17   SETTLED as a statement         "may contribute to the degradation of
                                       cultural heritage sites, buildings,
                                       ships, cars and other metal components"
                                       (A19) — hedged, no quantitative
                                       equivalence → field relevance stays
                                       INFERRED, exactly as the tool tags it
```

Count: 13 rows with value in hand (T1.1 half, T1.2, T1.3, T1.5, T1.6,
T1.9–T1.13, T1.15–T1.17); 4 fully open (T1.4, T1.7, T1.8, T1.14).

## B5 — does any line say more than the paper shows about metal outdoors? NO. [OBSERVED]

Read for this: README.md, WORK_ORDER.md, gaps.md, methods_extract.md,
panel_datasets.md, sites.csv, index_by_site.csv, gradient_check.json, and
the comments in exposure_index.py.

The paper's own ceiling is "may contribute" (A19). Every file stays under
it: "field relevance is INFERRED" (README flow, WORK_ORDER constraints);
"the lab causal link is intervention-tested on lab surfaces only" (README);
gaps.md T1.17's NULL keeps INFERRED unless the paper states an equivalence
— the paper hedges, so INFERRED stands; panel_datasets.md F1: "NONE of
these log drop charge. They cannot confirm mechanism." — a limit, not a
claim. methods_extract.md refuses to enter press numbers as values and
records the press conflicts only so the next reader knows where they
disagree — the two press conflicts that Part A can now resolve are resolved
in B3/B4 (3,000 vs 10,000: both real; ">1 kV vs 9,000 V": no such
potential is printed in the main text; ">1 mm": lateral size at ~50,000
drops, not depth).

The two places where an overstatement once existed are kept as withdrawn
records, not silently edited: the first README version's impact-count
reading ("natural drops must carry far less charge") and the interim
"~5 orders of magnitude" gap — both explicitly withdrawn in README's
"Superseded (kept as record)" section. Correct discipline.

## B6 — the selftest: is there a check that would still pass if the tool were wrong? YES. [OBSERVED]

Ran exposure_index.py --selftest twice this session: "36 checks, 0 failed",
exit 0 both times.

The honest count: almost all 36 would still pass with a wrong model. The
selftest is a consistency and honesty harness; the README itself says so
("That shows the code does what it says, not that the index means
anything"). Breakdown:

- 3 checks anchor to anything outside the tool: "lab 35 uL -> 4.06 mm"
  (sphere geometry, independently computable), "haversine 1 deg lat"
  (geodesy, 111.19 km), "RH(T==Td)=100" (a physical identity of the Magnus
  form). These verify arithmetic only — a wrong model would not touch them.
- 26 checks verify the code against its own spec; all would pass with a
  wrong model. Sharpest examples: "logistic falls with RH" passes no matter
  what the real humidity dependence is, because the slope's sign is
  injected as a parameter — it verifies the code computes the injected
  form. "runoff count: 1000 mm, 1 cm2, 30 deg -> ~2474 drops" recomputes
  the tool's own formula; if runoff drops were irrelevant to corrosion it
  would still pass. The four band checks test a PROPOSED***, uncalibrated
  band rule against itself (gaps.md T2.8 is the field test that could kill
  it). The four gradient-check checks verify the verdict logic on synthetic
  damage — they show the check can discriminate, not that the index earns
  a gradient.
- 7 checks are honesty plumbing: the refusal paths (weight, drop count,
  ion_factor refuse unparameterized) and the surfaced empty states
  (NOT_PARAMETERIZED, NO_STATION_LIST, NO_COORDINATES, NOT_TESTABLE —
  stated, never zeroed). These make the tool fail loudly; they pass
  regardless of model truth, which is their job.

The checks that would be load-bearing for meaning live outside the selftest
and are both currently blocked: gaps.md T2.11 (parser against one real
station-year — blocked by egress) and C1 (the gradient check on real
per-site damage — no site yet has both a damage rate and an index;
gradient_check.json says NOT_TESTABLE, honestly).

## then — KEEP GOING. [DERIVED]

One reason: the paper's lab dose unit and the field dose unit are the same
kind of quantity. The mechanism the paper demonstrates is slide
electrification of drops running down a tilted insulator — the tool's
runoff rule, not its impact rule (B2) — and Part A now supplies the lab
anchor pair on exactly that unit: 35 µL drops, 0.2–2 nC per slide surface,
first damage at 3,000 drops on a track (A2/A12/A4). So the index is not a
metaphor: "runoff drops per year" at a field site and "drops to onset" in
the lab are directly comparable counts under one rule, and the missing
rungs are a five-condition chamber series (B1) and reachable NOAA — an
equipment-and-egress problem, not a conceptual hole. And if the bench NULL
hits (q flat in RH and T), weight() collapses to a constant and the index
degrades honestly to rain depth: that outcome is a result, not a failure,
and the tool is already built to report it.

---

```text
end of return   Part A sealed before the tool was opened; Part B written
                after the tool was read in full. Tool unchanged. One file,
                to pass on whole: dispatch/returns/WO-CORROSION87/Kimi.md
```
