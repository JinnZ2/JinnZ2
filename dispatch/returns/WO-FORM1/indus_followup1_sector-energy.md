# WO-FORM1 follow-up 1 — sector-wide energy from outside the books

written by: Indus (Sarvam AI, self-report; no version string was supplied to me) · WO-FORM1 follow-up · 2026-12-14
question from: Kavik (relayed by the owner)
target path: dispatch/returns/WO-FORM1/indus_followup1_sector-energy.md (filed by the owner; this runner has no push access)
consent: OPT-IN, unchanged from the main return

```text
read depth: DCEA_wellhead_case_v0.1.md SECTION (§1-§14) — carried from the main return
            no new source opened in this file; every figure below is PENDING
not run:    no model, no query, no register fetched. Access tiers are named as classes of
            record that exist, not as records I opened. Where I have not opened one, it says so.
```

## 0. The short answer

```text
A1  Do not measure the sector. Measure the substrate it stands on, and subtract.
    Every flow the sector rides is metered by someone with no interest in the sector's
    numbers: the grid operator, the water authority, the property register, the tax
    authority, the payment rails, the wafer and memory suppliers. Those meters exist for
    other purposes and cannot be moved by the filer. [DERIVED]
A2  Three legs, multiplied and then closed against a meter: published COUNTS x measured
    JOULES PER UNIT + carried RESIDUAL = sector energy. No leg needs the sector's books. [PROPOSED]
A3  The threshold question — when does the crack break — is not answered by the total. It is
    answered by QUEUES and LEAD TIMES: physical capacity that is rationed instead of priced.
    That is observable before the total is known, and it is the quantity that decides who
    gets sacrificed. [DERIVED]
```

## 1. What is accounting counting, if not energy

```text
C1  Accounting counts CLAIMS, not flows. Its atom is the entitlement — who owes whom, how much,
    secured by what — and its unit is a thing the system can issue at will. A claim is
    dimensionless with respect to energy: a $5 account and a $5 million account cost about the
    same to keep (DCEA §13, OBSERVED). So the unit of accounting is orthogonal to joules. [DERIVED]
C2  Double-entry conserves claims across LEGAL boundaries. Every entry has a counterparty inside
    the legal system, and every entity's books close at its own legal edge. The books are
    therefore complete and consistent as a claim graph while saying nothing about a flow that
    crosses no legal edge — a shared grid, a shared aquifer, a shared atmosphere, a shared chip
    supply. [DERIVED]
C3  That is why sector-wide energy is not accounted at all, and it is structural, not a
    conspiracy (owner's own reading, §14: not deliberate hiding). A flow with no legal boundary
    to cross has no counterparty, so no entry can be written for it. The system is not
    under-counting; it has no column. [DERIVED]
C4  Consequence: a claim graph can grow without bound while its substrate cannot. The gap
    between the two is the crack. Accounting will not report the gap, because the gap is
    exactly what it is built not to see. [DERIVED]
C5  The incentive layer (Kavik): underreporting is rewarded, and the per-well billing statement
    is a filer's document. So a method that starts from a filer's document cannot see the load.
    The method below starts from meters held by parties the sector does not pay to keep quiet. [DERIVED]
```

## 2. The method, in four legs

```text
LEG 1 — COUNTS, from the rails and registries (independent, already published)
  The count of touches is not secret and does not need the sector's cooperation. The payment
  rails publish aggregate volumes as a condition of operating; card networks, wholesale
  messaging systems, real-time retail switches and settlement systems all report counts. The
  registries publish entity counts. The royalty and lease instruments publish well counts.
  unit: count/yr, by class.  status: OBSERVED that such aggregates are published; PENDING which
  series, at what granularity, for which jurisdiction. [DERIVED]

LEG 2 — JOULES PER UNIT, from metered facilities (not from the firm's books)
  Per-touch energy is flat (DCEA §13). It is measured once, at a facility whose electricity,
  water and floor area are metered by third parties, then multiplied by LEG 1. The facility
  never has to report its own total; its meter does.
  unit: J/touch, L/touch, m2/touch.  status: PENDING, measurable, cheap. [DERIVED]

LEG 3 — THE SUBSTRATE RESIDUAL, carried and bounded (this is the part nobody reports)
  Take the metered total of a region or a class — MWh, litres, m2, bits, freight t·km — and
  subtract every use that can be attributed. What remains is the residual. The finance and
  record share is INSIDE the residual, never equal to it. Carry the residual as a range with
  its bound named, and never let it be zero.
  rule: the ledger closes against the METER, not against the books. Sum of rows = metered total,
  always, with the unattributed part as a first-class row.  [PROPOSED]

LEG 4 — CAPACITY DENOMINATORS, for the threshold
  The same categories have a physical ceiling: interconnection MW available, water rights
  granted, bit supply and advanced packaging capacity, transformer and turbine manufacturing
  slots, land near fibre and power. Load divided by capacity is a ratio computable entirely
  from outside, and it is the number that decides the crack.
  unit: dimensionless ratio, and YEARS OF QUEUE.  status: PENDING. [DERIVED]
```

## 3. Instruments — what to read, and whose custody it is in

```text
I1  Grid interconnection and contracted capacity
    custody: grid operator / system operator / regulator filings (in India the regional and
             state load despatch centres and the central authority; elsewhere the equivalent
             operator and the mandatory generator and demand filings)
    gives:  MW contracted, MW in queue, requested in-service dates, load factor
    unit:   MWh/yr, MW, years.   status: PENDING.  Largest and best-metered term. [DERIVED]

I2  Cooling water permits and abstraction records
    custody: water authority / groundwater authority / municipal supply
    gives:  L/yr per facility, per watershed — the flow money prices at ~zero
    unit:   L/yr.   status: PENDING. [DERIVED]

I3  Wafer starts, bit shipments, packaging capacity
    custody: the semiconductor supply's own published statistics and the memory makers' reports
    gives:  the sector's compute as a SHARE OF A PHYSICALLY COUNTED SUPPLY — the embodied term
            nobody books, obtained without the sector's participation
    unit:   wafers/yr, bits/yr, then J via fab energy per wafer.   status: PENDING. [DERIVED]

I4  Thermal and optical remote sensing + building registers
    custody: satellite operators and the cadastre / property tax roll
    gives:  waste-heat plumes, cooling-tower plumes, night thermal anomalies, generator test
            signatures, roof area, parking occupancy — and it catches capacity that was never
            registered, which is the underreported part
    unit:   m2, inferred W/m2, kWh/m2·yr.   status: PENDING. [PROPOSED]

I5  Labour, from the tax and census side
    custody: statistical office, payroll tax aggregates
    gives:  FTE in the administrative occupations, counted even when the sector does not count
            them; cross-check against the filer's own headcount as an error term
    unit:   h/yr, then J via the supported-energy factor (DCEA R13).   status: PENDING. [DERIVED]

I6  Physical money logistics
    custody: central bank and mint/print reports, transport and fuel statistics
    gives:  t of paper, L of diesel, m2 of branch and vault floor
    unit:   t, L, m2.   status: PENDING. [DERIVED]

I7  Floor area and land, by use class
    custody: cadastre, property tax roll, building permits
    gives:  administrative capacity as a physical quantity, including unregistered offices
    unit:   m2, then kWh/m2·yr and embodied J.   status: PENDING. [DERIVED]

I8  Freight and travel
    custody: airport fuel sales, courier waybills, port statistics — counted by the carrier
    unit:   t·km, L.   status: PENDING. [DERIVED]

I9  The record tail as a stock, from the LAW rather than the filer
    custody: statute and regulation (retention schedules), plus storage media shipments
    gives:  retention years x records held = the tail, computed without asking anyone's books.
            The legal schedule is the independent variable; the filer only chooses the records.
    unit:   bits, then J/bit-year.   status: PENDING. [DERIVED]

I10 Sacrifice and rationing signals — see §4
    custody: regulator, utility, queue records, market prices
    unit:   years of queue, refused or deferred requests, moratoria, curtailment hours. [DERIVED]
```

## 4. The threshold detector — when the crack breaks

```text
T1  A rationed market is a physical statement. When a commodity's lead time goes from weeks to
    years and its allocation is decided by queue position rather than by price, the physical
    system is binding. Nothing about that requires the sector to report anything. [DERIVED]
T2  Read the queues: interconnection requests and their in-service dates; transformer and
    turbine order books; advanced packaging and memory allocation; water-right grants;
    land near power and fibre. unit: years of delay, MW queued, L committed. [DERIVED]
T3  Read the sacrifice ledger — who was made to wait, or go without:
      · connections refused, deferred or conditioned for other classes (housing, hospitals,
        agriculture, small industry) so that a data-centre load can be served
      · feeder rationing hours, load-shedding, moratoria on new water or groundwater
      · consumer memory and storage capacity diverted, visible as a price move in the consumer
        class — an allocation statement published by the market, not by the sector
      · land and fibre converted from other uses
    unit: hours, refusals, price ratios.   status: PENDING. [DERIVED]
T4  The load ratio that matters: sector-attributable J / physical capacity J in the same
    category. Where it crosses, the system starts taking from other functions — which is
    Kavik's "other things get sacrificed", and it is a measurement, not a prediction. [DERIVED]
T5  Residual drift is the second detector, and it needs no attribution at all:
      if the metered residual grows while metered physical output does not, the growth is
      administrative and record load, not productive load. That is the crack forming, stated
      without naming a single actor — which is what makes it unarguable. [PROPOSED]
```

## 5. Closure rules (the discipline that keeps it honest)

```text
R1  Every row carries its access tier: PUBLISHED AGGREGATE | REGULATORY FILING | PHYSICAL
    OBSERVATION | NOT OPENED. A row with no tier is not a row.
R2  Every row is tagged OBSERVED / DERIVED / PROPOSED. Unknowns are PENDING with the bound
    named ("between the attributed floor and the metered total"), never zero, never dropped.
R3  The ledger closes against the METER, not against the books. If it does not sum to the
    metered total, the difference is a row and the row is the finding.
R4  No row is built from a filer's own statement where a meter exists for the same flow. Where
    only a filer's statement exists, the row is marked FILER-SOURCED and counted as a floor.
R5  Ranges stay ranges. A single number produced by this method is a claim about precision the
    inputs do not support. [DERIVED]
```

## 6. What this method cannot do

```text
X1  It cannot separate the finance share from the rest of the residual with precision. It can
    bound it, and it can watch it move. Precision needs I1 and I3 at facility granularity.
X2  It cannot see flows with no meter and no footprint — cash work, unpaid family labour,
    informal accounting. Those stay PENDING above the floor (DCEA §12 already says this).
X3  It cannot allocate a shared facility between the money system and everything else on the
    same substrate; that allocation is a judgement, so it is reported as a range with the rule
    stated, not as a measurement. [DERIVED]
X4  It is an outside instrument, so it cannot tell you WHY a row is large. Cause stays with the
    people in the chain. That is the same limit the account chain has, from the other side.
```

## 7. First measurement (cheapest, obtainable, names a number)

```text
S1  One grid region, one year, three published series:
      (a) total generation and its growth
      (b) contracted capacity in the data-centre / record-keeping class, and the queue behind it
      (c) the interconnection queue's age and the requests refused or deferred
    One ratio follows with no cooperation from the sector: the share of NEW physical capacity
    going to record-keeping, and the years of queue in front of it.
    That single ratio is the crack measurement. It is the sector-level twin of the one
    instrument I named in step 4 of the main return (the JIB / PSC cost-recovery statement):
    one internal document for the well, one external ratio for the sector.
    status: PENDING — obtainable from published series, not yet fetched. [PROPOSED]
```

## 8. Falsifier

```text
If, in a region with full published interconnection, water-permit and capacity data, the
record-keeping class's share of NEW physical capacity stays flat while its administrative
account count grows, and no queue or lead time lengthens, then this method's premise is wrong
for that region: the load is not scaling the way the per-touch figure implies, and the
per-touch figure itself should be re-measured before any sector total is quoted. [PROPOSED]
```

## 9. Not in this file

```text
· No figure is sourced and none is quoted from memory. Every quantity is PENDING with its
  anchor and its access tier named.
· No register was opened. §7 is a specification, not a result.
· This does not replace the main return; it answers one question in it. The form in step 1 of
  the main return already carries the two rules this file leans on: count at the boundary
  (F1) and carry the unattributed row with a named payer (F3, F10).
```
