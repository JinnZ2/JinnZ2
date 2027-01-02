# PFAS in processes that already run above 1,000 °C

Paper study, 2026-12-27, corrected 2026-12-29 and 2026-12-30. Nobody contacted, nothing burned.
Written by Claude (Anthropic family, self-report), co-authored, CC0. The question is the owner's: which fires already
running for other work could take PFAS and break it down?

**Numbers reviewed once, sources not yet.** Gemini checked the arithmetic on 2026-12-29 and failed it on two breaks: a rate
fitted to one point that no check could catch, and "impossible" said without its 0.3% fluorine assumption. Both are
changed here. No other family has checked the changes. Orders: `dispatch/orders/WO-PFASHOT1.md` and its Gemini copy.
Many sources were read in part; the last table says which. It is not a guide to burning anything.

Arithmetic: `forever_math.py` (Python standard library), output in `forever_math_output.txt`.

```
OBSERVED  read in a source (S-numbers at the end)      DERIVED   computed from OBSERVED
PROPOSED  idea or assumption, untested                 VOID      not measured, or looked for and not found
```

**NOT A CANDIDATE: campfire, wood stove, burn barrel, home kiln.** A fire breaks the head off the
molecule at 400 to 700 °C and leaves the fluorinated tail. The gas is in uneven heat for a fraction of a
second, with no lime and no scrubber. Hydrogen fluoride, carbonyl fluoride and short fluorocarbons come out
at face height. In a controlled furnace at about 750 °C, 37 to 58% of the fluorine fed left as fluorocarbon
byproducts while more than 99.99% of the parent was gone (S6).

## 0. The answer as a flow

```
            BREAK HOT ------------------> STRIP -----------------> CATCH COOL
            head off, C-C apart           C-F -> H-F, needs H      HF + lime -> CaF2
            > 1,100 °C real furnace       steam, fuel hydrogen     strong < 900 °C, weak at 1,450
                 |                            |                        |
 fails when:  vapor misses the flame       no H: F stays on C,      no lime, or lime only
              (cold door)                  CF4 / C2F6 leave         where it is hottest
```

| | best fit | why |
|---|---|---|
| tested on parent molecule | **cement kiln, main burner** | hottest gas first, then a long cool path through lime |
| tested on parent molecule, one unit | **ash-melting furnace** | 1,380 °C, slag, lime filter behind it |
| same shape, never tested | **blast furnace, tuyere injection** | hottest at the door, gas then climbs through lime burden |
| fluorine that somebody already buys | **cement again** | fluorspar is dosed there; aluminium waste fluorine already replaces it |

**The hole:** no process above, cement included, has a published fluorine count that closes with PFAS going in.
"The molecule is gone" is OBSERVED. "The fluorine is in the clinker" is **VOID**.

**The bottleneck:** for foam it is water. At 0.3% fluorine (the foam Gladstone burned) carrying the dose would take
over half of a kiln's heat. At 2% (the richest brand in that report) it takes about 8%, and the whole US military stock
then lasts one kiln a month. Fluoropolymer waste is the stream with enough fluorine for years.

## 1. What "forever" says as an equation

```
 direction   ΔG(T)                          does it want to go?
 rate        k = A · exp(-Ea / RT)          how long until it does?
 remainder   left = exp(-k · t)             of the molecule fed
```

**Direction (DERIVED from S1).** kJ per mol of reaction as written:

| | 25 °C | 900 °C | 1,450 °C |
|---|---|---|---|
| CF4 + 2 H2O → CO2 + 4 HF | -147 | -391 | -544 |
| CF4 + 2 CaO → CO2 + 2 CaF2 | -646 | -673 | -706 |
| CF4 + O2 → CO2 + 2 F2 | **+494** | **+359** | **+276** |
| 2 HF + CaO → CaF2 + H2O | -249 | -141 | -81 |

"Downhill" holds only with a partner that takes the fluorine: hydrogen or calcium. Air alone is uphill at
every temperature here. CF4 stands in because it is the hardest member; full tables for PFOA and PFOS: VOID.

**Rate (S2, S3, S4).** Half-life by heat alone:

| | 25 °C | 600 °C | 850 °C | 1,100 °C | 1,450 °C |
|---|---|---|---|---|---|
| PFOS, first break, Ea 253 kJ/mol | ~10²² yr * | 7 s | 3 ms | 22 µs | < 1 µs |
| C2F6, Ea ~408 | ~10⁴⁵ yr * | 12 d | 4 s | 1 ms | 1 µs |
| CF4, Ea ~552, fitted to S3 | ~10⁷¹ yr * | ~10⁷ yr | 1.6 yr | 18 min | 60 ms |
| CF4, from S33 at 1 bar | | | 46 yr | 1 d | 17 s |

\* the rate law run far outside its measured range (PFOS was measured at 400 to 615 °C). A size, not a forecast. For C2F6
the power of ten itself moves by about 2 either way with the published error on its barrier.

**What the C2F6 and CF4 rows rest on.** One published temperature each (99.99% gone in 1 s, S3) and a bond energy (S4).
One point can't check a barrier: any C2F6 barrier from 300 to 500 kJ/mol passes the second published point too, while the
share left at 900 °C, 5 s runs from 0.004% to 2.6%. So both rows are now held against rate laws they did not use:

```
C2F6   shock tube, 1,027 to 1,327 °C (S32)    barrier 395 ± 17 kJ/mol, fit runs 1.2 to 1.5 times fast    AGREES
       left at 900 °C, 5 s                    ~0.3% by the fit; 0.04 to 1.8% across the shock tube's error band
CF4    modelled on shock-wave data (S33)      99.99% in 1 s needs ~1,790 °C at 1 bar, not 1,440 °C       CONFLICT
       at 1,440 °C                            the fit is ~270 times faster. Unresolved: S3 was read second hand
```
If S33 is right, heat alone does far less to CF4 than the fitted row says, and flame hydrogen has to do the work (DERIVED).
An EPA pilot burner lost only ~60 to 95% of the CF4 sent through its flame (S4).

```
 the barrier that opens first is NOT the C-F bond
 head group, first C-C  ~250 kJ/mol          open by ~750 °C
 last C-C (C2F6)        ~410 kJ/mol          ~940 to 961 °C held evenly
 C-F (CF4)              ~550 kJ/mol          1,440 °C (S3) to ~1,790 °C (S33): the tail that leaves
 H-F                    ~570 kJ/mol          why hydrogen can take it
```

So "forever" is a statement about k at 25 °C, not about ΔG.

## 2. Three counts that get reported as one

```
 A  parent gone        DRE, "99.99% destroyed"     of the named molecule fed
 B  defluorinated      fluoride found              of the fluorine fed
 C  mineralized        no organic fluorine left    of the carbon-fluorine fed
 worked example (S5):  PFOA -> PFHpA   A = 100%   B = 13%   C = 0%
```

## 3. Doors

PFAS boils or breaks at roughly 400 to 600 °C. What counts is the heat **ahead of it on the gas path**.

```
CEMENT KILN      gas  <-----------------------------------------------  flame
 meal in ->  preheater   |  precalciner   |  kiln inlet  |  burning zone  |  MAIN BURNER
 350-850 °C  |  gas 850-1,000    |  ~1,000-1,200 |  solids 1,450  |  gas ~2,000
 X vapor     |  ? parent gone,   |  ? same       |                |  OK sees everything,
   leaves    |    C2F6 uncertain |               |                |     then the lime
 <-- lime, cool: this is the CATCH ----------------------------- lime, hot: weak catch

GLASS TANK       melt 1,300-1,550 °C for 24-72 h   |  crown to 1,650   |  flame to 2,000
 batch door:     organics leave the blanket before they melt in -> crown gas, seconds (gas time VOID)
 burner door:    hot, but no lime; silica takes F and gives it back as SiF4 gas
 regenerator:    checker bricks cooling the gas: fluoride attacks and plugs (PROPOSED)

BLAST FURNACE    gas  <----  top 100-250 °C  <----  shaft with lime and coke  <----  raceway ~2,000 °C
                 X with the burden                                                  OK tuyere injection

ELECTRIC ARC     scrap bucket X (off-gas in the first minutes)     carbon lance into slag ? 1,600 °C
```

## 4. Candidates: door and tolerance already held

| # | process, door | heat at that door, time | tolerance held today for its own product | what fluorine does |
|---|---|---|---|---|
| 1 | cement, **main burner** | gas ~2,000 °C, ~8 s above 1,200; solids ~1,450 (S7) | free lime ~0.7% of clinker is the running proof that the zone stayed hot; HF best practice < 1 mg/Nm³; fluorine up to ~0.25% of raw feed (S7, S8, S28) | helps burning (1,450 → 1,350 °C), then slows setting 40 to 60 min per 0.1% F (S8, S9) |
| 2 | cement, precalciner | gas 850 to 1,000 °C, 2 to 6 s; solids ~870 | gas > 850 °C for 2 s | same clinker, more lime around it |
| 3 | cement, raw meal | vapor heads for the cold end | organics in meal come off at 400 to 600 °C | **out** |
| 4 | ash-melting furnace | 1,250 to 1,400 °C (S10) | slag must pour; slag leach limits | to slag, rest to lime and bag filter |
| 5 | slagging waste kiln + afterburner | ~1,160 then ~1,127 °C (S11) | permit: 99.99% of chosen test compound, HCl, metals | to scrubber |
| 6 | blast furnace, tuyere | ~2,000 °C raceway, seconds (PROPOSED: textbook) | CaF2 in slag < 4%, ~2.5% good (S12) | thins slag; too much eats lining and tuyeres |
| 7 | arc furnace, carbon lance | ~1,600 °C bath, gas time VOID | foaming slag, basicity, lining life | thins slag; slag then leaches F |
| 8 | stainless converter, ladle slag | ~1,600 °C or more | fluorspar dose for sulfur and fluidity | eats dolomite lining |
| 9 | E-glass, opal glass | melt 1,300 to 1,550 °C, long; gas VOID | fluoride dosed in batch; HF 1 to 5 mg/Nm³, fibre 5 to 15 (S13) | 10 to 80% of the F added leaves as gas |
| 10 | window, bottle glass | same | clarity: fluoride clouds it | **out** |
| 11 | lime kiln | 900 to 1,200 °C | food-grade quicklime 150 ppm F | stays in the product; caps feed hard |
| 12 | taconite pellet furnace | 1,290 to 1,400 °C, minutes | HF limit 0.012 lb per long ton, existing furnaces (S14) | ~40% of ore F already leaves: no headroom |
| 13 | lightweight aggregate kiln | flame > 1,650 °C, > 2 s | bloating of the clay | VOID; the one US unit burning hazardous waste stopped in early 2024 (S15) |
| 14 | aluminium cell | bath ~955 °C | AlF3 excess held to a point | carbon anode + F **makes** CF4 and C2F6: **out** |
| 15 | carbon reactivation + afterburner | hearth 400 to 955, afterburner 1,040 to 1,090 °C | carbon quality | to scrubber |
| 16 | sludge and trash burners | 750 to 950 °C | 850 °C, 2 s | **out alone**: C2F6 leaves |

Who runs them: 1 to 3 cement companies, eleven US sites already burn hazardous waste as fuel (S15). 4 mostly
Japanese city and waste operators. 5 waste companies. 6 to 8 steel. 9, 10 glass. 11 lime, steel and paper mills. 12
iron mines of Minnesota and Michigan. 14 smelters. 15 carbon suppliers. 16 cities.

## 5. Candidates: what was measured with PFAS

| # | parent gone (of the molecule fed) | fluorine count (of F fed, unless the cell says otherwise) | small fluorinated gases |
|---|---|---|---|
| 1 Gladstone, Australia, 2017 (S16) | PFOS 99.99993%, PFOA 99.99975%, PFHxS 99.99936% | **VOID.** The report contradicts itself on whether foam was going in when stack fluoride was tested (section 6) | not looked for |
| 1 Nago, Okinawa, 2022 (S17) | PFOS 99.99986%; PFOA 99.9947% (reference value) | VOID; HF < 0.5 mg/m³ | not reported |
| 2 Gladstone precalciner, 2016 (S16) | 21 PFAS below detection, four tests on wash water | VOID | not looked for |
| 4 Kubota test unit, 2024 to 2025 (S10) | counting slag, ash and stack: PFOS 99.9992%, PFOA 99.9994%, PFNA > 99.9994% (an earlier PFNA run: > 99.99993%) | not reported | **C2F6 looked for, below detection**; CF4 not mentioned |
| 5 Aragonite, Utah, 2024 (S11) | 99.95 to 99.9999% of the added PFAS (EPA's summary) | 2022 balance: stack ~0.02% of fluorine found in all residues; single runs do not close | **CF4 found**, 3.4 to 6.3 µg/m³, near detection |
| 5 Port Arthur, Texas, 2024 (S11) | 99.807 to 99.9999% | VOID here | CF4 in 3 of 15 runs; only 43% of spiked CF4 destroyed |
| 15 US, 2022 (S18) | 99.993% of targeted PFAS | **61%** closed | ten H-bearing ones at furnace exit, none at stack (2026) |
| 15 Japan pilot, 2025 to 26 (S19) | | **92% and 114%** closed | |
| 16 sludge, multiple hearth (S20) | short chains leave the stack: ~5% of the moles fed | VOID | CF4, C2F6, C3F8 seen, method in doubt |
| 6, 7, 8, 9, 11, 12, 13 | **VOID** | **VOID** | **VOID** |

US EPA on row 1 (2026, S15): the results do not show overall PFAS destruction or possible byproducts.
Japan began measuring PFAS in arc furnaces in fiscal 2026; no result found.

**Temperature ladder, EPA pilot furnace, foam fed (S21):**

```
peak °C                     810     870     970    1,090    1,180   flame
parent gone, % of fed     92.95   99.82   99.98  99.9995   99.996  99.9994
C2F6 gone, % of fed        12.7    17.9    25.8     82.2    99.99   99.99
fluorocarbon gas µg/m³   26,540   2,460     295      3.2      1.2     1.1
```
The parent count looks finished at 970 °C. The hard gas is not. That gap is the reason for "over 1,000".

## 6. Tolerances against each other: Gladstone, worked

```
                                           foam at 0.3% F                foam at 2% F
fluorine in, at ~1 t/h of foam             3 kg/h                        20 kg/h
foam would add to clinker                  ~15 mg/kg                     ~100 mg/kg
 on a background of 730-1,400 mg/kg        -> invisible                  -> inside the day-to-day swing
stack HF if NOTHING is caught; limit 50    6.6 mg/m³ -> would pass       44 mg/m³ -> would still pass
stack at 0.05 mg/m³ fluoride               0.8% of the foam's fluorine   0.12%    (about the detection limit)
stack CF4 at 5 µg/m³                       ~0.07% of the foam's fluorine ~0.01%   -> visible

fluorine already in with potlining ash     174 to 390 kg/h
```
All DERIVED. **The clinker cannot answer the question. The stack can.** The permit limit cannot see a total loss
until the foam is above about 2.3% F at that feed rate. Gladstone burned 0.3%; 2% is the richest brand its report lists.

**The report disagrees with itself (S16).** Same document, both OBSERVED:

```
its text     fluoride testing "was completed without any fire fighting foam being introduced"
its table    total fluorides listed under the foam trial, 29 September; stack 0.045 against 0.031 mg/m³ without foam
if the text is right     the fluorine was never counted with foam: VOID
if the table is right    the rise is ~0.3% of the foam's fluorine leaving as HF, near the detection limit (DERIVED)
either way               CF4 and C2F6 were not looked for, and the clinker could not have shown it
```

Potlining days in the same kiln: clinker fluorine out was 65 to 119% of ash fluorine in, 86% summed over ten
days (DERIVED; raw-meal fluorine uncounted, so true closure is lower). Literature kilns: 88 to 98% of total
fluorine intake held in clinker, 11 kilns, 1968 (S9). That is fluoride going in as a mineral, not as PFAS.

## 7. Where fluorine is already bought

| buyer | dose | form it needs | does PFAS fluorine arrive usable? | verdict |
|---|---|---|---|---|
| **cement, mineralized clinker** | ~0.1 to 0.3% F of clinker | CaF2 in the burning zone | **likely.** HF meets lime in the preheater and rides back down as CaF2 (DERIVED) | best match |
| steel slag flux | 3.6 to 4.5 kg CaF2 per t steel (older UK arc furnaces, S30) | solid that melts in minutes | not as gas. Yes if turned into CaF2 first | two-step |
| E-glass, opal | up to ~2% F in old E-glass batch; 3.5 to 5% F in opal glass | F dissolved in melt | poorly. Silica sends it off as SiF4 | weak |
| aluminium cells | ~20 kg AlF3 = 13.6 kg F per t metal (S22) | clean AlF3; no Si, P, S | never into the cell. Clean HF from elsewhere could go on the alumina that already catches the cell's own HF (PROPOSED) | two-step |
| AlF3 / HF plants (not hot) | acid-grade fluorspar | CaF2, fine and pure | **yes as CaF2.** Fluoride recovered from potlining replaced 25 to 30% of fluorspar feed at one plant for several weeks (S23) | the outlet for any catch |

**Precedent, already running:** spent potlining, a listed fluorine waste of the smelters, goes into cement at
about 0.2 to 0.6% of feed, in Australia, the Emirates, France, Russia, Brazil and South Africa (S16, S24). A US
pilot steel converter ran on it in place of fluorspar with about two thirds of the fluorine; one other report saw
lining attack (S30).
Waste fluorine standing in for bought fluorine is OBSERVED. PFAS doing it is PROPOSED.

**Amounts (DERIVED, S25 to S27):**

```
NEED   one 5,000 t/day kiln, +0.1% F of clinker               5 t F/day     1,650 t F/yr
       US metallurgical fluorspar imports, 2025               up to 9,700 t F/yr
       world fluorspar mined, 2025                            up to 4,900,000 t F/yr
HAVE   US military foam waiting, > 2 million gal, one time    ~23 t F (0.3%) to ~150 t F (2%)
       EU fluoropolymer waste, 23,500 t/yr                    ~14,000 to 18,000 t F/yr
```

```
foam      its fluorine = 4.5 to 30 days of ONE kiln    its water = ~315 days of that kiln at 1 t/h
          to dose 0.1% F with foam, against the ~700 GJ/h the kiln burns:
            foam at 0.3% F    ~70 t/h    ~400 GJ/h   57% of the heat   -> impossible
            foam at 2% F      ~10 t/h    ~59 GJ/h     8% of the heat   -> not ruled out by heat; ten times the rate tried
polymer   76% F (PTFE), no water                       EU waste = fluorine for ~8 to 11 such kilns
```
So the stand-in works on paper for **solid, fluorine-dense waste**. Foam at 0.3% F can't do it. Foam at 2% F might, for
the month the US stock would last; whether the flame holds with that much water is VOID. Fluoropolymers count as PFAS
under the OECD definition; some regulators and makers treat them apart. Most EU fluoropolymer waste already
goes to incinerators (S27), where its fluorine ends as scrubber salt or residue instead of replacing mined spar (DERIVED).

## 8. Where the "free" heat goes

```
water in foam        5.7 GJ/t to reach 1,450 °C; ~3 GJ/t never comes back (leaves as steam at ~350 °C)
flame                cooled at the one place that must stay hot; operator saw fast drops at start and stop
fuel                 operator's summary says coal fell; the body of the same report says it rose
scrubber load        moves to whoever holds the dust, slag or scrubber water
product              fluorine budget used up; same budget the potlining already uses
```
Better carriers than foam: spent carbon (dry, has fuel value) and sorted fluoropolymer (dry, dense in F). PROPOSED.

## 9. Who carries what (PROPOSED, reasoned from the flows)

| who | carries | sees it today? |
|---|---|---|
| houses downwind of the stack | HF, short fluorinated acids, upset puffs | no: tests list ~21 long-lived names, yearly |
| kiln, bag-house and foam-line crews | dust with CaF2, HF at leaks, concentrate at unloading | not looked up in this pass |
| users of cement, slag, lime | fluoride, set time, slag leaching | product tests, fluoride only |
| water below slag heaps and scrubber ponds | fluoride, short acids | fluoride sometimes |
| everyone | CF4, C2F6: very long-lived greenhouse gases | **no candidate cement test has looked** |
| haul route | foam and solids to the kiln | spill rules only |

Whoever sets the compound list holds the uncertainty. A gas nobody tests for is reported as zero.

## 10. Test that would settle each one (operators and regulators, not a home test)

| # | settles it | kills it |
|---|---|---|
| 1 | same burner, steady feed, potlining off, days not hours: stack fluoride **and** CF4/C2F6 with and without feed; C2F6 tracer; fluoride in clinker and dust | > 0.1% of fed fluorine leaving as CF4 or C2F6 (PROPOSED line) |
| 2 | same set, C2F6 tracer at the precalciner door | C2F6 survives; heat alone leaves 0.04 to 1.8% at an even 900 °C, 5 s, more in real gas |
| 4, 5 | fluorine in slag + fly ash + scrubber + stack, averaged over runs | balance short by more than the HF held in the brick |
| 6 | fluorspar-equivalent dose at one tuyere first, then a fluoropolymer; top gas CF4, slag F | CF4 in top gas, or tuyere wear |
| 7, 8 | tracer through the lance; off-gas CF4 | gas slips past the slag |
| 9 | gas time and heat map of the crown; scrubber fluorine count | product spec fails before the dose matters |
| 11 | F in lime against feed rate | product over 150 ppm |

Row 6 has a working door already: waste plastic has been injected at blast-furnace tuyeres commercially (Bremen, 70,000
t/yr capacity, S31). Its danger is the same as the aluminium cell's: hot carbon plus fluorine and little hydrogen makes CF4.

**First step with the most information per effort:** repeat the Gladstone stack sample with foam stated on, and CF4 and C2F6 added. PROPOSED.

Precedent for the hard gases: a Japanese cement kiln destroyed 99.99% of the CFC-12 fed, at 3.5 kg/h (S28), and the
ozone treaty lists cement kilns as approved for CFCs and most HFCs, and not approved for halons. For HFC-23 the same list says "not determined". CF4: VOID.

## 11. Common claims, checked

| claim | holds? |
|---|---|
| C-F is the strongest single bond in organic chemistry | yes for a single bond to carbon, as chemistry texts have it |
| breaking down is downhill | yes with water or lime. **No with air alone** |
| ~1,000 °C breaks it | parent, yes, well below that. **Small gases: real furnaces need ~1,180 °C for C2F6. CF4 by heat alone: 1,440 to ~1,790 °C, sources disagree** |
| the C-F bond sets the "forever" rate | the first break is the head group or C-C. C-F sets what is left over |
| no enzyme in nature / few microbes | "few" holds. One enzyme cuts the single C-F in fluoroacetate; some microbes act on some PFAS. Full breakdown of PFOS or PFOA: not established |
| "forever" is kinetic | yes |
| the Australian kiln trial settled cement | **no.** Parent count passed. Its text says the fluoride test ran without foam, its table says with; clinker fluoride read below detection both times (odd beside 730 to 1,400 mg/kg on other days; method not resolved); the report's "bound in the clinker" was not measured |
| burning zone ~1,450 °C, gas hot for seconds | yes. 1,450 is the solids; the gas is ~2,000 |
| free lime is the plant's own heat check | yes |
| precalciner ~900 °C, likely too cool | too cool for C2F6 by heat alone. Parents vanished there; whether its lime takes the small gases is VOID |
| some kilns already burn hazardous waste | yes, eleven US sites |
| fluorspar in clinker, in steel slag; AlF3 in smelters | yes to all three. The smelter bath is ~955 °C and is the wrong place for PFAS |

## 12. Gaps

- **VOID** fluorine closure with PFAS in any cement kiln
- **VOID** CF4 and C2F6 at any cement stack while burning PFAS; CF4 at any ash-melting furnace
- **VOID** any PFAS test: blast furnace, arc furnace, glass tank, lime kiln, pellet furnace
- **VOID** gas time and heat at the crown of a glass tank
- **VOID** whether lime at 850 to 1,000 °C takes C2F6 in seconds. Lab: 65% of PFOS fluorine to CaF2 at 600 °C in
  30 min; ~97.5% at 900 °C in 15 min (S29). In sludge, silica competes and capture gets worse
- Conflict, unresolved: operator says setting is untouched below 1% F in cement; lab work shows delay from 0.1% steps
- Conflict, unresolved: C2F6 needs 940 to 961 °C held evenly, ~1,180 °C peak in a pilot. The gap is mixing and cold lanes
- Conflict, unresolved: CF4 by heat alone, 1,440 °C (S3) against ~1,790 °C at 1 bar (S33) for 99.99% in 1 s. Settles it:
  Tsang's paper read whole, to see whether 1,440 °C counts flame hydrogen
- Not checked: fluorine content of the military foam. 0.3% is the foam Gladstone burned; its report lists brands at 0.2 to 2% total fluoride

## Sources

`full` read whole or the relevant section; `part` extracts; `abs` abstract only. PubMed-indexed items are marked PM.

| | source | read |
|---|---|---|
| S1 | NIST Chemistry WebBook, gas and solid heat-capacity fits, https://webbook.nist.gov/chemistry/ | full |
| S2 | Weber 2021, PFOS rate, https://doi.org/10.1021/acs.iecr.1c01504 | part |
| S3 | Tsang 1998, https://doi.org/10.1080/00102209808952095, as given in RIVM report 2021-0143, https://www.rivm.nl/bibliotheek/rapporten/2021-0143.pdf | part, second hand |
| S4 | Krug 2022, bond energies, CF4 and C2F6 in flames, https://doi.org/10.1080/10962247.2021.2021317 | part |
| S5 | According to PubMed: Smith 2024, fluorine balance, https://doi.org/10.1021/acs.est.3c10617 | full, PM |
| S6 | According to PubMed: Weber 2025, HFPO-DA pilot furnace, https://pmc.ncbi.nlm.nih.gov/articles/PMC12423959/ | part, PM |
| S7 | EU best-practice document, cement and lime, 2013, https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/CLM_Published_def_0.pdf | part |
| S8 | Yamashita and Tanaka 2011, mineralized clinker, https://www.jstage.jst.go.jp/article/cement/65/1/65_82/_pdf | part |
| S9 | Moir review of fluoride in clinker, with Sprung 1968 and Taiheiyo data (no open address held) | part, second hand |
| S10 | Kubota melting furnace: society paper 2025, https://www.jstage.jst.go.jp/article/jsmcwm/36/0/36_527/_pdf/-char/ja; releases https://www.kubota.com/news/2026/20260122-001120.html and https://www.kubota.co.jp/news/2026/20260616-001204.html | part, operator's own |
| S11 | US EPA, Aragonite and Port Arthur tests: webinar https://www.epa.gov/system/files/documents/2025-11/hwi-pfas-testing_october-webinar_508-compliant.pdf; report 600/R-25/172, https://cfpub.epa.gov/si/si_public_record_Report.cfm?dirEntryId=367138&Lab=CEMM | part |
| S12 | Baotou blast-furnace fluorine: slag limit https://www.pyrometallurgy.co.za/MoltenSlags1997/447-Hegui.pdf; gas https://ams.org.cn/EN/abstract/abstract12945.shtml (1959) | part |
| S13 | EU best-practice document, glass, 2013, https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/GLS_Adopted_03_2012_0.pdf; US EPA emission factors | part |
| S14 | US rule for taconite iron ore processing, 89 FR 16408, https://www.federalregister.gov/d/2024-02305 | part |
| S15 | US EPA interim guidance on PFAS destruction, 20 Apr 2026, https://www.epa.gov/system/files/documents/2026-04/2026-interim-guidance-on-pfas-destruction-and-disposal.pdf | part |
| S16 | Cement Australia, Gladstone foam trial report, https://www.agriculture.gov.au/sites/default/files/documents/fire-fighting-foam-low-level-trial-report.pdf | full, operator's own |
| S17 | Ryukyu Cement, Nago test burn, Nov 2022, https://ryukyucement.co.jp/wp/wp-content/uploads/2022/03/PFOA-PFOS1.pdf | full, operator's own |
| S18 | Calgon 2022 https://doi.org/10.1002/rem.21735 and 2026 https://doi.org/10.1002/rem.70093 | part, supplier's own |
| S19 | Japan environment ministry, carbon regeneration trial by Ecosize, 2025 to 26, https://www.env.go.jp/content/000405025.pdf | part, supplier's own |
| S20 | According to PubMed: Winchell 2024, sludge incinerator, https://doi.org/10.1002/wer.11009 | part, PM |
| S21 | Shields 2023, EPA pilot furnace, https://doi.org/10.1021/acsestengg.3c00098 | part |
| S22 | Kvande and Drabløs 2014, aluminium smelting, https://pmc.ncbi.nlm.nih.gov/articles/PMC4131935/ | part, PM |
| S23 | Rio Tinto potlining plant, 2016, https://icsoba.org/assets/files/publications/2016/AL23.pdf | part, operator's own |
| S24 | ICSOBA papers on potlining in cement: 2017 https://icsoba.org/assets/files/publications/2017/AL30%20-%20Discussion%20of%20Industrial%20Spent%20Potlining%20Treatment.pdf; 2019 https://icsoba.org/assets/files/publications/2019/AL05S.pdf; 2025, session AL73 | part, industry |
| S25 | USGS Mineral Commodity Summaries 2026, fluorspar, https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-fluorspar.pdf | full |
| S26 | US defense department PFAS disposal analysis, 13 Feb 2026 (read from a copy on a third party's site) | part |
| S27 | Conversio for the plastics trade group, fluoropolymer waste in Europe 2020, https://www.fluoropolymers.eu/wp-content/uploads/2026/06/10.-Fluoropolymer-waste-in-Europe-2020-ProK-1.pdf | part, industry |
| S28 | Ozone treaty destruction panel, April 2002, https://ozone.unep.org/sites/default/files/2019-05/TEAP02V3b%20%281%29.pdf; approved list, https://ozone.unep.org/treaties/montreal-protocol/meetings/thirtieth-meeting-parties/decisions/annex-ii-destruction-technologies-and-status-their-approval | part |
| S29 | According to PubMed: Wang 2011 https://doi.org/10.1016/j.jhazmat.2011.06.009, 2013 https://doi.org/10.1021/es305352p, 2015 https://doi.org/10.1021/es506234b | part, PM |
| S30 | US Bureau of Mines, potlining for fluorspar: 1982 https://stacks.cdc.gov/view/cdc/233966/cdc_233966_DS1.pdf; 1983 https://stacks.cdc.gov/view/cdc/233972; UK and US arc-furnace fluorspar figures (no address held) | part, dated |
| S31 | EU best-practice document, iron and steel, 2013, https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/IS_Adopted_03_2012.pdf (Bremen plastics injection) | part |
| S32 | Tschuikow-Roux 1965, C2F6 in a shock tube, k = 4.3×10¹⁷ exp(-(94,400 ± 4,000 cal)/RT) per s, https://doi.org/10.1063/1.1697118 | abs |
| S33 | Cobos and others 2023, CF4 rates in argon, https://pubs.acs.org/jpcafh/article/127/7/1697/328280/Influence-of-Molecular-Parameters-on-Rate | part |
