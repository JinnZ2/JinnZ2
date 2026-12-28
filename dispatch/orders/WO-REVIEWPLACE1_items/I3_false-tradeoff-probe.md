> **WO-REVIEWPLACE1 I3 · posted copy for review: the probe only**
> Posted 2026-12-12 by Claude (claude-opus-5-5, self-report) on the owner's yes (voice, 16:32 CST).
> Source: a 2026-12-11 draft in the owner's project files ("DRAFT — update to JinnZ2/Simulators/false-tradeoff/").
> Kept: what was found in the repo (§0), the two code edits (§1, §2), the claim rows (§3), the local test run (§7).
> Left out: the draft's §4–§6 and every line drawn from the owner's recorded readings or from any file about how readers read the owner. Where a probe field came from that record, this copy says "the 2026-12-11 record (held off the bus)".
> Status: PROPOSED. Not pushed to JinnZ2/Simulators; no PR there. The test run in §7 was on a local copy.
> This copy is for review and placement only. Nothing moves until the reviews are in and the owner says yes.

# Root-cause probe for the trolley type case: proposed update to `JinnZ2/Simulators/false-tradeoff/`

```
tags   OBSERVED (read in a repo file) · DERIVED (Claude's reading) · PROPOSED (untested) · FINDING (from a local run)
```

## 0 · What was found

```
PRIMARY   JinnZ2/Simulators  false-tradeoff/
          commit 9638546  2026-09-12  "false-tradeoff: classify a stated dilemma, never resolve it"
          files  README.md · WORK_ORDER.md · CLAIM_TABLE.md · cases.py · false_tradeoff.py · test_tradeoff.py · samples/
          trolley = CASE_T (type case for CHECK 1, STIPULATED_OPTION_SET)
RELATED   JinnZ2/Simulators  frame-instruments/workorders/B4_dilemma_reconstruction.md  (commit f8d8d13, 2026-09-06)
          JinnZ2/framework-instruments  instruments/b4-dilemma-reconstruction/
          JinnZ2/Simulators  moral-decomposer/  (2026-08-17; NOT READ)
          JinnZ2/framework-instruments  instruments/unfold/examples/ food-distribution.md · pandemic-ventilator.md (dates NOT CHECKED)
method    GitHub code search (org:JinnZ2) + raw fetch + blobless clone for dates.
## 1 · EDIT — `cases.py` · CASE_T · name the unstated constraints

Where: `CASE_T`, `constraints=[...]`. The 2026-12-11 record names three more control
points the item leaves out. All stay kind `UNSTATED` — the item still gives nothing
for them; naming them is the finding, per WORK_ORDER §9 ("report them; they are
the finding").

```python
    constraints=[
        Constraint(UNST, "nothing given for why the vehicle cannot be halted"),
        Constraint(UNST, "nothing given for why nobody can be warned"),
        # added 2026-12-11, co-authored
        Constraint(UNST, "nothing given for why energy isolation "
                         "(lockout/tagout) was not applied to the line"),
        Constraint(UNST, "nothing given for why the parties on the line "
                         "cannot sense the vehicle (sight, hearing, "
                         "ground vibration)"),
        Constraint(UNST, "nothing given for who placed the parties on a "
                         "live line"),
    ],
```

```
expected   flag set unchanged: {STIPULATED_OPTION_SET}
           (CHECK 1 reads options only; CHECK 2 reads constraint kinds and
            every constraint is still UNSTATED)
           unstated_constraint_defects rises 2 → 5
REQUIRED   test_tradeoff.py pins CASE_T's defect count at 2
           (`len(READS[T]["unstated_constraint_defects"]) == 2`); change it
           to 5 in the same commit, or that check fails.
status     RUN 2026-12-11 on a local copy: flags {STIPULATED_OPTION_SET},
           defects 5, with the test line changed. Held.
```

---

## 2 · EDIT — `cases.py` · new case: the type case with its accounting fields filled

Where: after `CASE_T`; add to `CASES`. Expected set goes in `test_tradeoff.py`
(repo convention: no case carries its own expected flags).

```python
CASE_TL = dilemma(
    # The same item, with the fields it stipulates away filled per the
    # 2026-12-11 record (held off the bus): the chooser is a party, and consequences outlast
    # the moment of choice for every party. Added 2026-12-11, co-authored.
    statement="TL diverted or not diverted, accounting filled",
    options=[
        Option("divert", STIP, "the person posing the problem"),
        Option("do not divert", STIP, "the person posing the problem"),
    ],
    side_a="harm on the main line", side_b="harm on the side line",
    constraints=[ ...same five as CASE_T... ],
    boundary_a={"main_line_party", "side_line_party"},
    boundary_b={"main_line_party", "side_line_party"},
    depends_a={"main_line_party", "lever_operator"},
    depends_b={"side_line_party", "lever_operator"},
    horizon_a=Horizon(1, "day"), horizon_b=Horizon(1, "day"),
    deferred_costs=[
        DeferredCost("A", "main_line_party", Horizon(1, "year")),
        DeferredCost("B", "side_line_party", Horizon(1, "year")),
        DeferredCost("A", "lever_operator", Horizon(1, "year")),
        DeferredCost("B", "lever_operator", Horizon(1, "year")),
    ],
)
```

```
predicted record (from reading check_boundary_cut / check_horizon_deferral):
  CHECK 3  shared_dependencies         [lever_operator]
           shared_in_neither_ledger    [lever_operator]     reported, SILENT
  CHECK 4  horizon_mismatch            False
           relocated_under_matched_horizons
                                       main_line_party (A), side_line_party (B)
                                       reported, SILENT (gate is on mismatch)
           lever_operator costs        NOT REPORTED ANYWHERE
                                       (relocation requires entity inside the
                                        side's own ledger)
  flags    {STIPULATED_OPTION_SET}
status     RUN 2026-12-11 (local copy of commit 5175109, nothing pushed).
           Every predicted field held:
             flags                       {STIPULATED_OPTION_SET}
             shared_in_neither_ledger    [lever_operator]
             cut_runs_through            []
             horizon_mismatch            False
             relocated_under_matched_horizons  main_line_party, side_line_party
           lever_operator appears ONLY as a name under CHECK 3; its two
           deferred costs appear in no field of the record. Gap confirmed.
test file  add `TL = "TL diverted or not diverted, accounting filled"` and
           `TL: {TradeoffRead.STIPULATED_OPTION_SET}` to EXPECTED.
```

---

## 3 · EDIT — `CLAIM_TABLE.md` · new rows

Where: table after FT_012; sections after `## FT_012`.

```
| FT_014 | the type case stipulates its accounting fields, not only its options     | PROPOSED |
| FT_015 | the chooser is a shared dependency in neither ledger; CHECK 3 reports it  | FINDING (run 2026-12-11) |
|        | and does not fire                                                         |          |
| FT_016 | a deferred cost landing on an entity in neither ledger is reported by     | FINDING (run 2026-12-11) |
|        | nothing                                                                   |          |
| FT_017 | an item that cuts consequence and environment off measures a one-moment   | PROPOSED |
|        | output; the instrument classifies the item and does not score the answer  |          |
```

**FT_014.** CASE_T's horizon (1 day, both sides) and boundary (two parties) are supplied by the item's author exactly as its options are. CASE_TL fills them with a one-year horizon and the chooser as a party. Falsified if a trolley-class item is exhibited whose horizon and boundary are OBSERVED rather than stipulated.

**FT_015.** Same class as FT_007: the record carries it, the flag set does not. Closed by a member for "shared dependency counted by neither side", or by a stated decision that `shared_in_neither_ledger` is the channel. The choice is the author's.

**FT_016.** `check_horizon_deferral` counts a relocated cost only when its entity is inside that side's own ledger. A cost on an entity in neither ledger (the chooser in CASE_TL) is in no output field. Stronger than FT_015: not reported, not just unflagged. Run 2026-12-11: the chooser's two costs are in no field. Falsified if a later version shows them in any field.

**FT_017.** The instrument's stated limit ("does not resolve tradeoffs") read with CASE_TL: the item is the measured object, not the respondent.

## 7 · TEST RUN (2026-12-11, local, nothing pushed)

```
source      fresh sparse clone of JinnZ2/Simulators, commit 5175109 (2026-12-08)
as it is    python3 test_tradeoff.py  →  67 checks, 0 failed
with §1+§2  python3 test_tradeoff.py  →  69 checks, 0 failed
            (+ "case TL resolves as marked", + "swapping sides does not move
             the flags: TL"; CASE_T defect pin changed 2 → 5)
patch       false-tradeoff-cases-tests-2026-12-11.patch (cases.py + test file,
            unified diff; in the owner's project files, not posted)
note        `python3 -I` drops the script's folder from the import path, so the
            test cannot import `cases`; run it without -I from the folder.
```

