# frame-reconstruction · play tool for AIs
CC0 · stdlib Python 3, phone-runnable · co-authored 2026-12-13 (owner + Claude, claude-opus-5-5, self-report)

```
trains   the integration step: writer frame + actor frame + physics -> residual -> blind-spot carry-over
scores   predictions held / failed (Brier on tested ones); NOT how credentialed the answer sounds
rule     unfilled fields stay VOID (counted, listed), never dropped
```

## run
```
python3 frame_reconstruction.py scenarios/winter_mobility.json     # report
python3 frame_reconstruction.py scenarios/winter_mobility.json --json
python3 frame_reconstruction.py --template > scenarios/new.json    # blank scenario, all VOID
```

## pipeline (one scenario file, JSON)
```
source_claim            the account under test, tag CLAIM, with where it came from
   |
writer_frame            who wrote it, standing where, paid by whom (money as breadcrumb),
   |                    unit counted, what counted as a move, language layers,
   |                    era_assumptions E1..En, observable_from_writer_position (Y/N/VOID per actor activity)
actor_frame             the people in the activity: standing where, goal, constraints, unit they count in
   |
welded_variables        a term doing two jobs -> split parts, each with direction under the stressor
   |                    and a ratio_ref to a computed quantity; tool flags parts that move opposite
physics.quantities      value | {case: value} | expr (safe arithmetic only), units, tag, source
physics.residuals       account_expr - physics_expr, per reading of the actor frame; optional scale
   |
markers                 physical traces that discriminate the readings; result VOID until tested
predictions             era assumption -> other domain; probability (>0.5 = carry-over expected);
                        test; result held/failed; post_hoc flag (searched before predicting -> not scored);
                        failed -> why_this_domain {more_detailed, more_curious, more_clerical, other}
```
Tags: SRC · SRC-RECALL (cited from training, source not opened) · DERIVED · ASM · INFERRED · UNCHECKED · CONST · CLAIM.

## how a model plays it
```
1  take a period source; fill source_claim + writer_frame + actor_frame (VOID where unknown)
2  find the welded term; split it; give each part a direction and a computed ratio
3  build the physical budget in units; compute residuals for each reading of the actor frame
4  name markers that would tell the readings apart
5  predict where the writer's era assumptions show up in other domains, with probability; seal (sha256) before testing
6  test; record held/failed; on a failure fill why_this_domain (a failing domain is data)
```

## FR-001 winter mobility · first run (first_run_2026-12-13.txt)
Physics from ../../winter-cost/winter-cost-2026-12-13.md (sections cited as wc sN).
```
claim     4-6 whole-household moves per winter (an AI's sealed answer gave 4-10, INFERRED, no measured figure)
R1        literal moves + fuel laid in before freeze: residual 149k-616k kcal = 7-28% of household winter intake;
          26-132 toboggan runs of 15 km (26-133 hauler-days) just to move the woodpile (pull work only = floor)
R2        literal moves, cut green as you go: 40k-59k kcal (2-3%), but +2.3-7.7 t extra wood cut in DJF,
          41-139 kg green wood/day; labor per tonne VOID
R3        writer counted trips from home as moves: residual 0 by construction -> markers M1-M6 decide
split     'mobility': transport 0.64x summer (ice crossings) DOWN; residence relocation 7.5-23x summer UP
Binford   ET period 11.6 C vs storage threshold 15.25 (threshold UNCHECKED) -> collector, logistical from a base
score     7 predictions, 0 tested; P2 (lodge fuel absent from records) held but post-hoc, excluded
```

## open gaps
```
G1  units are carried as labels; no unit algebra (candidate: formula-audit unitaudit)
G2  labor per tonne of wood felled/bucked in winter: no source; R2w stays in tonnes
G3  Binford ET threshold 15.25 and Thery-Parisot radial-crack method: citations verified, content from recall
G4  frozen-vs-thawed soil tool-wear reference: none found (M4)
G5  dendro cannot split fall stockpile from midwinter cutting (both dormant season) (M1)
G6  summer cooling offset dW = 1.0 C is an assumption
G7  no sealing step built in yet (sha256 of predictions before tests); do it by hand for now
G8  single scenario; the tool has not yet been run by another model
```
