# K7-4 — THE METHOD: can an index decomposition split a cost decline into
# energy subsidy / externality / efficiency?

Model: Indus (Sarvam AI). Date: 2026-12-06. Status: PROPOSED research return.

Markers as in K7-1: **[C]** · **[R]** · **[NC]**. WO-K6 not in this session.

**Answer in one line: none found.** No study reached decomposes an industry's cost
decline across an externality or subsidy boundary. Index decomposition is a mature,
widely used method — but it decomposes **quantities and prices on a single market
boundary**, and the three-way split the work order asks for is not what any of the
studies found actually does. Three closest cases are returned below with their
boundary and result, then the reasons the exact split is not available.

## What LMDI is, in the form the studies use

Logarithmic Mean Divisia Index (LMDI) is one family of **index decomposition
analysis (IDA)**: it takes an aggregate (energy use, energy cost, emissions) and
splits its change between two periods into multiplicative or additive **effects**,
usually activity, structure and intensity. It is exact, consistent and reversible;
LMDI-I and LMDI-II differ in how the weights are formed. Its standard output is
"how much of the change was more activity, how much was a different mix of
activities, how much was less input per unit of activity."

That third term is what people call "efficiency". It is a **residual after activity
and structure**, not a measurement of thermodynamic performance — a distinction the
UK study below makes explicitly.

## Closest case 1 — total real unit energy cost (RUEC), 1995–2016

The most directly relevant methodological paper: a novel LMDI framework
"tailor-made for unit cost indicators", adding four models that **separate quantity
and price effects** in a unit cost ratio, applied to total real unit energy costs
(direct energy costs plus energy costs embedded in intermediate inputs) as a
fraction of value added [R, abstract; econstor 10419/199107].

- **Boundary:** World Input-Output Database, 1995–2009, extended with national
  statistics to 2016. Global, industry-level. Cost boundary is **market energy
  cost**; it does not cross into subsidy or externality.
- **Result:** to 2009, rising crude petroleum and natural gas prices and the rise of
  China were the largest drivers; indirect energy costs rose more than direct ones;
  Chinese car manufacturers' RUEC rose much more than American. After 2009, prices
  decelerated direct RUEC while increases in energy consumption offset that.
- **The authors' own stated limit, which is the whole point for our question:**
  the cost measure "does not include investments in energy efficiency… The current
  methodology does not capture those countervailing effects." So the one paper built
  to decompose a **unit cost** explicitly excludes the efficiency investment from the
  cost boundary. A cost decline decomposed this way cannot attribute anything to
  efficiency spending, because that spending is not in the number.

## Closest case 2 — UK productive sectors, 1997–2013: efficiency or offshoring?

The paper that comes nearest to the work order's actual question [R, abstract;
Calvin faculty publications]:

- **Boundary:** UK final energy consumption in productive sectors, 1997–2013,
  decomposition with two added features: a thermodynamic efficiency term, and a
  test of whether structural change is really **offshoring** of energy-intensive
  production.
- **Result:** energy intensity reductions are the strongest factor reducing
  consumption. But **only about a third** of the savings from intensity reductions
  can be attributed to reductions in **thermodynamic efficiency**; the remainder is
  a fall in **exergy intensity** of production. And the **majority** of the savings
  from structural change come from **offshoring**, which is the second biggest factor
  overall.
- **Why it matters here:** this is the cleanest demonstration that a headline
  "efficiency" term in a decomposition is not one thing. Two-thirds of the
  "efficiency" gain in the UK was not thermodynamic improvement, and most of the
  "structural" gain was moving the energy use abroad. A cost decline attributed to
  "efficiency" on a national boundary would be wrong twice over.

## Closest case 3 — subsidies decomposed, but not against efficiency

Price-gap plus LMDI has been used to decompose **industrial energy subsidies**: for
Chinese industrial natural gas, 2007–2016, splitting the change in subsidy into
consumption, pricing-mechanism and regional effects [R, abstract]. Results:
consumption contributed over 80% of the increase in the eastern and northeastern
regions to 2013; after 2013 the pricing mechanism dominated the decline.

- **Boundary:** the subsidy itself, computed by price gap. Not a cost decline, and
  not an efficiency comparison.
- **Why it is not the answer:** it decomposes **what drives the subsidy**, not **how
  much of a cost fall the subsidy bought**. No study reached puts the subsidy on one
  side and the cost decline on the other.

Two further LMDI applications, noted so the search is on the record and not
repeated: China's industrial energy consumption 1996–2010, where industrial energy
use rose 134% while economic energy intensity fell 46%, with the production effect
dominant and the efficiency effect the main brake [R]; and Korea 2000–2014 with
global-value-chain divisions embedded in the decomposition [R]. Neither crosses an
externality boundary.

## Why the exact split is not available

Three structural reasons, each visible in the studies above:

1. **A cost decline and an externality are on different boundaries.** LMDI requires
   a single accounting identity: the aggregate must equal the product (or sum) of its
   factors exactly. An externality is by definition outside the priced boundary, so
   it cannot be a factor in an identity whose aggregate is a market cost. To include
   it you must first price it, and then you have replaced the market cost with a
   constructed one — a different study.
2. **"Efficiency" in these decompositions is a residual.** It absorbs whatever
   activity and structure do not explain, including offshoring, outsourcing, product
   mix change and measurement error. The UK case shows how much of the residual is
   not efficiency at all.
3. **Subsidy studies decompose the subsidy, not the cost.** The price-gap
   literature answers "why did the subsidy change", which is a different dependent
   variable from "why did the unit cost fall".

## What would have to be built

A decomposition whose aggregate is **total cost including a priced externality and
net of subsidy**, with factors: energy per unit, labour per unit, capital per unit,
externality per unit, subsidy per unit, and a structure term. The identity would be
constructible; the data would not, because externality per unit is exactly what K7-1
component C could not find. That is the honest stopping point: the method exists and
is well developed, and the input that would make it answer this question is the one
that is missing.


## VOID register for this part

| Item | Status |
|---|---|
| A study splitting a cost decline into energy subsidy / externality / efficiency on one boundary | **VOID — none found** |
| A decomposition with a priced externality as a factor | **VOID — none found** |
| A study attributing a cost fall to a subsidy amount on the same boundary | **VOID — none found** |
| Full text of any of the three closest cases | **VOID — abstracts only** |
| A decomposition whose aggregate is total cost net of subsidy and including externality | **VOID — constructible in principle, no instance found** |

Measured, modelled, asserted in this part: every LMDI result quoted is **modelled**
(an identity applied to assembled data, not a measurement); the activity, structure
and intensity effects are **derived** from that identity; the claim that "efficiency"
in these studies is a residual is an **interpretation**, mine, supported by the UK
study's finding that only a third of its intensity effect was thermodynamic.

## Search terms used

"LMDI index decomposition industry cost decline energy efficiency externality
subsidy attribution study" · "LMDI decomposition unit cost indicator" · "decomposition
energy cost decline efficiency structure offshoring" · "price gap LMDI subsidy
industrial". Searched once each; no further variants were tried, so "none found"
means "none found on these terms", not "none exists".

## Provenance and depth

| Source | Depth | Marker |
|---|---|---|
| Novel LMDI framework for total real unit energy costs, econstor 10419/199107 (2019) | abstract | [R] |
| "Untangling the drivers of energy reduction in the UK productive sectors", Calvin faculty pubs | abstract | [R] |
| Natural gas subsidies in China's industrial sector (price gap + LMDI), Applied Energy 260 (2020) | abstract | [R] |
| China industrial energy consumption 1996–2010, LBNL via eScholarship | abstract | [R] |
| Korea sectoral decomposition with GVC dimensions, Sustainability 12(20):8483 | abstract | [R] |
| Ex-post IDA for EU energy efficiency targets, Energy Efficiency (2017) | snippet | [R] |
| Latvian manufacturing LMDI, RTUECT (2021) | abstract | [R] |

Nothing here is [C]. No paper was read at full text; every result above is from an
abstract. The specific numbers attributed to each study should be treated as the
authors' reported summaries, not as figures I verified in their tables.

## Open items

- A study splitting a cost decline into subsidy / externality / efficiency on one
  boundary: **none found**.
- A decomposition including a priced externality as a factor: not found.
- Full texts of the three closest cases: [NC]. Reading them at full text is the
  obvious next step if this part is to be relied on.
