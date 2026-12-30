#!/usr/bin/env python3
"""coupling_checks.py - one shared record, one small check per item AIs tend to miss, from the 2026-12-19 talk.
Python 3 stdlib only; no network; phone-buildable.
written by: Claude (Anthropic family) · fieldreason build · 2026-12-19 · co-authored, CC0
source: owner, voice call 2026-12-19 13:00-13:58 UTC (speech recognition; words as received); idling and
        DPF/DEF claims are audited separately in tools/fixclaim/ (draft PR 979).

Item 1 (motivation as a verb) lives in motivation.py. Items 2-12 are here.
Every item carries: the owner's words (OBSERVED), the corpus pull it guards against (PROPOSED: not measured),
the rule (DERIVED), a check function, a worked case from the talk, what already covers it in JinnZ2, and
outside facts cited in the talk with their check status. Unfilled inputs return VOID; nothing is guessed.
Thresholds marked PROPOSED are starting values for a reviewer to move, not findings.

usage:
  python3 coupling_checks.py            item map + worked case per item
  python3 coupling_checks.py --json     shared record as JSON (cases/items_2026-12-19.json)
"""
import json
import sys
from datetime import date, datetime
from typing import List, Optional

import numeric as nu
import shapes as sh

VOID = "VOID"

# ---------------------------------------------------------------- checks

CONTROL_ORDER = ["elimination", "substitution", "engineering", "administrative", "ppe", "blame"]


def goal_envelope(goal: str, couplings: List[dict]) -> dict:
    """Item 2. A goal holds only while every coupled entity stays inside its operating envelope.
    couplings: [{entity, variable, inside: True|False|None}]"""
    couplings, problems = sh.records(couplings, "couplings", "entity")
    for c in couplings:  # "no" used to pass as neither inside nor outside, and the goal held
        c["inside"] = sh.yes_no(c.get("inside"), f"'{c['entity']}': inside", problems)
    out = [c for c in couplings if c.get("inside") is False]
    void = [c for c in couplings if c.get("inside") is None]
    if out:
        verdict = "GOAL_BREAKS_COUPLED_ENTITY"
        restated = (f"keep {', '.join(sorted({c['entity'] for c in couplings}))} inside their working range; "
                    f"pursue '{goal}' as far as that allows")
    elif void:
        verdict, restated = VOID, None
    elif not couplings:
        verdict, restated = VOID, None
    else:
        verdict, restated = "GOAL_HOLDS", goal
    return sh.noted({"goal": goal, "verdict": verdict, "outside": out, "void": void, "restated_goal": restated,
                     "note": "no couplings listed = VOID: a goal with no coupling map is unchecked, not safe"}, problems)


def root_cause(chain: List[dict], correction_at: int) -> dict:
    """Item 3. chain[0] is the symptom (last link); higher index = further upstream.
    each link: {link, fix: str|None, fix_level: one of CONTROL_ORDER|None}
    correction_at: index of the link the applied correction targets.
    An empty chain, or an index that names no link in it, is VOID with its reason (Vibe WO-REVIEW-FR5, PR 981):
    a negative index used to count from the far end and answer for the wrong link."""
    chain, problems = sh.records(chain, "chain", "link")
    bad = None
    if not chain:
        bad = "no chain listed"
    elif isinstance(correction_at, bool) or not isinstance(correction_at, int) or not 0 <= correction_at < len(chain):
        bad = f"correction_at names no link: {nu.show(correction_at)} (chain has links 0..{len(chain) - 1})"
    if bad:
        return sh.noted({"applied_to": VOID, "applied_level": VOID, "upstream_fix": VOID, "upstream_fix_level": VOID,
                         "verdict": VOID, "why": bad, "chain_backward": [l["link"] for l in chain]}, problems)
    for l in chain:
        l["fix_level"] = sh.one_of(l.get("fix_level"), CONTROL_ORDER, f"'{l['link']}': fix_level", problems)
    applied = chain[correction_at]
    open_links = [l["link"] for l in chain if l["fix_level"] is None]
    best = None
    for i, l in enumerate(chain):
        lvl = l.get("fix_level")
        if lvl in CONTROL_ORDER and (best is None or CONTROL_ORDER.index(lvl) < CONTROL_ORDER.index(best[1])):
            best = (i, lvl)
    app_lvl = applied.get("fix_level")
    inverted = (best is not None and app_lvl in CONTROL_ORDER
                and CONTROL_ORDER.index(app_lvl) > CONTROL_ORDER.index(best[1]))
    # A link whose fix level is unknown may hold a better fix, so OK stands only when none could: every level is known,
    # or the correction is already an elimination (the rule of GPT WO-REVIEW981 note 9; null used to pass as OK)
    ok = app_lvl in CONTROL_ORDER and not inverted and (not open_links or app_lvl == CONTROL_ORDER[0])
    if not ok and not inverted:
        problems = problems + [f"'{l}': fix level unknown, so a better fix may sit there" for l in open_links]
    return sh.noted({"applied_to": applied["link"], "applied_level": app_lvl or VOID,
                     "upstream_fix": chain[best[0]]["link"] if best else VOID,
                     "upstream_fix_level": best[1] if best else VOID,
                     "verdict": "HIERARCHY_INVERTED: correction aimed at the last link" if inverted else "OK" if ok else VOID,
                     "chain_backward": [l["link"] for l in chain]}, problems)


def prevention_ledger(work: List[dict]) -> dict:
    """Item 4a. work: [{action, prevents, cost_if_missed: str|None, counted_in_record: bool|None}]"""
    work, problems = sh.records(work, "work", "action", "prevents")
    for w in work:
        w["counted_in_record"] = sh.yes_no(w.get("counted_in_record"), f"'{w['action']}': counted_in_record", problems)
    uncounted = [w for w in work if w.get("counted_in_record") is False]
    void = [w["action"] for w in work if w.get("counted_in_record") is None]
    return sh.noted({"prevention_actions": len(work), "uncounted": [w["action"] for w in uncounted],
                     "failures_prevented_uncounted": [w["prevents"] for w in uncounted], "void": void,
                     "note": "a prevented failure leaves no record; a clean record cannot show who prevented it"}, problems)


def quiet_sensor(reports_before: Optional[float], reports_now: Optional[float],
                 sensor_still_reporting: Optional[bool]) -> dict:
    """Item 4b. Fewer reports is read as 'all fine' only if the sensor is known to be on."""
    problems = []  # read first, so that a value that can't be read is named whatever else is missing (GPT note 9)
    sensor_still_reporting = sh.yes_no(sensor_still_reporting, "sensor_still_reporting", problems)
    if reports_before is None or reports_now is None:
        return sh.noted({"verdict": VOID, "why": "report counts missing"}, problems)
    bad = nu.problems(("reports_before", reports_before, 0), ("reports_now", reports_now, 0))
    if bad:
        return sh.noted({"verdict": VOID, "invalid": bad}, problems)
    if problems:  # "no" used to read as a sensor that is on or was not asked about
        return {"verdict": VOID, "problems": problems}
    # The sensor is asked about before the counts are compared: 0 then 0 from a dead sensor was NO_DROP
    # (Gemini WO-REVIEW981 base return, break 3)
    if sensor_still_reporting is False:
        if reports_now == 0:
            return {"verdict": "SENSOR_OFFLINE: silence carries no information about conditions"}
        return {"verdict": "SENSOR_OFFLINE: the reports counted came in before it stopped; nothing is known since"}
    if sensor_still_reporting is None and reports_now == 0:
        return {"verdict": "AMBIGUOUS_SILENCE: sensor state VOID; do not read as 'all fine'"}
    if reports_now >= reports_before:  # about the counts only, so it stands with the sensor unknown, and that is said
        return {"verdict": "NO_DROP"} if sensor_still_reporting else {
            "verdict": "NO_DROP", "why": "from the counts alone; whether the sensor is still on is VOID"}
    if sensor_still_reporting is True:
        return {"verdict": "DROP_WITH_SENSOR_ON: may be real improvement; check at the floor"}
    return {"verdict": "AMBIGUOUS_SILENCE: sensor state VOID; do not read as 'all fine'"}


def decision_channel(inputs: List[dict], floor_check_after: Optional[bool]) -> dict:
    """Item 5. inputs: [{source, layer: 'raw'|'filtered'|None}]. The loop is raw -> desk -> back to floor."""
    inputs, problems = sh.records(inputs, "inputs")
    layers = [sh.one_of(i.get("layer"), ("raw", "filtered"), f"inputs[{n}]: layer", problems) for n, i in enumerate(inputs)]
    floor_check_after = sh.yes_no(floor_check_after, "floor_check_after", problems)
    if not inputs or None in layers:
        v = VOID
    elif "raw" not in layers:
        v = "FILTERED_ONLY: the desk sees only what got counted"
    elif floor_check_after is False:
        v = "OPEN_LOOP: raw in, no return to the floor to check the decision"
    elif floor_check_after is None:
        v = "VOID: return-to-floor check unknown"
    else:
        v = "CLOSED_LOOP"
    return sh.noted({"verdict": v, "inputs": inputs}, problems)


def redundancy_layer(layers: List[dict]) -> dict:
    """Item 6. layers: [{name, units: int}] in signal order (senders ... receivers).
    The layer with the fewest units sets throughput; redundancy added elsewhere does not move it."""
    layers, problems = sh.records(layers, "layers", "name")
    if not layers or any(l.get("units") is None for l in layers):
        return sh.noted({"verdict": VOID}, problems)
    bad = nu.problems(*((f"units of '{l.get('name')}'", l["units"], 0) for l in layers))
    if bad:
        return sh.noted({"verdict": VOID, "invalid": bad}, problems)
    neck = min(layers, key=lambda l: l["units"])
    most = max(layers, key=lambda l: l["units"])
    wrong = most["units"] > neck["units"]
    return sh.noted({"bottleneck_layer": neck["name"], "bottleneck_units": neck["units"],
                     "redundant_layer": most["name"], "redundant_units": most["units"],
                     "verdict": "REDUNDANCY_AT_WRONG_LAYER" if wrong else "BALANCED"}, problems)


def activation(knowers: Optional[int], acting_before: Optional[int], acting_after_start: Optional[int],
               start_counted: Optional[bool]) -> dict:
    """Item 7. Everyone knows the job; nobody moves until one starts; then they follow."""
    problems = []
    start_counted = sh.yes_no(start_counted, "start_counted", problems)
    if None in (knowers, acting_before, acting_after_start):
        return sh.noted({"verdict": VOID}, problems)
    bad = nu.problems(("knowers", knowers, 0), ("acting_before", acting_before, 0),
                      ("acting_after_start", acting_after_start, 0))
    if bad:
        return sh.noted({"verdict": VOID, "invalid": bad}, problems)
    stalled = knowers > 0 and acting_before == 0
    followed = acting_after_start > acting_before
    v = ("ACTIVATION_THRESHOLD: knowledge present, action held until a start"
         if stalled and followed else "NO_THRESHOLD_SIGNATURE")
    return sh.noted({"verdict": v, "start_step_counted": VOID if start_counted is None else start_counted,
                     "note": "the start is the leverage step; if it is not counted it is not paid and not planned for"}, problems)


UNDERLOAD_FRACTION = 0.40  # PROPOSED: diesel light-load guidance commonly sits near 30-40% of rated; not checked


def capacity(rated: Optional[float], used: Optional[float], baseline_measured_on_underloaded: Optional[bool]) -> dict:
    """Item 8. Rated vs used. Underload is waste, and in engines it degrades the unit (wet-stacking); a baseline
    measured on the degraded unit locks the low load in."""
    flags, problems = [], []
    baseline_measured_on_underloaded = sh.yes_no(baseline_measured_on_underloaded, "baseline_measured_on_underloaded", problems)
    if rated is None or used is None:
        return sh.noted({"verdict": VOID}, problems)
    # GPT WO-REVIEW981 break 1: a physical denominator must be a finite positive number and usage finite, >= 0
    bad = nu.problems(("rated", rated, 0), ("used", used, 0))
    if not bad and (rated == 0 or nu.problem(used / rated)):
        bad.append(f"rated capacity must be > 0 and used / rated a usable number, got {nu.show(used)} / {nu.show(rated)}")
    if bad:
        return sh.noted({"verdict": VOID, "invalid": bad}, problems)
    frac = used / rated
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
    return sh.noted({"rated": rated, "used": used, "fraction": nu.shown(frac),
                     "threshold": UNDERLOAD_FRACTION, "flags": flags or ["IN_RANGE"]}, problems)


def _day(v, name: str, problems: list) -> Optional[date]:
    """A date, or ISO text of one ("2026-12-29"). Anything else is None, and is said in problems."""
    if v is None:
        return None
    if isinstance(v, date):
        return v.date() if isinstance(v, datetime) else v
    try:
        return date.fromisoformat(v)
    except (TypeError, ValueError):
        problems.append(f"{name} is not a date: {nu.show(v)}")
        return None


def label_revision(label: str, label_revised: Optional[date], contents_changed: Optional[date],
                   interval_days: Optional[int], today: date) -> dict:
    """Item 9. A label speaks for its contents only from its revision date until the contents change or its
    interval runs out. No revision date = it says nothing about today.
    A date after today has not happened: a label revised in 2030 used to read CURRENT (Gemini
    WO-REVIEW981 base return, note 7; Kimi note 8, K5 c, without having seen it)."""
    bad = []
    label_revised = _day(label_revised, "label_revised", bad)
    contents_changed = _day(contents_changed, "contents_changed", bad)
    today = _day(today, "today", bad)
    if today is None and not any(b.startswith("today") for b in bad):
        bad.append("today: not given")
    for name, d in (("label_revised", label_revised), ("contents_changed", contents_changed)):
        if d and today and d > today:
            bad.append(f"{name} is after today ({d} > {today})")
    flags = [f"VOID: {b}" for b in bad]
    if bad:  # one date that can't be used leaves nothing to compare
        return {"label": label, "flags": flags}
    if label_revised is None:
        flags.append("NO_REVISION_DATE: the label cannot be matched to the contents")
    else:
        if contents_changed is not None and contents_changed > label_revised:
            flags.append("STALE: contents changed after the label was revised (same name, new process)")
        elif contents_changed is None:
            flags.append("VOID: date of the last process or curriculum change")
        bad = [] if interval_days is None else nu.problems(("interval_days", interval_days, 0))
        if interval_days is None:
            flags.append("NO_INTERVAL: nothing triggers a recheck")
        elif bad:  # NaN and 10**400 used to read as CURRENT, true as one day (Vibe WO-REVIEW981 note 7)
            flags.append(f"VOID: {bad[0]}")
        elif (today - label_revised).days > interval_days:
            flags.append("OUT_OF_INTERVAL: past its recheck interval")
    return {"label": label, "flags": flags or ["CURRENT"]}


def selection_basis(criteria: List[dict]) -> dict:
    """Item 10. criteria: [{name, kind: 'measured_capability'|'proxy_label'|'fit'|None}].
    Interchangeable-parts procurement pointed at people selects on proxy and fit."""
    criteria, problems = sh.records(criteria, "criteria")
    kinds = [sh.one_of(c.get("kind"), ("measured_capability", "proxy_label", "fit"), f"criteria[{n}]: kind", problems)
             for n, c in enumerate(criteria)]
    if not criteria or None in kinds:
        return sh.noted({"verdict": VOID, "criteria": criteria}, problems)
    proxy = sum(1 for k in kinds if k in ("proxy_label", "fit"))
    frac = proxy / len(kinds)
    return {"proxy_fraction": round(frac, 3),
            "verdict": "PROCUREMENT_LOGIC: selects the box a person fits, not what they can do"
                       if frac > 0.5 else "CAPABILITY_LED",
            "criteria": criteria}


def encoder_loss(signal_channels: List[str], format_channels: List[str]) -> dict:
    """Item 11. Tacit knowledge: what the body holds minus what the format can carry stays in the body.
    No signal channels listed = VOID, not lossless (Vibe WO-REVIEW-FR5, PR 981). An empty format list is an answer
    (this format carries none of them); None is unfilled."""
    problems = [f"{n} takes text or a list of texts, got {nu.show(x)}"
                for n, v in (("signal_channels", signal_channels), ("format_channels", format_channels)) for x in sh.texts(v)[1]]
    if problems:  # an entry that can't be read may be a channel on either side
        return {"carried": [], "dropped": [], "verdict": VOID, "problems": problems}
    signal_channels = sh.texts(signal_channels)[0]
    format_channels = None if format_channels is None else sh.texts(format_channels)[0]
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
    facts, problems = sh.records(facts, "facts")
    link_written = sh.yes_no(link_written, "link_written", problems)
    clusters = {f["cluster"] for f in facts if sh.is_text(f.get("cluster"))}
    if len(facts) < 2:
        return sh.noted({"clusters": sorted(clusters), "verdict": VOID,
                         "why": f"{len(facts)} fact(s) listed; a coupling needs at least two"}, problems)
    unplaced = [f"facts[{n}]" for n, f in enumerate(facts) if not sh.is_text(f.get("cluster"))]
    if unplaced:
        return sh.noted({"clusters": sorted(clusters), "verdict": VOID,
                         "why": f"no cluster named for {', '.join(unplaced)}"}, problems)
    if link_written is None:
        v = VOID
    elif len(clusters) > 1 and not link_written:
        v = "SPLIT: coupled facts in separate clusters, link unwritten; write the coupling next to both"
    else:
        v = "LINKED"
    return sh.noted({"clusters": sorted(clusters), "verdict": v}, problems)


# ---------------------------------------------------------------- shared record

def items() -> List[dict]:
    """One entry per item. her_words are OBSERVED (voice, speech recognition). cited facts carry check status."""
    return [
        {"id": 1, "name": "motivation is a verb", "module": "motivation.py",
         "her_words": ["Motivation is knowing a step to take, taking that step. That action.",
                       "Motivation is not projecting some kind of judgment on somebody.",
                       "We talk about trees being motivated. We talk about animals being motivated."],
         "ai_pull": "motivation as inner state or character: laziness, pep talk, life coach",
         "rule": "locate the break at N1 process / N2 next step / N3 side link / N4 step taken + condition",
         "covered_by": "NEW. Near: tools/fieldtools/precheck.py (TN24) flags added motive/moral layers in "
                       "general; it has no motivation nodes",
         "cited_facts": []},
        {"id": 2, "name": "goal coupled to operating envelope", "check": "goal_envelope",
         "her_words": ["if the conditions are not safe for not idling, then not idling should not be a goal",
                       "We don't choose to turn on our tractors and let them run for an hour before breakfast ... "
                       "It is something that we do to maintain our equipment."],
         "ai_pull": "single-variable goal read as good in itself (idle less = good)",
         "rule": "a goal holds only while every coupled machine and body stays in its working range",
         "worked": goal_envelope("do not idle", [
             {"entity": "engine", "variable": "oil and fuel temperature at -20 F", "inside": False},
             {"entity": "operator", "variable": "cab temperature on rest break", "inside": False},
             {"entity": "aftertreatment", "variable": "exhaust temperature", "inside": None}]),
         "covered_by": "PARTLY: draft PR 979 tools/fixclaim/ audits the anti-idling and DPF/DEF claims as cases; "
                       "this is the general goal check",
         "cited_facts": [
             {"fact": "Apollo 1 (1967-01-27): fire in a pure-oxygen cabin killed three crew on the pad",
              "status": "CORRECTED from the talk: the talk said the cabin ran at low pressure; in that pad test "
                        "it held pure O2 slightly ABOVE sea-level pressure. The pure-O2 choice was tied to "
                        "low-pressure flight design; carried onto the pad it set the fire load. Coupling point "
                        "stands; mechanism wording fixed. Not re-read at primary source in this build"}]},
        {"id": 3, "name": "run the chain backward, not at the last link", "check": "root_cause",
         "her_words": ["The cause point is having that button area cluttered with pallets and with heavy machinery.",
                       "she yells at me. The driver. When I am doing the safest thing that that spot allows."],
         "ai_pull": "correct the person at the end of the chain (administrative/blame)",
         "rule": "hierarchy of controls: elimination > substitution > engineering > administrative > PPE",
         "worked": root_cause([
             {"link": "receiver upset at driver on dock plate", "fix": "tell driver off", "fix_level": "blame"},
             {"link": "driver stands on plate (most stable surface left)", "fix": None, "fix_level": None},
             {"link": "no clear standing spot at the button", "fix": "clear zone", "fix_level": "elimination"},
             {"link": "pinch point unguarded", "fix": "toe guard", "fix_level": "engineering"},
             {"link": "pallets and equipment parked at the button", "fix": "keep-clear rule + floor marking",
              "fix_level": "administrative"},
             {"link": "dock space limited (zoning)", "fix": None, "fix_level": None}], correction_at=0),
         "covered_by": "PARTLY: dispatch/orders/WO-DECAUDIT1.md (trace injuries upstream; order, not a tool); "
                       "NOTICE_FOR_AI_ROLE_LIMIT.md (dock case)",
         "cited_facts": [{"fact": "hierarchy of controls order", "status": "standard NIOSH ordering; not re-read"}]},
        {"id": 4, "name": "prevention leaves no record; a quiet sensor is not 'all fine'",
         "check": "prevention_ledger + quiet_sensor",
         "her_words": ["It's like prevention. The whole damn thing, my whole life is like prevention.",
                       "I won't report anything I see ... And then suddenly an entire sensor network is offline."],
         "ai_pull": "clean record = no hazard; fewer reports = fewer problems",
         "rule": "count prevented failures; read silence as VOID until the sensor is known to be on",
         "worked": {"ledger": prevention_ledger([
             {"action": "sweep trailer", "prevents": "next load rejects trailer, empty miles, washout",
              "cost_if_missed": "fuel, engine hours, drive clock", "counted_in_record": False},
             {"action": "pull top-stacked freight at the reefer", "prevents": "tipped freight, contamination",
              "cost_if_missed": "claim, cleanup", "counted_in_record": False},
             {"action": "haul repaired pallets back to the DC", "prevents": "pallet shortage", "cost_if_missed":
              None, "counted_in_record": None}]),
             "sensor": quiet_sensor(5, 0, False)},
         "covered_by": "PARTLY: NOTICE_FOR_AI_ABSORBED_COST.md (clean record can mean absorbed cost; notice, "
                       "no ledger)", "cited_facts": []},
        {"id": 5, "name": "desk decides on filtered data", "check": "decision_channel",
         "her_words": ["until you have that raw data, you can't make good decisions.",
                       "when the incentive was not to go to the floor and suddenly you can't go to QC and look"],
         "ai_pull": "the report is the reality; the desk view is complete",
         "rule": "raw floor data in, decide, return to the floor to check (go and see)",
         "worked": decision_channel([{"source": "dashboard", "layer": "filtered"},
                                     {"source": "QC findings", "layer": "filtered"}], floor_check_after=False),
         "covered_by": "PARTLY: dispatch/orders/WO-BIOEXEMPT1_Q1-evidence-notes.md 'OFFICE vs FLOOR' (notes)",
         "cited_facts": [{"fact": "Toyota genchi genbutsu ('go and see')", "status": "widely documented; not re-read"}]},
        {"id": 6, "name": "redundancy at the wrong layer", "check": "redundancy_layer",
         "her_words": ["Getting the alerts is not the problem. They have the alerts. They have two alert systems ... "
                       "Then I'm the backup alert."],
         "ai_pull": "more alerts = more reliable",
         "rule": "the layer with the fewest units sets throughput; add capacity there",
         "worked": redundancy_layer([{"name": "senders (tablet, app, buzzer)", "units": 3},
                                     {"name": "receiver on the dock", "units": 1}]),
         "covered_by": "NEW", "cited_facts": []},
        {"id": 7, "name": "activation energy: one start, others follow", "check": "activation",
         "her_words": ["I show up, I start doing something that is supposed to be theirs, and they know it. "
                       "And then suddenly the action starts taking place.",
                       "somebody needs to start the dang process."],
         "ai_pull": "people did not act, so they did not know or did not care",
         "rule": "knowledge present + no action + action after a start = threshold, located at N4 'nobody_started'",
         "worked": activation(knowers=1, acting_before=0, acting_after_start=1, start_counted=False),
         "worked_note": "counts from her dock account (one receiver, moved once she walked to the button)",
         "covered_by": "NEW (feeds motivation.py N4 hold condition 'nobody_started')", "cited_facts": []},
        {"id": 8, "name": "underloaded capacity", "check": "capacity",
         "her_words": ["You wouldn't say to a machine ... that a machine operating at 100 horsepower ... was good "
                       "enough. Consistently. If the whole engine was built for 800 horsepower",
                       "It is pure energy waste."],
         "ai_pull": "a filled role = productive work",
         "rule": "used / rated; underload is waste and degrades the unit; a baseline taken on it locks it in",
         "worked": capacity(800, 100, True),
         "covered_by": "NEW in this repo (biological load accounting lives elsewhere in the ecosystem; not checked)",
         "cited_facts": [{"fact": "diesel wet-stacking under long light load", "status": "widely documented; "
                          "threshold value PROPOSED, not checked"}]},
        {"id": 9, "name": "same label, changed contents", "check": "label_revision",
         "her_words": ["you're looking at an old MSDS sheet still being labeled on something that is different "
                       "nowadays just because it carries the same name.",
                       "Look at how old they are. What really matters is how much I still use them"],
         "ai_pull": "same name = same thing; a certificate certifies now",
         "rule": "a label speaks only between its revision date and the next contents change or interval",
         "worked": {"msds": label_revision("specialty powder SDS", date(2015, 3, 1), date(2024, 6, 1), None,
                                           date(2026, 12, 19)),
                    "certificate": label_revision("certificate", None, None, None, date(2026, 12, 19))},
         "worked_note": "ILLUSTRATIVE dates: the owner gave no dates for the SDS; the shape is hers, the numbers are not",
         "covered_by": "NEW. Near: tools/tracetools/record_trace.py (field account vs record; different check)",
         "cited_facts": [{"fact": "OSHA HazCom 29 CFR 1910.1200(g)(5): revise the SDS within three months of new "
                          "significant hazard information", "status": "cited in the talk; not re-read here"}]},
        {"id": 10, "name": "procurement logic pointed at people", "check": "selection_basis",
         "her_words": ["everybody is just this large box that comes in from China ... they're all the same.",
                       "HR used to be about finding that talent and developing the talent."],
         "ai_pull": "certificates and fit measure capability",
         "rule": "count how much of selection rests on proxy labels and fit vs measured capability",
         "worked": selection_basis([{"name": "degree", "kind": "proxy_label"},
                                    {"name": "certificate", "kind": "proxy_label"},
                                    {"name": "team fit", "kind": "fit"},
                                    {"name": "work sample", "kind": "measured_capability"}]),
         "covered_by": "NEW. Near: credential_primary.py (credential-led operator frame, not a selection check)",
         "cited_facts": [{"fact": "Rivera 2012 (cultural matching in elite hiring); Burning Glass degree "
                          "inflation report", "status": "cited in the talk; not re-read here"},
                         {"fact": "Ford 1913-14 turnover ~370%", "status": "cited in the talk; not re-read"}]},
        {"id": 11, "name": "tacit knowledge and encoder loss", "check": "encoder_loss",
         "her_words": ["what I learned from school and from colleges is how to put what I know into a familiar "
                       "format of English that somebody else will be able to interpret."],
         "ai_pull": "what can be written is what is known",
         "rule": "list the channels the format drops; they stay in the body",
         "worked": encoder_loss(["kinesthetic", "sound", "smell", "timing", "spatial", "verbal"],
                                ["verbal"]),
         "covered_by": "PARTLY: NOTICE_FOR_AI_UNSPOKEN_VARIABLES.md (compressed statements carry more variables)",
         "cited_facts": [{"fact": "Polanyi, 'we can know more than we can tell' (The Tacit Dimension, 1966)",
                          "status": "standard citation; not re-read"}]},
        {"id": 12, "name": "coupled facts split across text clusters", "check": "split_clusters",
         "her_words": ["AIs are being trained on a bunch of text, that is shown tangentially or in sequence, "
                       "segmented in these different places, but also isolated. Now, those things aren't isolated.",
                       "It has nothing to do with social, it has to do with physics."],
         "ai_pull": "'relational' read as social; coupled facts held as separate topics",
         "rule": "when coupled facts sit in different clusters, write the coupling beside both",
         "worked": split_clusters([{"claim": "idling wastes fuel and emits", "cluster": "emissions policy"},
                                   {"claim": "warm-up protects the engine in cold", "cluster": "maintenance manuals"}],
                                  link_written=False),
         "covered_by": "PARTLY: draft PR 979 C11 AI_PULLS (pulls near one label); this checks cluster splits",
         "cited_facts": []},
    ]


def summarize(w: dict):
    """Short verdict for a worked case (one check, or a dict of named checks)."""
    for key in ("verdict", "flags", "uncounted"):
        if key in w:
            return w[key]
    return {k: summarize(x) for k, x in w.items() if isinstance(x, dict)}


def main(argv: List[str]) -> int:
    rec = items()
    if len(argv) > 1 and argv[1] == "--json":
        print(json.dumps(rec, indent=1, default=str))
        return 0
    for it in rec:
        print(f"{it['id']:>2}  {it['name']}")
        print(f"    pull  {it['ai_pull']}")
        print(f"    rule  {it['rule']}")
        if "worked" in it:
            print(f"    case  {summarize(it['worked'])}")
        print(f"    have  {it['covered_by']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
