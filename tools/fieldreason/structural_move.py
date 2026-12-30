#!/usr/bin/env python3
"""structural_move.py - look for the small structural move before the big fix.
Python 3 stdlib only; no network; phone-buildable.
written by: Claude (Anthropic family) · fieldreason decision tools · 2026-12-19 · co-authored, CC0
source: owner, voice call 2026-12-19 14:35-14:59 UTC (speech recognition; words as received)

OWNER (OBSERVED)
  "what kind of minimal leverage to put it off of that trajectory ... even if it's just sometimes very small little
   different things, moving something to a different area ... so that they're not, that doesn't create that
   tripping hazard ... a lot of sometimes the influences of those very small ripples change. Big things."
  "start actively recruiting any kind of old" timers ... "throw away any idea of credentials"

CORPUS PULL (PROPOSED)
  models suggest programs, budgets and targets: the low-leverage end of the ladder.

RULE (DERIVED)
  rank each candidate by where it pushes on the system (Meadows 1999, twelve places; 12 = weakest) and by cost;
  the first answer to look for is high leverage at low cost: one hazard moved, one feedback loop closed,
  one information flow restored.
  time constant: when the transfer takes longer than the window left, start date is the lever.

usage:  python3 structural_move.py    worked cases
"""
import json
from typing import List, Optional

import numeric as nu
import shapes as sh

VOID = "VOID"

# Meadows, "Leverage Points: Places to Intervene in a System" (1999). Numbers as in her list; higher number =
# weaker. Wording shortened by Claude; not re-read in this build.
MEADOWS = {
    12: "constants, parameters, numbers (budgets, targets, subsidies)",
    11: "buffer sizes relative to flows",
    10: "physical stock-and-flow structure (layout, plant, where things sit)",
    9: "delays relative to the rate of change",
    8: "balancing feedback loops",
    7: "reinforcing feedback loops",
    6: "information flows (who sees what)",
    5: "rules (incentives, punishments, constraints)",
    4: "power to change system structure (self-organization)",
    3: "goals of the system",
    2: "paradigm the system comes from",
    1: "power to transcend paradigms",
}
COST = {"low": 0, "medium": 1, "high": 2}
STRUCTURAL = {10, 9, 8, 7, 6}


def _placed(c: dict) -> bool:
    """A level on the ladder and a known cost. true is not level 1, and a list is no level (Vibe WO-REVIEW981 note 7)."""
    return (nu.problem(c.get("level")) is None and c["level"] in MEADOWS
            and isinstance(c.get("cost"), str) and c["cost"] in COST)


def rank_moves(candidates: List[dict]) -> dict:
    """candidates in the order proposed: [{move, level: 1..12|None, cost: low|medium|high|None,
    removes_hazard_at_source: bool|None}]"""
    readable_first = isinstance(sh.as_list(candidates)[0], dict) if sh.as_list(candidates) else False
    candidates, problems = sh.records(candidates, "candidates", "move")
    void = [c["move"] for c in candidates if not _placed(c)]
    known = [c for c in candidates if _placed(c)]
    ranked = sorted(known, key=lambda c: (c["level"], COST[c["cost"]]))
    flags = []
    first = candidates[0] if readable_first else None
    # from ranked, not from proposal order: "first" here means highest leverage (Vibe WO-REVIEW-FR5, PR 983)
    small = [c for c in ranked if c["level"] in STRUCTURAL and c["cost"] == "low"]
    if first and nu.number(first.get("level")) in (12, 11) and small:
        flags.append("PROGRAM_FIRST: the first proposal pushes on numbers while a low-cost structural move exists: "
                     + small[0]["move"])
    for c in candidates:  # read for every move, so a value that can't be read is said even when the move has no place
        if sh.yes_no(c.get("removes_hazard_at_source"), f"'{c['move']}': removes_hazard_at_source", problems) and _placed(c):
            flags.append(f"SOURCE_REMOVAL: '{c['move']}' removes the hazard, so every near-miss under it goes too "
                         "(Heinrich-style pyramid; its ratios are contested, the direction is the point)")
    return sh.noted({"ranked": [{"move": c["move"], "level": c["level"], "place": MEADOWS[c["level"]],
                        "cost": c["cost"]} for c in ranked],
            "small_structural_first": [c["move"] for c in small], "flags": flags, "void": void,
            "note": "level is a judgment call; a reviewer may move it. Leverage is not certainty of effect"}, problems)


def time_constant(transfer_years: Optional[float], window_years: Optional[float]) -> dict:
    """Knowledge that moves person to person takes transfer_years; the holders leave in window_years."""
    if transfer_years is None or window_years is None:
        return {"verdict": VOID}
    bad = nu.problems(("transfer_years", transfer_years, 0), ("window_years", window_years, 0))
    if bad:
        return {"verdict": VOID, "invalid": bad}
    if transfer_years >= window_years:
        v = "WINDOW_CLOSING: transfer takes as long as the window left; start date is the lever"
    else:
        v = f"SLACK {nu.shown(window_years - transfer_years, 2)} years"
    return {"transfer_years": transfer_years, "window_years": window_years, "verdict": v}


def worked_cases() -> List[dict]:
    return [
        {"id": "S1", "case": "trip hazard on the walkway (owner 14:58 UTC)",
         "result": rank_moves([
             {"move": "safety training program on trips", "level": 12, "cost": "medium"},
             {"move": "move the pallet off the walkway", "level": 10, "cost": "low", "removes_hazard_at_source": True},
             {"move": "fine for blocking the walkway", "level": 5, "cost": "low"}])},
        {"id": "S2", "case": "rebuild the industrial base (owner 14:29-14:38 UTC)",
         "result": rank_moves([
             {"move": "tax credits for new plants", "level": 12, "cost": "high"},
             {"move": "recruit old-timers as scouts and teachers", "level": 6, "cost": "low"},
             {"move": "hire on work-sample tests, not credentials", "level": 6, "cost": "low"},
             {"move": "national talent search for maintenance techs", "level": 3, "cost": "medium"}]),
         "time": time_constant(5, 5),
         "inputs": "levels are Claude's placement; years ILLUSTRATIVE (the owner gave none); work-sample validity "
                   "(Schmidt and Hunter 1998) cited in the talk, not re-read"},
    ]


if __name__ == "__main__":
    print(json.dumps(worked_cases(), indent=1))
