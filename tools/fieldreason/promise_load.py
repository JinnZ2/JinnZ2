#!/usr/bin/env python3
"""promise_load.py - a promise with no structural work behind it is a load of its own; and flows follow gradients.
Python 3 stdlib only; no network; phone-buildable.
written by: Claude (Anthropic family) · fieldreason decision tools · 2026-12-19 · co-authored, CC0
source: owner, voice call 2026-12-19 14:40-14:58 UTC (speech recognition; words as received)

OWNER (OBSERVED)
  "if you keep promising things or keep talking about things that you do not do the dirty, boring work of looking
   at the bottom structure and working on the structure ... that is going to be the trajectory"
  "your base is going to become more upset and angry ... then they're going to point their finger on who to blame"
  correction: "there doesn't need to be a motivation. It's a structural incentive. ... why does there need to be a
   motive anywhere?"

CORPUS PULL (PROPOSED)
  promises counted as free (talk has no cost); flows explained by someone's motive.

RULE (DERIVED)
  promise ──backed by structural work──▶ delivered        gap closes, pressure drops
  promise ──no structural work────────▶ gap widens  ──▶  pressure goes somewhere (blame, conflict, exit): VOID
                                                          until named; a trajectory, not a prediction
  gradient: a flow runs down a difference (cost, return) with no motive needed; change the gradient, not the minds

usage:  python3 promise_load.py    worked cases
"""
import json
from fractions import Fraction
from typing import List, Optional

import numeric as nu
import shapes as sh

VOID = "VOID"


def _fraction_problem(d) -> Optional[str]:
    """None when d is a usable fraction (int or float, 0..1), else the reason it is not. True/False are not numbers here."""
    why = nu.problem(d)
    if why:
        return why
    if not 0 <= d <= 1:
        return f"outside 0..1: {nu.show(d)} (a percent, or delivery above the promise? state it as a fraction of what was promised)"
    return None


def _exact(d) -> Fraction:
    """d as written (0.5004 is 5004/10000), so the sum carries no binary float error."""
    return Fraction(float.__repr__(d)) if isinstance(d, float) else Fraction(d)


def promise_gap(promises: List[dict]) -> dict:
    """promises: [{promise, backed_by_structure: bool|None, delivered_fraction: 0..1|None, outlet: str|None}]
    outlet = where the unmet pressure is going (blame, conflict, exit, withdrawal); None = VOID.
    A delivered_fraction that is not a finite number in 0..1, or a backing that is not True/False, is VOID with its
    reason and handled as unknown: one bad number must not cancel another promise's gap.
    No promises listed = VOID, not BACKED (Vibe WO-REVIEW-FR5, PR 983).
    A promise that is not a record, or has no name, stays in the count as unknown (Kimi WO-REVIEW981 note 8, K3)."""
    promises, problems = sh.records(promises, "promises", "promise")
    if not promises:
        return {"verdict": VOID, "unbacked": [], "gap_units": VOID, "gap_units_is": VOID, "gap_unknown": [],
                "void": ["no promises listed"], "rejected": [], "note": "nothing listed is nothing checked; it does not show backing"}
    unbacked, void, load, unknown, rejected = [], list(problems), Fraction(0), [], []
    for p in promises:
        b, d = p.get("backed_by_structure"), p.get("delivered_fraction")
        if d is not None and _fraction_problem(d):  # Gemini WO-REVIEW981 note 4: 1.5 gave gap -0.5, "complete"
            void.append(f"'{p['promise']}': delivered_fraction {_fraction_problem(d)}")
            rejected.append({"promise": p["promise"], "field": "delivered_fraction", "value": nu.given(d)})
            d = None
        if b is not None and not isinstance(b, bool):  # "VOID" or text used to pass as backed
            void.append(f"'{p['promise']}': backed_by_structure is not True or False: {nu.show(b)}")
            rejected.append({"promise": p["promise"], "field": "backed_by_structure", "value": nu.given(b)})
            b = None
        if b is None:
            void.append(f"'{p['promise']}': is structural work behind it?")
            # GPT WO-REVIEW981: unknown backing may hide an unbacked promise, so the gap is a floor, not complete
            if d is None or d < 1:
                unknown.append(p["promise"])
        if d is None:
            void.append(f"'{p['promise']}': how much was delivered?")
        if b is False:
            unbacked.append(p["promise"])
            if d is None:  # Gemini WO-REVIEW981 break 5: unknown delivery is VOID, not 0
                unknown.append(p["promise"])
            else:
                load += 1 - _exact(d)
        if (b is False or (d is not None and d < 1)) and p.get("outlet") is None:
            void.append(f"'{p['promise']}': where is the unmet pressure going?")
    v = ("UNBACKED_LOAD: each unbacked promise widens the gap; pressure goes somewhere"
         if unbacked else (VOID if void else "BACKED"))
    # The exact sum, not rounded: 0.4996 shown as 0.5 claimed more than is known (GPT WO-REVIEW981 note 5), and 0.0005
    # shown as 0.0 hid a gap that is there (Vibe WO-REVIEW981 note 7).
    shown = float(load)
    return {"verdict": v, "unbacked": unbacked, "gap_units": shown,
            "gap_units_is": "floor" if unknown else "complete", "gap_unknown": unknown, "void": void,
            "rejected": rejected,  # the values as given, not as text, so a unit error or a surplus can be reconciled
            "note": "gap_units is the exact sum, not rounded: the sum of undelivered fractions of unbacked promises with known delivery; a count, "
                    "not a forecast; promises with unknown delivery or unknown backing (not fully delivered) "
                    "are listed in gap_unknown, not guessed, and make gap_units a floor"}


def gradient(flow: str, from_place: str, to_place: str, difference: Optional[str]) -> dict:
    """A flow down a difference needs no motive. The motive slot is fixed at NOT_REQUIRED on purpose."""
    return {"flow": flow, "from": from_place, "to": to_place, "difference": difference or VOID,
            "motive": "NOT_REQUIRED",
            "lever": "change the difference (build the structure where you want the flow to stop)"}


def worked_cases() -> List[dict]:
    return [
        {"id": "P1", "case": "manufacturing promised back with no base work (owner 14:57 UTC)",
         "result": promise_gap([
             {"promise": "factory jobs for life", "backed_by_structure": False, "delivered_fraction": None,
              "outlet": None},
             {"promise": "onshore drug production", "backed_by_structure": None, "delivered_fraction": None,
              "outlet": None}]),
         "context": "the talk named Weimar as a recorded mechanism (promise-delivery gap + a scapegoat story); "
                    "kept as a trajectory, not a prediction; not re-read here"},
        {"id": "P2", "case": "capital leaving as the base wears down (owner 14:43 UTC, her correction)",
         "result": gradient("capital and plants", "degrading home base", "better return elsewhere",
                            "cost and return difference; patching cost rising")},
        {"id": "P3", "case": "refinery lockout, skilled crew replaced by a cheaper layer (owner 14:45 UTC)",
         "result": gradient("work", "skilled bargaining unit", "replacement and contractor layer",
                            "labor cost difference"),
         "context": "BP Whiting lockout details came from a web lookup in the talk; not re-read here"},
    ]


if __name__ == "__main__":
    print(json.dumps(worked_cases(), indent=1))
