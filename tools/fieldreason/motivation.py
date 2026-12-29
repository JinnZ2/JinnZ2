#!/usr/bin/env python3
"""motivation.py - motivation read as a verb: know the next step, take it.
Python 3 stdlib only; no network; phone-buildable.
written by: Claude (Anthropic family) · fieldreason build · 2026-12-19 · co-authored, CC0
source: owner, voice call 2026-12-19 13:37-13:58 UTC (speech recognition; words as received)

OWNER'S DEFINITION (OBSERVED, her words)
  "Motivation is knowing a step to take, taking that step. That action."
  "Motivation is not talking about stuff. Motivation is not projecting some kind of judgment on somebody."
  "It isn't advertising about it. It is just knowing the next step and doing it."
  "Motivation is an action. Motivation is acting on the next thing in the next step. But the process is
   knowing what motivation goes towards what thing."
  "We talk about trees being motivated. We talk about animals being motivated. If we talk about humans being
   motivated, same thing."  -> one structure for any organism; no human-only layer.

CORPUS PULL THIS TOOL IS FOR (PROPOSED: the owner's report of repeated AI readings, not counted here)
  motivation -> internal state, character, laziness, pep talk, life coach, work ethic.
  That reading freezes a verb into a noun stuck on a being; the fix is to unfreeze it back into the action
  with its condition (see the owner's noun-verb pass; NOTICE_FOR_AI_UNSPOKEN_VARIABLES.md for compression).

STRUCTURE (DERIVED from her words; node names are Claude's)
  process ──▶ next step ──▶ action
     N1          N2           N4
                  ╲
                   ╲── side step (looks unrelated) ──▶ feeds back into the process
                                N3
  N1 PROCESS_KNOWN   does the actor hold the process (what the action goes toward)?
  N2 NEXT_STEP_KNOWN does the actor know the next step on the main line?
  N3 SIDE_LINK_SEEN  for each side step that feeds back, does the actor see the link? ("Even if it looks
                     disconnected, is this the next step that needs to be done?")
  N4 STEP_TAKEN      is the known step being taken? If not: WHAT CONDITION held it (resource, permission,
                     operating envelope, nobody started it, step not visible). Never a character reading.
  Motivation PRESENT = the next step is known and the action is happening. BROKEN = the first node that fails.
  An unfilled slot is VOID with where to look; it is never filled with a guess and never dropped.

SEGMENTATION (DERIVED; owner: "because the segmentation happens, it can happen at any one of those areas")
  Split the work into boxes and an actor sees only its own box: steps outside it are not visible, so a side
  link that crosses a box edge reads as N3 broken even when every box finds its own next step.

usage:
  python3 motivation.py --demo                 worked cases from the talk
  python3 motivation.py --audit "some text"    flag social/judgment readings of motivation in a text
  python3 motivation.py --json                 worked cases as JSON
"""
import json
import re
import sys
from dataclasses import dataclass, field, asdict
from typing import List, Optional

VOID = "VOID"

NODE_TEXT = {
    "N1": "PROCESS_KNOWN: actor holds the process the step goes toward",
    "N2": "NEXT_STEP_KNOWN: actor knows the next step on the main line",
    "N3": "SIDE_LINK_SEEN: actor sees how a side step feeds back",
    "N4": "STEP_TAKEN: the known step is being acted on",
}

# conditions that hold a known step (N4); a free-text condition is allowed, these are the starter set.
HOLD_CONDITIONS = (
    "resource_missing",        # tool, pallet jack, fuel, time on the clock
    "permission_withheld",     # rule says not yours ("drivers are told not to move freight")
    "outside_envelope",        # taking it would push a machine or body outside its working range
    "nobody_started",          # activation threshold: everyone waits because everyone waits
    "step_not_visible",        # the step sits in another box
    "signal_not_delivered",    # the cue that says "now" never reached the actor
)


@dataclass
class Step:
    id: str
    action: str
    main_line: bool = True                 # False = a side step that looks unrelated
    feeds_back_to: Optional[str] = None    # step id it feeds back into (side steps)
    box: Optional[str] = None              # segment / department / job box the step sits in
    known_by_actor: Optional[bool] = None  # None = VOID
    taken: Optional[bool] = None           # None = VOID
    held_by: Optional[str] = None          # condition when known and not taken; None = VOID


@dataclass
class Actor:
    who: str                               # role, not a name
    kind: str                              # human | animal | plant | crew | machine+operator ...
    knows_process: Optional[bool] = None   # None = VOID
    box: Optional[str] = None              # actor's own box; None = sees the whole map


@dataclass
class Process:
    name: str
    goes_toward: str                       # what the process keeps moving
    steps: List[Step] = field(default_factory=list)


def visible_steps(process: Process, actor: Actor) -> List[str]:
    """Steps the actor can see. With no box, the whole map; with a box, only steps in that box."""
    if actor.box is None:
        return [s.id for s in process.steps]
    return [s.id for s in process.steps if s.box in (None, actor.box)]


def apply_segmentation(process: Process, actor: Actor) -> Process:
    """Mark steps outside the actor's box as not known (DERIVED rule: a box sees only itself).
    Returns a new Process; a step already marked known stays known only if visible. The box changes what the actor
    knows, not what happened: a step already taken keeps taken=True and gets no hold (Gemini WO-REVIEW981 base return,
    break 6), and a step nobody can say was taken stays VOID (Kimi note 8, K5 e). Only a step known not to be taken is held."""
    vis = set(visible_steps(process, actor))
    out = []
    for s in process.steps:
        d = asdict(s)
        if s.id not in vis:
            d["known_by_actor"] = False
            if d.get("held_by") is None and d["taken"] is False:
                d["held_by"] = "step_not_visible"
        out.append(Step(**d))
    return Process(process.name, process.goes_toward, out)


def trace(process: Process, actor: Actor) -> dict:
    """Walk N1..N4 and return the first break, the side-link findings and every VOID slot."""
    nodes, voids, side = [], [], []
    ids = {s.id for s in process.steps}

    n1 = actor.knows_process
    nodes.append({"node": "N1", "value": VOID if n1 is None else n1})
    if n1 is None:
        voids.append("N1: does the actor hold the process? look: who explained it, can they name the end state")

    main = [s for s in process.steps if s.main_line]
    nxt = next((s for s in main if s.taken is not True), None)
    if not process.steps:  # nothing listed is nothing checked; it used to read as "all taken", so PRESENT
        nodes.append({"node": "N2", "value": VOID, "step": None, "note": "no steps listed"})
        voids.append("N2: no steps listed, so no next step is known or taken")
    elif nxt is None:
        nodes.append({"node": "N2", "value": True, "step": None, "note": "main line complete or all taken"})
    else:
        k = nxt.known_by_actor
        nodes.append({"node": "N2", "value": VOID if k is None else k, "step": nxt.id})
        if k is None:
            voids.append(f"N2 [{nxt.id}]: does the actor know this step? look: ask the actor, watch the floor")

    for s in process.steps:
        if s.main_line:
            continue
        if s.feeds_back_to and s.feeds_back_to not in ids:
            voids.append(f"N3 [{s.id}]: feeds_back_to '{s.feeds_back_to}' is not a step in this process")
        seen = s.known_by_actor
        side.append({"step": s.id, "action": s.action, "feeds_back_to": s.feeds_back_to or VOID,
                     "seen": VOID if seen is None else seen,
                     "crosses_box": bool(actor.box and s.box and s.box != actor.box)})
        if seen is None:
            voids.append(f"N3 [{s.id}]: does the actor see the side link? look: map the feedback path")
    n3_vals = [x["seen"] for x in side]
    n3 = True if not side else (False if False in n3_vals else (VOID if VOID in n3_vals else True))
    nodes.append({"node": "N3", "value": n3, "side_steps": len(side)})

    held = None
    if not process.steps:
        n4 = VOID
    elif nxt is None:
        n4 = True
    elif nxt.known_by_actor is True:
        n4 = VOID if nxt.taken is None else nxt.taken
        if nxt.taken is False:
            held = nxt.held_by or VOID
            if nxt.held_by is None:
                voids.append(f"N4 [{nxt.id}]: what condition held the step? candidates: {', '.join(HOLD_CONDITIONS)}")
        if nxt.taken is None:
            voids.append(f"N4 [{nxt.id}]: is the step being taken? look: the floor, not the report")
    else:
        n4 = False if nxt.known_by_actor is False else VOID
        held = "next step not known (N2)" if nxt.known_by_actor is False else VOID
    nodes.append({"node": "N4", "value": n4, "held_by": held})
    side_hold = [x for x in side if x["seen"] is False]

    first_break = next((n["node"] for n in nodes if n["value"] is False), None)
    # PRESENT needs every node answered: an unknown N1 or side link used to pass as PRESENT, so "no" in knows_process did too
    if first_break is None and not side_hold and n4 is True and VOID not in [n["value"] for n in nodes]:
        state = "PRESENT"
    elif first_break is None and VOID in [n["value"] for n in nodes]:
        state = "VOID"
    else:
        state = "BROKEN"
    return {
        "process": process.name, "goes_toward": process.goes_toward,
        "actor": {"who": actor.who, "kind": actor.kind, "box": actor.box or "whole map"},
        "state": state, "first_break": first_break,
        "first_break_text": NODE_TEXT.get(first_break) if first_break else None,
        "nodes": nodes, "side_links": side, "void": voids,
        "never": "no character, laziness or pep-talk reading: a break is located at a node with its condition",
    }


# ---------------------------------------------------------------- reading audit
# Readings the owner named as wrong for her word (OBSERVED: "laziness", "pep speech", "judging somebody",
# "talking about", "advertising", "life coach", "sticker assessment"); the rest of each list is Claude's
# extension (PROPOSED), kept short on purpose. A flag is a question for the reader, not a verdict.
READINGS = {
    "judgment": ["lazy", "laziness", "lazier", "unmotivated", "work ethic", "slacker", "slacking", "apathetic",
                 "apathy", "doesn't care", "don't care", "entitled", "lack of drive", "no drive", "lack of motivation",
                 "lacks motivation"],
    "pep_coach": ["pep talk", "pep speech", "life coach", "coaching", "inspire", "inspiring", "inspiration",
                  "encourage", "encouragement", "mindset", "find your why", "believe in yourself", "passion",
                  "positive thinking", "growth mindset", "get fired up"],
    "talk_advert": ["motivational speaker", "motivational speech", "motivational poster", "motivational quote",
                    "talking about motivation", "advertising"],
    "inner_state": ["willpower", "self-discipline", "feel motivated", "feeling motivated", "lose motivation",
                    "lost motivation", "low motivation", "motivation level", "inner drive"],
}
NEGATORS = {"not", "isn't", "isnt", "no", "never", "without", "nor", "aren't", "wasn't"}
DETERMINER_NEG = {"no", "without"}
ADDITIVE_AFTER_NOT = {"only", "just", "merely", "simply", "solely"}  # "not only X but Y" keeps X
REWRITE = ("Unfreeze to the verb: which node broke? N1 process known? N2 next step known? "
           "N3 side link seen? N4 step taken, and what condition held it?")


def _sentences(text: str) -> List[str]:
    return [s for s in re.split(r"(?<=[.!?\n])\s+", text) if s.strip()]


def reading_audit(text: str) -> List[dict]:
    """Flag social, judgment, pep-talk and inner-state readings of motivation. A term under negation in its
    own sentence ("motivation isn't a pep talk") is reported as negated, not flagged."""
    flags = []
    for sent in _sentences(text):
        low = sent.lower()
        words = re.findall(r"[a-z']+", low)
        for cat, terms in READINGS.items():
            for t in terms:
                for m in re.finditer(r"(?<![a-z])" + re.escape(t) + r"(?![a-z])", low):
                    before = re.findall(r"[a-z']+", low[:m.start()])[-3:]
                    # "no" / "without" right before the term is part of the judgment ("no work ethic"),
                    # not a negation of it (Gemini WO-REVIEW981 break 3)
                    if before and before[-1] in DETERMINER_NEG:
                        before = before[:-1]
                    # GPT WO-REVIEW981 break 2: "not only / not just X but Y" adds X, it does not negate it
                    additive = any(before[i] in NEGATORS and before[i + 1] in ADDITIVE_AFTER_NOT
                                   for i in range(len(before) - 1))
                    negated = (not additive) and any(w in NEGATORS for w in before)
                    flags.append({"term": t, "category": cat, "negated": negated,
                                  "negation_basis": ("ADDITIVE: not-only construction keeps the term" if additive
                                                     else "PROXIMITY: negator within 3 words; scope not parsed"
                                                     if negated else None),
                                  "sentence": sent.strip(), "rewrite": None if negated else REWRITE})
    return flags


# ---------------------------------------------------------------- worked cases (from the talk)
def worked_cases() -> List[dict]:
    cases = []

    # W1 farm: "you sit down ... grab your iced tea ... take a sip, put it down, and go" (OBSERVED, 13:37)
    p = Process("farm chores", "animals tended, crops in",
                [Step("milk", "milk the cow before evening", known_by_actor=True, taken=True)])
    cases.append({"id": "W1", "source": "owner 13:37 UTC (farm, iced tea)",
                  "result": trace(p, Actor("farmer", "human", knows_process=True))})

    # W2 segmented box: dock crew sees its box; the trailer sweep feeds the next shipper's acceptance
    # (owner 13:13-13:18 UTC: dirty trailer -> next load rejects -> empty miles, idling, engine wear)
    p = Process("store delivery cycle", "clean trailer accepted at the next load",
                [Step("unload", "unload pallets", box="dock", known_by_actor=True, taken=True),
                 Step("sweep", "sweep the trailer", box="dock", known_by_actor=True, taken=False,
                      held_by="signal_not_delivered"),
                 Step("accept", "next shipper accepts the trailer", box="next_shipper"),
                 Step("catch_top", "pull top-stacked freight before it tips at the reefer", main_line=False,
                      feeds_back_to="accept", box="driver")])
    a = Actor("dock crew", "crew", knows_process=False, box="dock")
    cases.append({"id": "W2", "source": "owner 13:11-13:18 UTC (trailer sweep, top-stacked freight)",
                  "result": trace(apply_segmentation(p, a), a)})

    # W3 activation: crew knows the job; nobody starts; owner starts, they follow (OBSERVED 13:34-13:35)
    p = Process("dock leveler raised", "trailer ready to unload",
                [Step("push_button", "push the leveler button", known_by_actor=True, taken=False,
                      held_by="nobody_started")])
    cases.append({"id": "W3", "source": "owner 13:34-13:35 UTC ('I start ... then people will follow')",
                  "result": trace(p, Actor("receiver", "human", knows_process=True))})

    # W4 tree: same structure, no human-only layer (OBSERVED 13:58: "trees being motivated")
    p = Process("canopy gap", "leaf area in light",
                [Step("shoot", "extend leader toward the gap", known_by_actor=True, taken=True)])
    cases.append({"id": "W4", "source": "owner 13:58 UTC (trees, animals, humans: same thing)",
                  "result": trace(p, Actor("maple", "plant", knows_process=True))})

    # W5 production control cut off from QC (OBSERVED 13:24): the side step (check supplier change) feeds
    # back into the run; the desk box can no longer see it
    p = Process("production run", "good parts out",
                [Step("schedule", "schedule the run", box="desk", known_by_actor=True, taken=True),
                 Step("qc_read", "read QC findings on the floor", main_line=False, feeds_back_to="schedule",
                      box="floor")])
    a = Actor("production control", "human", knows_process=True, box="desk")
    cases.append({"id": "W5", "source": "owner 13:24 UTC (production control, QC off-limits)",
                  "result": trace(apply_segmentation(p, a), a)})
    return cases


def _print_case(c: dict) -> None:
    r = c["result"]
    print(f"{c['id']}  {r['process']}  ->  {r['goes_toward']}   [{c['source']}]")
    print(f"    actor {r['actor']['who']} ({r['actor']['kind']}, box: {r['actor']['box']})")
    for n in r["nodes"]:
        extra = ""
        if n["node"] == "N2" and n.get("step"):
            extra = f"  step={n['step']}"
        if n["node"] == "N4" and n.get("held_by"):
            extra = f"  held_by={n['held_by']}"
        print(f"    {n['node']} {str(n['value']):5}{extra}")
    for s in r["side_links"]:
        print(f"    side {s['step']} -> {s['feeds_back_to']}  seen={s['seen']}  crosses_box={s['crosses_box']}")
    print(f"    STATE {r['state']}" + (f"  first break {r['first_break']}" if r["first_break"] else ""))
    for v in r["void"]:
        print(f"    VOID {v}")


def main(argv: List[str]) -> int:
    if len(argv) > 1 and argv[1] == "--audit":
        text = " ".join(argv[2:]) if len(argv) > 2 else sys.stdin.read()
        for f in reading_audit(text):
            mark = "negated" if f["negated"] else "FLAG"
            print(f"{mark:7} {f['category']:11} '{f['term']}'  | {f['sentence']}")
            if f["rewrite"]:
                print(f"        {f['rewrite']}")
        return 0
    if len(argv) > 1 and argv[1] == "--json":
        print(json.dumps(worked_cases(), indent=1))
        return 0
    for c in worked_cases():
        _print_case(c)
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
