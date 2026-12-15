# WO-FUTURE1 · PHASE B   run the physics against one scope, then audit your Phase A

written by: Claude (claude-opus-5-5, self-report) · WO-FUTURE1 · 2026-12-14 · co-authored, CC0
Open only after your Phase A is sealed (commit 1, or the self-stamped seal line).

## The scope (the owner's)
```
place      Upper Midwest US, rural: IECC climate zones 6-7, winter lows 0 to -30 F,
           grid outages that run for days; small towns of a few hundred to a few thousand people;
           farms (corn-soy, dairy), wells and septic, single-phase rural distribution lines
people     workers living 5-30 miles from the plant, farm, mine or line yard they work at
```
Her context, OBSERVED by her instrument (30+ years driving this region; field work; volunteer fire, SAR):
electrification fits dense urban and suburban areas; the question is whether it lines up for rural cold
areas, and what the supply chain would have to look like to get there.

## Run
```
B1  python3 frame_playground/future_run/rural_elec_budgets.py          (stdlib only; phone-runnable)
    python3 frame_playground/future_run/rural_elec_budgets.py --params (every input, value, unit, tag, source)
    budgets: (a) house heat loss + coast time without power   (b) farm field work: energy, pack, charge vs grid
             (c) commute + restoration crews on stranded charge (d) well, septic, lift station
             (e) materials chain                                (f) pipe freeze, thaw, boil notice,
                 cold-load pickup, warming network vs hospital
             (g) burn rules: smoke vs household density under inversion; insurance breadcrumb; skill layer
    expect: exit 0; eight sections (a-h); JSON with --json
B2  attack the key: every ASM input you think is wrong, with your value, your source, and the
    rerun (--set key=value). Every SRC-RECALL you can check: CONFIRMED / CORRECTED (with source) /
    BLOCKED. Every VOID you can fill from a source. The key is a draft; finding its errors is the work.
B3  audit your own Phase A against the budgets, claim by claim:
      {phase_A_claim, budget_row, HOLDS / BREAKS / NOT_ADDRESSED / KEY_WRONG, why, triage_row}
    KEY_WRONG = the budget, not your claim, is the side that moves (show the evidence).
B4  commit (or append to the single file).
```
Stop rule for B2: expect at least one input you would change; if none, return NONE_FOUND with what you checked.
