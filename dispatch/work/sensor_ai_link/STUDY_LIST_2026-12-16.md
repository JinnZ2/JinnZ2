# Sensor <-> AI cybernetic link: study list, 2026-12-16

```text
source ask   owner voice note, Otter, 2026-12-15 06:48 CST, 53 s (words as received):
             "Let's look into studies about the cybernetic connection between sensors and AI.
              Cybernetic theory, information theory. Look into ... interactions between humans in
              different environments and current AI understanding of stuff."
written by   Claude (Anthropic family), co-authored, 2026-12-16
links to     dispatch/2026-12-11_luna_sensor-connection-protocol-ideas.md (Luna, 12 elements)
             dispatch/WO-SENSORCAL1.md (sensor calibration order, PR 732)
read-depth   READ = abstract/summary page fetched this run
             CANON = from Claude's training, not re-read this run (check before quoting)
```

## Flow map

```text
 FIELD ──► SENSOR (human / instrument) ──► CHANNEL (voice, text, numbers) ──► READER (AI)
   ▲            │ coupling                     │ transport loss                  │
   │            ▼                              ▼                                 ▼
   └──── action ◄─────────── model of field ◄────── interpretation ◄──── prior (corpus = datasheet)

 cybernetics  = the loop itself (feedback, regulation, variety)
 info theory  = what survives each arrow (capacity, loss, "difference that makes a difference")
 human-env    = how sensors that live in a field read it (coupling, practice, culture)
 current AI   = where the reader's prior swamps the signal (generic defaults, median fill)
```

## 1. Cybernetics: the loop

| # | work | node it supplies | depth |
|---|------|------------------|-------|
| C1 | Wiener 1948, *Cybernetics: Control and Communication in the Animal and the Machine* | feedback as the shared structure of animal and machine | CANON |
| C2 | Ashby 1956, *An Introduction to Cybernetics* | law of requisite variety: the reader needs at least as much variety as the field it regulates | CANON |
| C3 | Conant & Ashby 1970, "Every good regulator of a system must be a model of that system", Int. J. Systems Science | regulator must carry a model of the field | CANON (title confirmed by search) |
| C4 | Virgo, Biehl, Baltieri, Capucci 2025, "A 'good regulator theorem' for embodied agents", arXiv 2508.06326 | embodied agents regulate with no inner model; "model" is an observer's reading of the agent's coupling, updated by sensory input | READ |
| C5 | Maturana & Varela 1980 / 1987 (*Autopoiesis and Cognition*; *The Tree of Knowledge*) | structural coupling: sensor and field co-shape over time | CANON |
| C6 | von Foerster, second-order cybernetics (*Observing Systems*, 1981) | the observer is inside the loop; reading changes the reader | CANON |
| C7 | Bateson 1972, *Steps to an Ecology of Mind* | information = "a difference which makes a difference" (deviation as signal) | CANON |
| C8 | Brooks 1991, "Intelligence without representation", *Artificial Intelligence* 47 | sensors wired to action, no central symbolic world model | CANON |

## 2. Information theory: what survives the arrows

| # | work | node | depth |
|---|------|------|-------|
| I1 | Shannon 1948, "A Mathematical Theory of Communication", *Bell System Technical Journal* | channel capacity, noise, loss at transport | CANON |
| I2 | Friston 2010, "The free-energy principle: a unified brain theory?", *Nat. Rev. Neurosci.* | active inference: the agent acts to keep its sensory predictions true; loop, not lookup | CANON |
| I3 | Harnad 1990, "The symbol grounding problem", *Physica D* | symbols with no sensor tie carry no referent (links your "parrot" file) | CANON |
| I4 | O'Regan & Noë 2001, "A sensorimotor account of vision and visual consciousness", *Behavioral and Brain Sciences* 24 | perceiving = mastery of how input changes when you act; reading without acting misses it | CANON (citation confirmed by search) |
| I5 | Gibson 1979, *The Ecological Approach to Visual Perception* | direct pickup of field structure (affordances), no inner reconstruction needed | CANON |

## 3. Humans reading different environments

| # | work | node | depth |
|---|------|------|-------|
| H1 | Aporta 2009, *Human Ecology* (Inuit pan-Arctic trail network) | navigation by snow and ice state, drift shape, wind, memory of trips; oral transmission; "oral history should not be a priori dismissed as unreliable" | READ (summary) |
| H2 | Hutchins 1995, *Cognition in the Wild* | navigation computed across people + instruments + environment, not inside one head | CANON |
| H3 | Levinson 2003, *Space in Language and Cognition* (Guugu Yimithirr) | absolute (cardinal) frames held at all times; environment-anchored reference | CANON |
| H4 | Nisbett & Masuda 2003, "Culture and point of view", *PNAS* | field-wide vs object-focused attention differs by culture | CANON |
| H5 | Henrich, Heine & Norenzayan 2010, "The weirdest people in the world?", *BBS* | most perception and cognition data come from one narrow population: median is not universal | CANON |
| H6 | Ingold 2000, *The Perception of the Environment* | skill as attunement grown in a place by doing | CANON |
| H7 | Klein 1998, *Sources of Power* (recognition-primed decision, fireground) | experts read the field by pattern and anomaly, not option lists | CANON |
| H8 | Goodchild 2007, "Citizens as sensors", *GeoJournal* 69 | humans as a distributed sensor network for geographic data | READ (citation) |

## 4. Current AI reading sensor data

| # | work | finding | depth |
|---|------|---------|-------|
| A1 | Xu, Han, Yang, Li, Srivastava 2024, "Penetrative AI", Findings of ACL 2024 | ChatGPT interprets IoT sensor data using its built-in world knowledge | READ |
| A2 | Quan, Ouyang, et al., Srivastava 2024, "SensorBench", arXiv 2410.10741 | LLMs match engineers on simple tasks (resample, delay, basic ECG filter); lose on compositional, parameter-heavy ones; human experts beat best model ~52-64% of those; models "default to generic parameter values" | READ |
| A3 | Zhou & Yu 2024, "Can LLMs Understand Time Series Anomalies?", arXiv 2410.05440 | better from plots than text; step-by-step reasoning often hurts; "no evidence that they can understand more subtle real-world anomalies" | READ |
| A4 | TimeSeriesExam 2024, arXiv 2410.14752 | exam of whether LLMs grasp basic time-series concepts | title only |
| A5 | Dawid & Skene 1979, "Maximum likelihood estimation of observer error-rates using the EM algorithm", *Applied Statistics* 28(1):20-28 | estimates each observer's error rates with no ground truth | READ (citation) |
| A6 | Wang, Abdelzaher, Kaplan 2015, *Social Sensing* (Elsevier); Li et al. 2015 "A survey on truth discovery", arXiv 1505.02463 | humans as unreliable sensors; reliability estimated jointly with truth | READ (citation) |
| A7 | Wu et al. 2026, "Whose Ground Truth? Embracing Ambiguity in Human-Centered AI", arXiv 2610.10805 | disagreement between annotators is information, not noise; separate real ambiguity from error | READ (abstract) |

## Cross-links (DERIVED, Claude)

```text
D1  A1 + A2 = the "datasheet route" in Luna's note, measured.
    A1 reads sensor data through corpus world knowledge; A2 shows the failure mode:
    generic default parameters where the field needed specific ones.
    -> prior swamps signal exactly where the task is compositional and site-specific.

D2  A5 + A6 calibrate human sensors WITHOUT ground truth, but reliability is scored
    against agreement with the other sensors. A correct tail sensor scores as unreliable.
    -> consensus-as-truth weld (your rule: count is not evidence). A7 is the first
       crack in that weld found this run; it still works at crowd level, not N=1.

D3  C4 + I4 + C8: an agent can regulate well with its "model" living in the coupling,
    not in stored symbols. H1, H2, H6 are the human field cases of the same thing.
    -> a reader that only receives text gets the readout, not the coupling.

D4  I1 at the transport arrow: WO-SENSORCAL1's voice-layer finding (pause and inflection
    cut before the reader sees them) is a channel-capacity loss upstream of any model.

D5  C2 (requisite variety): a reader that maps every sensor to the corpus median has
    less variety than a tail-case field. Ashby predicts regulation failure there.
```

## Gaps (marked open)

```text
G1  No study found of an AI bringing ONE human into service as a calibrated instrument
    over time (N=1, field-coupled). Searched: human-as-sensor, observer reliability,
    calibration. Hits run the other way (humans calibrating trust in AI). status: OPEN
G2  Truth-discovery methods (A5, A6) have no tail-sensor case: what happens when the
    minority sensor is right. status: OPEN, testable with their own EM code
G3  No benchmark found where an LLM reads a human field report (voice, conditions,
    deviation) as sensor data rather than as text to answer. status: OPEN
G4  CANON rows not re-read this run. Quote from the source before using in a repo.
G5  Indigenous / oral field-reading sweep: DONE 2026-12-16, see section 5.
```

## 5. Oral and Indigenous field reading vs instruments (sweep 2, 2026-12-16)

| # | work | finding | depth |
|---|------|---------|-------|
| O1 | Weatherhead, Gearheard & Barry 2010, "Changes in weather persistence: insight from Inuit knowledge", *Global Environmental Change* | Inuit forecasters reported weather turning less predictable in spring; Baker Lake station data then showed day-to-day temperature persistence had dropped in May-June. The human sensor named a variable the instrument record held but nobody had computed | READ (release) |
| O2 | Meier, Stroeve & Gearheard 2006, *Annals of Glaciology* 44:433-438 (Baffin Bay) | satellite = wide area; hunters = fine scale and ice strength ("softer", "mushy") satellites can't resolve; year-round ground truth. Complementary scales, not substitutes | READ (abstract) |
| O3 | Aporta 2009, *Human Ecology* (see H1) | trails read from snow/ice state, drift shape, wind; rebuilt each season from memory | READ |
| O4 | Ayal, Desta, Gebru, Kinyangi, Recha, Radeny 2015, *SpringerPlus* (Borena herders, Ethiopia) | reads plant flowering (acacia, aloe), animal condition and behavior, insects, birds, intestines. Checked against 27 yrs of national rainfall (SPI): ~61% MISMATCH | READ (summary) |
| O5 | Radeny et al. 2019, *Climatic Change* 156:509-526 (East Africa) | 56% of Lushoto farmers rated indigenous forecasts reliable vs 22% for scientific; authors: PERCEIVED reliability, not verified accuracy; local resolution + local language drive it | READ (summary) |
| O6 | Rusere et al. 2026, *Regional Environmental Change*: systematic review, 204 studies comparing perception vs instrument data | mostly side-by-side triangulation, few statistical tests; >100 studies never report the recall period; many still report alignment | READ (abstract) |
| O7 | Fenech et al. 2026, Research Square PREPRINT (Noatak, Riding Mountain, Sierra La Laguna) | oral temperature trends match station records closely; mismatches trace to spatial scale, livelihood-specific sensitivity, gaps in station data | READ (abstract) |
| O8 | Mantyka-Pringle et al. 2017, *Environment International* (Slave River Delta, Bayesian net) | TK indicators were TEMPORAL (vs the past at this place); SK indicators SPATIAL (vs other places) | READ (abstract) |
| O9 | Møller et al. 2004, *Ecology and Society* (co-management monitoring) | traditional monitoring: long time span, large sample, cheap, "subtle multivariate cross checks"; proposes short studies calibrating traditional methods against abundance | READ (abstract) |
| O10 | Takahashi et al. 2025, *Scientific Reports* (Japanese wetland, 40 yrs vegetation data) | a thatch-usefulness index built from TEK showed a real decline; species richness and Shannon index showed no clear trend | READ (abstract) |
| O11 | Rist et al. 2010, *Ecology and Society* (southern India, mistletoe on harvested fruit tree) | harvester knowledge concordant in part, added info, contradicted some science results, gave longer time depth | READ (abstract) |
| O12 | Braga-Pereira et al. 2024, *People and Nature* (Amazon, 323 interviews, 101 species) | validates local knowledge by internal consensus; low consensus only for rare, solitary species | READ (abstract) |
| O13 | Berkes, Colding & Folke 2000, "Rediscovery of traditional ecological knowledge as adaptive management", *Ecological Applications* 10(5) | TEK framed as a feedback-learning loop on the land: the cybernetic link in human form | CANON (citation confirmed) |

AI-side, same sweep:

| # | work | finding | depth |
|---|------|---------|-------|
| A8 | Wright et al. 2025, "What and Whose Knowledge? Measuring Epistemic Diversity in LLMs", arXiv 2510.04226 | 27 LLMs, 12 countries: every model less diverse than a search baseline; larger models less diverse; country claims lean on English-language sources | READ (abstract) |
| A9 | Guan 2026, "Whom to Trust About the Unseen", arXiv 2611.08855 | LLMs do not weigh testimony by one standard; they wall off a separate knowledge area with its own trusted sources, sharper than people do | READ (abstract) |

Cross-links, sweep 2 (DERIVED, Claude):

```text
D6  O1 = the human sensor flagged a variable (persistence) before the instrument record
    was read for it. The instrument held the data; the reading came from the field sensor.
    -> direction of calibration ran human -> instrument, not the reverse.

D7  O2, O7, O8: mismatches cluster on SCALE and REFERENCE FRAME (fine vs wide, this place
    over time vs across places), not on the human channel being noisy. A reader that
    scores the human against a station 40 km away is measuring the instrument gap.

D8  O4 vs O5 sit on one axis: measured 61% mismatch (one method, rainfall, SPI) vs
    perceived 56% reliable (no verification). Both stand, flat. O4 is the only hard
    negative found; its scope = Borena rainfall forecasts, those indicators, that index.

D9  O6: the field's own instrument is weak. Recall period unreported in >100 of 204
    studies = no time base on the comparison. Same failure as asking a driver for rates
    over nonevents (Luna element 5).

D10 O10: the standard metric (Shannon) read nothing; the use-coupled metric read the
    decline. A metric built from use is a sensor tuned to the variable that matters.

D11 O12 + A5/A6: consensus-as-validation again. Breaks exactly where the tail lives
    (rare, solitary species = low consensus). Same weld as D2.

D12 A8 + A9 on the reader side: models narrow toward English-source median (A8) and
    file testimony into separate walled bins (A9). Fits the misfile your preferences
    log (method read as ceremonial / separate register). A9 tested spiritual vs
    scientific claims, not field method; the bin behavior is the transferable part.
```

New gaps:

```text
G6  No study found scoring an individual field reader against instruments over time
    (all O-rows pool communities). N=1 still OPEN (same as G1).
G7  No study found of an LLM reading oral field reports (weather, ice, forest) as
    sensor data and being scored against instruments. OPEN; buildable from O1/O4 data.
G8  O4 is the only measured-accuracy negative found; no matching measured-accuracy
    positive pulled this run beyond O1/O7 trend matches. Search wording tried:
    sea ice, indigenous forecasting accuracy, TEK vs instrumental records.
G9  Forest reading thin: O10, O11 only. Fire, soil and mycorrhizal reading not swept.
```
