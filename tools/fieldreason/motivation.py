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
from dataclasses import dataclass, field, replace
from typing import List, Optional

import shapes as sh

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
    main_line: Optional[bool] = True       # False = a side step that looks unrelated; None = VOID; left out = main line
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
    unread: List[str] = field(default_factory=list)  # what apply_segmentation could not read; trace reports it


UNREADABLE = "(box not readable)"


def _read(process: Process, actor: Actor) -> tuple:
    """(process, actor, problems) with every slot either usable or unknown. Read here, where the answer is made, and not
    only in combine: a direct call with knows_process="no" printed PRESENT (Grok WO-REVIEW981 note 9). The input is not
    changed. A box that can't be read is not the same as no box, so it keeps a mark."""
    problems = list(process.unread)

    def clean(rec, name, flags, words):
        slots = {k: sh.yes_no(getattr(rec, k), f"{name}: {k}", problems) for k in flags}
        for k in words:
            v = getattr(rec, k)
            if v is not None and not isinstance(v, str):
                problems.append(f"{name}: {k} is not text: {sh.nu.show(v)}")
                v = UNREADABLE if k == "box" else None
            slots[k] = v
        return replace(rec, **slots)

    a = clean(actor, "actor", ("knows_process",), ("box",))
    steps = [clean(s, f"step '{s.id}'", ("main_line", "known_by_actor", "taken"), ("feeds_back_to", "box", "held_by"))
             for s in process.steps]
    return Process(process.name, process.goes_toward, steps), a, problems


def _sees(step_box, actor_box) -> Optional[bool]:
    """Does an actor in actor_box see a step in step_box? None when a box can't be read: it may be any box."""
    if step_box is None or actor_box is None:
        return True
    if UNREADABLE in (step_box, actor_box) or not (isinstance(step_box, str) and isinstance(actor_box, str)):
        return None
    return step_box == actor_box


def visible_steps(process: Process, actor: Actor) -> List[str]:
    """Steps the actor is known to see. With no box, the whole map; with a box, only steps in that box."""
    return [s.id for s in process.steps if _sees(s.box, actor.box)]


def apply_segmentation(process: Process, actor: Actor) -> Process:
    """Mark steps outside the actor's box as not known (DERIVED rule: a box sees only itself).
    Returns a new Process; a step already marked known stays known only if visible. The box changes what the actor
    knows, not what happened: a step already taken keeps taken=True and gets no hold (Gemini WO-REVIEW981 base return,
    break 6), and a step nobody can say was taken stays VOID (Kimi note 8, K5 e). Only a step known not to be taken is held.
    A box that can't be read may hide the step or not, so a yes becomes unknown there and a no stays a no."""
    process, actor, problems = _read(process, actor)
    out = []
    for s in process.steps:
        sees = _sees(s.box, actor.box)
        if sees is None and s.known_by_actor:
            s = replace(s, known_by_actor=None)
        elif sees is False:
            s = replace(s, known_by_actor=False,
                        held_by="step_not_visible" if s.held_by is None and s.taken is False else s.held_by)
        out.append(s)
    return Process(process.name, process.goes_toward, out, problems)


def _all(vals) -> Optional[bool]:
    """True when every one is True, False when any is False, None (unknown) otherwise."""
    vals = list(vals)
    return False if False in vals else (None if None in vals else True)


def _show(v):
    return VOID if v is None else v


def trace(process: Process, actor: Actor) -> dict:
    """Walk N1..N4 and return the first break, the side-link findings and every VOID slot.
    RULE (GPT WO-REVIEW981 note 9): an unknown slot is never read as the side that suits an answer. PRESENT and BROKEN
    stand only when every way of filling the unknown slots gives that same answer; when they disagree the state is VOID.
    Not known to be taken is not the same as not taken, and a side link counts only when its target is a step here.
    ANCHOR POINT (Claude's choice, not settled by evidence; circle back): N2 asks about the NEXT step, so a main-line step
    already taken does not ask whether the actor knew it, and PRESENT stands with that yes, no or unknown. The unknown is
    said in void. The other choice: a step taken without knowing it is not motivation, by the owner's "knowing ... doing"."""
    process, actor, problems = _read(process, actor)
    voids, side = [], []
    steps, ids = process.steps, [s.id for s in process.steps]

    n1 = actor.knows_process
    if n1 is None:
        voids.append("N1: does the actor hold the process? look: who explained it, can they name the end state")
    if not steps:
        voids.append("N2: no steps listed, so no next step is known or taken")
    elif not any(s.main_line for s in steps):
        voids.append("N2: no step is known to be on the main line, so there is no next step to know or take")
    has_main = any(s.main_line is True for s in steps)

    # seen: does the actor see how a side step feeds back? Unknown at best when the link names no other step here.
    seen = {}
    for n, s in enumerate(steps):
        linked = s.feeds_back_to in ids and s.feeds_back_to != s.id
        seen[n] = s.known_by_actor if linked or s.known_by_actor is False else None
        if s.main_line is None:
            voids.append(f"[{s.id}]: is it on the main line, or a side step?")
        if s.main_line is True:
            continue
        if not linked:
            voids.append(f"N3 [{s.id}]: feeds_back_to '{s.feeds_back_to}' is not a step in this process" if s.feeds_back_to and s.feeds_back_to != s.id
                         else f"N3 [{s.id}]: which other step does it feed back into?")
        if s.known_by_actor is None:
            voids.append(f"N3 [{s.id}]: does the actor see the side link? look: map the feedback path")
        side.append({"step": s.id, "action": s.action, "feeds_back_to": s.feeds_back_to or VOID, "seen": _show(seen[n]),
                     "crosses_box": VOID if UNREADABLE in (actor.box, s.box) else bool(actor.box and s.box and s.box != actor.box)})

    def on(main, v):  # the step holds this node back only if it is on this line
        return v if main is True else True if main is False or v is True else None

    n4 = _all(on(s.main_line, s.taken) for s in steps) if has_main else None
    n3 = _all(on(None if s.main_line is None else not s.main_line, seen[n]) for n, s in enumerate(steps))
    # the next step is the first main-line step not taken; an unknown slot ahead of it leaves more than one candidate
    nxt = []
    for s in steps:
        if s.main_line is not False and s.taken is not True:
            nxt.append(s)
            if s.main_line and s.taken is False:
                break
    if any(s.main_line and s.taken is False for s in steps):
        n4 = False
    known = {s.known_by_actor for s in nxt}
    n2 = (None if not has_main else True if known <= {True} else False if known == {False} and n4 is False else None)
    if known == {None} or (None in known and n2 is None):
        voids += [f"N2 [{s.id}]: does the actor know this step? look: ask the actor, watch the floor"
                  for s in nxt if s.known_by_actor is None]
    voids += [f"N4 [{s.id}]: is the step being taken? look: the floor, not the report" for s in nxt if s.taken is None]
    voids += [f"[{s.id}]: taken, but did the actor know it as a step? The state does not rest on it"
              for s in steps if s.main_line and s.taken and s.known_by_actor is None]

    held = None
    if n4 is False:
        stop = nxt[-1]  # known not to be taken
        held = "next step not known (N2)" if stop.known_by_actor is False else stop.held_by or VOID
        if stop.known_by_actor is not False and stop.held_by is None:
            voids.append(f"N4 [{stop.id}]: what condition held the step? candidates: {', '.join(HOLD_CONDITIONS)}")
    elif n4 is None:
        held = VOID

    nodes = [{"node": "N1", "value": _show(n1)},
             {"node": "N2", "value": _show(n2), "step": nxt[0].id if nxt else None},
             {"node": "N3", "value": _show(n3), "side_steps": len(side)},
             {"node": "N4", "value": _show(n4), "held_by": held}]
    if not steps:
        nodes[1]["note"] = "no steps listed"
    elif not has_main:
        nodes[1]["note"] = "no step known to be on the main line"
    elif not nxt:
        nodes[1]["note"] = "main line complete or all taken"

    first_break = next((n["node"] for n in nodes if n["value"] is False), None)
    # a step that is neither taken nor seen breaks the chain on whichever line it sits
    either = [s.id for n, s in enumerate(steps) if s.main_line is None and s.taken is False and seen[n] is False]
    if first_break is not None or either:
        state = "BROKEN"
    else:
        state = "PRESENT" if _all((n1, n2, n3, n4)) else VOID
    text = NODE_TEXT.get(first_break) if first_break else None
    if either and not first_break:
        text = f"N3 or N4 at {', '.join(either)}: neither taken nor seen, so it breaks on either line"
    return sh.noted({
        "process": process.name, "goes_toward": process.goes_toward,
        "actor": {"who": actor.who, "kind": actor.kind, "box": actor.box or "whole map"},
        "state": state, "first_break": first_break,
        "first_break_text": text,
        "nodes": nodes, "side_links": side, "void": voids,
        "never": "no character, laziness or pep-talk reading: a break is located at a node with its condition",
    }, list(dict.fromkeys(problems)))


def trace_segmented(process: Process, actor: Actor, segmented: Optional[bool]) -> dict:
    """trace, with the work split into boxes (True), not split (False), or unknown (None). Unknown: both are traced, and
    what they don't agree on is VOID (GPT WO-REVIEW981 note 9: unknown used to be read as not split)."""
    problems = []
    segmented = sh.yes_no(segmented, "segmented", problems)
    process = replace(process, unread=process.unread + problems)
    if segmented is not None:
        return trace(apply_segmentation(process, actor) if segmented else process, actor)
    r, cut = trace(process, actor), trace(apply_segmentation(process, actor), actor)
    if r == cut:
        return r
    for a, b in zip(r["nodes"], cut["nodes"]):
        a.update({k: a[k] if a[k] == b.get(k) else VOID for k in a if k != "node"})
    for a, b in zip(r["side_links"], cut["side_links"]):
        a["seen"] = a["seen"] if a["seen"] == b["seen"] else VOID
    r["void"] = ["is the work split into boxes here? The answer changes with it"] + r["void"] + [v for v in cut["void"] if v not in r["void"]]
    if r["state"] != cut["state"]:
        r["state"] = VOID
    if r["state"] == VOID or r["first_break"] != cut["first_break"]:
        r["first_break"] = r["first_break_text"] = None
    return r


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
