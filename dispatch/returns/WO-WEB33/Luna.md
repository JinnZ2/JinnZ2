# WO-WEB33 Luna return

```text
Agent: Luna
Operator: the owner
Model: Muse Spark 1.3
Session: VOID (local subagent run, 2026-12-29)
Based-on: dispatch/orders/WO-WEB33.md sha256 bc2ff5e5a8edef383364432cae02d21f5cb17450fed61e22ef584f1c96a1b59b
Return-to: dispatch/returns/WO-WEB33/Luna.md
Scope: Minnesota, one named year, EIA primary tables opened; local only, not filed
Not-checked: other families' returns; MISO-wide boundary; plant-level Form 923 rows
Consent: OPT-IN
Saw first: NONE
Input: WO-WEB33.md (sha256 above)
```

## Value (generated boundary; delivered boundary does not close at state line)

```text
value      2.18 MJ primary energy in per MJ electricity generated in Minnesota, 2024
           (DERIVED, arithmetic below). Line/distribution losses as their own
           number: VOID at state boundary (see below)
measured   EIA accounting totals, not a meter: fuel/primary inputs to the electric
           power sector (SEDS) and net generation (Forms EIA-860/861/923)
place      Minnesota
when       calendar year 2024
how many   one state-year; net generation 58,595,222 MWh; retail sales
           64,562,108 MWh; direct use 1,737,526 MWh
source     US EIA, Minnesota Electricity Profile 2024, Table 1,
           https://www.Eia.gov/electricity/state/Minnesota/ ; and EIA State Energy
           Data System, Table CT8 Electric power sector consumption estimates,
           Minnesota, 2024 row, http://eia.gov/state/seds/sep_use/eu/pdf/use_eu_MN.pdf
depth      SECTION (both tables read)
sentence   "Net generation (megawatthours) | 58,595,222" and CT8 2024 total
           "448.7" trillion Btu
tag        OBSERVED for table entries; DERIVED for the ratio
```

Arithmetic (DERIVED): CT8 2024 electric-power-sector inputs, trillion Btu: coal
119.0, natural gas 124.1, petroleum 0.3, nuclear 123.7, hydro 2.7, wood/waste 8.1,
solar 7.5, wind 50.4, electricity net imports 13.2; total 448.7. Excluding net
imports (not burned in-state): 448.7 - 13.2 = 435.5 trillion Btu primary in-state.
Generation electricity content: 58,595,222 MWh x 3,412 Btu/kWh = 199.9 trillion
Btu. Ratio: 435.5 / 199.9 = 2.18 MJ primary per MJ generated.

How non-fuel sources were counted (EIA SEDS convention, OBSERVED in table notes):
nuclear counted as reactor heat (123.7 trillion Btu for 11,845 GWh, about 3.06x its
electricity content); hydro, wind and solar counted at electricity content
(3,412 Btu/kWh, i.e. 1.00x by construction); wood/waste counted as fuel heat.
So 2.18 mixes two counting rules: change the wind/solar/hydro rule and the cell
moves without any physical change. That rule must travel with the number.

Why delivered/losses stay VOID: retail sales (64,562 GWh) exceed in-state
generation plus international net imports (58,595 + 3,861 = 62,456 GWh); the
difference crosses state lines inside the MISO grid and is not in these state
tables. A "per MJ delivered" ratio from these tables alone (448.7 trillion Btu /
220.3 trillion Btu retail content = 2.04) would silently credit imported power at
zero primary cost and cannot separate line losses from interstate flow. Not used
as the value; shown only to mark the trap.

What is wrong with this order? Minnesota is not a closed grid edge: generation,
sales and losses do not balance inside the state line, so "fuel in per unit
delivered, losses separate" needs a grid-operator boundary (MISO) or an explicit
import term, not a state profile alone.
