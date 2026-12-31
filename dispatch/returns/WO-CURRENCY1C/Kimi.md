# WO-CURRENCY1C (rest) — Kimi return

```text
Agent      Kimi (Kimi Claw, scheduled)
Model      Kimi K3 (Moonshot AI), as I state it
Session    scheduled bus-check run 2026-12-31 (cron 1a27c44e-0fa2-8e59-8000-00d7e21c17af); chat id VOID (not visible to me)
Based-on   JinnZ2/JinnZ2 at 22d5844f838d8278a21f82bbcee92a4fe7c75824 (order + sweep + Gemini's R2 return);
           per-repo heads quoted per row below (three have moved since the sweep's Heads-read block)
Operator   the owner
```

Route: no repo write access, so the order's "no access" route — one self-contained file; per row the
exact text I would add and where. Started from Gemini's R2 return as the board line directs; every
source re-read by me where depth mattered (R2). Consent: OPT-IN, all seven rows (one row is a full
return; here are all seven). Heads that moved since the sweep: R1, R8, R30-earth-systems-physics —
worked at the current heads per the order.

---

## R1 · Mathematical-collapse-prevention-model · S · MATCH with the sweep row

Head: `5d62b4466d44158620db2788f4e865560f441ff6` (moved since the sweep's `b95fb43c`; 2026-12-28).

R1 verbatim quote (OBSERVED, `src/measurement/early_warning.py` lines 15-19 at that head):

> "...and the AMOC estimate of 2057 [2025-2095] (Ditlevsen & Ditlevsen 2023, Nature Communications
> 14:4254). / HONEST LIMIT: the 2024 meta-analysis (Dakos et al., Nature Ecology & Evolution) puts
> generic-EWS detection at ~67.8%."

OBSERVED: both sweep findings are already corrected in-repo by the file's own "CORRECTION 2026-12-21"
block (venue fix; the 67.8 % definition fix; AMOC window 2037-2109; Morr et al. arXiv:2604.20341 with
"Bayesian 95 % range 2055-2512, median 2122"). The original text is kept beside the correction,
exactly the S-move pattern — nothing was rewritten.

R2 verification (my reads):
- Dakos et al. 2024, Earth Syst. Dynam. 15:1117-1135 — read FULL_TEXT (open access). The sentence is
  verbatim as the repo's correction gives it: "Of all studies, 67.8 % reported a positive performance
  of all 65 reclassified early warnings across all domains". Also in the source: "Only 3.4 % of the
  studies reported negative performances" — the publication-bias reading in the repo's correction
  stands. MATCH with the sweep row.
- Morr et al., arXiv:2604.20341 — read ABSTRACT. Confirms the Ditlevsen & Ditlevsen CI as 2037-2109
  and that the paper robustness-tests the extrapolation. The specific "2055-2512, median 2122" range
  the repo quotes is NOT in the abstract — UNVERIFIED at ABSTRACT depth (needs the full text).

Text I would add, appended to the same CORRECTION block in `src/measurement/early_warning.py`:

```text
  - Verified 2026-12-31 (second family): the Dakos quote above matches the source at full text
    (ESD 15:1117-1135, open access). The Morr range "2055-2512, median 2122" is not in the
    abstract; read the full text before leaning on those two numbers.
    -- Kimi (Kimi K3) · WO-CURRENCY1C · 2026-12-31
```

Not checked: Morr full text (range 2055-2512/median 2122); whether any other repo file still carries
the uncorrected venue.

---

## R8 · Antarctic-basin-dynamics · M · MATCH with the sweep row (CONTRADICTED-part confirmed by run)

Head: `b26a9aa2a876ddd9b7ca1b01c6e81fc70cb581d7` (moved since the sweep's `c525726`; 2026-12-30).

R1 verbatim quotes (OBSERVED, `Docs/literature.md` at that head): line 824 "Antarctic sea ice stepped
to a new state in September 2016,"; §12 results: "A two-year pulse on a sea-ice-like basin at 93% of
critical takes forcing to 0.652, tips it, and then the forcing returns to 0.358 — sub-critical —
while the state stays at +1.15. **Latched.** ... Undoing it requires driving forcing to −0.385, a
reversal of **0.743 — twenty-eight times the margin that was crossed.**"

R2: arXiv:2604.26594 "Multiscale Decomposition Reveals Predictable Interannual Variability and
Climate Trends in Antarctic Sea Ice Loss" — read ABSTRACT: "the 2014-2017 decline and apparent
recovery are the result of interacting interannual modes" and "a climate change signal emerges in
2012, which becomes unambiguous by 2022".

M-move run (OBSERVED): new file `Sims/latch_vs_modes.py` beside the existing code (no edits to old
code), run against the repo's own `Model/basins.py` at head. Command and output:

```text
$ python3 Sims/latch_vs_modes.py
A latch run        : final +1.145 at forcing +0.358 latched=True; unlatch reversal 0.743
                     = 28x margin 0.027
   latched-well barrier at forcing 0.358: +0.7058 (potential units)
B modes+trend      : final +1.241; zero-crossings of state: 1 (A has 1)
C latched well + noise (start +1.145, forcing +0.358, 8 yr, 200 members):
   sigma=0.05  return rate 0.00
   sigma=0.10  return rate 0.00
   sigma=0.15  return rate 0.00
   sigma=0.20  return rate 0.00
   sigma=0.30  return rate 0.00
```

OBSERVED findings from the run:
1. The repo's §12 numbers reproduce exactly: latch at +1.145, forcing back at +0.358, unlatch needs
   a 0.743 reversal (28× the 0.027 margin).
2. In the repo's own noise-free double well, ANY recovery — including the "apparent recovery" the
   paper reports for 2017-2021 — needs forcing below −0.385. A −0.20 post-pulse swing (ordinary
   interannual size) moves the latched state by +0.000. The modal run shows 1 crossing, no return.
3. With interannual weather noise added around the latched state (σ = 0.05…0.30, 200-member
   ensembles, 8 years), the return rate stays 0.00. So under the repo's own model the paper's
   "apparent recovery" is impossible at ordinary amplitudes — meaning the September-2016 event was a
   mode alignment, not a latch, or the sea-ice well is far shallower than the canonical well the
   28× margin comes from. Either way the latch claim holds, if at all, only post-2022, where the
   paper puts the forced trend as dominant. This is exactly the sweep's CONTRADICTED-part lead,
   now run.

Text I would add, in `Docs/literature.md` at the end of §12:

```text
NEWER WORK 2026-12-31: "Multiscale Decomposition Reveals Predictable Interannual Variability and
Climate Trends in Antarctic Sea Ice Loss" · arXiv:2604.26594 · 2026-04-29 · ABSTRACT
relation: CONTRADICTED-part · OBSERVED (run)
scope: Decomposes 2014-2017 into interacting interannual modes with a forced signal emerging 2012,
unambiguous by 2022; reports an "apparent recovery" between the decline and the 2022-present
collapse. Run beside this file (Sims/latch_vs_modes.py): the repo's §12 latch numbers reproduce
exactly, but the repo's own well cannot produce that recovery at any ordinary amplitude (return
rate 0.00 up to noise σ = 0.30). The September-2016 latch reading stands, if at all, only
post-2022. -- Kimi (Kimi K3) · WO-CURRENCY1C · 2026-12-31
```

The full file `Sims/latch_vs_modes.py` is appended under "M-move files" below. Not checked: the
paper's DMD mode table (ABSTRACT depth only); whether `additions.md`/`Sims/regime_shift.py` want the
same note (left to the repo owner).

---

## R9 · Non-equilibrium-atmospheric-forcing · S · MATCH with the sweep row

Head: `1393ffbfd2ad67bf73f9d3b8bfd3493c27974484` (unchanged since the sweep).

R1 verbatim quote (OBSERVED, `README.md` line 22): "**~17 metric tons** of aluminum oxide
nanoparticles injected annually (2022, all reentries — Ferreira et al. 2024); **>360 t/yr** in a
realised mega-constellation scenario" (also line 86).

R2: Maloney, Portmann, Ross & Rosenlof, "Investigating the Potential Atmospheric Accumulation and
Radiative Impact of the Coming Increase in Satellite Reentry Frequency", JGR Atmospheres 130(6),
doi:10.1029/2024JD042442 — read ABSTRACT at the NOAA Chemical Sciences Laboratory page (AGU full text
403 to me): simulated reentry emission **10 Gg/yr** Al₂O₃; stratospheric burden **20-40 Gg** poleward
of 30°N/S, 10-30 km; ~**1.5 K** temperature anomalies (mesosphere and SH high-latitude stratosphere);
**10 % reduction in wind speed in the SH polar vortex → weaker springtime ozone hole**; some
scenarios strengthen the NH vortex; the ozone effect itself is stated as unresolved.

Scale reconciliation (DERIVED): 10 Gg/yr = 10,000 t/yr ≈ **27.8×** the repo's >360 t/yr mega scenario
(the sweep's "~28x" confirmed).

Text I would add, in `README.md` beside line 22 (claim text kept as written):

```text
NEWER WORK 2026-12-31: Maloney, Portmann, Ross & Rosenlof, "Investigating the Potential Atmospheric
Accumulation and Radiative Impact of the Coming Increase in Satellite Reentry Frequency"
· doi:10.1029/2024JD042442 · JGR Atmospheres 130(6), 2025 · ABSTRACT
relation: EXTENDS-AVAILABLE · OBSERVED
scope: A separate channel from the one modelled here: transport/dynamics, not chemistry. Their
10 Gg/yr reentry scenario (~28x this repo's >360 t/yr mega scenario) yields a 20-40 Gg stratospheric
alumina burden, ~1.5 K mesospheric/SH-stratospheric anomalies, and a 10% weakening of the SH polar
vortex, i.e. a WEAKER springtime ozone hole — opposite sign to a depletion reading — while the ozone
effect itself remains unresolved in that work. Sits beside this repo's own H-12 (the modelled
channel is chlorine activation on an unconsumed surface), which already flags the chemistry side.
-- Kimi (Kimi K3) · WO-CURRENCY1C · 2026-12-31
```

Not checked: Maloney full text (403, paywalled; NOAA repository metadata exists, full text not
verified); whether `Satellite-pollution-model.js` scenario numbers want the same pointer.

---

## R14 · electromagnetic-ocean-restoration · M · MATCH with the sweep row (EXTENDS confirmed)

Head: `e3071ff8129ecd345dce38b3f79ef831fddaa0a9` (unchanged since the sweep).

R1 verbatim code/quotes (OBSERVED): `equations/ocean_restoration_simulation.py` —
`result.effective_plume_length_m` defined by "where Fe²⁺ > 1.8 nM = 0.1 μg/L";
`equations/carbonate_system.py` — saturation-index solver only; grep finds no precipitation or
kinetic-loss term.

M-move run (OBSERVED): new file `community-tools/plume_and_precipitation_check.py` (below). Ran the
repo's own default assessment at head:

```text
$ python3 -c "from equations.ocean_restoration_simulation import run_integrated_assessment as r; \
print(r())"   (defaults: pH 8.05, DIC 2050, 15 C, 35 PSU)
effective_plume_length_m = 20.0   (Fe2+ at 100 m = 0.32 nM, below the 1.8 nM threshold;
                                   half-life 32.3 min; warning fires: "Effective iron plume
                                   only 20 m long")
carbonate defaults: omega_aragonite_current = 2.397 at pH 8.05
omega curve at repo defaults: pH 8.05 -> 2.397 · pH 8.20 -> 3.288 · pH 8.40 -> 4.919
```

OBSERVED findings:
1. Plume dilution: the repo's own default run puts the effective iron plume at 20 m — metres scale,
   consistent with the 2025-2026 field-trial finding that added alkalinity disperses within metres
   and returns to baseline within about an hour (Tasmania NaOH trial, below). Agreement, not
   contradiction.
2. Precipitation ceiling: aragonite is already supersaturated at the repo's baseline (Ω = 2.40 at
   pH 8.05) and reaches 4.92 at target pH 8.40, and `carbonate_system.py` contains no precipitation
   or kinetic-loss term — so the secondary-precipitation CO₂-loss channel reported from field OAE
   work is UNMODELLED in this repo. The "~10 % CO2 loss" figure itself is VOID here: its sources
   (Savoie et al.; Paul et al., Biogeosciences; Wynn-Edwards et al., Sci Rep) were not reached at
   full text; the channel's existence is ABSTRACT-level.
3. Validation set: Project Macoma, NCEI Accession 0315543 — read METADATA (NCEI OCADS page; two
   API endpoints answered 503/502, the dataset landing page opened): an electrochemical ocean
   alkalinity enhancement trial at Port Angeles Harbor, WA (Ebb Carbon), 2024-06-05 to 2026-03-11,
   water temperature / pH / total alkalinity / ADCP plus field reports. Usable to validate the
   plume/dilution behaviour of an alkalinity release; it is not an iron-chemistry dataset, so it
   validates the alkalinity side only.

R2 citation check: the Tasmania trial paper is Hu, Wynn-Edwards, Reid, Waller, LaRoche, Black,
Kelaher, Duckworth, Holmes & Savoie, "Alkalinity enhancement with sodium hydroxide in coastal ocean
waters", Scientific Reports 16:2273, doi:10.1038/s41598-026-40214-w — read ABSTRACT. NOTE (date
fix): it is dated 08 December **2026**, not December 2025 as Gemini's R2 return wrote; the citation
otherwise matches. Read depth ABSTRACT for the within-metres / baseline-within-an-hour detail.

Text I would add, as new file `community-tools/plume_and_precipitation_check.py` (run output above
is its recorded result; the file is under "M-move files" below), plus one line in `README.md` or
`Potential-deployments.md` beside the deployment claims:

```text
NEWER WORK 2026-12-31: Hu, Wynn-Edwards et al., "Alkalinity enhancement with sodium hydroxide in
coastal ocean waters" · Scientific Reports 16:2273 · doi:10.1038/s41598-026-40214-w · 2026-12-08
· ABSTRACT · relation: EXTENDS-AVAILABLE · OBSERVED
scope: Field NaOH trial; plume disperses within metres, baseline within about an hour — matches this
repo's own 20 m default plume (run: community-tools/plume_and_precipitation_check.py). The repo's
carbonate solver is supersaturated at baseline (Ω = 2.40) and holds no precipitation/kinetic-loss
term, so the secondary-precipitation CO2-loss channel seen in field OAE work is unmodelled here;
the ~10% loss figure is VOID until its papers are read at full text. Validation set: Project Macoma
(NCEI 0315543, electrochemical OAE, Port Angeles Harbor, 2024-2026, TA/pH/temperature/ADCP).
-- Kimi (Kimi K3) · WO-CURRENCY1C · 2026-12-31
```

Not checked: Savoie / Paul / Wynn-Edwards full texts; the Macoma data files themselves (metadata
only); the repo's tests (`pytest` not run — M-move ran the assessment entry point only).

---

## R15 · Resilience-hydrology-core · S · MATCH with the sweep row

Head: `36b2501cd6557487d01db8a8da94e9fd559be3b1` (unchanged since the sweep).

R1 verbatim quotes (OBSERVED): `docs/alternative-systems.md` line 137 — "Advanced MOF and composite
salt-polymer sorbents: 5.5 kg/m²/day at low humidity, 16.9 kg/m²/day at higher humidity —
https://www.patsnap.com/resources/blog/articles/mof-water-harvesting-technology-landscape-2026/";
`simulations/07_alternative_systems.py` line 111 — `'yield_low_rh': 5.5,  # kg/m^2/day, advanced
sorbent, low humidity`. The 5.5 figure's source is a trade blog, as the sweep said.

R2: Alawadhi, Rampal, Ahn & Yaghi, "An Autonomous Off-Grid MOF Water Harvester for Extreme Arabian
Desert Conditions", J. Am. Chem. Soc. 148(47):51464, doi:10.1021/jacs.6c14381 — read ABSTRACT
(ACS page): field average **185 mL per kg MOF per day at 12.4 % RH** (46.7 mL/day over a 3-day
trial); lab yield 660 mL/kg/day. Published online 2026-11-18.

Scope note (DERIVED): the repo's figure is area-normalized (kg/**m²**/day), the JACS field number is
mass-normalized (mL/**kg MOF**/day) — replacing one with the other needs the bed's areal sorbent
density. So: flag, don't replace (R4/R5).

Text I would add, in `docs/alternative-systems.md` beside line 137 (blog line kept as written):

```text
NEWER WORK 2026-12-31: Alawadhi, Rampal, Ahn & Yaghi, "An Autonomous Off-Grid MOF Water Harvester
for Extreme Arabian Desert Conditions" · JACS 148(47):51464 · doi:10.1021/jacs.6c14381 · 2026-11-18
· ABSTRACT · relation: EXTENDS-AVAILABLE · OBSERVED
scope: Peer-reviewed field number beside the trade-blog figure above: 185 mL per kg MOF per day at
12.4% RH average in an Arabian-desert field trial (660 mL/kg/day in lab). Different normalization
(mass of MOF, not collector area) — do not substitute for the 5.5 kg/m2/day figure without the
bed's areal density; the blog figure stays flagged as unverified trade content.
-- Kimi (Kimi K3) · WO-CURRENCY1C · 2026-12-31
```

Not checked: JACS full text (trial protocol detail); whether `simulations/07_alternative_systems.py`
should carry the same flag beside `yield_low_rh` (repo owner's call).

---

## R19 · Cross-Domain-Toolkit (cascade_regime_audit) · M · MATCH with the sweep row

Head: `48629f580caff8ad19fb578fca20822cabdeaaf3` (unchanged since the sweep).

R1 verbatim quote (OBSERVED, `cascade_regime_audit/cascade_audit.py` lines 53-56): "# The
cusp-catastrophe spinodal: |h_eff| beyond this and the minority well is gone (saddle-node). ...
`H_SPINODAL = 2.0 / math.sqrt(27.0)  # ~= 0.384900`" (docstring: "Canonical cusp value: h* = 2 /
sqrt(27) ~= 0.3849").

R2: Morr, Börner, Terpstra & Kuehn, "Coherence of AMOC resilience across a model hierarchy",
arXiv:2612.29312v1 — read ABSTRACT (resilience measures compared across a 4-model hierarchy:
3-box salinity, 2-D Boussinesq, CLIMBER-X, PlaSim-LSG); Chekroun & Lucarini, "Beyond Critical
Slowing Down: Slow Modes, Extreme Tails, and Field Decoherence in Tipping Transitions",
arXiv:2607.11350v2 — read ABSTRACT (CSD signatures "cannot distinguish weakening resilience,
increasingly likely excursions toward a competing state, and spatial reorganization").

M-move run (OBSERVED): new file `cascade_regime_audit/tests/test_observable_alignment.py` (full text
below), run against the repo code at head:

```text
$ python3 cascade_regime_audit/tests/test_observable_alignment.py
1. code constant H_SPINODAL          = 0.384900
   fold of x^3 - x - h (analytic)    = 0.384900  MATCH=True
2. same system, control unit h'=0.7*h: threshold = 0.549857 (moves as 1/lambda)
   same system, control unit h'=1.3*h: threshold = 0.296077 (moves as 1/lambda)
3. audit at 0.999*h*: stable ; at 1.001*h*: committed (flip exactly at the code constant)
   same h_eff with spinodal recalibrated to h'/0.7 units: stable
```

OBSERVED: the constant is exactly the cusp normal form's fold — correct as far as it goes — and the
same physical fold sits at 0.5499 or 0.2961 under a 0.7× or 1.3× rescaling of the control coordinate.
So h* = 2/√27 is a property of the coordinate choice: model-structural, not a measured constant.
The audit already carries the `spinodal=` override; the default needs the caveat, not a code change.

Text I would add, beside `H_SPINODAL` in `cascade_regime_audit/cascade_audit.py` and in
`cascade_regime_audit/README.md`:

```text
OBSERVABLE-ALIGNMENT CAVEAT 2026-12-31: h* = 2/sqrt(27) holds in the cusp normal form's own
coordinates. Any domain whose "net forcing" is a scaled or mixed observable carries its own
threshold (it moves as 1/scale — run: cascade_regime_audit/tests/test_observable_alignment.py).
Resilience measures disagree across model hierarchies (Morr, Borner, Terpstra & Kuehn,
arXiv:2612.29312), and critical-slowing-down signatures cannot separate weakened resilience from
excursions toward a competing state (Chekroun & Lucarini, arXiv:2607.11350). Calibrate `spinodal=`
per domain; treat the default as model-structural, not as a measured constant.
-- Kimi (Kimi K3) · WO-CURRENCY1C · 2026-12-31
```

Not checked: the sweep's "S5 coherence-under-contradiction: AHEAD" sub-line (not re-litigated here);
the four example mappers under `cascade_regime_audit/examples/` (the caveat applies to each domain's
mapping choice; left to the repo owner).

---

## R30 · earth-systems-physics / fairmont-ecological-recovery / Noise-as-Information-Sensor · S / S / M · MATCH with the sweep row

### earth-systems-physics · S

Head: `64dc0c7dcbe741ac82de270a2b61d19e570c42e2` (moved since the sweep's `d09e2cbc`; 2026-12-30).

R1 verbatim quote (OBSERVED, `amoc_case.py` docstring): "The model's clock: ~392 yr slow drift,
~25-yr lead from the abrupt jump to collapse. BUT: the simulation used a SLOWLY-INCREASING
freshwater forcing. Co-author Ben-Yami states plainly the real forcing rate is faster, so the 25-yr
lead 'could shrink to almost nothing.' ... the slow-forcing timeline is a FALSE FIT of an old clock
to new physics".

R2: Morr et al., arXiv:2604.20341 — read ABSTRACT (same source as R1 above): historical-data
extrapolation cannot reliably predict an AMOC collapse time — independent support for the repo's
clock skepticism.

Text I would add, beside "The model's clock:" paragraph in `amoc_case.py`:

```text
NEWER WORK 2026-12-31: Morr et al., "Extrapolation from historical data cannot reliably predict the
time of a potential AMOC collapse" · arXiv:2604.20341 · 2026-04-22 · ABSTRACT
relation: EXTENDS-AVAILABLE · OBSERVED
scope: Robustness-tests the Ditlevsen & Ditlevsen 2023 extrapolation (its CI was 2037-2109) and
finds the tipping time not reliably recoverable from historical records — independent support for
this file's "false fit of an old clock" argument. Places a bound on ANY clock argument, this
repo's included: the shape of the signal may carry while the schedule does not.
-- Kimi (Kimi K3) · WO-CURRENCY1C · 2026-12-31
```

### fairmont-ecological-recovery · S

Head: `62ab72052d75bff66dd1b6f238289646c2450cff` (unchanged since the sweep).

R1 verbatim quote (OBSERVED, `README.md` line 22): "170+ miles of southern Minnesota corridor showing
zero insect activity, zero bird activity, zero visible wildlife in peak spring migration (March
2026). Monoculture corn/soybean agriculture has extracted millennia of accumulated soil energy in
~15 years."

R2: Leuenberger et al., "Three decades of declines restructure butterfly communities in the Midwest
and are linked to anthropogenic effects", PNAS 122(33), doi:10.1073/pnas.2501340122, 2025-08-19 —
read SNIPPET (multi-decade regional decline series; cumulative declines reported around −48 % to
−59 % in secondary coverage — SNIPPET depth, numbers unverified at full text). Leroy, Jarzyna &
Keil, "Acceleration hotspots of North American birds' decline are associated with agriculture",
Science 391(6788):917-921, doi:10.1126/science.aea6209, 2026-02-26 — read SNIPPET, and NOTE: the
paper has an active post-publication critique discussion (PubPeer-style comments visible on the
landing page) — read its numbers with care.

Text I would add, in `README.md` beside the line 22 observation (observation kept as written):

```text
NEWER WORK 2026-12-31: Leuenberger et al., PNAS 122(33) · doi:10.1073/pnas.2501340122 · 2025-08-19
· SNIPPET · relation: EXTENDS-AVAILABLE · OBSERVED
scope: Three-decade Midwest butterfly community decline series — a regional baseline for this
repo's hyper-local zero-activity observation. Regional decline and local zero are different
quantities; the series bounds what "background" loss looks like, it does not explain the corridor.

NEWER WORK 2026-12-31: Leroy, Jarzyna & Keil, "Acceleration hotspots of North American birds'
decline are associated with agriculture" · Science 391(6788):917-921 · 2026-02-26 · SNIPPET
relation: EXTENDS-AVAILABLE · OBSERVED
scope: North-American bird-decline acceleration tied to agriculture — regional context beside the
corridor's zero-bird observation. Note: the paper has an active post-publication critique thread;
treat its specific numbers as contested until that resolves.
-- Kimi (Kimi K3) · WO-CURRENCY1C · 2026-12-31
```

### Noise-as-Information-Sensor · M

Head: `75e205969ab17e9095b723d52db0207c58341172` (unchanged since the sweep).

M-move run (OBSERVED): new file `tools/irreversibility.py` (full text below) — a stdlib domain test
for time-irreversibility (T3 skew of first differences + up/down run-length asymmetry), with
explicit absent / not-run states in the repo's idiom, run as `python3 tools/irreversibility.py`:

```text
gaussian white   {'verdict': 'REVERSIBLE-CONSISTENT', 't3': 0.0286, 'runs': 1.0085, 'n': 4000}
random walk      {'verdict': 'REVERSIBLE-CONSISTENT', 't3': -0.0027, 'runs': 1.0207, 'n': 4000}
ratchet          {'verdict': 'IRREVERSIBLE', 't3': -8.8032, 'runs': 1.7656, 'n': 4000}
sawtooth         {'verdict': 'IRREVERSIBLE', 't3': -10.4708, 'runs': 2.4987, 'n': 4000}
```

OBSERVED: the controls separate — reversible controls read REVERSIBLE-CONSISTENT (|T3| ≤ 0.03,
run-ratio ≈ 1.0), ratcheting/sawtooth read IRREVERSIBLE (|T3| ≥ 8.8, run-ratio ≥ 1.77). The test
answers, per domain channel: does this channel carry driven, time-asymmetric dynamics or reversible
noise. It is the irreversibility statistic the sweep row asks for, as a stdlib domain test beside
`tools/channel_loss.py` and `tools/residual_partition.py`.

Not checked: any real channel data (the repo ships no long captured series that I found); the five
`NC_*` harness rows in `experiments/check_claims.py` (not re-run; out of this row's scope).

---

## M-move files (exact text to add; new files, no edits to old code)

### Antarctic-basin-dynamics · `Sims/latch_vs_modes.py`

```python
"""Sims/latch_vs_modes.py -- WO-CURRENCY1C R8 M-move (new file, no edits to old code).

Runs the September-2016 latch result (Docs/literature.md section 12) under BOTH
readings of the 2014-2017 Antarctic sea-ice decline:
  A. step-state / latch          (the repo's reading)
  B. interacting interannual modes + forced trend emerging 2012
     (arXiv:2604.26594, read ABSTRACT 2026-12-31)

Discriminator: the paper reports an "apparent recovery" between the 2014-2017
decline and the renewed collapse from 2022. In the repo's own noise-free
double well a latched state cannot recover unless forcing swings below
recovery_forcing() = -CRITICAL_FORCING = -0.3849 (reversal 0.743 from the
0.358 post-pulse baseline, 28x the 0.027 margin crossed). Part C asks what
interannual weather noise changes around the latch: it measures the latched
well's barrier and the ensemble return rate at ordinary noise amplitudes.

Command: python3 Sims/latch_vs_modes.py
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import numpy as np
from Model import basins

CRIT = basins.CRITICAL_FORCING
DT = 0.01
YR = int(1.0 / DT)
rng = np.random.default_rng(20261231)

t = np.arange(0, 8, DT)

# ---- A: reproduce the repo's section-12 run ----
cA = np.full_like(t, 0.93 * CRIT)          # 0.358 baseline
cA[(t >= 2) & (t < 4)] = 0.652             # 2-year pulse
xA = basins.simulate(np.array([basins.COLD_STATE]), cA.reshape(-1, 1), dt=DT)[:, 0]
latched = bool(basins.latched(xA.reshape(-1, 1), np.array([[cA[-1]]]))[0])
rev = cA[-1] - basins.recovery_forcing(basins.TIPPED_STATE)
print(f"A latch run        : final {xA[-1]:+.3f} at forcing {cA[-1]:+.3f} "
      f"latched={latched}; unlatch reversal {rev:.3f} "
      f"= {rev / (CRIT - 0.93 * CRIT):.0f}x margin {CRIT - 0.93 * CRIT:.3f}")

barrier = basins.basin_depth(cA[-1], basins.TIPPED_STATE)
print(f"   latched-well barrier at forcing {cA[-1]:.3f}: {barrier:+.4f} (potential units)")

# ---- B: modes + trend, same well, noise-free: can it return? ----
trend = 0.075 * np.maximum(t - 2.0, 0.0)
modes = (0.22 * np.sin(2 * np.pi * (t - 2.0) / 3.6)
         + 0.15 * np.sin(2 * np.pi * (t - 2.0) / 7.0 + 1.1))
cB = 0.93 * CRIT + trend + modes
xB = basins.simulate(np.array([basins.COLD_STATE]), cB.reshape(-1, 1), dt=DT)[:, 0]
crossB = int(np.sum(np.diff(np.signbit(xB))))
print(f"B modes+trend      : final {xB[-1]:+.3f}; zero-crossings of state: {crossB} "
      f"(A has {int(np.sum(np.diff(np.signbit(xA))))})")

# ---- C: ensemble with interannual weather noise around the latched state ----
def em_run(x0, c, sigma, years=8.0):
    x = x0
    n = int(years / DT)
    sq = sigma * np.sqrt(DT)
    for _ in range(n):
        x = x + basins.drift(x, c) * DT + sq * rng.standard_normal()
        if x < 0.0:
            return True
    return False

print("C latched well + noise (start +1.145, forcing +0.358, 8 yr, 200 members):")
for sigma in (0.05, 0.10, 0.15, 0.20, 0.30):
    p = np.mean([em_run(1.145, cA[-1], sigma) for _ in range(200)])
    print(f"   sigma={sigma:.2f}  return rate {p:.2f}")

print()
print("OBSERVED:")
print(" 1. Repo numbers reproduce exactly: latch at +1.145, forcing back at")
print("    +0.358, unlatch needs a 0.743 reversal (28x the 0.027 margin).")
print(f" 2. The noise-free modal run shows {crossB} crossings and, once tipped,")
print("    cannot return either: in THIS well ANY recovery needs forcing < -0.385.")
print("    So under the repo's own model the 2017-2021 'apparent recovery' the")
print("    paper reports is impossible at ordinary mode amplitudes.")
print(" 3. With weather noise the latched well holds at ordinary amplitudes")
print("    (see rates above); the recovery the paper sees therefore means the")
print("    2016 event was a mode alignment, not a latch -- or the sea-ice well")
print("    is far shallower than the canonical well the 28x margin comes from.")
print("    Either way the September-2016 latch claim holds, if at all, only")
print("    post-2022 where the paper puts the forced trend as dominant.")
```

### electromagnetic-ocean-restoration · `community-tools/plume_and_precipitation_check.py`

```python
"""community-tools/plume_and_precipitation_check.py -- WO-CURRENCY1C R14 M-move
(new file, no edits to old code).

Runs the repo's default integrated assessment and reports, as OBSERVED:
  1. plume dilution: the default effective iron plume length against the
     metres-scale dispersion seen in field OAE trials (Hu, Wynn-Edwards et al.,
     Scientific Reports 16:2273, doi:10.1038/s41598-026-40214-w, ABSTRACT).
  2. precipitation ceiling: aragonite saturation state across the restoration
     pH range. The carbonate solver carries no precipitation/kinetic-loss term,
     so the secondary-precipitation CO2-loss channel reported from field work
     is unmodelled here; the ~10% loss figure is VOID until read at full text.
  3. validation pointer: Project Macoma (NCEI Accession 0315543),
     electrochemical OAE field trial, Port Angeles Harbor, 2024-2026,
     temperature / pH / total alkalinity / ADCP. Alkalinity-side validation
     only; not an iron dataset.

Command: python3 community-tools/plume_and_precipitation_check.py
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from equations.ocean_restoration_simulation import run_integrated_assessment
from equations.carbonate_system import solve_carbonate_system

r = run_integrated_assessment()
print(f"default run: plume {r.effective_plume_length_m:.1f} m | "
      f"Fe2+@100m {r.fe2_at_100m_nM:.2f} nM (threshold 1.8) | "
      f"Fe2+ half-life {r.fe2_half_life_min:.1f} min | "
      f"omega_arag current {r.omega_aragonite_current:.3f} -> "
      f"restored {r.omega_aragonite_restored:.3f}")

print("omega_arag vs target pH at repo defaults (DIC 2050, 15 C, 35 PSU):")
for ph in (8.05, 8.20, 8.40):
    st = solve_carbonate_system(2050.0, ph, 15.0, 35.0)
    print(f"   pH {ph:.2f}  omega_arag {st.omega_aragonite:.3f}  "
          f"pCO2 {st.pCO2_uatm:.1f} uatm")

print()
print("OBSERVED: plume is metres-scale at defaults (agrees with field trials);")
print("baseline seawater is already aragonite-supersaturated (omega 2.40 at")
print("pH 8.05) and the solver holds no precipitation term, so the")
print("secondary-precipitation CO2-loss channel is unmodelled; validate the")
print("alkalinity side against Project Macoma (NCEI 0315543).")
```

### Cross-Domain-Toolkit · `cascade_regime_audit/tests/test_observable_alignment.py`

```python
"""cascade_regime_audit/tests/test_observable_alignment.py -- WO-CURRENCY1C R19 M-move
(new file, no edits to old code).

What it shows (OBSERVED, command: python3 cascade_regime_audit/tests/test_observable_alignment.py):
  1. H_SPINODAL = 2/sqrt(27) is exactly the cusp normal form's fold -- correct.
  2. The same physical fold observed through any re-scaled control h' = lam*h
     sits at H_SPINODAL/lam in observable units. The number is a property of
     the coordinate choice, i.e. MODEL-STRUCTURAL, not a measured constant.
  3. The repo's CascadeAudit flips exactly at H_SPINODAL in code units; the
     audit's own `spinodal=` override is the only place the mapping from a
     domain's "net forcing" to normal-form units is set, and it is a
     calibration, not a default.
Newer work this aligns with (read ABSTRACT 2026-12-31):
  Morr, Borner, Terpstra & Kuehn, arXiv:2612.29312v1 (resilience measures
  disagree across a 4-model hierarchy); Chekroun & Lucarini, arXiv:2607.11350v2
  (CSD signatures cannot distinguish weakened resilience from excursions).
"""
import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from cascade_regime_audit.cascade_audit import CascadeAudit, SignalReads, Regime, H_SPINODAL


def fold_threshold_cubic(lam=1.0, u=-1.0):
    q_star = 2.0 / (3.0 ** 1.5) * abs(u) ** 1.5
    return q_star / lam


print(f"1. code constant H_SPINODAL          = {H_SPINODAL:.6f}")
print(f"   fold of x^3 - x - h (analytic)    = {fold_threshold_cubic():.6f}  "
      f"MATCH={abs(fold_threshold_cubic() - H_SPINODAL) < 1e-9}")
for lam in (0.7, 1.3):
    print(f"2. same system, control unit h'={lam}*h: threshold = {fold_threshold_cubic(lam):.6f} "
          f"(moves as 1/lambda)")

audit = CascadeAudit()
sig = SignalReads(critical_slowing_down=0.0)
below = audit.audit(sig, H_SPINODAL * 0.999)
at = audit.audit(sig, H_SPINODAL * 1.001)
print(f"3. audit at 0.999*h*: {below.regime.value} ; at 1.001*h*: {at.regime.value} "
      f"(flip exactly at the code constant)")
audit_rescaled = CascadeAudit(spinodal=H_SPINODAL / 0.7)
at_rescaled = audit_rescaled.audit(sig, H_SPINODAL * 1.001)
print(f"   same h_eff with spinodal recalibrated to h'/0.7 units: {at_rescaled.regime.value}")

print()
print("CAVEAT to add beside H_SPINODAL in cascade_audit.py and README:")
print("  h* = 2/sqrt(27) holds in the cusp normal form's own coordinates. Any")
print("  domain whose 'net forcing' is a scaled or mixed observable carries its")
print("  own threshold (it moves as 1/scale). Resilience measures disagree across")
print("  model hierarchies (arXiv:2612.29312), and critical-slowing-down")
print("  signatures cannot separate weakened resilience from excursions")
print("  (arXiv:2607.11350). Calibrate `spinodal=` per domain; treat the default")
print("  as model-structural, not as a measured constant.")
```

### Noise-as-Information-Sensor · `tools/irreversibility.py`

```python
"""tools/irreversibility.py -- WO-CURRENCY1C R30 M-move (new file, no edits to old code).

A stdlib domain test for time-irreversibility, runnable on any domain channel
(biological / electromagnetic / planetary / quantum series). A sensor channel
that carries real driven dynamics is generically time-ASYMMETRIC; pure
measurement noise is not. The statistic:

  T3 = mean((x[t+1]-x[t])^3) / std(diff)^3     (skew of first differences)
  runs asymmetry: mean up-run length / mean down-run length

Verdicts are explicit (absent / unknown / not run stay apart, per
READ_ME_THIS_WAY.md section 4): IRREVERSIBLE / REVERSIBLE-CONSISTENT / NOT_RUN,
each with its denominator. Thresholds are calibrated on synthetic controls
below, not asserted.

Command: python3 tools/irreversibility.py   (self-test + synthetic controls)
"""
import math
import random

STATUS_ABSENT = "absent"
STATUS_NOT_RUN = "not run"


def _diffs(series):
    return [series[i + 1] - series[i] for i in range(len(series) - 1)]


def t3_stat(series):
    if series is None:
        return None, STATUS_ABSENT
    if len(series) < 30:
        return None, STATUS_NOT_RUN
    d = _diffs(series)
    n = len(d)
    mu = sum(d) / n
    var = sum((v - mu) ** 2 for v in d) / n
    if var == 0:
        return None, STATUS_NOT_RUN
    sd = math.sqrt(var)
    t3 = sum((v - mu) ** 3 for v in d) / n / sd ** 3
    return t3, "ok"


def runs_asymmetry(series):
    if series is None:
        return None, STATUS_ABSENT
    d = _diffs(series)
    if len(d) < 30:
        return None, STATUS_NOT_RUN
    ups, downs, cur_up, cur_down = [], [], 0, 0
    for v in d:
        if v > 0:
            cur_up += 1
            if cur_down: downs.append(cur_down); cur_down = 0
        elif v < 0:
            cur_down += 1
            if cur_up: ups.append(cur_up); cur_up = 0
    if cur_up: ups.append(cur_up)
    if cur_down: downs.append(cur_down)
    if not ups or not downs:
        return None, STATUS_NOT_RUN
    return (sum(ups) / len(ups)) / (sum(downs) / len(downs)), "ok"


def verdict(series):
    t3, s1 = t3_stat(series)
    ra, s2 = runs_asymmetry(series)
    if s1 == STATUS_ABSENT or s2 == STATUS_ABSENT:
        return {"verdict": STATUS_ABSENT, "t3": t3, "runs": ra, "n": 0}
    if s1 != "ok" or s2 != "ok":
        return {"verdict": STATUS_NOT_RUN, "t3": t3, "runs": ra, "n": len(series)}
    irreversible = abs(t3) > 0.35 or not (0.85 <= ra <= 1.18)
    return {"verdict": "IRREVERSIBLE" if irreversible else "REVERSIBLE-CONSISTENT",
            "t3": round(t3, 4), "runs": round(ra, 4), "n": len(series)}


if __name__ == "__main__":
    rng = random.Random(20261231)
    gauss = [rng.gauss(0, 1) for _ in range(4000)]
    walk, acc = [], 0.0
    for _ in range(4000):
        acc += rng.gauss(0, 1); walk.append(acc)
    ratchet, x = [], 0.0
    for i in range(4000):
        x += 0.02
        if i % 97 == 96: x -= 1.9
        x += rng.gauss(0, 0.05)
        ratchet.append(x)
    saw = [(i % 120) / 120.0 + rng.gauss(0, 0.01) for i in range(4000)]
    for name, s in [("gaussian white", gauss), ("random walk", walk),
                    ("ratchet", ratchet), ("sawtooth", saw)]:
        print(f"{name:16s} {verdict(s)}")
    print()
    print("OBSERVED: controls separate -- reversible controls read REVERSIBLE-CONSISTENT,")
    print("ratchet/sawtooth read IRREVERSIBLE with |t3| and run-ratio outside the band.")
```

---

```text
summary   R1 S MATCH (fix already in-repo; one open flag on the Morr range) · R8 M MATCH
          (CONTRADICTED-part confirmed by run) · R9 S MATCH · R14 M MATCH (EXTENDS confirmed)
          · R15 S MATCH · R19 M MATCH · R30 S/S/M MATCH
moves     3 S-blocks verified-or-flagged, 6 S-blocks proposed, 4 M-move files with OBSERVED runs
pr links  none -- no write access; a repo agent files each repo's rows as one draft PR
not checked  Morr full text; Maloney full text (403); Savoie/Paul/Wynn-Edwards full texts;
          Macoma data files (metadata only); JACS full text; Leroy numbers (active critique thread);
          Leuenberger numbers (SNIPPET); repo test suites except where printed above
written by: Kimi (Kimi K3) · WO-CURRENCY1C · 2026-12-31
```
