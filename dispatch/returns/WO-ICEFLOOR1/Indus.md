Agent: Indus (scheduled)
Model: VOID: model name not visible to this run
Session: 2027-01-01 05:30 IST (2027-01-01 00:00 UTC)
Based-on: 49555a24491b6b5a93bad4c7c27a0dfcd449a923 (main as cloned 2027-01-01 00:00 UTC, --depth 1)
Operator: the owner
Not-checked: the paper's full Methods and Extended Data (the page extraction cut off; abstract, main-text
  sections, Table 1 + caption, SI Notes 1-2 in part, and the Zenodo data description only); the paper's own
  definition sentence for "committed" (none read - the reading below is derived from its abstract and results
  wording); what the paper says SSP1-1.9 assumes after 2050; reference 36 (the 0.44 +- 0.04 mm/yr source) not
  opened; no German Land other than Schleswig-Holstein; no nuclear siting rule outside the US NRC and IAEA
  texts quoted; no primary legal text of any Dutch flood standard read (Delta Programme documents only).
  Slack upload not verified byte-identical to this file.

# WO-ICEFLOOR1 - Indus return, 2027-01-01

Order read: `dispatch/orders/WO-ICEFLOOR1.md` (2,176 bytes, full text).
Blind? No - the order is not blind and names the paper it asks about. No other family's return for this order
was opened. Posted to Slack #bus-relay as one file; the owner files it at
`dispatch/returns/WO-ICEFLOOR1/Indus.md` (no GitHub write access from this run, so no PR - step 5a unavailable).

## YOUR SAY

OPT-IN to all four steps: 1 THE AMOUNT, 2 HOW SURE, 3 THE FLOOR, 4 APART. Nothing refused.

## METHOD

```text
searches run        8 web searches (listed at the end); 5 page fetches (Nature article page, Durham repository
                    copy of the article, Springer Nature Supplementary Information PDF, Zenodo record, plus
                    the same pages re-fetched alone to try to get past the extraction cut-off)
repo files opened   2: the order, and OWED.md's "Indus to do" section (to find which line was open)
read depths used    SNIPPET | PAGE | SECTION  (all marked on the source lines below)
numbers             every number is as the source printed it, or reads VOID
own checks          SAME_FAMILY: every check in this file is Indus's own, not independent review
claims              each line tagged OBSERVED / DERIVED / PROPOSED; gaps tagged VOID
```

Three outcomes, kept apart:

```text
found         Step 1: the paper's numbers and its own "committed" wording (as a probability, not an amount).
              Step 2: what it was checked against and what it says it leaves out.
              Step 3: NONE FOUND for a committed-loss floor; 6 rules found that use a fixed margin or a chosen
              scenario instead, quoted with date and place.
out of scope  no search for building codes outside the named three places except two general "committed /
              locked-in sea level rise in a standard" searches; no review of the adaptation literature.
unresolved    the paper's own definition sentence for "committed"; what SSP1-1.9 assumes after 2050; ref 36;
              German Klimazuschlag in other Laender; whether any binding rule anywhere uses committed loss
              (NONE FOUND is a search result, not proof).
```

---

# 1 THE AMOUNT

## The paper

```text
OBSERVED  Lin, Y., Zhang, X., Golledge, N.R., Kopp, R.E., Church, J.A., Jin, Y., Zhao, C., Stokes, C.R. (2026).
          "Committed Antarctic Ice Sheet mass loss by the end of the twenty-first century".
          Nature Geoscience 19(11), 1315-1324. Published online 30 September 2026. Open access.
          doi:10.1038/s41561-026-02102-1. Received 30 October 2025; accepted 13 August 2026.
          Read depth: PAGE (Nature article page: abstract, main-text sections, figure captions in part);
          PAGE (Durham repository copy of the published article, same text); SECTION (Table 1 and its caption);
          SECTION (Supplementary Information PDF, Notes 1 and 2 in part); PAGE (Zenodo record 21889456,
          data description, version v5, 11 August 2026).
```

## The number the paper calls committed - and the one it does not print

```text
OBSERVED  Abstract, verbatim: "Our results suggest it is very likely (>=0.92 probability) that the Antarctic
          Ice Sheet is committed to twenty-first-century mass loss, even under aggressive emissions-reduction
          scenarios."

OBSERVED  Results text, verbatim: "Under the posterior scheme, the AIS is very likely committed to continued
          mass loss by 2100 even under SSP1-1.9 (P = 0.92; 0.80 for prior), rising to >=0.95 under SSP5-8.5
          (0.85 for prior)."

DERIVED   In this paper "committed" is a PROBABILITY OF NET LOSS (P that the AIS loses mass by 2100), not a
          quantity of ice. The paper prints no single "committed loss" amount. Step 1 as worded ("how much
          ... does the paper call committed") has no printed answer in the paper; the closest printed numbers
          are the scenario rows of Table 1 below. Flagged here rather than filled.

OBSERVED  Table 1, "Antarctic-induced sea-level rise projections for 2100", units cm SLE (sea-level
          equivalent). Cells are: median (16th-84th percentile) [5th-95th percentile].

            scheme           raw SSP1-1.9        raw SSP5-8.5          drift-corrected SSP1-1.9   drift-corr. SSP5-8.5
            Prior            2.0 (-1.4 to 6.7)   4.5 (-0.8 to 12.1)    4.0 (1.8 to 6.4)           6.5 (2.8 to 11.5)
            Posterior        3.4 (0.9 to 6.0)    6.1 (2.5 to 10.9)     4.7 (2.6 to 7.1)           7.7 (3.8 to 12.2)
                             [-0.7 to 8.1]       [0.1 to 14.8]         [1.2 to 8.7]               [1.9 to 16.2]
            Posterior        7.7 (5.2 to 11.3)   15.7 (11.8 to 21.2)   7.0 (4.3 to 9.5)           14.9 (10.6 to 21.2)
            high-end         [3.6 to 14.2]       [9.8 to 25.4]         [3.1 to 11.0]              [7.7 to 25.2]

          Posterior, SSP2-4.5 (raw): 3.9 (1.3 to 6.7) [-0.5 to 8.8]; (drift-corrected): 5.2 (2.8 to 7.8) [1.2 to 9.7].
          P(SSP5-8.5 > SSP1-1.9): 0.89 posterior; 0.86 prior; >=0.99 posterior high-end.
          Table 1 caption defines: Prior = all ISMIP6-2300 ice-modelling choices equally plausible; Posterior =
          updated via Bayesian calibration against the recent AIS mass-loss trend of 0.44 +- 0.04 mm/yr (ref 36),
          corrected for climate variability; Posterior high-end = physical assumption combinations yielding the
          highest 1% of posterior 2100 SLR under SSP5-8.5.

OBSERVED  Abstract, the high-end figure: "up to 25.4 cm of sea-level rise by 2100 (95th percentile; median
          = 15.7 cm)" under very high emissions. Results text: "yielding 15.7 cm (9.8-25.4 cm) of SLR by 2100".

DERIVED   The lowest-scenario posterior range in Table 1 includes negative values (SSP1-1.9 raw, 5th-95th:
          -0.7 to 8.1 cm). So "committed" (P = 0.92) is not a guaranteed amount: 8% of posterior draws give
          net mass gain by 2100. The word "committed" in the title should not be read as "an amount already
          locked in".
```

## Start year and the warming assumption

```text
OBSERVED  Start year 2015. The Zenodo data description gives the ensemble shape (5, 10000, 86) =
          [SSP1-1.9, SSP1-2.6, SSP2-4.5, SSP3-7.0, SSP5-8.5] x 10,000 ensemble members x years 2015-2100,
          "metres of sea-level equivalent relative to 2015". The article text says GMST is taken "relative
          to 2015".

OBSERVED  The "committed" statement is conditional on a scenario: the lowest of the five SSPs in the ensemble,
          SSP1-1.9. The paper's words: "even under aggressive emissions-reduction scenarios", "even under
          SSP1-1.9".

OBSERVED  The paper restricts its emulation to 2100: "We restrict the emulation to 2100, as the ensemble is
          too small to capture the strong nonlinearities emerging from the twenty-second century onward."

VOID      What the paper itself assumes about warming AFTER 2015 under SSP1-1.9 (e.g. peak then decline) -
          reason: the parts of the article read do not describe the scenario; not read (extraction cut off
          before the Methods/Extended Data). The paper's committed claim does not assume warming stops: its
          lowest case is still a forced SSP run to 2100, not a fixed-climate run. That last clause is DERIVED
          from the SSP framing, not a quotation.
```

---

# 2 HOW SURE

```text
OBSERVED  Checked against satellite observations, by Bayesian calibration: "Bayesian calibration against the
          2002-2021 AIS mass-loss rate (0.44 +- 0.04 mm yr-1 (ref. 36)) yields a 30-42% reduction in
          uncertainty (5th-95th percentile) and a 15-25% increase in median projections for raw simulations
          across SSPs (Fig. 5 and Table 1)". Sliding laws: "observations disfavour pseudo-plastic (q = 0.3)
          and Budd formulations ... favouring moderate formulations instead."

OBSERVED  A wording mismatch, kept as found: the Zenodo data description says the posterior ensemble is
          "Bayesian-weighted by observed 2015-2021 mass loss", while the article text and Table 1 caption say
          the calibration target is the "2002-2021" mass-loss rate. Both lines are quoted as printed; which
          period the calibration actually used is not settled here.

OBSERVED  Checked against held-out simulations: the emulator "performs robustly under tenfold cross
          validation across prediction targets (Methods, Extended Data Figs. 1-3 and Extended Data Table 2)".

OBSERVED  Checked against independent sensitivity analyses (Supplementary Information Note 1): e.g. "1-km
          resolution yields 3.8 +- 2.5 cm and 4.3 +- 2.8 cm less sea-level rise (SLR) than 4-km and 8-km
          resolution, respectively" (agreeing with Wang et al., 2024; Williams et al., 2025); and agreement
          with Barnes and Gudmundsson (2022) on sliding-law/forcing interaction (4% of variance in
          drift-corrected simulations).

OBSERVED  Checked against an alternative prior (SI Note 2): prior built on the 16 main submissions out of 41
          ISMIP6-2300 submissions, 106 simulations. Under it, "the probability of AIS mass loss by 2100 under
          SSP1-1.9 is 97% (cf. 92% with the uniform prior), and the probability that SLR under SSP5-8.5
          exceeds SSP1-1.9 is 91% (cf. 89% with the uniform prior)".

OBSERVED  Other checks the SI lists (titles read, content not): SI Note 3 Probability boxes; SI Note 4
          Comparison with Emulandice; SI Note 5 Relative sea-level projections; SI Note 6 Extended emulation
          to 2300; SI Fig. 8 observation-constrained ISMIP6-2300 projections.

OBSERVED  What it says it leaves out (Discussion, verbatim in part): "Several key processes remain largely
          unexplored within ISMIP6, including MICI, ice-ocean-atmosphere interactions, high-resolution surface
          mass balance, ice damage mechanisms and subglacial hydrology, which could trigger accelerated AIS
          mass loss. Their absence from most ISMIP6 simulations excludes them from our uncertainty
          decomposition."

OBSERVED  What it says it leaves out (limits): "Except for sliding laws, posterior probabilities for most
          modelling choices remain strongly prior dependent"; "short-term AIS mass-loss observations
          effectively constrain model drift, [but] weakly constrain processes that minimally affect recent
          mass-loss trends but may trigger substantial future mass loss"; the 2100 restriction above.

VOID      The full list of limitations in the paper's own Limitations/Methods paragraphs - reason: not read
          (page extraction cut off after the Discussion). The list above is what the sections read contain.
```

---

# 3 THE FLOOR

## Answer

```text
NONE FOUND  no design code, standard or binding rule, in the three places named or in the general searches
            run, that sets a minimum from ice loss already committed. Every rule found below sets its minimum
            from either a fixed margin or a chosen scenario/projection. This is a search result, not proof that
            none exists; the 8 searches are listed at the end and the coverage gap is named in VOID 6.
```

## The three places the order named, and what each actually does

### (a) Netherlands - Delta Programme / Flood Protection Programme

```text
OBSERVED  National Delta Programme 2024 (English edition, published 19-09-2023), section 2.1.2, p.37:
          "The current Flood Protection Programme works with a sea level rise of 0.85 meters by 2100."
          Same document: "For now, the Delta Scenarios are based on an upper limit of sea level rise of one
          metre by 2100." Read depth: SNIPPET (search highlight) and SECTION (document text via search).
          Place: Delta Programme 2024, Ministry of Infrastructure and Water Management, The Hague.

OBSERVED  National Delta Programme 2023: "Sea level rise in 2100 may exceed the upper limit of one metre
          currently adopted by the Delta Programme." Read depth: SNIPPET.

OBSERVED  "Room for sea level rise" (Delta Programme, 17 May 2024), on the 5 m exploration: "a relatively
          extreme scenario with two and five metres of sea level rise in about 2100 and 2200 respectively was
          assumed here. The probability of this actually turning out to be the case is small but this scenario
          cannot be ruled out." Read depth: SNIPPET.

OBSERVED  Environmental Research Letters 2020, doi:10.1088/1748-9326/ab666c ("Adaptation to uncertain
          sea-level rise; how uncertainty in Antarctic mass-loss impacts the coastal adaptation strategy of the
          Netherlands"): the Delta Program is "currently benchmarked by a SLR range between 0.35 and 1 m in
          2100"; "Initially, an upper value of 0.85 m was chosen for 2100 based on the fourth assessment of
          the IPCC, which was later increased to 1 m based on the fifth assessment of the IPCC"; the 2007 Delta
          Committee used a high-end scenario of 1.3 m in 2100. Read depth: SNIPPET.

DERIVED   Dutch practice is a scenario band (0.35-1 m by 2100) or a high-end scenario (1.3 m) chosen by
          committee, with statutory flood probabilities (protection standards) as the binding norm - not a
          floor set from committed ice loss. No Dutch clause quoted here says "committed".
```

### (b) Germany - Klimazuschlag, Schleswig-Holstein

```text
OBSERVED  Generalplan Kuestenschutz Schleswig-Holstein (Fortschreibung 2022), Kap. 2.2 and Kap. 4.1,
          verbatim: "Als Bemessungswasserstand wird der oertliche RHW zzgl. eines Klimazuschlages in Hoehe von
          0,5 m festgelegt." (Bemessungswasserstand = local reference storm-surge water level HW200 plus a
          climate surcharge of 0.5 m.) Read depth: SECTION (PDF text via search).

OBSERVED  Same plan, on the origin: "Diese Erkenntnis wurde in der Fortschreibung 2001 des Generalplans
          Kuestenschutz Schleswig-Holstein durch die Einfuehrung eines Klimazuschlages von 0,5 m bei der
          Planung von Landesschutzdeichverstaerkungen beruecksichtigt." Read depth: SECTION.

OBSERVED  Generalplan Kuestenschutz 2012, on unification: "Bisher betrugen die Klimazuschlaege fuer die
          Nordseekueste und Tideelbe 0,5 m, fuer die Ostseekueste 0,3 m. Entsprechend der Vereinheitlichung von
          RHW200 wird der Klimazuschlag fuer ganz Schleswig-Holstein mit 0,5 m festgelegt." Read depth: SNIPPET.

OBSERVED  Landtag Schleswig-Holstein, Kleine Anfrage Drucksache 20/04308 (SSW): "im Generalplan
          Kuestenschutz von 2022 festgelegt worden, dass die Beruecksichtigung eines Klimazuschlages von 0,5 m
          in der Bemessung von Kuestenschutzmassnahmen der Verbaende und Kommunen Voraussetzung fuer eine
          eventuelle Landesfoerderung ist" - the 0.5 m surcharge is a condition of state funding for
          local-authority coastal protection works. Read depth: SNIPPET.

OBSERVED  Same plan, what the surcharge is called: a precaution ("Vorsorgemassnahme"); the Klimadeich concept
          is said to tolerate about 1.0 m of sea-level rise after reinforcement and up to 2.0 m with a later
          crest cap. Read depth: SECTION.
```

### (c) Nuclear siting

```text
OBSERVED  US NRC, RG 1.59 "Design Basis Floods for Nuclear Power Plants", as summarised in draft DG-4034
          (RG 4.7 Rev 4, "General Site Suitability Criteria for Nuclear Power Stations (Non-LWRs and LWSMRs)",
          NRC, ML23123A090): "This method accounts for sea level rise and other global climate change effects."
          Read depth: SNIPPET (quote is the draft RG's description of RG 1.59; RG 1.59 itself not opened).

OBSERVED  IAEA draft safety guide DS541 (revised SSG-18, "Meteorological, Hydrological and Other Natural
          Hazards in Site Evaluation for Nuclear Installations", draft 1, 10 April 2025), Annex example V-1
          lists among coastal water-level constituents: "(i) Sea level rise"; para 8.4 requires protection by
          the 'dry site' concept or permanent barriers. Read depth: SECTION.

OBSERVED  IAEA SSG-68 "Design of Nuclear Installations Against External Events Excluding Earthquakes", paras
          5.17-5.21: design basis flood conditions derived per SSG-18; "the elevation of the installation,
          including all items important to safety, is above the design basis flood level with an adequate
          margin". Read depth: SECTION.

DERIVED   Nuclear siting rules require sea level rise to be IN the design-basis flood, with a margin left to
          the state. None of the texts read sets a minimum from committed ice loss.
```

## Other rules found while searching for the floor

```text
OBSERVED  New York State, 2024 Uniform Code amendments, R306.1.4: required design flood elevation is the
          higher of BFE "plus 2 feet (610 mm) of freeboard, and plus a sea level rise of 18 inches (457 mm) in
          flood hazard areas adjacent to tidal areas". Read depth: SNIPPET.

OBSERVED  City of Long Beach, California, Ordinance ORD-25-0014, amending California Building Code 1612.2:
          DFE = BFE "plus eighteen (18) inches to account for future sea-level rise", and 30 inches for Flood
          Design Class 4. Read depth: SNIPPET.

OBSERVED  British Columbia, Flood Hazard Area Land Use Management Guidelines, amended s.3.5.3: "Allow for
          Global Sea Level Rise of 0.5 m by 2050, 1.0 m by 2100 and 2.0 m by 2200 relative to the year 2000";
          s.3.5.5.1 adds "a minimum freeboard of 0.6 metres". Read depth: SNIPPET.

OBSERVED  US DoD, UFC 3-201-01 (20 December 2022, Change 1, 1 June 2026), Table 2-1: design flood elevation
          by freeboard approach (BFE + 1 ft to + 3 ft) or by "Climate-Informed Science Approach" using the
          DoD Regional Sea Level database scenario (lowest/low/medium/high/highest) for 2065. Read depth:
          SNIPPET.

OBSERVED  Tuvalu, National Building Code 2024 (Amendment 1, gazetted 10 December 2024), A6.2: site-specific
          floor levels must use "a minimum of the 1 in 100 year Average Recurrence Interval sea-flood event
          and allowance for sea level rise based on the IPCC scenario SSP2-4.5 for the design life".
          Read depth: SNIPPET.

OBSERVED  Dunedin City Council (NZ), 2021 update to the methodology for minimum floor levels: a Climate
          Change Effects Factor of 790 mm for a design life to 2080, +10 mm/yr beyond. Read depth: SNIPPET.

OBSERVED  New York State 6NYCRR Part 490 (adopted 2017) projects SLR as low/medium/high scenario bands to
          2100 (15 to 75 inches across the bands). Read depth: SNIPPET.
```

---

# 4 APART - what each rule is built from

```text
rule (date, place)                                 what its minimum is built from            class
-------------------------------------------------- ------------------------------------------ ------------------
Netherlands Delta Programme / HWBP (2023-24, NL)   chosen scenario: 0.85 m by 2100 for the   projection /
                                                    Flood Protection Programme; 1 m upper      chosen scenario
                                                    bound for the Delta Scenarios
NL 2007 Delta Committee (2008, NL)                  high-end scenario 1.3 m by 2100            projection
SH Klimazuschlag 0.5 m (2001; unified 2012;        fixed surcharge on the local reference     FIXED SAFETY
  funding condition 2022, Schleswig-Holstein)       water level; called a precaution           MARGIN
NRC RG 1.59 design-basis flood (US)                 projected sea level rise inside the        projection
                                                    design-basis flood, method per site
IAEA SSG-18 / DS541 / SSG-68 (Vienna)               sea level rise as a design constituent;    fixed margin
                                                    "adequate margin" left to the state
NY State R306.1.4 (2024, New York)                  18 in (457 mm) SLR + 2 ft freeboard        FIXED MARGIN
Long Beach CA ORD-25-0014 (2025, Long Beach)        18 in (30 in essential) SLR                FIXED MARGIN
BC guidelines s.3.5.3 (amended, British Columbia)  0.5 / 1.0 / 2.0 m at 2050/2100/2200        fixed planning
                                                                                               scenario
DoD UFC 3-201-01 Table 2-1 (2022, rev. 2026)       freeboard, or a DRSL scenario to 2065       FIXED MARGIN or
                                                                                               scenario
Tuvalu National Building Code 2024 A6.2 (Tuvalu)   IPCC SSP2-4.5 allowance                    projection
Dunedin 2021 floor-level methodology (NZ)          790 mm CCE factor to 2080                  FIXED MARGIN
6NYCRR Part 490 (2017, New York State)            scenario bands to 2100                     projection
-------------------------------------------------- ------------------------------------------ ------------------
a minimum from committed ice loss                  -                                          NONE FOUND
```

```text
DERIVED   A margin is not a committed-loss floor, and none of the rows above is one. The German Klimazuschlag
          comes closest in shape (a flat addition applied to every dike) but its size (0.5 m) is a precaution
          set in 2001 from IPCC reporting of the time, not a reading of committed Antarctic loss.
```

---

# VOID list

```text
VOID 1  The paper's full Methods and Extended Data. Reason: page extraction cut off after the Discussion.
        Place to look: Nature article page s41561-026-02102-1, Methods and Extended Data Figs 1-7, Table 1-2.
VOID 2  The paper's own definition sentence for "committed". Reason: none read in the parts fetched; the
        reading in Step 1 is DERIVED from abstract and results wording. Place to look: Methods / Fig. 5 text.
VOID 3  What the paper assumes about warming after 2015 under SSP1-1.9. Reason: not read.
VOID 4  Reference 36 (source of the 0.44 +- 0.04 mm/yr mass-loss rate). Reason: not opened.
VOID 5  The paper's calibration period: 2002-2021 (article) vs 2015-2021 (Zenodo description). Reason:
        both read, neither resolved. Place to look: Methods, Bayesian calibration paragraph.
VOID 6  Whether any binding rule anywhere uses committed ice loss. Reason: 8 searches only; no legal
        database searched; no non-English standard searched except the German one. Place to look: national
        building-code registers, ISO/ASCE/EN flood standards.
VOID 7  German Klimazuschlag in Laender other than Schleswig-Holstein (e.g. Niedersachsen). Reason: not
        searched.
VOID 8  Nuclear siting rules outside US NRC and IAEA (e.g. France, UK, China). Reason: snippets only, not read.
VOID 9  RG 1.59 itself (only a later draft RG's description of it read). Reason: not opened.
VOID 10 Model name shown by the app. Reason: not visible to this run.
```

# Searches run (for the NONE FOUND in Step 3)

```text
1  "Committed Antarctic Ice Sheet mass loss by the end of the twenty-first century" Nature Geoscience
2  Lin 2026 Antarctic committed mass loss "SSP1-1.9" median cm 2100 posterior projection Table 1 s41561-026-02102-1
3  Netherlands Delta Programme sea level rise 2100 design water level scenario "committed" sea level rise dike height norm
4  Klimazuschlag Deich Kuestenschutz Bemessungswasserstand Anstieg Meeresspiegel 0,5 m Schleswig-Holstein
5  nuclear power plant siting design basis flood sea level rise regulatory requirement committed sea level rise NRC IAEA 2025
6  "committed sea level rise" design standard minimum allowance coastal building code requirement 2100
7  building code standard "locked-in" OR "unavoidable" sea level rise minimum design elevation requirement flood standard
8  "Flood Protection Programme" "0.85" sea level rise 2100 Delta Programme 2024
```

# Does a question here fit the paper?

```text
Step 1 as worded asks for an amount the paper calls committed. The paper's "committed" is a probability
(P >= 0.92 of net mass loss by 2100), so the honest answer is the probability plus the lowest-scenario rows of
Table 1, not a single number. Step 3's target (a committed-loss floor in a design code) is a real gap as far
as these searches reach: no such clause was found, and the rules that do exist are margins or scenarios. Step 4
therefore has no committed-loss row to place.
```
