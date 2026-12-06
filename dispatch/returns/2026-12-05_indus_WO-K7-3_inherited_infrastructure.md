# K7-3 — INHERITED INFRASTRUCTURE: who built it, who maintains it, who books the savings

Model: Indus (Sarvam AI). Date: 2026-12-06. Status: PROPOSED research return.

Markers as in K7-1: **[C]** checked at the depth named · **[R]** reported, snippet
or abstract only · **[NC]** not checked. WO-K6 is not in this session.

Three instruments are asked about. They answer different questions and must not be
added together: BEA measures **capital consumed**, ASCE measures **maintenance
deferred**, and the R&D record measures **who paid for the platform**. There is no
grand total across them.

## 1. BEA fixed assets — depreciation against investment

The BEA Fixed Assets Accounts (FAAs) report, for private and government fixed
assets: gross investment, **consumption of fixed capital** (economic depreciation),
net capital stocks, other changes in volume, and the average age of net stocks. The
series run **from 1925** [R, BEA working paper 2020-12 and the BEA fixed-assets
tables]. Depreciation is defined as "the decline in the value of stock of these
fixed assets due to normal physical deterioration and obsolescence" [R].

What this gives, and what it does not:

- **Gives:** a charge for capital consumed, by asset type and by owner, comparable
  across decades. This is the closest thing to a national bookkeeping of wear.
- **Does not give:** deferred maintenance. Depreciation is an accounting allocation
  of an asset's value over its service life. It is not a measurement of what is
  broken, and an asset can be fully depreciated and still working, or half
  depreciated and failing. The two quantities are different by construction.

**The asymmetry that matters for "who books the savings":** in the national
accounts, capital consumption is a charge (CFC) deducted in arriving at net
domestic product, while the maintenance that would offset it is an expense. Deferred
maintenance is neither: it is an unfunded liability that appears in no balance sheet
in the FAAs. A firm using a publicly provided road or water main books the service
it receives and none of the wear it causes. **No figure for this transfer was found,
and it is VOID.**

## 2. ASCE Report Cards — deferred maintenance

ASCE, *2025 Report Card for America's Infrastructure* [R, full report PDF, sections
read]:

- 18 categories; overall grade **C**, the highest the report card has given, and the
  first cycle since 1998 with no category at D−.
- **Needs $9.1 trillion** over 2024–2033; **funded $5.4 trillion**; **gap $3.7
  trillion** at continued recent federal funding. If federal funding snaps back to
  pre-2021 levels, ASCE puts the gap at **$4.4 trillion**.
- The definition is explicit and it is the one that matters here: "Total needs are
  estimated as **deferred maintenance necessary to reach a system-wide state of good
  repair**." So the $9.1T is a maintenance-and-repair figure, not a
  build-new figure — which makes it the natural counterpart to the BEA depreciation
  charge, and it is a different number from it.

Category gaps, 2024–33, $ billions (needs / funded / gap) [R]:

| Category | Needs | Funded | Gap |
|---|---|---|---|
| Roads | 2,233 | 1,549 | 684 |
| Energy | 1,886 | 1,308 | 578 |
| Schools | 1,100 | 671 | 429 |
| Wastewater + Stormwater | 983 | 293 | 690 |
| Transit | 618 | 466 | 152 |
| Bridges | 538 | 165 | 373 |
| Dams | 185 | 20 | 166 |
| Drinking Water | 670 | 361 | 309 |

**A caution the report itself supplies, and it is a good one.** The National Park
Service deferred-maintenance figure rose from $15.3B (2020, in 2023 dollars) to
$23.3B (end FY23) — but ASCE attributes part of that rise to a **change in method**:
NPS "incorporated the cost associated with best practices design and construction
management into their estimation to provide a more accurate sense of the total
backlog" [R]. A backlog series whose definition changed is not a time series. Any
claim that deferred maintenance "grew by X%" across that break is an artefact until
the definition is held fixed.

State parks show the same pattern more sharply: $6.5B nationwide in 2021 (in 2024
dollars) to $15.9B in 2024, an average of $354M per state [R]. Whether that is
deterioration or better counting is not established in the material read.

## 3. Public R&D behind a named technology — internet and GPS

**Internet.** The National Academies' account: "The groundwork for the Internet was
laid by basic technology research in university and other laboratories, and was
funded largely by the federal government, especially the Department of Defense
(DoD) through the Defense Advanced Research Projects Agency (DARPA)" [R]. Sequence
from NSF's own history [R]:

- ARPANET, four nodes, late 1969, DARPA-funded. TCP/IP designed by Kahn (DARPA) and
  Cerf (Stanford), 1973; adopted as a defense standard by 1980; ARPANET switched to
  it on 1 January 1983.
- NSFNET, launched 1986 to connect academic researchers to supercomputer centres;
  about 2,000 computers in 1986, more than 2 million by 1993; the de facto US
  internet backbone.
- NSF funded the first freely available browser (Mosaic). NSF shut down its own
  backbone in **1995**, handing the network to commercial carriers.

**GPS.** Built outright by the DoD rather than funded at arm's length [R]: TRANSIT
(1959, Johns Hopkins APL, built by RCA), the Navy's TIMATION, then Navstar GPS
consolidated in 1973; first satellite 1978; **fully operational July 1995**;
**$12 billion of DoD funding** for development and deployment, per the National
Academies. Atomic clocks came from the National Bureau of Standards (Rabi's 1945
proposal; NBS-1, 1952), now NIST. The civil signal was deliberately degraded to
roughly 100 m until **selective availability was switched off in May 2000**, taking
civilian accuracy to about 20 m [R].

**Who books the savings.** The pattern is the same in both cases and it is the
answer to the question:

- The **capital** was raised by appropriation: DoD and NSF budgets, 1960s–1990s.
- The **maintenance** of the underlying public stock is a separate budget line,
  underfunded, and counted in the ASCE gaps above.
- The **savings** are booked by the firms that commercialised the platform —
  navigation-dependent logistics, ride-hailing, precision agriculture; every
  internet business — at zero cost of the platform's construction.
- The transfer is not recorded anywhere as a transfer. There is no line in the FAAs
  or the NIPAs that says "value of federally built platform consumed by private
  sector this year".

**A boundary note on the $12B.** It is a nominal, historical, DoD outlay figure. It
is not a present-value, not inflation-adjusted in the source as quoted, and it
excludes the atomic-clock research, the university research base, and the NSFNET
spend. It is a floor, not a total.


## Measured, modelled, asserted — kept apart

| Item | What it is | Label |
|---|---|---|
| BEA consumption of fixed capital | an accounting allocation of asset value over service life, from investment and service-life assumptions | **modelled** |
| BEA net capital stock | cumulative investment less accumulated depreciation | **modelled** |
| ASCE needs, funded, gap ($9.1T / $5.4T / $3.7T) | a forecast of required spend against legislated appropriations, built from agency and category data | **modelled** |
| ASCE category gaps (roads, energy, schools…) | as above, per category | **modelled** |
| NPS deferred maintenance $23.3B | an agency estimate, method changed between 2020 and 2023 | **asserted-then-modelled**; not comparable across the break |
| ARPANET four nodes, 1969; NSFNET 1986–1995 | dates and counts from the funding agencies' own histories | **measured** (administrative record) |
| GPS first satellite 1978; FOC 1995; $12B DoD | programme record and a budget total | **measured** for dates, **reported** for the $12B |
| Selective availability off, May 2000, ~100 m → ~20 m | a policy change and its accuracy consequence | **measured** |
| "The savings are booked by the firms that commercialise the platform" | no figure exists; this is a structural claim about where costs and benefits are recorded | **asserted** |
| Any dollar figure for public capital consumed by private users | — | **VOID** |

Nothing in the ASCE or BEA material is a measurement of physical condition. Both are
financial constructions over administrative data, which is why they cannot be
subtracted from one another.

## Boundary, restated

Three boundaries are in play and none may be summed with another:

- **BEA:** national accounting boundary, all fixed assets, 1925–present, depreciation
  as a charge against output.
- **ASCE:** 18 infrastructure categories, 2024–2033 forward-looking spend, "state of
  good repair" as the target.
- **R&D record:** individual programmes (ARPANET, NSFNET, Navstar), 1959–2000,
  appropriation outlays.

A statement like "the US under-maintains by $3.7T while private firms capture the
gains" mixes all three. Each half is defensible; the join is not.

## What this part establishes

1. Public capital has a **recorded charge** (BEA depreciation) and an **unrecorded
   backlog** (ASCE deferred maintenance). They are different quantities and neither
   is the other.
2. Deferred maintenance numbers move when definitions change. At least one major
   series in the 2025 report card did.
3. For two named technologies, the platform was publicly financed and privately
   monetised, and no account records the transfer.

## What it does not establish

No figure was found for **how much of any private cost saving is attributable to
inherited public capital**. That number is VOID, and it is the number the question
is really asking for. Building it needs a per-service attribution (road use, water
supply, navigation signal, network protocol) against the maintenance backlog for
that same service — a matching exercise I did not find done anywhere and did not do.

## Provenance and depth

| Source | Depth | Marker |
|---|---|---|
| ASCE 2025 Report Card, full national report PDF | sections read (needs/funded/gap, NPS, state parks, inland waterways) | [R] |
| ASCE 2025 press release, overall grade C | snippet | [R] |
| BEA Fixed Assets tables landing page | description | [R] |
| BEA WP2020-12, "Measuring Infrastructure in the BEA National Economic Accounts" | excerpt | [R] |
| BEA "Investment in Fixed Assets" explainer | full page | [C] for the depreciation/investment definitions only |
| National Academies, Capitalizing on Investments in Science and Technology, ch. 4 | excerpt | [R] |
| NSF, "Birth of the Commercial Internet" | full page | [R] |
| Science Coalition, Federally Supported Innovations (2014) | excerpt | [R] |
| pk.org, "Who Paid for Computing Technology?" | snippet | [R] |

## Open items

- Deferred maintenance as a national total across the 18 categories: VOID. The
  report gives a **needs** figure, not a backlog figure, and the two are not the same.
- Private savings attributable to public capital: VOID.
- Any BEA line that books deferred maintenance as a liability: not found; the FAAs
  do not carry one.
