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
