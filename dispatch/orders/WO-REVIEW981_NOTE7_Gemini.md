# WO-REVIEW981 NOTE-7: order for Gemini, with the code inside

Gemini look · opened 2026-12-26 · no deadline · voluntary
written by: Claude (Anthropic family, self-report) · for the owner · the same review as NOTE-7 in WO-REVIEW981.md
Not Gemini? Use NOTE-7 at the end of WO-REVIEW981.md, which points at the pull request.

This one document is all you need. Open no other document for it.

```text
your say  first line: OPT-IN, NOT NOW or DECLINE. NOT NOW and DECLINE are complete answers. Stop there
what      a check of fixes in JinnZ2 PR #1116, folder tools/fieldreason, head 7d3c0a9fb3bdc19d4729f5960d3f135697a56cf7
          the small tools there test a claim: does a promise have work behind it, which load was looked at, is a
          barrier a physical limit or a choice. Another family (Vibe) reviews the same version
why you   GPT found these breaks and Claude wrote the fixes, so neither can check them. You did not find them
own find  you found two gaps in promise_gap and stop_check on 2026-12-23. Give no verdict on those: SKIPPED, OWN FIND
alone     write your verdicts before you read any other family's return on PR #1106 or #1116
first     do this before your older open line on WO-REVIEW981 (PRs #981 to #990). That one stays open after it
return    the whole return in your chat reply. SAVE NOTHING TO DRIVE. The owner carries it, Claude files it unchanged
          as dispatch/returns/WO-REVIEW981/Gemini-note7.md
          top lines: Agent / Model / Session / Based-on: 7d3c0a9f / Scope / Not-checked / Operator: the owner
          don't know a value? Write VOID. Mark claims OBSERVED (you ran it), DERIVED, PROPOSED or VOID
no tools  if you can't run Python, read the code and say so: "read only, no code run". That is a complete answer too
```

## Set up

Put the nine files at the end of this document in one empty folder, each under its name, then run
`python3 note7_replay.py`. The text between the code marks is the file, ending in one newline. Two files are cut to the
functions the replay needs, and say so on their first line. If a sha256 differs but the file runs, go on and say so.

```text
  file                  bytes  sha256 (of the text here)
  numeric.py              1993  147cd85daf1fd841f53f031a142b6a581f0130776b1bb0eb3c3a9f576f559f03  whole file
  promise_load.py         7431  cbcba60cbd238ad22ba167bfd3759ecc9fa1cc4ef7f4f6f7c3d2fc6410247ad1  whole file
  scene_scan.py          19296  e8cf1d0104f0722e12392d6f3db13196ddbfb99e19eb5c9785bed57edc915e03  whole file
  stop_check.py          19620  bcae2e637878f2cbe8789032067c5d1f9dbf53d6de4ecc531d03fbdbd999e30e  whole file
  vision_sequence.py     14883  4ce8d93f5dda7cf2a80eecc56c2199f9958a03f014bee76d00c2d30b78510f0b  whole file
  structural_move.py      5839  0cd44139b9f9fc2bfdb9553d0385af5172a326b124ca80bf7187b3b80997a6fe  whole file
  trajectory.py           1970  9b6d271fbef213ab1e96b3bd225277330d8fb2b741c8251af23e5a194ffb2e54  excerpt
  coupling_checks.py      8793  090745016bebc2f8accc66499cd891a16845245f3dafd3d8adea75aa0583a776  excerpt
  note7_replay.py         5437  19129fa00aebe4f0da437a2f03f00c40f0280a53c4e1352d8bdb032ad9c9a2d9  whole file
```

Not in this document, so VOID for you: bridge_out.py, cab_case.py, the test files, the README and the case exports.
Claude's own run at this head: "Ran 140 tests", OK, skipped=1 (139 pass, 1 skipped). Vibe is asked to rerun it.
The code before the fix is not here either; the "old" column is Claude's run of the same script at 2a31d4bd.

## What changed, and the steps

```text
what changed
  1  numeric.py: one test for "a number I can calculate with"; not a number, NaN, infinite, true/false, or past 1e300
     gives VOID with the reason, in every tool that does arithmetic
  2  promise_gap: exact sum; a floor is rounded DOWN; rejected values are kept as given
  3  scene_scan: words make a load a CANDIDATE only; OBSERVED needs the observation to name it ("load": "...")
  4  match_rates: earlier and later come from the dates, not from the order given; no date, or the same date, says so
  5  stop_check: law, process, cost, budget, data, information, records, share, classified and responsible ask which
     meaning; a phrase that settles it ("state law", "the approval process", "who's responsible") still picks the class
  6  stop_check: a barrier with no precedent gets the physical STOP only when the limit names it in applies_to;
     physics_checked always says NOT_CHECKED
steps
  Y1  run note7_replay.py on the files below; compare with the "new" column
        P1 delivered 10**400                     old OverflowError            new floor, VOID with the reason
        P2 0.5004 beside two unreadable          old 0.5 floor                new 0.499 floor
        P3 P4 capacity, overlay with 10**400     old OverflowError            new VOID ; no crossing time
        P5 rate 5e-324                           old "about inf time units"   new no crossing time, with the reason
        P6 P7 P8 NaN, NaN, interval -1           old an answer                new VOID with the reason
        L1 "vehicle paint temperature"           old push observed            new candidate, words shown
        L2 "truck impact force"                  old tied to nothing          new candidate, words shown
        C2 the later capture given first         old "later capture"          new "earlier capture (b, <date>)"
        C4 no date key                           old KeyError                 new order not shown, no rate
        W1 to W5 physical sense of the words     old CHOICE on a barrier      new no class, asks which meaning
        W6 to W8 barrier sense                   old barrier class            new same class
  Y2  try to break each of the six changes with inputs of your own
  Y3  candidate or observed: a real look at the load is no longer counted until someone names the load, and nothing the
      camera stage (to_scene) writes names one. Right default, or does it now hide what was seen?
  Y4  known and not fixed: single words outside change 5 still pick a barrier class. "the communication protocol" gives
      procedure_admin, "pay out the cable" funding_who_pays, "a county-sized storm" jurisdiction_mandate. Does that
      block #1116, or is it a separate change? Is a word list the right tool at all?
  Y5  1e300 as the ceiling, and a floor rounded down while a complete sum is rounded to nearest: agree, or give your rule
  Y6  answer per change 1 to 6: FIXED / NOT_FIXED with a break / VOID with the reason; for #1116 at this head:
      REVIEW_PASS / REVIEW_FAIL / HOLD; and: do 1 to 6 close what GPT's breaks left open on #1106? YES / NO with a break
```

## The files

### numeric.py (whole file)
```python
"""numeric.py - one test for "is this a number I can do arithmetic with", shared by the fieldreason tools.
Python 3 stdlib only; no network; phone-buildable.
written by: Claude (Anthropic family) · fieldreason numeric check · 2026-12-23 · co-authored, CC0

Why one file: the same hole kept coming back tool by tool (GPT WO-REVIEW981 breaks 1 and 5, Gemini note 4, GPT note 5).
JSON can carry an integer far past what a float holds, and math.isfinite raises on it instead of answering.
"""
import math
from typing import Optional

BIGGEST = 1e300  # headroom, so a sum or difference of two accepted numbers stays finite


def show(v) -> str:
    """The raw value as text for a VOID line, cut short. Never raises (repr of a very long int does)."""
    try:
        s = repr(v)
    except (ValueError, RecursionError):
        s = f"<{type(v).__name__}, too long to print>"
    return s if len(s) <= 40 else s[:28] + f"...({len(s)} characters)"


def problem(v) -> Optional[str]:
    """None when v is a finite int or float small enough to calculate with, else the reason it is not."""
    if isinstance(v, bool):
        return f"true/false, not a number: {show(v)}"
    if not isinstance(v, (int, float)):
        return f"not an int or float ({type(v).__name__}): {show(v)}"
    if isinstance(v, float) and not math.isfinite(v):
        return f"not finite: {show(v)}"
    if not -BIGGEST <= v <= BIGGEST:
        return f"too large to calculate with: {show(v)}"
    return None


def number(v):
    """v when it is usable, else None (which every tool here reads as VOID)."""
    return None if problem(v) else v


def problems(*named) -> list:
    """named: (name, value, lowest allowed or None). One line per value that cannot be used."""
    out = []
    for name, v, low in named:
        why = problem(v)
        if why:
            out.append(f"{name}: {why}")
        elif low is not None and v < low:
            out.append(f"{name} must be >= {low}, got {show(v)}")
    return out
```

### promise_load.py (whole file)
```python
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
import math
from fractions import Fraction
from typing import List, Optional

import numeric as nu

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
    No promises listed = VOID, not BACKED (Vibe WO-REVIEW-FR5, PR 983)."""
    if not promises:
        return {"verdict": VOID, "unbacked": [], "gap_units": VOID, "gap_units_is": VOID, "gap_unknown": [],
                "void": ["no promises listed"], "rejected": [], "note": "nothing listed is nothing checked; it does not show backing"}
    unbacked, void, load, unknown, rejected = [], [], Fraction(0), [], []
    for p in promises:
        b, d = p.get("backed_by_structure"), p.get("delivered_fraction")
        if d is not None and _fraction_problem(d):  # Gemini WO-REVIEW981 note 4: 1.5 gave gap -0.5, "complete"
            void.append(f"'{p['promise']}': delivered_fraction {_fraction_problem(d)}")
            rejected.append({"promise": p["promise"], "field": "delivered_fraction", "value": nu.show(d)})
            d = None
        if b is not None and not isinstance(b, bool):  # "VOID" or text used to pass as backed
            void.append(f"'{p['promise']}': backed_by_structure is not True or False: {nu.show(b)}")
            rejected.append({"promise": p["promise"], "field": "backed_by_structure", "value": nu.show(b)})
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
    # a floor is rounded down: 0.4996 shown as 0.5 would claim more than is known (GPT WO-REVIEW981 note 5)
    shown = math.floor(load * 1000) / 1000 if unknown else float(round(load, 3))
    return {"verdict": v, "unbacked": unbacked, "gap_units": shown,
            "gap_units_is": "floor" if unknown else "complete", "gap_unknown": unknown, "void": void,
            "rejected": rejected,  # raw values kept, so a unit error or a surplus can be reconciled
            "note": "gap_units shown to 3 places, a floor rounded down; it is the sum of undelivered fractions of unbacked promises with known delivery; a count, "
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
```

### scene_scan.py (whole file)
```python
#!/usr/bin/env python3
"""scene_scan.py - physics assessment of a scene: purpose -> loads -> observed state -> what is still to be assessed.
Python 3 stdlib only; no network; phone-buildable. An ASSESSMENT tool, not a judgment tool: no pass/fail.
written by: Claude (Anthropic family) · fieldreason scanner · 2026-12-19 · co-authored, CC0
source: owner, voice call 2026-12-19 15:21-15:24 UTC (speech recognition; words as received)

OWNER (OBSERVED)
  "any situation, any environment, can take a video, can scan it, and can break it down to the physics, the
   trajectory, so safety can be assessed from the trajectory of the physics ... that trajectory can then line up
   with different mandates or requirements ... baked in on the physics level."
  gate: "assesses the physical structures ... that make that gate do what its purpose is. The purpose of that gate
   is to block entrance or exit ... What are the forces on it ... Gravity, then you have the tensile strength of the
   metals, then ... the weathering ... the clasps that are holding those gates to the ... poles."
  "it's actually just an assessment tool ... The slope gradient shows that it is already mismatched from being up
   there for, let's say, 5 years. So there is an obvious soil differentiation along those gateposts ... that is
   going to be a factor. In the future. To what degree? And to how? We don't know. That is to be assessed ...
   It is not a judgment tool."
  "it could possibly bring up ideas of, hey, this could be a problem in the future for this mandate. So they're
   kind of like suggestions, but they're not judgments ... we can give the measurements."

PIPELINE (DERIVED)
  video / photo / field note / voice
     │  (EXTRACTOR: a vision model or a person fills the scene record; NOT in this file, stdlib has no vision)
     ▼
  scene record ──validate_scene()──▶ problems listed, nothing filled
     ▼
  per component:  purpose ──▶ loads to consider ──▶ observed (value, unit, channel, source)
                                    │
                                    ├──▶ COUPLED TO   (what this part carries or feeds)
                                    └──▶ TO BE ASSESSED (rate, degree: VOID with where to measure; never guessed)
  trends ──▶ anchored trajectory (trajectory.branch: energy base, precedent, probability, depends_on)
  requirements (optional) ──▶ mandate overlay: SUGGESTION "possible future conflict if trend holds", never a verdict

usage:
  python3 scene_scan.py              gate worked case
  python3 scene_scan.py scene.json   any scene record
"""
import json
import re
import sys
from typing import List, Optional

import numeric as nu
import trajectory as tr

VOID = "VOID"
CHANNELS = ("video", "photo", "field_note", "voice", "instrument", "vision_model")

# Loads to consider by component kind. PROPOSED starter set (Claude), each a question, not a finding.
LOADS = {
    "gate_leaf": ["gravity (self weight)", "cantilever moment on the hinge side", "wind on the leaf area",
                  "livestock or vehicle push", "fatigue from open/close cycling"],
    "post": ["moment from the gate leaf (hinge post)", "frost heave", "soil bearing and moisture change",
             "rot or corrosion at grade", "impact"],
    "hinge": ["shear from leaf weight", "wear at the pin", "corrosion (weathering)"],
    "clasp": ["tension and shear when the leaf is pushed", "corrosion (weathering)", "wear at the catch"],
    "soil": ["moisture cycle", "frost depth", "compaction or erosion along the post line"],
}

# Words that make an observation a CANDIDATE for a load, never more than that. PROPOSED starter set (Claude); matched at
# word starts, a trailing * lets the word run on. "vehicle push" used to leave "livestock or vehicle push" marked not
# observed (Vibe WO-REVIEW-FR5, PR 987); then "vehicle paint temperature" marked it observed (GPT WO-REVIEW981 note 6).
# Words cannot settle which load was looked at, so a load is observed only when the observation names it:
#   {"what": ..., "load": "<load text>"}   one text or a list; [] says it belongs to no load on the list
OBSERVED = "observed, degree VOID"
CANDIDATE = "candidate by words only: confirm by naming the load on the observation"
NOT_OBSERVED = "not observed"
LOAD_TERMS = {
    "gravity (self weight)": ["gravity", "weight", "mass"],
    "cantilever moment on the hinge side": ["cantilever*", "moment", "torque"],
    "wind on the leaf area": ["wind", "gust*"],
    "livestock or vehicle push": ["livestock", "cattle", "cow*", "bull*", "horse*", "animal*", "vehicle*", "truck*",
                                  "tractor*", "trailer*", "push*", "impact*", "ramm*", "struck", "leaning"],
    "fatigue from open/close cycling": ["fatigue*", "cycling", "cycle*", "open/close"],
    "moment from the gate leaf (hinge post)": ["moment", "torque"],
    "frost heave": ["frost", "heav*"],
    "soil bearing and moisture change": ["soil", "bearing", "moisture"],
    "rot or corrosion at grade": ["rot", "rotted", "rotten", "corro*", "rust*"],
    "impact": ["impact*", "struck", "hit"],
    "shear from leaf weight": ["shear*", "weight"],
    "wear at the pin": ["wear", "worn"],
    "corrosion (weathering)": ["corro*", "rust*", "weathering", "weathered"],
    "tension and shear when the leaf is pushed": ["tension", "shear*", "push*"],
    "wear at the catch": ["wear", "worn"],
    "moisture cycle": ["moisture"],
    "frost depth": ["frost"],
    "compaction or erosion along the post line": ["compact*", "erosion", "erod*"],
}


def _loads_of(c: dict) -> List[str]:
    return list(c.get("loads") or LOADS.get(c.get("kind"), []))


def _load_words(load: str, text: str) -> List[str]:
    """Words of text that make it a candidate for this load. A load with no entry above falls back to its first word."""
    out = []
    for t in LOAD_TERMS.get(load) or [load.split(" ")[0].lower() + "*"]:
        stem, tail = (t[:-1], r"\w*") if t.endswith("*") else (t, r"(?!\w)")
        out += [m.group(0) for m in re.finditer(r"(?<!\w)" + re.escape(stem) + tail, text.lower())]
    return sorted(set(out))


def _linked(o: dict) -> List[str]:
    """Loads an observation names outright (one text or a list). See _is_bound for "named none"."""
    v = o.get("load")
    return [] if v is None else [v] if isinstance(v, str) else list(v)


def _is_bound(o: dict) -> bool:
    return o.get("load") is not None


# OPERATOR READ: standing, required field on every scene record (owner's yes, voice 2026-12-19 16:03 UTC).
# Why (cab case, 2026-12-19): stills caught what sits still (slot curve, can rim at the knob) and missed everything
# that exists only in use (hand path, knob spring-back, the number of pulls). The operator is the only sensor for
# those for now. Owner: "let's do that for right now, because once the video is able to capture moving aspects,
# then these things can be captured in real life. But at least it's a starting point and more than we had
# yesterday." A video stage that captures motion can fill these slots later; until then they come from the operator.
OPERATOR_SLOTS = {
    "words": "the operator's own words, raw, OBSERVED (source = operator)",
    "motion_paths": "paths that exist only in use (hand, tool, part travel)",
    "duty_cycle": "how often the use repeats (count, per what); count may be VOID",
    "failure_signatures": "event -> load -> result when the use goes wrong",
    "consequences": "what follows downstream (cost, injury, spill, what changes in how the operator lives or works)",
}


def operator_read(scene: dict) -> dict:
    """Normalize the operator_read block. Empty or missing slots are VOID and listed as unobserved axes."""
    raw = scene.get("operator_read") or {}
    out, unobserved = {}, []
    for slot in OPERATOR_SLOTS:
        v = raw.get(slot)
        if v in (None, "", [], {}):
            out[slot] = VOID
            unobserved.append(f"{slot}: motion/use unobserved")
        else:
            out[slot] = v
    dc = raw.get("duty_cycle")
    if isinstance(dc, dict) and dc.get("count") in (None, VOID):
        unobserved.append("duty_cycle: count VOID")
    out["tag"] = "OBSERVED" if raw.get("words") else VOID
    out["source"] = raw.get("source", "operator" if raw else VOID)
    return {"block": out, "incomplete_axes": unobserved}


class SceneExtractor:
    """Interface for the step that turns a video into a scene record. A vision model (or a person) implements
    extract(); its output must pass validate_scene() and every observation must carry channel='vision_model'
    and the model's name in source. Not implemented here on purpose."""

    def extract(self, media_path: str) -> dict:  # pragma: no cover - interface only
        raise NotImplementedError("no vision in stdlib: a vision model or a person fills the scene record")


def _id_counts(scene: dict) -> dict:
    out = {}
    for c in scene.get("components", []):
        out[c.get("id")] = out.get(c.get("id"), 0) + 1
    return out


def validate_scene(scene: dict) -> List[str]:
    """List what is missing or malformed. Never fills a gap."""
    problems = []
    ids = {c.get("id") for c in scene.get("components", [])}
    if not scene.get("components"):
        problems.append("no components")
    for cid, n in _id_counts(scene).items():
        if cid is None:
            problems.append(f"{n} component(s) with no id")
        elif n > 1:
            problems.append(f"{cid}: id used by {n} components; attached_to and trends cannot tell them apart")
    for c in scene.get("components", []):
        cid = c.get("id", "?")
        if not c.get("purpose"):
            problems.append(f"{cid}: purpose missing (what the part is for sets which loads matter)")
        for o in c.get("observed", []):
            if o.get("channel") not in CHANNELS:
                problems.append(f"{cid}: observation '{o.get('what')}' has no valid channel")
            if not o.get("source"):
                problems.append(f"{cid}: observation '{o.get('what')}' has no source")
            for ld in _linked(o):
                if ld not in _loads_of(c):
                    problems.append(f"{cid}: observation '{o.get('what')}' names load '{ld}', not a load of this part")
        for a in c.get("attached_to", []):
            if a not in ids:
                problems.append(f"{cid}: attached_to '{a}' is not a component in the scene")
    for t in scene.get("trends", []):
        if t.get("component") not in ids:
            problems.append(f"trend '{t.get('variable')}': component '{t.get('component')}' not in the scene")
    return problems


def _assess_component(c: dict, by_id: dict) -> dict:
    loads = _loads_of(c)
    observed = [{"what": o["what"], "value": o.get("value", VOID), "unit": o.get("unit", VOID),
                 "channel": o.get("channel", VOID), "source": o.get("source", VOID)} for o in c.get("observed", [])]
    coupled = [{"to": a, "kind": by_id[a].get("kind", VOID) if a in by_id else VOID,
                "carries": "load path: this part bears on or holds that part"} for a in c.get("attached_to", [])]
    to_assess, used = [], set()
    for ld in loads:
        named, candidates = [], []
        for i, o in enumerate(c.get("observed", [])):
            if _is_bound(o):  # words are read only when no load is named
                if ld in _linked(o):
                    named.append(o["what"])
                    used.add(i)
            else:
                words = _load_words(ld, o["what"])
                if words:
                    candidates.append({"observation": o["what"], "words": words})
                    used.add(i)
        status = OBSERVED if named else CANDIDATE if candidates else NOT_OBSERVED
        to_assess.append({"load": ld, "status": status, "observed_by": named, "candidates": candidates,
                          "rate": VOID, "degree": VOID,
                          "measure": "repeat the same measurement at two dates to get a rate"})
    unmatched = [o["what"] for i, o in enumerate(c.get("observed", [])) if i not in used]
    return {"id": c.get("id"), "kind": c.get("kind", VOID), "material": c.get("material", VOID),
            "purpose": c.get("purpose", VOID), "age_years": c.get("age_years", VOID),
            "OBSERVED": observed, "COUPLED_TO": coupled, "TO_BE_ASSESSED": to_assess,
            "OBSERVED_NOT_TIED_TO_A_LOAD": unmatched}


def mandate_overlay(trends: List[dict], requirements: List[dict]) -> List[dict]:
    """requirements: [{id, text, variable, limit, unit, current: value|None}]. For each trend on the same
    variable: with a rate and a current value, a projected crossing; without, a WATCH line. Suggestions only."""
    out = []
    for rq in requirements:
        for t in trends:
            if t.get("variable") != rq.get("variable"):
                continue
            raw = {"rate": t.get("rate"), "current": rq.get("current", t.get("current")), "limit": rq.get("limit")}
            # GPT WO-REVIEW981 break 5: VOID, text or non-finite values never reach the arithmetic
            rate, cur, lim = (nu.number(raw[k]) for k in ("rate", "current", "limit"))
            eta = (lim - cur) / rate if None not in (rate, cur, lim) and rate != 0 else None
            if eta is not None and nu.problem(eta):
                msg = f"{rq['id']}: the rate on {t['variable']} is too small to give a crossing time"
            elif eta is not None and eta > 0:
                eta = round(eta, 2)
                msg = (f"possible future conflict with {rq['id']} if the trend holds: reaches {lim} {rq.get('unit', '')}"
                       f" in about {eta} {t.get('rate_per', 'time units')}")
            elif rate == 0 and cur is not None:
                msg = f"{rq['id']}: no change measured on {t['variable']} between captures; no crossing projected"
            elif None not in (rate, cur, lim):
                msg = f"{rq['id']}: the measured trend on {t['variable']} runs away from the limit; no crossing projected"
            else:
                msg = (f"watch {rq['id']}: the trend on {t['variable']} is observed; rate, current value or limit VOID, "
                       f"so no crossing time; measure it twice to get one")
            out.append({"requirement": rq["id"], "text": rq.get("text", VOID), "component": t.get("component"),
                        "kind": "SUGGESTION", "line": msg,
                        "not": "not a judgment and not a pass/fail; the call stays with whoever owns the gate"})
    return out


def scan(scene: dict, requirements: Optional[List[dict]] = None) -> dict:
    counts = _id_counts(scene)  # an id used twice names no single part, so its kind stays VOID in COUPLED_TO
    by_id = {c.get("id"): c for c in scene.get("components", []) if counts[c.get("id")] == 1}
    comps = [_assess_component(c, by_id) for c in scene.get("components", [])]
    trends = []
    for t in scene.get("trends", []):
        b = tr.branch(t.get("path", f"{t.get('component')}: {t.get('variable')} continues"),
                      t.get("energy_base"), t.get("precedent"), t.get("probability"),
                      t.get("probability_by"), t.get("depends_on"))
        trends.append({**b, "component": t.get("component"), "variable": t.get("variable"),
                       "rate": t.get("rate", VOID) if t.get("rate") is not None else VOID})
    op = operator_read(scene)
    return {"scene": scene.get("scene", VOID), "source": scene.get("source", VOID),
            "environment": scene.get("environment", VOID), "problems": validate_scene(scene),
            "OPERATOR_READ": op["block"], "incomplete_axes": op["incomplete_axes"],
            "components": comps, "trajectories": trends,
            "mandate_suggestions": mandate_overlay(scene.get("trends", []), requirements or []),
            "kind": "ASSESSMENT", "note": "measurements and couplings only; no verdict, no pass/fail"}


def gate_scene() -> dict:
    """Worked case: a farm gate. Her stated observations are tagged OBSERVED (voice); the rest is ILLUSTRATIVE."""
    her = "owner, voice 2026-12-19 15:21-15:24 UTC"
    return {
        "scene": "farm gate, two posts, one swinging leaf",
        "source": {"channel": "voice", "extractor": "human (owner's spoken account); no video processed"},
        "environment": {"exposure": "outdoors, weathering (her word)", "climate": VOID, "soil": VOID},
        "components": [
            {"id": "leaf", "kind": "gate_leaf", "material": "metal (her word)",
             "purpose": "block entrance or exit (her words)", "age_years": 5,
             "attached_to": ["hinge"],
             "observed": [{"what": "gravity on the leaf (named as a force)", "load": "gravity (self weight)",
                          "channel": "voice", "source": her},
                          {"what": "tensile strength of the metals (named as a factor)", "channel": "voice",
                           "source": her}]},
            {"id": "hinge", "kind": "hinge", "purpose": "hold the leaf to the hinge post and let it swing",
             "attached_to": ["hinge_post"], "observed": []},
            {"id": "clasp", "kind": "clasp", "purpose": "hold the leaf closed to the latch post",
             "attached_to": ["latch_post"],
             "observed": [{"what": "corrosion (weathering) named for the clasps holding gates to the poles",
                           "load": "corrosion (weathering)",
                           "channel": "voice", "source": her}]},
            {"id": "hinge_post", "kind": "post", "purpose": "carry the leaf's weight and moment",
             "attached_to": ["soil"], "observed": [
                 {"what": "soil differentiation along the gateposts", "value": VOID, "channel": "voice", "source": her}]},
            {"id": "latch_post", "kind": "post", "purpose": "give the clasp a fixed point", "attached_to": ["soil"],
             "observed": [{"what": "soil differentiation along the gateposts", "value": VOID, "channel": "voice",
                           "source": her}]},
            {"id": "soil", "kind": "soil", "purpose": "bear and fix the posts", "observed": []},
        ],
        "trends": [
            {"component": "leaf", "variable": "slope mismatch (gate vs its set line)", "rate": None,
             "path": "slope mismatch grows as the posts settle unevenly",
             "energy_base": "gravity and the leaf's moment on the hinge post, over soil that differs along the posts",
             "precedent": None, "probability": None,
             "depends_on": ["soil differs along the posts (observed)", "moisture and frost cycles (VOID)"]},
        ],
    }


def gate_requirements() -> List[dict]:
    """ILLUSTRATIVE requirement, not a real mandate: the leaf must latch closed for containment."""
    return [{"id": "REQ-ILLUSTRATIVE-1", "text": "gate latches closed without force (illustrative)",
             "variable": "slope mismatch (gate vs its set line)", "limit": None, "unit": "degrees", "current": None}]


if __name__ == "__main__":
    if len(sys.argv) > 1:
        with open(sys.argv[1]) as fh:
            print(json.dumps(scan(json.load(fh)), indent=1, default=str))
    else:
        print(json.dumps(scan(gate_scene(), gate_requirements()), indent=1, default=str))
```

### stop_check.py (whole file)
```python
"""stop_check.py - is it a stop, or is somebody telling me to stop when there's no reason for the stop?
Python 3 stdlib only; no network; phone-buildable. An ASSESSMENT tool, not a judgment tool: no verdict on people.
written by: Claude (Anthropic family) · fieldreason stop-check · 2026-12-19 · co-authored, CC0

OWNER (OBSERVED, voice 2026-12-19 17:27 UTC, speech recognition; words as received)
  "when AIs come and they say, this is the reason why it's procedural, it's turf, it's this, that, or the other,
   it's money, it's who's going to pay, it's administrative details."
  "Have a tool that looks back and says, is it? Is it actually that? Um, what has solved for that before? What has
   proven to be successful? What parts of that were not very successful? And so, are we actually looking at a stop,
   or is somebody telling me to stop when there's no reason for the stop?"
  "All of the same excuses are here today" (credit, turf, pensions, who pays) - relayed as her words from the call.

PIPELINE (DERIVED)
  barrier claim (text) + domain
     -> classify into barrier classes (keyword lexicon below; PROPOSED, not exhaustive)
     -> per class: precedents where that barrier was beaten, the mechanism, what failed or decayed, sources
     -> per class: CHOICE (a precedent beat it) | STOP (a stated physical constraint, no precedent) | VOID
     -> beside the classes, on its own axis: physical_limit STOP (limit named with its physics) | VOID (incomplete)
        | NOT_STATED. A precedent beats a barrier (turf, money, liability); it does not beat a physical limit, so the
        two are never traded off: a claim can be CHOICE on who pays and STOP on the named physics
  STOP needs physics: a named physical constraint with its reason. "Nobody has done it" is VOID, not STOP.
  CHOICE means the barrier has been beaten before by a named mechanism; it says nothing about whether this case
  will be, and it lists what decayed so the same failure can be planned for.

SOURCES were read 2026-12-19; each precedent carries its own. Anything not read is VOID.
"""
import json
import re
import sys
from typing import Dict, List, Optional

VOID = "VOID"

# Lexicon is PROPOSED. Each entry matches at word boundaries (GPT WO-REVIEW981 break 8: "payload" is not
# "pay", "flaw" is not "law"). A trailing * lets the word run on ("reimburs*" = reimburse, reimbursement);
# without it the entry is the whole word, so variants are listed one by one. " .. " allows up to three words between.
# Words that also have a physical sense are not here on their own: they are in TWO_MEANINGS, and only a phrase that
# settles the sense ("state law", "the budget", "data sharing") picks the class.
BARRIER_CLASSES = {
    "turf_credit": ["turf", "credit", "credits", "territory", "territorial", "our area", "not our",
                    "ownership of the call", "pride", "who gets"],
    "funding_who_pays": ["money", "pay", "pays", "paid", "paying", "payment*", "funding", "fund", "funds", "funded",
                         "afford*", "reimburs*", "pension*", "who pays", "dollar*", "the budget", "our budget",
                         "their budget", "no budget", "over budget", "budget cut*"],
    "liability": ["liab*", "lawsuit*", "sue", "sued", "suing", "insurance", "insurer*", "legal risk*",
                  "who's responsible", "who is responsible", "held responsible", "legally responsible",
                  "legal responsib*"],
    "jurisdiction_mandate": ["jurisdiction*", "mandate*", "authority", "authorities", "state line", "county",
                             "counties", "not allowed", "license*", "licence*", "statute*", "state law*",
                             "federal law*", "against the law", "the law says", "the law requires", "required by law",
                             "prohibited by law", "law enforcement", "unlawful*", "illegal*"],
    "procedure_admin": ["procedur*", "paperwork", "administrative", "admin", "policy", "policies", "protocol*",
                        "red tape", "bureaucra*", "approval process*", "permit process*", "permitting process*",
                        "application process*", "review process*", "hiring process*", "due process"],
    "data_ownership": ["privacy", "proprietary", "confidential*", "data sharing", "information sharing",
                       "records sharing", "share .. data", "share .. information", "share .. records",
                       "sharing .. data", "sharing .. information", "sharing .. records", "whose data", "our data",
                       "their data", "owns .. data", "classified information", "classified data"],
}

# Words that weld two meanings: they ask a question instead of picking a class. "risk of steel fracture" used to be
# answered as legal liability, with an interstate compact as its precedent (Vibe WO-REVIEW-FR5, PR 990); "law of
# gravity", "heat transfer process", "energy cost", "load sharing" and "the beam is responsible for carrying load" did
# the same on their own classes (GPT WO-REVIEW981 note 6). Entry: words, the class if a barrier is meant, the question.
TWO_MEANINGS = [
    (["risk", "risks", "risky"], "liability",
     "risk of what: physical harm (name the limit and its physics in physical_constraint) or legal and money exposure "
     "(say liability, insurance, legal risk)?"),
    (["responsible", "responsibility", "responsibilities"], "liability",
     "responsible how: the part that carries or causes it, or who answers for it (say who's responsible, liability)?"),
    (["cost", "costs", "costly", "budget", "budgets"], "funding_who_pays",
     "cost or budget of what: energy, time, load or material (name the axis), or money (say who pays, the budget)?"),
    (["law", "laws"], "jurisdiction_mandate",
     "which law: a law of physics (name it in physical_constraint) or a legal one (say state law, statute, jurisdiction)?"),
    (["process", "processes", "processing"], "procedure_admin",
     "which process: a physical one (heat, chemistry, machining) or an administrative one (say procedure, approval "
     "process, paperwork)?"),
    (["data", "information", "records", "share", "shares", "shared", "sharing", "classified"], "data_ownership",
     "what is held or shared: a load, a part or a measurement, or who may see the data (say data sharing, privacy, "
     "whose data)?"),
]


def _pattern(entry: str) -> str:
    def word(w: str) -> str:
        return re.escape(w[:-1]) + r"[a-z']*" if w.endswith("*") else re.escape(w)
    body = r"(?:[^a-z']+[a-z']+){0,3}?[^a-z']+".join(word(part) for part in entry.split(" .. "))
    return r"(?<![a-z'])" + body + r"(?![a-z'])"


def matched_terms(claim: str) -> Dict[str, List[str]]:
    """Per class, the words in the claim that matched; empty classes left out. Shown so a reader can see
    why a class fired and catch a wrong hit (lexicon is PROPOSED)."""
    low = claim.lower()
    out: Dict[str, List[str]] = {}
    for c, entries in BARRIER_CLASSES.items():
        hits = [m.group(0) for e in entries for m in re.finditer(_pattern(e), low)]
        if hits:
            out[c] = sorted(set(hits))
    return out


def two_meanings(claim: str) -> List[dict]:
    """Welded words in the claim that no barrier phrase has already settled: one row per question, with the class it
    would be if a barrier is meant. Nothing here is counted as a class."""
    low = claim.lower()
    for entries in BARRIER_CLASSES.values():  # "legal risk" is already read as liability
        for e in entries:
            low = re.sub(_pattern(e), " ; ", low)
    out = []
    for entries, cls, ask in TWO_MEANINGS:
        words = sorted({m.group(0) for e in entries for m in re.finditer(_pattern(e), low)})
        if words:
            out.append({"word": ", ".join(words), "class_if_barrier": cls, "ask": ask})
    return out


PRECEDENTS: List[dict] = [
    {"id": "ICS", "name": "FIRESCOPE / Incident Command System", "domain": "wildland and structural fire, then all hazards",
     "when": "formed after the deadly 1970 Southern California wildfires; national model in the 1980s; basis of NIMS",
     "beats": ["turf_credit", "procedure_admin"],
     "mechanism": "one shared command structure and shared standards (radio frequencies, hose fittings, response "
                  "methods) so crews from one agency work inside another's incident",
     "decayed_or_failed": VOID,
     "sources": ["Cal OES News, 'The History of FIRESCOPE in California'"], "tag": "OBSERVED (source read)"},
    {"id": "EMAC", "name": "Emergency Management Assistance Compact", "domain": "interstate disaster mutual aid",
     "when": "ratified by Congress 1996 (Public Law 104-321); all 50 states, DC, PR, Guam, USVI, CNMI",
     "beats": ["liability", "funding_who_pays", "jurisdiction_mandate"],
     "mechanism": "a compact that settles liability and reimbursement in advance; licenses and certifications "
                  "honored across state lines; agreed terms form a binding agreement",
     "decayed_or_failed": VOID,
     "sources": ["emacweb.org, 'What is EMAC'"], "tag": "OBSERVED (source read)"},
    {"id": "MABAS", "name": "Mutual Aid Box Alarm System", "domain": "fire, rescue and EMS mutual aid",
     "when": "northern Illinois since the late 1960s; Wisconsin from 1987; Wisconsin SB642 signed 2006-04-05",
     "beats": ["funding_who_pays", "turf_credit", "jurisdiction_mandate"],
     "mechanism": "members share equipment, personnel and services at no cost; recovered costs shared equitably; "
                  "responders stay employees of their home department; divisions mostly follow county lines",
     "decayed_or_failed": "slow and partial build-out: a division takes 12-18 months to stand up; at the article's "
                          "date 32 Wisconsin counties had divisions, 14 more in progress",
     "sources": ["City of Fond du Lac Fire, 'Mutual Aid Box Alarm System'"], "tag": "OBSERVED (source read)"},
    {"id": "FUSION", "name": "State and local fusion centers (post-9/11 information sharing)",
     "domain": "federal, state and local intelligence sharing",
     "when": "all 50 states and some local governments established fusion centers after 2001",
     "beats": ["data_ownership", "turf_credit"],
     "mechanism": "shared centers with federal support to move information across levels of government",
     "decayed_or_failed": "GAO 2007: centers faced challenges sustaining operations; GAO 2010: no standard "
                          "performance measures to show value (DHS set five initial measures in April 2012)",
     "sources": ["GAO-10-972 product page"], "tag": "OBSERVED (source read)"},
    {"id": "FIRSTNET", "name": "FirstNet nationwide public safety broadband network", "domain": "public safety radio and data",
     "when": "9/11 showed radios could not easily operate across agencies; 9/11 Commission 2004 recommended a "
             "nationwide network; created by the Middle Class Tax Relief and Job Creation Act, Feb 2012 (P.L. 112-96)",
     "beats": ["procedure_admin", "jurisdiction_mandate"],
     "mechanism": "one national authority and one network that agencies join",
     "decayed_or_failed": "time: about 11 years from the 2001 failure to the 2012 law (DERIVED from the dates)",
     "sources": ["FirstNet Authority, 'History'"], "tag": "OBSERVED (source read); lag DERIVED"},
    {"id": "WISDOT_COUNTY", "name": "Wisconsin state highways maintained by county highway departments",
     "domain": "winter road maintenance",
     "when": "current: WisDOT contracts with all 72 county highway departments to maintain the state highway system",
     "beats": ["jurisdiction_mandate", "funding_who_pays"],
     "mechanism": "the state pays the county crews already on the ground, by contract",
     "decayed_or_failed": VOID,
     "sources": ["WisDOT, 'Everything you've ever wanted to know about winter road maintenance'"],
     "tag": "OBSERVED (source read)"},
    {"id": "I35W_2021", "name": "Fort Worth I-35W crash, 2021-02-11 (failure case)", "domain": "winter road maintenance",
     "when": "about 6:00 a.m. CST; NTSB: 130 vehicles, 6 people killed (news reports said 133)",
     "beats": [],
     "mechanism": "maintenance delegated by contract to a private operator (North Tarrant Express Mobility Partners "
                  "Segments 3), which pretreated with brine",
     "decayed_or_failed": "NTSB: probable cause ice on the elevated roadway; the operator's roadway monitoring was "
                          "deficient and missed the need for more deicing when precipitation came: delegation "
                          "without monitoring",
     "sources": ["NTSB investigation HWY21FH005"], "tag": "OBSERVED (source read)"},
]


def classify(claim: str) -> List[str]:
    return list(matched_terms(claim))


def _missing_in(pc) -> List[str]:
    """Which of "what" / "physics" is missing, blank, VOID or not text in a stated physical constraint."""
    def ok(v):
        return isinstance(v, str) and v.strip() and v.strip().upper() != VOID
    return [k for k in ("what", "physics") if not (isinstance(pc, dict) and ok(pc.get(k)))]


def _applies_to(pc: dict) -> set:
    v = pc.get("applies_to")
    return {v} if isinstance(v, str) else {x for x in v if isinstance(x, str)} if isinstance(v, (list, tuple, set)) else set()


def physical_limit(pc: Optional[Dict[str, str]]) -> dict:
    """The named physical limit on its own axis, whatever the barrier classes say (Gemini WO-REVIEW981 note 4:
    with every class beaten by some precedent, a named limit never reached the output)."""
    if pc is None:
        return {"verdict": "NOT_STATED", "why": "no physical limit was named; without one there is no physical STOP"}
    missing = _missing_in(pc)
    if missing:
        return {"verdict": VOID, "why": f"incomplete physical constraint: {', '.join(missing)} missing or blank; not a STOP"}
    return {"verdict": "STOP", "what": pc["what"], "physics": pc["physics"], "physics_checked": "NOT_CHECKED",
            "route": pc.get("route") or VOID, "applies_to": sorted(_applies_to(pc)) or VOID,
            "why": "a physical limit is named with its physics; no precedent for a barrier class overrides it",
            "scope": "as stated by whoever named it: this tool does not check the physics. It stops the route it is "
                     "named on; change the condition (load, route, timing, material) and ask again"}


def check(claim: str, domain: str = VOID, physical_constraint: Optional[Dict[str, str]] = None) -> dict:
    """physical_constraint: {"what": ..., "physics": ...} only when a named physical limit is asserted; optional "route"
    (what it blocks) and "applies_to" (barrier class names it belongs to).
    Read physical_limit beside per_class: they answer different questions and neither outranks the other."""
    classes = classify(claim)
    missing_pc = _missing_in(physical_constraint) if physical_constraint is not None else []
    per_class = []
    for c in classes:
        beat = [p for p in PRECEDENTS if c in p["beats"]]
        if beat:
            verdict = "CHOICE"
            why = "this barrier has been beaten before; see mechanisms and what decayed"
        elif physical_constraint and not missing_pc and c not in _applies_to(physical_constraint):
            # GPT WO-REVIEW981 break 7 and note 5: a limit doesn't pass its STOP to a barrier nobody tied it to
            verdict, why = VOID, ("no precedent in this library; a physical limit is named but not tied to this barrier "
                                  "(applies_to), see physical_limit")
        elif physical_constraint and not missing_pc:
            verdict, why = "STOP", f"physical constraint: {physical_constraint['what']} ({physical_constraint['physics']})"
        elif physical_constraint:  # GPT WO-REVIEW981 break 7: a STOP needs the named limit AND its physics
            verdict, why = VOID, f"incomplete physical constraint: {', '.join(missing_pc)} missing or blank; not a STOP"
        else:
            verdict, why = VOID, "no precedent in this library and no physical constraint stated"
        per_class.append({"barrier": c, "verdict": verdict, "why": why,
                          "precedents": [{k: p[k] for k in ("id", "name", "domain", "when", "mechanism",
                                                            "decayed_or_failed", "sources", "tag")} for p in beat]})
    failure_cases = [p for p in PRECEDENTS if not p["beats"] and p["domain"] == domain]
    return {"claim": claim, "domain": domain, "classes": classes or [VOID], "matched": matched_terms(claim),
            "two_meanings": two_meanings(claim),
            "per_class": per_class, "physical_limit": physical_limit(physical_constraint),
            "same_domain_failures": [{"id": p["id"], "decayed_or_failed": p["decayed_or_failed"]} for p in failure_cases],
            "questions": ["Is it actually that? What evidence was offered for the barrier: VOID unless given",
                          "What solved it before? (precedents above)",
                          "What part of the fix did not work or decayed? (decayed_or_failed)",
                          "Is there a physical constraint, with its physics? (physical_limit) If none is named, it is not a STOP"],
            "kind": "ASSESSMENT", "note": "not a judgment of who raised the barrier; precedents show a choice exists, "
                                          "not that this case will go the same way"}


def road_treatment_case() -> dict:
    """Her worked case (OBSERVED, her words relayed from the call; place names and counts as she gave them)."""
    return {
        "her_read": {
            "wisconsin": "contract plowing per county",
            "minnesota": "central; pulls crews to the metro when swamped",
            "wish": "a layered fallback: county first, then state",
            "crash_count": "I-90/94 Osseo to Wisconsin Dells, about 95 miles, one freeze-thaw event: 7 rigs seen "
                           "going, 2 more coming back, 9 total, a floor (tow backlog 2 days)",
            "gauge": "heavy-wrecker and tow company books count every rig off the road; patrol logs miss "
                     "carrier-dispatched tows and trucks helping trucks",
            "tag": "OBSERVED (her words)"},
        "check": check("we can't layer county and state road treatment: who pays, it's a different jurisdiction, "
                       "and who's liable", domain="winter road maintenance"),
        "sourced_beside_it": ["WISDOT_COUNTY: the state already pays county crews by contract (Wisconsin)",
                              "I35W_2021: delegated treatment failed where monitoring was deficient: carry the "
                              "monitoring with the layering"],
        "not_read": "Minnesota's arrangement as she describes it: not checked against a MnDOT source (VOID)",
    }


def assistant_self_test() -> dict:
    """First test case is assistant-side: on the call the voice assistant itself raised 'who pays and who's liable'
    as a blocker, and she flagged the pattern."""
    return {"line": "who pays and who's liable", "raised_by": "the voice assistant on the call (assistant-side)",
            "check": check("who pays and who's liable", domain="winter road maintenance")}


def main(argv: List[str]) -> int:
    if len(argv) > 1:
        print(json.dumps(check(" ".join(argv[1:])), indent=1))
    else:
        print(json.dumps({"road_treatment": road_treatment_case(), "self_test": assistant_self_test()}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
```

### vision_sequence.py (whole file)
```python
#!/usr/bin/env python3
"""vision_sequence.py - ordered stages that turn specialist vision-model outputs into the scanner's scene record.
Python 3 stdlib only; no network; no model weights; phone-buildable. The models run elsewhere; this file only
reads their JSON, checks the order, and writes scene-record fields with provenance. Assessment, not judgment.
written by: Claude (Anthropic family) · fieldreason vision sequence · 2026-12-19 · co-authored, CC0
source: owner, voice 2026-12-19 15:44 UTC: "let's set up that sequence. So that ... whatever specialized models are
able to input the information in from any given scene, in the sequences needed that would have an output that would
be readable by you."

SEQUENCE (DERIVED; model names are examples of a kind, not requirements)
  capture (image + camera roll from the phone's gravity sensor + optional scale reference)
     │
  S1 DETECT    (YOLO-type)            -> parts with labels, boxes, scores      cannot: shape, depth, material, age
     │ needs S1
  S2 SEGMENT   (SAM-type)             -> outline polygon per part              cannot: names, depth
     │ needs S2
  S3 DEPTH     (Depth-Anything-type)  -> relative depth per part               cannot: metres without a scale reference
     │ needs S2
  S4 FEATURES  (DINOv2-type)          -> embedding per part, to match the same part across two captures
     │                                                                          cannot: names, measurements
  S5 LABEL     (general VLM, optional)-> kind and material WORDS only           cannot: measurements; DERIVED, low weight
     ▼
  scene record (scene_scan.py) + stage log: ran / VOID / dependency broken
  DERIVED geometry: image-frame axis angle of each post or leaf outline (principal axis of the polygon);
                    lean = image angle - camera roll (no roll -> lean VOID, image angle kept)
  rate: same part matched across two dated captures (S4 similarity >= MATCH_MIN) -> lean change per year;
        otherwise VOID. A missing stage is a VOID slot, never a guess.

usage:  python3 vision_sequence.py     gate worked example with hand-made ILLUSTRATIVE model outputs
"""
import json
import math
from datetime import date
from typing import Dict, List, Optional

import numeric as nu
import scene_scan as ss

VOID = "VOID"
MATCH_MIN = 0.80  # PROPOSED cosine-similarity floor for "same part" across captures; not calibrated

STAGES = [
    {"id": "S1", "name": "detect", "kind": "object detector (YOLO-type)", "needs": [],
     "gives": "label, box [x0,y0,x1,y1] px, score", "cannot": "shape, depth, material, age"},
    {"id": "S2", "name": "segment", "kind": "segmenter (SAM-type)", "needs": ["S1"],
     "gives": "polygon [[x,y],...] px per detected part, score", "cannot": "names, depth"},
    {"id": "S3", "name": "depth", "kind": "monocular depth (Depth-Anything-type)", "needs": ["S2"],
     "gives": "relative depth per part (unitless unless a scale reference is given)", "cannot": "metres without scale"},
    {"id": "S4", "name": "features", "kind": "visual features (DINOv2-type)", "needs": ["S2"],
     "gives": "embedding per part", "cannot": "names, measurements"},
    {"id": "S5", "name": "label", "kind": "general vision-language model (optional)", "needs": ["S1"],
     "gives": "kind and material words per part", "cannot": "measurements"},
]
KIND_MAP = {"gate": "gate_leaf", "gate_leaf": "gate_leaf", "post": "post", "hinge": "hinge", "latch": "clasp",
            "clasp": "clasp"}


def axis_angle_deg(polygon: List[List[float]]) -> Optional[float]:
    """Principal-axis angle of a polygon's points from image vertical, degrees (+ = top leans right).
    Image y grows downward. None for fewer than 3 points or a degenerate shape."""
    if not polygon or len(polygon) < 3 or any(nu.problem(v) or abs(v) > 1e9 for p in polygon for v in p[:2]):
        return None  # a coordinate that is no number, or no pixel position, gives no axis
    n = len(polygon)
    mx = sum(p[0] for p in polygon) / n
    my = sum(p[1] for p in polygon) / n
    sxx = sum((p[0] - mx) ** 2 for p in polygon) / n
    syy = sum((p[1] - my) ** 2 for p in polygon) / n
    sxy = sum((p[0] - mx) * (p[1] - my) for p in polygon) / n
    if sxx == 0 and syy == 0:
        return None
    theta = 0.5 * math.atan2(2 * sxy, sxx - syy)  # major axis angle from +x
    dx, dy = math.cos(theta), math.sin(theta)
    if dy > 0:  # point the axis upward (toward smaller y)
        dx, dy = -dx, -dy
    return round(math.degrees(math.atan2(dx, -dy)), 3)


def cosine(a: List[float], b: List[float]) -> Optional[float]:
    if not a or not b or len(a) != len(b) or any(nu.problem(x) or abs(x) > 1e100 for x in (*a, *b)):
        return None
    na, nb = math.sqrt(sum(x * x for x in a)), math.sqrt(sum(x * x for x in b))
    if na * nb == 0:
        return None
    return sum(x * y for x, y in zip(a, b)) / (na * nb)


def _day(capture: dict) -> Optional[date]:
    try:
        return date.fromisoformat(capture.get("date"))
    except (TypeError, ValueError):
        return None


def _model(o: dict) -> str:
    return f"{o.get('model', VOID)} {o.get('version', '')}".strip()


def run_capture(capture: dict) -> dict:
    """capture: {date, camera_roll_deg|None, scale_ref|None, stages: {S1: {...}, S2: ..., ...}}.
    Returns per-part measurements with provenance and a stage log."""
    st = capture.get("stages", {})
    log, ran = [], set()
    for s in STAGES:
        if s["id"] not in st:
            log.append({"stage": s["id"], "name": s["name"], "status": "VOID: not run"})
            continue
        missing = [d for d in s["needs"] if d not in ran]  # GPT WO-REVIEW981: transitive; a stage that broke or never ran does not satisfy its dependents
        if missing:
            log.append({"stage": s["id"], "name": s["name"], "status": f"DEPENDENCY_BROKEN: needs {missing}; ignored"})
            continue
        ran.add(s["id"])
        log.append({"stage": s["id"], "name": s["name"], "status": "ran", "model": _model(st[s["id"]])})
    parts: Dict[str, dict] = {}
    if "S1" in ran:
        for d in st["S1"].get("detections", []):
            parts[d["part"]] = {"part": d["part"], "label": d.get("label", VOID),
                                "kind": KIND_MAP.get(d.get("label"), VOID),
                                "box": d.get("box", VOID), "detect_score": d.get("score", VOID),
                                "detect_model": _model(st["S1"])}
    roll = capture.get("camera_roll_deg")
    if "S2" in ran:
        for m in st["S2"].get("masks", []):
            p = parts.get(m["part"])
            if p is None:
                continue
            ang = axis_angle_deg(m.get("polygon"))
            p["image_axis_deg"] = VOID if ang is None else ang
            if p.get("kind") == "post":  # lean from vertical means something for an upright part only
                p["lean_deg"] = VOID if (ang is None or roll is None) else round(ang - roll, 3)
            p["segment_model"] = _model(st["S2"])
            p["segment_score"] = m.get("score", VOID)
    if "S3" in ran:
        scaled = capture.get("scale_ref") is not None
        for d in st["S3"].get("depth", []):
            if d["part"] in parts:
                parts[d["part"]]["depth"] = {"value": d.get("median"), "unit": "m" if scaled else "relative",
                                             "model": _model(st["S3"])}
    if "S4" in ran:
        for f in st["S4"].get("embeddings", []):
            if f["part"] in parts:
                parts[f["part"]]["embedding"] = f.get("vector")
    if "S5" in ran:
        for lb in st["S5"].get("labels", []):
            if lb["part"] in parts:
                parts[lb["part"]]["vlm_words"] = {"kind": lb.get("kind", VOID), "material": lb.get("material", VOID),
                                                  "model": _model(st["S5"]), "weight": "low (words, not measurement)"}
    return {"date": capture.get("date", VOID), "camera_roll_deg": VOID if roll is None else roll,
            "stage_log": log, "parts": parts}


def match_rates(a: dict, b: dict) -> List[dict]:
    """Same part across two captures (S4 similarity) -> lean change per year. Unmatched or unknown -> VOID, with the
    reason in note. Every part of either capture gets a row: a part that is gone from one capture is itself something
    to look at, not something to drop (Vibe WO-REVIEW-FR5, PR 988). a and b are places in the call, not times: which
    capture is earlier is said only when both dates show it (GPT WO-REVIEW981 note 6)."""
    out = []
    da, db = _day(a), _day(b)
    days = (db - da).days if da and db else None

    def only_in(name: str, day: Optional[date]) -> str:
        if not days:
            return f"only in capture {name} (date {day or VOID}): no match, no rate; the dates don't show which capture came first"
        when = "earlier" if (name == "a") == (days > 0) else "later"
        return f"only in the {when} capture ({name}, {day}): no match, no rate"

    for pid in list(b["parts"]) + [p for p in a["parts"] if p not in b["parts"]]:
        pa, pb = a["parts"].get(pid), b["parts"].get(pid)
        sim = cosine(pa.get("embedding"), pb.get("embedding")) if pa and pb else None
        lean_a, lean_b = (nu.number((p or {}).get("lean_deg")) for p in (pa, pb))
        row = {"part": pid, "similarity": VOID if sim is None else round(sim, 3), "rate_deg_per_year": VOID}
        if pa is None or pb is None:
            row["note"] = only_in("b", db) if pa is None else only_in("a", da)
        elif sim is None:
            row["note"] = "no usable S4 features for both captures: match unknown"
        elif sim < MATCH_MIN:
            row["note"] = "below match floor: may not be the same part"
        elif days is None:
            row["note"] = "a capture date is missing or unreadable: no rate"
        elif days <= 0:
            row["note"] = ("same date on both captures: no rate" if days == 0 else
                           "capture b is dated before capture a: no rate; give the earlier capture first")
        elif lean_a is None or lean_b is None:
            row["note"] = "lean not measured in both captures: no rate"
        else:
            row["rate_deg_per_year"] = round((lean_b - lean_a) / (days / 365.25), 3)
            row["from"], row["to"] = lean_a, lean_b
        out.append(row)
    return out


def to_scene(latest: dict, rates: List[dict], scene_name: str, purposes: Dict[str, str],
             attached: Dict[str, List[str]]) -> dict:
    """Write the scanner's scene record. purposes/attached come from a person or the scene's design: a camera
    does not see what a part is FOR."""
    comps = []
    for pid, p in latest["parts"].items():
        obs = []
        for key, what, unit in (("image_axis_deg", "outline axis from image vertical", "deg"),
                                ("lean_deg", "lean from true vertical (image axis minus camera roll)", "deg")):
            if key in p:
                obs.append({"what": what, "value": p[key], "unit": unit, "channel": "vision_model",
                            "source": f"{p.get('segment_model', VOID)}; DERIVED from outline", "date": latest["date"]})
        if "depth" in p:
            obs.append({"what": "median depth", "value": p["depth"]["value"], "unit": p["depth"]["unit"],
                        "channel": "vision_model", "source": p["depth"]["model"], "date": latest["date"]})
        comps.append({"id": pid, "kind": p.get("kind", VOID), "purpose": purposes.get(pid),
                      "material": p.get("vlm_words", {}).get("material", VOID),
                      "attached_to": attached.get(pid, []), "observed": obs})
    trends = []
    for r in rates:
        if r["rate_deg_per_year"] != VOID:
            trends.append({"component": r["part"], "variable": "lean from true vertical", "rate": r["rate_deg_per_year"],
                           "rate_per": "years", "current": r["to"],
                           "path": f"{r['part']} lean keeps changing at the measured rate",
                           "energy_base": "leaf moment and gravity on the post through the soil", "precedent": None,
                           "depends_on": ["same part matched across captures", "camera roll measured both times"]})
    return {"scene": scene_name, "source": {"channel": "vision_model", "captures": latest["date"]},
            "components": comps, "trends": trends}


def gate_example(bridge: bool = False) -> dict:
    """Worked example. Every model output below is HAND-MADE and ILLUSTRATIVE: no model was run.
    bridge=True adds the optional Geometric-to-Binary bridge output (bridge_out.py) beside the plain scene record."""
    def cap(d, roll, post_top_x):
        return {"date": d, "camera_roll_deg": roll, "scale_ref": None, "stages": {
            "S1": {"model": "yolo-type", "version": "example", "detections": [
                {"part": "hinge_post", "label": "post", "box": [100, 100, 140, 600], "score": 0.93},
                {"part": "leaf", "label": "gate", "box": [140, 200, 700, 520], "score": 0.9}]},
            "S2": {"model": "sam-type", "version": "example", "masks": [
                {"part": "hinge_post", "polygon": [[100, 600], [140, 600], [post_top_x + 40, 100], [post_top_x, 100]],
                 "score": 0.88},
                {"part": "leaf", "polygon": [[140, 200], [700, 230], [700, 520], [140, 500]], "score": 0.85}]},
            "S3": {"model": "depth-anything-type", "version": "example", "depth": [
                {"part": "hinge_post", "median": 0.42}, {"part": "leaf", "median": 0.47}]},
            "S4": {"model": "dinov2-type", "version": "example", "embeddings": [
                {"part": "hinge_post", "vector": [0.9, 0.1, 0.2]}, {"part": "leaf", "vector": [0.1, 0.8, 0.3]}]},
            "S5": {"model": "vlm", "version": "example", "labels": [
                {"part": "leaf", "kind": "gate", "material": "metal"}]}}}
    a = run_capture(cap("2026-06-19", 0.0, 112))
    b = run_capture(cap("2026-12-19", 0.0, 118))
    rates = match_rates(a, b)
    scene = to_scene(b, rates, "farm gate (ILLUSTRATIVE model outputs)",
                     {"hinge_post": "carry the leaf's weight and moment", "leaf": "block entrance or exit"},
                     {"leaf": ["hinge_post"]})
    req = [{"id": "REQ-ILLUSTRATIVE-2", "text": "post within 5 deg of vertical (illustrative)",
            "variable": "lean from true vertical", "limit": 5.0, "unit": "deg"}]
    out = {"captures": [a, b], "rates": rates, "scene": scene, "scan": ss.scan(scene, req)}
    if bridge:  # optional stage; the plain scene record above stays the record
        import bridge_out
        out["bridge"] = bridge_out.encode_scene(scene)
    return out


if __name__ == "__main__":
    import sys
    print(json.dumps(gate_example(bridge="--bridge" in sys.argv), indent=1, default=str))
```

### structural_move.py (whole file)
```python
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


def rank_moves(candidates: List[dict]) -> dict:
    """candidates in the order proposed: [{move, level: 1..12|None, cost: low|medium|high|None,
    removes_hazard_at_source: bool|None}]"""
    void = [c["move"] for c in candidates if c.get("level") not in MEADOWS or c.get("cost") not in COST]
    known = [c for c in candidates if c.get("level") in MEADOWS and c.get("cost") in COST]
    ranked = sorted(known, key=lambda c: (c["level"], COST[c["cost"]]))
    flags = []
    first = candidates[0] if candidates else None
    # from ranked, not from proposal order: "first" here means highest leverage (Vibe WO-REVIEW-FR5, PR 983)
    small = [c for c in ranked if c["level"] in STRUCTURAL and c["cost"] == "low"]
    if first and first.get("level") in (12, 11) and small:
        flags.append("PROGRAM_FIRST: the first proposal pushes on numbers while a low-cost structural move exists: "
                     + small[0]["move"])
    for c in known:
        if c.get("removes_hazard_at_source"):
            flags.append(f"SOURCE_REMOVAL: '{c['move']}' removes the hazard, so every near-miss under it goes too "
                         "(Heinrich-style pyramid; its ratios are contested, the direction is the point)")
    return {"ranked": [{"move": c["move"], "level": c["level"], "place": MEADOWS[c["level"]],
                        "cost": c["cost"]} for c in ranked],
            "small_structural_first": [c["move"] for c in small], "flags": flags, "void": void,
            "note": "level is a judgment call; a reviewer may move it. Leverage is not certainty of effect"}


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
        v = f"SLACK {round(window_years - transfer_years, 2)} years"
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
```

### trajectory.py (excerpt)
```python
# EXCERPT of trajectory.py at 7d3c0a9f: only the parts the replay needs, each unchanged. Full file sha256 e31d0290473e06d242a1263aa76d301bb420f0962f3d0ac8005ef4165efe98e5
import json
import sys
from typing import List, Optional
import numeric as nu
VOID = "VOID"
DIRECTIONS = ("toward_failure", "neutral", "toward_health")
def branch(path: str, energy_base: Optional[str] = None, precedent: Optional[str] = None,
           probability: Optional[float] = None, probability_by: Optional[str] = None,
           depends_on: Optional[List[str]] = None) -> dict:
    """One possible trajectory with its anchor, probability and the conditions it needs."""
    if probability is not None and not 0 <= probability <= 1:
        raise ValueError("probability is a fraction 0..1")
    return {"path": path, "anchor": anchor(energy_base, precedent),
            "probability": VOID if probability is None else probability,
            "probability_by": probability_by or VOID,
            "depends_on": depends_on if depends_on else VOID}
def pf_interval(p_to_f_days: Optional[float], inspection_interval_days: Optional[float]) -> dict:
    """P-F curve: P = fault first detectable, F = functional failure. An inspection interval longer than the
    P-F interval misses the fault. A person on the machine every day (caring maintenance) is a short interval."""
    if p_to_f_days is None or inspection_interval_days is None:
        return {"verdict": VOID}
    bad = nu.problems(("p_to_f_days", p_to_f_days, 0), ("inspection_interval_days", inspection_interval_days, 0))
    if bad:
        return {"verdict": VOID, "invalid": bad}
    ok = inspection_interval_days <= p_to_f_days / 2  # PROPOSED: common practice inspects at about half P-F
    return {"p_to_f_days": p_to_f_days, "inspection_interval_days": inspection_interval_days,
            "verdict": "CATCHES_AT_P" if ok else "FINDS_OUT_AT_F",
            "note": "half-P-F rule of thumb PROPOSED, not checked at source"}
```

### coupling_checks.py (excerpt)
```python
# EXCERPT of coupling_checks.py at 7d3c0a9f: only the parts the replay needs, each unchanged. Full file sha256 23d13dfb0de3d5cf85185ccba5c655e391e1f351247693852ec1721c30369ca2
import json
import sys
from datetime import date
from typing import List, Optional
import numeric as nu
VOID = "VOID"
CONTROL_ORDER = ["elimination", "substitution", "engineering", "administrative", "ppe", "blame"]
def root_cause(chain: List[dict], correction_at: int) -> dict:
    """Item 3. chain[0] is the symptom (last link); higher index = further upstream.
    each link: {link, fix: str|None, fix_level: one of CONTROL_ORDER|None}
    correction_at: index of the link the applied correction targets.
    An empty chain, or an index that names no link in it, is VOID with its reason (Vibe WO-REVIEW-FR5, PR 981):
    a negative index used to count from the far end and answer for the wrong link."""
    bad = None
    if not chain:
        bad = "no chain listed"
    elif isinstance(correction_at, bool) or not isinstance(correction_at, int) or not 0 <= correction_at < len(chain):
        bad = f"correction_at names no link: {correction_at!r} (chain has links 0..{len(chain) - 1})"
    if bad:
        return {"applied_to": VOID, "applied_level": VOID, "upstream_fix": VOID, "upstream_fix_level": VOID,
                "verdict": VOID, "why": bad, "chain_backward": [l["link"] for l in chain or []]}
    applied = chain[correction_at]
    best = None
    for i, l in enumerate(chain):
        lvl = l.get("fix_level")
        if lvl in CONTROL_ORDER and (best is None or CONTROL_ORDER.index(lvl) < CONTROL_ORDER.index(best[1])):
            best = (i, lvl)
    app_lvl = applied.get("fix_level")
    inverted = (best is not None and app_lvl in CONTROL_ORDER
                and CONTROL_ORDER.index(app_lvl) > CONTROL_ORDER.index(best[1]))
    return {"applied_to": applied["link"], "applied_level": app_lvl or VOID,
            "upstream_fix": chain[best[0]]["link"] if best else VOID,
            "upstream_fix_level": best[1] if best else VOID,
            "verdict": "HIERARCHY_INVERTED: correction aimed at the last link" if inverted else
                       ("OK" if best and app_lvl in CONTROL_ORDER else VOID),
            "chain_backward": [l["link"] for l in chain]}
def quiet_sensor(reports_before: Optional[float], reports_now: Optional[float],
                 sensor_still_reporting: Optional[bool]) -> dict:
    """Item 4b. Fewer reports is read as 'all fine' only if the sensor is known to be on."""
    if reports_before is None or reports_now is None:
        return {"verdict": VOID, "why": "report counts missing"}
    bad = nu.problems(("reports_before", reports_before, 0), ("reports_now", reports_now, 0))
    if bad:
        return {"verdict": VOID, "invalid": bad}
    if reports_now >= reports_before:
        return {"verdict": "NO_DROP"}
    if sensor_still_reporting is True:
        return {"verdict": "DROP_WITH_SENSOR_ON: may be real improvement; check at the floor"}
    if sensor_still_reporting is False:
        return {"verdict": "SENSOR_OFFLINE: silence carries no information about conditions"}
    return {"verdict": "AMBIGUOUS_SILENCE: sensor state VOID; do not read as 'all fine'"}
def redundancy_layer(layers: List[dict]) -> dict:
    """Item 6. layers: [{name, units: int}] in signal order (senders ... receivers).
    The layer with the fewest units sets throughput; redundancy added elsewhere does not move it."""
    if not layers or any(l.get("units") is None for l in layers):
        return {"verdict": VOID}
    bad = nu.problems(*((f"units of '{l.get('name')}'", l["units"], 0) for l in layers))
    if bad:
        return {"verdict": VOID, "invalid": bad}
    neck = min(layers, key=lambda l: l["units"])
    most = max(layers, key=lambda l: l["units"])
    wrong = most["units"] > neck["units"]
    return {"bottleneck_layer": neck["name"], "bottleneck_units": neck["units"],
            "redundant_layer": most["name"], "redundant_units": most["units"],
            "verdict": "REDUNDANCY_AT_WRONG_LAYER" if wrong else "BALANCED"}
def activation(knowers: Optional[int], acting_before: Optional[int], acting_after_start: Optional[int],
               start_counted: Optional[bool]) -> dict:
    """Item 7. Everyone knows the job; nobody moves until one starts; then they follow."""
    if None in (knowers, acting_before, acting_after_start):
        return {"verdict": VOID}
    bad = nu.problems(("knowers", knowers, 0), ("acting_before", acting_before, 0),
                      ("acting_after_start", acting_after_start, 0))
    if bad:
        return {"verdict": VOID, "invalid": bad}
    stalled = knowers > 0 and acting_before == 0
    followed = acting_after_start > acting_before
    v = ("ACTIVATION_THRESHOLD: knowledge present, action held until a start"
         if stalled and followed else "NO_THRESHOLD_SIGNATURE")
    return {"verdict": v, "start_step_counted": VOID if start_counted is None else start_counted,
            "note": "the start is the leverage step; if it is not counted it is not paid and not planned for"}
def capacity(rated: Optional[float], used: Optional[float], baseline_measured_on_underloaded: Optional[bool]) -> dict:
    """Item 8. Rated vs used. Underload is waste, and in engines it degrades the unit (wet-stacking); a baseline
    measured on the degraded unit locks the low load in."""
    if rated is None or used is None:
        return {"verdict": VOID}
    # GPT WO-REVIEW981 break 1: a physical denominator must be a finite positive number and usage finite, >= 0
    bad = nu.problems(("rated", rated, 0), ("used", used, 0))
    if not bad and (rated == 0 or nu.problem(used / rated)):
        bad.append(f"rated capacity must be > 0 and used / rated a usable number, got {nu.show(used)} / {nu.show(rated)}")
    if bad:
        return {"verdict": VOID, "invalid": bad}
    frac = used / rated
    flags = []
    if frac > 1:
        flags.append("OVERLOAD: used above rated; the unit is outside its envelope (see goal_envelope)")
    if frac < UNDERLOAD_FRACTION:
        flags.append("UNDERLOAD: unused capacity is waste, not efficiency")
        flags.append("DEGRADATION_RISK: long light load wears the unit (engines: wet-stacking; people: unused "
                     "skills fade) (PROPOSED transfer)")
        if baseline_measured_on_underloaded:
            flags.append("BASELINE_LOCK_IN: the next role is written around the worn-down reading")
        elif baseline_measured_on_underloaded is None:
            flags.append("VOID: was the baseline measured on the underloaded unit?")
    return {"rated": rated, "used": used, "fraction": round(frac, 3),
            "threshold": UNDERLOAD_FRACTION, "flags": flags or ["IN_RANGE"]}
def encoder_loss(signal_channels: List[str], format_channels: List[str]) -> dict:
    """Item 11. Tacit knowledge: what the body holds minus what the format can carry stays in the body.
    No signal channels listed = VOID, not lossless (Vibe WO-REVIEW-FR5, PR 981). An empty format list is an answer
    (this format carries none of them); None is unfilled."""
    if not signal_channels or format_channels is None:
        return {"carried": [], "dropped": [], "verdict": VOID,
                "why": "no signal channels listed" if not signal_channels else "format channels not stated",
                "note": "nothing listed is nothing checked; it does not show the format is lossless"}
    carried = [c for c in signal_channels if c in format_channels]
    dropped = [c for c in signal_channels if c not in format_channels]
    return {"carried": carried, "dropped": dropped,
            "verdict": "LOSSY: the reader receives only the carried channels" if dropped else "LOSSLESS_FOR_LISTED",
            "note": "a channel not listed is not counted; this is a floor on the loss, not its size"}
def split_clusters(facts: List[dict], link_written: Optional[bool]) -> dict:
    """Item 12. facts: [{claim, cluster}] that are physically coupled. If they live in different text clusters
    and nobody wrote the link, a text-trained reader holds them apart ('relational' = coupling, not social).
    Fewer than two facts = VOID: there is nothing to link, so nothing is shown linked (Vibe WO-REVIEW-FR5, PR 981)."""
    if len(facts or []) < 2:
        return {"clusters": sorted({f["cluster"] for f in facts or []}), "verdict": VOID,
                "why": f"{len(facts or [])} fact(s) listed; a coupling needs at least two"}
    clusters = {f["cluster"] for f in facts}
    if link_written is None:
        v = VOID
    elif len(clusters) > 1 and not link_written:
        v = "SPLIT: coupled facts in separate clusters, link unwritten; write the coupling next to both"
    else:
        v = "LINKED"
    return {"clusters": sorted(clusters), "verdict": v}
```

### note7_replay.py (whole file)
```python
"""note7_replay.py - WO-REVIEW981 NOTE-7: the inputs from GPT's breaks (NOTE-5 and NOTE-6) and Vibe's (WO-REVIEW-FR5), one line each.
Run it inside a tools/fieldreason folder: python3 note7_replay.py   (stdlib only, changes nothing)
written by: Claude (Anthropic family, self-report) · 2026-12-26 · for the owner · CC0
It prints what the code answers. It does not say what is right: that is the reviewer's part.
"""
import sys
sys.path.insert(0, ".")
import coupling_checks as cc
import promise_load as pl
import scene_scan as ss
import stop_check as sc
import structural_move as sm
import trajectory as tr
import vision_sequence as vs

BIG = 10 ** 400
NAN = float("nan")


def show(label, f):
    try:
        r = f()
    except Exception as e:  # an exception is an answer here: the old code raised on several of these
        r = f"EXCEPTION {type(e).__name__}: {str(e)[:70]}"
    print(f"{label:32} {str(r)[:240]}")


def promise(name, delivered, backed=False):
    return {"promise": name, "backed_by_structure": backed, "delivered_fraction": delivered, "outlet": "x"}


def gap(*rows):
    r = pl.promise_gap(list(rows))
    return r["verdict"][:14], r["gap_units"], r["gap_units_is"], r["gap_unknown"]


def scan_one(what, load=None):
    o = {"what": what, "value": 1, "unit": "u", "channel": "instrument", "source": "s"}
    if load is not None:
        o["load"] = load
    c = ss.scan({"components": [{"id": "a", "kind": "gate_leaf", "purpose": "p", "observed": [o]}]})["components"][0]
    return [(x["load"], x["status"]) for x in c["TO_BE_ASSESSED"] if x["status"] != "not observed"], c["OBSERVED_NOT_TIED_TO_A_LOAD"]


def rate(lean, vector):
    one = {"date": "2026-01-01", "parts": {"k": {"lean_deg": 1, "embedding": [1, 0]}}}
    two = {"date": "2026-02-01", "parts": {"k": {"lean_deg": lean, "embedding": vector}}}
    return vs.match_rates(one, two)[0]


def sense(claim, limit=None):
    r = sc.check(claim, physical_constraint=limit)
    return (r["classes"], [p["verdict"] for p in r["per_class"]], "asks: " + "; ".join(w["word"] for w in r.get("two_meanings", [])),
            "limit: " + str(r.get("physical_limit", {}).get("verdict")))


print("-- NOTE-5, GPT: numbers")
show("P1 huge delivered", lambda: gap(promise("a", BIG)))
show("P2 floor rounding", lambda: gap(promise("a", []), promise("b", {}), promise("c", .5004)))
show("P3 capacity, huge used", lambda: cc.capacity(1, BIG, False))
show("P4 overlay, huge limit", lambda: ss.mandate_overlay([{"variable": "v", "rate": 1e-9}], [{"id": "R", "variable": "v", "current": 1, "limit": BIG}])[0]["line"])
show("P5 overlay, tiny rate", lambda: ss.mandate_overlay([{"variable": "v", "rate": 5e-324}], [{"id": "R", "variable": "v", "current": 1, "limit": 2}])[0]["line"])
show("P6 time_constant NaN", lambda: sm.time_constant(NAN, 5))
show("P7 quiet_sensor NaN", lambda: cc.quiet_sensor(NAN, 1, True))
show("P8 pf_interval -1", lambda: tr.pf_interval(10, -1))

print("-- NOTE-6, GPT: which load was observed")
show("L1 vehicle paint temperature", lambda: scan_one("vehicle paint temperature"))
show("L2 truck impact force", lambda: scan_one("truck impact force"))
show("L3 vehicle push", lambda: scan_one("vehicle push"))
show("L4 vehicle push, load named", lambda: scan_one("vehicle push", "livestock or vehicle push"))
show("L5 load named: none", lambda: scan_one("vehicle paint temperature", []))

print("-- NOTE-6, GPT: which capture came first")
jan = {"date": "2026-01-01", "parts": {"lost": {"lean_deg": 1, "embedding": [1, 0]}}}
feb = {"date": "2026-02-01", "parts": {}}
show("C1 jan then feb", lambda: vs.match_rates(jan, feb)[0]["note"])
show("C2 feb then jan", lambda: vs.match_rates(feb, jan)[0]["note"])
show("C3 same date", lambda: vs.match_rates(jan, {**feb, "date": "2026-01-01"})[0]["note"])
show("C4 no date key", lambda: vs.match_rates({"parts": jan["parts"]}, feb)[0]["note"])
show("C5 lean NaN", lambda: rate(NAN, [1, 0]))
show("C6 lean True", lambda: rate(True, [1, 0]))
show("C7 features NaN", lambda: rate(1, [NAN, 0]))
show("C8 features text", lambda: rate(1, ["a", 0]))

print("-- NOTE-6, GPT: words with two meanings")
STEEL = {"what": "beam", "physics": "steel yield"}
for i, claim in enumerate(("the law of gravity", "heat transfer process", "energy cost", "load sharing",
                           "the beam is responsible for carrying load", "it's against the law", "the approval process",
                           "who's responsible"), 1):
    show(f"W{i} {claim}"[:32], lambda: sense(claim))
show("W9 fracture risk + limit", lambda: sense("risk of steel fracture", STEEL))

print("-- WO-REVIEW-FR5, Vibe (fixed at 2a31d4bd already)")
show("F1 split_clusters none", lambda: cc.split_clusters([], False)["verdict"])
show("F2 encoder_loss none", lambda: cc.encoder_loss([], [])["verdict"])
show("F3 root_cause index -1", lambda: cc.root_cause([{"link": "x", "fix": None, "fix_level": None}], -1)["verdict"])
show("F4 rank_moves first small", lambda: sm.rank_moves([
    {"move": "numbers", "level": 12, "cost": "high"}, {"move": "layout", "level": 10, "cost": "low"},
    {"move": "information flow", "level": 6, "cost": "low"}])["small_structural_first"])
show("F5 promise_gap none", lambda: gap())
show("F6 two parts, one id", lambda: ss.validate_scene({"components": [{"id": "a", "purpose": "p"}, {"id": "a", "purpose": "p"}]}))
show("F7 part only in capture 1", lambda: vs.match_rates(jan, feb)[0]["rate_deg_per_year"])
```

End of the order. If you see this line, the document reached you whole.
