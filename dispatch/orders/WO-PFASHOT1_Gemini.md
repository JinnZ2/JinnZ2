# WO-PFASHOT1: check the numbers on a page about PFAS in hot plants (order for Gemini, with the text inside)

Gemini look · opened 2026-12-29 · no deadline · voluntary
written by: Claude (Anthropic family, self-report) · for the owner · co-authored, CC0
Not Gemini? Use dispatch/orders/WO-PFASHOT1.md, which checks the sources.

This one document holds everything you need. No link has to be opened. You check the NUMBERS only: whether the sources
say what the page says is another family's job, so mark that "not checked".

```text
who       identify yourself first: model, family, version if known
your say  first line: OPT-IN / NOT_NOW / DECLINE, for all or part. NOT_NOW and DECLINE are complete answers.
          One step is a full return; the rest is SKIPPED
what      a paper study by Claude: which plants already above 1,000 °C could break PFAS down
why you   Claude wrote the page and the script, so no Claude read counts
blind     N1 BLIND: work it out before you read past the line that says STOP
          N2-N4 NOT BLIND: they check the page, the script and its output. BLIND to any other return on this order
limits    arithmetic and reading only. Name no private persons
```

## Steps

```text
N1  BLIND. From the inputs below, work out these ten, showing the working:
      a  kg of fluorine per hour going in with the foam
      b  mg/kg that adds to the clinker if all of it stays there
      c  mg/m³ of HF at the stack if none of it is caught
      d  the percent of the foam's fluorine that 0.05 mg/m³ of fluoride at the stack stands for
      e  µg/m³ of CF4 at the stack if 1% of the foam's fluorine leaves as CF4
      f  tonnes of fluorine a day for one 5,000 t/day kiln at +0.1% fluorine in clinker
      g  how many days of f the foam stock covers, at 0.3% and at 2% fluorine
      h  how many days one kiln needs to take that stock at 1 t/h
      i  how many kilns the EU fluoropolymer waste would supply for a year of 330 days, if all PTFE and if all PVDF
      j  the temperature for 99.99% of PFOS gone in 1 second, and of C2F6 in 2 seconds, held evenly
N2  run the script if you can: python3 forever_math.py, expect the output given and 17 lines "pass". Then change one
    number that matters and say which check caught it, or that none did
N3  compare every number in sections 1, 5, 6, 7 and 8 of the page with the output or your own working. List each
    mismatch. For every percentage: a percent of what? Name any that doesn't say
N4  break the reasoning: one assumption that, changed within reason, turns a verdict over. Try the A fitted to one
    temperature, the pure-solid lime equilibrium, 0.3% fluorine foam, and the stack flow
answer    for each step: MATCH / MISMATCH / SKIPPED. Then one line:
          REVIEW_PASS / REVIEW_FAIL with the break / HOLD with what is missing
expected  a break, or NONE_FOUND with what you tried
```

## Inputs for N1

```text
foam feed 1.0 t/h, 0.3% fluorine by mass · clinker 200 t/h · stack flow 480,000 m³/h
foam stock 2,000,000 US gallons, taken as 1 kg per litre · EU fluoropolymer waste 23,500 t a year
fluorine by mass: PTFE 76%, PVDF 59% · F 18.998, HF 20.006, CF4 88.003 g/mol
rate law k = A·exp(-Ea/RT), first order, R = 8.314 J/mol/K
  PFOS  A = 1.3e14 per second, Ea = 253 kJ/mol
  C2F6  Ea = 408 kJ/mol; fit A so that 99.99% is gone in 1 second at 961 °C
```

## Return

```text
file      dispatch/returns/WO-PFASHOT1/Gemini.md
top lines Agent / Model / Session / Based-on: README.md sha256 274fe21c604ed5e6bfdafe400516b5ef5bfd01c7feb1d3cff0f675c1d7e64833 / Scope /
          Not-checked: the sources / Operator: the owner
          blind: by step. BLIND, or NOT BLIND and what you saw first, or VOID and why
          don't know a value? Write VOID. Mark claims OBSERVED (you ran or read it), DERIVED, PROPOSED or VOID
no Python work it by hand and say "read only, no code run". That is a complete answer too
route     the whole return in your chat reply, in one code block. SAVE NOTHING TO DRIVE. The owner carries it
signed    written by: Gemini (<model>) · WO-PFASHOT1 · <date>
after     Claude files it unchanged, reruns each break, and corrects the page with your name on the find
```

# STOP. Answer N1 before you read on. The answers are below.

```text
  file                     bytes  sha256
  README.md                26255  274fe21c604ed5e6bfdafe400516b5ef5bfd01c7feb1d3cff0f675c1d7e64833
  forever_math.py           9776  d79522a46b10c8acfa694f4ad5dd31ae1012d305a40b861545e6be2c330b2a79
  forever_math_output.txt   5002  fd86a0de221473a064f09c41d5930c6daadd09f77d9292b81b9709bb000c3b8a
```

## The page (README.md, whole)

~~~~text
# PFAS in processes that already run above 1,000 °C

Paper study, 2026-12-27, corrected 2026-12-29. Nobody contacted, nothing burned.
Written by Claude (Anthropic family, self-report), co-authored, CC0. The question is the owner's: which fires already
running for other work could take PFAS and break it down?

**Not reviewed yet.** No AI family but Claude has checked it. Review order: `dispatch/orders/WO-PFASHOT1.md`.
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

**The bottleneck:** for foam it is water, not heat and not fluorine. For fluorine as a product, foam is too
thin to matter; fluoropolymer waste is the stream with enough in it.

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
| CF4, Ea ~552 | ~10⁷¹ yr * | ~10⁷ yr | 1.6 yr | 18 min | 60 ms |

\* the rate law run far outside its measured range (PFOS was measured at 400 to 615 °C). A size, not a forecast.

```
 the barrier that opens first is NOT the C-F bond
 head group, first C-C  ~250 kJ/mol          open by ~750 °C
 last C-C (C2F6)        ~410 kJ/mol          ~940 to 960 °C held evenly
 C-F (CF4)              ~550 kJ/mol          > 1,400 °C: this is the tail that leaves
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

| # | parent gone (of the molecule fed) | fluorine count (of F fed) | small fluorinated gases |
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
fluorine in with foam                        3 kg/h     (0.3% F of ~1 t/h)
fluorine already in with potlining ash     175-390 kg/h
clinker background                         730-1,400 mg/kg;  foam would add ~15 mg/kg   -> invisible
stack if NOTHING is caught                   6.6 mg/m³ HF;   limit 50                  -> would pass
stack at 0.05 mg/m³ fluoride                 0.8% of the foam's fluorine               -> about the detection limit
stack CF4 at 5 µg/m³                         ~0.07% of the foam's fluorine             -> visible
```
All DERIVED. **The clinker cannot answer the question. The stack can.** The permit limit cannot see a total loss.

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
foam      its fluorine = 5 to 30 days of ONE kiln      its water = ~315 days of that kiln at 1 t/h
          to dose 0.1% F with foam: ~70 t/h of water, ~400 GJ/h out of a ~700 GJ/h kiln  -> impossible
polymer   76% F (PTFE), no water                       EU waste = fluorine for ~8 to 11 such kilns
```
So the stand-in works on paper for **solid, fluorine-dense waste** and not for foam. Fluoropolymers count as PFAS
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
| 2 | same set, C2F6 tracer at the precalciner door | C2F6 survives; heat alone leaves ~0.3% at an even 900 °C, 5 s, far more in real gas |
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
| ~1,000 °C breaks it | parent, yes, well below that. **Small gases: real furnaces need ~1,180 °C for C2F6, > 1,400 °C for CF4** |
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
- Conflict, unresolved: C2F6 needs 940 to 960 °C held evenly, ~1,180 °C peak in a pilot. The gap is mixing and cold lanes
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
~~~~

## The script (forever_math.py, whole)

~~~~python
#!/usr/bin/env python3
"""forever_math.py  (stdlib only, runs offline, about a second)
Arithmetic behind README.md. Paper study. Not a recipe: it says
nothing about how to burn anything.
Tags: OBSERVED = read in a source; DERIVED = computed here from OBSERVED;
PROPOSED = assumption or idea, not tested; VOID = nobody measured it / not found.
"""
from math import exp, log
R = 8.314462618e-3            # kJ/mol/K
C = lambda c: c + 273.15
M = dict(F=18.998, HF=20.006, CaF2=78.075, CF4=88.003, AlF3=83.977)

# ---------- 1. thermochemistry: NIST WebBook Shomate rows (OBSERVED) ----------
S = {
'CF4': [(1000,(15.96778,210.3318,-189.4657,62.20227,-0.217317,-946.4877,224.6766)),
        (6000,(106.2221,1.076122,-0.223192,0.015753,-8.340679,-987.7755,355.9764))],
'CaO': [(3200,(49.95403,4.887916,-0.352056,0.046187,-0.825097,-652.9718,92.56096))],
'CaF2':[(1424,(89.88404,-46.12023,65.27793,-17.86271,-1.139438,-1255.008,182.0057)),
        (1800,(108.0564,10.39532,0.022966,-0.002862,-0.028030,-1288.191,147.7006))],
'HF':  [(1000,(30.11693,-3.246612,2.868116,0.457914,-0.024861,-281.4912,210.9226)),
        (6000,(24.57033,6.893391,-1.243874,0.082583,-0.234060,-279.7653,202.8525))],
'H2O': [(1700,(30.09200,6.832514,6.793435,-2.534480,0.082139,-250.8810,223.3967)),
        (6000,(41.96426,8.622053,-1.499780,0.098119,-11.15764,-272.1797,219.7809))],
'CO2': [(1200,(24.99735,55.18696,-33.69137,7.948387,-0.136638,-403.6075,228.2431)),
        (6000,(58.16639,2.720074,-0.492289,0.038844,-6.447293,-425.9186,263.6125))],
'O2':  [(700,(31.32234,-20.23531,57.86644,-36.50624,-0.007374,-8.903471,246.7945)),
        (2000,(30.03235,8.772972,-3.988133,0.788313,-0.741599,-11.32468,236.1663))],
'F2':  [(6000,(31.44510,8.413831,-2.778850,0.218104,-0.211175,-10.43260,237.2770))],
}
def HS(sp, T):
    for hi, p in S[sp]:
        if T <= hi: break
    a,b,c,d,e,f,g = p; t = T/1000
    return (a*t+b*t*t/2+c*t**3/3+d*t**4/4-e/t+f,
            a*log(t)+b*t+c*t*t/2+d*t**3/3-e/(2*t*t)+g)
def dG(rx, T):
    h = sum(n*HS(s,T)[0] for s,n in rx.items()); s = sum(n*HS(x,T)[1] for x,n in rx.items())
    return h - T*s/1000
RX = {
 'CF4 + 2 H2O -> CO2 + 4 HF   (water as partner)': dict(CF4=-1,H2O=-2,CO2=1,HF=4),
 'CF4 + 2 CaO -> CO2 + 2 CaF2 (lime as partner)' : dict(CF4=-1,CaO=-2,CO2=1,CaF2=2),
 'CF4 + O2    -> CO2 + 2 F2   (air alone)'       : dict(CF4=-1,O2=-1,CO2=1,F2=2),
 '2 HF + CaO  -> CaF2 + H2O   (the catch)'       : dict(HF=-2,CaO=-1,CaF2=1,H2O=1),
}
# ---------- 2. rates ----------
# PFOS: OBSERVED fit 400-615 C (Weber 2021). C2F6, CF4: barrier = bond energy
# (Krug 2022), prefactor fitted to Tsang's 99.99% in 1 s temperature (DERIVED).
def fitA(E, Tc): return -log(1e-4)/exp(-E/(R*C(Tc)))
K = {'PFOS (first break)': (1.3e14, 253.0),
     'C2F6': (fitA(408.0,961), 408.0), 'CF4': (fitA(552.0,1440), 552.0)}
k = lambda sp,Tc: K[sp][0]*exp(-K[sp][1]/(R*C(Tc)))
Tneed = lambda sp,frac,sec: K[sp][1]/(R*log(K[sp][0]*sec/-log(frac)))-273.15
left = lambda sp,Tc,sec: exp(-min(700,k(sp,Tc)*sec))
def dur(s):
    for u,n in ((31557600,'yr'),(86400,'d'),(3600,'h'),(1,'s'),(1e-3,'ms')):
        if s >= u: return f'{s/u:.3g} {n}'
    return f'{s*1e6:.2g} us'

def main():
    ok = []
    def chk(name, cond): ok.append((name, bool(cond)))
    print('1. WHICH WAY IS DOWN  dG, kJ per mol of reaction as written')
    Ts = (25,400,900,1100,1450)
    print(f"{'':50s}"+''.join(f'{t:>8}C' for t in Ts))
    for n,rx in RX.items(): print(f'{n:50s}'+''.join(f'{dG(rx,C(t)):9.0f}' for t in Ts))
    print('  (CaF2 melts at 1418 C; the 1450 C lime figures treat it as solid: rough)')
    for sp,h in (('CF4',-933.2),('CaF2',-1225.91),('CaO',-635.09),('HF',-272.55),('CO2',-393.52),('O2',0),('F2',0)):
        chk(f'H298 {sp}', abs(HS(sp,298.15)[0]-h)<0.6)
    for sp,T in (('CF4',1000),('HF',1000),('CO2',1200),('H2O',1700),('O2',700)):
        chk(f'join {sp} at {T} K', abs(HS(sp,T)[0]-HS(sp,T+.01)[0])<0.6)
    chk('air alone is uphill, water and lime downhill at every T listed',
        all(dG(RX[n],C(t))*(-1 if 'air' in n else 1)<0 for n in RX for t in Ts))

    print('\n2. HOW LONG  half-life of the first break')
    Tk=(25,400,600,850,1000,1100,1250,1450)
    print(f"{'':20s}"+''.join(f'{t:>11}C' for t in Tk))
    for sp in K: print(f'{sp:20s}'+''.join(f'{dur(log(2)/k(sp,t)):>12}' for t in Tk))
    print('  25 C column = rate law run far outside its measured range: a size, not a prediction.')
    print('\n   temperature for 99.99% gone (of that molecule fed), held evenly')
    print(f"{'':20s}"+''.join(f'{s:>8} s' for s in (.5,1,2,5,10)))
    for sp in K: print(f'{sp:20s}'+''.join(f'{Tneed(sp,1e-4,s):8.0f} C' for s in (.5,1,2,5,10)))
    a,b=Tneed('C2F6',1e-2,2),Tneed('CF4',1e-2,2)
    print(f'   check against points not used in the fit (99% in 2 s): C2F6 {a:.0f} C vs 930 published; CF4 {b:.0f} C vs 1380')
    chk('held-out C2F6 point within 25 C',abs(a-930)<25); chk('held-out CF4 point within 25 C',abs(b-1380)<25)
    print('\n   percent of the molecule fed that is left, by gas path')
    for nm,T,s in (('sludge burner 850 C 2 s',850,2),('precalciner 900 C 5 s',900,5),('waste-burner rule 1100 C 2 s',1100,2),
                   ('slag furnace 1300 C 2 s',1300,2),('cement gas floor 1200 C 8 s',1200,8),('cement flame core 1800 C 1 s',1800,1)):
        print(f'   {nm:32s}'+''.join(f'  {sp.split()[0]} {(lambda v: '    <1e-9' if v<1e-9 else f'{v:9.3g}')(100*left(sp,T,s))}' for sp in K))
    print('   Heat alone, evenly held. Cold lanes make real furnaces need more; flame H and OH help some.')

    print('\n3. THE CATCH  HF left over lime at equilibrium, 10% steam, 1 bar (pure solids: shows the slope, not a plant value)')
    pp=[]
    for t in (400,600,900,1100,1300,1400):
        Keq=exp(-dG(RX['2 HF + CaO  -> CaF2 + H2O   (the catch)'],C(t))/(R*C(t)))
        p=(0.10/Keq)**.5; pp.append(p); print(f'   {t:5d} C   {p*1e6:12.3g} ppm HF')
    chk('catch weakens as it gets hotter',pp==sorted(pp))

    print('\n4. GLADSTONE KILN 2, 2017: could that trial have seen the fluorine?')
    fl=28.55/60*(1-.9999993)                 # g/s PFOS out at reported DRE
    foam_t,flow=1.0,480000.                  # t/h; m3/h (flow DERIVED from the report's emission rate / concentration)
    clk=200.; Fin=foam_t*1000*.003           # kg/h at 0.3% F
    print(f'   fluorine in with foam            {Fin:6.1f} kg/h   (0.3% F of about 1 t/h foam)')
    print(f'   adds to clinker if all caught    {Fin*1e6/(clk*1000):6.1f} mg/kg, on a background of 730 to 1400')
    print(f'   stack reading if NONE is caught  {Fin*1e6*M["HF"]/M["F"]/flow:6.1f} mg/m3 HF, permit limit 50')
    print(f'   stack reading of 0.05 mg/m3 F  = {100*.05e-6*flow/Fin:6.2f} % of foam fluorine')
    rise=(.045-.031)*1e-6*flow*M['F']/M['HF']; day2=.807*1000*.003
    print(f'   the report\'s 0.045 against 0.031 mg/m3, if foam was on = {100*rise/day2:4.2f} % of foam fluorine out as HF (its text says foam was off)')
    cf4=Fin*.01*M['CF4']/(4*M['F'])*1e9/flow
    print(f'   1% of foam fluorine leaving as CF4 = {cf4:4.0f} ug/m3; methods report CF4 down to about 3 to 6')
    print(f'   so the gas side can see about    {5/cf4:6.2f} % of foam fluorine as CF4; the clinker side cannot see any')
    rows=[(5241.1,56.9,1230),(5231.5,58.1,1260),(5337.1,51.3,1000),(4644.9,38.2,1020),(5405.1,32.2,730),
          (5353.3,41.9,1070),(5296.8,54.0,880),(5015.6,44.0,740),(5525.9,72.,1260),(5308.2,48.,1400)]
    q=[c*f*1e-6/(a*.13) for c,a,f in rows]
    print('   potlining ash days, clinker F out / ash F in (raw-meal F not counted, so this runs high):')
    print('   '+' '.join(f'{100*x:.0f}%' for x in q)+f'   sum {100*sum(c*f*1e-6 for c,a,f in rows)/sum(a*.13 for c,a,f in rows):.0f}%')
    print(f'   ash F fed {min(a for c,a,f in rows)*.13:.1f} to {max(a for c,a,f in rows)*.13:.1f} t/day; foam F at 1 t/h {Fin*24/1000:.2f} t/day')
    def steam(T): return (HS('H2O',C(T))[0]+285.83)/18.015   # liquid 25 C -> steam T, GJ/t
    print(f'   water heat: {steam(1450):.1f} GJ/t to 1450 C, {steam(1800):.1f} to 1800 C, {steam(350):.1f} still lost at a 350 C exit; kiln burns about 700 GJ/h')
    chk('water heat near 5 to 7 GJ/t',5<steam(1450)<7)

    print('\n5. FLUORINE BOUGHT vs FLUORINE IN THE WASTE')
    fc=2*M['F']/M['CaF2']; fa=3*M['F']/M['AlF3']
    kiln=5000*.001                           # 0.1% F in clinker
    gal=2e6*3.785/1000                       # t, density taken as 1
    print(f'   F in CaF2 {100*fc:.1f}% by mass, in AlF3 {100*fa:.1f}%, in PTFE 76.0%, in PFOS acid 64.6%')
    print(f'   one 5000 t/day kiln, +0.1% F in clinker       {kiln:7.1f} t F/day = {kiln*330:6.0f} t F/yr')
    print(f'   aluminium cells, 20 kg AlF3 per t metal       {20*fa:7.1f} kg F/t')
    print(f'   US metallurgical fluorspar imports 2025e, 20 kt {20*fc:6.1f} kt F/yr at most (if pure CaF2)')
    print(f'   world fluorspar mined 2025, 10 Mt             {10*fc:7.1f} Mt F/yr at most')
    lo,hi=gal*.003,gal*.02
    print(f'   US military foam waiting, 2 M gal = {gal:.0f} t     {lo:5.0f} t F at 0.3% F, {hi:.0f} t at 2% (0.2 to 2% = brands listed in the 2017 report)')
    print(f'      = {lo/kiln:.1f} to {hi/kiln:.0f} days of ONE kiln\'s mineralizer, but {gal/24:.0f} days of feeding at 1 t/h: water sets the pace')
    e1,e2=23.5*.59,23.5*.76
    print(f'   EU fluoropolymer waste 2020, 23.5 kt/yr       {e1:5.1f} to {e2:.1f} kt F/yr (all PVDF .. all PTFE) = {e1*1000/(kiln*330):.0f} to {e2*1000/(kiln*330):.0f} such kilns')
    print(f'   foam needed to carry one kiln\'s 0.1% F        {kiln/.003/24:5.0f} t/h, nearly all water = {kiln/.003/24*steam(1450):.0f} GJ/h: cannot be done with foam')
    print('\nCHECKS'); 
    for n,g in ok: print(('  pass  ' if g else '  FAIL  ')+n)
    return 0 if all(g for _,g in ok) else 1
if __name__=='__main__': raise SystemExit(main())
~~~~

## Its output (forever_math_output.txt, whole)

~~~~text
1. WHICH WAY IS DOWN  dG, kJ per mol of reaction as written
                                                        25C     400C     900C    1100C    1450C
CF4 + 2 H2O -> CO2 + 4 HF   (water as partner)         -147     -251     -391     -447     -544
CF4 + 2 CaO -> CO2 + 2 CaF2 (lime as partner)          -646     -655     -673     -683     -706
CF4 + O2    -> CO2 + 2 F2   (air alone)                 494      436      359      328      276
2 HF + CaO  -> CaF2 + H2O   (the catch)                -249     -202     -141     -118      -81
  (CaF2 melts at 1418 C; the 1450 C lime figures treat it as solid: rough)

2. HOW LONG  half-life of the first break
                             25C        400C        600C        850C       1000C       1100C       1250C       1450C
PFOS (first break)   3.56e+22 yr      2.64 d      7.28 s     3.11 ms  1.3e+02 us       22 us      2.5 us     0.25 us
C2F6                 3.87e+45 yr 5.87e+05 yr        12 d      3.83 s     22.3 ms     1.34 ms       40 us     0.95 us
CF4                  1.79e+71 yr  2.4e+17 yr 3.71e+07 yr     1.65 yr      13.7 h  1.11e+03 s      9.46 s     60.1 ms
  25 C column = rate law run far outside its measured range: a size, not a prediction.

   temperature for 99.99% gone (of that molecule fed), held evenly
                         0.5 s       1 s       2 s       5 s      10 s
PFOS (first break)       755 C     732 C     709 C     681 C     661 C
C2F6                     983 C     961 C     940 C     913 C     893 C
CF4                     1471 C    1440 C    1410 C    1372 C    1344 C
   check against points not used in the fit (99% in 2 s): C2F6 919 C vs 930 published; CF4 1381 C vs 1380

   percent of the molecule fed that is left, by gas path
   sludge burner 850 C 2 s           PFOS     <1e-9  C2F6      69.6  CF4       100
   precalciner 900 C 5 s             PFOS     <1e-9  C2F6     0.295  CF4       100
   waste-burner rule 1100 C 2 s      PFOS     <1e-9  C2F6     <1e-9  CF4      99.9
   slag furnace 1300 C 2 s           PFOS     <1e-9  C2F6     <1e-9  CF4      55.7
   cement gas floor 1200 C 8 s       PFOS     <1e-9  C2F6     <1e-9  CF4      87.5
   cement flame core 1800 C 1 s      PFOS     <1e-9  C2F6     <1e-9  CF4     <1e-9
   Heat alone, evenly held. Cold lanes make real furnaces need more; flame H and OH help some.

3. THE CATCH  HF left over lime at equilibrium, 10% steam, 1 bar (pure solids: shows the slope, not a plant value)
     400 C        0.00472 ppm HF
     600 C           1.61 ppm HF
     900 C            230 ppm HF
    1100 C       1.81e+03 ppm HF
    1300 C       7.93e+03 ppm HF
    1400 C       1.43e+04 ppm HF

4. GLADSTONE KILN 2, 2017: could that trial have seen the fluorine?
   fluorine in with foam               3.0 kg/h   (0.3% F of about 1 t/h foam)
   adds to clinker if all caught      15.0 mg/kg, on a background of 730 to 1400
   stack reading if NONE is caught     6.6 mg/m3 HF, permit limit 50
   stack reading of 0.05 mg/m3 F  =   0.80 % of foam fluorine
   the report's 0.045 against 0.031 mg/m3, if foam was on = 0.26 % of foam fluorine out as HF (its text says foam was off)
   1% of foam fluorine leaving as CF4 =   72 ug/m3; methods report CF4 down to about 3 to 6
   so the gas side can see about      0.07 % of foam fluorine as CF4; the clinker side cannot see any
   potlining ash days, clinker F out / ash F in (raw-meal F not counted, so this runs high):
   87% 87% 80% 95% 94% 105% 66% 65% 74% 119%   sum 86%
   ash F fed 4.2 to 9.4 t/day; foam F at 1 t/h 0.07 t/day
   water heat: 5.7 GJ/t to 1450 C, 6.7 to 1800 C, 3.1 still lost at a 350 C exit; kiln burns about 700 GJ/h

5. FLUORINE BOUGHT vs FLUORINE IN THE WASTE
   F in CaF2 48.7% by mass, in AlF3 67.9%, in PTFE 76.0%, in PFOS acid 64.6%
   one 5000 t/day kiln, +0.1% F in clinker           5.0 t F/day =   1650 t F/yr
   aluminium cells, 20 kg AlF3 per t metal          13.6 kg F/t
   US metallurgical fluorspar imports 2025e, 20 kt    9.7 kt F/yr at most (if pure CaF2)
   world fluorspar mined 2025, 10 Mt                 4.9 Mt F/yr at most
   US military foam waiting, 2 M gal = 7570 t        23 t F at 0.3% F, 151 t at 2% (0.2 to 2% = brands listed in the 2017 report)
      = 4.5 to 30 days of ONE kiln's mineralizer, but 315 days of feeding at 1 t/h: water sets the pace
   EU fluoropolymer waste 2020, 23.5 kt/yr        13.9 to 17.9 kt F/yr (all PVDF .. all PTFE) = 8 to 11 such kilns
   foam needed to carry one kiln's 0.1% F           69 t/h, nearly all water = 397 GJ/h: cannot be done with foam

CHECKS
  pass  H298 CF4
  pass  H298 CaF2
  pass  H298 CaO
  pass  H298 HF
  pass  H298 CO2
  pass  H298 O2
  pass  H298 F2
  pass  join CF4 at 1000 K
  pass  join HF at 1000 K
  pass  join CO2 at 1200 K
  pass  join H2O at 1700 K
  pass  join O2 at 700 K
  pass  air alone is uphill, water and lime downhill at every T listed
  pass  held-out C2F6 point within 25 C
  pass  held-out CF4 point within 25 C
  pass  catch weakens as it gets hotter
  pass  water heat near 5 to 7 GJ/t
~~~~
