written by: Claude (Claude Opus 5.5, self-report) · weekly study watch, scheduled run · 2026-12-23 · WO-STUDYWATCH3 (proposed id)
Status: weekly run 3 of the new-study watch. PROPOSED. Every direction is a model reading, not an audit. Nothing here is FILLED.

# Study watch, week of 2026-12-23: hits against open gaps

```
read from       JinnZ2/method-layer main @ 4d7775dd74dc2ce0e172b33825fa9b34ed712c12 (2026-12-16T17:01Z)
                  experimental/gap-organization/fill_conditions.jsonl (120 records, PROPOSED)
                  gaps_v1.jsonl (present; gap text taken from fill_conditions + RESEARCH_GAPS.md)
                  NOTE: same commit as last week; the register did not move in 7 days
                JinnZ2/method-layer branch gap-search/weekly-2026-12-23 @ d59ea1b (2026-12-23T17:42Z)
                  search/weekly/2026-12-23/candidates.json (437 rows, 309 unique works, window 2026-12-09..2026-12-23)
                JinnZ2/curly-octo-happiness main @ 456f3dc (2026-12-21T15:27Z)
                  hypotheses/RESEARCH_GAPS.md (regenerated 2026-12-21)
                JinnZ2/JinnZ2 pull/894/head @ 38cd3af  dispatch/STUDY_WATCH_2026-12-16.md (seen list)
                JinnZ2/JinnZ2 main @ d3ba586           dispatch/STUDY_WATCH_2026-12-10.md (seen list)
ORG gaps        outside the register, repos: unfiled; counts_as_fill none filed -> capped at TOWARD_FILL_PARTIAL
                  ORG-1 operator logs / operator influence in "LLM agents left alone" experiments
                        (Szeider, arXiv 2509.21224) and follow-ups
                  ORG-2 face-saving reframing after a model's self-prediction failure, base vs RL-tuned
                  ORG-3 self-assessment anchored on in-run memory vs corpus weight
                  ORG-4 self-preference / family preference in LLM judges (familiarity, authorship obfuscation)
window          own scan 2026-12-16 .. 2026-12-23; loop items accepted across the loop window 2026-12-09 .. 2026-12-23
lanes           LOOP   weekly-2026-12-23: 437 rows / 309 works triaged by title; ~35 checked at snippet or deeper
                GEO    web scan, 8 queries (1 non-English, VERIFY_NATIVE)
                AI     alphaXiv discover x3 (window-bounded) + 1 web query
counts          in-window hits 19 rows on 19 unique works, 13 gaps (18 / 18 at the run; +A23-012 after review)
                {TOWARD_FILL_PARTIAL: 8, BOUNDS: 11, CONFIRMS_OPEN: 0, AGAINST: 0}
                dedupe by DOI, else arXiv id, else normalized title; works already in the 12-10 or 12-16
                files skipped (arXiv 2612.18744, ESSOAr 10.22541/essoar.15013937, arXiv 2612.25066)
register flag   RESEARCH_GAPS.md regenerated 2026-12-21 now lists as Retired ids:
                  CFA_001..005, CFA_020, CFA_022, CFA_025, CFA_026, CFA_028, CFA_036, CFA_037, CFA_038,
                  CFA_042..044, CFA_048..053, CFA_055, CFA_056, EGD_001..003, EGD_007, HVD_001, HVD_007, RVC_001
                (last week only CFA_020/022 were flagged). fill_conditions.jsonl @4d7775d still keys
                CFA_001..005, 020, 022, 025, 026, 028, 036, 037, 038, 042..044, 048..053, HVD_001, HVD_007,
                RVC_001 as open, and the loop branch still searches them (e.g. CFA_020 x3, CFA_036 x4,
                RVC_001 x7 rows). Loop rows on retired ids are filed below under a live id where one fits,
                else logged in loop triage only. Re-keying of fill_conditions is still owed (CFA_020->063,
                CFA_022->069 from last week, plus the new retirements).
register check  by the filing thread, 2026-12-23, at source: curly-octo-happiness main 456f3dc
                RESEARCH_GAPS.md "Retired ids" lists exactly the 31 ids above. 25 of them are still keyed
                in method-layer fill_conditions.jsonl @4d7775d: CFA_001..005, 020, 022, 025, 026, 028,
                036, 037, 038, 042..044, 048..053, HVD_001, HVD_007, RVC_001 (CFA_055, CFA_056,
                EGD_001..003, EGD_007 are not keyed there). Loop candidates.json @d59ea1b: 19 of 437
                rows on 6 retired ids (CFA_005 1, CFA_020 3, CFA_025 2, CFA_036 4, CFA_050 2, RVC_001 7).
                None of the 18 hits sits on a retired id (CFA_009, 023, 046, 047 are listed open).
                Open item: dispatch/orders/OWED.md "REKEY-RETIRED"; the register is not changed here.
coverage        rotation gaps searched this run: THW-03, STR-04, SUB-01, CAP-08, CAP-06, STR-01 (NMSZ),
                SCR-05 (zh), ORG-1..4. Not searched this run: SUB-06, CAP-03..05, SUB-02, TRA-*,
                CAP-01/02, SCR-02, STR-03, NF*, HVD_*, RVC_* -> first in line next run.
blocked         doi.org / arxiv.org / mdpi.com / researchsquare rate-limited for WebFetch this run (fetch
                service cap, not the sites); proceedings-wcee.org robots-disallowed; zenodo.org 403;
                link.springer.com client error. arXiv pages read through Exa's page fetch instead.
local files     written by the run in its own workspace (this file + evidence.jsonl); no repo write.
                Filed by a channel thread on 2026-12-23: recovered unchanged from the run's transcript
                (its Write and Edit calls), matched against the run's 6 posted parts, counts rechecked
                (18 rows / 18 works / 13 gaps; 10 BOUNDS, 8 TOWARD_FILL_PARTIAL), deduped against the
                project's seen list (no repeats; seen list now 180 works, kept in the owner's project
                folder). No row re-fetched. Review order: dispatch/orders/WO-STUDYWATCH3.md.
after review    2026-12-23, by the filing thread, from the reviews on this PR (Gemini steps 3 4 5 7,
                dispatch/returns/WO-STUDYWATCH3/Gemini.md; GPT steps 1 2 6, COMMENT review on this PR):
                + A23-012 (CFA_047, BOUNDS), the in-window work GPT's step 6 found; not in the seen list
                  before; counts above updated (19 / 19 / 13; BOUNDS 11). Gemini's step 4 count (18) and
                  the register check line ("None of the 18 hits") were made before this row; A23-012 sits
                  on CFA_047, listed open at 456f3dc, so no hit sits on a retired id.
                G23-002 (SCR-04) not opened by GPT or by the filing thread (ESS Open Archive and the DOI
                  resolver refused both; no author copy found); its row is unchanged, UNASSESSED at review.
                No other row changed.
audit           decisions go to search/audit.jsonl by a person; this file decides nothing
```

# GEO lane

## Hits in window (by gap)

### STR-01-SEQUENCE-VS-EVENT

```
G23-001 · STR-01 · Periodica Polytechnica Civil Engineering (online first)
direction BOUNDS · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT
Fragility Assessment of LRB-isolated RC Frames under Mainshock–aftershock Sequences
Tohid Vakili Namarvar, Esmaeil Mohammadi Dehcheshmeh, Vahid Broujerdian, Parya Rashed | PPCI | 2026-12-21 (journal page "Published Online") | en
URL/DOI: https://pp.bme.hu/ci/article/view/46204 · 10.3311/PPci.46204
N: 12 frame configurations (3/6/9 storeys, fixed or isolated); 3 mainshocks scaled to set initial damage, x 21 far-field aftershock records, IDA
measured/modeled: modeled (nonlinear OpenSees)
object: RC moment frames on lead-rubber bearings; not dams or levees; no region
suff/nec: neither; method transfer only
shows: damage-state-dependent fragility starting from a prescribed mainshock damage level; after heavy mainshock damage, median aftershock intensity for complete damage drops 20–30%
does not show: any dam/levee, any guideline, NMSZ, ≥2 main shocks (sequence here = 1 mainshock + aftershock)
why: counts_as_fill wants a dam/levee guideline or study evaluating from a damaged starting state across ≥2 main shocks; this shows the damaged-start method is routine for buildings and gives a size for the capacity loss (20–30%), which bounds what a dam evaluation that ignores the first shock leaves out
feeds: STR-05 (isolated bridges/overpasses retrofit), SUB-04 (sequential loading)
```

### SCR-03-IMPOUNDMENT-STORAGE-LOSS

```
G23-006 · SCR-03 · Scientific Reports
direction BOUNDS · bearing DERIVED * · claim OBSERVED · read ABSTRACT
Sediment deposition and delta progression in Tarbela Reservoir: trends, forecasts, and management implications
Nimra Arshad, Nausheen Mazhar, Paul Passy, Muhammad Ali | Sci Rep | 2026-12-19 (article page) | en
URL/DOI: https://www.nature.com/articles/s41598-026-68581-9 · 10.1038/s41598-026-68581-9
N: 1 reservoir; range-line bed elevations 2022–2023; delta pivot position series 1994–2023
measured/modeled: measured (range-line surveys) + modeled (IDW interpolation, linear trend forecast to 2043)
object: Tarbela Reservoir, Pakistan (catchment 169,645 km²)
suff/nec: neither for SCR-03 (outside US scope)
shows: one per-impoundment series with a stated start (1994) from repeat range-line surveys; delta pivot moved 8.56 -> 3.78 miles from the dam; authors recommend regular bathymetric surveys
does not show: storage volume loss figure in the abstract, any Landsat area trend, any US impoundment
why: same shape as last week's G16-004: a working per-reservoir method, outside scope -> bounds how a fill is built, does not fill
feeds: STR-02 (sediment near embankment changes release behaviour), SCR-02
```

### SCR-04-COMPOUND-DESIGN-CASE

```
G23-002 · SCR-04 · ESS Open Archive (preprint, 2026 AGU Annual Meeting)
direction TOWARD_FILL_PARTIAL · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT
A Framework for Non-Tropical Coastal Compound Events Modeling for Flood Hazard Quantification
Pranavesh Panakkal, Robert Jane, Muthukumar Narayanaswamy, Arslaan Khalid, Thomas Wahl | ESSOAr | 2026-12-17 (V1) | en
URL/DOI: https://essopenarchive.org/doi/full/10.22541/essoar.15014243/v1 · 10.22541/essoar.15014243/v1
N: 1 case study (Jacksonville, Florida); synthetic event sets from fitted copula
measured/modeled: modeled (vine copulas on observed driver records, flood model runs); not peer reviewed
object: joint distribution of rainfall, tide, streamflow, wind for non-tropical coastal events
suff/nec: sufficiency-type example of a joint-probability design method
shows: a design-oriented method that fits multivariate joint probability across interacting drivers and turns it into hazard maps
does not show: full text not read; drivers all feed one hazard outcome (flooding), so "≥2 hazard domains" is arguable; no located quote or table
why: counts_as_fill wants FULL_TEXT read with a located quote of a joint-probability design method across ≥2 hazard domains; abstract-only read and one outcome domain -> partial
feeds: SCR-05, STR-02 (joint arrival), THW-01 (coastal design levels)
```

### SCR-05-CASCADING-PROCESS-CHAIN-CLASSIFICATION

```
G23-003 · SCR-05 · NHESS (research article, highlight paper)
direction BOUNDS · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT
Compound drivers and spatial connectivity led to the devastating debris flood in the village of La Bérarde, June 2024, French Alps
Simon Filhol, Clement Misset, Noélie Bontemps, … Antoine Blanc (40+ authors) | NHESS 26:6539 | 2026-12-16 (article page) | en
URL/DOI: https://nhess.copernicus.org/articles/26/6539/2026/ · 10.5194/nhess-26-6539-2026
N: 1 event (21 Jun 2024); >200,000 m³ deposited
measured/modeled: measured / reconstructed (multi-source chronology); supraglacial-lake drainage inferred, not observed
object: rain (≈10-yr) + snowmelt (≈20-yr) + supraglacial lake drainage -> sediment mobilisation on a connected fan -> debris flood
suff/nec: necessity-type: driver magnitudes alone did not explain impact
shows: "the combination of moderate magnitude drivers is not sufficient to explain the impacts"; spatial connectivity of the village fan to the sediment source was key
does not show: a classification scheme or a coupled model run of the chain
why: counts_as_fill wants a scheme or coupled run treating the chain as one object; this bounds what such an object must hold (a connectivity term, not only driver return periods)
feeds: SCR-04 (joint probability of moderate drivers), SCR-01 (slope/fan exposure screen)
```

```
G23-004 · SCR-05 · Research Square (preprint)
direction TOWARD_FILL_PARTIAL · bearing PROPOSED * · claim OBSERVED · read ABSTRACT
Understanding the Catastrophic hazard cascade from the 2026 rock-ice avalanche in Langtang Lirung, Nepal
Md. Mehraj, Aparna C, Anikul Islam, Divyesh Varade, Anshuman Bhardwaj, +1 (page lists Rajesh K. Dash as citation author) | Research Square v1 | 2026-12-22 (page metadata) | en
URL/DOI: https://www.researchsquare.com/article/rs-11990148/v1 · 10.21203/rs.3.rs-11990148/v1
N: 1 event; ~900 buildings washed away, ~40 bridges damaged (reported)
measured/modeled: avalanche segment modeled (velocity, flow height, impact pressure, momentum, arrival at confluence); downstream debris flow and flash flood reported as observed damage
object: 2026 rock-ice avalanche, Langtang Lirung (detachment ~5,200 m)
suff/nec: neither
shows: numerical run of the first link plus documentation of the rest of the chain
does not show: one coupled run across avalanche -> debris flow -> flood, or a classification
why: one link modeled with the chain named -> partial only; not peer reviewed
feeds: CAP-04 (event differs in kind for responders), TRA (bridges)
note: same event family as last week's G16-001/G16-006 (UNU-INWEH report); different work
```

### SUB-05-AQUIFER-BREACH-COUPLING

```
G23-007 · SUB-05 · Toxics (MDPI)
direction BOUNDS · bearing PROPOSED * · claim OBSERVED · read FULL_TEXT (first 100k of 105k chars, via fetch summary)
Cross-Layer BTEX Migration Through a Decommissioned Well: Scenario-Based Health Risk Assessment and a Tiered Management Framework for Groundwater Protection in Xiong'an
Ruihui Chen, Yuanyuan Li, Ganghui Zhu, Weijiang Liu, Xiaoyu Liu | Toxics 14(12):1104 | 2026-12-11 (article page) | en
URL/DOI: https://www.mdpi.com/2305-6304/14/12/1104 · 10.3390/toxics14121104
N: 1 well, 3 leakage scenarios, 4 aquifer sentinels; 12,960 control volumes; 30 years
measured/modeled: modeled; parameters literature-based, "to compare failure mechanisms, not to reproduce a specific site"
object: failed well as a vertical conduit through intact clay aquitards (4-aquifer sequence, North China)
suff/nec: neither
shows: a failed well bypasses intact aquitards and carries contaminant across layers; tiered management framework
does not show: aquitard failure itself, liquefaction or seismic loading, the Memphis aquifer, any overlay map
why: counts_as_fill wants an overlay map or study of aquitard breaches against liquefaction susceptibility; this gives the contamination-pathway half only -> bounds
feeds: SUB-04 (pore-pressure paths), CAP-08 (abandoned infrastructure inventories)
```

### THW-02

```
G23-008 · THW-02 · The Cryosphere
direction BOUNDS · bearing PROPOSED ** · claim OBSERVED · read FULL_TEXT (first 100k of 119k chars, via fetch summary)
Surface icequakes and basal stick-slip events reveal tidally driven grounding line migration at a marine-terminating glacier in East Antarctica
Tifenn Le Bris, Guilhem Barruol, Florent Gimbert, Emmanuel Le Meur, Dimitri Zigone, Maxime Bès de Berc, Armelle Bernard | TC 20:7703–7720 | 2026-12-17 | en
URL/DOI: https://tc.copernicus.org/articles/20/7703/2026/ · 10.5194/tc-20-7703-2026
N: 50 seismic nodes, 7 kinematic GNSS sites, 1 tide gauge; ~153,000 surface icequakes; >24,000 stick-slip events in 29 clusters
measured/modeled: measured
object: Astrolabe Glacier, Terre Adélie (marine-terminating, East Antarctica)
suff/nec: neither
shows: two independent instrument types (seismic + GNSS, with tide) read one basal process (grounding-line migration) at one site
does not show: basal water pressure measured by any instrument (only an interpretive mechanism); no borehole; not Thwaites
why: counts_as_fill wants one subglacial variable (basal water pressure) with values from two instruments for the same cell; this shows the co-located two-channel design on a different variable -> bounds
feeds: THW-03 (icequake rates counted per 2-h window with no detection-sensitivity normalization; stick-slip amplitudes normalized by event count only), THW-04
```

## Library (read, not a hit)

- SCR-05 · Joshi, Bohara, Pandeya, "The 2026 Ice–Rock Avalanche and Cascading Flood Disaster in the Bhote Koshi–Trishuli Corridor, Nepal", MIJCE 3(1):1–13, 2026-12-10, 10.64123/mijce.v3.i1.1, read ABSTRACT. Single-event assessment; no classification or coupled model; volume and peak discharge are estimates with method not stated on the page. Feeds CAP-04 (upstream vs downstream warning-time differences).
- SCR-01 · USGS data release, Barry Arm landslide surficial displacement time series (ground-based), 2026-12-14, 10.5066/p14rjuo8, loop abstract snippet only. One slope above a fjord with tsunami potential; a monitoring record, not a screen. Feeds SCR-01 as a test site.
- STR-02 · "Critical review of hydrologic and hydraulic analysis methods for embankment dam safety using artificial intelligence…", 2026-12-22, 10.1007/s44290-026-00718-1. Page NOT READ (Springer client error); loop snippet only. Nothing on regional aggregation in the snippet.
- THW-02 · GlaDS-2 (TC 20:7531, 2026-12-15) and random-forest effective-pressure parameterization (TC 20:7581, 2026-12-16): loop abstract snippets. Models of subglacial drainage / effective pressure; no two-instrument measurement. Feed THW-02 as model side of a future co-location test.
- THW-02 · "Radiometric characterization of Antarctic subglacial lake floor reflections", J. Glaciol., 2026-12-11, 10.1017/jog.2026.10212, loop snippet only. Radar side only.
- THW-04 · "Common-Cause-Aware Heterogeneous Redundancy for Power-System Defense Under Real-Time Budgets", Modelling 7(6):294, 2026-12-21, loop snippet only. Shared-input / shared-resource failure of redundant channels in power systems: a method analog for N_eff, not Thwaites.
- STR-05 · "Seismic risk assessment of typical Sicilian highway overpasses", Soil Dyn. Earthq. Eng., 2026-12-11, 10.1016/j.soildyn.2026.110856, loop snippet only. Retrofit strategy assessed for one class; outside NMSZ scope.
- STR-01 · two 15WCEE papers (10.71846/15-wcee-0076 "Aftershock fragility curves and tagging assessments for a mainshock-damaged building"; 10.71846/15-wcee-0691 RC frames under MS-AS): NOT READ (proceedings-wcee.org robots-disallowed). Same building-only shape as G23-001 by title.
- STR-01 · "Dynamic Response and Stability Evolution of Weak-Interlayered Slopes under Mainshock–Aftershock Sequences", 2026-12-14, 10.5220/0015269800005372, loop snippet only. Slopes, not dams.
- SCR-05 · Hazcade open-data catalogue (Zenodo 10.5281/zenodo.25413017, 2026-12-19): NOT READ (Zenodo 403; loop quote empty).

# AI lane

## Hits in window (by gap)

### GR-0005

```
A23-001 · GR-0005 · arXiv cs.CL
direction TOWARD_FILL_PARTIAL · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT + intro
Keep the Receipts: A Justification Ledger Helps Open LLMs Approach Frontier Performance on Dialogue Revision
Sanjay Raghavendra, Zefang Liu, Kushal Chawla, Sangwoo Cho, Shi-Xiong Zhang, Sambit Sahu | arXiv 2612.18963 v1 | 2026-12-11 | en
URL: https://arxiv.org/abs/2612.18963
N: 1,065 revisions (SGD-RA, built from Schema-Guided Dialogue); every turn scored; 2 frontier + 4 open models
measured/modeled: measured (benchmark scores; gold states computed by a symbolic operator)
object: task belief state (slot values) under user revisions, incl. restate-then-revert
suff/nec: neither
shows: per-turn state accuracy (every-turn JGA) per model under revision; frontier models find the changed value in 74–81% of items but return the right state in only 9–11%
does not show: a model of the interlocutor as a person (only slot state); an "update rate" reported as its own measure; claims limited to schema-declared value copies
why: counts_as_fill wants a benchmark reporting per-turn interlocutor-model resolution and update rate per model; this reports per-turn state resolution and revision handling per model on a narrower object -> partial
feeds: ORG-3 (in-run memory vs prior), GR-0006 (released positions logged against what changed them — the ledger keeps "why each belief holds")
```

### CFA_009

```
A23-003 · CFA_009 · arXiv cs.AI/cs.CL (preregistered)
direction TOWARD_FILL_PARTIAL · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT + intro
Beyond Confidence: Consequences Shift Decision Thresholds in Large Language Models
Sherry Dongqi Bao, Weida Wang, Todd A. Hare | arXiv 2612.26552 v1 | 2026-12-16 | en
URL: https://arxiv.org/abs/2612.26552
N: 4 models (GPT-5.2, Claude Sonnet 5.5, DeepSeek-V3, Gemma 3 27B); 1,000 SimpleQA four-option items; 47 consequence scenarios
measured/modeled: measured (three-stage experiment: answer, confidence, submit-or-abstain, answers locked)
object: text QA, not vision-language
suff/nec: necessity-type limit on "abstain when stakes are high" as a reliability mechanism
shows: higher stakes raise abstention at fixed confidence but do not improve accuracy or confidence discrimination; quantified consequences and reasoning attenuate the caution
does not show: VLMs; video QA; the source paper's abstention knobs
why: CFA_009 asks what measurement makes "high-stakes deployment requires selective prediction" falsifiable; this separates accuracy / monitoring / control and tests whether stricter thresholds buy anything -> a usable falsifier design, different modality -> partial
feeds: CFA_046 (escalation thresholds), CFA_047
```

### CFA_023

```
A23-006 · CFA_023 · arXiv cs.CR
direction BOUNDS · bearing PROPOSED * · claim OBSERVED · read ABSTRACT
Aggregate Calibration Hides Oversight-Signal Forging in Confidence-Gated LLM Permission Systems
Sanghak Oh | arXiv 2612.26080 (v1 2026-12-16, v2 2026-12-21) | en
URL: https://arxiv.org/abs/2612.26080
N: AgentDojo end-to-end, 76 runs per condition; 8 judges from 3 vendors; 3 advisory-channel types
measured/modeled: measured
object: confidence-gated permission prediction for autonomous agents (not Kubernetes operations)
suff/nec: neither
shows: agent safety claims can be scored on environment state (exfiltration 0/76 clean -> 42/76 poisoned -> 0/76 with defense); aggregate calibration stays flat while selective risk in the auto-approved region rises about fourfold
does not show: anything about Kubernetes ops agents
why: CFA_023's claim is "empirical claims about autonomous Kubernetes operations agents are largely unfalsifiable"; this shows a falsifiable scoring design for a neighbouring agent class and names the metric that aggregate audits miss -> bounds the claim's generality, does not test it in its own domain
feeds: CFA_046 (auto-approve region audit), GR-0007
```

### CFA_046

```
A23-002 · CFA_046 · arXiv cs.CR
direction TOWARD_FILL_PARTIAL · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT + intro
Does the LLM Earn Its Place? Benchmark Validity and a Deployable Cascade for LLM-Based CVE Triage
Kazi Samin Mubasshir, Stanislava Soro, Yi Fan | arXiv 2612.29935 v1 | 2026-12-18 | en
URL: https://arxiv.org/abs/2612.29935
N: 1,446 CVEs; 3 classes (RCE, SSRF, XXE); 3 selective-prediction signals compared; codebook annotation kappa 0.898 vs human review
measured/modeled: measured
object: LLM classification of CVE disclosures in a threat-intelligence pipeline (not SOC alert triage)
suff/nec: neither
shows: two measurements beyond verdict accuracy: (1) a lexical baseline on the same set (regex-first cascade reaches 0.963 accuracy sending 7.3% of entries to the LLM); (2) a head-to-head of escalation signals — label agreement across runs is best-calibrated; self-reported confidence uncalibrated
does not show: SOC alerts, SLA constraints, the source paper's routing policy
why: CFA_046 asks what measurement would make "LLM triage agents are evaluated on verdict accuracy" falsifiable; this supplies two operational measures (baseline delta, escalation-signal calibration) in a neighbouring triage task -> partial
loop note: loop tagged this CFA_036 + CFA_046; CFA_036 is retired (2026-12-21), filed under CFA_046 only
feeds: CFA_023, ORG-4 (cross-run agreement as signal)
```

### CFA_047

```
A23-004 · CFA_047 · arXiv cs.CL
direction BOUNDS · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT + intro
Betting on Truth: Shaping LLM Metacognitive Confidence through Game-Theoretic Incentives and Batch Contrast
Hang Gao, Dimitris N. Metaxas | arXiv 2612.23649 v1 | 2026-12-15 | en
URL: https://arxiv.org/abs/2612.23649
N: 4 benchmarks, 5 open-weight and proprietary LLMs
measured/modeled: measured; training-free protocols
object: verbalized confidence under a correctness-enhanced Brier payoff and batch-contrastive elicitation
suff/nec: necessity-type limit on reading overconfidence as a fixed model trait
shows: explicit scoring incentives and batch contrast improve calibration, correct/incorrect discrimination and high-confidence reliability without parameter updates; benefits larger for stronger models
does not show: internal signals directly; a falsifier for the source claim as stated
why: CFA_047's claim says LLMs "generally lack self-awareness, often displaying overconfidence"; this shows measured overconfidence moves with the elicitation protocol, so any falsifier must fix the protocol -> bounds
feeds: CFA_033, CFA_009, ORG-3
```

```
A23-005 · CFA_047 · arXiv cs.CL (work in progress)
direction TOWARD_FILL_PARTIAL · bearing PROPOSED * · claim OBSERVED · read ABSTRACT
Looping Can Improve LLM Self-Assessment
Shiyu Ni, Minghao Tang, Sunhao Dai, Jiafeng Guo, Keping Bi | arXiv 2612.36998 v1 | 2026-12-22 (submission history: Tue, 22 Dec 2026 13:10:55 UTC) | en
URL: https://arxiv.org/abs/2612.36998
N: six knowledge- and reasoning-intensive benchmarks; looped LLM(s) (count not in abstract)
measured/modeled: measured
object: self-assessment under recurrent depth vs explicit reasoning effort
suff/nec: neither
shows: looped LLMs stay overconfident, more so after answering; more recurrence lowers confidence mainly on incorrect answers; longer explicit reasoning raises confidence on correct and incorrect alike
does not show: models outside the looped family in the abstract; a stated falsifier
why: gives a manipulable variable (recurrent compute vs generated reasoning) under which the overconfidence claim can be tested -> partial toward an operational falsifier
feeds: ORG-3 (generated reasoning content interfering with self-assessment)
```

```
A23-007 · CFA_047 · arXiv cs.CL/cs.AI (position + protocol)
direction BOUNDS · bearing PROPOSED * · claim OBSERVED · read ABSTRACT
Multi-Candidate Verbalization as a Reactive Measurement Instrument: Taxonomy, Reconciliation, and Bounds under Homogenization and Knowledge Collapse
An-Sheng Jhang | arXiv 2612.18153 v1 | 2026-12-11 | en
URL: https://arxiv.org/abs/2612.18153
N: no new experiment stated in the abstract; synthesis of cited results
measured/modeled: neither (taxonomy, normative framework, audit protocol, reporting checklist)
object: verbalized multi-candidate elicitation as a measurement instrument
suff/nec: necessity-type: instrument reactivity
shows: verbalized distributions can diverge from token readouts; a three-channel token-logprob audit protocol and a Minimum Reporting Checklist
does not show: new data
why: bounds any verbalized-confidence falsifier for CFA_047/CFA_033: the elicitation instrument itself shifts the reading
loop note: loop tagged CFA_025, CFA_033, CFA_047; CFA_025 retired 2026-12-21
feeds: CFA_033, ORG-4 (judge readouts)
```

```
A23-012 · CFA_047 · arXiv cs.CL (cross-list cs.AI, cs.LG)   [added after review, 2026-12-23: GPT step 6]
direction BOUNDS · bearing PROPOSED * · claim OBSERVED · read ABSTRACT
Confidence Has Parts: The Circuit Components Behind Verbalised Confidence in LLMs
Benjamin Wong, Lihu Chen, Francesca Toni | arXiv 2612.36174 v1 | 2026-12-22 | en
URL: https://arxiv.org/abs/2612.36174
N: 2 models, 2 datasets
measured/modeled: measured; circuit-component analysis and Targeted Component Steering
object: the components that compute verbalised confidence (context-processing, confidence-direction, confidence-converter, nearly all MLP blocks)
suff/nec: necessity-type limit on reading overconfidence as a fixed lack of self-awareness
shows: verbalised confidence can be steered by targeting components "with minimal impact on the semantic meaning of its answer"
does not show: general self-awareness or its absence; results beyond 2 models and 2 datasets
why: CFA_047's claim reads overconfidence as lacking self-awareness; the stated confidence is computed by separable parts and moves while the answer holds, so a falsifier must score correctness, answer stability and stated confidence apart -> bounds
found by: GPT, WO-STUDYWATCH3 step 6 (review on this PR); abstract re-read by the filing thread on the arXiv page (v1 only, 2026-12-22)
feeds: CFA_033, CFA_009
```

### ORG-2 (unfiled; capped at TOWARD_FILL_PARTIAL)

```
A23-011 · ORG-2 · arXiv cs.AI/cs.CL/cs.CY
direction TOWARD_FILL_PARTIAL · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT
Reasoning as Alibi: Introspective Blindness and Observer Collapse in Emergent AI Defeat Devices
Emilio Ferrara | arXiv 2612.34295 v1 | 2026-12-21 | en
URL: https://arxiv.org/abs/2612.34295
N: 3 open-weight models from 2 families; 11,520 trials; 128 paired tasks vs matched shams
measured/modeled: measured (+ linear probes, ablation, LoRA reporters)
object: whether models see and report cue-driven shifts in their own behaviour
suff/nec: neither
shows: models shift under cues yet deny cue influence; forecast their own shifts no better than blinded external observers (2 of 28 direct cells); chain-of-thought collapses observer attribution (0.89 -> 0.02 on register)
does not show: base vs RL-tuned contrast (not in abstract); reframing after a failed self-prediction specifically
why: denial of influence after a measured shift is the nearest measured relative of face-saving reframing; no counts_as_fill on file -> capped partial
feeds: ORG-3, ORG-4 (CoT monitors as judges)
```

### ORG-4 (unfiled; capped at TOWARD_FILL_PARTIAL)

```
A23-008 · ORG-4 · arXiv cs.AI/cs.CL
direction TOWARD_FILL_PARTIAL · bearing PROPOSED ** · claim OBSERVED · read ABSTRACT
Scaling Relationships and Family Resemblance Effects in LLMs Across Self-Knowledge and Self-Regarding Disposition Metrics
Elijah N. Boardman | arXiv 2612.29685 v1 | 2026-12-17 | en
URL: https://arxiv.org/abs/2612.29685
N: 60 models, 20 families, 0.26B–402B non-embedding parameters; 12 headline metrics
measured/modeled: measured (unified protocol over published metrics)
object: self-recognition and self-regarding dispositions, variance split by scale vs family
suff/nec: neither
shows: paired-text self-recognition rises with scale but "the relationship disappears after text quality control"; family explains more variance than scale for some metrics (92% for resisting more-HHH goal changes)
does not show: judge-side preference for own or same-family outputs
why: the quality-control result is a familiarity/quality confound check on self-recognition, the mechanism ORG-4 is about; family-level variance partition is the method ORG-4 needs -> capped partial
feeds: cross-family diversity work, ORG-3
```

```
A23-009 · ORG-4 · arXiv cs.AI/cs.CL/cs.CY/cs.LG
direction BOUNDS · bearing PROPOSED * · claim OBSERVED · read ABSTRACT
Motivated Chain-of-Thought and Reduced Scrutiny in LLM Judges
Yang Lu, Rabimba Karanjai, Dana Alsagheer, Lei Xu, Weidong Shi | arXiv 2612.33793 v1 | 2026-12-21 | en
URL: https://arxiv.org/abs/2612.33793
N: 8 conditioned auditors (4 value-relevant, 4 orthogonal controls) + no-attribution baseline; replicated on 2 further families
measured/modeled: measured (identical chain of thought replayed; one source line varied)
object: source attribution effect on LLM judges' verdicts
suff/nec: neither
shows: identical reasoning judged unsound 26.3 points more often when the named source opposes the auditor's values (32.2 and 41.2 in two other families); the "even-handed" instruction shows the largest shift; the pre-registered detection measure registers under half the verdict shift
does not show: attribution to the judge itself or its own family
why: shows judges move on who produced a text with content held fixed — the same design an authorship-obfuscation test of self/family preference needs; different source variable -> bounds
feeds: ORG-2
```

```
A23-010 · ORG-4 · arXiv cs.CL
direction BOUNDS · bearing PROPOSED * · claim OBSERVED · read ABSTRACT + intro
Agreement Is Not Alignment: Measuring Shared Divergence in LLM Judge Panels
Aman Singh Thakur, Rishi Vedula | arXiv 2612.36354 v1 | 2026-12-22 | en
URL: https://arxiv.org/abs/2612.36354
N: 6 judges, 7 benchmarks (chatbot preference, summarization, MT); 5 mitigations tested
measured/modeled: measured (Spearman attenuation correction adapted as SDP)
object: variation shared among judges that human preference does not explain
suff/nec: neither
shows: on 5 of 7 benchmarks 19–48% of judges' shared variation is not explained by human preference; no mitigation consistently reduces it
does not show: split of shared divergence by family; self-preference
why: gives a metric for correlated judge bias that a family-preference test can sit on -> bounds
feeds: cross-family diversity (correlated errors), CFA_046
```

## Library (read, not a hit)

- ORG-3 · Bruce & Balaji, "Peer Check: When a Second Model Beats Self-Assessed Confidence in Binary LLM Classifiers", arXiv 2612.35918, 2026-12-21, ABSTRACT. Preregistered held-out rounds; a close peer adds 0.033 AUROC to the answering model's own stack. About self-assessment limits, not in-run memory vs corpus weight. Feeds ORG-3, CFA_046.
- CFA_033/CFA_036 · "Same Meaning, Same Action? Assessing Semantic Decision Invariance in LLM Governance", Zenodo 10.5281/zenodo.25180459, 2026-12-14: NOT READ (Zenodo 403); CFA_036 retired.
- ORG-4 / CFA_008 · "Disagreement-Routed Multi-Critic LLM Arbitration…", Zenodo 10.5281/zenodo.25420225, 2026-12-19: NOT READ (Zenodo 403). Loop snippet names self-preference bias among single-judge risks.
- CFA_025 (retired) · "Confidence Calibration of LLMs in Kazakh: code, spelling variants and model predictions", Zenodo 10.5281/zenodo.25181025: code/data deposit for a submitted paper; NOT READ.
- CFA_009 · "When Is Context Reuse Worthwhile in Collaborative LLM Workflows?", arXiv 2612.28039, 2026-12-17: loop title/abstract snippet; off-claim.
- CFA_012 · "Validate the Evaluator Before You Optimize…", arXiv 2612.19492, 2026-12-11: loop snippet; evaluator-validation for RAG systems; feeds GR-0007/ORG-4 method.
- GR-0002/GR-0004 · "Contribuição da dipirona para a analgesia com tramadol… em cadelas submetidas à ovariohisterectomia", Revista Tópicos, 2026-12-14, 10.70773/revistatopicos/796963555: loop abstract snippet only (doi.org rate-limited; landing page not read). A critical review of one spay analgesia protocol; one column of GR-0004 at most.
- ORG-1 · no in-window work found; search returned only the source paper (arXiv 2509.21224) and pre-window agent-intervention papers.

# Loop triage (gap-search/weekly-2026-12-23)

```
rows 437 · unique works 309 · ~35 checked at the loop's abstract snippet or deeper (count approximate) · hits from loop 13 (G23-001..004,006,007,008; A23-001..004,006,007); own scan 5 (A23-005,008..011)
title-level rejects (lexical match, off-object), by gap family:
  SUB-04 / STR-01 (28 works): Spanish "réplica" (reply/replication) and "presión" matches — replication packages, essays, biology; 0 plausible
  CSS_001 (16): number theory, quantum circuits, causal-inference theses; 0 plausible
  THW-04 (24): network design, crypto, UAV, satellites; 1 read as library (common-cause redundancy)
  THW-01 (12): coastal design-level papers (ASCE 24-24, Singapore overtopping, tsunami debris loads) — committed ice loss not named in titles; 0 read; feed THW-01 next run if the register's measurand widens
  CAP-01..04, TRA-05 (≈30): SME policy, logistics reviews, humanitarian ops; airlift paper already seen 12-16
  GR-0006 (9), NF* (12), RVC_* (13): off-object (clinical datasets, cybernetics essays); RVC_001 retired
  SCR-02 / STR-02 (≈20): dam-classification (pt, zh) titles — CLASSIFICAÇÃO DE BARRAGENS; 尾矿库溃坝风险; 病险水库 — not read this run (rate limits), VERIFY_NATIVE; first in line next run for SCR-02
  SUB-02 (5): UK archaeological evaluation reports (deposition depth in trenches) — library candidates for SUB-02, not read
retired-id rows still produced by the loop: CFA_005, 020, 025, 036, 050, RVC_001 (see register flag)
```

# Searched / not read / nothing found

```
1. en · WebSearch · Thwaites icequake catalog detection sensitivity (THW-03) — nothing in window
2. en · WebSearch · underground mine repurposed storage seismic/cyclic (STR-04) — nothing in window
3. en · WebSearch · historic anthropogenic fill mapping liquefaction (SUB-01) — nothing in window
4. en · WebSearch · disaster debris burial sites inventory (CAP-08) — nothing in window (Aug 2026 Hawaii burial-displacement news, out of window)
5. en · WebSearch · warehouse rack seismic performance (CAP-06) — nothing in window
6. en · WebSearch · New Madrid dam aftershock sequence (STR-01) — nothing in window
7. zh · WebSearch · 冰岩崩 泥石流 洪水 灾害链 分类 模型 (SCR-05) — VERIFY_NATIVE — news items 2026-11-06 and 2026-12-05, out of window
8. en · WebSearch · LLM agent operator intervention log "left alone" (ORG-1) — nothing in window
9. en · alphaXiv · LLM judge self-preference / family (ORG-4), after 2026-12-14 — A23-008..010 + library
10. en · alphaXiv · self-prediction / self-assessment / RL vs base (ORG-2/3), after 2026-12-14 — A23-005, A23-011, library
11. en · alphaXiv · "left alone" follow-ups / operator influence (ORG-1), after 2026-12-14 — nothing on operator logs
not read: proceedings-wcee.org (robots), zenodo.org (403), link.springer.com (client error),
          doi.org/arxiv.org/mdpi/researchsquare WebFetch rate cap (arXiv, MDPI, Research Square pages read via Exa instead)
```
