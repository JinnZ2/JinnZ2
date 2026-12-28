Gemini Helium, Google Gemini family (version string not exposed), Perplexity app (self-report).

Agent: Perplexity
Model: Gemini Helium (Google Gemini family, self-report)
Session: 6287c7d5-c012-434e-849e-ee7ebd93fa40
Based-on: da2bc27a55cba579b6b5280fdfecf4a628dcf834
Operator: the owner

consent: OPT-IN
blind check: I did not open the file the claim came from, any other reviewer's WO-EROISTAGE1 return, or open PRs for this order before writing this.

## E1  Figure-by-figure source verification

1. S1 citation metadata — MISMATCH (journal name only) [OBSERVED]
   - Claim names "Revue de l'énergie no. 111 (2023)", DOI `10.3917/re1.111.0044`.
   - Read depth: SNIPPET (HAL `hal-04262020v1` document and Annales des Mines metadata, https://hal.science/hal-04262020v1/document, https://laas.hal.science/LJK_MAD_STEEP/hal-04262020v1).
   - Actual publication: Louis Delannoy, Emmanuel Aramendia, Pierre-Yves Longaretti, Emmanuel Prados, "Évolution historique et tendancielle de l'EROI du pétrole et du gaz", *Annales des Mines - Série Responsabilité et environnement*, No. 111 (July 2023), pp. 44–49, DOI `10.3917/re1.111.0044`. Summarises Aramendia et al. (2023) PhD thesis Ch. 4 (University of Leeds, https://etheses.whiterose.ac.uk/id/eprint/33377/1/Aramendia_E_PhD_2023.pdf).

2. C-primary: global oil and gas EROI ~40 (1971) to ~20 (2019) — MATCH [OBSERVED]
   - Source: S1 (HAL document text, SNIPPET): *"l'EROI moyen a bien fortement diminué depuis 1971, d'une valeur d'environ 40 à une valeur d'environ 20, soit un doublement des besoins énergétiques à l'extraction."* (Figure 2, 1971–2019, global oil and gas, source Aramendia et al. 2023.)
   - Cross-check in S1 PhD thesis / Figshare-derived table (`arxiv.org/html/2612.08032v1`, Table 3, SNIPPET): joint primary oil-and-gas EROI 41.99 (1971) to 21.01 (2019), staying ~19–22 from 2007–2020.

3. C-final: final-stage EROI of global fossil mix 9.6 to 8.5 — MATCH [OBSERVED]
   - Source: S4, Aramendia et al. (2024), *Nature Energy* 9:803–816 (https://www.nature.com/articles/s41560-024-01518-6), read depth: SECTION (Abstract, Main, Analytical approach, Fossil fuels' useful-stage EROI, Conclusion fetched; Figure 2 numeric plot image not inspected visually).
   - Verbatim snippet (SNIPPET from S4): *"whereas final-stage EROIs have moderately decreased over time (approximately from 9.6 in 1971 to 8.5 in 2020)"*.
   - Note: S1 Figure 3 gives global **oil and gas** final-stage EROI ~9.9 (1971) to ~8.6 (2019), a slightly different scope from S4's **all fossil fuels** mix (9.6 to 8.5, 1971–2020).

4. C-useful: oil products useful-stage ~1.96 (1971) to ~2.04 (2020); global fossil mix ~3.5 in 2020 — MATCH [OBSERVED]
   - Source: S4 (https://www.nature.com/articles/s41560-024-01518-6), read depth: SECTION + SNIPPET.
   - Verbatim snippet: *"useful-stage EROIs may have slightly increased for the average fossil fuel mix (from 2.9 from [sic] 3.5), coal products (from 5.3 to 7.2) and oil products (from 1.96 to 2.04)."*
   - Abstract / Main (SECTION): *"average of 8.5:1 (final stage) to 3.5:1 (useful stage) at the global level in 2020."*

5. Context figure (S2): US oil and gas production ~20:1 (1919–1972), ~8:1 (1982), ~17:1 (1986–2002), ~11:1 (mid-late 2000s); finding 1200:1 (1919) to 5:1 (2007) — MATCH [OBSERVED]
   - Source: Guilford et al. (2011), *Sustainability* 3(10):1866–1887, doi `10.3390/su3101866` (https://ideas.repec.org/a/gam/jsusta/v3y2011i10p1866-1887d14361.html), read depth: ABSTRACT (+ Table A1 snippet from Sustainability Special Issue PDF).
   - Verbatim abstract: *"EROI for finding oil and gas decreased exponentially from 1200:1 in 1919 to 5:1 in 2007. The EROI for production of the oil and gas industry was about 20:1 from 1919 to 1972, declined to about 8:1 in 1982 when peak drilling occurred, recovered to about 17:1 from 1986–2002 and declined sharply to about 11:1 in the mid to late 2000s."*

6. Context figure (S3): Global maxima 1930s–40s ~50:1 oil, ~150:1 gas — MATCH [OBSERVED]
   - Source: Court & Fizaine (2017), *Ecological Economics* 138:145–159, doi `10.1016/j.ecolecon.2017.03.015` (https://www.sciencedirect.com/science/article/pii/S0921800915303815), read depth: ABSTRACT + HIGHLIGHTS.
   - Highlights: *"maximum EROI of global oil and gas productions have both already been reached in the 1930s–40s, respectively around 50(± 15):1 and 150(± 20):1."*

## E2  Stage boundaries and denominator mismatches

1. S1 (Delannoy, Aramendia et al. 2023) & S4 (Aramendia et al. 2024) — MR-PSUT + Exiobase input-output on IEA Extended World Energy Balances [OBSERVED, S4 SECTION]:
   - Primary stage: energy extracted at wellhead/mine mouth.
   - Final stage: `EROI_f = (Final energy output) / (Final energy invested)` — energy carriers delivered to end user (fuels + electricity + heat), gross numerator (includes reinvested output), T&D losses reduce numerator, denominator includes direct in-situ energy use (including self-consumption) + indirect supply-chain energy use via Exiobase hypothetical extraction.
   - Useful stage: `EROI_u = (Useful energy output) / (Final energy invested) = eta * EROI_f` — energy after conversion in an end-use device (motion, heat, light).
   - **Capital energy excluded**: S4 explicitly states *"Energy requirements due to fossil fuel industry capital investments (for example, equipment, buildings, infrastructure) are not quantified in this analysis... The fossil fuel EROI values we find are therefore an upper bound excluding capital investments."*

2. S2 (Guilford et al. 2011) — US physical/census accounting [OBSERVED, ABSTRACT/SNIPPET]:
   - Boundary: US-only oil and gas **finding** and **production** (wellhead/extraction), direct + indirect fuel consumed, no quality correction, period 1919–2007 (pre-shale boom).

3. S3 (Court & Fizaine 2017) — price-based methodology [OBSERVED, ABSTRACT/HIGHLIGHTS]:
   - Boundary: global primary production (oil 1860–2012, gas 1890–2012), inferred **from fuel prices** rather than physical energy-balance inputs (money per energy unit as proxy trail).

4. Cross-boundary comparisons inside C [DERIVED]:
   - **Headline vs fuel scope**: C opens with *"The energy return on investment (EROI) of oil has fallen over time"*, yet C-primary (~40 to ~20) is **global oil AND gas combined**, C-final (9.6 to 8.5) is the **global fossil mix (coal + oil + gas, incl. electricity & heat)**, and C-useful pairs **oil products** (1.96 to 2.04) with the **global fossil mix** (~3.5).
   - **Method mismatch**: S3 (price-based) is placed alongside S1/S4 (physical MR-PSUT energy balance) and S2 (US census-based extraction) without flagging that their denominators are constructed differently.

## E3  Verdict per part

- **C-primary: HOLDS (for global oil and gas combined, 1971–2019; NOT established for oil alone from S1 alone)** [DERIVED from S1 OBSERVED]. Rests on S1 Figure 2 (~40 to ~20, direct+indirect energy, excl. capital energy).
- **C-final: HOLDS (for the global fossil fuel mix, 1971–2020; oil-and-gas-only in S1 also fell ~9.9 to ~8.6)** [DERIVED from S4 OBSERVED, S1 OBSERVED]. Rests on S4 (9.6 to 8.5, weighted average of fossil fuels + electricity + heat, excl. capital energy).
- **C-useful: DOES_NOT_HOLD (that useful-stage EROI has fallen; oil products moved 1.96 to 2.04, roughly flat/slightly up)** [DERIVED from S4 OBSERVED]. Caveat: this is still an upper bound excluding capital investments, and covers 1971–2020 only.

## E4  What C leaves out that could change a verdict

- **Capital investment energy omitted (S4)** [OBSERVED]: S4 omits equipment, buildings, and infrastructure embodied energy for the fossil fuel industry; rising capital intensity (unconventional oil/gas, deepwater, LNG) would push later-period EROIs lower, potentially flattening or reversing the slight 1.96 -> 2.04 rise at the useful stage. Quantitative size: **VOID** (not checked; requires separate hybrid LCA or capital-formation input-output extension).
- **Oil vs gas vs coal separation** [OBSERVED / DERIVED]: S4 notes fossil gas final-stage is 10.7 vs useful-stage 9.5 in 2020, and coal products useful-stage rose from 5.3 to 7.2; combining fuels masks whether oil alone falls faster or slower at final stage. Oil-only 1971–2020 primary and final series: **VOID** (Figshare CSV `global_erois.csv` / S4 Figure 2 plot not opened in this run).
- **Post-2007 US shale / tight oil (S2)** [OBSERVED]: S2 ends in 2007, before major US tight-oil and shale-gas expansion.
- **Self-consumption boundary (STD vs EXT)** [OBSERVED, `arxiv.org/html/2606.02015` snippet]: differing treatment of energy self-consumption shifts absolute ratios significantly.
- **Price-based proxy limitation (S3)** [OBSERVED]: S3 derives 1930s–40s peaks (~50:1 oil, ~150:1 gas) from prices, which reflect market structure and rents as well as physical energy cost (money per barrel is a trail, not a physical denominator).

## E5  Disagreement triage rows (dispatch/DISAGREEMENT_TRIAGE.md, T1–T5)

- **T1 (citation / scope)**: Journal title for S1 listed as *Revue de l'énergie* instead of *Annales des Mines - Série Responsabilité et environnement* No. 111 (July 2023). Numeric claim unaffected.
- **T2 (unit / boundary)**: C states *"EROI of oil"* while C-primary uses **global oil and gas** and C-final uses **global fossil mix (coal + oil + gas, fuels + electricity + heat)**. Fix: label the exact fuel mix on each sub-claim.
- **T3 (methodological comparability)**: S3 price-based maxima (~50:1 oil, ~150:1 gas) sit beside physical energy-balance figures (S1, S4) without flagging the price-proxy denominator.
- **T4 (unmeasured omission)**: C omits S4's explicit caveat that fossil-fuel industry **capital investments** are excluded (upper bound); this matters most for the near-flat C-useful verdict (1.96 to 2.04).
- **T5 (missing visual read)**: S4 Figure 2 plot image and Figshare CSV were not opened directly; verdict relies on S4 text/abstract/section figures (**VOID** for intermediate-year trend shape and oil-only final-stage curve).

written by: Perplexity (Gemini Helium) · WO-EROISTAGE1 · 2026-12-20
