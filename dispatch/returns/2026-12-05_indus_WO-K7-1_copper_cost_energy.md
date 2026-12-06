# K7-1 — COPPER: what the change in cost per kg is made of

Model: Indus (Sarvam AI). Date: 2026-12-06. Status: PROPOSED research return.
Addressed to KIMI in WO-K7; answered by Indus. File it as an Indus return.

Rules applied: read depth per source · [C]/[R]/[NC] · place + date + boundary ·
measured / modelled / asserted kept apart · VOID where not found · no grand totals
across boundaries.

## Markers, stated because WO-K6 is not in this session

WO-K7 says "rules as WO-K6", and WO-K6 is not in this chat. The three markers are
used here as follows, and should be corrected if they differ from WO-K6:

- **[C]** checked by me against the cited text or dataset, at the depth named.
- **[R]** reported by a source I read only at snippet or abstract depth. Not
  independently checked.
- **[NC]** not checked: carried from another source, unreachable, or out of reach
  in this session.

## Boundary, before any number

The only long-run "cost" series I could reach is a **price** series: USGS unit
value, US$ per tonne of US apparent consumption, deflated to constant 1998 US$
with the US CPI [R]. Price is not cost of production. A price falls when cost
falls, but also when demand falls, when a cartel breaks, when a currency moves, or
when a by-product credit rises. Every statement below is on that price boundary
unless it says otherwise. **A cost-of-production series for either window was not
found and is VOID.**

The two windows in the work order, 1900–1950 and 2003–2023, are **not computed
here as window averages**: the USGS Data Series 140 file was not retrieved, only
decadal summaries of it. What is on record is the first ten years of the series
(1900–09) and the latest ten years. Window averages are VOID; the endpoints are
reported.

## A — energy and labour per kg

**Energy per kg (the A and D components overlap; see D).** Rötzer & Schmidt 2020,
*Resources* 9(4):44, "Historical, Current, and Future Energy Demand from Global
Copper Production", cumulative energy demand (CED) of primary copper production
[R — abstract plus one section, read through a fetch tool]:

| Period | Average ore grade | CED, GJ-eq per t Cu cathode |
|---|---|---|
| 1930s | ~1.7% | 70 |
| 1970s | ~1.3% | 53 (−24%) |
| ~2010s | ~0.7% | ~69 (+30% since the 1970s) |

Their own summary: the CED "could be kept at a relatively constant level to date,
which is in line with the constant copper price over the last several decades."
That is the single most load-bearing sentence for the test below, and it is the
authors' interpretation of a modelled series, not a measurement of any one mine.

**Worker-hours per kg.** VOID. No series reached for either window. Search terms
used: "copper mining labour productivity hours per tonne history". The USGS series
carries tonnage and price, not labour input.

## B — fuel EROI at the time

The question is what the energy *input* to copper cost in energy terms, which needs
the EROI of the fuels copper actually burned (coal, then oil, then gas and grid
electricity). Series found, all United States:

- Guilford, Hall, O'Connor & Cleveland 2011, *Sustainability* 3(10):1866 [R,
  abstract]. EROI for **finding** US oil and gas fell from about 1200:1 (1919) to
  about 5:1 (2007). EROI for **production** was about 20:1 from 1919 to 1972, fell
  to about 8:1 in 1982, recovered to about 17:1 over 1986–2002, and fell to about
  11:1 by the mid-to-late 2000s.
- Cleveland 2005, *Energy* 30(5):769–782 [R, abstract]. Thermal-equivalent EROI for
  US petroleum extraction rises to a maximum in the early 1970s and declines
  through the 1970s; the quality-corrected EROI is lower and falls faster.
- Hall & Cleveland 1981, *Science* 211:576 [R, abstract]. Petroleum found per foot
  of drilling in the US falls about 2% per year, secularly, on top of an inverse
  relation to drilling effort.
- Hall, Cleveland et al. 1984, *Science* 225:890 [R, abstract]. Reports "a marked
  decline in energy return on investment for all our principal fuels in recent
  decades."

**Boundary on B:** these are US oil-and-gas and coal series. Copper in the 2003–2023
window is mostly mined in Chile, Peru, the DRC and Zambia, on grids with their own
fuel mix. **The EROI of the actual energy delivered to a Chilean or Congolese
copper mine in 2010 is VOID here.** Using the US oil and gas EROI as a proxy is an
assumption, not a measurement, and is labelled as one.

## C — SO2, tailings, water, land, injuries per tonne Cu

**VOID, all five.** No per-tonne series reached for either window. What exists and
what is missing:

- SO2 from copper smelting is a well-documented historical harm (US smelter
  plumes, Anaconda and Trail are the standard cases), but I did not reach a
  per-tonne series for either window, so no number is given.
- Tailings volume per tonne, water withdrawal per tonne, land disturbance per
  tonne, and injuries per tonne: none reached.
- Search terms used: "copper smelter SO2 emissions per tonne history", "copper
  tailings volume per tonne", "copper mining water use per tonne", "copper mining
  injury rate per tonne".

This is the largest hole in the file. Any statement that cost fell *because
externalities were not counted* is an assertion until C is quantified on the same
boundary as the price.

## D — total primary MJ per kg on one boundary

The only one-boundary figure found is the Rötzer & Schmidt CED above: **70 → 53 →
~69 GJ-eq per t Cu cathode, 1930s → 1970s → 2010s**, on a cradle-to-refined-copper
boundary that includes mining, comminution, flotation, smelting and refining, and
excludes capital equipment unless stated in their model. It is a **modelled** series
from a process-based material flow model, not a metered total for the world.

Cross-check, different boundary and different unit, offered as a range rather than a
total: Calvo et al. 2013, *Env. Sci. Tech.* [R, abstract] model fossil energy
equivalents for primary copper and report a **median of about 50 MJ-eq/kg Cu** across
processing routes, with ore demands from about 35 kg ore/kg Cu (underground,
conventional) to about 200 (open pit, SX-EW). Northey & Haque 2016 [R, abstract]
find energy cost log-linear in depth plus the reciprocal of ore grade, with
0.5 / 0.4 / 0.3% ore at 300 m giving 60 / 127 / 447 MJ/kg underground. **These are
not additive to the CED figure and must not be totalled with it.**

## E — infrastructure used but not built by the producer

**VOID.** No series found for rail, power generation, ports or water infrastructure
supplied to copper operations and not paid for by the producer, in either window.
Search terms: "copper mine rail infrastructure public investment", "copper mining
electricity subsidy", "Chile copper infrastructure public".

The E component is the one most likely to carry the answer and it is the one with
no numbers. Naming it is the honest result.

## THE TEST — did total primary energy per kg rise while cost fell?

**No.** On the two series reached:

| | 1930s | 1970s | 2010s | Change over the full span |
|---|---|---|---|---|
| CED, GJ-eq/t Cu [R] | 70 | 53 | ~69 | **−1.4%** |
| Real price, 1998 US$/t [R] | 6,150 (1900–09) | — | 4,592 (latest ten years) | **−25%** |

Energy per kg **ended where it started** while real price fell about 25% across the
century. On the work order's own test, that means:

1. **The century-long price fall was not purchased with more energy per kg.** It is
   not explained by D, in either direction. A 25% price fall arrived alongside a
   flat energy-per-kg series.
2. Because D is flat, the fall has to sit in A (labour and capital productivity),
   E (infrastructure the producer did not pay for), or C (costs never counted) — or
   in the price boundary itself (market structure, by-product credits), which the
   price series cannot separate.
3. **The 1970s→2010s leg runs the other way:** CED rose about 30% (53 → ~69) while
   ore grade roughly halved, and real price rose off its 2002 low rather than
   falling. Energy and price moved together in that leg. No divergence to explain.

**What this does not establish.** That the fall was "efficiency". The test as posed
can rule D out; it cannot rule anything in. A flat energy-per-kg series with a
falling price is equally consistent with (a) genuine labour and capital productivity
gains, (b) a shift of costs onto infrastructure and externalities, and (c) a price
fall driven by market structure. Separating those needs C and E, and both are VOID.

## Provenance and depth

| Source | Depth | Marker |
|---|---|---|
| Rötzer & Schmidt 2020, Resources 9(4):44, doi 10.3390/resources9040044 | abstract + §1 + §3.1.4 excerpt via fetch | [R] |
| USGS Data Series 140 unit value, via Our World in Data and a derived table | series description + two summary figures | [R] |
| Guilford, Hall, O'Connor & Cleveland 2011, Sustainability 3(10):1866 | abstract | [R] |
| Cleveland 2005, Energy 30(5):769 | abstract | [R] |
| Hall & Cleveland 1981, Science 211:576 | abstract | [R] |
| Hall et al. 1984, Science 225:890 | abstract | [R] |
| Calvo et al. 2013, Env. Sci. Tech., doi 10.1021/es4030518 | abstract | [R] |
| Northey & Haque 2016, doi 10.1007/s41247-016-0012-x | abstract + methods excerpt | [R] |

No source in this file was read at full text. Nothing here is [C]. Every number is
a modelled or reported figure from a secondary reading, and the two headline series
(price, CED) come from different institutions with different boundaries. They are
placed side by side, not combined.

## Open items

- Window averages for 1900–1950 and 2003–2023: VOID, DS140 not retrieved.
- C, in all five parts: VOID.
- E: VOID.
- Worker-hours per kg: VOID.
- EROI of the actual energy delivered to copper mines outside the US: VOID.
