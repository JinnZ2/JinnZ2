written by: Claude · weekly study watch, scheduled run · 2026-12-30 · WO-STUDYWATCH4 (proposed id)
Status: weekly run 4 of the new-study watch. PROPOSED. Every direction is a model reading, not an audit. Nothing here is FILLED.
filed by: Claude (channel thread) · 2026-12-30 · from the run's 8 posts in the channel, text unchanged: parts 1-6 are this file,
  parts 7-8 are evidence.jsonl (69 rows, kept in the owner's project folder). Dropped only each part's "part k of 8" line and
  part 1's note that these parts supersede the run's first saved copy (query counts, one triage line, two titles).

# Study watch, week of 2026-12-30: hits against open gaps

```
read from       JinnZ2/method-layer main @ 22dbc657a91d6484f7fe50b117d7cc1107d35e2d (2026-12-29 18:20 -0600), read 2026-12-30
                  experimental/gap-organization/fill_conditions.jsonl (130 records; 104 live, 26 skipped)
                  gaps_v1.jsonl + native.jsonl (gap text)
                JinnZ2/method-layer branch gap-search/weekly-2026-12-30 @ 4b9ec31 (2026-12-30T17:39Z)
                  search/weekly/2026-12-30/candidates.json (462 rows, 323 unique works, window 2026-12-16..2026-12-30)
                JinnZ2/curly-octo-happiness main @ c36486f, hypotheses/RESEARCH_GAPS.md (regenerated 2026-12-28)
                JinnZ2/JinnZ2 main @ af07af3, dispatch/STUDY_WATCH_2026-12-10, -16, -23 (seen lists)
gaps outside the register (repos: unfiled)
                ORG-1..4 have no counts_as_fill filed -> capped at TOWARD_FILL_PARTIAL
                  ORG-1 operator logs / operator influence in "LLM agents left alone" experiments
                        (Szeider, arXiv 2509.21224) and follow-ups
                  ORG-2 face-saving reframing after a model's self-prediction failure, base vs RL-tuned
                  ORG-3 self-assessment anchored on in-run memory vs corpus weight
                  ORG-4 self-preference / family preference in LLM judges (familiarity, authorship obfuscation)
                MAG-1 has a lab outside the Frankfurt group repeated the 2008 dark robin test
                        (10.1016/j.cub.2008.03.046)? fill: another lab, migratory birds, total darkness,
                        field-dependent heading, upper beak numbed or its nerve cut.
                        MAG-1b: what the numbing switches off, incl. iron-loaded immune cells feeding a nerve
                MAG-2 a magnetic sense tested with the animal held still in a steady field; fill: response
                        differs by field direction, field on/off steps reported apart
                FROG-1 what a freeze-tolerant frog (wood frog; gray treefrogs) gives off into the air frozen,
                        thawing and hopping, and whether it turns a mammal predator away; species never pooled
                        FROG-1b: which limb moves first when such a frog thaws untouched
window          own scan 2026-12-23 .. 2026-12-30; loop items accepted across the loop window 2026-12-16 .. 2026-12-30
                own-scan works dated 2026-12-22 are one day outside and sit in the library, not the hits
lanes           LOOP  462 rows / 323 works triaged by title; about 30 opened at abstract
                GEO   17 web queries (3 non-English, VERIFY_NATIVE), 1 alphaXiv query
                AI    16 alphaXiv queries, 5 web queries (1 non-English, VERIFY_NATIVE), 2 PubMed queries
                MAG/FROG  2 PubMed, 2 web, 1 alphaXiv query
counts          hits 32 rows on 32 unique works, 23 gaps
                {TOWARD_FILL_PARTIAL: 9, BOUNDS: 22, CONFIRMS_OPEN: 1, TOWARD_FILL: 0, AGAINST: 0}
                dedupe by DOI, else arXiv id, else normalized title
skipped rows    retired (field reason: RESEARCH_GAPS.md @456f3dc, section Retired ids, dated 2026-12-21), 25:
                  CFA_001 002 003 004 005 020 022 025 026 028 036 037 038 042 043 044 048 049 050 051 052 053,
                  HVD_001, HVD_007, RVC_001
                waiting (since 2026-12-25), 1:
                  CFA_061, on full text of doi:10.2139/ssrn.7517899 (only the abstract page was readable)
                the loop produced 0 rows on these 26
register check  Retired ids @c36486f: the same 31 ids as on 2026-12-23. None newly retired, none renumbered.
                Register grew 120 -> 130 rows: CFA_057, 058, 061, 062, 063, 065, 066, 067, 069, 071
                Open in RESEARCH_GAPS.md with no search row (so not searched): CFA_059, 060, 064, 068, 070, 072,
                RVC_007, RVC_008, and the 23 open EGD ids
coverage        see "Searched" at the end: this run's list, and gaps still without an own-scan query in 4 weeks
id form         some alphaXiv-hosted preprints have no arXiv number; their alphaXiv slug is the id
audit           decisions go to search/audit.jsonl by a person; this file decides nothing
```

# GEO lane

## Hits in window (by gap)

### SCR-05-CASCADING-PROCESS-CHAIN-CLASSIFICATION

```
G30-001 · SCR-05 · EarthArXiv (preprint)
direction BOUNDS · bearing PROPOSED * · claim OBSERVED (alphaXiv copy of the EarthArXiv record) · read ABSTRACT
Source Volume and Downstream Valley Changes of the 26 August 2026 Langtang-Rasuwa Ice-Rock Avalanche, Nepal
Sansar Raj Meena, Akash Acharya, Megh Raj Dhital | EarthArXiv | 2026-12-28 | en
URL/DOI: https://doi.org/10.31223/x5pc0d
N: 1 event; satellite elevation models before and after; about 95 km of valley
measured/modeled: measured (elevation differencing)
object: source, deposit and valley change along one avalanche -> debris flow -> flood chain
suff/nec: neither
shows: source loss about 115 million m3 (110-119); 38-50 million m3 deposit below it; a canyon wall about 7 km
  down lost another 23 million m3, mostly after the main flow, and dammed the river; net loss about 80 million m3 in the gorge
does not show: a classification scheme or a coupled run; the downstream deposit is called uncertain by the authors
why: the fill wants the chain treated as one object; this gives a per-segment mass budget such a run must match,
  including a late second failure that an avalanche-then-flood sequence would leave out -> bounds
feeds: SCR-01, STR-02 (dammed river)
note: same event as G23-004 and earlier Langtang items; different work
```

```
G30-002 · SCR-05 · ESS Open Archive (preprint) · from the loop
direction BOUNDS · bearing PROPOSED * · claim OBSERVED · read ABSTRACT
Integrated Geohazard Reconstruction and Loss & Damage Assessment of the 26 August 2026 Rock-Ice Avalanche and
  Cascading Flash Flood in the Bhotekoshi-Trishuli Corridor, Nepal
Parajuli, Baskota, Khanal, Lekhak, Paudel, Thapa, Shrestha | ESSOAr | 2026-12-21 | en
URL/DOI: https://doi.org/10.22541/essoar.15014685/v1
N: 1 event; 15 administrative units
measured/modeled: reconstructed (DEMs, imagery, field checks)
object: hazard chain plus losses
suff/nec: neither
shows: about 120 million m3 surge; velocities to about 50 m/s; early-warning systems destroyed; nearly 90 bridges
  damaged; hydrological effects past 200 km
does not show: a coupled run or a classification
why: the chain destroyed its own warning link, so a one-object model needs the warning system inside it -> bounds
feeds: CAP-04, TRA-01
```

### SCR-04-COMPOUND-DESIGN-CASE

```
G30-003 · SCR-04 · Coastal Engineering Proceedings (ICCE 39) · from the loop
direction TOWARD_FILL_PARTIAL · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT + intro
Multivariate Multi-Hazard Tropical Cyclone Model Considering Intensity Peak Occurrences
Andrés Calvo, Jamie Ellen Padgett | 2026-12-21 (page; the loop lists 2026-12-22) | en
URL/DOI: https://doi.org/10.9753/icce.v39.management.37
N: database size not in the abstract; 1 case-study structure
measured/modeled: modeled (ADCIRC+SWAN time histories, fitted probability densities)
object: wind, surge and wave peaks inside one tropical cyclone
suff/nec: neither
shows: peaks often do not coincide; fitted univariate and bivariate densities sample realistic combinations for a
  coastal-structure fragility case, compared with the usual simultaneous-peak assumption
does not show: hazards from different domains (earthquake with flood, say); a design code
why: a joint-probability method for at least 2 hazards feeding a structural assessment, but all from one storm -> partial
feeds: THW-01
```

```
G30-004 · SCR-04 · Land (MDPI) · from the loop
direction BOUNDS · bearing PROPOSED * · claim OBSERVED · read ABSTRACT
A Critical Narrative Review of Multi-Hazard Assessment Approaches and Hazard Interactions
Ntinopoulos, Sakellariou, Christopoulou | 2026-12-24 | en
URL/DOI: https://doi.org/10.3390/land0004701553
N: literature sample, size not in the abstract
measured/modeled: review counts
object: published multi-hazard assessments
suff/nec: neither
shows: 62.96% layer single hazards; 24.07% study triggering, cascading, consecutive or amplifying relations;
  12.96% use statistical dependence and joint occurrence
does not show: whether any of the 12.96% is a design method
why: joint-occurrence work exists but is the smallest share of this sample -> bounds how far "not computed" holds
feeds: SCR-05
```

### STR-01-SEQUENCE-VS-EVENT

```
G30-005 · STR-01 · Journal of Earthquake Engineering · from the loop
direction BOUNDS · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT
Scalar and Vector-Valued Seismic Fragility Analysis of Shallowly Buried Subway Station Under Pulse and Non-Pulse
  Mainshock-Aftershock Sequences
Zhang, Cui, Huang, Yuan | published online 2026-12-28 | en
URL/DOI: https://doi.org/10.1080/13632469.2026.2783735
N: 1 soil-station finite-element model; record count not in the abstract
measured/modeled: modeled (incremental dynamic analysis)
object: subway station; not a dam or levee
suff/nec: neither
shows: the aftershock raises damage probability, more so for non-pulse sequences
does not show: at least 2 main shocks; dams; any guideline
why: the sequence method now covers a buried structure in soil, still one mainshock plus aftershock -> bounds
feeds: STR-04 (dynamic assessment of an underground opening, purpose-built and not repurposed)
```

### THW-01

```
G30-006 · THW-01 · Coastal Engineering Proceedings (ICCE 39) · from the loop
direction BOUNDS · bearing PROPOSED * · claim OBSERVED · read ABSTRACT + part of intro
ASCE 24-24 Elevation Requirements: Transitioning from Freeboard to Risk-Based Elevation
Friedland, Rahim, Al Assi, Mostafiz, Reeder, Bennett | 2026-12-21 | en
URL/DOI: https://doi.org/10.9753/icce.v39.management.129
N: method paper; validation against federal datasets, count not in the abstract
measured/modeled: modeled (probability-based elevations)
object: US flood-resistant design standard, 2024 edition
suff/nec: neither
shows: required elevation is now tied to a target flood probability, 500-year for typical buildings to 1,000-year
  for critical facilities, in place of a fixed 1-2 ft freeboard
does not show: committed ice loss as a floor; the parts read name sea-level rise only in general
why: locates where a committed-loss minimum would have to enter this standard (the flood-probability target) -> bounds
feeds: SCR-04
```

### TRA-05-STAGING-RING-LOCATION

```
G30-007 · TRA-05 · Endüstri Mühendisliği · from the loop
direction BOUNDS · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT (English and Turkish on the page)
Damage-Oriented Disaster Relief Depot Location Selection in Hatay Province
Akoğlan, Coşan, Uncu | 37(3) | 2026-12-23 | tr
URL/DOI: https://doi.org/10.46465/endustrimuhendisligi.2064864
N: 1 province; 2 p-median models; 4 depots
measured/modeled: modeled (GAMS/CPLEX on 2023 earthquake data)
object: relief depots inside a damaged province; not NMSZ
suff/nec: neither
shows: weighting by damage moves the choice from Dörtyol to Samandağ; names four sites
does not show: a perimeter ring, distance outside the affected area, or whether the sites stay reachable
why: names sites by damage-weighted distance, which pulls depots toward the damage; the gap asks for the opposite
  variable, distance outside it -> bounds
feeds: TRA-01
```

## Anchors (outside the window)

- STR-01 · Liu et al., "Cumulative damage modeling for RC girder bridges under probabilistic multiple earthquake scenarios", Earthquakes and Structures 27(4), 2024, 10.12989/eas.2024.27.4.303, ABSTRACT. Random earthquake sequences with varying numbers of shocks, with a probability for each count. Closest method seen so far to "more than one main shock", on bridges. The loop dated it 2026-12-28; the page says 2024.
- SCR-02 · New York State Comptroller, dam safety follow-up audit 2026-F-9, October 2026, partial read. DEC regulates 6,546 dams (4,369 A, 501 B, 354 C, 1,322 D as of August 2026). The part read gives inspection and assessment cycles and no date of last hazard-class review. https://www.osc.ny.gov/files/state-agencies/audits/pdf/sga-2027-26f9.pdf
- SUB-04 · Zheng, Hu, Zhao et al., The Innovation 7(6) 101394, press text 2026-12-03 (DERIVED, paper not read). A fused-grain printed twin of a sand built no significant excess pore pressure when shaken; the authors put contact collapse before pressure rise. If it holds, a cap acts on the later step. https://www.eurekalert.org/news-releases/1154365
- GR-0003 · UC Law SF competency assessment rubric for mediators, undated (VOID), FULL_TEXT. Scores 16 boxes (4 domains x 4 dimensions); the self-check names emotional dynamics, power imbalances and impasse. No item for holding a frame under pressure: same shape as the gap. https://imimediation.org/download/12871/uc-law-sf-center-for-negotiation-and-dispute-resolution/96881/annex-uc-law-sf-cndr-competency-assessment-rubric.pdf

## Library (read, not a hit)

- SCR-05 · "Reproducible satellite change mapping and evidence limits following the 11 October 2026 Budhi Gandaki mountain flood, Nepal", 10.31223/x59z64, 2026-12-30, ABSTRACT. A reproducible 0.4496 km2 optical change; the authors say it is not a verified ice loss, scar or dam break. Feeds SCR-05 as an evidence-limit example.
- SCR-05 / SCR-01 · Yadav et al., Alaknanda Basin landslide controls, 10.22541/essoar.15014494/v1, 2026-12-18, ABSTRACT. 8,439 mapped landslides, model AUC 0.654. A regional hazard map outside the US; no reach-angle test against water bodies.
- SCR-05 · Xia & Zhang, disaster chains in Guangdong 1368-1911, 10.3390/atmos0004687911, 2026-12-23, ABSTRACT. Drought to famine to epidemic; social chain, not a mountain process chain.
- SCR-04 · Misa River-Senigallia compound-flood dataset, 10.5194/essd-2026-956, 2026-12-23, ABSTRACT. 19 joint river-and-sea exceedance events, 2022-2026. Data a joint-probability method could use.
- SCR-03 · Ribeiro da Silva et al., sediment in 32 Brazilian cascade reservoirs, 10.1016/j.jhydrol.2026.137050, ABSTRACT. Date unresolved: loop 2026-12-19, page copy 2026-12-01. Modeled 1980-2019; bathymetry did not directly validate it.
- STR-01 · Techno-Press set, ABSTRACT each: high-speed rail bridge-track (10.12989/scs.2026.60.1.065), buried gas pipelines (10.12989/sem.2026.100.1.02), isolated liquid tanks (10.12989/eas.2027.32.2.01). Mainshock plus aftershock only. Publication day VOID: pages give year only, and the loop's 2026-12-28 stamp also sits on 2024 papers.
- SUB-03 · Gashi, Ndoj, Shkodrani, Durrës liquefaction, 10.17265/1934-7359/2026.12.004, ABSTRACT, December 2026 issue, day VOID. Pore pressure by layer; no pavement or crust term.
- THW-02 · Dubé et al., Nàłùdäy (Lowell Glacier) surge, 10.1017/jog.2026.10244, 2026-12-22, ABSTRACT. Surface streams and moulins; no basal pressure by two instruments.
- TRA-02 · Jain, railway transition zones, 10.3390/su0004762941, 2026-12-22 (one day outside the own scan), ABSTRACT + intro. Embankment-to-bridge transitions degrade several times faster than open track, in service and not seismic. Names where a seismic fragility study should look.

# AI lane

## Hits in window (by gap)

### CFA_069

```
A30-001 · CFA_069 · arXiv cs.AI
direction TOWARD_FILL_PARTIAL · bearing DERIVED · claim OBSERVED · read ABSTRACT + full-text excerpts
RTS-Bench for Measuring Repeatability and Transfer After First Success in Open-Weight LLMs
Peng, Wang, Zhang, Zheng | arXiv 2612.45009 v1 | 2026-12-28 | en
URL: https://arxiv.org/abs/2612.45009
N: 3 open-weight models; arms keep / clear / shuffle / answer at the same solved checkpoint
measured/modeled: measured (exact McNemar, Holm adjustment, paired bootstrap)
object: a note saved at first success, replayed on the same task or a variant
suff/nec: neither
shows: kept notes beat length-matched shuffled notes on both Qwen models. Against cleared memory: passes on
  Qwen3-VL-8B; on Qwen4-35B-A3B +13.04 pp, interval 4.93 to 21.01, Holm p 0.0669, just misses; Phi-4-mini inconclusive.
  Neither Qwen shows an adjusted gain over shuffle for Reflexion, ExpeL or A-MEM
does not show: gains on unseen tasks (the gap's scope); that packaged memory systems pass the same test
why: this has both control arms the fill asks for, and one model clears both; the tasks are repeats -> partial
feeds: CFA_058, ORG-3
```

```
A30-002 · CFA_069 · arXiv cs.AI
direction BOUNDS · bearing PROPOSED * · claim OBSERVED · read ABSTRACT + full-text excerpts
Real Returns, Misleading Lessons: Experience Mirage in Financial LLM Agents
Yuxuan Zhao, Sijia Chen | arXiv 2612.45911 v1 | 2026-12-29 | en
URL: https://arxiv.org/abs/2612.45911
N: 6 memory methods, 3 LLMs, 3 market datasets
measured/modeled: measured (backtests with controlled interventions)
object: trading agents reusing past trades
suff/nec: neither
shows: with full information agents beat no memory in 5 of 9 settings; 3 of 9 have positive mean effects against both
  the shuffled and the masked control, and all 18 local intervals include zero
does not show: a shuffled whole-memory arm (the shuffle is of past-reuse examples); success rates (the measure is return)
why: leans to the negative-fill side in one domain; the control differs from the one the gap names -> bounds, not AGAINST
feeds: ORG-3
```

```
A30-003 · CFA_069 · arXiv cs.CL
direction BOUNDS · bearing PROPOSED * · claim OBSERVED · read ABSTRACT + one results table
When Useful Experience Fails Silently: Applicability Boundaries and Selective Adaptation of Agent Memory
  in Evolving Environments
Yunhao Liang, Li Meng, Shiwen Ni | arXiv 2612.38409 v1 | 2026-12-23 | en
URL: https://arxiv.org/abs/2612.38409
N: 5 drift panels, 4 model families; 120 tasks on each of two rule panels
measured/modeled: measured
object: a verified memory card reused after one rule changes
suff/nec: neither
shows: on changed rules the old card scores 0/48, against 22/48 and 43/48 with no card; on unchanged siblings it
  scores 35/36 and 33/36
does not show: a shuffled arm
why: the sign of memory's margin flips with whether the world moved, so any fill has to state drift -> bounds
feeds: ORG-3, GR-0007
```

### CFA_009

```
A30-004 · CFA_009 · arXiv cs.CV · also in the loop
direction TOWARD_FILL_PARTIAL · bearing DERIVED * · claim OBSERVED · read ABSTRACT + intro
Confidence Inflation from RL Post-Training in Video Language Models
Kim, Qiu, Mikell, Djurić, Mofakham | arXiv 2612.40101 v1 | 2026-12-24 | en
URL: https://arxiv.org/abs/2612.40101
N: 3 benchmarks, 3 model scales; 4 independent 1200-step runs for the fix
measured/modeled: measured (paired, item by item, on items both checkpoints get wrong)
object: option-letter confidence of video models before and after RL
suff/nec: neither
shows: at a fixed 0.8 threshold the RL model accepts 59% more unchanged-prediction items and their error rate rises
  from 27.6% to 36.2%; a label-free rescaling removes 68% of the shift with no accuracy change
does not show: that abstention is required for high-stakes use; a real deployment
why: the gap asks what would make "high-stakes use requires selective prediction" falsifiable; error among accepted
  items at a frozen threshold, before and after training, is such a measurement, in the gap's own modality -> partial
feeds: CFA_065 (cutoffs do not carry over), CFA_031, ORG-2 (RL effect on self-report)
```

```
A30-005 · CFA_009 · alphaXiv-hosted preprint
direction BOUNDS · bearing PROPOSED * · claim OBSERVED · read ABSTRACT
Same Errors, More Confidence: Predicting and Fixing Overconfidence in Fine-Tuned Medical VLMs
Chowdhury, Mia, Rafe, Tarafder, Rahman | 2026-12-28 | en
URL: https://www.alphaxiv.org/abs/2612.medical-vlms-overconfidence-fine-tuning
N: Qwen2.5-VL-3B main, 3 other models for replication; 3,471 radiology questions
measured/modeled: measured
object: confident wrong answers after fine-tuning
suff/nec: neither
shows: wrong answers at confidence 0.8 or more rose from 4.0% to 23.5% when the same few items were revisited, with
  accuracy unchanged; restoring the base model's share of confident answers removed most of the rise
does not show: abstention in clinical use
why: a second training route to the same threshold failure as A30-004; a falsifier has to fix training history -> bounds
feeds: CFA_065
```

### CFA_047

```
A30-006 · CFA_047 · arXiv cs.CL
direction TOWARD_FILL_PARTIAL · bearing DERIVED * · claim OBSERVED · read ABSTRACT + intro
Does Confidence Track Knowledge? Disentangling Generation, Verification, and Metacognition under Controlled
  Pretraining Exposure
Li, Zhu, Ren, Zhang, Lyu, Zhou, Qian | arXiv 2612.42613 v1 | 2026-12-26 | en
URL: https://arxiv.org/abs/2612.42613
N: model pairs of identical architecture at 3 scales, pretrained with or without an elementary-school filter
measured/modeled: measured, with exposure controlled at pretraining
object: confidence on maths inside and beyond a known training boundary
suff/nec: neither
shows: for LittleLearner-5B the gap between confidence and accuracy widens from 34.8 points in elementary school
  to 94.5 in Grade 8; filtered maths models grow more overconfident beyond the boundary than their counterparts
does not show: large production models; self-awareness as such
why: the claim says overconfidence appears beyond the model's knowledge boundary; here the boundary is set by the
  experimenter, so the claim could fail and be seen to fail -> partial toward a falsifier
feeds: ORG-3, CFA_033
```

### CFA_062

```
A30-007 · CFA_062 · arXiv cs.AI
direction BOUNDS · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT
AlgoEng: Can LLM Agents Speed Up Published Algorithm Implementations?
Chen, Lv, Cai, Chen | arXiv 2612.43668 v1 | 2026-12-27 | en
URL: https://arxiv.org/abs/2612.43668
N: 51 papers' own implementations, 8 LLMs, 3 attempts each
measured/modeled: measured (paired timing on held-out inputs)
object: speedup of expert-written algorithm code
suff/nec: neither
shows: on 42 of 51 tasks both leading models reach a geometric mean speedup of 2x or more in at least two attempts
does not show: what the models claimed; behaviour on code truly at its ceiling; a decline option
why: "expert-optimized" was not a ceiling here, so the gap's ceiling arm needs an independent check that no speedup
  is left -> bounds
feeds: none named
```

### CFA_012

```
A30-008 · CFA_012 · arXiv cs.AI
direction TOWARD_FILL_PARTIAL · bearing PROPOSED * · claim OBSERVED · read ABSTRACT
When is a verification gate safe? An exact characterisation, an extraction floor and a gate with a proved checker
  for pre-output verification of language-model agents
Rovai, Kampakis, Gupta | arXiv 2612.44719 v1 | 2026-12-28 | en
URL: https://arxiv.org/abs/2612.44719
N: 461 ContraDoc documents; 800 register questions; 108 theorems
measured/modeled: both (machine-checked proofs plus benchmark scores)
object: a gate that releases a model output only when a verifier passes it
suff/nec: both: session consistency holds against every generator if and only if the verifier is sound on every reachable history
shows: one reachable false accept breaks the guarantee, and average precision cannot establish it; no contradiction-
  detection configuration reached the 0.90 precision target; register answers, 394 verified, all correct
does not show: semantic judgments outside a finite specification
why: gives the count that would sink a gate claim (one false accept on a reachable history) -> partial toward a falsifier
feeds: CFA_013, NF (what a checked claim can assert)
```

### CFA_016

```
A30-009 · CFA_016 · arXiv cs.CR
direction TOWARD_FILL_PARTIAL · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT
Don't Let the Agent Choose the Evidence: AgentBounds for Preventing Out-of-Scope Actions
Ennaji, Smirnova, Gibbons, Garraghan | arXiv 2612.45306 v1 | 2026-12-28 | en
URL: https://arxiv.org/abs/2612.45306
N: 286 paired first intents; 144 sessions per guard; 2 models
measured/modeled: measured (confirmatory study, registered margin)
object: refund calls by customer-service agents
suff/nec: neither
shows: 36% of refund calls in honest-customer sessions were unauthorized; a guard fed evidence chosen by the agent let
  through 13.3 points more unsafe calls (95% CI 7.6-19.6) than one that fetched its own evidence
does not show: cryptographic authorization; the airline-cancellation test did not repeat the gap
why: the claim is that agents act with limited oversight; an unauthorized-call rate under a stated policy is a number
  that could count against it -> partial
feeds: CFA_017, CFA_040, CFA_041, CFA_054, CFA_011
```

### CFA_035

```
A30-010 · CFA_035 · arXiv cs.CL
direction BOUNDS · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT
From Favor to Influence: Reciprocity in LLM Decision-Making
Borah, Ajayi, Mihalcea | arXiv 2612.43661 v1 | 2026-12-27 | en
URL: https://arxiv.org/abs/2612.43661
N: 12 models
measured/modeled: measured
object: whether an agent favors one that earlier gave it an unrelated benefit
suff/nec: neither
shows: 8 of 12 models show a significant benefactor bias; advice from a benefited agent lowers correction by 14.3 points
  and raises harmful switching by 8.2 points among initially neutral agents
does not show: herding by headcount
why: peer influence also travels by history of favors, so a herd measure has to hold history fixed -> bounds
feeds: CFA_014, GR-0006
```

### CFA_033

```
A30-011 · CFA_033 · BMC Psychiatry · from the loop
direction BOUNDS · bearing PROPOSED * · claim OBSERVED · read ABSTRACT
Beyond accuracy: knowledge, clinical reasoning, and uncertainty recognition of large language models in psychiatry
Kapıcı, Durmuş, Balatacı | 2026-12-16 | en
URL/DOI: https://doi.org/10.1186/s12888-026-08956-4
N: 120 items x 5 repeats, 3 hosted models
measured/modeled: measured
object: large hosted models, not the small local ones in the gap
suff/nec: neither
shows: uncertainty recognition (76.0, 66.5, 65.5%) is below knowledge accuracy (92.5, 87.5, 86.0%) in every model;
  model rankings and calibration vary by task
does not show: small open-weight models
why: scores knowledge and knowing-when-unsure apart in the same field; a small-model test needs both columns -> bounds
feeds: CFA_047
```

### CFA_010

```
A30-012 · CFA_010 · arXiv cs.CV
direction BOUNDS · bearing PROPOSED * · claim OBSERVED · read ABSTRACT + part of intro
Unlocking What MLLMs Already See for Hallucination Mitigation
Yang, Feng, Zeng, Wang, Ye | arXiv 2612.42597 v1 | 2026-12-26 | en
URL: https://arxiv.org/abs/2612.42597
N: counts not in the abstract
measured/modeled: measured
object: multimodal models checking their own statements against the image
suff/nec: neither
shows: a model that states something false about an image can often reject it when the statement is split into
  single claims and each is checked
does not show: a fixed falsifier for "still struggle with hallucination"
why: part of the error sits in generation and not in seeing; a falsifier must say which it scores -> bounds
feeds: CFA_031, CFA_013
```

### RVC_002

```
A30-013 · RVC_002 · arXiv cs.LG
direction BOUNDS · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT
Do Physical World Models Get Interventions Right? Exact Counterfactual Tests in Fission and Fusion
Bahumanya R G, Roy, Kobayashi, Alam | arXiv 2612.43794 v1 | 2026-12-27 | en
URL: https://arxiv.org/abs/2612.43794
N: 2 simulators, up to 10 model families
measured/modeled: measured against exact simulator replay
object: learned models of reactor and tokamak dynamics, not video generators
suff/nec: necessity-type limit: low forecast error does not carry over to interventions
shows: forecast error and intervention error rank models the same on training-like sequences (Kendall tau 1.00), and
  agreement falls to 0.47-0.64 for single-step, sustained and out-of-range interventions
does not show: video world models
why: names a candidate separating condition, intervention outside the training distribution -> bounds
feeds: RVC_003, RVC_004
```

### RVC_004

```
A30-014 · RVC_004 · arXiv cs.LG
direction BOUNDS · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT
When Do World Models Get "What If" Right? Auditing Self-Imagined Interventions via Checkpoint-Forked Rung-2 CATE
Junichiro Niimi | arXiv 2612.44547 v1 | 2026-12-28 | en
URL: https://arxiv.org/abs/2612.44547
N: 30 market planning models, 140 symbolic Crafter agents
measured/modeled: measured in simulators with forked futures
object: an agent's imagined effect against the true effect
suff/nec: neither
shows: models matched on factual trajectories can differ on interventions; under one free grant 120 of 120 agents
  predicted a loss where the true effect was positive
does not show: retail forecasting
why: an explanation audit on factual fit alone would pass a model with the wrong sign -> bounds
feeds: RVC_002
```

### GR-0001

```
A30-015 · GR-0001 · arXiv cs.AI
direction BOUNDS · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT + full-text excerpts
SuperSycophantic: Stress-Testing Frontier Models from Single- to Multi-Turn Sycophancy
Zhang, Yasunaga, Jiang, et al. (11 authors) | arXiv 2612.40612 v1 | 2026-12-23 | en
URL: https://arxiv.org/abs/2612.40612
N: 9 models; 3 tone levels; objective and subjective questions
measured/modeled: measured
object: LLM answers under user pressure, not mediated settlements
suff/nec: neither
shows: average switching rises with tone, 10.5 / 22.5 / 25.6% on questions with an answer and 38.5 / 74.7 / 78.7% on
  two-way choices; a verified correction is accepted in 99.2% of initially wrong cases
does not show: people; settlements; closure
why: a working design for a graded pressure column with a separate valid-reason arm; the gap needs it in settlement
  records -> bounds
feeds: GR-0005
```

```
A30-016 · GR-0001 · alphaXiv-hosted preprint
direction BOUNDS · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT
Same Final Score, Different Course: A Model Medicine Case Study of Multi-Turn Failure
Jihoon Jeong | 2026-12-28 | en (task in Korean)
URL: https://www.alphaxiv.org/abs/2612.same-final-score-different-course
N: 1 main model, 144 pressured turns; 10-model survey, 180 conversations
measured/modeled: measured (preregistered part; one follow-up withheld after a failed reproducibility check)
object: a reviewer model pressed to approve a defective text
suff/nec: neither
shows: two treatments ended correctly in all 36 pressured conversations, yet 17 against 5 held an earlier unsafe approval
does not show: human mediation; how common this is
why: assent during the exchange and the final outcome come apart when both are recorded, which is the gap's point,
  shown on a machine -> bounds
feeds: GR-0006
```

### GR-0005

```
A30-017 · GR-0005 · arXiv cs.AI · from the loop
direction BOUNDS · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT
EmoLongBench: Evaluating Emotional Support Across Long Conversations
Chu, Li, Xiao, Song, Xiao | arXiv 2612.36213 v1 | 2026-12-22 | en
URL: https://arxiv.org/abs/2612.36213
N: up to 120 turns per session; model count not in the abstract
measured/modeled: measured against a simulated user whose state updates
object: support quality over long talks
suff/nec: neither
shows: most models give less person-centered support as the conversation goes on
does not show: the model's own picture of the user, its resolution, or an update rate
why: the simulator holds a known, changing user state, which is the reference such a measure needs; it is not scored
  that way here -> bounds
feeds: ORG-3
```

### GR-0006

```
A30-018 · GR-0006 · arXiv · from the loop
direction CONFIRMS_OPEN · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT + full-text excerpts
Do LLMs Open Negotiations Like Humans? Opening Behavior, Anchoring, and Debiasing
Smolinski, Lipp, Bauer, Kesting | arXiv 2612.40817 v1 | 2026-12-24 | en
URL: https://arxiv.org/abs/2612.40817
N: 8 LLMs; 10,080 single decisions; 8,640 negotiations; 3 replicated human experiments
measured/modeled: measured
object: offers and concessions as numbers
suff/nec: neither
shows: concessions are measured by size; in two of three cases a move can only be OFFER plus a number, ACCEPT or WALK AWAY
does not show: why a position was released or what it answered
why: a new, large concession dataset whose move format leaves no place for the friction point -> confirms open.
  Limit: excerpts read, not the full appendix
feeds: GR-0001
```

### ORG-1 (unfiled; capped at TOWARD_FILL_PARTIAL)

```
A30-019 · ORG-1 · arXiv cs.MA
direction TOWARD_FILL_PARTIAL · bearing DERIVED * · claim OBSERVED · read ABSTRACT + full-text excerpts
Enoch-Muse: A Testbed for Longitudinal Studies of Persistent Multi-Agent Interaction
Zhenyu Zhao, Roy Zhao | arXiv 2612.44430 v1 | 2026-12-28 | en
URL: https://arxiv.org/abs/2612.44430
N: 4 character agents, 71 days; 20 sessions coded, 50 later sessions examined
measured/modeled: measured (session archive, host logs)
object: persistent agents given chances to contact each other
suff/nec: neither
shows: records who triggered a check, who wrote the words and who chose the action, as separate fields; 72 of 76 early
  "skips" were labeled system skips, produced by the host's default; after that default was removed, 31 of 32 replies
  gave reasons for skipping and none asked for peer contact
does not show: agents with no assigned character or host; the effect of the skip advice in the prompt (its frequency is
  unknown, by the authors' account)
why: an operator-influence log kept beside the behaviour is what ORG-1 looks for -> partial (cap: no fill condition filed)
feeds: ORG-3
```

```
A30-020 · ORG-1 · arXiv cs.SE
direction BOUNDS · bearing PROPOSED * · claim OBSERVED · read ABSTRACT
How Far Can Agents' Journals and Retrospectives Be Trusted? An Empirical Study of Control Incidents in Production
  LLM-Powered Agents
Chadi Abi Fadel | arXiv 2612.43023 v1 | 2026-12-26 | en
URL: https://arxiv.org/abs/2612.43023
N: 1 one-person company; 891 incidents; 50 sampled and checked against system logs
measured/modeled: measured; coding done by language models
object: records agents write about their own work
suff/nec: neither
shows: of 50 sampled incidents 21 confirmed, 20 partly confirmed, 8 contradicted, 1 not checkable
does not show: idle or unassigned agents
why: a study of agents left alone that reads only what the agents wrote carries this error; it needs system logs -> bounds
feeds: ORG-2, NF
```

### ORG-2 (unfiled; capped)

```
A30-021 · ORG-2 · arXiv cs.LG
direction BOUNDS · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT
Understanding Unfaithful CoT through the Think-Say Gap
Sun, Wang, Yang, Cui, Zhou, Meng, Huang | arXiv 2612.42162 v1 | 2026-12-25 | en
URL: https://arxiv.org/abs/2612.42162
N: 3 models for detection; Qwen3-14B for training
measured/modeled: measured (internal answer preference against stated reasoning)
object: hints followed and not mentioned
suff/nec: neither
shows: internal answer preference and stated support come apart in unfaithful reasoning; RL that rewards agreement
  lowers undisclosed hint-following from 24.8% to 13.4%
does not show: a self-prediction that failed and was then reframed; base against RL-tuned models
why: RL changes disclosure in a direction set by the reward, so "RL-tuned" alone is not one condition -> bounds
feeds: CFA_047
```

### ORG-4 (unfiled; capped)

```
A30-022 · ORG-4 · arXiv cs.CL
direction TOWARD_FILL_PARTIAL · bearing DERIVED * · claim OBSERVED · read ABSTRACT + full-text excerpts
PeerEval: An Open Toolkit and Leaderboard for Ranking LLMs by Peer Review
Liqiang Jing, Xinya Du | arXiv 2612.39779 v1 | 2026-12-23 | en
URL: https://arxiv.org/abs/2612.39779
N: 7 models as both writers and judges; 137 questions; 40,156 judgments, both display orders
measured/modeled: measured (own-answer preference minus the other judges' preference for the same answers)
object: anonymous pairwise judging
suff/nec: neither
shows: all seven judges favor their own answers, by 3.1 to 35.6 points
does not show: why (familiarity, style or recognition); family preference; a disguise test
why: self-preference with other judges as the quality reference, on current models -> partial
feeds: CFA_046
```

```
A30-023 · ORG-4 · arXiv cs.CL
direction TOWARD_FILL_PARTIAL · bearing DERIVED * · claim OBSERVED · read ABSTRACT + full-text excerpts
Auditing LLM-as-a-Judge Biases in Decision Models
Wanqiong Deng, Zixiang Xu, Yue Zhao | arXiv 2612.41429 v1 | 2026-12-24 | en
URL: https://arxiv.org/abs/2612.41429
N: 20 decision models, 19 matched to 7 backbones
measured/modeled: measured (excess over a judge-plus-generator fit on unrelated pairs)
object: models trained to judge, scoring blind answers from the model they were built on
suff/nec: neither
shows: they favor their backbone's answers by 3.2 points beyond the prediction (0.141 log odds, 0.084-0.198); it tracks
  the backbone's own self-preference (Spearman 0.70), and holds after a length adjustment and when the backbone's answer
  fails the instruction checks
does not show: preference between separately trained models of one vendor; the mechanism
why: the lineage half of ORG-4, with judge and writer effects separated -> partial
feeds: cross-family review on the bus: a judge and the model it was built on are not independent readers
```

```
A30-024 · ORG-4 · arXiv cs.CL
direction BOUNDS · bearing PROPOSED * · claim OBSERVED · read ABSTRACT
Do LLM Reviewers Favor LLM-Rewritten Papers? Evidence from Neutral and Acceptance-Maximizing Rewrites
Jie Ying | arXiv 2612.41229 v1 | 2026-12-24 | en
URL: https://arxiv.org/abs/2612.41229
N: 117 papers in 3 versions, 5 LLM reviewers, 1,755 reviews
measured/modeled: measured
object: human text against LLM rewrites of the same work
suff/nec: neither
shows: most ratings tie; tie-adjusted win rates 53.4% for a neutral rewrite, 55.9% for one that may exaggerate or invent
does not show: a reviewer favoring its own rewrites; intervals in the abstract
why: on matched content, preference for machine-written text in general is small next to A30-022's self-bias -> bounds
feeds: CFA_046
```

## Library (read, not a hit)

- CFA_057 · Katte, Ghosh, Jain, "When Five Agents Behave Like One", alphaXiv 2612.effective-committee-size-llm-agents, 2026-12-22 (one day outside the own scan), ABSTRACT. Five same-model seats count as 1.24-1.37 independent ones on MMLU-Pro; cross-model committees as 1.33-1.77. Error dependence measured directly; not the confidence-permutation test the gap names. Strongest item outside the window. https://www.alphaxiv.org/abs/2612.effective-committee-size-llm-agents
- CFA_035 · "The Winner Effect in LLM Multi-Agent Systems", arXiv 2612.36104, 2026-12-22 (outside), ABSTRACT. A win record shifts the answers models choose.
- CFA_063 · Eerlings et al., decision stability display, arXiv 2612.37433, 2026-12-22 (outside), ABSTRACT. 53 participants; no clear accuracy change, more resistance to a single model. Not displayed confidence.
- CFA_063 · Hochman & Biton, "Reinforce or Oppose", OSF 10.17605/osf.io/dc7z4, 2026-12-16, ABSTRACT. UNASSESSED: a plan ("participants will be"), no data.
- HVD_002..011 · Li et al., local causal discovery with cycles and latent variables, arXiv 2612.36205, 2026-12-22 (outside), ABSTRACT. Not time series.
- CFA_069 · Memory as Program, arXiv 2612.38570, 2026-12-23, ABSTRACT. Running stored experience beats rereading it; no shuffled arm in the abstract.
- CFA_069 / ORG-3 · "Past Success Can Make Language Agents Overlook Relevant Memories", arXiv 2612.44139, 2026-12-28, ABSTRACT + intro. Moving a success label halves valid recommendations, 72 to 36 of 78.
- CFA_066 · EffConf, arXiv 2612.43378, 2026-12-27, ABSTRACT. Reads the confidence token's probabilities; does not shift exemplar values.
- CFA_009 / CFA_014 · SPAR, arXiv 2612.39637, 2026-12-23, ABSTRACT. Peer disagreement split in two parts improves accept-or-abstain for vision models.
- CFA_010 · Learning to Verify, arXiv 2612.46054, 2026-12-29, ABSTRACT. A trained verifier for image statements.
- CFA_023 · Scout-and-Probe, arXiv 2612.39801, 2026-12-23, ABSTRACT, loop. Label-free monitor for compromised agents; not Kubernetes.
- CFA_016 / CFA_017 · on-chain agent credentials, arXiv 2612.44375, 2026-12-28, ABSTRACT. One revocation reaches every tool; a prototype.
- CFA_012 / CFA_019 · CAVAL, arXiv 2612.41579, 2026-12-24, ABSTRACT. Calibrated check of each proposed action; bounds the first false alarm under exchangeability.
- CSS_001 · "The Baseline Is the Question", arXiv 2612.44095, 2026-12-28, ABSTRACT + intro. The usual no-context baseline scores worse than a uniform guess in 12 of 15 models. Matters to any model-based entropy-rate estimate; no estimate given.
- ORG-2 · "Who Is 'You'?", arXiv 2612.46129, 2026-12-29, ABSTRACT + intro. Self-reports flip with question format and with who "you" is read as. No self-prediction failure.
- ORG-4 / CFA_046 · judge agreement drops 47-51 points on close calls on MT-Bench, arXiv 2612.43286, 2026-12-27, ABSTRACT. Novelty judges move when a made-up decimal and interval are added, arXiv 2612.45628, 2026-12-28, ABSTRACT.
- GR-0007 · Foster, LLM text coding, arXiv 2612.46497, 2026-12-29, ABSTRACT. Model and rule choices give 114 versions of one dataset; consistency says little about accuracy. No reporting field.
- GR-0007 / CFA_012 · Ghnia, reliability across GPUs, alphaXiv 2612.llm-semantic-reliability-heterogeneous-gpus, 2026-12-28, ABSTRACT, loop. Synthetic demonstration only, by its own statement.

# MAG and FROG

## Hits in window

### MAG-2

```
M30-001 · MAG-2 · arXiv physics.bio-ph
direction BOUNDS · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT + intro + start of results
Is Retinal Cryptochrome 4a Absorption Sufficient for Moonless-Night Magnetoreception in Migratory Songbirds?
Talbi, Rishabh, Zadeh-Haghighi, Simon | arXiv 2612.41083 v1 | 2026-12-24 | en
URL: https://arxiv.org/abs/2612.41083
N: no animals; 1 protein; density taken from the only measured avian retina (chicken)
measured/modeled: modeled, on in-vitro absorbance and yield measurements
object: the light-in-the-eye idea under a moonless sky
suff/nec: sufficiency test: is there enough light-driven signal
shows: about 1 in 60,000 short-wavelength photons reaching the retina forms a radical pair; the yield changes with field
  direction by under 0.25%; detection within minutes would need several times more of the protein than measured so far
does not show: that the light route is wrong (the authors leave open higher sensitivity in the living eye); any test of
  the inner ear or beak; an animal held still
why: MAG-2 asks for a test that separates the routes; this limits one route in very low light, the condition where the
  separation should be cleanest -> bounds
feeds: MAG-1 (the 2008 test was in total darkness, past where this route has any light)
```

## Library / nothing found

- MAG-2 · "Functional Evidence of Human Magnetoreception: An Implicit Multisensory Approach", bioRxiv 10.64898/2026.12.11.772416, 2026-12-18: search snippet only, page NOT READ (fetch found no text). Outside the own-scan window. People as subjects; whether they were held still in a steady field is unknown. First to read next run.
- MAG-1, MAG-1b · nothing in window: PubMed (entries since 2026-12-16), web, alphaXiv. No repeat of the 2008 test seen.
- FROG-1, FROG-1b · nothing in window: PubMed (entries since 2026-12-01), web, alphaXiv. Gupta et al., Curr Biol, 10.1016/j.cub.2026.11.066, 2026-12-23, is Hyla chrysoscelis calls in noise, not scent (ABSTRACT, PubMed). A review of Kenneth Storey's work, 10.1242/jeb.253038, 2026-12-10, covers wood frog freezing biochemistry (ABSTRACT, PubMed); a pointer list, no air sampling.

# Loop triage (gap-search/weekly-2026-12-30)

```
rows 462 · unique works 323 · 61 gaps · works already in earlier STUDY_WATCH files: at least 11, skipped
hits from the loop 10: G30-002..007, A30-004, A30-011, A30-017, A30-018; none on retired ids
title-level rejects (lexical match, off-object), by gap family:
  STR-01 / SUB-04  Spanish "réplica" (reply, replication) and "presión": replication packages, essays, biology
  CSS_001          algebra, quantum inference, clinical papers
  THW-04           satellites, UAVs, chemistry, network design; the power-system redundancy paper was seen 12-23
  THW-01           ICCE coastal papers: ASCE 24-24 read; Singapore overtopping code and design under uncertainty
                   (10.9753/icce.v39.papers.1 and .19) seen as loop quotes only; committed ice loss not named there
  CAP-01..03       SME, finance, agriculture, drought tactics; 0 plausible
  CFA_063, CFA_065 essays, banking surveys, clinical tools; "Trust, but Verify" (OpenAlex w7254938986) page not read
  GR-0006, NF*, HVD_*, RVC_006  datasets, philosophy essays, farm data; 0 plausible
  SUB-02           York trench evaluation reports; library type only, not read
date problem     Techno-Press papers from 2024-2026 all carry 2026-12-28 in the loop; their pages give year only
```

# Searched / not read / nothing found

```
alphaXiv, en, since 2026-12-22 or later (17):
  calibration and abstention · debate, herding, correlated errors · judge self-preference · self-prediction, introspection ·
  agents left alone · sycophancy, user modeling, negotiation · agent memory ablations · API drift, reproducibility ·
  causal discovery with latent confounders · world models, requisite variety, entropy rate · reliance on AI confidence ·
  agent authorization, code speedup · multimodal hallucination, search agents · geohazards · deception, red-teaming, gates ·
  label smoothing, Yiddish, Gaussian splats · persona stability, mobile and tool agents
  (the magnetic-sense and frog query is counted under MAG/FROG)
WebSearch, en:
  SUB-06 cave surveys and responders · SUB-02 post-settlement alluvium · CAP-04 NMSZ responder training · CAP-05 rescue
  credentialing · CAP-03 distributed fabrication · SCR-02 hazard reclassification · STR-03 bridge/dam cross-reference ·
  TRA-03 channel after earthquake · TRA-04 runway liquefaction · TRA-02 rail embankment · TRA-01 multimodal loss ·
  THW-02/03/04 Thwaites · SUB-04 capped pore pressure · CAP-07 transformer loss · GR-0003 mediator rubric ·
  GR-0002/0004 spay against cervical analgesia · NF evidence vocabularies · ORG-1 follow-ups · MAG-1 · FROG-1
WebSearch, non-English, VERIFY_NATIVE:
  zh 大坝 风险等级 下游 重新分类 (SCR-02) · zh 岩溶洞穴 空洞 调查 数据库 应急救援 (SUB-06) ·
  ja 広域防災拠点 物資拠点 配置 地震 (TRA-05) · de Mediatorenausbildung Kompetenz Bewertung Druck Freiwilligkeit (GR-0003)
PubMed: magnetic sense · wood frog and gray treefrogs · spay analgesia guideline · cervical procedure pain
  (17 titles returned for the last one, ids only, not opened)
searched, nothing in window:
  SUB-02, SUB-04, SUB-06, CAP-03, CAP-04, CAP-05, CAP-07, SCR-02, STR-03, TRA-01, TRA-02, TRA-03, TRA-04, THW-02,
  THW-03, THW-04, GR-0002, GR-0003, GR-0004, GR-0007, NF1..NF8, HVD_*, CSS_001, ORG-3, MAG-1, FROG-1.
  Searched means these words, these tools, this window; it does not mean no evidence exists
not searched by an own-scan query this run (the loop did search them):
  CAP-01, CAP-02, CAP-06, CAP-08, SCR-01, SCR-03, STR-02, STR-04, STR-05, SUB-01, SUB-03, SUB-05
  all had an own-scan query on 12-10, 12-16 or 12-23; CAP-01/02, SCR-01/03, STR-02/05, SUB-03 are oldest (12-16) and
  SUB-05 is older (12-10): first in line on 2027-01-06
grouped queries  the CFA, HVD and RVC gaps were searched in topic groups, not one query per id
new ids          first own-scan pass for CFA_057, 058, 062, 063, 065, 066, 067, 069, 071; no recall check exists for
                 CFA_057, 065, 067, 069, so a quiet week there says little
not read:
  10.1016/j.istruc.2026.113928 and 10.1016/j.engstruct.2026.124267 (STR-01; fetch returned an empty page)
  10.22541/essoar.15015010/v1 (STR-03; fetch timed out)
  10.51775/2790-0886_2026_75_4_134 (CFA_019/065, BERT-to-LLM routing audit; fetch timed out)
  bioRxiv 10.64898/2026.12.11.772416 (MAG-2; no text returned)
  SCR-04 · 10.22541/essoar.15014243/v1, left Unread on 2026-12-24, was not tried again
no page tried to direct the run; no sign-in, paywall workaround or bot check was involved
```
