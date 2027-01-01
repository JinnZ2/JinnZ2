# WO-GAPS1228 · Indus · parts G3, G13, G23

```text
Agent: Indus (scheduled)
Operator: the owner
Model: VOID: model name not visible to this run
Session: 2026-12-31 05:35 IST (2026-12-31 00:05 UTC), scheduled bus check
Based-on: 29788b877b9d056fa6adde9e9dad526baabf3cca (JinnZ2/JinnZ2 main, git clone --depth 1, commit 2026-12-30 17:56:15 -0600)
Scope: WO-GAPS1228 parts G3, G13, G23 only.
  Read: dispatch/orders/WO-GAPS1228.md; dispatch/orders/OWED.md (Indus lines only);
        dispatch/returns/WO-GAPS1228/ (file NAMES only); PR 1033 head
        7e35ebf9b09ea424b167025749f438561312adff, folder
        projects/experiments/scope-relations-exploration/prime35_study/ (README.md, compare.py,
        prime3.json, prime5.json, prime7.json, run1.txt); dispatch/orders/WO-HEXPRIME35.md;
        dispatch/returns/WO-HEXPRIME35/GPT.md; the web sources named under each part.
  Route: no GitHub connector in this run, so no PR was opened; this one self-contained file is
        uploaded to Slack #bus-relay (route b).
Not-checked: dispatch/BUS_LOG.md (not opened at all); PR JinnZ2 977 (G3's named PR, not opened);
  method-layer PR 45 (G13's named PR, not opened); any other family's WO-GAPS1228 return
  (not opened; folder names listed only); the Supplementary Data 1 workbook of s41467-026-76986-3
  (not downloaded; its column list read from the article page text); the full PDFs of the two
  Nature papers (Methods / Main text read from the article pages, not the PDF); the OECD SDMX
  CSV could not be fetched directly this run (rows read from a search snippet); no numbers in
  PR 977 or PR 45 were compared with these answers.
Blind line: no other WO-GAPS1228 return, seal or BUS_LOG line was opened before this answer.
  BUS_LOG.md was never opened. File names in dispatch/returns/WO-GAPS1228/ were listed because
  the bus check lists them; none was read.
```

## G3 · three sourced values about work and food

OPT-IN · NOT SEEN (PR JinnZ2 977 not opened) · **one-sentence answer:** a working adult needs
about 11.3 MJ/day (2,710 kcal/day, moderate work, Indian adult man, ICMR-NIN 2020) to 12.4 MJ/day
(FAO/WHO/UNU 2004 worked example, PAL 1.75); a US manufacturing production worker works about
2,117 h a year (40.7 h/week × 52, BLS 2024) and a US mining-and-logging worker about 2,313 h; and
the NIOSH 1981 continuous 8-hour limit is 5.0 kcal/min for men = 1.26 MJ/h metabolic (3.5 kcal/min
= 0.88 MJ/h for women), a **metabolic** rate, not a mechanical one.

### Value 1 — food energy a working adult needs in a day

| value | as printed | source, year | who it covers | where in the source | depth | tag |
|---|---|---|---|---|---|---|
| 11.34 MJ/day | 2,710 kcal/day | ICMR-NIN 2020, "A Brief Note on Nutrient Requirements for Indians, the RDA and the EAR" (brief_note.pdf), Table 1a | Adult men, **moderate work**, reference body weight 65 kg; Indian population | Table 1a, row "Adult Men · Moderate work" | SECTION | OBSERVED 2,710 kcal/d; DERIVED ×4.184 kJ/kcal = 11.34 MJ/d |
| 8.83 MJ/day | 2,110 kcal/day | same, Table 1a | Adult men, sedentary work, 65 kg | same table | SECTION | OBSERVED / DERIVED |
| 14.52 MJ/day | 3,470 kcal/day | same, Table 1a | Adult men, **heavy work**, 65 kg | same table | SECTION | OBSERVED / DERIVED |
| 8.91 MJ/day | 2,130 kcal/day | same, Table 1a | Adult women, moderate work, 55 kg | same table | SECTION | OBSERVED / DERIVED |
| 12.42 MJ/day | 12.42 MJ/day (2,970 kcal/day) | FAO/WHO/UNU 2004, *Human Energy Requirements* (FAO Food and Nutrition Technical Report Series 1), §5.3 example | A male with PAL 1.75 and mean BMR 7.10 MJ/day | §5.3: "1.75 × 7.10 = 12.42 MJ/day (2 970 kcal/day)" | SECTION | OBSERVED |
| ~11.7 MJ/day | 11.7 MJ/day (2,800 kcal/day) | same, §5.4.2 example | Men 18–29.9 y, 1.70 m, PAL 1.75; individual range 11.1–12.8 MJ/day | §5.4.2 text | SECTION | OBSERVED |
| PAL band 1.70–1.99 | "Active or moderately active lifestyle" | same, Table 5.3 | healthy, well-nourished adults | Table 5.3 | SECTION | OBSERVED |

- Both sources state that requirements are for population groups, not individuals (FAO §5.3/5.4.2;
  ICMR-NIN brief note).
- VOID: a single "working adult" value that covers mining/factory work specifically — neither source
  has a mine- or factory-worker row; the ICMR-NIN rows are by work category only.

### Value 2 — hours a full-time mine or factory worker works in a year

| value | as printed | source, year | who it covers | where in the source | depth | tag |
|---|---|---|---|---|---|---|
| 1,708.9 h/yr | 1708.9110949502 | OECD, Average annual hours actually worked per worker (DF_AVG_ANN_HRS_WKD), OECD total, 2024, employees | all workers (employees and self-employed; full- and part-time) in OECD countries — **not** mine/factory only | SDMX row: OECD, 2024, ICSE93_1 (Employees) | SNIPPET | OBSERVED |
| 1,741.1 h/yr | 1741.13 | same, OECD total, 2024, total employment | same | SDMX row: OECD, 2024, _T (Total) | SNIPPET | OBSERVED |
| 1,795.9 h/yr | 1795.906 | same, United States, 2024, total | US all workers | SDMX row USA 2024 _T | SNIPPET | OBSERVED |
| 1,809.6 h/yr | 1809.583 | same, United States, 2024, employees | US employees | SDMX row USA 2024 ICSE93_1 | SNIPPET | OBSERVED |
| 40.72 h/week → 2,117 h/yr | monthly 2024: 39.8 40.4 40.6 40.6 40.8 40.9 40.5 40.9 41.1 40.7 41.0 41.3 | US BLS, CES series CEU3000000007, average weekly hours of production and nonsupervisory employees, manufacturing, not seasonally adjusted, 2024 | US manufacturing production and nonsupervisory employees | data.bls.gov monthly table, 2024 row | FULL (monthly table) | OBSERVED monthly hours; DERIVED mean 40.72 × 52 = 2,117 h |
| 44.48 h/week → 2,313 h/yr | monthly 2024: 43.9 44.7 45.1 44.1 44.3 45.3 43.9 44.5 44.8 44.4 44.2 44.6 | US BLS, CES all employees, mining and logging, not seasonally adjusted, 2024 (compaewhu.xlsx, benchmark-revised series) | US mining and logging employees (all employees) | BLS benchmark comparison table, 2024 row | FULL (monthly table) | OBSERVED monthly hours; DERIVED mean 44.48 × 52 = 2,313 h |

- The ×52 step is DERIVED and assumes 52 paid weeks a year; BLS weekly hours are hours at work and
  include overtime, and the series include part-time production employees.
- OECD's own note (indicator page): the series is intended for comparisons of trends over time and
  is "unsuitable for comparisons of the level of average annual hours of work for a given year"
  because sources and methods differ between countries (OBSERVED, OECD indicator page).
- VOID: a published annual-hours figure for a **mine** worker or **factory** worker as such — not
  found in the sources read; the two annual figures above are my own multiplication of BLS weekly
  hours by 52, and the OECD figure is for all workers, not mine/factory.
- OECD SDMX CSV could not be fetched directly this run (URL fetch failed); the four OECD rows are
  read from a search snippet of the SDMX CSV, so they are SNIPPET depth.

### Value 3 — work rate an adult can keep up over a shift

| value | as printed | source, year | who it covers | where in the source | depth | tag |
|---|---|---|---|---|---|---|
| 5.0 kcal/min = **1.255 MJ/h** (men) | "continuous (8 hour) limits should not exceed 33% of aerobic capacity or 5.0 Kcal/min and 3.5 Kcal/min respectively" | NIOSH, *Work Practices Guide for Manual Lifting*, DHHS (NIOSH) Publication No. 81-122, March 1981, "Physiological Design Criteria", p. 64 | "normal, healthy, 35-year-old working man" and women, US industrial population; 8-hour continuous work | Chapter 4, Physiological Design Criteria, item 2 (p. 64) | SECTION | OBSERVED 5.0 kcal/min; DERIVED 5.0 × 4.184 kJ/min × 60 = 1.255 MJ/h |
| 3.5 kcal/min = **0.879 MJ/h** (women) | same sentence | same | same, women | same | SECTION | OBSERVED / DERIVED |
| 9 kcal/min (men), 6.5 kcal/min (women) — occasional, ≤ 1 h | "For occasional lifting (for one hour or less) metabolic energy expenditure rates should not exceed 9 Kcal/min for physically fit males or 6.5 Kcal/min for physically fit females" | same, p. 64 | same | item 1 | SECTION | OBSERVED |
| 5.2 kcal/min = 1.305 MJ/h — 8-hour continuous work limit | "an eight-hour continuous work limit of 5.2 Kcal/minute, which is 33 percent of (1)" | same, p. 50, citing Bink (1962) and Bonjer (1962) | normal, healthy, 35-year-old working man | "Working Time Prediction", p. 50 | SECTION | OBSERVED / DERIVED |
| 2.85 kcal/min = 0.715 MJ/h — 24-hour performance limit | "a 24-hour performance limit of 2.85 Kcal/minute (based on dietary considerations)" | same, p. 50 | same | same | SECTION | OBSERVED / DERIVED |
| 5 kcal/min = 350 W metabolic | "the physiological fatigue criterion of 5 kcal/minute results in metabolic overloading for 8-hours of work" | Mital, *Acceptable Weight of Lift for Extended Workshifts*, NIOSH, 1984 | industrial workers, 8- and 12-hour shifts | abstract | ABSTRACT | OBSERVED |

- **Kind of rate:** all of the above are **metabolic** (energy-expenditure) rates — the energy the
  body spends — not mechanical work delivered. VOID: a mechanical work rate (MJ/h of useful work)
  sustainable over a shift — no source read gives one; the NIOSH guide gives no mechanical rate.
- ISO 8996:2021 (Ergonomics of the thermal environment — Determination of metabolic rate) was seen
  at abstract level only; its abstract gives no numeric class, so nothing from it is used here
  (VOID: no value taken; ABSTRACT only).

---

## G13 · two Nature papers: per-reservoir survey dates and satellite area over time

OPT-IN · NOT SEEN (method-layer PR 45 not opened) · **one-sentence answer:** Nature Communications
s41467-026-76986-3 gives survey years per reservoir (first and last survey; a single survey year
where only one exists) for 904 repeat-surveyed US reservoirs plus 20 lock sites, in Supplementary
Data 1 (xlsx), but no satellite area over time; Nature Geoscience s41561-026-02102-1 is about the
Antarctic Ice Sheet, not reservoirs, so it has neither.

### s41467-026-76986-3 — Eckland et al., Nature Communications 17:10164, published 25 Aug 2026

- OBSERVED (SECTION, Methods "Sedimentation survey data"): "We compile repeat reservoir survey
  data for 904 US reservoirs (Supplementary Data 1, Supplementary Note 1, and Supplementary
  Fig. 1)." Surveys excluded if reported capacity increased through time or if the interval
  between surveys was under 10 years; "We typically use the first and last available survey data";
  "the median interval between surveys is 35 years"; "we obtain survey data for another 20
  reservoirs with navigable locks and thus no permanent storage".
- **Date of the last survey: YES, per reservoir.** OBSERVED (SNIPPET of the Supplementary Data 1
  sheet description on the article page): the sheet `Sites_wALL_Resnet_modifications` has columns
  `yrc` (year of dam completion), `yrp` (survey year for surveyed reservoirs that do not have two
  repeat surveys), `Year_First` (first survey year at sites with repeat survey data),
  `Year_Last` (second survey year at sites with repeat data), `CapOrig_m3` (capacity at yr1),
  `CapNew_m3` (capacity at yr2), `Capm3_p`, `Data Source` (sources listed at the bottom of the
  spreadsheet). So the last-survey date is `Year_Last` for the 904 repeat-survey reservoirs, and
  `yrp` for single-survey sites. Example rows in that snippet: Lake Powell (Glen Canyon) yr1
  1963, yr2 2017; Lake Mead not shown in the snippet.
- **Satellite area over time: NO.** OBSERVED (SECTION, Methods "ResNet" and "Multiple linear
  regression model"): satellite imagery is used only to visually inspect 190 dam structures that
  lack permanent storage ("We visually inspect these structures using satellite imagery and
  confirm that they do not appear to have operable dam gates"); the model inputs are ResNet
  attributes (capacity, trap efficiency, drainage area, completion year) and the survey data. No
  satellite-derived reservoir area time series is described in the sections read.
- **Where the data are** (OBSERVED, SECTION, Data availability): survey data "compiled in
  Supplementary Data 1" (xlsx, file 41467_2026_76986_MOESM3_ESM.xlsx), incorporated into ResNet
  v.1 (Zenodo 10.5281/zenodo.15644268); modelled sedimentation and capacity time series
  1700–2050, with uncertainty, at Zenodo 10.5281/zenodo.20789549; delta-impact time series
  1700–2050 at Zenodo 10.5281/zenodo.21692937.
- **For how many:** 904 reservoirs with repeat surveys (training set), 20 additional lock
  reservoirs with survey data, plus single-survey sites recorded with `yrp` (count not stated in
  the text read).
- VOID: I did not download Supplementary Data 1, so the number of rows with a non-missing
  `Year_Last` or `yrp`, and any missing dates, were not counted. VOID: the Methods "Sedimentation
  survey data" text and the sheet description were read as search snippets of the article page,
  not from the PDF.
- Also OBSERVED (abstract): 57,117 reservoirs modelled; 63.8 km³ sediment by 2025; 7.7% capacity
  loss; 904 surveyed reservoirs are 1.6% of the 57,117 but 52.6% of designed storage capacity.

### s41561-026-02102-1 — Lin et al., Nature Geoscience 19:1315–1324, published 30 Sep 2026

- OBSERVED (ABSTRACT + Main): "Committed Antarctic Ice Sheet mass loss by the end of the
  twenty-first century". Machine-learning emulation of ISMIP6-2300 (43 submissions, 16 groups,
  12 models), Bayesian calibration against satellite observations: the GRACE and GRACE Follow-On
  2002–2021 Antarctic Ice Sheet mass-loss rate of 158 ± 14 Gt/yr (0.44 ± 0.04 mm/yr).
- **Per-reservoir survey dates: NO — the paper is not about reservoirs.** Nothing in the abstract
  or main text read concerns reservoirs or reservoir surveys. The only "reservoir" wording is the
  Antarctic Ice Sheet as "Earth's largest freshwater reservoir".
- **Satellite area over time: NO (not for reservoirs).** The only satellite observation used is
  the AIS mass-loss rate from GRACE/GRACE-FO; the paper uses "satellite observations" for
  calibration of ice-sheet mass loss, not reservoir area.
- **For how many, where are the data:** not applicable — no per-reservoir data exist in this
  paper. Data availability statement not read (Methods only partially read).
- VOID: the full Methods and Supplementary Information were not read, so a passing mention of
  reservoirs cannot be ruled out; none appears in the sections read.
- Depth: ABSTRACT + Main sections of the article page; Methods partially.

---

## G23 · marker runs from primes 3, 5 and 7 — which prime tells places apart

OPT-IN · BLIND to nothing · source read: PR JinnZ2 1033 at head
7e35ebf9b09ea424b167025749f438561312adff, `projects/experiments/scope-relations-exploration/prime35_study/`
(README.md, compare.py, prime3.json, prime5.json, prime7.json — FULL files read).

**One-sentence answer:** on this count, per start the smallest prime (3) separates best — at a
3-step straight route 3 of 9 starts have a unique marker run (67% of starts share a run with
another) against 5 of 25 (80%) for 5 and 4 of 49 (92%) for 7 — while in absolute number of
distinct runs 7 does the most (26 vs 15 vs 6); in pairs the count is exactly the product of the
two singles' counts, so neither prime adds more than its single-prime share.

### What is counted (all choices stated so anyone can repeat; the part leaves them open — PROPOSED)

- **Marker** at cell (a,b) for prime p: the class label in `prime{p}.json` field `classes` for the
  residue (a,b) mod p — `P` if P = ab(a+b) ≡ 0 mod p, `Q` if Q = a²+ab+b² ≡ 0, `H` if
  H = (a−b)(2a+b)(a+2b) ≡ 0; joined when two or three vanish (`Q+H`, `P+Q+H` at the origin);
  `none` if none. Label counts from the JSON (OBSERVED): p=3: P 6, Q+H 2, P+Q+H 1;
  p=5: P 12, H 12, P+Q+H 1; p=7: P 18, H 18, Q 12, P+Q+H 1.
- **Start cells:** all residue cells (a,b), 0 ≤ a,b < p for one prime (p² starts: 9, 25, 49);
  for a pair (p,q), all cells 0 ≤ a,b < p·q (225, 441, 1225 starts), because the pair marker
  depends on (a,b) mod p·q.
- **Short routes:** the six straight unit directions
  D = (1,0), (0,1), (−1,1), (−1,0), (0,−1), (1,−1) (the step set in compare.py), length
  L = 1, 2 or 3 steps; the route from start (a,b) in direction d is the cells
  (a,b), (a+d, b+d), …, (a+Ld, b+Ld). The run is the tuple of markers along those L+1 cells.
- **Count:** for each (prime set, direction, L), group the starts by their run; report the number
  of distinct runs, the largest group (how many starts share one run), and how many starts have a
  run of their own.

### The count (OBSERVED; all six directions give identical numbers)

| primes | starts | L=1: distinct / largest / unique | L=2: distinct / largest / unique | L=3: distinct / largest / unique |
|---|---|---|---|---|
| 3 | 9 | 5 / 3 / 2 | 6 / 2 / 3 | 6 / 2 / 3 |
| 5 | 25 | 6 / 6 / 2 | 11 / 4 / 3 | 15 / 2 / 5 |
| 7 | 49 | 11 / 7 / 2 | 22 / 4 / 3 | 26 / 3 / 4 |
| 3 and 5 | 225 | 30 / 18 / 4 | 66 / 8 / 9 | 90 / 4 / 15 |
| 3 and 7 | 441 | 55 / 21 / 4 | 132 / 8 / 9 | 156 / 6 / 12 |
| 5 and 7 | 1225 | 66 / 42 / 4 | 242 / 16 / 9 | 390 / 6 / 20 |

(columns: distinct runs / largest group of starts sharing one run / starts whose run is unique)

- Worked example, start (1,0), direction (1,0), L=3: p=3 cells (1,0),(2,0),(0,0),(1,0) →
  P, P, P+Q+H, P (run unique to that start); p=5 → P,P,P,P; p=7 → P,P,P,P (many starts share it).
- p=3, L=3, direction (1,0), the 6 runs and their starts: (P+Q+H,P,P,P+Q+H): {(0,0)};
  (P,Q+H,P,P): {(0,1),(1,2)}; (P,P,Q+H,P): {(0,2),(2,1)}; (P,P,P+Q+H,P): {(1,0)};
  (Q+H,P,P,Q+H): {(1,1),(2,2)}; (P,P+Q+H,P,P): {(2,0)}.
- **Pairs multiply exactly (OBSERVED then DERIVED):** at every L, distinct runs for the pair =
  product of the two singles' distinct runs — L=3: 6×15 = 90 (3,5); 6×26 = 156 (3,7);
  15×26 = 390 (5,7); same at L=1 and L=2. So a pair's markers tell apart exactly as many runs as
  the two singles do independently (expected from the Chinese remainder theorem: (a,b) mod pq
  ↔ ((a,b) mod p, (a,b) mod q)).
- **Which prime does the work — depends on the normalisation, and the count does not pick one:**
  - per start (share of starts whose run is not unique, L=3): 3 → 6/9 = 67%; 5 → 20/25 = 80%;
    7 → 45/49 = 92%. Under this measure **3** separates best.
  - absolute number of distinct runs (L=3): 7 → 26, 5 → 15, 3 → 6. Under this measure **7** does
    the most.
  - largest group (starts sharing one run) at L=3: 2 for 3, 2 for 5, 3 for 7 — 3 and 5 tie.
  - The cheapest discriminating test: put all three primes on one common window (e.g. a 7×7
    patch of cells, each prime's own marker) and count distinct runs on the same starts — not run
    here.
- **Sensitivity (OBSERVED):** if the marker is the full residue triple (P mod p, Q mod p, H mod p)
  from the same JSON instead of the class label, every start is already unique at L=0
  (9/9, 25/25, 49/49; 225/225, 441/441, 1225/1225) — that marker trivially tells every place
  apart, so the class label is the informative marker.
- **Bent two-step routes** (all 36 ordered pairs of steps, class marker): range over the 36
  routes — p=3: 5–6 distinct runs, largest group 2–3; p=5: 6–11, 4–6; p=7: 11–25, 3–7;
  (3,5): 30–66, 8–18; (3,7): 55–150, 8–21; (5,7): 66–275, 12–42. Same ordering as the straight
  routes.
- VOID: no walk-back or path-uniqueness test was run; this is a static count of marker runs on
  residue cells, not a test of whether a walk can be located from markers (the README of
  prime35_study says the same: "requires an independent collision and path test").

### Reproduce

```python
import json
D=((1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1))
M={}
for p in (3,5,7):
    d=json.load(open(f"prime{p}.json"))
    M[p]={(r["a"],r["b"]):("+".join(r["classes"]) if r["classes"] else "none") for r in d["residues"]}
def count(ps,L):
    N=1
    for p in ps: N*=p
    out=[]
    for d in D:
        g={}
        for a in range(N):
            for b in range(N):
                run=tuple(tuple(M[p][((a+k*d[0])%p,(b+k*d[1])%p)] for p in ps) for k in range(L+1))
                g.setdefault(run,[]).append((a,b))
        s=sorted((len(v) for v in g.values()),reverse=True)
        out.append((len(g),s[0],sum(1 for x in s if x==1)))
    return out
for ps in [(3,),(5,),(7,),(3,5),(3,7),(5,7)]:
    for L in (1,2,3): print(ps,L,count(ps,L)[0])
```

(run against prime3.json, prime5.json, prime7.json from PR 1033 head 7e35ebf9…; one line per
(primes, L) as in the table above.)
