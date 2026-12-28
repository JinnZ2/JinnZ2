# WO-DECAUDIT1 · A7 Q-COMPETITION — evidence file: studies claiming efficiency gains from competition

written by: Claude (claude-opus-5-5, self-report) · 2026-12-11 (CST) · co-authored · status: PROPOSED
for: WO-DECAUDIT1 amendment A7 (owner, voice). Runners: fill VOIDs, challenge any node, add studies.
tags: OBSERVED (read in the source at the depth named) · DERIVED (Claude's reading) · UNCHECKED (not read
at source) · CHALLENGED (claim under test, not a premise) · VOID (named, not filled)

## SECOND-LAW RULE (owner, STATED; adopted here as a required field, PROPOSED)

```text
SL0  STATED   "Anytime you get more efficient in one thing, now you need to explain where that efficiency
              went. Since, by all technicality, we have the second law of thermodynamics that need
              accounting here."
SL1  PROPOSED Every study node carries a DISPLACEMENT LEDGER: where the energy, labor, body load, material
              and waste went (moved to whom or where, at what physical cost). VOID where the study is silent.
```

## Owner's claims (STATED, logged PROPOSED, each with a test)

```text
OC1  "competition in and of itself already is a selection error. It already is self selected ... energy
     abundance selection"
     test: per study, compare entrants' input abundance (capital, energy, data, compute) with non-entrants
     and exits; report outcome per unit of input, losers included.
OC2  "what actually creates efficiency gains is constraint. not competition"
     test: find cells with constraint and no rivalry, and rivalry and no constraint; per study, name whether
     the competition proxy is itself a constraint (transport cost, price collapse, chip limits).
OC3  "There's something different between competition ... to get first place, and showing what somebody
     can do."
     test: per study, does the gain need a ranking, or only an open demonstration (methods published,
     losers' results kept)?
OC4  "if something is competitive, it already is violating the scientific method"
     test: does the competitive setup control selection into it, report nulls and losers, and publish
     methods so others can reproduce? Score per study.
```

Call-assistant statements (UNCHECKED until read at source; results in nodes below):
- CA1 DeepSeek trained under export limits on H800 chips, with mixture-of-experts and lower precision → see N11.
- CA2 priority races feed the replication crisis → see N8.
- CA3 "US iron ore mines got much more productive once Brazilian ore started competing in the 1980s" → N1.

## Local case (OBSERVED, this bus: BUS_LOG, WO-COMP1 T10/T10b, WO-COMP-DEBATE1 tally)

```text
L1  independent cross-checks caught >= 8 errors: WO-NEWSTUDY4 4 corrections (Grok, Indus, Gemini), WO-NEWSTUDY1
    date fix (Kimi, Indus), 3 different-family review findings (GPT on #427, planetary-conservation #19)
L2  competition: 0 gains. The ranked arm (WO-COMP-EXP) cost 31 PRs, 13 models, 7 roles, 56 objections,
    3 ruling rounds, ~35 relay steps, ~2.5 h, and ran 0 tasks; the cooperative study the same day
    (~2 h 50 min) produced 4 corrections with 0 added roles
L3  scope: the bus is built for cooperation and the ranked test never ran, so L2 is not a test that
    competition lost (DERIVED)
```

## Node fields

`claim · units · sample+selection · off-books costs · competition vs constraint · ranking vs demonstration ·
scope · DISPLACEMENT LEDGER · verdict in physical units · read depth`

---

### N1 (worked case) Schmitz 2005, US and Canadian iron ore after the early-1980s crisis

Source: J. A. Schmitz Jr., "What Determines Productivity? Lessons from the Dramatic Recovery of the U.S. and
Canadian Iron Ore Industries Following Their Early 1980s Crisis", JPE 113(3) 2005; read as Minneapolis Fed
Staff Report 286 (full text). CA3 is this paper: MATCH in substance.

```text
claim      OBSERVED  "changes in work practices drove the bulk of the productivity increases"; foreign
                     competition is named as the spur ("there is little doubt that increased foreign
                     competition spurred the productivity gains")
(a) why    OBSERVED  US pig iron output "fell dramatically from 1979 to 1982" (recession, steel moving to Asia,
pushed               minimills, plastics replacing steel); European ore prices fell >25% 1982-84; the Great
                     Lakes had been protected by transport cost (gap "often one-third to one-half the European
                     price"); Brazilian high-grade ore offered "$12 to $15 a ton under the price of Mesabi
                     taconite" (WSJ, quoted)
(b) units  OBSERVED  physical: Minnesota and US labor productivity in tons per hour (more than doubled by 1987
                     vs 1980; US about +103% 1980-88, BLS). Canada: tons to 1981, then deflated revenue.
                     Materials and capital: real gross output (money-deflated)
sample     OBSERVED  aggregates over operating mines; "25 percent of the mines in Minnesota were mothballed",
+selection           others closed for periods. Minnesota decomposition (Table 2): closures at most 7% of the
                     gain, within-mine >= 73% in every year. US and Canada aggregates not decomposed
competition DERIVED  not separated from constraint: the trigger is a demand collapse plus a price fall plus
vs constraint        imports at once; the author cannot rank mines by how much practice changed
ranking vs  VOID     no ranking; gains came from changing work rules, not from a contest
demonstration
scope      OBSERVED  US and Canadian iron ore, ~1970-1997, focus 1980s; work-practice evidence largely
                     qualitative (contracts, arbitration, mine studies)
```

DISPLACEMENT LEDGER (N1)

```text
D1 labor    OBSERVED  machine operators took on setup, maintenance and simple repairs; repair job classes
                      cut from ~30 to low single digits at some mines; repair staff ~50% of hours -> ~25-28%;
                      total employment at the largest Minnesota mine fell by half (1980 base: 18.2k US, 13.8k
                      Canada); attrition mostly among less senior workers
            DERIVED   the repair work did not vanish: it moved onto fewer bodies (operators) and out of the
                      headcount. Tons per hour rose partly because hours were removed from the denominator
D2 bodies   VOID      injuries, strain, fatigue and health of the remaining and the laid-off workers: not
                      measured in the paper
D3 income   OBSERVED  union workers "lost significant compensation and benefits"; nominal wages cut;
                      Reserve/Northshore reopened non-union in 1990
            VOID      income paths of laid-off workers
D4 community OBSERVED Minnesota townships cut the production tax (~10% of mine value)
            VOID      Iron Range population, services, health after the cuts
D5 exits    OBSERVED  closures included in aggregates; at most 7% of the Minnesota gain from closures; two
                      closed mines had gains before closing. Survivorship does not explain the Minnesota
                      tons-per-hour gain at the depth read; US/Canada aggregates untested
D6 environment VOID   tailings not discussed; Reserve's late-1970s environmental court battles mentioned
                      without detail
D7 energy   OBSERVED  tons per unit of furnace fuel and diesel rose sharply in the 1980s; tons per unit of
                      electricity fell slightly; pellet furnaces run near 3,000 F; furnace fuel 13% of US
                      materials (1982). Energy-per-ton levels: VOID
D8 freight  OBSERVED  ocean charge Brazil-to-Chicago $24.35 vs Brazil-to-Europe $6.50 per ton (1994 NRC
                      estimate, money); ship fuel not covered
            DERIVED   the competing ore's long-haul freight energy sits outside the US productivity ledger
D9 Brazil side OBSERVED Carajas (Amazon) opened late 1980s after the World Bank funded its rail and port;
                      Brazil and Australia "experienced very few gains in labor productivity" in the 1980s
            VOID      Brazilian mining load, land, water, tailings, workers' conditions
```

```text
verdict    DERIVED   a physical gain is real within surviving Minnesota mines (tons per worker-hour). The
                     ledger shows where much of it came from: maintenance load moved onto fewer workers,
                     headcount halved, wages and benefits cut, local tax cut. Bodies, tailings, ship fuel and
                     the Brazilian side are off the books (VOID). Competition is not separated from the
                     crisis (constraint): OC2 UNRESOLVED; SL1 shows displacement, not a closed balance
```

---

### N2 Syverson 2004, ready-mixed concrete: demand density and productivity

Source: C. Syverson, "Market Structure and Productivity: A Concrete Example", JPE 112(6) 2004. NBER full text
BLOCKED (site down); read at summary/slide depth (scispace copy). Depth: SUMMARY.

```text
claim      OBSERVED  denser local demand -> less productivity dispersion, higher minimum and mean productivity,
                     larger plants ("Only high productivity firms survive"); 348 local markets (BEA CEAs),
                     Census of Manufactures
units      OBSERVED  TFP residual (labor, capital, materials, energy inputs); output physical vs revenue not
                     stated at depth read: VOID
selection  OBSERVED  mechanism IS selection: low-productivity plants are cut off (exit/truncation)
off-books  VOID      exiting plants' workers, sunk capital, energy: not discussed at depth read
competition DERIVED  the competition proxy rests on a physical constraint: concrete "hardens and becomes
vs constraint        useless within fixed short period of transportation time"; density = construction
                     workers per square mile. Competition and transport constraint are the same variable here
ranking vs  VOID     n/a
DISPLACEMENT VOID    where exiting plants' inputs went: not measured
verdict    DERIVED   survivors are more productive where markets are dense; the gain is a truncation of the
                     distribution, and its losers' costs are outside the ledger. OC1 HOLDS (selection is the
                     mechanism by design)
```

### N3 Foster, Haltiwanger, Syverson (2003 draft; AER 2008), physical vs revenue productivity

Source: "Reallocation, Firm Turnover, and Efficiency: Selection on Productivity or Profitability?"; read the
2003 NBER conference draft (full text, authors mark it preliminary).

```text
claim      OBSERVED  physical productivity (TFPQ) and revenue productivity (TFPR) correlate 0.70 but differ;
                     net entry = 39% of 1982-87 growth in TFPR vs 20% in TFPQ: "may have overstated the
                     contribution of net entry"
units      OBSERVED  PHYSICAL output for ready-mixed concrete, roasted coffee, white pan bread (1982-97 census
                     years; concrete lacks 1997 quantities). Fills part of the physical-units VOID slot
selection  OBSERVED  exit falls with both higher TFPQ (-1.2 pp per s.d.) and higher price (-1.9 pp per s.d.):
                     survival tracks demand at least as much as physical efficiency
off-books  OBSERVED  exiting plants' resources and entrants' sunk costs not measured (theory only)
competition VOID     not separated
DISPLACEMENT VOID    where exited capacity, labor and materials went
verdict    DERIVED   in physical units, the share of growth credited to entry and exit halves; survival is not
                     selection on efficiency alone. OC1 partly HOLDS
```

### N4 Olley and Pakes 1996, telecom equipment after deregulation

Source: Econometrica 64(6) 1996; NBER WP 3977. Depth: ABSTRACT (full text not read).

```text
claim      OBSERVED  industry productivity growth rose after deregulation, though average plant productivity
                     growth did not; capital reallocated to more productive plants via shrinking and shutdown;
                     allocative efficiency of variable factors fell
units      VOID      at depth read (index, likely revenue-based)
selection  OBSERVED  model corrects for productivity-driven liquidation (selection)
off-books  VOID      shut plants' workers and assets
DISPLACEMENT VOID
verdict    DERIVED   gain is reallocation (who survives), not plants getting better. Physical: VOID
```

### N5 Aghion, Bloom, Blundell, Griffith, Howitt 2005, competition and innovation (inverted U)

Source: QJE 120(2) 2005; UCL eprint (full text).

```text
claim      OBSERVED  "robust inverted-U relationship between competition and patenting"; peak near the median
                     competition level
units      OBSERVED  money and counts: Lerner index (price-cost margin); citation-weighted US patents. No
                     physical units
selection  OBSERVED  UK firms 1971-94, 330 firms after cleaning (missing data, major mergers, < 3 consecutive
                     years removed); exit not addressed: the panel favors persisting firms
off-books  VOID      losers' R&D, failed entrants, duplicated patenting effort
competition PARTIAL  instruments are policy shocks (Thatcher reforms, EU Single Market, MMC remedies)
vs constraint
ranking vs  VOID     patents are a priority instrument (a race marker), not a demonstration of working output
DISPLACEMENT VOID
verdict    DERIVED   even on its own terms, more competition past the median lowers innovation. Physical
                     efficiency: not measured
```

### N6 Bloom and Van Reenen 2007, management practices

Source: QJE 2007; Harvard DASH copy (full text).

```text
claim      OBSERVED  "tough product market competition is associated with better management practices";
                     causal evidence only for UK hospitals
units      OBSERVED  money: log sales per employee, ROCE; management score 1-5 on 18 practices
selection  OBSERVED  firms 100-5,000 employees, ~50% response; performance data for 2,927 firms; private firms
                     in US, Canada, India excluded from performance regressions; named channel: badly run
                     firms exit (a one-point score rise ~ 1.1% lower exit vs 2.4% mean)
off-books  VOID      exited firms' workers; worker load under "better" practices (targets, incentives)
competition VOID     competition mostly self-reported number of competitors
DISPLACEMENT VOID    the practices scored (monitoring, targets, incentives) move pace and load onto workers;
                     body cost not measured (DERIVED, open for TEST 1 in A3)
verdict    DERIVED   correlation in money units; selection is one named mechanism. Physical: VOID
```

### N7 Borenstein and Rose, US airline deregulation (NBER w13452)

Source: full text, first ~100k of 120k characters read.

```text
claim      OBSERVED  fares ~30% below the regulated formula in 2005 (~$28B consumer gain that year); authors
                     say gains are overstated: load-factor adjustment makes them "about 72% smaller", and
                     pre-1978 discounting "alone would eliminate about half"
units      OBSERVED  money (fares, welfare); load factor (physical-ish: <50% -> 77% in 2005); cost per seat-mile
                     in a figure; fuel per seat-mile not addressed
selection  OBSERVED  47 new entrants by 1984; 48 carriers exited 1984-87; of early entrants "only two remain";
                     5 of 7 large carriers filed Chapter 11 at least once
off-books  OBSERVED  labor rent loss ~10-15% of wages (cited studies); delays rose (20% late 1988 -> 27% 2000);
                     point-to-point service between smaller airports fell
            VOID      failed carriers' sunk capital, workers' pensions and bodies, fuel and emissions
competition PARTIAL  traffic grew faster before deregulation (9.1%/yr 1966-76 vs 8.2% then 3.5%); real yields
vs constraint        were already falling 2.2%/yr pre-reform: the counterfactual is weak (authors say so)
DISPLACEMENT DERIVED fuller planes (load factor) are a physical gain; much of the money gain moved from workers
                     (wages) and small communities (service) to passengers, with bankruptcies' costs unpriced
verdict    DERIVED   physical gain: load factor up. The rest is redistribution plus unmeasured exit costs
```

### N8 Hill and Stein 2025, priority races in structural biology

Source: "Race to the Bottom: Competition and Quality in Science", QJE 140(2) 2025; eScholarship (full text,
first ~100k of 120k characters).

```text
claim      OBSERVED  high-potential projects draw more priority races (+3.8 pp, ~60% over a ~6% base), finish
                     "more than two months faster" and score "about 0.7 standard deviations lower" on quality
units      OBSERVED  physical/objective quality: resolution, R-free, Ramachandran outliers (PDB-validated, not
                     author-reported); 20,434 structures from 128,876 (1971-2018)
off-books  OBSERVED  cost of fixing low-quality structures "between $1.5 and $8.8 billion" since 1971; racing
                     inefficient because "it would be less costly for the first team to slow down"
            VOID      losing teams' duplicated work (not measured; prior work cited)
competition PARTIAL  structural-genomics deposits (less priority pressure) used as a comparison group
ranking vs  OBSERVED  priority (first place) vs quality (demonstration): the race trades quality for rank. OC3
demonstration        HOLDS in this domain
CA2         PARTIAL  shows quality loss from racing; replication crisis itself not tested here: UNCHECKED
DISPLACEMENT DERIVED quality debt moved to follow-on teams who redeposit and refine
verdict    DERIVED   competition for rank lowers a measured physical quality; speed gain ~2 months
```

### N9 Singh et al. 2025, "The Leaderboard Illusion" (AI benchmark leaderboards)

Source: arXiv:2504.20879 (abstract; also WO-COMP1 Claude return S5).

```text
claim      OBSERVED  27 private Llama-4 variants tested before release; Google and OpenAI received ~19.2% and
                     ~20.4% of arena data vs 29.7% for 83 open-weight models combined; extra arena data gives
                     up to 112% relative gains "on the arena distribution"; proprietary models sampled more,
                     removed less
units      OBSERVED  arena win rates and data shares; no physical units
selection  OBSERVED  selective disclosure: best of many private variants shown, others retracted
off-books  VOID      compute and energy of the 27 hidden variants and all retracted runs
ranking vs  OBSERVED  ranking distorts the measure (Goodhart); demonstration would publish all variants
demonstration
OC4        HOLDS here: losers and nulls withheld, selection uncontrolled
DISPLACEMENT VOID    energy of hidden runs
verdict    DERIVED   measured gain is overfitting to the board, not a gain in capability per unit energy
```

### N10 Netflix Prize 2006-09 (from WO-COMP1 Claude return, S4)

```text
claim      OBSERVED  RMSE 0.9525 -> 0.8567 = 10.06% over 1,028 days; last 1.63 points took 621 more days
                     (WO-COMP1 recomputation); winner's ensemble not put in production ("did not seem to justify
                     the engineering effort", via secondaries: UNCHECKED at primary, blog BLOCKED)
off-books  VOID      entrants' hours and compute (secondary reports 800+ models, 4 teams: UNCHECKED)
selection  OBSERVED  reports the max of a selected pool (order statistic)
verdict    DERIVED   gain shown on the board, not deployed; losers' energy off the books
```

### N11 DeepSeek-V3 technical report (constraint case, not a competition study)

Source: arXiv:2412.19437 v1 (first ~100k of 120k characters).

```text
CA1 check  OBSERVED  "2.788M H800 GPU hours for its full training"; FP8 mixed precision; MoE "671B total
                     parameters with 37B activated for each token"; designed around hardware limits (no costly
                     tensor parallelism)
            UNCHECKED export controls as the cause: not stated in the text read
off-books  OBSERVED  the $5.576M figure assumes $2/GPU-hour rental and is "excluding the costs associated with
                     prior research and ablation experiments"
            VOID      energy in kWh: not reported
OC2        DERIVED   a design shaped by a hardware ceiling is a constraint case; rivalry is also present in the
                     field, so OC2 is not isolated here: UNRESOLVED
verdict    DERIVED   efficiency per GPU-hour from constraint-driven design; the headline cost leaves prior work
                     off the books
```

### VOID slots (named, open)

```text
V1  studies measuring efficiency in physical energy per unit output (J or kWh per ton, per seat-km, per token)
    under competition vs without it: none found in this pass; N1 (tons/hour) and N3 (TFPQ) are physical output
    per input but not energy per output
V2  antitrust / concentration-efficiency studies (e.g. Demsetz 1973 and the markup literature): not read
V3  patent-race empirical studies beyond N8
V4  Iron Range: worker injury, health and income paths after 1980-87; tailings; ship fuel; Brazilian mining load
V5  airline: fuel per seat-km before vs after 1978
```

## Pattern across nodes (DERIVED)

```text
P1  units: 2 of 10 studies measure physical output (N1 tons/hour, N3 TFPQ); the rest use money or counts
P2  selection: 7 of 10 gain through exit, truncation or survival (N2, N3, N4, N6, N7 explicit; N5 sample; N9/N10
    max of a pool); N1 tests it and finds closures small (<= 7%) in Minnesota
P3  off books: no study counts exited firms' or workers' physical costs, losers' sunk energy, or externalities;
    N8 prices only the repair cost
P4  constraint: in N1, N2 and N11 the "competition" proxy is entangled with a physical constraint (price
    collapse, transport time, hardware ceiling); no study separates them
P5  rank vs demonstration: where ranking is the goal (N8, N9, N10), measured quality or deployability falls
P6  second-law ledger: where a ledger can be built (N1, N7), the gain moved load onto fewer workers, wages, small
    communities or follow-on teams; the balance is not closed in any study
```

## Sources

- Schmitz 2005, Minneapolis Fed SR 286: https://www.minneapolisfed.org/research/sr/sr286.pdf
- Syverson 2004: https://www.nber.org/papers/w10501 (blocked); scispace copy https://scispace.com/pdf/market-structure-and-productivity-a-concrete-example-1zalv9gj7m.pdf
- Foster, Haltiwanger, Syverson draft: https://users.nber.org/~confer/2003/prodf03/syverson.pdf
- Olley and Pakes: https://www.nber.org/papers/w3977
- Aghion et al. 2005: https://discovery-pp.ucl.ac.uk/id/eprint/2572/1/2572.pdf
- Bloom and Van Reenen 2007: https://dash.harvard.edu/server/api/core/bitstreams/fcd005f8-68ee-41f4-8789-9415919a6faa/content
- Borenstein and Rose: https://www.nber.org/papers/w13452.pdf
- Hill and Stein 2025: https://escholarship.org/content/qt9rs436hv/qt9rs436hv.pdf
- Singh et al. 2025: https://arxiv.org/abs/2504.20879
- Netflix Prize: dispatch/returns/2026-12-10_claude_WO-COMP1.md (S4)
- DeepSeek-V3: https://arxiv.org/html/2412.19437v1

Not checked: Syverson full text, Olley-Pakes full text, the last ~20% of N7, N8 and N11, Netflix primary blog.

---

## A8 (appended): BIG-BOX LEDGER IN JOULES and HOMEOSTASIS GATES (owner, voice; PROPOSED)

Owner's rules, STATED (quoted from voice, speech-recognized):
- "well put per joules because energy a human body works on joules"
- "to make decisions off of money, a free floating idea... cannot be a denominator"
- Efficiency boundary: "where's that cut coming from? ... But then waste, where is that waste going? ... that's
  just displacing your waste" and "how much of efficiency is being counted while being externalized through
  subsidies, through tax breaks, through use of roads and electrical grids ... such as Jevons ... Those joules
  need to be accounted for."

```text
J0 UNIT RULE  every ledger line in joules per unit of output. Human labor = metabolic joules (work-hours x
              metabolic rate, rate source stated). Machine, freight, grid, process energy = joules. Dollars
              only in a side column ($), never the denominator.
J1 BOUNDARY   big box: firm + workers (kept and displaced) + land and water + freight + buyer + public inputs.
J2 LINES      L1 real waste removed · L2 safety/body cuts · L3 dumped waste · L4 public inputs ·
              L5 rebound (per-unit vs absolute joules and throughput) · NET (share of claimed gain surviving
              at the big boundary in joules, or why it cannot be computed). VOID names the missing data.
```

Shared constants (each tagged):

```text
K1 metabolic rate at work   1.26 MJ/h (300 kcal/h; ~4 MET x 75 kg, MET method 1 MET ~ 1 kcal/kg/h,
                            Compendium of Physical Activities)            UNCHECKED (rate not fetched);
                            band 1.0-1.7 MJ/h carried in every result
K2 whole-body food          12.6 MJ/day (3,000 kcal), 4.6 GJ/yr per person UNCHECKED
K3 work-hours per worker    2,000 h/yr                                     UNCHECKED (actual hours VOID)
K4 1 Btu = 1,055 J; 1 kcal = 4,184 J; 1 Mcf natural gas ~ 1.036 MMBtu ~ 1.09 GJ (EIA heat content)  UNCHECKED
```

### N1 iron ore (Minnesota taconite), big-box ledger in joules — worked first

Data (OBSERVED unless tagged): Minnesota Mining Tax Guide 1989 (MN Dept of Revenue, Minerals Tax Division;
leg.mn.gov 890664), Tables 1, 4, 11, 12; DOE/EERE "Energy and Environmental Profile of the U.S. Mining
Industry", iron chapter; EPA taconite economic impact analysis 2024; Schmitz 2005 Appendix B; Time, 1980-03-31.

```text
output     taconite pellets, Minnesota, "tons" (taxable ton; gross vs metric UNCHECKED)
           1979 55,333,032 · 1980 43,059,750 · 1982 23,445,104 · 1987 32,043,049 · 1988 39,485,232
workers    (thousands) 1979 14.0 (intro) · 1980 13.8 · 1981 13.9 · 1982 7.7 · 1983 6.5 · 1984 7.4 ·
           1985 6.7 · 1986 5.4 · 1987 4.9-5.0 · 1988 5.5
tons/worker DERIVED 1979 3,952 · 1980 3,120 · 1982 3,045 · 1987 6,539 · 1988 7,179 ; 1988/1980 = x2.30
           (matches Schmitz "more than doubled")
```

```text
L0 per-ton joule budget (final energy, per ton of pellet)
   mining+beneficiation   94,400 Btu/t crude ore = 99.6 MJ/t crude  OBSERVED (DOE profile, 1999-2002 model)
                          x 3.4 t crude per t pellet               DERIVED (EPA 2024 Table 2-1, 2019 ratio;
                                                                    1980s ratio UNCHECKED) = ~339 MJ/t
   pellet furnace heat    300,000-450,000 Btu/t magnetite after recuperation = 317-475 MJ/t
                          OBSERVED (DOE profile citing 1970s data)
   pellet electricity     100-150 kWh/t = 360-540 MJ/t final        OBSERVED (DOE citing Bureau of Mines 1985)
                          (~1.1-1.6 GJ/t primary at ~33% generation efficiency: UNCHECKED)
   total final            ~1,020-1,350 MJ/t                         DERIVED
   US iron ore mining all 62.3 trillion Btu in 1992                 OBSERVED (DOE profile)

L1 real waste removed
   labor  OBSERVED  repair job classes ~30 -> single digits; repair staff ~50% -> 25-28% of hours (Schmitz)
          DERIVED   metabolic joules at work per ton: 1980 0.81 MJ/t -> 1988 0.35 MJ/t (K1-K3);
                    saved 0.46 MJ/t (band 0.36-0.62) = ~0.04% of the ~1,200 MJ/t per-ton budget
   fuels  OBSERVED  1982->87: tons +45%; vehicle fuel (diesel) down >15%; furnace fuel up ~3%;
                    electricity up "a bit faster than tons" (Schmitz App. B)
          DERIVED   per ton 1982->87: diesel about -41%, furnace fuel about -29%, electricity flat or up.
                    1982 is a trough year (plants running far below capacity): part of the per-ton fuel drop
                    is capacity use, not work practice (UNRESOLVED split)
          VOID      joule levels per ton for 1980 and 1988 (Census of Mineral Industries quantities not read)
   management layers VOID (supervisor counts before/after not in the paper)

L2 safety / body cuts
   VOID      iron-ore-specific injury rates 1978-1990 (MSHA Part 50 data by SIC 1011; MSHA historical
             tables reached today are all metal/nonmetal only; NIOSH archive not reachable this pass)
   context   all metal/nonmetal FY1980: 306,651 workers, 114 fatalities, all-injury IR 6.56 per 200,000 h
             OBSERVED (Secretary of Labor annual report FY1980), not iron ore
   DERIVED   operator load rose (repair moved onto operators, L1); body cost of that shift unmeasured

L2b displaced bodies (owner's "where did that efficiency go", whole-body food joules, K2)
   DERIVED   1980: 13.8k workers x 4.6 GJ = 63.5 TJ/yr = 1.47 MJ per ton
             1988: 5.5k employed = 0.64 MJ per ton; the ~8.3k no longer employed still eat 38.2 TJ/yr
             = 0.97 MJ per 1988 ton, outside the firm ledger
             all 13.8k bodies per 1988 ton = 1.61 MJ/t (+9% vs 1980): inside the big box the human-joule
             cost per ton did not fall; the labor gain shows only when the displaced bodies leave the box
   VOID      where the 8.3k went (other work, migration, out of labor force): Iron Range records not read

L3 dumped waste
   OBSERVED  Reserve Mining dumped 67,000 tons of tailings a day into Lake Superior until March 1980
             (1976 court order); = ~24.5 Mt/yr DERIVED; on-land basin $370M ($ side column)
   DERIVED   tailings ~2.4 t per t pellet (3.4 crude - 1 pellet; 2019 ratio, 1980s UNCHECKED)
             -> 1988: ~95 Mt tailings for 39.5 Mt pellets. Waste rock: 45% of crude tonnage 1994-2000 avg
             OBSERVED (DOE). Over 125 Mt tailings a year in Minnesota now OBSERVED (EPA 2024)
   VOID      joules to pump, store and hold tailings basins; water drawn and returned; reform changed the
             tailings ratio? (no evidence either way)

L4 public inputs (joules VOID; $ side column)
   OBSERVED  MN production tax per taxable ton: 1982 $2.078 -> 1986-88 $1.900 (Table 11)
   OBSERVED  court-case production tax credits, 1988 production year: $22,155,396 (Table 12)
   OBSERVED  M.S. 298.40 taxes not collected: over $56.3M (p. 23)
   OBSERVED  federal percentage depletion: 15% of gross income from US iron ore deposits
             (26 U.S.C. 613(b)(2)(A)); 1980s dollar amount VOID
   OBSERVED  Brazil side: Carajas rail and port funded by the World Bank (N1 D9)
   UNCHECKED Great Lakes locks and channels federally operated without tolls (not fetched)
   VOID      steel import restraints 1984-92 and their effect on ore demand (not fetched)

L5 rebound (Jevons)
   OBSERVED  Minnesota output 1979 55.3 -> 1988 39.5 Mt (-29%); workforce 14.0k -> 5.5k (-61%)
   DERIVED   no domestic rebound: per-ton fuel fell and throughput fell, so absolute Minnesota process
             joules fell (size VOID without per-ton levels). Demand, not efficiency, set throughput.
   freight   OBSERVED ocean charge Brazil->Chicago $24.35 vs Brazil->Europe $6.50 per ton (1994 NRC)
             DERIVED  ~10,000 km x 0.05-0.12 MJ per t-km bulk carrier (both UNCHECKED) = 0.5-1.2 GJ/t,
                      the same size as the whole pellet process budget, outside the US ledger
   VOID      world/Brazil/Australia ore output 1980-1990 and import tonnages to the Great Lakes

NET (iron ore)
   DERIVED   the headline gain (tons per worker x2.30) is ~0.46 MJ/t of metabolic joules, ~0.04% of a
             ~1,200 MJ/t budget, and it reverses (+9% human joules per ton) once displaced workers stay in
             the box. Real physical gains sit in fuels (diesel ~-41%, furnace fuel ~-29% per ton 1982-87),
             partly from capacity use. Tailings (~2.4 t/t) and competing-ore freight (0.5-1.2 GJ/t) sit
             outside the firm. Whole NET: CANNOT COMPUTE — missing per-ton energy levels 1980 and 1988,
             MSHA iron-ore injury data, tailings-management joules, import tonnages and freight.
```

### N2-N11 big-box lines (short; VOID names what is missing)

```text
N2 concrete     L1 selection by transport-time constraint (exit of slow plants) · L2 VOID (BLS SOII ready-mix)
                L3 VOID (returned concrete, wash water) · L4 trucks on public roads (joules VOID) · L5 VOID
                NET cannot compute: productivity in deflated money at depth read
N3 FHS          NET DERIVED: net entry/exit = 39% of growth in revenue TFP but 20% in physical TFPQ, so about
                half (20/39 = 51%) of the selection gain survives in physical units; joules VOID
N4 Olley-Pakes  all lines VOID (abstract depth; money units)
N5 Aghion       units = patents and Lerner index; L1-L5 VOID; no joules
N6 Bloom-VR     units = money; L2 VOID; ~50% survey response (selection); joules VOID
N7 airlines     $: claimed $28B gain shrinks ~72% after load adjustment (<=28% survives, money) · load factor
                rose to 77% (fewer seat-miles flown empty: real per-seat fuel cut, joules VOID) · L2 labor rent
                10-15% of wages moved · L4 public ATC and airports (VOID) · L5 Jevons: passenger-miles and
                total jet fuel before/after VOID (BTS series not read this pass)
N8 priority     L3 dumped error: repair cost $1.5-8.8B downstream ($); joules VOID
N9 leaderboard  L1 negative (27 private variants tested, gains up to 112% from overfitting); compute
                joules VOID
N10 Netflix     L1 negative if the winning ensemble was not deployed in full (UNCHECKED, Netflix 2012
                blog not read); contest joules VOID
N11 DeepSeek    DERIVED GPU-board upper bound: 2.788M H800 GPU-hours x 700 W (TDP, UNCHECKED) = 1.95 GWh
                = 7.0 TJ for the final run; excludes cooling, CPUs, prior research and ablations (VOID);
                L5 rebound of cheaper training: VOID
```

### Labor hour -> food joules, 1980 vs now (owner's comparison row)

```text
wage     production and nonsupervisory, private, $/h: 1980 6.84 · 2025 31.35
         OBSERVED (Economic Report of the President 2026, Table B-30)
prices   1980: flour $0.20/lb, eggs $0.88/doz, potatoes $0.15/lb  UNCHECKED (GOBankingRates citing BLS;
         BLS series pages not reachable this pass)
         Nov 2026: flour $0.525/lb, eggs $2.301/doz, potatoes $0.957/lb  OBSERVED (BLS average prices)
kcal     flour 1,651/lb, eggs 864/doz, potatoes 349/lb  UNCHECKED (USDA FoodData values, not fetched)

per hour of labor   1980                 now                  now/1980
flour               34.2 lb = 236 MJ     59.7 lb = 412 MJ     x1.75   DERIVED
eggs                7.8 doz = 28 MJ      13.6 doz = 49 MJ     x1.75   DERIVED
potatoes            45.6 lb = 67 MJ      32.8 lb = 48 MJ      x0.72   DERIVED
natural gas (heat)  1.86 Mcf = 2.03 GJ   2.04 Mcf = 2.23 GJ   x1.10   DERIVED (EIA residential
                                                                       $/Mcf 1980 3.68, 2025 15.34 OBSERVED)
farm land           107.7 h per acre     138.8 h per acre     x1.29 more hours  DERIVED
                    (USDA ERS avg farm real estate $/acre: 1980 737 OBSERVED; NASS 2025 4,350 OBSERVED)
land in flour J     25.4 GJ per acre     57.2 GJ per acre     x2.25   DERIVED
scope   gross wage before tax, rent, transport; national averages; not the owner's region
```

### HOMEOSTASIS GATES (owner's claim, PROPOSED): money now stands between a body and every homeostasis need;
### in 1980 there were fewer gatekeepers. Tree: LAND is the root gate (owner: "to cut your own wood, you need to
### have land. To find shade, you need to have land too.") Enforcement column per owner: "if you find shade in
### the wrong place, you could get arrested."

```text
ROOT  LAND / ACCESS
  no-money route 1980  OBSERVED  federal homesteading open in Alaska until 1986 (Homestead Act repealed 1976
                                 with an Alaska-only extension); filing fee + "five years continuous residence";
                                 last patent 1988, 80 acres, Stony River (National Archives at Seattle).
                                 Alaska state "homestead and homesite programs of the 1970s, 1980s, and 1990s
                                 that allowed people to 'claim' land" (Alaska DNR). Owner's Alaska case: MATCH
  now                  OBSERVED  "Homesteading programs no longer exist"; the state "does not offer land sale
                                 programs that allow people to obtain land at little to no cost"; routes are
                                 auction, over-the-counter at appraised value, stake-it-yourself cabin sites
                                 (residents of 1+ year), 5% down, $360 document fee, $45 recording fee (DNR)
  price in labor       DERIVED   farm land 107.7 h/acre (1980) -> 138.8 h/acre (2025); in flour joules
                                 25.4 -> 57.2 GJ per acre
  public routes        VOID      USFS firewood permit costs and limits 1980 vs now; BLM/USFS dispersed
                                 camping limits (commonly 14 days, UNCHECKED); accessible public acreage
  gates 1980 / now     DERIVED   Alaska: 1 (filing + residence labor) / 3+ (price, down payment, fees,
                                 residency for some routes)
  enforcement          VOID      trespass law change 1980 -> now

  ├─ THERMAL (owner: clothing, heating, cooling; "a big difference")     land-gated: wood YES, shade YES
  │   money route      DERIVED   natural gas per labor hour 2.03 GJ (1980) vs 2.23 GJ (2025): not worse
  │   VOID             heating oil, propane, electricity per hour 1980 vs now; clothing CPI; used/handmade
  │                    clothing routes; public cooled spaces
  │   enforcement      OBSERVED  Grants Pass v. Johnson, decided 2024-06-28, 6-3: city ordinances barring
  │                    use of blankets, pillows or cardboard for protection from the elements while sleeping
  │                    in city limits do not violate the Eighth Amendment; fines from $295; after two
  │                    citations an exclusion order, then criminal trespass up to 30 days jail and $1,250
  │                    (SCOTUSblog). Owner's "arrested" claim: MATCH for shelter-from-elements in cities
  │
  ├─ WATER                                                                land-gated: streams YES
  │   ask a business   1980 VOID (no record of free-water norms); now VOID (no US law found requiring free
  │                    water on request). England/Wales licensed premises must give free tap water on
  │                    request since 2010 (mandatory licensing condition) UNCHECKED (text not read)
  │   bottled water    OBSERVED 16.4 billion gal, 47.3 gal/person (2024, IBWA/BMC); 1980 per capita VOID
  │                    at primary depth; ERS: per capita +90% 1997-2005 to 25.4 gal OBSERVED
  │   fountains        VOID (fountain counts then vs now)
  │   stream/river sub-row (owner's question)
  │     (a) legal reach   VOID at depth read: bank access vs trespass, navigable-water and public-trust
  │                       rules vary by state; Western prior appropriation; rainwater rules. Not fetched
  │     (b) consequence   VOID (trespass citations for water drawing: no data found)
  │     (c) safety        VOID (EPA impaired-waters counts 1980s vs now, PFAS, runoff, Giardia trend)
  │     (d) joules        DERIVED heat 1 L from 10 C to 100 C = 377 kJ; 3 L/day = 1.13 MJ, ~2.3 MJ fuel
  │                       at 50% stove efficiency (efficiency UNCHECKED); buying: joules VOID
  │     (e) land-gated    YES -> ROOT
  │
  ├─ SANITATION                                                           land-gated: woods YES
  │   toilets          OBSERVED (The Nation, secondary) >50,000 pay toilets in 1970, mostly gone by 1980,
  │                    free replacements often not built; US 8 public toilets per 100,000 people (2021
  │                    report), NYC ~1,000 (1 per 7,700). 1980 count VOID
  │   enforcement      OBSERVED HRW 2007: at least 13 states require sex-offender registration for public
  │                    urination (AZ, CA, CT, GA, ID, KY, MA, MI, NH, OK, SC, UT, VT); federal registry law
  │                    1994 (Wetterling), Adam Walsh Act 2006. DERIVED: the registry penalty layer arrived
  │                    after 1980. Ordinance spread and citation counts VOID. Owner's report: MATCH on the
  │                    penalty layer; ordinance count UNRESOLVED
  │
  ├─ FOOD (foraging, hunting, gathering)                                  land-gated: YES
  │   money route      DERIVED flour and eggs x1.75 more joules per labor hour now; potatoes x0.72
  │   non-money        VOID license fees and gathering rules on public land, 1980 vs now
  │
  └─ REST PLACE (sleep, parking, camping)                                 land-gated: YES
      enforcement      OBSERVED same 187 cities tracked since 2006: in 2019, 72% had at least one camping
                       ban; 50% restrict living in a vehicle; 22 vehicle laws added in three years (+31%)
                       (Route Fifty on NLHCP Housing Not Handcuffs 2019). 1980 baseline VOID.
                       Grants Pass 2024 (above) OBSERVED
```

```text
GATE TREE READ (DERIVED, at depth read)
   - The money price of food and heating gas per labor hour is the same or lower now (flour, eggs, gas);
     potatoes and land cost more hours.
   - The gates that grew sit on LAND and ENFORCEMENT: the Alaska labor-for-land route closed (1986 federal,
     state programs gone); registration penalties for public urination (13+ states, post-1994);
     camping and vehicle-living bans (72% / 50% of 187 cities, 2019); criminal penalties for sheltering
     from the elements upheld (2024).
   - Every non-money route (wood, shade, stream water, woods sanitation, foraging, rest) is land-gated.
   - OPEN: 1980 baselines for ordinances, fountains, toilets, bottled water; stream-access law by state.
```

Sources added in A8: Minnesota Mining Tax Guide 1989 (leg.mn.gov/docs/pre2003/other/890664.pdf); DOE/EERE
mining profile, iron (energy.gov/sites/prod/files/2013/11/f4/iron.pdf); EPA taconite EIA 2024
(epa.gov/system/files/documents/2024-02/taconite-eia-12866-final.pdf); Schmitz 2005 App. B
(web.stanford.edu/~klenow/Schmitz.pdf); Time 1980-03-31 "Cleaner days for Silver Bay"; MSHA FY1980 report
(osti.gov/servlets/purl/5631871); 26 U.S.C. 613; ERP 2026 Table B-30; BLS average retail food and energy
prices table; EIA residential natural gas price (n3010us3a); USDA ERS farm real estate chart; NASS 2025 land
values; National Archives at Seattle, last homestead; Alaska DNR land sales FAQ; SCOTUSblog 2024-06-28;
HRW "No Easy Answers" 2007; Route Fifty 2019-12; IBWA/BMC 2025 stats; USDA ERS Amber Waves 2007;
The Nation, "Where Did Our Public Toilets Go?".

### 1980 BASELINE CONFOUND (owner, voice, PROPOSED): every 1980-vs-now row passes through C1 and C2

Owner, STATED: "in 1980 there was other geopolitical events that were going on that had interest rates very
high and so money was tampered ... you can't co- really compare the cost of land back then or the cost of
anything back then to back to right now ... That was when the United States did not have oil. So that has to
be added in as a confound."

```text
RULE  no 1980 cost compares to a present cost except through C1 and C2. Joules and labor hours are the primary
      comparison (they do not depend on the money unit). CPI adjustment is itself a model choice, so all four
      columns stand side by side; a missing column is VOID.

C1 money not constant
   OBSERVED  bank prime loan rate 21.50% on 1980-12-19 (20.00% on 12-15) (Federal Reserve H.15, 1980-12-22)
   OBSERVED  CPI-U annual average 1980 82.4, 2025 321.9 (Minneapolis Fed table of BLS CPI); ratio 3.91
   row        nominal 1980   CPI-adj (2025$)   nominal now        labor hours 1980/now    joules per labor hour
   wage       $6.84/h        $26.72/h          $31.35/h (2025)    -                       -
   flour/lb   $0.20 U        $0.78             $0.525 (Nov 2026)  0.029 h / 0.017 h       236 / 412 MJ
   eggs/doz   $0.88 U        $3.44             $2.301 (Nov 2026)  0.129 h / 0.073 h       28 / 49 MJ
   potato/lb  $0.15 U        $0.59             $0.957 (Nov 2026)  0.022 h / 0.031 h       67 / 48 MJ
   gas/Mcf    $3.68          $14.38            $15.34 (2025)      0.54 h / 0.49 h         2.03 / 2.23 GJ
   land/acre  $737           $2,879            $4,350 (2025)      107.7 h / 138.8 h       25.4 / 57.2 GJ (flour)
   tags: CPI-adj DERIVED; U = 1980 price UNCHECKED (secondary); food "now" is Nov 2026 against a 2025 wage
   (mismatch noted); interest cost of land (mortgage at 1980 rates vs now): VOID

C2 oil and energy shock
   OBSERVED  US net imports of crude oil and petroleum products: 1977 8,565 · 1979 7,985 · 1980 6,365 ·
             1985 4,286 · 2025 -2,848 thousand barrels per day (negative = net exporter) (EIA MTTNTUS2)
   STATED    owner: "the United States did not have oil" — the record shows the US a large net importer in
             1980 and a net exporter in 2025 (domestic output in 1980 not fetched: VOID)
   UNCHECKED 1979-80 second oil shock (Iranian revolution 1979; Iran-Iraq war from September 1980): not fetched
   applies to every fuel row, every joule-per-dollar row, and the iron ore 1980-88 fuel and freight lines

C3 other 1980 events (open list, fill with sources)
   VOID      recessions 1980 and 1981-82; steel collapse 1979-82 (in N1 already, OBSERVED via Schmitz);
             farm credit crisis of the 1980s (land prices); others to add
```

## A9 (appended): OFF-MARKET FOOD PATHS under LAND (home gardens; community food networks)

Owner (voice, 2026-12-12 08:56): "in 1980s almost everybody whether they were suburban or or rural had their potatoes they would grow on their food. So they would grow their own gardens." / "That was pretty consistent."
Owner (voice, 2026-12-12 08:57): "in 1980 we had the farmers markets and community shares of thing, whether it was the Moose Lodge, the Elk Lodge, uh, any of the VA centers. Uh, we had we had the Booyah, the community Booyah. So any of that was always ongoing in the communities. None of that is in, in existence any longer."

### Flag on A8 (CHALLENGED, by owner; accepted)
- The A8 row "labor hour to food joules" counts only food that passes a money gate. It is INCOMPLETE without the off-market paths below. The potato ×0.72 and flour/eggs ×1.75 ratios stand as market-price ratios only; they do not measure food reaching a body. DERIVED.
- Gate tree placement: both paths hang under ROOT LAND. A garden needs ground the household can dig; a lodge, post or market needs a shared building or lot. PROPOSED.

### G1 HOME GARDENS (off-market path 1)
| Node | 1980 | Now | Tag, source |
|---|---|---|---|
| Households with a backyard vegetable plot | 34 M (43% of households), plus 8 M container-only | 42 M food gardening, 35% (2013); 33.1% (2019); 41.7% (2020); 41.3% (2021) | OBSERVED survey: Gallup for Gardens-for-All 1980-81 (CS Monitor 1980-12-01); NGA Garden to Table 2014; NGA via FOX9 2022 |
| Plot size | "averaging just over 600 sq ft" (1980-81); 1.2 M acres over 33 M households = mean 1,584 sq ft (1984) | mean 547 sq ft, median 75 sq ft (2013) | OBSERVED survey; 1984 mean DERIVED (CS Monitor 1985-11-12). The two 1980s sizes disagree by ×2.6: VOID which holds. 1980 median VOID |
| Retail value of produce | $15 B/yr (1980-81, backyard + container) = $357 per gardening household = 52 labor h at $6.84 | VOID (NGA 2014 gives spend only: $85/household, $3.5 B) | OBSERVED survey value; per-household and hours DERIVED |
| Joules per plot, potatoes only | 600 sq ft at ~270 cwt/acre ≈ 169 kg ≈ 543 MJ ≈ 43 days of K2 for one body | 547 sq ft ≈ 495 MJ ≈ 39 days; median 75 sq ft ≈ 68 MJ ≈ 5 days | DERIVED; inputs UNCHECKED: 1980 US potato yield ~270 cwt/acre (NASS, not fetched), raw potato 3.22 MJ/kg (USDA SR), garden yield assumed = field yield |
| Money-gate hours that plot replaces (potatoes) | 8.2 labor h (at $0.15/lb, $6.84/h) | 11.4 h for 600 sq ft; 1.4 h for the median 75 sq ft (at $0.957/lb, $31.35/h) | DERIVED from A8 prices (1980 price UNCHECKED secondary) |
| Labor joules to grow it | VOID (hours per season) | VOID | K1 applies once hours are found |
| Land under it | VOID (lot size, yard access, rental share) | VOID | homeownership rate and lot-size series not fetched |

Split at the node (data beside owner's reading, neither overwritten):
- COUNT: share of households with a food plot fell from 43% to 33–42% depending on year. A smaller drop than "almost everybody" to now would suggest; the 1980 survey itself gives 43%, not "almost everybody". OBSERVED survey vs OBSERVED owner (owner's region: Upper Midwest suburban and rural; the survey is national). Regional 1980 share VOID.
- SIZE: the median plot now is 75 sq ft, about 5 days of potato joules for one body. 1980 median VOID; 1980 mean 600–1,584 sq ft. If the 1980 median sat near the mean, the off-market joules per gardening household fell far more than the household count. PROPOSED, needs the 1980 median.
- WORTH PER AREA: a square foot of potatoes now replaces ×1.39 more labor hours at the money gate than in 1980 (potatoes got dearer per labor hour, A8). So the path is worth more per square foot now and is run on less ground per household. DERIVED.

### G2 COMMUNITY FOOD NETWORKS (off-market or low-money path 2)
| Node | 1980 | Now | Tag, source |
|---|---|---|---|
| Owner's field reading | lodges (Moose, Elks), VA/veterans posts, community booyah, farmers markets, "community shares" ongoing | "None of that is in, in existence any longer" | OBSERVED (owner, direct, region Upper Midwest) |
| Elks national membership | 1.64 M (1980, start of decline) | 802,592 (2012), −51% | OBSERVED (AP, Washington Times 2014-10-18) |
| One Elks lodge (Lafayette No. 143) | >2,000 (1970) | 322 (2010) | OBSERVED (same) |
| American Legion + VFW | — | >1 M members lost, >2,000 posts closed; period not given | OBSERVED, period VOID (American Homefront Project) |
| Moose, Eagles membership and lodge counts | VOID | VOID | not found this pass |
| Community booyah / lodge meal events per year | VOID | VOID | no count found; owner's reading stands as the only data |
| Price per MJ at a lodge meal vs grocery | VOID | VOID | |
| Farmers markets, national count | 1970s–1980 count VOID; USDA AMS 1978 report notes a "current revival" of farmers markets, no figure | 1,755 (1994) → 8,771 (2019) | OBSERVED (USDA AMS directory, voluntary self-reported listings) |
| Farmers market access per household, rural Upper Midwest | VOID | VOID | |
| Farmers market price per MJ vs grocery | VOID | VOID | |
| "community shares" | owner's term; meaning VOID until owner defines it (lodge shares, church shares, harvest shares, or other) | | not classified by Claude |

Split at the node:
- LODGES AND POSTS: data matches owner's reading in direction (Elks −51% 1980–2012; Legion/VFW >2,000 posts closed). Membership is a proxy; the food node (meals served, booyah events, price per MJ) is VOID. DERIVED.
- FARMERS MARKETS: the national listing count rose ×5 from 1994 to 2019; owner reads them gone. Split located at COUNT (national listings, self-reported, starts 1994) vs ACCESS (rural Upper Midwest, per household, distance) vs PRICE (per MJ against grocery) vs FUNCTION (a 1980 market as a low-money route vs a present market as a premium retail channel). Only the count has data; access, price and function are VOID. Owner's reading is not overwritten. PROPOSED.
- A count rise and a route loss can hold together: more listings, each at higher price per MJ or farther from a rural household, can leave fewer joules reaching bodies off the money gate. Untested. PROPOSED.

### VOID for runners (A9)
- 1980 and now median garden size; regional garden share (Upper Midwest)
- garden labor hours per season; seed and tool inputs in joules
- household land access: homeownership, rental share, lot size, yard access, 1980 vs now
- Moose, Eagles, VFW, Legion counts by year; lodge and post closures by year and region
- community meal events (booyah, fish fry, pancake breakfast) per year and price per MJ
- farmers market count 1970–1993; rural access distance; price per MJ vs grocery
- owner's meaning of "community shares" (ask owner)

Sources (A9): CS Monitor 1980-12-01 "34 million backyard garden plots" (Gallup for Gardens-for-All); CS Monitor 1985-11-12 NGA/Gallup poll; NGA "Garden to Table" 2014; FOX9 2022 (NGA 2018–2021); USDA AMS National Count of Farmers Market Directory Listings 2019; USDA NAL exhibit, AMS Report 575 (1978); AP via Washington Times 2014-10-18; American Homefront Project (WUNC), veterans groups.

## A10 (appended): OUTCOME SIGNALS under LAND (tentative, "that's for research")

Owner (voice, 2026-12-12 09:04): "we could tie in uh, possible avenues of research, which is anxiety increasing, um, violence, frustration, uh, suicide rates, depression, things like that. Now, that's kind of more tentative, but nonetheless, they are generally connected. And they show animal behaviors that act and react in similar aspects. But it might also describe um, some aspects of what's going on. To what extent? I don't know. That's for research, right?"
Owner (voice, 2026-12-12 09:05): "let's add um, having children or desire to have children or to start families because that is something if it is gated and they can't find a way outside of that gate then of course the biological instinct is not to have children"
Owner (voice, earlier, relayed): "when you do that at a countrywide level... you take away their hope"; "you are going to get a biological being that is acting the same way as... a dog... whether it's a wolf or a dog... we need to be able to separate these kind of things out, figure out where they are, where the gaps are, and look at it objectively."

Whole block: PROPOSED, tentative. A covariance found here would be a lead, not a cause.

### S0 GATE VARIABLE (the x axis)
| Node | 1980 | Now | Tag, source |
|---|---|---|---|
| Labor hours per acre of farmland | 107.7 h | 138.8 h (+29%) | DERIVED, A8 (ERS 1980 $737, NASS 2025 $4,350; ERP wages) |
| Federal homestead entry | lower 48 closed by FLPMA 1976; Alaska open to 1986 | none | OBSERVED, A8 |
| Land per household vs land needed for food, water, heat | VOID | VOID | needs acres per household (owned or usable) and acres per person for diet, woodlot, water; no series fetched |
| Housing cost per labor hour, by state | VOID | VOID | needed for the S2 family test |
| Off-market food ground per household (A9) | mean plot ~600 sq ft | median 75 sq ft | OBSERVED survey, A9 |

### S1 OUTCOME SIGNALS (the y axis)
| Signal | 1980 | Now | Split against owner's reading | Tag, source |
|---|---|---|---|---|
| Suicide, age-adjusted per 100k | 12.2 | 14.1 (2023), 13.7 (2024); low point 10.4 (2000) | same direction: up 12-16% from 1980, after a dip to 2000 | OBSERVED, NCHS Health US 2019 Table 9; NCHS Data Brief 572 |
| Violent crime per 100k | ~597 (UCR, UNCHECKED, not fetched); peak ~750 early 1990s | 387.8 (2023, NIBRS-based estimate) | SPLIT: reported violent crime is lower now than 1980. Owner's reading stands at its own node; the count measures reported offenses, not frustration or aggression short of an offense. Method changed in 2021 (UCR to NIBRS) | OBSERVED, BJS 2023; Our World in Data; 1980 value UNCHECKED |
| "Not too happy" (GSS) | 12.1% | 12.9% (2012); 2020 record high (figure not fetched) | split by period: flat 1980-2012, then a jump around 2020 | OBSERVED, NORC GSS well-being trends; FlowingData on the 2020 study |
| Not at all satisfied with finances (GSS) | 22.6% (1972) | 28.0% (2012) | same direction | OBSERVED, NORC |
| Depression prevalence | VOID comparable | VOID comparable | 1980s ECA used a different instrument than present NSDUH; the two series cannot be laid end to end without a bridge study | confound D1 |
| Anxiety prevalence | VOID comparable | VOID comparable | same instrument break | confound D1 |
| Hopelessness item | VOID | VOID | no 1980 series found | |

### S2 FAMILY FORMATION (signal added by owner)
| Node | 1980 | Now | Tag, source |
|---|---|---|---|
| Total fertility rate | 1.84 | 1.60 (2024) | OBSERVED, Pew from NCHS |
| General fertility rate per 1,000 women 15-44 | 68.4 | 53.8 (2024, lowest on record) | OBSERVED, Pew from NCHS |
| Completed fertility, women 40-44 | 2.99 | 1.92 (2024) | OBSERVED, Pew from CPS. The 1980 figure is a 1936-40 birth cohort (mostly 1960s births) |
| Women's median age, first marriage | 22.0 | 28.4 (2023) | OBSERVED, Census MS-2 via NCFMR |
| Women's median age, first birth | 22.6 | 27.9 (2023) | OBSERVED, NCHS via NCFMR |
| Ideal number of children (Gallup) | VOID for 1980; in 1986, 64% said one or two is ideal | mean 2.7, 45% say three or more (2023) | OBSERVED, Gallup 2023 |
| DESIRED minus ACTUAL (the key discriminator) | VOID (1980 ideal not fetched; cohort mismatch) | 2.7 ideal vs 1.92 completed = gap ~0.8 child per woman | DERIVED, two sources, different populations (all adults vs women 40-44) |
| Household formation | VOID | VOID | Census HH series not fetched |

Read of S2 (DERIVED):
- A gap between wanted and had children separates two groups: those who do not want children, and those who want them and do not have them. A gap of ~0.8 now points to the second group being large. That fits the owner's reading of a gated instinct. It does not show the gate is land or money; that is the S3 test.
- Animal branch link: Clubb & Mason (below) found captive infant mortality rising with the wild range size a species lost. That is a confinement effect on reproduction in another order of animal; transfer is untested.

### S3 MECHANISM BRANCH: ANIMAL CONFINEMENT
| Study | Finding | Scope | Where transfer to humans breaks | Tag |
|---|---|---|---|---|
| Clubb & Mason 2003, Nature 425:473 | Across 35 carnivore species (~300 captive animals, zoos and fur farms), wider wild minimum home range predicted more stereotypic pacing and higher captive infant mortality; not wild infant mortality, not body weight | carnivores, captivity vs wild range, species-level; effect sizes not in the secondary source; an outside zoo scientist called it "very simplistic" | a zoo enclosure is total and fixed; humans can move, substitute through money and shared routes, and hold symbolic futures; species-level, not individual | OBSERVED (Science News summary); paper itself not read |
| Seligman & Maier 1967, learned helplessness in dogs | uncontrollable aversive events led to later failure to escape | dogs in a lab shock paradigm | lab shock is not a land gate; transfer needs a human analog of uncontrollability, which the gate tree may supply | UNCHECKED (not fetched this pass) |
| Wolf vs dog | owner's pairing | VOID | VOID | literature not pulled this pass |
| Density studies (Calhoun) | crowding, not land access | rodents | density is a different variable from land per household | UNCHECKED, kept apart as its own node |

### S4 TEST DESIGN (PROPOSED)
- Unit: state x decade (1980, 1990, 2000, 2010, 2020), plus county where rural and urban split.
- x: S0 gate (labor hours per acre, land per household vs need, housing cost per labor hour, homestead access, off-market food ground).
- y: each S1 and S2 signal, kept separate; no composite index.
- Question per signal: does it covary with the land gap across states and decades, and does the lag order go gate first, signal after?
- Discriminator for S2: test the desired-actual gap, not fertility alone.

### S5 CONFOUNDS (separate nodes, not dismissals)
- D1 diagnosis and instrument change: ECA (1980s) vs NCS/NSDUH; DSM-III (1980) to DSM-5; screening campaigns
- D2 reporting and method: UCR to NIBRS (2021); hospital coding; death certificate practice
- D3 opioids and means: overdose deaths; firearm access (suicide method)
- D4 income and debt: real wages, student debt (A8 C1 money confound applies)
- D5 contraception access: pill, Roe 1973, Dobbs 2022
- D6 education: years in school delay marriage and birth
- D7 women's labor participation: 1980 vs now, VOID values this pass
- D8 cultural preference shift: stated ideal vs norm surveys
- D9 age structure and urbanization: rural share of population; county mix
- D10 COVID period (2020-21) as a shock across all signals
- D11 the gate itself may act through money (A8 C1) rather than land; the test has to carry both

### VOID for runners (A10)
- 1980 violent crime rate, fetched at source; homicide 1980 vs now
- GSS "not too happy" 2018-2024 values; hopelessness or future items
- a bridge study linking ECA and NSDUH depression and anxiety
- Gallup or GSS ideal family size for 1980; desired-actual gap by state
- household formation 1980 vs now; housing cost per labor hour by state
- acres per household and acres needed per person for food, water, heat
- wolf vs dog literature; Clubb & Mason effect sizes from the paper itself

Sources (A10): NCHS Health, United States 2019 Table 9; NCHS Data Brief 572 (2025); BJS Criminal Victimization / NIBRS estimates 2023; Our World in Data US crime rates; NORC GSS "Trends in Psychological Well-Being"; FlowingData 2021-04-27; Pew Research 2026-06-17 fertility measures; NCFMR FP-25-13 (Census MS-2, NCHS); Gallup 2023 ideal family size; Science News on Clubb & Mason 2003.

## A11 (appended): VIOLENT CRIME NODE AUDIT (A10 S1 row, CHALLENGED by owner)

Owner (voice, 2026-12-12 09:08): "we need to look at what was considered violent crime then, and then we need to look at what is considered violent crime and how they're making those cuts now. Because I can tell you that in 1980, Um, the streets were a lot safer. I used to play alone out there in the woods. Going from place to place by myself as a kid, everybody, everybody in school did. Back in 1980, okay? So something is wrong with that statistic."

OBSERVED (owner, direct): rural, 1980, children routinely moving alone through woods and between places; owner reads that as safer streets.

### V1 DEFINITIONS (what the count includes)
| Cut | 1980 (UCR Summary Reporting System) | Now (NIBRS, and SRS until 2020) | Direction on the "now" count | Tag, source |
|---|---|---|---|---|
| Violent crime set | murder, forcible rape, robbery, aggravated assault | same four | none | OBSERVED, FBI |
| Hierarchy rule | one offense per incident, the most serious | all offenses in the incident counted | UP ~0.5% for violent crime (robbery +0.5%, agg. assault +0.6%, murder 0, rape ~0) | OBSERVED (FBI, "Effects of NIBRS on Crime Statistics", 2011 data); total DERIVED |
| Rape definition | "carnal knowledge of a female forcibly and against her will" (legacy) | revised 2013: any penetration, any sex, without consent | UP: 26,994 legacy vs 38,250 revised in 2013 NIBRS, +41.7%. Rape was 36.8 of 596.6 in 1980 (6%), so ~+2.6% on the violent total | OBSERVED (FBI rape addendum 2014); share DERIVED |
| Aggravated assault coding, domestic cases | police practice before mandatory-arrest laws | mandatory or preferred arrest in many states from the mid-1980s | likely UP now (more domestic assaults recorded) | UNCHECKED (not fetched); size VOID |
| Net of definition cuts | | | about +3% UP on the present count, before coding practice | DERIVED |

Read: definition changes push the present count UP, not down. They do not explain a lower present rate. DERIVED.

### V2 COVERAGE (who reports)
| Node | 1980 | Now | Direction | Tag, source |
|---|---|---|---|---|
| Agency reporting | SRS, national estimate published | 2021: 63% of >18,000 agencies, ~65% of population; 52% sent a full year; LAPD and NYPD sent nothing; 2% of California agencies; two Florida agencies | 2021 national figure leans on estimation; direction unknown | OBSERVED (CNN 2022-10-05 from FBI) |
| NIBRS population coverage | — | ~two-thirds of population (2022) | rest estimated (BJS/FBI NIBRS estimation program) | OBSERVED (BJS NIBRS estimation doc) |
| 2023 rate used in A10 | — | 387.8 per 100k, a NIBRS-based estimate | carries estimation error; share imputed VOID | OBSERVED (BJS) |

### V3 DENOMINATOR (per head vs per hour exposed)
| Node | Then | Now | Tag, source |
|---|---|---|---|
| Rate base | per 100,000 residents | per 100,000 residents | OBSERVED |
| K-8 children walking or biking to school | 48% (1969) | 13% (2009) | OBSERVED (NHTS school travel report 2011) |
| Same, children living within 1 mile | 89% (1969) | 35% (2009) | OBSERVED (same) |
| Children's unsupervised outdoor hours, 1980 vs now | VOID | VOID | time-use series not fetched |
| Rate per exposure-hour | VOID | VOID | needs hours outside, alone, by age |

Read (DERIVED): a per-head rate falls when people spend fewer hours exposed, even if the hazard per exposed hour stays the same or rises. The per-head rate cannot test the owner's reading. The owner's reading measures exposure (children free to move alone), which the travel data shows fell by roughly three-quarters from 1969 to 2009.

### V4 GEOGRAPHY
| Node | 1980 | Now | Tag, source |
|---|---|---|---|
| Violent crime arrests per 100k, 1980-99 average | metro 160.7, rural 110.5 | — | OBSERVED (NIJ grant report 208344, rural and urban trends) |
| Arrest change 1980-85 to 1995-99 | metro +29.2%, rural +16.1% | | OBSERVED (same) |
| Homicide, rural vs metro, 1980-84 | rural higher in every type (family 3.7 vs 1.0; intimate partner 5.6 vs 2.0) | intimate partner rural rose to 9.0 by 1995-99 | OBSERVED (same); "all other" values exceed the national murder rate, so the report's denominators need checking: UNCHECKED |
| Fear of walking alone at night, by place | VOID for 1980 | 2023: town or rural 30%, suburb 39%, city 50% | OBSERVED (Gallup 2023) |
| Wisconsin and Upper Midwest rural series | VOID | VOID | not fetched |

Read: the national 596.6 is a blend; rural rates sit under urban ones for arrests. A rural child's 1980 risk is not the national rate. DERIVED.

### V5 SECOND INSTRUMENT (NCVS victim survey)
| Node | Value | Tag, source |
|---|---|---|
| Violent victimization per 1,000 age 12+ | 79.8 (1993), 23.5 (2022), 22.5 (2023) | OBSERVED (BJS Criminal Victimization 2023) |
| 1973-1991 series | collected under the older design; BJS scales it by the NCVS/NCS ratio 1.49 (1992); 1981 was the peak of a rise from 1977; 1980 adjusted value not fetched (VOID) | OBSERVED method (BJS Criminal Victimization 1973-95) |
| Share reported to police | 44.7% (2023) | OBSERVED (BJS) |
| Scope | age 12+ in households; no homicide; no children under 12; no institutions | OBSERVED (BJS) |

Read: the victim survey falls from the early 1990s to now, matching the police count in direction. Neither instrument sees children under 12. DERIVED.

### V6 OTHER MEASURES
| Node | Value | Tag, source |
|---|---|---|
| Afraid to walk alone at night within a mile | 45% (1981), 48% (1982), low 29% (2020), 40% (2023) | OBSERVED (Gallup) |
| Child homicide series, 1980 vs now | VOID | not fetched |
| Child abduction by strangers, 1980 vs now | VOID; national incidence studies begin 1988 (UNCHECKED) | |

### AGREE AND SPLIT
- AGREE: police counts (596.6 in 1980; ~750 early-1990s peak; 387.8 in 2023) and victim surveys (79.8 in 1993; 22.5 in 2023) both show a lower per-head rate now than at the early-1990s peak; police counts show lower now than 1980 (-35%). OBSERVED.
- AGREE: national fear was higher in 1981-82 (45-48%) than in 2023 (40%). OBSERVED.
- SPLIT 1, measurand: the owner's reading measures children's freedom to move alone through woods and between places (exposure). The counts measure reported offenses per resident. These are different quantities; neither overwrites the other. DERIVED.
- SPLIT 2, denominator: child independent travel fell from 48% to 13% (1969-2009). Fewer exposed hours lowers a per-head count with no change in hazard per hour. Rate per exposure-hour is VOID; until it is filled, the statistic cannot confirm or refute the owner's reading. DERIVED.
- SPLIT 3, scope: no national instrument counts victimization of children under 12 except homicide; the age band the owner describes is largely outside both instruments. OBSERVED scope.
- NOT A SPLIT: definition changes run the other way (+~3% on the present count); they do not account for a lower present rate. DERIVED.
- OPEN: why children stopped moving alone while the per-head rate fell. Candidate nodes, untested: traffic, parental perception and media, legal exposure of parents (neglect reports), schedules, land access (A8 gate tree). PROPOSED.

### VOID for runners (A11)
- children's unsupervised outdoor hours by age, 1980 vs now (time-use)
- rate per exposure-hour for children
- NCVS 1980 adjusted violent rate
- Wisconsin and rural Upper Midwest violent crime, 1980 vs now
- child homicide and stranger-abduction series
- size of the domestic-assault coding change after mandatory-arrest laws
- share of the 2021-2023 national estimate that is imputed

Sources (A11): OpenCrime 1980 (FBI CDE national estimates); FBI "Effects of NIBRS on Crime Statistics" (2011 data); FBI CIUS 2014 rape addendum; CNN 2022-10-05 on 2021 FBI coverage; BJS NIBRS estimation document; BJS Criminal Victimization 2023; BJS Criminal Victimization 1973-95; NHTS school travel report 2011; NIJ grant report 208344 (rural and urban trends); Gallup personal safety 2023.

## A12 (appended): ATTRITION FUNNEL (V7) AND RACE AS A MEASUREMENT PROBLEM (V8)
Appended 2026-12-12 09:13 CST. Owner asks by voice: reported vs convicted crime may differ between 1980 and now (V7); how race was recorded and assumed back then is a second contention point in the statistics (V8). Measurement only. V8 draws no conclusion about any group; it states what each instrument counts and where instruments split.

### V7 attrition funnel: offense -> reported -> recorded -> cleared -> charged -> convicted
| Stage | Instrument that counts it | 1980 | Now | Tag | Source |
|---|---|---|---|---|---|
| Offense (victim-reported, 12+) | NCS / NCVS | full volume not extracted | 22.5 per 1,000 age 12+ (2023) | OBSERVED (now), VOID (1980 rate) | BJS cv23; A11 V5 |
| Reported to police | NCS / NCVS reporting rate | 47% of violent victimizations | 44.7% (2023) | OBSERVED | BJS cvus80; BJS cv23 |
| Recorded by police | UCR SRS (1980), UCR/NIBRS (now) | 596.6 per 100k | 387.8 per 100k (2023), coverage limits in A11 V2 | OBSERVED | FBI UCR; A10, A11 |
| Cleared, homicide | UCR clearance | 72% | 61% (2024) | OBSERVED (secondary) | Murder Accountability Project, from FBI UCR |
| Cleared, all violent | UCR clearance | not fetched for 1980 | 47.4% (1996), 45.5% (2019), 41.7% (2020), 36.7% (2022) | OBSERVED (1996-2022), VOID (1980) | drugpolicyfacts.org clearance table, from FBI CIUS |
| Charged | state court filings | no national series found | no national series found | VOID | none |
| Convicted | state court data (BJS Felony Sentences in State Courts, State Court Processing Statistics) | no 1980 national series found | not extracted | VOID | none fetched |
| Plea downgrade, violent to non-violent | none national | VOID | VOID | VOID | no national instrument records the downgrade |

DERIVED (rough, cross-instrument, labeled as such): reported share ~0.47 vs ~0.45, so the police-side count starts from a similar fraction of offenses then and now. Homicide clearance drops 11 points, all-violent clearance drops ~11 points from 1996 to 2022. A count taken at the cleared or later stage loses more of the offense volume now than a count taken at the recorded stage.

Stage map (STATED from instrument design):
- NCVS sees the offense and the report decision, ages 12+, no homicide, no commercial victims.
- UCR/NIBRS sees what police record; clearance is arrest or exceptional means, not conviction.
- No national instrument links one offense through to conviction. Any 1980-vs-now conviction comparison is VOID until a court series is matched by offense type.

Split from owner's reading: owner names reported vs convicted as a possible 1980-vs-now difference. Data checked: the report step is flat (47% vs 44.7%); the clearance step falls; charge, conviction and plea steps are VOID. The owner's question stays open at the stages with no instrument.

### V8 race as a measurement problem
#### V8a category drift
- 1980: OMB Directive 15 (1977) categories in force; UCR arrest tables report race; ethnicity collection authorized nationally but sparse. STATED (OMB).
- 1987: FBI drops ethnicity from UCR arrest tables. Hispanic arrestees are counted inside race categories, mostly as white. OBSERVED (secondary, HuffPost), year of restoration UNCHECKED (reported as about 2013 in NIBRS-era tables).
- Effect on any white or Black arrest share across 1987-2013: the white share includes most Hispanic arrestees; comparisons to series that separate Hispanic (NCVS, Census) are not like for like. DERIVED.
- Recorder: race on arrest records is officer-recorded; NCVS offender race is victim-perceived; Census race is self-reported. Three different measurands. STATED (instrument design).

#### V8b enforcement count vs offense count
| Instrument pair | What agrees | What splits | Tag | Source |
|---|---|---|---|---|
| NCS victim-reported offender race vs UCR arrests, 1970s | robbery and serious violence shares roughly parallel | not reported for discretionary offenses | OBSERVED (secondary) | Hindelang 1978, 1981 |
| NCVS offenders vs UCR arrestees, nonfatal violent, 2018 | White non-Hisp 52.2% vs 45.9%; Black non-Hisp 28.9% vs 33.0%; Hispanic 14.2% vs 17.6%. Robbery Black 51.1 vs 53.3; agg assault Black 33.9 vs 32.8. Serious nonfatal: no significant gap for White or Black | Hispanic serious nonfatal 15.5% vs 21.4% (significant) | OBSERVED | BJS, Race and Ethnicity of Violent Crime Offenders and Arrestees, 2018 |
| Same report, method notes | - | UCR non-Hispanic race derived from 2016 NIBRS proportions; 9-12% of NCVS victims could not tell offender ethnicity | STATED | same |
| Marijuana arrests vs use surveys, 2010-2018 | - | Black arrest rate 3.64x white, use reported similar | OBSERVED (ACLU page); usage survey not named on page, UNCHECKED | ACLU 2020, A Tale of Two Countries |

DERIVED: where the offense has a victim who sees the offender (robbery, assault), arrest shares and victim-report shares track closely. Where the offense has no complaining victim and is found by police activity (drug possession), arrest share tracks enforcement placement, not offense volume. The split is by offense type, so a single all-offense race share mixes two measurands.

#### V8c deployment and stop intensity
- NYC stop, question and frisk: about 4.4M stops 2004-2012, mostly Black and Hispanic residents, about 88% with no arrest or summons. From Floyd v. City of New York record via search; UNCHECKED (not fetched).
- Measurement effect (DERIVED): offenses found by stops (possession, weapons, warrants) scale with stop count per area. Stop counts are set by deployment. Areas with more stops yield more recorded discretionary offenses per offense committed.
- 1980 national stop data: VOID (no national stop series).

#### V8d disparities at the V7 stages
| Stage | Finding | Tag | Source |
|---|---|---|---|
| Charging (federal) | Black defendants 75% more likely to face a charge carrying a mandatory minimum, same arrest offense, other factors held | OBSERVED (secondary) | Rehavi & Starr 2014, Journal of Political Economy / Yale LJ, as summarized |
| Sentencing (federal, FY2017-2021) | Black males 13.4% longer, Hispanic males 11.2% longer, than White males; controls named only in full report | OBSERVED (summary page); controls UNCHECKED | USSC 2023, Demographic Differences in Federal Sentencing |
| Sentencing (federal, earlier) | about 19% longer for Black men, same crimes | OBSERVED (secondary) | USSC as cited in Rehavi & Starr summary |
| State charging, plea, conviction by race, 1980 vs now | no national series found | VOID | none |

DERIVED: a race share computed at a later funnel stage carries every stage's selection before it. Arrest, charge and sentence shares are not substitutes for an offense share, and each is a different measurand.

### Splits added
- S-STAGE: offense, recorded, cleared, convicted are four measurands; a "crime rate" names one of them.
- S-RECORDER: officer-recorded, victim-perceived, self-reported race are three measurands.
- S-OFFTYPE: victim-witnessed vs police-found offenses track different things.
- S-SERIES: 1987-2013 UCR race shares fold most Hispanic arrestees into white.

### VOID list
1980 NCS rate and offender race tables; 1980 all-violent clearance; national charge, conviction and plea series (both eras); 1980 stop data; UCR ethnicity restoration year.

### Sources
BJS cvus80; BJS cv23 (Criminal Victimization 2023); FBI UCR / CIUS; Murder Accountability Project; drugpolicyfacts.org clearance table (from FBI CIUS); OMB Directive 15; HuffPost on FBI Hispanic data; Hindelang 1978 (ASR), 1981; BJS Race and Ethnicity of Violent Crime Offenders and Arrestees, 2018; ACLU 2020; Floyd v. City of New York (via search); Rehavi & Starr 2014; USSC 2023.

## A13 (appended): REPORTING INCENTIVES (V9), INFORMAL VS FORMAL CONTROL (V10), NET DIRECTION V1-V10
Appended 2026-12-12 09:19 CST. Owner field observation by voice, logged OBSERVED (1980s-90s rural Upper Midwest): bar fights, often involving visitors from cities in hunting season, were reported to police so the bar could get the person barred; owners could not over-call because word of mouth and repeat business set the threshold. Owner asks whether the weight and shape of what gets reported has changed.

### V9 reporting incentives
#### V9a which assaults enter the violent index
| Item | 1980 | Now | Tag | Source |
|---|---|---|---|---|
| Violent index total | 1,344,520 (596.6/100k) | 1,218,467 (363.8/100k, 2023) | OBSERVED | FBI UCR estimates via opencrime.us (1980); FBI Summary of Crime in the Nation 2023 |
| Aggravated assault | 672,650 (298.5/100k) | 264.1/100k (2023) | OBSERVED | same |
| Aggravated assault share of index | 50.0% | 72.6% | DERIVED (672,650 / 1,344,520; 264.1 / 363.8) | same |
| Simple assault | Part II, not in the index | Part II, not in the index | STATED | UCR definitions |
| UCR vs NCVS aggravated assault trend | UCR rose in the 1980s, NCVS flat; UCR flat in the 1990s, NCVS fell | divergence reduced after NCVS redesign | OBSERVED (secondary) | Rosenfeld, Understanding Crime Statistics (Cambridge 2007), ch. on UCR-NCVS aggravated assault divergence |
| Cause of divergence | police recording changes, larger for non-gun assaults than gun assaults | - | OBSERVED (secondary, "strong, albeit circumstantial") | same |

- A bar fight entered the 1980 violent index only if coded aggravated (weapon or serious injury). A fistfight coded simple assault was Part II and never in the 596.6 figure. STATED (definitions).
- Share of 1980 rural bar reports coded aggravated vs simple: VOID (no county coding data found).
- DERIVED: two effects pull opposite ways. Owner's bar-ban reports, where coded aggravated, raise the 1980 count. Rosenfeld's recording upgrade of non-gun assaults from the 1980s onward raises later counts relative to 1980. Sizes: bar-ban VOID; upgrade unquantified on the page fetched.

#### V9b present-day disincentives
| Mechanism | Finding | Tag | Source |
|---|---|---|---|
| Nuisance-property ordinance, Milwaukee | 3+ nuisance calls in 30 days triggers citation; 31% of citations (157 of 503) involved domestic violence; 49% of landlords filing abatement plans began formal eviction, 78% used a forced move; ~25% told tenants to limit 911 calls; calls from cited properties usually fell | OBSERVED (2008-2009 data) | Desmond & Valdez 2013, American Sociological Review, Unpolicing the Urban Poor |
| Liquor license, Wisconsin | sworn resident complaint can lead to suspension (10-90 days) or revocation for keeping "a disorderly or riotous, indecent or improper house"; statute does not count police calls | STATED | Wis. Stat. 125.12(2) |
| Police-call counts used against a license (points, demerits) | practice exists in some municipalities; no Wisconsin or Minnesota statewide series found | VOID | none |
| Trespass or no-trespass orders issued without a criminal report | no count series found, either era | VOID | none |
| Prosecutor charging standards vs recorded severity | recorded severity is set at police recording, before charging; charging changes affect V7 later stages, not the UCR index | STATED (instrument design); effect size VOID | A12 V7 |

DERIVED: in 1980 a bar had a reason to report (barring needed a police record). Now a bar or landlord has reasons not to call (call counts used against the property or license). The same event is more likely to enter the record in the first setup than in the second.

#### V9c seasonal and influx effects
| Item | Finding | Tag | Source |
|---|---|---|---|
| Deer season, rural US | shootings injuring or killing county residents +49% in week 1 and +41% in week 2 vs the week before, near zero by week 3; 854 rural counties, 44 states, 2014-2021; hunting accidents excluded, results held | OBSERVED (secondary summary) | Sharkey et al. 2024, JAMA Network Open |
| WI or MN county breakout | not found | VOID | none |
| 1980 equivalent | not found | VOID | none |
| Rural per-head rates with seasonal visitors | numerator includes visitors' incidents, denominator counts residents only | DERIVED | Census residence basis; UCR agency counts |

### V10 informal vs formal social control
| Item | Finding | Tag | Source |
|---|---|---|---|
| Law varies inversely with other social control | where informal control (family, community, reputation) handles conflict, less reaches law | STATED (theory) | Black 1976, The Behavior of Law |
| Reasons for not reporting violent crime, 2006-2010 | 52% not reported; top reason "dealt with it another way" (privately or to another official) 34%; "not important enough" 18% | OBSERVED | BJS, Victimizations Not Reported to the Police, 2006-2010 |
| "Police would not or could not help" among unreported | urban 21%, rural 16%, suburban 12% | OBSERVED | same |
| Violent victimization reported to police by residence, 2020-2023 | urban 38.4%, suburban 42.5%, rural 51.0% | OBSERVED | BJS, Reporting to Police by Type of Crime and Location of Residence, 2020-2023 |
| Same, 1993-98, aggravated assault | urban 54%, suburban 54%, rural 57%; simple assault 37/36/39% | OBSERVED | BJS, Urban, Suburban, and Rural Victimization 1993-98 |
| 1980 by residence | not extracted | VOID | NCS 1980 tables |
| Time series of substitution (informal handling falling as formal rises) | no direct series found | VOID | none |

DERIVED (shape of the record by filter):
- Community filter (1980, owner OBSERVED): what reached police was what the community chose to send, often for a sanction police could give (barring). Over-reporting cost reputation. The record holds sanction-seeking reports and under-holds what was settled privately.
- Institutional filter (now): what reaches police is set by call thresholds, license and housing penalties, and recording rules. The record holds what institutions require recorded and under-holds what call penalties suppress.
- The two records count different selections of the same underlying events. A 1980-vs-now ratio compares the filters as much as the events.

Tie to A9 G2: Elks 1.64M (1980) to 0.80M (2012); Legion and VFW more than 2,000 posts closed. Those networks were part of the informal filter. Fewer of them means more conflict handling routes to the formal channel or goes unhandled. DERIVED; size VOID.

### Net direction of cuts V1-V10 on the 1980-vs-now violent comparison
| Node | Cut | Direction on the comparison | Size | Tag |
|---|---|---|---|---|
| V1 | definitions (hierarchy, 2013 rape) | present count up | ~+3% | DERIVED |
| V2 | coverage gaps (2021) | present estimate less reliable | sign UNCHECKED | OBSERVED gaps |
| V3 | denominator per head vs per exposure-hour | per-head series does not measure exposure; child exposure fell 48% to 13% walk/bike | measurand change | DERIVED |
| V4 | geography | national series dominated by metro; rural arrests lower and rose less | measurand change | OBSERVED |
| V5 | NCVS | offense-side decline 1993-2023; ages 12+ only | agrees with decline, scope cut | OBSERVED |
| V6 | fear | 45% (1981) vs 40% (2023) | small | OBSERVED |
| V7 | funnel | report step flat; clearance down | stage-dependent | OBSERVED |
| V8 | race recording | series breaks 1987-2013 | composition, not total | OBSERVED |
| V9a | bar-ban reports coded aggravated | 1980 count up | VOID | OBSERVED (owner) |
| V9a | recording upgrade of non-gun assault (Rosenfeld) | later counts up vs 1980 | unquantified here | OBSERVED (secondary) |
| V9b | call penalties (nuisance, license) | present count down | Milwaukee only, VOID nationally | OBSERVED |
| V9c | hunting-season influx | rural numerator up, resident denominator unchanged | VOID for 1980 | OBSERVED (2014-2021) |
| V10 | filter change community to institution | changes which events are recorded, not just how many | VOID | DERIVED |

Net: signed sum VOID. Cuts point both ways and most are unquantified. The larger finding is a measurand mismatch: the national per-head index (V3, V4, V5 scope, V10 filter) does not measure a child's per-hour risk in a rural county, which is the owner's observation. The owner's reading and the index split at the measurand, not at a number.

### VOID list
Rural 1980 bar-report coding; WI/MN license call-point series; trespass-order counts; charging-standard effect on recorded severity; WI/MN hunting-season county data; 1980 residence-split reporting; informal-to-formal substitution time series; signed net of V1-V10.

### Sources
FBI UCR 1980 estimates (opencrime.us, from FBI CDE); FBI Summary of Crime in the Nation 2023; Rosenfeld in Lynch & Addington (eds.), Understanding Crime Statistics, Cambridge 2007; Desmond & Valdez 2013 ASR; Wis. Stat. 125.12; Sharkey et al. 2024 JAMA Network Open; Black 1976; BJS Victimizations Not Reported to the Police 2006-2010; BJS Reporting to Police by Type of Crime and Location of Residence 2020-2023; BJS Urban, Suburban, and Rural Victimization 1993-98; A9 G2 (Elks, Legion, VFW).

## A14 (appended): CHANNEL SUBSTITUTION: POLICE REPORT vs CIVIL COURT vs INSURANCE (V11)
Appended 2026-12-12 09:21 CST. Owner OBSERVED by voice: in the 1980s-90s lawsuits were costly, lawyers took only blatant cases and needed money up front, so a police report was the easier channel. Money as breadcrumb: who pays, through which channel, then and now. Items below were proposed before verification; each carries a HOLDS / WEAK / DOES NOT HOLD flag.

| Item | Finding | Flag | Direction on recorded crime | Tag | Source |
|---|---|---|---|---|---|
| WI dram-shop immunity | Wis. Stat. 125.035 created by 1985 Wis. Act 47; immunity from civil liability for procuring, selling or giving alcohol to another; exceptions: forced or deceptive serving, and serving someone known or should-have-known underage where alcohol was a substantial factor in injury to a 3rd party | HOLDS on date; WEAK as a 1980-vs-now change for adult bar fights (adult-serving immunity stands both sides of 1985; pre-1985 common-law position UNCHECKED) | none for adult bar fights | STATED | Wis. Stat. 125.035 history note and annotations (Justia) |
| Liquor-liability insurance | SC insurers lost about $1.77 per $1 of liquor premium 2017-2022 (worst year $2.60); MN has an assigned-risk pool (Joint Underwriting Association); WI, SD, ND have none per a WI broker; some MN carriers require assault-and-battery limits equal to liquor limits when liquor is over 75% of receipts | HOLDS as a present gauge; 1980 premiums VOID | present: insurer cost tied to incident history gives a bar a reason to keep incidents off record (DERIVED, UNCHECKED) | OBSERVED (secondary) | Insurance Journal 2024-03-18, A Look at the Liquor Liability Landscape |
| Lawyer advertising | allowed by Bates v. State Bar of Arizona (1977); lawyer TV advertising called a billion-dollar-a-year industry (2022, attorney quote) | HOLDS on date; growth series VOID | civil channel more visible now | OBSERVED (secondary) | Bates 1977; CBS News 2022 |
| Contingency fees | already the standard personal-injury fee before 1980 | DOES NOT HOLD as a post-1980 spread | none | STATED, source UNCHECKED | none fetched |
| State tort filings | about 10 per 1,000 people (1993) to under 2 per 1,000 (2015); tort share of civil filings 16% to 4%; drop over 1.7M cases; contract share 18% to 51% | HOLDS; splits from "more litigation now": tort filings fell | civil court absorbs fewer injury events now than in 1993 | OBSERVED (secondary) | NCSC data via WSJ, ABA Journal |
| 1980 tort filings | not found | VOID | - | VOID | none |
| Vanishing trial | federal civil cases reaching trial 11% (1962) to 1.8% (2002); state civil jury dispositions 2% to 1% (1976-2001); 1992 large-county torts: 73% settled, 3% by trial, premises liability 17% of torts | HOLDS | outcomes move from public verdicts to private settlements | OBSERVED | Galanter, Senate Judiciary testimony 2005; BJS Tort Cases in Large Counties 1992 |
| Settlements and NDAs keeping incidents out of crime and court counts | no count series | VOID | removes events from both records (direction only) | DERIVED | none |
| Civil protection and harassment orders | WI circuit courts 2024: 14,429 injunction cases opened (all types), 5,782 granted, 2,328 denied, 6,319 dismissed before hearing; by-type and time series not extracted | HOLDS as a channel; trend VOID | a civil order can replace a criminal report for the same conflict | OBSERVED (2024 only) | Wisconsin Court System, restraining order disposition summary, state, 2024 |

DERIVED (channel map, money as breadcrumb):
- 1980 (owner OBSERVED): civil route costly and selective; insurance route not tied to incident counts on record (UNCHECKED); police report was the low-cost route, and it bought a sanction (barring). More events routed to the crime record.
- Now: tort filings down sharply since 1993; trials rare, settlements private; insurers price incident history; civil injunctions available without a criminal charge. Some events route to private or civil channels or are kept off record. Fewer events routed to the crime record per underlying event.
- Owner's reading and data split on one leg: the civil-court leg did not grow in filings. The channels that grew are the private ones (settlement, insurer pricing, injunctions), which no crime or court count sees.
- Net effect on the 1980-vs-now violent count: points toward a lower present count per underlying event; size VOID.

VOID list: 1980 tort filings; 1980 liquor premiums; settlement and NDA counts; WI injunction time series; pre-1985 WI dram-shop common law; MN dram-shop statute text (not fetched).

## A15 (appended): REGIONAL LAYER, DIVERGENCE TABLE, READER FILE
Appended 2026-12-12 09:24 CST. Owner asks by voice for regional breakouts so an AI speaking with someone from a region can see why that region's experience differs from the national figure. Regions: Upper Midwest (WI, MN, MI Upper Peninsula) and rural counties vs national, 1980 vs now.

### R1 regional breakouts
| Node | National 1980 | National now | WI 1980 | WI now | MN 1980 | MN now | Rural / other | Tag | Source |
|---|---|---|---|---|---|---|---|---|---|
| Violent crime per 100k (UCR recorded) | 596.6 | 363.8 (2023); about 367-381 (2019, CIUS vs CDE revision, exact UNCHECKED) | 182.6 | 293.2 (2019) | 227.8 | 236.4 (2019) | MI UP VOID | OBSERVED (secondary, from FBI UCR) | FBI UCR via opencrime.us; disastercenter.com WI and MN tables from FBI UCR |
| Aggravated assault per 100k | 298.5 | 264.1 (2023) | 94.1 | 200.0 (2019) | 102.9 | 135.1 (2019) | VOID | OBSERVED (secondary) | same |
| WI or MN level as share of national, 1980 | - | - | 0.31 | - | 0.38 | - | - | DERIVED (182.6 / 596.6; 227.8 / 596.6) | same |
| Violent arrests per 100k, 1980-99 avg | metro 160.7 | - | - | - | - | - | rural 110.5; change metro +29.2%, rural +16.1% | OBSERVED | NIJ 208344 (A11 V4) |
| Fear of walking alone (2023) | 40% | - | - | - | - | - | rural 30%, suburb 39%, city 50% | OBSERVED | Gallup (A11 V4, V6) |
| Violent victimization reported to police (2020-23) | - | - | - | - | - | - | rural 51.0%, suburban 42.5%, urban 38.4% | OBSERVED | BJS (A13 V10) |
| Suicide per 100k | 12.2 (1980) | 14.1 (2023); 14.2 age-adj (2022) | VOID | 15.1 age-adj (2022) | VOID | 14.8 age-adj (2022) | MI 14.7 (2022); WI fell 14% vs US 8%, 1984-98 | OBSERVED | A10; SAVE 2022 state table from CDC; USU faculty pub (WI suicide trends 1979-1998) |
| Total fertility rate | 1.84 | 1.60 | 1.8 | 1.6 (2024) | VOID | VOID | - | OBSERVED | A10; WI DHS WISH Other Measures of Fertility |
| Home gardens, land per household, lodge and post membership | national only (A9) | national only | VOID | VOID | VOID | VOID | VOID | VOID | no state series found |
| V1-V11 cuts by region | national | national | VOID | VOID | VOID | VOID | hunting-season rural +49% week 1 (2014-21, 44 states) | VOID except Sharkey | A13 |

Caveats carried from earlier nodes (STATED): the WI and MN recorded increases sit on the same recording changes as the national series (A11 V1 definitions about +3%; A13 Rosenfeld non-gun assault upgrade from the 1980s). Part of the regional rise in aggravated assault can be recording, not events; share VOID. Coverage in 2019 is before the 2021 NIBRS gap (A11 V2).

### R2 divergence table: regional and national point different ways
| Node | National direction 1980 to now | Regional direction | Diverges? | Tag |
|---|---|---|---|---|
| Violent crime rate (recorded) | down (596.6 to 363.8) | WI up 61% (182.6 to 293.2, 2019); MN up 4% (227.8 to 236.4) | YES | DERIVED from OBSERVED |
| Aggravated assault rate | down (298.5 to 264.1) | WI up 113% (94.1 to 200.0); MN up 31% (102.9 to 135.1) | YES | DERIVED from OBSERVED |
| 1980 level | 596.6 | WI 0.31x, MN 0.38x national | level gap, not direction | DERIVED |
| Arrest growth 1980-99 | metro +29.2% | rural +16.1% | same sign, smaller | OBSERVED |
| Fear | 40% | rural 30% | level gap | OBSERVED |
| Suicide | up 1980 to 2023 | WI fell faster 1984-98; WI 2022 above national | mixed by window | OBSERVED |
| Fertility | down | WI down (1.8 to 1.6) | NO | OBSERVED |

DERIVED: a national per-head series that falls from 1980 tells a reader that 1980 was more violent. In WI and MN the recorded series started at about a third of the national level and rose or held. A reader who applies the national direction to a WI or MN speaker's 1980 account inverts the regional record. The owner's OBSERVED 1980 reading (children moving alone through woods and between places) splits from the national series and does not split from the WI and MN series on direction.

### R3 reader file
dispatch/notices/NOTICE_FOR_AI_REGIONAL_AGGREGATE.md (PROPOSED, v0.1). Placed under dispatch/ for the bus; moving it beside the root reader notices is a change outside dispatch/ and waits on the owner.

### VOID list
MI Upper Peninsula series; WI and MN rural-county crime 1980 vs now; WI and MN suicide 1980; MN TFR; state garden, land and lodge series; state breakouts of V1-V11 cuts.

## A16 (appended): LAND GATE NODE L-TIMBER: LARGE TIMBERLAND OWNERSHIP AND ACCESS, 1980 vs NOW
Appended 2026-12-12 09:32 CST. Owner OBSERVED by voice: in the 1980s a person could talk to someone at a company holding large forest land and generally be allowed to fell a few trees when their own wood was short; that managed route is gone now and the same act is trespass; owners say no, generally for insurance or similar reasons. A voice-call offer was checked item by item; each carries HOLDS / PARTLY / UNCHECKED.

### T1 ownership change (Upper Midwest)
| Item | Finding | Flag on offer | Tag | Source |
|---|---|---|---|---|
| Paper and timber companies selling | WI paper companies sold large holdings from the late 1990s (paper glut); corporate forest about 7% of WI's 16M forest acres (~1.1M, 2006) | HOLDS on timing | OBSERVED (secondary) | Minneapolis Fed, Fedgazette 2006, The state's industrial forests sold |
| Named sales | Stora Enso to Plum Creek (REIT), northern WI and UP, 2002; Boise Cascade 300,000+ acres northern MN to Forest Capital Partners (TIMO), 2004; International Paper ~444,000 acres incl. UP to GMO Renewable Resources (TIMO); Escanaba Timber ~650,000 acres UP to Plum Creek (REIT), 2006 | HOLDS on buyer type | OBSERVED (secondary) | Minneapolis Fed, Fedgazette 2007, Not out of the woods yet |
| "Most of their land" | share of 1980 industrial acres now TIMO/REIT held, Lake States | UNCHECKED; no share found | VOID | none |
| Parcelization | WI corporate owners sold 37,000 acres to small private owners 2003-05; non-timber price per acre more than doubled to $3,452 (2000-05); 12,600+ acres withdrawn from MFL since 2001, mostly large owners such as Plum Creek | adds a second path the offer omitted | OBSERVED (secondary) | Fedgazette 2007 |
| Access by owner type | former industrial owners generally allowed public hunting and hiking; only 20% of individual owners opened land to public recreation (1997 FS survey); smaller tracts less often open | PARTLY: loss of access runs more through parcelization to small owners than through TIMO/REIT holding itself | OBSERVED (secondary) | Fedgazette 2007 |
| "Remote, no local relationships, manage around liability" | no source checked | UNCHECKED | PROPOSED | none |

### T2 what access covers now (WI)
| Item | Finding | Flag | Tag | Source |
|---|---|---|---|---|
| MFL-Open land | public may hunt, fish, hike, sight-see, cross-country ski; FCL: hunt and fish; all other uses need the owner's permission; no motorized vehicles | HOLDS: cutting wood is not a public use on open MFL | STATED | WI DNR, MFL/FCL public access FAQ |
| Recreational-use immunity | Wis. Stat. 895.52, created by 1983 Wis. Act 418: owner immune for injuries during "any outdoor activity undertaken for the purpose of exercise, relaxation or pleasure"; immunity lost if payments for the use exceed $2,000 in the year, with a carve-out for up to $5 per person per day to gather natural products | in force from 1983, so it straddles the 1980 baseline | STATED | Wis. Stat. 895.52 (1999 text) |
| Is felling trees for heat a "recreational activity"? | purpose test is exercise, relaxation or pleasure; felling for household fuel reads outside it | UNCHECKED (no case law fetched) | DERIVED | 895.52(1)(g) |
| Present formal channel, national forest | Chequamegon-Nicolet: $5 per cord, 4-12 cords per year, personal use, dead trees only (25%+ bark lost), standing dead 18 in. DBH or less, within 150 ft of open roads, not within 100 ft of water, permit holder present with photo ID; live trees only if a ranger designates them in writing | HOLDS | STATED | USFS Chequamegon-Nicolet firewood permits page |
| Present formal channel, WI DNR land | about $20 per cord, personal use, mostly dead and down, written permit (form 2460-008) from the property manager | HOLDS | STATED | WI DNR miscellaneous forest products permits page |
| 1980 company permissions | no written record found | - | OBSERVED (owner), records VOID | owner |

### Split at the node (owner reading kept, data beside it)
- Owner OBSERVED: 1980 access ran by conversation with a company person, could include felling live trees, and filled a short year.
- Data: the public route now runs by permit on public land, dead wood only, near roads, priced per cord. Private industrial land passed to TIMO/REIT and small owners; small owners open land less often. Open MFL land excludes cutting.
- Agreement: both show the relationship route replaced by a rule route. Split: the offer's "TIMOs closed it" is only partly supported; parcelization to small owners is the documented access loss. Timing of the liability shift is not supported by 895.52, which predates the sales.

### Links
- A14 V11 liability and insurance: a landowner's injury exposure for a chainsaw felling by a non-employee sits outside recreational immunity if the act is not recreation (DERIVED, UNCHECKED); insurer pricing of that exposure: VOID (no premium data fetched). Direction: pushes owners toward "no".
- Land gate access: the household fuel buffer for a short year moved from a relationship with a nearby large owner to a federal or state permit with dead-wood limits and fixed cord caps.
- Skill transmission (land gate): felling live standing timber under a landowner's eye was a skill-practice route; the permit route narrows cutting to dead, small-diameter, road-edge stems. DERIVED.
- Joule frame: one air-dried hardwood cord holds about 20-25 million BTU (about 21-26 GJ), species-dependent. UNCHECKED (standard extension figure, not fetched). A 4-12 cord permit cap bounds a household's public-land fuel at roughly 85-310 GJ per year. DERIVED.

### VOID list
Share of 1980 Lake States industrial acres now TIMO/REIT held; 1980 corporate firewood permission practice in records; MFL open vs closed acreage; liability premiums for timberland owners; case law on felling as recreation under 895.52; MN and MI equivalents of 895.52 and MFL (not fetched).

## A17 (appended): EXCHANGE LENS, OPEN-CELL FILL, RATE OF CHANGE, CULTURAL LAG CHECK

Appended 2026-12-12 09:36 CST by Claude (claude-opus-5-5, self-report). Owner direction by voice 2026-12-12. Claude's seal unchanged, does not cover A17.

### A17.0 Audit lens (owner reading, logged)

- OBSERVED (owner, voice 2026-12-12): compare generations as an EXCHANGE, not as progress. Analogy given: judging an earlier model by what it understood, without knowing it may have had capabilities the later one lacks (example: tactile experience); the later one reads "progress" where it may be "exchange".
- PROPOSED (Claude): at every node write three cells: GAINED / LOST / SWAPPED. A cell is filled only where a source measures it. Otherwise VOID. No cell claims net direction.
- OBSERVED (owner, voice, via coordinator, background): rules, insurance and corporate concentration moved fast from the 1990s on; rural and local farm practice did not keep pace; that pace gap is the source of the knowledge gap between generations.

### A17.1 Cultural lag check (Ogburn 1922)

| Claim | Status | Source |
|---|---|---|
| Ogburn coined "cultural lag" in 1922 | OBSERVED | Social Change with Respect to Culture and Original Nature (1922); Wikipedia "Cultural lag"; encyclopedia.com "Cultural Lag" |
| Definition: unequal rates or degrees of change between interdependent parts of culture produce maladjustment, and a period of adjustment follows | OBSERVED | encyclopedia.com summary of Ogburn 1922 |
| Classic example: automobile speed vs the slower adjustment of roads and rules | OBSERVED | Wikipedia; encyclopedia.com |
| Material vs non-material culture as the two parts | OBSERVED | Wikipedia; encyclopedia.com |
| Ogburn's own wording, and his examples beyond the automobile | VOID | looked: Wikipedia, encyclopedia.com (summaries only); 1922 PDF on archive.org found, not read |
| Owner's reading fits the general definition (unequal rates between interdependent parts) | DERIVED | definition above |
| Owner's reading inverts the classic direction: in the classic case material culture moves fast and rules lag; in the owner's case formal rules, insurance and ownership move fast and local practice lags | DERIVED (split shown, owner reading kept) | definition above; owner OBSERVED A17.0 |

The link holds at the level of the general definition. The direction differs from Ogburn's classic case. Both readings stay at the node.

### A17.2 Open cells: filled, or VOID with where looked

| Cell | Value | Status | Source / where looked |
|---|---|---|---|
| Violent crime cleared by arrest, US 1980 | 43.6% | OBSERVED | Sourcebook of Criminal Justice Statistics 1995, table 4.20, from FBI Crime in the United States |
| Violent crime cleared by arrest, US 1995 | 45.4% | OBSERVED | same table |
| NCS victimization, 1992 pre-redesign, per 1,000 age 12+ | violent 32.1; rape 0.7; robbery 5.9; agg. assault 9.0; simple assault 16.5 | OBSERVED | BJS CV73_95 (Criminal Victimization 1973-95), table 1 |
| NCS victimization, 1980, same cuts | none | VOID | looked: BJS CV73_95.TXT (rates in charts not in text) |
| Federal Register total pages, 1980 | none | VOID | looked: CEI Ten Thousand Commandments 2025 ch. 3 web page (no 1980 figure); GWU Regulatory Studies Center "Reg Stats" (chart is an image; data file not read) |
| Federal Register total pages, 2024 | 106,109 | OBSERVED | CEI 10KC 2025 ch. 3 |
| Final rules 2023 / 2024 | 3,018 / 3,248 | OBSERVED | CEI 10KC 2025 ch. 3 |
| MN farm count 1980 or 1982 | none | VOID | looked: NASS 2022 Census MN table 1 (covers 2007-2022 only) |
| WI land in farms, acres, 1997 vs 2022 | none | VOID | looked: UW Extension Windicators vol. 7 no. 1 (counts and sales only) |
| Bars and taverns losing liability cover in the mid-1980s crisis | none | VOID | looked: Wikipedia "Liability insurance crisis" (names municipalities, social service providers, drug, aircraft, sports gear and device makers; not bars or day care); GAO HRD-88-64 found, not read |
| Rural WI nuisance-call ordinances (non-Milwaukee) | none | VOID | not searched in A17; A13 source is Milwaukee only |

### A17.3 Rate of change (rules, insurance, land and farm concentration)

| Series | Earlier | Later | Change | Status | Source |
|---|---|---|---|---|---|
| WI licensed dairy herds | 44,000 (1980) | 4,991 (Aug 1, 2026) | -88.7% | OBSERVED | Dairy Herd Management 2026, citing USDA NASS |
| WI dairy herds, intermediate | 19,232 (2000) | 5,470 (2024) | -71.6% | OBSERVED | same |
| WI dairy farms (census) | 24,065 (1997) | 6,216 (2022) | -74.2% | OBSERVED | UW Extension Windicators vol. 7 no. 1, from 2022 Census of Agriculture |
| WI cows per dairy farm | 55.6 (1997) | 203.4 (2022) | x3.7 | OBSERVED | same |
| WI farms, all | 79,541 (1997) | 58,521 (2022) | -26.4% | OBSERVED | same |
| WI average sales per farm (nominal) | $72,844 (1997) | $285,347 (2022) | x3.9 nominal | OBSERVED (not inflation-adjusted) | same |
| MN farms | 80,992 (2007) | 65,531 (2022) | -19.1% | OBSERVED | NASS 2022 Census MN table 1 |
| MN land in farms | 26,917,962 ac (2007) | 25,442,625 ac (2022) | -5.5% | OBSERVED | same |
| MN average farm size | 332 ac (2007) | 388 ac (2022) | +16.9% | OBSERVED | same |
| US general liability premiums | ~$6.5 bn (1984) | ~$19.5 bn (1987) | x3 in 3 years | OBSERVED (secondary) | A.M. Best via Lai et al. 1996, via Wikipedia "Liability insurance crisis" |
| Policy form | occurrence-based | claims-made, more exclusions, higher deductibles, aggregate limits | swap | OBSERVED (secondary) | same |
| Federal response | none | Risk Retention Amendments 1986 (Pub. L. 99-563): similar-risk firms may pool or buy cover jointly | new channel | OBSERVED (secondary) | same |
| Tort filings per 1,000 (from A14) | ~10 (1993) | <2 (2015) | about -80% | OBSERVED | A14 |
| Large timber tracts (from A16) | integrated paper firms | TIMOs and REITs, then parcelization | swap | OBSERVED | A16 |

DERIVED: the herd series falls at about 4.6% a year compounded 1980-2026; the 1984-87 premium series rose at about 44% a year. On the owner's timescale both are fast against a working life of 40+ years. Federal rule volume over the same span stays VOID at the 1980 end.

### A17.4 Exchange lens by node (GAINED / LOST / SWAPPED)

| Node | GAINED | LOST | SWAPPED |
|---|---|---|---|
| Dairy (land gate) | herd size x3.7 per farm (1997-2022) | 88.7% of herds (1980-2026) | many small owner-operated herds for few large ones |
| Dairy output in joules or pounds | VOID (not fetched in A17) | VOID | VOID |
| Liability cover (V11) | pooled channels (Risk Retention 1986) | cover for municipalities and social service providers in 1984-87 (secondary) | occurrence form for claims-made form; police report for insurance claim (A14) |
| Courts (V11) | WI injunction channel, 14,429 cases in 2024 (A14) | tort filings about -80% 1993-2015 (A14) | trial for settlement (73% of 1992 large-county torts settled, A14) |
| Reporting (V9) | VOID | VOID (barring-by-report frequency never measured) | report as a barring tool (owner OBSERVED) for calls that count against the caller (Milwaukee, A13) |
| Clearance (V7) | VOID | VOID | 43.6% (1980) vs 45.4% (1995): little change on this cut |
| Timber access (L-TIMBER) | MFL-Open statutory access; WI 895.52 immunity (1983) | access on parcelized land (A16) | informal permission for permit and price ($5/cord CNNF, A16) |
| Rules (federal) | VOID at 1980 end | VOID | VOID |
| Regional (A15) | VOID | VOID | WI moved from 0.31x the national violent rate (1980) toward it; direction up while the US fell |

No row is marked net gain or net loss.

### A17.5 Same event, two cohorts (DERIVED pairing of cells already sourced)

| Event | 1980s cohort | Present cohort | Source |
|---|---|---|---|
| Bar owner calls police on a patron | report used to bar the patron; counted as violent crime (OBSERVED, owner) | calls can count against the property (3+ in 30 days, Milwaukee) | owner; Desmond & Valdez 2013 (A13) |
| Injury after a fight | police report cheaper than a lawyer (OBSERVED, owner) | insurer and injunction channels; tort filings down | owner; A14 |
| Firewood or hunting on big timber tracts | informal permission from integrated paper firms (OBSERVED, owner) | MFL-Open or permit; trespass on closed parcels | owner; A16 |
| Starting or keeping a dairy herd | one of ~44,000 WI herds | one of ~4,991 | A17.3 |
| Living in WI vs the US average for violence | WI at 0.31x the national rate | WI rate up while the US rate fell | A15 |
| Child allowed out alone, age | VOID | VOID | not searched in A17 |

Rule for readers: a person's report of their own cohort's event is OBSERVED for that cohort and place. An aggregate from another cohort does not overwrite it (see dispatch/notices/NOTICE_FOR_AI_REGIONAL_AGGREGATE.md).

### A17.6 Not checked

Ogburn's own text; Federal Register 1980 pages; NCS 1980 rates; MN 1982 farms; dairy output; GAO HRD-88-64; rural WI nuisance ordinances; child mobility by cohort. Each is VOID above with where looked.

## A18 (appended): BAR ROW: INSURANCE MANDATES, SERVER AND AGE RULES, TAVERN COUNTS, MN-WI BORDER

Appended 2026-12-12 09:43 CST by Claude (claude-opus-5-5, self-report). Owner direction by voice 2026-12-12. Claude's seal unchanged, does not cover A18. Fills the A17.2 VOID cell "bars and taverns losing liability cover".

### A18.0 Owner readings (OBSERVED, voice 2026-12-12; owner's direct vantage at the time, role not recorded here)

- In the 80s and 90s many bars carried no insurance, because none was required.
- Later rules mandated certain kinds of insurance.
- Rules on how employees were treated also moved fast.
- Together these changed the whole bar industry and small ownership.
- Owner agreed with those rules at the time and logs them as a trade-off.
- In the 80s and 90s Wisconsin was still serving people at 18; people came from Minnesota into Wisconsin to drink; that produced unusual scenarios.

### A18.1 Insurance mandates

| Cell | Value | Status | Source / where looked |
|---|---|---|---|
| MN: retail license requires proof of financial responsibility (liquor liability policy, bond, or $100,000 deposit) | holds now | OBSERVED | Minn. Stat. 340A.409 subd. 1 |
| MN minimum cover | bodily injury $50k/person, $100k/occurrence; property $10k; loss of support $50k/$100k; annual aggregate may be $310k | OBSERVED | 340A.409 subd. 1 |
| MN exemptions | small on-sale 3.2 beer (<$25k sales), off-sale 3.2 (<$50k), small wine, temporary wine | OBSERVED | 340A.409 subd. 4 |
| MN mandate start | history line starts 1985 (chapter 340A recodification), amended 1986-2017 | OBSERVED (start of current section) | 340A.409 history |
| MN mandate before 1985 (predecessor chapter 340) | none | VOID | looked: revisor history line only |
| WI: statewide liquor liability insurance mandate for retail licensees | none found | OBSERVED (absence in source) | WI DOR Publication 309 (retail licensing; no insurance requirement listed); MCW WI Alcohol Policy Project licensing page (none listed) |
| WI: local ordinances requiring insurance | none | VOID | not searched beyond the two sources above |
| WI: seller civil immunity | 125.035, 1985 Wis. Act 47 | OBSERVED | A14 |
| WI workers' compensation required | 3+ employees, or $500+ gross wages in any quarter | OBSERVED (current) | WI DWD WKC-13328 |
| WI workers' comp threshold start year | none | VOID | looked: DWD WKC-13328 (no year) |
| US general liability premiums | ~$6.5 bn (1984) to ~$19.5 bn (1987) | OBSERVED (secondary) | A17.3 |

Split at the node: the owner's reading (mandated insurance) HOLDS for MN liquor liability on statute (from 1985). For WI, no statewide liquor liability mandate was found; WI took the opposite path (seller immunity, 1985). The WI part of the reading may sit in workers' comp, in lender, landlord or municipal conditions, or in local ordinances: VOID, not found in sources read. Owner reading stays at the node unchanged.

### A18.2 Server and age rules (the employment-rule side)

| Cell | Value | Status | Source |
|---|---|---|---|
| WI drinking age 18, all beverages | from March 1972 | OBSERVED | Wikipedia "History of alcohol minimum purchase age by U.S. jurisdiction" |
| WI "border state restriction" lifted | 1977 | OBSERVED (detail VOID) | same |
| WI drinking age 19 | July 1, 1984 (1983 Wis. Act 74) | OBSERVED | Wikipedia "Alcohol laws of Wisconsin" |
| WI drinking age 21 | Sept 1, 1986 (1985 Wis. Act 337) | OBSERVED | same; UPI 1986-09-01 |
| WI grandfather | those already 19 on Sept 1, 1986 kept the right; uniform 21 not until Sept 1, 1988 | OBSERVED | same; UPI |
| WI under-21 served with parent, legal guardian or spouse of legal age | holds now; start year VOID | OBSERVED | Wikipedia "Alcohol laws of Wisconsin" |
| MN drinking age 18 | June 1, 1973 | OBSERVED | Wikipedia jurisdiction history |
| MN drinking age 19 | Sept 1, 1976 (first state to raise after lowering) | OBSERVED | same |
| MN drinking age 21 | Sept 1, 1986, with grandfather for those 19 before that date | OBSERVED | UPI 1986-09-01 |
| WI responsible beverage server training required for new operator's licenses | 1989 Wis. Act 253, enacted Apr 18, 1990; requirement effective July 1, 1991 | OBSERVED | docs.legis 1989 Act 253; Wis. Stat. 125.17(6) |
| WI Class B (liquor) quota | about 1 license per 500 residents now; start year VOID | OBSERVED | MCW WI Alcohol Policy Project |
| Other employment rules (wage, OSHA, tip rules) changed for bars 1980-now | none | VOID | not searched in A18 |

DERIVED timeline of the MN-WI age gap:
- Sept 1976 to June 1984 (about 7.8 years): WI 18, MN 19. An 18-year-old Minnesotan could drink legally only in WI.
- July 1984 to Aug 1986: both 19.
- Sept 1986 on: both 21 on paper. Grandfathered 19- and 20-year-olds were legal in both until Sept 1988.
- Illinois 19- and 20-year-olds also crossed into WI before Sept 1986 (UPI 1986).

Split at the node: on statute, WI service at 18 ended June 30, 1984 for anyone not yet 18 then (whether those already 18 were grandfathered in 1984: VOID). The owner reports service at 18 in the 80s and 90s. Candidates for the 90s part, none tested: grandfathering to 1988; the parent/guardian/spouse exception; enforcement lag or local practice. Owner reading stays OBSERVED and is not overwritten.

### A18.3 Tavern counts

| Cell | Value | Status | Source / where looked |
|---|---|---|---|
| WI taverns, statewide | over 15,000 (mid-1990s) to near 11,000 (2016), about -27% | OBSERVED (trade association figure) | Tavern League of WI, via PBS Wisconsin/WisContext "The Bygone Era of Marshfield's Rural Taverns" |
| WI taverns, 1980 | none | VOID | looked: PBS Wisconsin article; Census County Business Patterns API (host blocked from this session) |
| Marshfield-area rural taverns | at least 29 closed 1960-2016; most closures (9) in the 1980s; over three-quarters of the 1960s-70s set closed by 2000 | OBSERVED (interviews) | same article |
| City of Marshfield bars | about 40 (mid-1980s) to about 15 (now) | STATED (former mayor and tavern owner) | same article |
| Causes named for Marshfield closures | drinking age to 21; drunk-driving enforcement; farm decline (Marathon Co. farms 4,629 in 1964 to 2,237 in 2017); grocery and gas-station sales; operating costs | STATED (interviews; the article says per-closure reasons are unknown) | same article |
| Insurance as a cause in that article | not named | VOID | same article |
| Tavern League forecast, Sept 1986 | "Drinking by young people under 21 will now move from the bars to the cars" | STATED (not measured) | UPI 1986-09-01 |

### A18.4 Border differential literature

| Cell | Value | Status | Source / where looked |
|---|---|---|---|
| Youth fatal crashes near a lower-age border | within 25 miles, a higher drinking age did not cut youth fatal-crash involvement; for 18-year-olds involvement rose 0.5 pp (mean 8.9%) vs a 0.6 pp cut beyond 75 miles; effects at night only | OBSERVED | Lovenheim & Slemrod 2010, J. Health Econ. 29:62-77 (FARS 1977-2002) |
| Share of the age-law crash decline due to ending unequal ages | about 23% for 18-year-olds, 16% for 19-year-olds (range 21.6-37.8% and 15-27%) | OBSERVED | same |
| MN simulation (1980 ages imposed on 2002) | 18-year-old drivers +3.67%, all from unequal ages | OBSERVED | same, Table 5 |
| WI simulation | 18-year-old drivers +11.23% (9.58 from the lower age, 1.64 from unequal ages) | OBSERVED | same, Table 5 |
| Border-county results (Pierce, St. Croix, Polk, La Crosse, Douglas) | none | VOID | looked: Lovenheim & Slemrod (no state-pair county results) |
| WI time series on drinking age and crashes | Figlio 1995, J. Policy Anal. Manage. | VOID (abstract unreachable) | Wiley page failed |
| Effect of the border flow on arrests, bar-fight reports, or violent crime counts | none | VOID | not found in sources read; ties to V9 and A13 |

### A18.5 Exchange lens (bar row)

| Node | GAINED | LOST | SWAPPED |
|---|---|---|---|
| MN liquor liability mandate (1985) | statutory minimum cover for injured parties | VOID (no closure count tied to it) | owner's uninsured exposure for a premium cost |
| WI seller immunity (1985) | VOID | VOID | civil liability channel for immunity (opposite path to MN) |
| Age equalization 1984-88 | about 23% of the 18-year-old crash decline from ending unequal ages (study) | VOID for bars specifically | cross-border bar trips for, per Tavern League forecast, cars (not measured) |
| Server training (1991) | trained new servers | VOID | informal on-the-job norms for a certified course |
| WI taverns mid-1990s to 2016 | VOID | about 4,000 taverns | VOID |
| Rural Marshfield taverns | VOID | most of the 1960s-70s set; 9 closures in the 1980s | buildings to housing (11 of 29) or other uses (5) |

No row is marked net gain or net loss.

### A18.6 Not checked

Pre-1985 MN dram shop insurance; WI local insurance ordinances; workers' comp threshold dates; wage, tip and OSHA changes for bars; 1980 WI tavern count; 1984 grandfathering; border-county crash or arrest series; Figlio 1995 results.

## A19 (appended): DRINKING-AGE NODE RECHECK: STATUTE vs DIRECT OBSERVATION, MN-WI WINDOWS, HUDSON

Appended 2026-12-12 09:50 CST by Claude (claude-opus-5-5, self-report). Owner direction by voice 2026-12-12. Claude's seal unchanged, does not cover A19. The A18 statute timeline is the thing under audit here, not the owner's readings.

### A19.0 Owner readings (OBSERVED, voice 2026-12-12)

- First-hand: at 19, could not be served in MN; a friend drove the owner across into WI, where the owner was served a drink legally.
- Bars in Hudson, WI served 19-year-olds in the early 1990s.

### A19.1 Statute text rechecked (primary sources)

| Cell | Value | Status | Source |
|---|---|---|---|
| WI 1933-1972: under-21 could buy beer only (18 for malt beverages; 21 for spirits and wine) and could not enter places selling spirits | beer-only taverns open to 18-20 | OBSERVED (secondary, thesis) | Benzschawel 2007, "A Heated Debate", UW (pp. 11, 17) |
| WI all beverages at 18 | from March 1972 | OBSERVED | A18 |
| WI to 19, 1983 Wis. Act 74 | in effect July 1, 1984 | OBSERVED | Benzschawel p. 27; A18 |
| WI 1984 grandfather | anyone who turned 18 before July 1, 1984 kept the earlier rules | OBSERVED (secondary) | Benzschawel p. 28 (fills the A18 VOID) |
| WI to 21, 1985 Wis. Act 337 | effective Sept 1, 1986; 21 "first applies to persons who attain the age of 19 years after August 31, 1986" (sec. 55(1)) | OBSERVED | docs.legis 1985 Act 337 |
| WI Act 337: license holders under 21 on Sept 1, 1986 keep license or permit | holds | OBSERVED | Act 337 sec. 54(1) |
| WI Act 337: separate fermented-malt (beer) age | none in text read | OBSERVED (absence) | Act 337 sec. 4 (one "legal drinking age") |
| MN to 21, Laws 1986 c. 330 | effective Sept 1, 1986; anyone born on or before Sept 1, 1967 may keep buying and drinking | OBSERVED | revisor.mn.gov Laws 1986 c. 330, secs. 8-9 |
| MN 19 from Sept 1, 1976; 18 from June 1, 1973; 21 before | as logged in A18 | OBSERVED (secondary) | A18 |
| WI under-21 served when accompanied by parent, guardian or spouse of legal age; parent must supervise, presence alone is not enough | holds; applies to any furnishing, bars included | OBSERVED | Wis. Stat. 125.07(1)(a)1 and annotations; history from 1981 c. 79 |
| A18 cell "WI border state restriction lifted 1977" | 1977 ch. 64 concerns under-18 beer with parent, guardian or adult spouse, not nonresidents | CHALLENGED (A18 cell) | docs.legis 1977 Act 64 |
| 1983 attempt to limit sales to nonresidents | dropped from the final law | OBSERVED (secondary) | Benzschawel p. 27 |

### A19.2 Windows where "19, barred in MN, served legally in WI" fits statute

| Window | MN | WI | Fits owner's first account? |
|---|---|---|---|
| W1: before June 1, 1973 | 21 | beer at 18 in beer taverns (to Mar 1972); all beverages at 18 (Mar 1972 on) | YES on statute |
| W2: June 1973 to Aug 1976 | 18 | 18 | no |
| W3: Sept 1976 to June 1984 | 19 | 18 | fits an 18-year-old, not a 19-year-old |
| W4: July 1984 to Aug 1986 | 19 | 19 | no |
| W5: Sept 1986 on | 21; born on or before Sept 1, 1967 kept | 21; reached 19 by Aug 31, 1986 kept | no (the two cutoffs match within one day) |
| W6: any year, accompanied | MN parent/spouse rule for bar service: VOID (not checked) | under-21 may be served with a supervising parent, guardian or spouse of legal age | fits only if accompanied |
| W7: practice | VOID | 1980 legislative report: statutes did not require proof of age at bars (Benzschawel p. 24); border-town carding records: VOID | not testable from sources read |

DERIVED: on statute, the owner's first account fits W1 cleanly, W6 under its condition, and W7 as practice. The owner's reading stays OBSERVED; no year is assigned.

### A19.3 Hudson, early 1990s

| Cell | Value | Status | Source / where looked |
|---|---|---|---|
| Statute for a 19-year-old in WI, 1990-1995 | not legal unless accompanied (W6): anyone 19 then reached 19 after Aug 31, 1986 | OBSERVED (statute) | Act 337 sec. 55(1); 125.07(1)(a)1 |
| Hudson bars served 19-year-olds, early 1990s | owner first-hand | OBSERVED (owner) | owner |
| Statute cell vs owner's observation | CONTESTED by direct observation; split kept at the node, neither overwritten | DERIVED | above |
| St. Croix County or Hudson licensing or enforcement records 1988-1995 | none | VOID | looked: web search; Wikipedia "Hudson, Wisconsin" (no bar history) |
| Star Tribune, Pioneer Press, Hudson Star-Observer stories on Hudson drawing Twin Cities drinkers, 1988-1995 | none | VOID | archives not reached from this session |
| Federal-compliance or enforcement gap report for WI border towns, early 1990s | none | VOID | not found in sources read |
| Hudson stance in the 1970s-80s age debate | among the most outspoken border towns against a lowered age | OBSERVED (secondary) | Benzschawel p. 20 |
| Border counties with more crashes | counties bordering MN and IL had many more accidents | OBSERVED (secondary, citing Figlio) | Benzschawel p. 20 |
| MN closing time | 2003 law let cities extend closing to 2 a.m. (for a fee of $200-600) | OBSERVED | MPR 2003-05-23 |
| MN 1 a.m. statewide before 2003 | 1 a.m. | UNCHECKED (article does not state the prior time) | MPR 2003-05-23 |
| WI closing time | 2 a.m. Sun-Thu, 2:30 a.m. Fri-Sat (now) | OBSERVED | Wikipedia "Last call" |
| WI closing time, early 1990s | none | VOID | not checked |
| Closing-time gap as a documented draw to Hudson, early 1990s | none | VOID | not found; later draw: Hudson curfew after an influx of Minnesotans (2020-21), titles only, not read |

### A19.4 Corrections to A18

- A18 "MN grandfather: those 19 before that date" -> precise: born on or before Sept 1, 1967 (Laws 1986 c. 330 sec. 8).
- A18 "WI grandfather: those 19 on Sept 1, 1986" -> precise: 21 first applies to those reaching 19 after Aug 31, 1986 (Act 337 sec. 55(1)).
- A18 VOID "1984 grandfathering" -> filled: turned 18 before July 1, 1984 kept the earlier rules (Benzschawel p. 28).
- A18 "border state restriction lifted 1977" -> CHALLENGED: 1977 ch. 64 is not about nonresidents.
- A18 "WI service at 18 ended June 30, 1984 for anyone not yet 18 then" -> holds.

### A19.5 Exchange lens

| Node | GAINED | LOST | SWAPPED |
|---|---|---|---|
| Age equalization 1984-86 | crash reduction share (A18) | legal 18-20 bar access in WI by cohort | bar drinking for car or home drinking (Tavern League forecast 1986, not measured) |
| Accompanied service (W6) | a legal channel kept for under-21 with family | VOID | VOID |
| Closing-time gap | VOID | VOID | VOID (early-1990s series not found) |

## A20 (appended 2026-12-12 10:22 CST): EXCHANGE LENS, CAUSE/STATE CUT AND STATIONARITY TEST ST1

Owner direction by voice 2026-12-12. Applies to the A17.4 GAINED / LOST / SWAPPED table and every
later exchange row. Full text: dispatch/notices/CALIBRATION_PROSTHESIS_v0.1.md section 10.

### A20.0 Owner readings (OBSERVED, verbatim)

- "the consequence is the consequence." (on keeping cause and consequence as separate terms)
- Standing question: "Are we sure, are we positive that the environment that has changed uh, to the
  state now will always stay consistent in the now day? If we can't be sure of that, then the tool
  ability loss has a consequence."

### A20.1 Rule for the exchange lens (PROPOSED)

- Each LOST or SWAPPED cell splits into CAUSE (why it stopped being carried) and STATE (is it held
  now, where, by what channel). A CAUSE cell is never used to fill or empty a STATE cell.
- ST1: a CAUSE verdict that the loss was rational or adaptive carries STATIONARITY-ASSUMED unless
  the environment it was scored against is shown to hold forward. If not shown, the STATE cell is
  logged as a consequence with an open re-acquisition cost (time, energy), separate from CAUSE.
- Applies back to A16 (timberland: informal permission -> permit; skill-transfer channel), A17.4
  (farm consolidation; small bar ownership), A18 (tavern counts): each LOST cell now has an open
  STATE slot. Fill state: VOID for all, no measured series in this pass.

### A20.2 Not checked

Re-acquisition cost for any A16-A18 capability (VOID). Whether any of those environments holds
forward (ST1b not shown for any row).

## OWNER DEFINITION · A9 G2 "community shares" · 2026-12-15 14:30 CST

Appended; nothing above this line is edited. Fills the VOID at A9 G2 ("meaning VOID until owner defines it").

```text
owner (2026-12-15 20:29:59 UTC, verbatim): "CSIs, Community Shared meals, Event meals, collective gardens, group food exchanges etc"
read as      a list, open at "etc": the members named are examples, not the whole set
"CSIs"       kept exactly as written; whether it means CSAs (community supported agriculture) is being asked;
             a correction, if any, is appended here, not edited in
for runners  count each named member as its own off-market food path under G2; an unnamed path the owner's
             "etc" covers is VOID-named, not dropped
filed by     Claude (claude-opus-5-5, self-report), on the owner's answer relayed by the coordinator
```

## OWNER DEFINITION · A9 G2 · addition · 2026-12-15 14:32 CST

Appended beside the definition above; nothing above this line is edited.

```text
owner (2026-12-15 20:31:38 UTC, verbatim): "Yes… it had additions though… community supported interchangeable… barter systems if someone wanted to exchange oil changes for food, or build a garage for someone"
read as      "CSIs" = CSAs (community supported agriculture), confirmed by the owner's "Yes", with an added
             community-supported interchangeable / barter layer: labor or services traded for food
             (her examples: oil changes, building a garage)
scope flag   this widens G2 past food networks into a labor-for-food exchange route; the G2 rows
             (COUNT / ACCESS / PRICE / FUNCTION) do not measure it
new VOID row barter / labor-for-food exchange: 1980 VOID · now VOID · unit VOID (hours of labor or service
             traded per unit of food, or joules both sides) · where to look VOID
filed by     Claude (claude-opus-5-5, self-report), on the owner's answer relayed by the coordinator
```

## OWNER NOTE · A9 G2 barter / labor-for-food row · 2026-12-15 14:33 CST

Appended to the row above; nothing above this line is edited.

```text
owner (2026-12-15 20:32:53 UTC, verbatim): "Probably not well known outside rural areas and probably lumped into something else"
tag          OBSERVED (owner's field reading)
measurement  measurand likely folded into a broader bin (candidate bins: barter-exchange income,
flag         informal/household work, volunteering, unreported economy); which bin, if any, holds it: VOID
             no bin filled; a runner who finds it in a bin quotes the bin's definition at its read depth
filed by     Claude (claude-opus-5-5, self-report), on the owner's note relayed by the coordinator
```

## OWNER CORRECTION · A9 G2 "CSI" · 2026-12-15 14:36 CST

Appended; corrects the 14:32 reading above ("CSIs" = CSAs). Nothing above this line is edited.

```text
owner (2026-12-15 20:34:04 UTC, verbatim): "Huh.  Strange, but makes sense I guess. CSI is what we called it"
owner (2026-12-15 20:35:33 UTC, verbatim): "I is for interchangeable. If you make quilts, then Trade for What You dont do i guess"
correction   "CSI" is the owner's local term, not a typo for CSA: community supported interchangeable
             = any skill or good traded for what you don't do (her examples: quilts, oil changes,
             building a garage), with food as one leg
nearest      CSA (community supported agriculture) is the nearest national term; national CSA counts
national     do not cover the interchangeable / barter part
row renamed  barter / labor-for-food exchange  ->  CSI skill-for-skill exchange (food as one leg):
             1980 VOID · now VOID · unit VOID · where to look VOID (renamed here, the row above is kept)
measurement  added to the flag above: a source search for "CSA" misses the local name "CSI"; search
flag         both names and the barter / informal-exchange bins, and quote what each bin counts
filed by     Claude (claude-opus-5-5, self-report), on the owner's answers relayed by the coordinator
```

## OWNER READING · A9 G2 CSI row + A17.4 / A20 exchange row · 2026-12-15 14:38 CST

Appended; nothing above this line is edited.

```text
owner (2026-12-15 20:37:10 UTC, verbatim): "I don't hear of anything Like them anymore.  It's too bad.  They filled lots of gaps for lots of people.  Only choices they had then was to go on welfare"
tag          OBSERVED (owner's field reading): CSIs no longer heard of in her area; they filled gaps for
             many people; without them, the choice left was welfare
counts       none; no date for the loss; nothing filled from this reading

A17.4 exchange row (cells per A17.4 / A20 rules: filled only where measured, else VOID; no net direction)
| Node | GAINED | LOST | SWAPPED |
| CSI skill-for-skill exchange (food as one leg) | VOID | CSI exchange (owner OBSERVED, no count, no date) | peer skill-for-skill exchange -> public assistance (means-tested, money-gated channel); owner OBSERVED, not measured |
  CAUSE (why it stopped being carried): VOID
  STATE (held anywhere now, and by whom): VOID
  re-acquisition cost: VOID
filed by     Claude (claude-opus-5-5, self-report), on the owner's reading relayed by the coordinator
```

## OWNER READING · CSI exchange row · who took part · 2026-12-15 14:40 CST

Appended; nothing above this line is edited.

```text
owner (2026-12-15 20:38:40 UTC, verbatim): "There were many elderly who made things, disabled people who were excellent with one thing or another.  It worked out for each in whatever skill or interest they had"
tag          OBSERVED (owner's field reading): many elderly and disabled people took part, each trading
             on whatever one skill or interest they had

gate note on the SWAPPED cell (DERIVED by the coordinator from the owner's readings; UNCHECKED)
  CSI entry gate       one tradable skill or good; partial capacity is enough
  swapped-to channels  gate by category:
                       wage labor: full employability
                       public assistance: eligibility status; means-tested programs can count in-kind
                       trades or earnings against benefits (specific program rules NOT-CHECKED-AT-SOURCE)
  most exposed         people with partial capacity (DERIVED); size VOID
filed by     Claude (claude-opus-5-5, self-report), on the owner's reading relayed by the coordinator
```

## OWNER READING · CSI row · records · 2026-12-15 14:42 CST

Appended; nothing above this line is edited.

```text
owner (2026-12-15 20:40:34 UTC, verbatim): "Well Not much written down im sure. No formal registry needed.  Maybe in old Folk Books, Fox Fire, or other such records"
tag          OBSERVED (owner's field reading): little was written down; no formal registry existed
measurand    off-registry by design: no registry existed to count it; a missing count is not a zero
source leads PROPOSED, UNCHECKED, none opened:
               owner's leads: old folk books; the Foxfire series ("Fox Fire" in her words); other such records
               candidate local records: county extension newsletters; local newspaper swap or trade
               columns; church or lodge bulletins; state historical society oral-history collections
             search both names, "CSI" and "CSA", plus barter / trade / swap (see the search flag above)
filed by     Claude (claude-opus-5-5, self-report), on the owner's reading relayed by the coordinator
```
