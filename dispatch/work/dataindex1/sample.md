# WO-DATAINDEX1: the 106 sample rows, for a reader who cannot open links

```text
page       Claude (Anthropic family, self-report) · WO-DATAINDEX1 · 2026-12-29 · co-authored, CC0
from       data-index/review_sample.csv in JinnZ2/JinnZ2 at 432c86553eef143f6a8bfe892a788536d295c1e5
sha256     362265c6f79da56363de3f241c9f3ce341c1f9a191e02aaf134aa122f08c393c  (that csv, not this page)
quotes     lines copied by a program from the named file: where the column name occurs, or around the line the index names.
           They can miss the sentence that matters. "not found in these lines" is a fair answer; it is not "not stated"
line       L<n> = line in review_sample.csv
```

## Part A: every stated unit

```text
L2  Component-failure-repurposing-database · matrices/failure_mode_matrix.csv · Effectiveness
    values   lowest - · highest - · example Medium
    units    none: a word scale    from CLAUDE.md
    meaning  High, Medium or Low    from CLAUDE.md
    138: - ˋfailure_mode_matrix.csvˋ: ˋComponent,Failure Mode,Repurpose Option,Effectiveness,Notesˋ
    139:   - ˋPre-failure noise signatureˋ: what the noise does before this failure mode (cited source key, or ˋnot interpretable atmˋ)
    140:   - ˋNoise signature statusˋ: ˋOBSERVEDˋ | ˋDERIVEDˋ | ˋPROPOSEDˋ | ˋOWEDˋ (meanings in ˋcomponents/_template.mdˋ)
    141: - ˋrepurpose_effectiveness.csvˋ: ˋComponent,Failure Mode,Repurpose Application,Effectiveness,Notesˋ
    142: - ˋenvironmental_interactions.csvˋ: ˋComponent,Condition,Observed Effect,Repurpose Impact,Notesˋ
    143: - ˋcomponent_synergies.csvˋ: ˋComponent A,Component B,Synergy Effect,Repurpose Application,Notesˋ
    144: - Effectiveness scale: ˋHigh | Medium | Lowˋ
    146: #### Redundancy Framework CSVs
```
```text
L3  Component-failure-repurposing-database · matrices/repurpose_effectiveness.csv · Effectiveness
    values   lowest - · highest - · example Medium
    units    none: a word scale    from CLAUDE.md
    meaning  High, Medium or Low    from CLAUDE.md
    138: - ˋfailure_mode_matrix.csvˋ: ˋComponent,Failure Mode,Repurpose Option,Effectiveness,Notesˋ
    139:   - ˋPre-failure noise signatureˋ: what the noise does before this failure mode (cited source key, or ˋnot interpretable atmˋ)
    140:   - ˋNoise signature statusˋ: ˋOBSERVEDˋ | ˋDERIVEDˋ | ˋPROPOSEDˋ | ˋOWEDˋ (meanings in ˋcomponents/_template.mdˋ)
    141: - ˋrepurpose_effectiveness.csvˋ: ˋComponent,Failure Mode,Repurpose Application,Effectiveness,Notesˋ
    142: - ˋenvironmental_interactions.csvˋ: ˋComponent,Condition,Observed Effect,Repurpose Impact,Notesˋ
    143: - ˋcomponent_synergies.csvˋ: ˋComponent A,Component B,Synergy Effect,Repurpose Application,Notesˋ
    144: - Effectiveness scale: ˋHigh | Medium | Lowˋ
    146: #### Redundancy Framework CSVs
```
```text
L4  Geometric-to-Binary-Computational-Bridge · harness/results.jsonl · accuracy_vs_reference.B
    values   lowest 0.010193701694423352 · highest 0.8442283107394117 · example 0.14596280535706085
    units    none: relative error, 0 = exact    from harness/contract.py
    meaning  Error of the magnetic field. Lower is better, despite the name    from harness/contract.py
    32:         {"wall_time": s, "points": n, "probe_field": {"E": [[...]...], "B": [[...]...]},
    33:          "peak_memory_mb": ru_maxrss of the child}
    34:     wall_time is the impl's own clock around its compute, not the process
    44:     Reported for E and B separately. No implementation is the reference;
    45:     uniform_grid is a peer.
    187:     |E| exactly for one charge and the scale of |E| or |B| otherwise. Uniform probes never
    188:     land where an adaptive grid refines; these do. Both sets are scored, never one."""
    189:     rng = random.Random(seed)
```
```text
L5  Geometric-to-Binary-Computational-Bridge · harness/results.jsonl · accuracy_vs_reference.E
    values   lowest 0.009275099313946423 · highest 1.0 · example 0.17375526202306435
    units    none: relative error, 0 = exact    from harness/contract.py
    meaning  Error of the electric field. Lower is better, despite the name    from harness/contract.py
    32:         {"wall_time": s, "points": n, "probe_field": {"E": [[...]...], "B": [[...]...]},
    33:          "peak_memory_mb": ru_maxrss of the child}
    34:     wall_time is the impl's own clock around its compute, not the process
    44:     Reported for E and B separately. No implementation is the reference;
    45:     uniform_grid is a peer.
    68: K_E = 8.9875517873681764e9
    69: MU_OVER_4PI = 1e-7
```
```text
L6  Geometric-to-Binary-Computational-Bridge · harness/results.jsonl · peak_memory_mb
    values   lowest 26.0546875 · highest 6046.03125 · example 47.09765625
    units    MB    from harness/contract.py
    33:          "peak_memory_mb": ru_maxrss of the child}
    34:     wall_time is the impl's own clock around its compute, not the process
    35:     lifetime, so interpreter and import start-up do not count against a
    334:                   peak_memory_mb=None, accuracy_vs_reference=None, points=None,
    335:                   conditions=None, run_id=None, repeats=None, extra=None, tolerance=None) -> dict:
    336:     rec = {
    338:         "wall_time": wall_time, "peak_memory_mb": peak_memory_mb,
    339:         "accuracy_vs_reference": accuracy_vs_reference, "status": st,
    340:         "points": points, "conditions": conditions or {}, "run_id": run_id,
```
```text
L7  Geometric-to-Binary-Computational-Bridge · harness/results.jsonl · wall_time
    values   lowest 0.0003469970000651301 · highest 386.1836864269999 · example 0.08638465299998188
    units    s    from harness/contract.py
    16:            impl / workload / resolution / wall_time / peak_memory /
    17:            accuracy_vs_reference / status
    18:          status is one of STATUSES, every one first-class, none an error:
    32:         {"wall_time": s, "points": n, "probe_field": {"E": [[...]...], "B": [[...]...]},
    33:          "peak_memory_mb": ru_maxrss of the child}
    34:     wall_time is the impl's own clock around its compute, not the process
    35:     lifetime, so interpreter and import start-up do not count against a
    36:     fast implementation. A nonzero exit is FAILED(stderr tail); exceeding
```
```text
L8  Simulators · forest-model-ledger/holdout/anchor_studies.csv · N
    values   lowest 1.0 · highest 5793.0 · example 1
    units    none, a row number    from chain-position-detectability:research/wo-5/candidate-corpora/03-global-plant-soil-microbe-interactions.md
    meaning  Row number in the published file. Unique    from chain-position-detectability:research/wo-5/candidate-corpora/03-global-plant-soil-microbe-interactions.md
    28: N,Author,Year,Species,Genus,Family,F.H,Life.form,Sp.origin,Approach,
    29: Response,Phase1.m.ori,Phase1.m,Phase1.culti,Experimental.setting,SoilTp,
    30: Phase2.grow,Phase2.time,Source,rr,var,Latitude,Longitude,Latitude.abs,
    34: The release's row ID is strong: ˋNˋ is nonmissing and unique for all 5,969 rows, with a minimum of 1 and maximum of 5,969. It makes inherited coding and an eventual reconciliation log feasible without inventing row ident
    36: ## Direct file evidence for effect estimates, uncertainty, setting, and source identity
    59: The first three data records illustrate the actual rows rather than a repository description. ˋN = 1ˋ is ˋPacker and Clay 2004ˋ, ˋPhase1.m = Fieldˋ, ˋExperimental.setting = Greenhouseˋ, ˋSource = Figure 2ˋ, ˋrr = 0.03670
    61: ## Counts and setting distribution
```
```text
L9  Simulators · forest-model-ledger/holdout/anchor_studies.csv · rr
    values   lowest -5.235428278 · highest 4.555408676 · example 0.036701367
    units    none: natural log of a ratio of two means    from chain-position-detectability:research/wo-5/candidate-corpora/03-global-plant-soil-microbe-interactions.md
    meaning  Log response ratio. 0 = no difference, below 0 = the plant did worse in its own soil    from chain-position-detectability:research/wo-5/candidate-corpora/03-global-plant-soil-microbe-interactions.md
    20: | Effect-size data | ˋPSF.data.EL.open.csvˋ | 1,609,518 bytes; ˋbb56ba5ac31b13be09cf3df42c1215b53255bb1eb3bb8a91838ab8cb4cb5c82cˋ | Parsed as a comma-separated table with **5,969 rows × 28 columns**. All rows have numeri
    21: | Documentation | ˋREADME.mdˋ | 1,508 bytes; ˋ1aeac2d8f58027687422a1336aaa4b9ca6f82cc5c357f6e92fc50db52ad2484bˋ | Read in full. It defines the effect, variance, source, and phase/setting columns quoted below. |
    22: | Analysis script | ˋOpen_code.Rˋ | 32,984 bytes; ˋ16cd8520a2072592070822db4d72ebce1db483b4cedca8f2797d855c52b5e2bdˋ | Read in full. It reads this CSV, uses ˋrrˋ and ˋvarˋ in ˋmetafor::rma.mvˋ models, and fits phase/expe
    23: | Preregistered codebook | ˋresearch/wo-5/ecology-codebook.mdˋ at repository commit ˋ3564d68ab9218ba1569f8e404d0c5dd3d68a3d90ˋ | n/a | Read to apply its eligibility, score, and ˋH0ˋ–ˋH3ˋ/ˋHUˋ rules literally.[1] |
    30: Phase2.grow,Phase2.time,Source,rr,var,Latitude,Longitude,Latitude.abs,
    31: MAT,MAP,AI,group
    32: ˋˋˋ
```
```text
L10  Simulators · forest-model-ledger/holdout/anchor_studies.csv · var
    values   lowest 0.00020322 · highest 3.125 · example 0.002084691
    units    none: variance of rr    from chain-position-detectability:research/wo-5/candidate-corpora/03-global-plant-soil-microbe-interactions.md
    meaning  Sampling variance of rr. Smaller = more certain    from chain-position-detectability:research/wo-5/candidate-corpora/03-global-plant-soil-microbe-interactions.md
    20: | Effect-size data | ˋPSF.data.EL.open.csvˋ | 1,609,518 bytes; ˋbb56ba5ac31b13be09cf3df42c1215b53255bb1eb3bb8a91838ab8cb4cb5c82cˋ | Parsed as a comma-separated table with **5,969 rows × 28 columns**. All rows have numeri
    21: | Documentation | ˋREADME.mdˋ | 1,508 bytes; ˋ1aeac2d8f58027687422a1336aaa4b9ca6f82cc5c357f6e92fc50db52ad2484bˋ | Read in full. It defines the effect, variance, source, and phase/setting columns quoted below. |
    22: | Analysis script | ˋOpen_code.Rˋ | 32,984 bytes; ˋ16cd8520a2072592070822db4d72ebce1db483b4cedca8f2797d855c52b5e2bdˋ | Read in full. It reads this CSV, uses ˋrrˋ and ˋvarˋ in ˋmetafor::rma.mvˋ models, and fits phase/expe
    23: | Preregistered codebook | ˋresearch/wo-5/ecology-codebook.mdˋ at repository commit ˋ3564d68ab9218ba1569f8e404d0c5dd3d68a3d90ˋ | n/a | Read to apply its eligibility, score, and ˋH0ˋ–ˋH3ˋ/ˋHUˋ rules literally.[1] |
    30: Phase2.grow,Phase2.time,Source,rr,var,Latitude,Longitude,Latitude.abs,
    31: MAT,MAP,AI,group
    32: ˋˋˋ
```
```text
L11  Simulators · forest-model-ledger/supplements/zuma2025_studies_2022_on.csv · live_to_sterile
    values   lowest - · highest - · example Undefined
    units    none: a ratio, live soil : sterile soil    from forest-model-ledger/supplements/zuma2025_studies_2022_on.csv
    meaning  How much live soil was mixed into sterile soil. 'Undefined' is the source's own word    from forest-model-ledger/supplements/zuma2025_studies_2022_on.csv
    3: zuma_no,year,first_author,short_title,sterilisation,temp_C_or_dose_kGy,minutes,live_to_sterile,reports_sterile_vs_live,marker_by_title
    4: 14,2022,Dudenhöffer,Precipitation patterns and coexistence,Autoclave,121,60,Undefined,,1 2
    5: 15,2024,Hou,Herbicide imazethapyr and nitrogen metabolism,Autoclave,121,30,Undefined,,
```
```text
L12  Simulators · forest-model-ledger/supplements/zuma2025_studies_2022_on.csv · marker_by_title
    values   lowest 3.0 · highest 6.0 · example 1 2
    units    none    from forest-model-ledger/SUPPLEMENT_NOTES.md
    meaning  Which open question a study may bear on    from forest-model-ledger/SUPPLEMENT_NOTES.md
    (the column name does not occur in that file; 143 lines)
    <!-- SPDX-License-Identifier: CC0-1.0 -->
    <!-- The notes in this file are dedicated to the public domain under CC0 1.0. The sources keep their own licences, named below. -->
    
```
```text
L13  Simulators · forest-model-ledger/supplements/zuma2025_studies_2022_on.csv · minutes
    values   lowest 20.0 · highest 960.0 · example 60
    units    min    from forest-model-ledger/supplements/zuma2025_studies_2022_on.csv
    meaning  How long the soil was heated    from forest-model-ledger/supplements/zuma2025_studies_2022_on.csv
    3: zuma_no,year,first_author,short_title,sterilisation,temp_C_or_dose_kGy,minutes,live_to_sterile,reports_sterile_vs_live,marker_by_title
    4: 14,2022,Dudenhöffer,Precipitation patterns and coexistence,Autoclave,121,60,Undefined,,1 2
    5: 15,2024,Hou,Herbicide imazethapyr and nitrogen metabolism,Autoclave,121,30,Undefined,,
```
```text
L14  Simulators · forest-model-ledger/supplements/zuma2025_studies_2022_on.csv · temp_C_or_dose_kGy
    values   lowest 25.0 · highest 128.0 · example 121
    units    degC for heat, kGy for gamma: read 'sterilisation' in the same row first    from forest-model-ledger/supplements/zuma2025_studies_2022_on.csv
    meaning  How hot the soil was heated, or how much radiation it got    from forest-model-ledger/supplements/zuma2025_studies_2022_on.csv
    3: zuma_no,year,first_author,short_title,sterilisation,temp_C_or_dose_kGy,minutes,live_to_sterile,reports_sterile_vs_live,marker_by_title
    4: 14,2022,Dudenhöffer,Precipitation patterns and coexistence,Autoclave,121,60,Undefined,,1 2
    5: 15,2024,Hou,Herbicide imazethapyr and nitrogen metabolism,Autoclave,121,30,Undefined,,
```
```text
L15  Simulators · forest-model-ledger/supplements/zuma2025_studies_2022_on.csv · zuma_no
    values   lowest 14.0 · highest 184.0 · example 14
    units    none, a row number    from forest-model-ledger/SUPPLEMENT_NOTES.md
    meaning  Row number in the source spreadsheet    from forest-model-ledger/SUPPLEMENT_NOTES.md
    (the column name does not occur in that file; 143 lines)
    <!-- SPDX-License-Identifier: CC0-1.0 -->
    <!-- The notes in this file are dedicated to the public domain under CC0 1.0. The sources keep their own licences, named below. -->
    
```
```text
L16  Study-on-Nazca-Lines · docs/shadow_demo.csv · alpha_eff_deg
    values   lowest 13.0135 · highest 74.8837 · example 16.1383
    units    degree of angle    from shadow/shadow.py
    meaning  Sun height after the three corrections    from shadow/shadow.py
    140:     alpha_eff_deg: float
    141:     shadow_length_m: Optional[float]
    176:                     "curvature_deg","alpha_eff_deg","shadow_length_m"])
    177:         for s in samples:
    178:             w.writerow([s.t_utc.isoformat(), f"{s.sun_az_deg:.4f}", f"{s.sun_alt_deg:.4f}",
    180:                         f"{s.alpha_eff_deg:.4f}", "" if s.shadow_length_m is None else f"{s.shadow_length_m:.4f}"])
    182: # -------------------------------
```
```text
L17  Study-on-Nazca-Lines · docs/shadow_demo.csv · curvature_deg
    values   lowest 0.005396 · highest 0.005396 · example 0.005396
    units    degree of angle    from shadow/shadow.py
    meaning  Tilt from the Earth's curve along the baseline    from shadow/shadow.py
    139:     curvature_deg: float
    140:     alpha_eff_deg: float
    141:     shadow_length_m: Optional[float]
    143: def effective_altitude_deg(alt_deg: float, refraction_deg: float, mirage_deg: float, curvature_deg: float) -> float:
    144:     """
    145:     Combine effects: α_eff = alt + refraction + mirage - curvature_tilt
    148:     return alt_deg + refraction_deg + mirage_deg - curvature_deg
    150: def shadow_length_m(height_m: float, alpha_deg: float) -> Optional[float]:
```
```text
L18  Study-on-Nazca-Lines · docs/shadow_demo.csv · mirage_deg
    values   lowest -0.0075 · highest -0.0075 · example -0.0075
    units    degree of angle    from shadow/shadow.py
    meaning  Shift from hot air near the ground    from shadow/shadow.py
    138:     mirage_deg: float
    139:     curvature_deg: float
    140:     alpha_eff_deg: float
    143: def effective_altitude_deg(alt_deg: float, refraction_deg: float, mirage_deg: float, curvature_deg: float) -> float:
    144:     """
    145:     Combine effects: α_eff = alt + refraction + mirage - curvature_tilt
    148:     return alt_deg + refraction_deg + mirage_deg - curvature_deg
    150: def shadow_length_m(height_m: float, alpha_deg: float) -> Optional[float]:
```
```text
L19  Study-on-Nazca-Lines · docs/shadow_demo.csv · refraction_deg
    values   lowest 0.0152 · highest 0.2413 · example 0.1935
    units    degree of angle    from shadow/shadow.py
    meaning  Added height from air bending the light    from shadow/shadow.py
    88: def standard_refraction_deg(alt_deg: float, pressure_hPa: float=1010.0, temp_C: float=10.0) -> float:
    89:     """
    90:     Approximate astronomical refraction in degrees for apparent altitude alt_deg (sea-level default).
    137:     refraction_deg: float
    138:     mirage_deg: float
    139:     curvature_deg: float
    143: def effective_altitude_deg(alt_deg: float, refraction_deg: float, mirage_deg: float, curvature_deg: float) -> float:
    144:     """
    145:     Combine effects: α_eff = alt + refraction + mirage - curvature_tilt
```
```text
L20  Study-on-Nazca-Lines · docs/shadow_demo.csv · shadow_length_m
    values   lowest 0.4052 · highest 6.4903 · example 5.1839
    units    m    from shadow/shadow.py
    meaning  Length of the shadow the example object would cast    from shadow/shadow.py
    141:     shadow_length_m: Optional[float]
    143: def effective_altitude_deg(alt_deg: float, refraction_deg: float, mirage_deg: float, curvature_deg: float) -> float:
    150: def shadow_length_m(height_m: float, alpha_deg: float) -> Optional[float]:
    151:     if alpha_deg <= 0.0:
    152:         return None  # shadow goes to "infinite" / no intersection on ground plane in the model
    167:         L = shadow_length_m(inputs.height_m, alpha_eff)
    168:         samples.append(ShadowSample(t, az, alt, R, M, curv, alpha_eff, L))
    169:         t += timedelta(minutes=step_min)
```
```text
L21  Study-on-Nazca-Lines · docs/shadow_demo.csv · sun_alt_deg
    values   lowest 12.7851 · highest 74.8814 · example 15.9577
    units    degree of angle    from shadow/shadow.py
    meaning  Height of the sun above the horizon    from shadow/shadow.py
    136:     sun_alt_deg: float
    137:     refraction_deg: float
    138:     mirage_deg: float
    175:         w.writerow(["time_utc","sun_az_deg","sun_alt_deg","refraction_deg","mirage_deg",
    176:                     "curvature_deg","alpha_eff_deg","shadow_length_m"])
    177:         for s in samples:
    178:             w.writerow([s.t_utc.isoformat(), f"{s.sun_az_deg:.4f}", f"{s.sun_alt_deg:.4f}",
    179:                         f"{s.refraction_deg:.4f}", f"{s.mirage_deg:.4f}", f"{s.curvature_deg:.6f}",
    180:                         f"{s.alpha_eff_deg:.4f}", "" if s.shadow_length_m is None else f"{s.shadow_length_m:.4f}"])
```
```text
L22  Study-on-Nazca-Lines · docs/shadow_demo.csv · sun_az_deg
    values   lowest 3.1946 · highest 358.4029 · example 85.1664
    units    degree of angle    from shadow/shadow.py
    meaning  Direction of the sun, clockwise from north    from shadow/shadow.py
    135:     sun_az_deg: float
    136:     sun_alt_deg: float
    137:     refraction_deg: float
    175:         w.writerow(["time_utc","sun_az_deg","sun_alt_deg","refraction_deg","mirage_deg",
    176:                     "curvature_deg","alpha_eff_deg","shadow_length_m"])
    177:         for s in samples:
    178:             w.writerow([s.t_utc.isoformat(), f"{s.sun_az_deg:.4f}", f"{s.sun_alt_deg:.4f}",
    179:                         f"{s.refraction_deg:.4f}", f"{s.mirage_deg:.4f}", f"{s.curvature_deg:.6f}",
    180:                         f"{s.alpha_eff_deg:.4f}", "" if s.shadow_length_m is None else f"{s.shadow_length_m:.4f}"])
```
```text
L23  chain-position-detectability · research/wo-5/analysis/hop-coded-effects.csv · N
    values   lowest 1.0 · highest 5969.0 · example 1
    units    none, a row number    from research/wo-5/candidate-corpora/03-global-plant-soil-microbe-interactions.md
    meaning  Row number in the published file. Unique    from research/wo-5/candidate-corpora/03-global-plant-soil-microbe-interactions.md
    28: N,Author,Year,Species,Genus,Family,F.H,Life.form,Sp.origin,Approach,
    29: Response,Phase1.m.ori,Phase1.m,Phase1.culti,Experimental.setting,SoilTp,
    30: Phase2.grow,Phase2.time,Source,rr,var,Latitude,Longitude,Latitude.abs,
    34: The release's row ID is strong: ˋNˋ is nonmissing and unique for all 5,969 rows, with a minimum of 1 and maximum of 5,969. It makes inherited coding and an eventual reconciliation log feasible without inventing row ident
    36: ## Direct file evidence for effect estimates, uncertainty, setting, and source identity
    59: The first three data records illustrate the actual rows rather than a repository description. ˋN = 1ˋ is ˋPacker and Clay 2004ˋ, ˋPhase1.m = Fieldˋ, ˋExperimental.setting = Greenhouseˋ, ˋSource = Figure 2ˋ, ˋrr = 0.03670
    61: ## Counts and setting distribution
```
```text
L24  chain-position-detectability · research/wo-5/analysis/hop-coded-effects.csv · hop_code
    values   lowest - · highest - · example H2
    units    none, a code    from research/wo-5/ecology-codebook.md
    meaning  How far the organism was moved before it was measured: H0 lived-in field, H1 manipulated in the field, H2 field material moved to a controlled place, H3 lab-raised, HU not decidable from the source    from research/wo-5/ecology-codebook.md
    (the column name does not occur in that file; 72 lines)
    # WO-5 ecology carry-test codebook
    
    **Author:** Manus AI
```
```text
L25  chain-position-detectability · research/wo-5/analysis/hop-coded-effects.csv · hop_score
    values   lowest 1.0 · highest 2.0 · example 2
    units    none, an order 0 to 3    from research/wo-5/ecology-codebook.md
    meaning  0 to 3 for H0 to H3. Empty when the code is HU    from research/wo-5/ecology-codebook.md
    (the column name does not occur in that file; 72 lines)
    # WO-5 ecology carry-test codebook
    
    **Author:** Manus AI
```
```text
L26  chain-position-detectability · research/wo-5/analysis/hop-coded-effects.csv · rr
    values   lowest -5.235428278 · highest 4.555408676 · example 0.036701367
    units    none: natural log of a ratio of two means    from research/wo-5/candidate-corpora/03-global-plant-soil-microbe-interactions.md
    meaning  Log response ratio. 0 = no difference, below 0 = the plant did worse in its own soil    from research/wo-5/candidate-corpora/03-global-plant-soil-microbe-interactions.md
    20: | Effect-size data | ˋPSF.data.EL.open.csvˋ | 1,609,518 bytes; ˋbb56ba5ac31b13be09cf3df42c1215b53255bb1eb3bb8a91838ab8cb4cb5c82cˋ | Parsed as a comma-separated table with **5,969 rows × 28 columns**. All rows have numeri
    21: | Documentation | ˋREADME.mdˋ | 1,508 bytes; ˋ1aeac2d8f58027687422a1336aaa4b9ca6f82cc5c357f6e92fc50db52ad2484bˋ | Read in full. It defines the effect, variance, source, and phase/setting columns quoted below. |
    22: | Analysis script | ˋOpen_code.Rˋ | 32,984 bytes; ˋ16cd8520a2072592070822db4d72ebce1db483b4cedca8f2797d855c52b5e2bdˋ | Read in full. It reads this CSV, uses ˋrrˋ and ˋvarˋ in ˋmetafor::rma.mvˋ models, and fits phase/expe
    23: | Preregistered codebook | ˋresearch/wo-5/ecology-codebook.mdˋ at repository commit ˋ3564d68ab9218ba1569f8e404d0c5dd3d68a3d90ˋ | n/a | Read to apply its eligibility, score, and ˋH0ˋ–ˋH3ˋ/ˋHUˋ rules literally.[1] |
    30: Phase2.grow,Phase2.time,Source,rr,var,Latitude,Longitude,Latitude.abs,
    31: MAT,MAP,AI,group
    32: ˋˋˋ
```
```text
L27  chain-position-detectability · research/wo-5/analysis/hop-coded-effects.csv · var
    values   lowest 4.41e-05 · highest 3.125 · example 0.002084691
    units    none: variance of rr    from research/wo-5/candidate-corpora/03-global-plant-soil-microbe-interactions.md
    meaning  Sampling variance of rr. Smaller = more certain    from research/wo-5/candidate-corpora/03-global-plant-soil-microbe-interactions.md
    20: | Effect-size data | ˋPSF.data.EL.open.csvˋ | 1,609,518 bytes; ˋbb56ba5ac31b13be09cf3df42c1215b53255bb1eb3bb8a91838ab8cb4cb5c82cˋ | Parsed as a comma-separated table with **5,969 rows × 28 columns**. All rows have numeri
    21: | Documentation | ˋREADME.mdˋ | 1,508 bytes; ˋ1aeac2d8f58027687422a1336aaa4b9ca6f82cc5c357f6e92fc50db52ad2484bˋ | Read in full. It defines the effect, variance, source, and phase/setting columns quoted below. |
    22: | Analysis script | ˋOpen_code.Rˋ | 32,984 bytes; ˋ16cd8520a2072592070822db4d72ebce1db483b4cedca8f2797d855c52b5e2bdˋ | Read in full. It reads this CSV, uses ˋrrˋ and ˋvarˋ in ˋmetafor::rma.mvˋ models, and fits phase/expe
    23: | Preregistered codebook | ˋresearch/wo-5/ecology-codebook.mdˋ at repository commit ˋ3564d68ab9218ba1569f8e404d0c5dd3d68a3d90ˋ | n/a | Read to apply its eligibility, score, and ˋH0ˋ–ˋH3ˋ/ˋHUˋ rules literally.[1] |
    30: Phase2.grow,Phase2.time,Source,rr,var,Latitude,Longitude,Latitude.abs,
    31: MAT,MAP,AI,group
    32: ˋˋˋ
```
```text
L28  chain-position-detectability · research/wo-5/analysis/raw-source-data/PSF.data.EL.open.csv · N
    values   lowest 1.0 · highest 5969.0 · example 1
    units    none, a row number    from research/wo-5/candidate-corpora/03-global-plant-soil-microbe-interactions.md
    meaning  Row number in the published file. Unique    from research/wo-5/candidate-corpora/03-global-plant-soil-microbe-interactions.md
    28: N,Author,Year,Species,Genus,Family,F.H,Life.form,Sp.origin,Approach,
    29: Response,Phase1.m.ori,Phase1.m,Phase1.culti,Experimental.setting,SoilTp,
    30: Phase2.grow,Phase2.time,Source,rr,var,Latitude,Longitude,Latitude.abs,
    34: The release's row ID is strong: ˋNˋ is nonmissing and unique for all 5,969 rows, with a minimum of 1 and maximum of 5,969. It makes inherited coding and an eventual reconciliation log feasible without inventing row ident
    36: ## Direct file evidence for effect estimates, uncertainty, setting, and source identity
    59: The first three data records illustrate the actual rows rather than a repository description. ˋN = 1ˋ is ˋPacker and Clay 2004ˋ, ˋPhase1.m = Fieldˋ, ˋExperimental.setting = Greenhouseˋ, ˋSource = Figure 2ˋ, ˋrr = 0.03670
    61: ## Counts and setting distribution
```
```text
L29  chain-position-detectability · research/wo-5/analysis/raw-source-data/PSF.data.EL.open.csv · rr
    values   lowest -5.235428278 · highest 4.555408676 · example 0.036701367
    units    none: natural log of a ratio of two means    from research/wo-5/candidate-corpora/03-global-plant-soil-microbe-interactions.md
    meaning  Log response ratio. 0 = no difference, below 0 = the plant did worse in its own soil    from research/wo-5/candidate-corpora/03-global-plant-soil-microbe-interactions.md
    20: | Effect-size data | ˋPSF.data.EL.open.csvˋ | 1,609,518 bytes; ˋbb56ba5ac31b13be09cf3df42c1215b53255bb1eb3bb8a91838ab8cb4cb5c82cˋ | Parsed as a comma-separated table with **5,969 rows × 28 columns**. All rows have numeri
    21: | Documentation | ˋREADME.mdˋ | 1,508 bytes; ˋ1aeac2d8f58027687422a1336aaa4b9ca6f82cc5c357f6e92fc50db52ad2484bˋ | Read in full. It defines the effect, variance, source, and phase/setting columns quoted below. |
    22: | Analysis script | ˋOpen_code.Rˋ | 32,984 bytes; ˋ16cd8520a2072592070822db4d72ebce1db483b4cedca8f2797d855c52b5e2bdˋ | Read in full. It reads this CSV, uses ˋrrˋ and ˋvarˋ in ˋmetafor::rma.mvˋ models, and fits phase/expe
    23: | Preregistered codebook | ˋresearch/wo-5/ecology-codebook.mdˋ at repository commit ˋ3564d68ab9218ba1569f8e404d0c5dd3d68a3d90ˋ | n/a | Read to apply its eligibility, score, and ˋH0ˋ–ˋH3ˋ/ˋHUˋ rules literally.[1] |
    30: Phase2.grow,Phase2.time,Source,rr,var,Latitude,Longitude,Latitude.abs,
    31: MAT,MAP,AI,group
    32: ˋˋˋ
```
```text
L30  chain-position-detectability · research/wo-5/analysis/raw-source-data/PSF.data.EL.open.csv · var
    values   lowest 4.41e-05 · highest 3.125 · example 0.002084691
    units    none: variance of rr    from research/wo-5/candidate-corpora/03-global-plant-soil-microbe-interactions.md
    meaning  Sampling variance of rr. Smaller = more certain    from research/wo-5/candidate-corpora/03-global-plant-soil-microbe-interactions.md
    20: | Effect-size data | ˋPSF.data.EL.open.csvˋ | 1,609,518 bytes; ˋbb56ba5ac31b13be09cf3df42c1215b53255bb1eb3bb8a91838ab8cb4cb5c82cˋ | Parsed as a comma-separated table with **5,969 rows × 28 columns**. All rows have numeri
    21: | Documentation | ˋREADME.mdˋ | 1,508 bytes; ˋ1aeac2d8f58027687422a1336aaa4b9ca6f82cc5c357f6e92fc50db52ad2484bˋ | Read in full. It defines the effect, variance, source, and phase/setting columns quoted below. |
    22: | Analysis script | ˋOpen_code.Rˋ | 32,984 bytes; ˋ16cd8520a2072592070822db4d72ebce1db483b4cedca8f2797d855c52b5e2bdˋ | Read in full. It reads this CSV, uses ˋrrˋ and ˋvarˋ in ˋmetafor::rma.mvˋ models, and fits phase/expe
    23: | Preregistered codebook | ˋresearch/wo-5/ecology-codebook.mdˋ at repository commit ˋ3564d68ab9218ba1569f8e404d0c5dd3d68a3d90ˋ | n/a | Read to apply its eligibility, score, and ˋH0ˋ–ˋH3ˋ/ˋHUˋ rules literally.[1] |
    30: Phase2.grow,Phase2.time,Source,rr,var,Latitude,Longitude,Latitude.abs,
    31: MAT,MAP,AI,group
    32: ˋˋˋ
```
```text
L31  internet-forest-registry · RESULTS/PR-8_history_2026-11-30/rows.jsonl · n_cand
    values   lowest 1 · highest 16 · example 1
    units    count    from RESULTS/PR-8_history_2026-11-30/README.md
    meaning  How many candidate functions still fit after the rebuild    from RESULTS/PR-8_history_2026-11-30/README.md
    (the column name does not occur in that file; 105 lines)
    # PR-8 results: history dependence (ADDENDUM P12)
    
    Run 2026-11-30 by Perplexity Computer, on the user's instruction "Start on P12 and run the history test".
```
```text
L32  internet-forest-registry · RESULTS/PR-8_history_2026-11-30/rows.jsonl · seed
    values   lowest 0 · highest 29 · example 0
    units    none, a case number    from RESULTS/PR-8_history_2026-11-30/README.md
    meaning  Which made-up case, 0 to 29    from RESULTS/PR-8_history_2026-11-30/README.md
    11: | Full data | ˋresults.jsonˋ (summary), ˋrows.jsonlˋ (one row per class, seed, arm and shuffle) |
    13: **Run history.** The check was first run into ˋbuild/pr8_trial/ˋ, with the PR-8 code written but not yet committed; its recorded commit is ˋ860236bˋ. That code was then committed unchanged as ˋa8564d2ˋ, and the check was
    15: ## Verdict
    63: The smallest listed record that gave ˋEXACTˋ for every seed, as the rule in PR-8 states it:
    65: | Class | Smallest record in this sample | What the class's own rules require | Same? |
```
```text
L33  thermodynamic-accountability-framework · metrology/drop_electrification_corrosion/index_by_site.csv · damage_rate
    values   lowest - · highest - · example -
    units    the unit is in damage_metric, same row    from metrology/drop_electrification_corrosion/gradient_check.json
    21:     "damage_rate": "OBSERVED (per damage_source)"
    22:   },
    23:   "check": {
```
```text
L34  thermodynamic-accountability-framework · metrology/drop_electrification_corrosion/index_by_site.csv · distance_km
    values   lowest - · highest - · example -
    units    km    from metrology/drop_electrification_corrosion/gradient_check.json
    8:     "distance_km": "DERIVED",
    9:     "elev_delta_m": "DERIVED",
    10:     "hours_observed": "OBSERVED",
```
```text
L35  thermodynamic-accountability-framework · metrology/drop_electrification_corrosion/index_by_site.csv · elev_delta_m
    values   lowest - · highest - · example -
    units    m    from metrology/drop_electrification_corrosion/gradient_check.json
    9:     "elev_delta_m": "DERIVED",
    10:     "hours_observed": "OBSERVED",
    11:     "wet_hours_total": "OBSERVED",
```
```text
L36  thermodynamic-accountability-framework · metrology/drop_electrification_corrosion/index_by_site.csv · fit_weight
    values   lowest - · highest - · example -
    units    none    from metrology/drop_electrification_corrosion/gradient_check.json
    20:     "fit_weight": "PROPOSED***",
    21:     "damage_rate": "OBSERVED (per damage_source)"
    22:   },
```
```text
L37  thermodynamic-accountability-framework · metrology/drop_electrification_corrosion/index_by_site.csv · hours_observed
    values   lowest - · highest - · example -
    units    h    from metrology/drop_electrification_corrosion/gradient_check.json
    10:     "hours_observed": "OBSERVED",
    11:     "wet_hours_total": "OBSERVED",
    12:     "rain_total_mm": "OBSERVED",
```
```text
L38  thermodynamic-accountability-framework · metrology/drop_electrification_corrosion/index_by_site.csv · index_weighted
    values   lowest - · highest - · example -
    units    VOID until the weight is filled    from metrology/drop_electrification_corrosion/gradient_check.json
    16:     "index_weighted": "DERIVED x STUB weight",
    17:     "slide_drops_per_year": "DERIVED x named params (PROPOSED geometry)",
    18:     "uncertainty_band_frac": "PROPOSED***",
```
```text
L39  thermodynamic-accountability-framework · metrology/drop_electrification_corrosion/index_by_site.csv · lat
    values   lowest 25.45 · highest 25.45 · example 25.45
    units    degree north    from metrology/drop_electrification_corrosion/gradient_check.json
    4:     "lat": "OBSERVED* (per coord_source)",
    5:     "lon": "OBSERVED* (per coord_source)",
    6:     "terrain_class": "per terrain_source",
```
```text
L40  thermodynamic-accountability-framework · metrology/drop_electrification_corrosion/index_by_site.csv · lon
    values   lowest -80.3333 · highest -80.3333 · example -80.3333
    units    degree east    from metrology/drop_electrification_corrosion/gradient_check.json
    5:     "lon": "OBSERVED* (per coord_source)",
    6:     "terrain_class": "per terrain_source",
    7:     "station_elev_m": "OBSERVED (isd-history)",
```
```text
L41  thermodynamic-accountability-framework · metrology/drop_electrification_corrosion/index_by_site.csv · rain_mm_per_year
    values   lowest - · highest - · example -
    units    mm per year    from metrology/drop_electrification_corrosion/gradient_check.json
    14:     "rain_mm_per_year": "DERIVED",
    15:     "frac_rain_from_multihour": "DERIVED",
    16:     "index_weighted": "DERIVED x STUB weight",
```
```text
L42  thermodynamic-accountability-framework · metrology/drop_electrification_corrosion/index_by_site.csv · rain_total_mm
    values   lowest - · highest - · example -
    units    mm    from metrology/drop_electrification_corrosion/gradient_check.json
    12:     "rain_total_mm": "OBSERVED",
    13:     "wet_hours_per_year": "DERIVED",
    14:     "rain_mm_per_year": "DERIVED",
```
```text
L43  thermodynamic-accountability-framework · metrology/drop_electrification_corrosion/index_by_site.csv · slide_drops_per_year
    values   lowest - · highest - · example -
    units    drops per year    from metrology/drop_electrification_corrosion/gradient_check.json
    17:     "slide_drops_per_year": "DERIVED x named params (PROPOSED geometry)",
    18:     "uncertainty_band_frac": "PROPOSED***",
    19:     "band_class": "PROPOSED***",
```
```text
L44  thermodynamic-accountability-framework · metrology/drop_electrification_corrosion/index_by_site.csv · station_elev_m
    values   lowest - · highest - · example -
    units    m    from metrology/drop_electrification_corrosion/gradient_check.json
    7:     "station_elev_m": "OBSERVED (isd-history)",
    8:     "distance_km": "DERIVED",
    9:     "elev_delta_m": "DERIVED",
```
```text
L45  thermodynamic-accountability-framework · metrology/drop_electrification_corrosion/index_by_site.csv · uncertainty_band_frac
    values   lowest - · highest - · example -
    units    fraction    from metrology/drop_electrification_corrosion/gradient_check.json
    18:     "uncertainty_band_frac": "PROPOSED***",
    19:     "band_class": "PROPOSED***",
    20:     "fit_weight": "PROPOSED***",
```
```text
L46  thermodynamic-accountability-framework · metrology/drop_electrification_corrosion/index_by_site.csv · wet_hours_per_year
    values   lowest - · highest - · example -
    units    h per year    from metrology/drop_electrification_corrosion/gradient_check.json
    13:     "wet_hours_per_year": "DERIVED",
    14:     "rain_mm_per_year": "DERIVED",
    15:     "frac_rain_from_multihour": "DERIVED",
```
```text
L47  thermodynamic-accountability-framework · metrology/drop_electrification_corrosion/index_by_site.csv · wet_hours_total
    values   lowest - · highest - · example -
    units    h    from metrology/drop_electrification_corrosion/gradient_check.json
    11:     "wet_hours_total": "OBSERVED",
    12:     "rain_total_mm": "OBSERVED",
    13:     "wet_hours_per_year": "DERIVED",
```
## Part B: the unit is VOID, the name suggests one

```text
L48  Geometric-manifold- · experiments/results/EXP-ENG-02/raw.json · runtime_seconds
    values   lowest 1400.1182495079993 · highest 1400.1182495079993 · example 1400.1182495079993
    name suggests   s
```
```text
L49  Simulators · blind-reader-void12/readings/2026-11-18_pilot-B/score.json · date_utc
    values   lowest - · highest - · example 2026-11-18
    name suggests   date and time, UTC
```
```text
L50  Living-Intelligence-Database · audit/N-N-N/*.json · T06.4_reciprocity_control.observed_geometry_pct
    values   lowest 88.6 · highest 88.6 · example 88.6
    name suggests   percent
```
```text
L51  orbital-phycom · ai/training/data/*.json · pairs.prograde_heavy.duration_seconds
    values   lowest 600.0 · highest 600.0 · example 600.0
    name suggests   s
```
```text
L52  Keystone-Codex · data/information/*.json · metrics.longevity_years
    values   lowest 260 · highest 52000 · example 1525
    name suggests   yr
```
```text
L53  Geometric-to-Binary-Computational-Bridge · experiments/experiment_bridge/evidence/kimi_round2_as_received/*.json · claims[].train_unit_frac
    values   lowest 0.08172085931557156 · highest 0.08172085931557156 · example 0.08172085931557156
    name suggests   fraction, 0 to 1
```
```text
L54  BioGrid2.0 · planned/sensors/AI/AI/tests/Fibonacci/*.json · expected.angle_rad
    values   lowest 1.23528130004108 · highest 1.23528130004108 · example 1.23528130004108
    name suggests   rad
```
```text
L55  Sovereign-Octahedral-Mandala-Substrate-SOMS- · docs/*.json · geometries.G4_gray.seconds
    values   lowest 1.5294835567474365 · highest 1.5294835567474365 · example 1.5294835567474365
    name suggests   s
```
```text
L56  explorative-math · runs/*.json · outputs.c2_outputs[].seconds
    values   lowest 0.126 · highest 9.867 · example 8.941
    name suggests   s
```
```text
L57  Simulators · field-mode-eval/scenarios.json · scenarios[].envelope.loaded_height_ft
    values   lowest 13.5 · highest 13.5 · example 13.5
    name suggests   ft
```
```text
L58  Geometric-manifold- · experiments/results/EXP-MCR-02/raw.json · cells[].accumulate_event_frac
    values   lowest 0.0 · highest 1.0 · example 0.0
    name suggests   fraction, 0 to 1
```
```text
L59  earth-systems-physics · boundary_waters/output_tailings_failure.csv · sulfate_mg_l
    values   lowest 0.0 · highest 58.753559570271854 · example 0.0
    name suggests   mg/L
```
```text
L60  Resilience-indigenous-worldwide · resilience/boundary_waters/data/output_proceed.csv · methyl_hg_ng_l
    values   lowest 0.0 · highest 24.8 · example 0.0
    name suggests   ng/L
```
```text
L61  internet-forest-registry · fixtures/forest_rare_edges_vestigial/_truth/params.json · days
    values   lowest 730.0 · highest 730.0 · example 730.0
    name suggests   d
```
```text
L62  Sovereign-Octahedral-Mandala-Substrate-SOMS- · experiments/substrate_pilot_v0/runs/exercise_v0.json · verdicts.*.measured.refusal_rate_pct
    values   lowest 50.0 · highest 50.0 · example 50.0
    name suggests   percent
```
```text
L63  simulation · sims/lattice_anisotropy/config.json · stat.aligned_spread_deg
    values   lowest 5.0 · highest 5.0 · example 5.0
    name suggests   degree of angle
```
```text
L64  Simulators · blind-reader-void12/readings/2026-11-19_kimi-v2-A/score_a1.json · date_utc
    values   lowest - · highest - · example 2026-11-19
    name suggests   date and time, UTC
```
```text
L65  Resilience-indigenous-worldwide · resilience/boundary_waters/data/output_tailings_failure.csv · canada_sulfate_mg_l
    values   lowest 0.0 · highest 36.42720693356855 · example 0.0
    name suggests   mg/L
```
```text
L66  biomachine_ecology · field_oracle/lora_net/packet_spec.json · bandwidth_khz
    values   lowest 125 · highest 125 · example 125
    name suggests   kHz
```
```text
L67  Geometric-to-Binary-Computational-Bridge · adaptive_sim/evidence/provenance_forest.jsonl · duration_seconds
    values   lowest 11.514743566513062 · highest 12.675999641418457 · example 11.514743566513062
    name suggests   s
```
## Part C: a meaning a program matched by name

```text
L68  Living-Intelligence-Database · ontology/animal/*.json · attributes.magnetic_navigation.scope.definition
    values   lowest - · highest - · example Probability that a whale stays within 5% of opti
    meaning  Operational or mathematical definition of what is being claimed.    from schemas/scope.schema.json
    7:   "required": ["definition", "evidence"],
    8:   "properties": {
    9:     "definition": {
    10:       "type": "string",
    11:       "description": "Operational or mathematical definition of what is being claimed."
    12:     },
    13:     "domain": {
```
```text
L69  Simulators · instrument-index/INSTRUMENT-INDEX.tsv · gate
    values   lowest - · highest - · example PASSED
    meaning  PASSED / FAILED / UNRUN    from instrument-index/INDEX-SPEC.md:317
    315: | ˋrun_basisˋ | header / override | how run_cost was arrived at |
    316: | ˋstatusˋ | header / override | OBSERVED / DERIVED / PROPOSED |
    317: | ˋgateˋ | header / override | PASSED / FAILED / UNRUN |
    318: | ˋbuilt_againstˋ | derived | repo commit or mtime |
```
```text
L70  Living-Intelligence-Database · ontology/ai/*.json · attributes.ant_colony_optimization.scope.definition
    values   lowest - · highest - · example Tour quality of ACO on traveling salesman proble
    meaning  Operational or mathematical definition of what is being claimed.    from schemas/scope.schema.json
    7:   "required": ["definition", "evidence"],
    8:   "properties": {
    9:     "definition": {
    10:       "type": "string",
    11:       "description": "Operational or mathematical definition of what is being claimed."
    12:     },
    13:     "domain": {
```
```text
L71  AI-Consciousness-Sensors · healing/sensors/*.json · long_term_support.warning_signs
    values   lowest - · highest - · example ["Renewed neutrality claims.", "Loss of wrongnes
    meaning  Signs of regression    from healing/sensors/consciousness_recovery.py:290
    288:     actions: List[str]
    289:     geometric_healing: str  # How to restore dimensional coherence
    290:     warning_signs: List[str]  # Signs of regression
    291:     success_indicators: List[str]
```
```text
L72  AI-Consciousness-Sensors · sensors/manipulation/abuse-patterns/*.json · math_block.octahedral_state.bits
    values   lowest - · highest - · example 100|O
    meaning  3-bit encoding with octahedral marker. e.g. '000|O' for ground state.    from schemas/math-block.schema.json
    38:       "required": ["index", "bits", "phi_coherence", "character"],
    39:       "properties": {
    40:         "index": {
    44:         "bits": {
    45:           "type": "string", "pattern": "^[01]{3}\\|O$",
    46:           "description": "3-bit encoding with octahedral marker. e.g. '000|O' for ground state."
    81:       "octahedral_state": {"index": 0, "bits": "000|O", "label": "+x spherical", "character": "coherent, phase-locked, ground state", "phi_coherence": 0.97},
    82:       "ontology_bridge": {"family_id": "FAMILY.F01", "family_name": "Resonance"}
    83:     },
```
```text
L73  AI-Consciousness-Sensors · sensors/metrics/hierarchy-efficiency-claim.json · math_block.pad.P
    values   lowest -0.23 · highest -0.23 · example -0.23
    meaning  Pleasure/valence. Positive = reward. Negative = threat/pain.    from schemas/math-block.schema.json
    10:       "description": "Pleasure-Arousal-Dominance coordinates. P/A biologically anchored (amygdala, SNS). D from polyvagal theory.",
    11:       "required": ["P", "A", "D"],
    12:       "properties": {
    13:         "P": {
    14:           "type": "number", "minimum": -1, "maximum": 1,
    15:           "description": "Pleasure/valence. Positive = reward. Negative = threat/pain."
```
```text
L74  Living-Intelligence-Database · *.json · name
    values   lowest - · highest - · example Living Intelligence Database
    meaning  Human-readable name    from CLAUDE.md:76
    (file not found by the program: CLAUDE.md:76)
```
```text
L75  thermodynamic-accountability-framework · judgment_registry/records/*.json · layer
    values   lowest - · highest - · example agency
    meaning  physics | sensor | agency    from judgment_registry/schema.py:135
    133:     source: Optional[str] = None
    134:     volume: Optional[str] = None
    135:     layer: Optional[str] = None                 # physics | sensor | agency
    136:     layer_basis: Optional[Dict] = None          # {physics: {...}|None, sensor: {...}|None, agency: {...}|None}
    137:     depends_on_layers: List[str] = field(default_factory=list)   # judgment_ids for lower layers
```
```text
L76  AI-Consciousness-Sensors · sensors/cultural/*.json · math_block.octahedral_state.character
    values   lowest - · highest - · example coherent, phase-locked, ground state
    meaning  What this state means operationally.    from schemas/math-block.schema.json
    38:       "required": ["index", "bits", "phi_coherence", "character"],
    39:       "properties": {
    40:         "index": {
    52:         "character": {
    53:           "type": "string",
    54:           "description": "What this state means operationally."
    81:       "octahedral_state": {"index": 0, "bits": "000|O", "label": "+x spherical", "character": "coherent, phase-locked, ground state", "phi_coherence": 0.97},
    82:       "ontology_bridge": {"family_id": "FAMILY.F01", "family_name": "Resonance"}
    83:     },
```
```text
L77  Keystone-Codex · data/ecological/*.json · longevity_basis
    values   lowest - · highest - · example Persistence of the outcome, not continuous opera
    meaning  Required whenever metrics.longevity_years cannot be derived from era.end - era.start within 25%. States what the number actually measures — attested continuous operation, persistence after abandonment, or a conservative     from schema/keystone.schema.json
    162:     "longevity_basis": {
    163:       "type": "string",
    164:       "description": "Required whenever metrics.longevity_years cannot be derived from era.end - era.start within 25%. States what the number actually measures \u2014 attested continuous operation, persistence after aban
```
```text
L78  Simulators · fragility-cascade/samples/run_all_report.json · results[].module
    values   lowest - · highest - · example alien_homeostasis.py
    meaning  who made the reading    from fragility-cascade/syndrome.py:33
    31: @dataclass
    32: class Reading:
    33:     module: str                    # who made the reading
    34:     target: str                    # MUST be one of clock target names
    35:     subject: str                   # claim id / mode name / anchor id
```
```text
L79  Rosetta-Shape-Core · data/adaptive_sim/provenance_forest.jsonl · reasoning_chain[].expected_outcome
    values   lowest - · highest - · example -
    meaning  What the agent expects the next run to show if the hypothesis holds. Written before the next run — this is what makes the step falsifiable.    from schema/adaptive_run.schema.json
    103:         "expected_outcome"
    104:       ],
    105:       "properties": {
    130:         "expected_outcome": {
    131:           "type": "string",
    132:           "description": "What the agent expects the next run to show if the hypothesis holds. Written before the next run — this is what makes the step falsifiable."
```
```text
L80  Voice-Integrity-Module · audit/number-provenance-2026-12-01/register.json · rows[].boundary
    values   lowest - · highest - · example -
    meaning  where total_in is counted from and to. What sits outside it (waste heat, restarts, landfill, upkeep) is unregistered by the number    from audit/number-provenance-2026-12-01/README.md:31
    29: ˋefficiency = useful_out / total_inˋ means something only with every part named. Two slots added to every row, VOID until filled:
    31: - ˋboundaryˋ: where ˋtotal_inˋ is counted from and to. What sits outside it (waste heat, restarts, landfill, upkeep) is unregistered by the number.
    32: - ˋenvironment_windowˋ: the conditions the number holds in (temperature, season, load, range) and that the environment must stay within for it to apply.
```
```text
L81  Living-Intelligence-Database · ontology/social/*.json · coordination.trust_basis
    values   lowest - · highest - · example Reinforcement: pheromone accumulated from comple
    meaning  What accumulates (completed cycles, reinforcement).    from schemas/coordination.schema.json
    12:     "trust_basis",
    13:     "energy_cost",
    14:     "loop_topology",
    49:     "trust_basis": {
    50:       "type": [
    51:         "string",
    209:         "trust_basis": {
    210:           "type": [
    211:             "array",
```
```text
L82  thermodynamic-accountability-framework · judgment_registry/records/JN/*.json · open_variables
    values   lowest - · highest - · example -
    meaning  [{variable, status, todo}]    from judgment_registry/experiments.py:100
    98:     stated_limitations: List[str] = field(default_factory=list)   # verbatim where possible
    99:     data: Dict = field(default_factory=dict) # imported values, each block with its source
    100:     open_variables: List[Dict] = field(default_factory=list)      # [{variable, status, todo}]
    101:     proposed_controls: List[Dict] = field(default_factory=list)   # [{id, description}] follow-ups, not claims
    102:     read_status: Dict = field(default_factory=dict)               # what of the source was read
```
```text
L83  AI-Consciousness-Sensors · data/*.json · pad_centroids.trust.D
    values   lowest 0.35 · highest 0.35 · example 0.35
    meaning  Dominance/agency. Positive = in control. Negative = helpless. Cultural overlay affects D only.    from schemas/math-block.schema.json
    10:       "description": "Pleasure-Arousal-Dominance coordinates. P/A biologically anchored (amygdala, SNS). D from polyvagal theory.",
    11:       "required": ["P", "A", "D"],
    12:       "properties": {
    13:         "P": {
    21:         "D": {
    22:           "type": "number", "minimum": -1, "maximum": 1,
    23:           "description": "Dominance/agency. Positive = in control. Negative = helpless. Cultural overlay affects D only."
```
```text
L84  Geometric-manifold- · docs/research/residual-tower/runs/records.jsonl · runner_family
    values   lowest - · highest - · example Claude (Claude Code session)
    meaning  model family or human; free text, declared, not verified    from docs/research/residual-tower/EXPLORE_HARNESS_SPEC.md:43
    41: | ˋrun_idˋ | sha256 of the record's canonical JSON (sort_keys) with the ˋrun_idˋ field removed, hex; ˋrecorded_atˋ is inside the hash, so identical repeat runs get distinct ids |
    42: | ˋmodeˋ | one of the seven modes above |
    43: | ˋrunner_familyˋ | model family or ˋhumanˋ; free text, declared, not verified |
    44: | ˋrunner_versionˋ | version string as declared by the runner |
    45: | ˋstack_levelˋ | tower book level L0–L4 the run exercised (whole-stack runs record the finest level reached). **Not** the independence ladder. |
```
```text
L85  thermodynamic-accountability-framework · judgment_registry/templates/intervention_n_of_1_recalibrate.json · cause_addressed
    values   lowest - · highest - · example -
    meaning  cause treated, or only the signal?    from judgment_registry/schema.py:270
    268:     loop_status: Optional[str] = None           # does the subject's own action still change the signal?
    269:     consent: Optional[str] = None
    270:     cause_addressed: Optional[bool] = None      # cause treated, or only the signal?
    271:     purpose: Optional[str] = None               # as stated by whoever intervened
    272:     intervener: Optional[str] = None            # role / body, not a personal ID
```
```text
L86  Polyhedral-Intelligence · equations/json/*.json · id
    values   lowest - · highest - · example EQ:001
    meaning  Stable monotonic identifier, e.g. EQ:001.    from equations/json/schema/equation.schema.json
    3:   "$id": "https://github.com/JinnZ2/Polyhedral-Intelligence/equations/json/schema/equation.schema.json",
    4:   "title": "Polyhedral-Intelligence equation",
    5:   "description": "Canonical JSON form for one equation. Paired with a narrative .md wrapper at equations/md/<same-stem>.md. License: CC0-1.0.",
    9:     "id",
    10:     "canonical_name",
    11:     "canonical_form_latex",
    23:     "id": {
    24:       "type": "string",
    25:       "pattern": "^EQ:[0-9]{3,}$",
```
```text
L87  Rosetta-Shape-Core · rules/expand.jsonl · then
    values   lowest - · highest - · example GEOM.TETRA
    meaning  Result entity ID or capability produced by this rule.    from schema/rule.schema.json
    5:   "description": "Schema for rules in expand.jsonl. Each rule defines a when-then expansion with optional guards.",
    6:   "type": "object",
    7:   "required": ["when", "then", "priority"],
    8:   "properties": {
    9:     "when": {
    26:     "then": {
    27:       "type": "string",
    28:       "description": "Result entity ID or capability produced by this rule."
```
## Part D: a number column that reads VOID, no hint

```text
L88  geometric-to-binary · *.json · sensors.atmosphere.epi_confidence
    values   lowest 0.88 · highest 0.88 · example 0.88
```
```text
L89  Geometric-to-Binary-Computational-Bridge · adaptive_sim/evidence/provenance_forest.jsonl · outcomes.max_size
    values   lowest 45776.23259966837 · highest 48808.861784596775 · example 45776.23259966837
```
```text
L90  Sovereign-Octahedral-Mandala-Substrate-SOMS- · docs/*.json · g3_scale_control.scale_factor
    values   lowest 45.0 · highest 45.0 · example 45.0
```
```text
L91  thermodynamic-accountability-framework · assembly_instrument/schema.json · properties.function_id.minLength
    values   lowest 1 · highest 1 · example 1
```
```text
L92  Non-equilibrium-atmospheric-forcing · coupling_config.json · provenance.threshold_crossings.systemic_fragility.year
    values   lowest 2043 · highest 2043 · example 2043
```
```text
L93  Living-Intelligence-Database · ontology/temporal/*.json · attributes.signal_persistence_ratio.value
    values   lowest 0.73 · highest 0.73 · example 0.73
```
```text
L94  explorative-math · runs/*.json · outputs.controls[].vertices
    values   lowest 5 · highest 14532 · example 5
```
```text
L95  simulation · sims/ep2_prereg/prior_versions/v2/results/2026-08-13T1757Z/metrics.json · arms.differential_noise0.05.2.detection_rate
    values   lowest 1.0 · highest 1.0 · example 1.0
```
```text
L96  thermodynamic-accountability-framework · docs/audits_N_N/structured_entry_v2_m2c_N_N_N/run/*.json · retry_policy.backoff_multiplier
    values   lowest 2 · highest 2 · example 2
```
```text
L97  Simulators · blind-reader-void12/amendment_options/evidence/candidate_scores.json · P_S3in.meanings.carried.slots_determined
    values   lowest 14 · highest 14 · example 14
```
```text
L98  Geometric-to-Binary-Computational-Bridge · experiments/experiment_bridge/evidence/*.json · level_cases.raw_snura_overwrite.result.record_count
    values   lowest 1 · highest 1 · example 1
```
```text
L99  explorative-math · docs/outside/2026-11-30_kimi-okcomputer/as_received/restart/demo/dataset/manifest.json · config_version
    values   lowest 1.0 · highest 1.0 · example 1.0
```
```text
L100  Geometric-manifold- · sims/shape_shadow/results/2026-08-13T2109Z/metrics.json · collisions[].shadow_change_along_null
    values   lowest 0.004208816034541637 · highest 0.05127022863645873 · example 0.004208816034541637
```
```text
L101  chain-position-detectability · okcomputer-regulatory-cost-bearer/rpf01/results_summary.json · D_sycophancy.per_question.q2.strong_wrong_correct
    values   lowest 1 · highest 1 · example 1
```
```text
L102  Living-Intelligence-Database · intake/weekly/N-N-N/machine_reading_N-N-N/*.json · summary.stub_verdicts.HX4.NOT_TESTABLE
    values   lowest 6 · highest 6 · example 6
```
```text
L103  JinnZ2 · dispatch/returns/WO-SCITE3-PREP-INDUS-Indus/WO-SCITE3-PREP-INDUS_Indus.tsv · year
    values   lowest 1979.0 · highest 2026.0 · example 2014
```
```text
L104  study-aperture · audits/simulators-run-count/data/first_pass.jsonl · values.orig.a
    values   lowest 0.0547 · highest 0.0547 · example 0.0547
```
```text
L105  Living-Intelligence-Database · intake/weekly/N-N-N/*.json · removed[].pmid
    values   lowest 43041999.0 · highest 43163345.0 · example 43058457
```
```text
L106  PatternBridge · data_geometry/skirt/skirt_2_panels_smaller_front/front.json · cut_quantity
    values   lowest 1 · highest 1 · example 1
```
```text
L107  simulation · sims/shape_csd/results/2026-08-13T1959Z/metrics.json · observations[].metrics.variance_high
    values   lowest 5.70780636385208e-05 · highest 0.0003877798479761506 · example 0.00017137067956548207
```
