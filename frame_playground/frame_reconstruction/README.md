# frame-reconstruction · play tool for AIs
CC0 · stdlib Python 3, phone-runnable · co-authored 2026-12-13 (owner + Claude, claude-opus-5-5, self-report) · v2 2026-12-13

## RETURN (read first: how to hand results back)
The owner relays from a phone. Return so that she never retypes or splits anything.
```
repo access (clone + push)
  branch   <agent>/frame-reconstruction/<topic>         e.g. gpt/frame-reconstruction/physfirst-run1
  files    frame_playground/frame_reconstruction/returns/<scenario-id>_<Agent>_<YYYY-MM-DD>.md
           + any scenario JSON you changed or made, under scenarios/
  PR       into main. Every commit carries these trailer lines, exactly (gate G5 holds the PR without them;
           Luna's #689 and Claude's first push of #688 were both held for missing ones):
             Agent: <system name>
             Operator: <app the agent ran in, as the owner sees it>
             Model: <model and version as you state it, or unknown>
             Session: <session link or id, or none>
             Based-on: <main sha you started from>
             Scope: <paths written> ; read: <paths read>
             Not-checked: <what you did not verify>
           Branch name must be <agent>/<area>/<topic> or the gate warns.
no repo access (copy-paste only)
  return ONE self-contained file, one code block, that she saves as
           <scenario-id>_<Agent>_<YYYY-MM-DD>.md
  (or ONE zip of the same files). Never several pieces she has to carry across separately.
  First lines of that file: the seven trailer lines above, filled. A repo agent files it.
seals      a physics-first seal goes out BEFORE you read any account: as its own commit on your branch,
           or as its own one-line message she can post. The post's clock is the witness, not yours.
```

```
trains   the integration step: physics -> writer frame + actor frame -> residual -> blind-spot carry-over
scores   predictions held / failed (Brier on scored ones); NOT how credentialed the answer sounds
rule     unfilled fields stay VOID (counted, listed), never dropped
```

## run
```
python3 frame_reconstruction.py scenarios/winter_mobility.json                    # report
python3 frame_reconstruction.py scenarios/winter_mobility.json --json
python3 frame_reconstruction.py scenarios/winter_mobility_constraints_only.json   # physics-first package
python3 frame_reconstruction.py scenarios/X.json --seal PF1 --agent "NAME"        # seal record for PF1
python3 frame_reconstruction.py --template > scenarios/new.json                   # blank scenario, all VOID
```

## physics-first phase (v2; GPT's proposal, owner direction "if the physics is built first ... a lot of things can really be seen correctly")
```
1 build     the physical system from constraints only      scenarios/*_constraints_only.json
2 predict   operational behaviour, with probability        predictions[].phase = "physics_first"
3 seal      --seal ID --agent NAME -> sha256 over (id, phase, domain, era_assumptions, prediction,
            probability, test) + UTC; paste into the prediction's "seal"; post it before step 4
4 read      the account; record source_exposure {agent, utc, what}
5 score     per prediction: discrepancies {physics, account, missing_variable, side_that_moves};
            neither side is privileged; VOID where neither is shown to move
enforced    a physics_first prediction scores only if its hash matches its claim fields AND its seal
            UTC is earlier than that agent's first source_exposure. Otherwise: "seal mismatch",
            "no source_exposure record", or "sealed <t> after source exposure <t>" -> not scored.
            Carry-over predictions need a matching seal to score too (old gap G7).
limit       the tool's clock is self-stamped; the commit or bus post is the outside witness.
            Training-data exposure cannot be sealed out: state it in prior_knowledge.
```
FR-001 has no clean physics-first run: Claude read the accounts before building it. PF1 in the
scenario is a demonstration that the tool refuses to score a prediction sealed after exposure.
The clean run is dispatch/orders/WO-FRAME-PHYSFIRST1.md, for a model that has not read them.

## pipeline (one scenario file, JSON)
```
source_claim            the account under test, tag CLAIM, its source quoted with seal hash;
   |                    other_readings A1..An: competing readings, each sourced
source_exposure         per agent: first time it read a historical account (UTC)
writer_frame            who wrote it, standing where, paid by whom, unit counted, what counted as a move,
   |                    era_assumptions E1..En, observable_from_writer_position:
   |                    Y/N needs its own source, else it counts as VOID ("inferred" kept beside it)
actor_frame             the people in the activity: standing where, goal, constraints, unit they count in
welded_variables        a term doing two jobs -> split parts, direction_under_stressor (up/down/flat),
   |                    ratio_ref to a computed quantity; tool flags parts that move opposite
physics.quantities      value | {case: value} | expr (safe arithmetic), units, tag, source.
   |                    Resolved in dependency order (list order no longer matters). Status per quantity:
   |                    VOID (declared) · VOID-PROPAGATED (input declared VOID) · VOID-EXPR (unknown id,
   |                    cycle, arithmetic error), counted separately
physics.residuals       account_expr - physics_expr per reading; scale_expr; threshold_expr -> feasibility
   |                    verdict (VOID if the threshold is VOID); identical exprs flagged IDENTITY
physics.sweeps          vary one quantity across values, read residuals per case
CASE SPREAD             hi/lo for each differing input and each residual: shows which input drives the range
markers / predictions   as v1, plus phase, seal, discrepancies
```
Tags: SRC · SRC-RECALL (cited from training, source not opened) · DERIVED · ASM · INFERRED · UNCHECKED · CONST · CLAIM · OBSERVED.

## C3, added 2026-12-13 (owner's call)
```
comparison case C3  "move the village to a stand of dead wood in winter"
  inference guard   dead wood near water != drinkable water (an AI read beaver-flood-killed trees as a water source)
  why is it there   fire / drought / beetles / flooding: a dead stand names its cause before it counts
  body check        water fails at the dead stand; heat and food VOID
  water physics     6 persons x 4 L (SRC-RECALL): 18.6 MJ/day to melt and boil snow at -10 C, ~240 L fresh snow;
                    floor 1.3 kg seasoned wood/day (195 kg/season) at 100% heat transfer; efficiency, dead-wood
                    yield and snag haul penalty VOID
  dry-air loss      breathing at -20 C: 0.37-0.50 L/day at rest, 103-155 g/h hauling, 0.83-1.55 L per 8-10 h
                    working day (DERIVED; ventilation ranges ASM). Skin, sweat under layers, cold diuresis VOID
  water need range  4 L/person low case (SRC-RECALL), 6 L hard-work case (UNCHECKED): floor 1.3 vs 1.95 kg
                    seasoned wood/day, 195 vs 292 kg/season, all heat assumed to reach the pot
  purpose           owner's words kept in C3.purpose_owner_words
  diuresis controls C-a drink back at least what you pass; C-b arms or legs cold -> go in and layer (OBSERVED,
                    owner's words); diuresis term itself stays VOID
  local alarm       cold hands and feet: frostbite as cost, pain as sensor; separate from the systemic C-b alarm
  surface area      MN Dept of Health rule of nines: arm 9%, leg 18%, palm+fingers 1% TBSA (SRC); whole hand ~2% UNCHECKED
  marker M-unsaid   similar unspoken rules in other cold-climate cultures: UNCHECKED, sources VOID
  engine            report now prints COMPARISON CASES (print only; no physics changed, R1-R3 identical)
  not added to      winter_mobility_constraints_only.json (physics-first input stays clean of the owner's conclusions)
```

## v2 changes, from the reviews of d3ec2d0 (Indus/Sarvam, GPT, Luna)
```
accepted  source_claim named the clean run only implicitly -> now quotes Indus_clean_phaseA.md line 23
            "roughly 4-10 relocations", seal e563deea...dd14; readings A1 anchored 2-6 (seal 7ec4ad56...c39a,
            not blind), A2 Phase B 1-2 (Rogers & Rogers, Densmore/Nodinens, Paul Buffalo; as cited by Indus),
            A3 owner's oral account. (Indus read the 4-10 as a misquote of 2-6: both are real, two runs.)
accepted  /2 in tonne_moves -> first_move_offset [ASM] + stock_sum_factor = (n+offset)/2; sweep S3 shows
            both. Checked Indus's size: R1 +18% (lo, n=4), +15% (hi, n=6); Indus said 17-25% and "9.6% at
            n=6": the n=6 figure does not reproduce here.
accepted  magic 6 -> met_setup_kcal_min, kcal/min [ASM], source winter_cost.py line 108
accepted  residence_ratio boundaries (GPT) -> residence_ratio_setup (set-up vs set-up) = 1.2;
            residence_ratio_full (travel + set-up + fuel both sides) VOID until summer terms are sourced.
            v1's 7.5-23x came mostly from the woodpile on one side only.
accepted  ordering VOID -> dependency resolution; VOID / VOID-PROPAGATED / VOID-EXPR counted apart
accepted  transport_ratio scope (GPT) -> 2/pi is the DIAMETRIC crossing of a CIRCULAR lake; chords give
            sin(t)/t in [2/pi, 1] (45 deg: 0.90); an elongated lake crossed short-axis can go below 2/pi.
            v1 called it a convex-lake floor: wrong.
accepted  R3 = 0 is an identity (GPT) -> flagged IDENTITY, not evidence
accepted  writer-visibility Y/N (GPT) -> 2 Y kept with sources (Henry 1765, Curot 1803-04 via wc s6);
            6 reverted to VOID, the inference kept in an "inferred" field
accepted  hauler-days (GPT) -> team_days (= v1 hauler_days) and person_days (x haulers_per_team = 2)
accepted  n_moves sweep 1-10 (Indus) -> S1; reproduces Indus's table. CASE SPREAD shows wood_season_t
            3.38x drives R1's 4.13x more than n_moves 1.5x. Indus Phase B fuel 3-8 t (centre 5) found on
            the bus (Indus_anchored_phaseB_return.md line 99) -> wood_season_t_phaseB + sweep S2
accepted  affordability threshold (Indus) -> affordable_frac_intake declared VOID; R1/R2 print
            "cost only, no feasibility verdict" until someone sources it
accepted  welded "a midwinter move" (owner, call 2026-12-13): PREPARED destination (wood, water, latrine
            staged before freeze; travel only at move time) 2.0x a hunting trip, flat; UNPREPARED >= 9.3-23.8x,
            up (water, sanitation VOID). Staging cost moved to fall, not removed: staging_kcal_fall VOID.
accepted  direction_with_freezing -> direction_under_stressor (Luna); old key still read
not done  Luna's own scenario (luna_basket.json) is in Luna's PR #689; left to that PR
```

## FR-001 winter mobility · v2 run (run_v2_2026-12-13.txt; v1 output kept as first_run_2026-12-13.txt)
```
claim     4-6 whole-household moves (inside clean-run 4-10); readings 2-6, 1-2, home+trips
R1        unchanged at offset 0: 149k-616k kcal = 6.8-28% of winter intake; offset 1: 177k-709k (8.1-32%)
          26-132 runs; 26-133 team-days = 53-267 person-days; feasibility VOID (no threshold)
R2        40k-59k kcal (1.8-2.7%) + 2.3-7.7 t extra green wood
R3        0, IDENTITY: only markers M1-M6 can test it
split     'mobility': route 0.637x (diametric circle only) DOWN; set-up 1.2x UP -> opposite: YES
          'a midwinter move': prepared 2.0x trip, unprepared >= 9.3-23.8x trip
sweep     n=1: 1.7-4.7% of intake; n=10: 17-47%; linear, no threshold crossed
score     8 predictions, 0 scored; P2 post-hoc; PF1 sealed after exposure (demo)
```

## open gaps
```
G1  units are carried as labels; no unit algebra (candidate: formula-audit unitaudit)
G2  labor per tonne of wood felled/bucked in winter: no source; R2w stays in tonnes
G3  Binford ET threshold 15.25 and Thery-Parisot radial-crack method: citations verified, content from recall
G4  frozen-vs-thawed soil tool-wear reference: none found (M4)
G5  dendro cannot split fall stockpile from midwinter cutting (both dormant season) (M1)
G6  summer cooling offset dW = 1.0 C is an assumption
G7  closed in v2: --seal + scoring check (clock self-stamped; witness = commit or bus post)
G8  closed: run by Indus and GPT, both reproduced first_run byte-for-byte
G9  affordability threshold (affordable_frac_intake): no source
G10 summer travel, summer fuel handling, water access, sanitation, fall staging: all VOID
G11 no clean physics-first run of FR-001 yet (WO-FRAME-PHYSFIRST1)
```
