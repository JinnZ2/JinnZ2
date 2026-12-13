# money_physfirst · FR-003: 17 money and debt positions, physics first
CC0 · stdlib Python 3, phone-runnable · co-authored 2026-12-13 (owner + Claude, claude-opus-5-5, self-report)

## RETURN (read first: how to hand results back)
```
repo access   PR into JinnZ2/JinnZ2 main. Every commit carries, exactly (gate G5 holds the PR without them):
                Agent: / Operator: / Model: / Session: / Based-on: / Scope: / Not-checked:
              files under frame_playground/money_physfirst/returns/ ; seal commit before any commit that reads
no access     ONE self-contained file (one code block, trailer lines at the top), or ONE zip. Never pieces.
work order    dispatch/orders/WO-MONEY-PHYSFIRST1.md (the cross-model run)
```

## what this is
```
question   what are the 17 positions really looking at, and which physical denominator (if any) do they share?
order      1 common denominators  2 unweld terms  3 separate axes / matrices  4 what each denominator is
source     comparison doc "Money, debt, liquidity and innovation: positions compared" (2026-12-13), P1-P17,
           each row OBSERVED there on its linked page. Source pages NOT re-opened for these files.
runner     Claude (claude-opus-5-5): EXPOSED (read that doc before building). Clean test = blind runners.
tags       OBSERVED · DERIVED · SRC · SRC-RECALL · ASM · UNCHECKED · VOID (kept, counted, never dropped)
```

## files
```
terms_unwelded.json        11 terms -> parts; each part: dim, unit, which positions use it, tag
positions_matrix.json      17 positions x 11 axes (denominator class, physical denominators, horizon,
                           stock/flow, cost bearer, sensor internal/external, growth law, regime, settlement)
money_matrix.py            report · --markdown · --blank-terms · --blank-matrix · --compare A B (runner vs runner)
REPORT.md                  generated: python3 money_matrix.py --markdown   (edit the JSON, not this)
run_FR-003_2026-12-13.txt  engine output for ../frame_reconstruction/scenarios/money_physfirst.json
blind/                     inputs for blind runners: positions as published claims only, blank term and
                           matrix files. No analysis, no verdicts, none of the owner's points.
../frame_reconstruction/scenarios/money_physfirst.json                  FR-003, sealed PF1-PF6 (engine v2)
../frame_reconstruction/scenarios/money_physfirst_constraints_only.json physics-first input (math only)
../frame_reconstruction/scenarios/sealed/FR-003_sealed_Claude_2026-12-13.txt  seal hashes, commit 63eb875
```

## run
```
python3 money_matrix.py                                  terms, matrix, common denominators, VOID cells
python3 money_matrix.py --compare positions_matrix.json returns/<yours>.json
python3 ../frame_reconstruction/frame_reconstruction.py ../frame_reconstruction/scenarios/money_physfirst.json
```

## findings (exposed runner; DERIVED from the files above; for blind runners to break)
```
F1 common denominator   time only: 17 of 17 have a window (30 days .. universal)
                        E 4/17 (P1 P14 P15 P16) · M 5/17 (P1 P3 P14 P15 P17)
                        labor-hours 0/17 · body load 0/17 · regeneration rate 0/17   -> VOID columns
                        11 of 17 have no physical denominator at all (P2 P4-P13)
F2 inflation            5 parts, 5 dims, every part used by some position:
                          currency/yr (money growth: cause, P8 P1) · 1/yr index (symptom: P2 P5 P7)
                          g Ag per coin (anchor: P17 P3) · J or kg per unit output (scarcity: P7 P14)
                          ordinal 'greed' (P17 edict)
                        only P17 measures the anchor part physically: silver ratio 0.05/0.935 = 0.0535
                        [SRC via doc; equal coin mass ASSUMED, coin_mass_ratio VOID] while the unit's name
                        held at 1; the edict capped the index part. The index part (E4) then deflates
                        'real GDP' and 'real-terms cost', so the weld travels into growth and overruns.
F3 liquidity            P4 funding liquidity (currency over 30 days) vs capacity to start building
                        (kg, J, h on hand; owner's referent, used by no position): no shared dim.
                        'time to cash' is a clock on a sale, not on a physical process.
                        one regrowth cycle of 10-200 yr = 122-2,433 LCR windows (test values, not data)
F4 interest / growth    compound claim, no ceiling (1/T) vs regeneration with a carrying capacity (REG):
                        no shared unit but time. Soddy residual R1 is arithmetic (positive iff r > g_net);
                        the evidence is the real r and g_net, VOID here -> PF2, PF3, PF6
F5 productivity         positions measure it in currency only; kg/h, J per unit, body load per unit are
                        used by none: the "where did the efficiency go" accounting is absent from all 17
F6 same data, divisor   payouts 0.91 (P10) vs 0.415 (P11): residual 0.495 is divisor choice only;
                        physical capacity built (kW, t) VOID
cross-position slide    10 of 11 terms are used in 2+ different dims BY THE POSITIONS THEMSELVES:
                        two schools using one word in two dims are not arguing about one quantity
caveat                  how many parts a term splits into is partly set by the unwelder; the cross-
                        position count and the VOID columns are the parts a blind runner can test
```

## sealed predictions (PF1-PF6, physical units, committed in 63eb875 before any test data was opened)
```
PF1 p.60  megaprojects: physical-quantity overrun < real money overrun in >= 60% of projects with both
PF2 p.85  US nonfinancial debt per GJ primary energy (constant $) rose > 3x, 1950-2019
PF3 p.60  that ratio grew faster 1972-2007 than 1952-1971
PF4 p.90  no Basel III liquidity standard has a horizon > 365 days or any physical unit
PF5 p.55  legionary pay in g Ag fell from Augustus to Gallienus, by less than the 0.0535 silver ratio
PF6 p.75  nominal US nonfinancial debt per GJ fell in fewer than 3 of the years 1952-2019
scoring   untested; each scores only after a source_exposure record later than its seal (engine v2)
```

## rules carried
```
PhD level · no moral content assumed in the owner's words · popularity is not evidence ·
efficiency claims show where the energy, labor, body load and waste went · money is an unresolved
node (follow it as a breadcrumb; physics is the anchor) · every number sourced or VOID
```
