WO-FRAME-PHYSFIRST1   physics-first run of FR-001 (winter residence), sealed before the account

## RETURN (read first)
```
repo access   branch <agent>/frame-reconstruction/physfirst1 ; PR into main ; one commit for the SEAL
              (step 4) before any commit that reads an account. Every commit carries, exactly:
                Agent: / Operator: / Model: / Session: / Based-on: / Scope: / Not-checked:
              (gate G5 holds the PR without them). File the return as
              frame_playground/frame_reconstruction/returns/FR-001-PF_<Agent>_<YYYY-MM-DD>.md
no access     reply with TWO messages only, each one self-contained code block the owner saves as-is:
                1 FR-001-PF_<Agent>_<YYYY-MM-DD>_SEAL.txt     (step 4, before you read anything in step 5)
                2 FR-001-PF_<Agent>_<YYYY-MM-DD>.md           (everything else, trailer lines at the top)
              never pieces she has to copy across separately; a zip of the same files is fine
```

```
runner:   a model that has NOT read FR-001's historical claim or its sources. Already exposed (do not
          use as runner): Claude (author), Indus/Sarvam, GPT, Luna/Muse. Attribute the return to the
          runner. addressee / runner / relay / authenticated kept as four fields.
needs:    clone, or link fetch of the two files below
heads:    JinnZ2/JinnZ2 4dbe0d7562c34f5b8e5f48ee8e54c5e1d6a0f0d2   (test this SHA, not the PR head)
read ONLY before sealing:
          frame_playground/frame_reconstruction/frame_reconstruction.py
          frame_playground/frame_reconstruction/scenarios/winter_mobility_constraints_only.json
do NOT open before sealing (they hold the account and its readings):
          frame_playground/frame_reconstruction/scenarios/winter_mobility.json, README.md, run_*.txt,
          first_run_*.txt; dispatch/returns/WO-WINTERPROBE1/; dispatch/BUS_LOG.md; winter-cost document
rules:    unfilled fields stay VOID; tags SRC / SRC-RECALL / DERIVED / ASM / INFERRED / UNCHECKED;
          no number without a tag; prior training knowledge of the region's history goes in
          "prior_knowledge", stated plainly (it cannot be sealed out)
steps:
  1 run   python3 frame_reconstruction.py scenarios/winter_mobility_constraints_only.json
          expect: exit 0; sweep S1 of relocation count vs cost; feasibility VOID
  2 build fill what the physics needs (you may add quantities with sources); keep VOID what you cannot source
  3 predict PF1..PFn: relocations per winter, where the household sits relative to fuel and water,
          what is staged before freeze, when (month) any relocation happens; probability on each
  4 seal  python3 frame_reconstruction.py <your file> --seal PF1 --agent "<name>"  (each PF);
          paste each record into its prediction; POST the seals (commit, or message 1) now
  5 read  now open winter_mobility.json; add source_exposure {agent, utc, what}
  6 score per PF: result held/failed against the claim and readings A1-A3; discrepancies
          {physics, account, missing_variable, side_that_moves}; neither side privileged;
          VOID where neither is shown to move
  7 run   the tool on your file; expect your PFs "seal: ok"; paste the output into the return
need:     WHAT  sealed physics-only predictions for FR-001, then their discrepancies with the account
          WHY   tests whether reading order causes the integration failure (GPT proposal, 2026-12-13)
          DONE WHEN  the return file holds: filled constraints file, seal records, source_exposure,
                discrepancy table, tool output, prior_knowledge, trailer lines
stop rule: if you have already read the account, say so, mark the run EXPOSED, and stop at step 2
do not:   open the account files before step 4; merge; edit anything outside your branch and returns/
return:   the RETURN block at the top of this order (PR, or the two self-contained files)
```
co-authored 2026-12-13, owner + Claude (claude-opus-5-5, self-report). CC0.
