#!/usr/bin/env python3
"""trajectory.py - judge a goal by the trajectory it sets up, not by whether it hits its number.
Python 3 stdlib only; no network; phone-buildable.
written by: Claude (Anthropic family) · fieldreason decision tools · 2026-12-19 · co-authored, CC0
source: owner, voice call 2026-12-19 14:15-15:00 UTC (speech recognition; words as received)

OWNER (OBSERVED)
  "in risk mitigation, you look at trajectories. Possibilities, and it's like, okay, how can we change these things?"
  "Want to call it a black swan event? I don't. It's totally seeable. This is completely observable."
  school case: "How can we make kids want to learn the learning that will increase the test scores?"
     "the core of it is that desire" (hunger, sleep, the bus ride are real loads; they hang off the pull)

CORPUS PULL (PROPOSED: the owner's report and the assistant's own account in the talk, not counted)
  asked "how do we hit X", a model optimizes X directly: push the number, judge success by the number.

RULE (DERIVED)
  goal X ──push X directly──▶ X moves, couplings bend (often delayed) ──▶ failure later
  goal X ──set conditions C──▶ X comes out on its own; X read as a gauge
  1 list the conditions that make X come out on its own (none listed = TARGET_ONLY)
  2 list what pushing X couples to, with direction and delay; delayed harm lets a bad rule survive
  3 if X is a gauge and the pushes act on the gauge, not the conditions: GAUGE_AS_GOAL
  4 restate: "set C1..Cn; read X as the gauge"

ANCHOR (owner, voice 2026-12-19 15:04 UTC, agreeing to the field): "that allows anchor points of viewing the
  different trajectories ... without being completely reasoning unanchored ... there's only about a 5% chance of that
  trajectory happening, and that would only happen if this and this and this."
  every trajectory (and every branch) carries:
    energy_base  what flow or load drives it
    precedent    where the same shape ran before
    probability  her estimate or the reader's, with whose it is; VOID if none given
    depends_on   the conditions it needs ("only if this and this and this")
  both anchors -> ANCHORED (stands) · one -> PARTIAL (names the missing one) · neither -> UNANCHORED (kept apart,
  never dropped). The field weights a trajectory; it does not gatekeep it: an anchored trajectory is real whether
  or not anyone denies it.

ALSO HERE
  seeable(): gray rhino vs black swan (was the path observable before the event?)
  pf_interval(): P-F curve; does the inspection interval fit inside the detect-to-fail window?

usage:  python3 trajectory.py    worked cases
"""
import json
import sys
from typing import List, Optional

import numeric as nu
import shapes as sh

VOID = "VOID"
DIRECTIONS = ("toward_failure", "neutral", "toward_health")
BRANCH_KEYS = ("path", "energy_base", "precedent", "probability", "probability_by", "depends_on")


def anchor(energy_base: Optional[str], precedent: Optional[str]) -> dict:
    """ANCHORED with both, PARTIAL with one (names what is missing), UNANCHORED with neither (kept apart)."""
    missing = [n for n, v in (("energy_base", energy_base), ("precedent", precedent)) if not v]
    status = "ANCHORED" if not missing else ("UNANCHORED" if len(missing) == 2 else "PARTIAL")
    return {"status": status, "energy_base": energy_base or VOID, "precedent": precedent or VOID,
            "missing": missing, "kept": True}


def branch(path: str, energy_base: Optional[str] = None, precedent: Optional[str] = None,
           probability: Optional[float] = None, probability_by: Optional[str] = None,
           depends_on: Optional[List[str]] = None) -> dict:
    """One possible trajectory with its anchor, probability and the conditions it needs."""
    if probability is not None and (nu.problem(probability) or not 0 <= probability <= 1):
        raise ValueError("probability is a fraction 0..1")
    return {"path": path, "anchor": anchor(energy_base, precedent),
            "probability": VOID if probability is None else probability,
            "probability_by": probability_by or VOID,
            "depends_on": depends_on if depends_on else VOID}


def assess(goal: str, metric: str, metric_is_gauge: Optional[bool], pushes: List[dict],
           conditions: List[dict], couplings: List[dict], energy_base: Optional[str] = None,
           precedent: Optional[str] = None, branches: Optional[List[dict]] = None) -> dict:
    """pushes: [{action, acts_on: 'metric'|'condition'|None}]
    conditions: [{condition, makes_metric_emerge: True|False|None}]
    couplings: [{variable, entity, direction: one of DIRECTIONS|None, delay: 'immediate'|'delayed'|None}]"""
    flags, void = [], []
    # An entry that can't be read stays in its list with nothing filled in, so it holds a verdict back
    # (Kimi WO-REVIEW981 note 8, K3)
    pushes, bad_p = sh.records(pushes, "pushes")
    conditions, bad_c = sh.records(conditions, "conditions", "condition")
    couplings, bad_k = sh.records(couplings, "couplings", "variable", "entity")
    pushes_given = "pushes: not given" not in bad_p
    void += bad_p + bad_c + bad_k
    metric_is_gauge = sh.yes_no(metric_is_gauge, "metric_is_gauge", void)
    for c in couplings:
        c["delay"] = sh.one_of(c.get("delay"), ("immediate", "delayed"), f"coupling '{c['variable']}': delay", void)
    for c in conditions:
        c["makes_metric_emerge"] = sh.yes_no(c.get("makes_metric_emerge"), f"condition '{c['condition']}': makes_metric_emerge", void)
    emerge = [c for c in conditions if c.get("makes_metric_emerge") is True]
    if not conditions:
        flags.append("TARGET_ONLY: no conditions listed that make the metric come out on its own")
    for c in conditions:
        if c.get("makes_metric_emerge") is None:
            void.append(f"condition '{c['condition']}': does it make {metric} emerge? look: cases where it held")
    bad = [c for c in couplings if c.get("direction") == "toward_failure"]
    for c in couplings:
        if c.get("direction") not in DIRECTIONS:
            void.append(f"coupling '{c['variable']}': direction when {metric} is pushed")
        if c.get("delay") is None:
            void.append(f"coupling '{c['variable']}': delay (immediate | delayed)")
    if bad:
        flags.append("BENDS_TOWARD_FAILURE: " + "; ".join(f"{c['entity']}/{c['variable']}" for c in bad))
    hidden = [c for c in bad if c.get("delay") == "delayed"]
    if hidden:
        flags.append("HIDDEN_BY_DELAY: the harm lands later than the metric reads, so the rule survives")
    on_metric = [p for p in pushes if p.get("acts_on") == "metric"]
    if metric_is_gauge and on_metric:
        flags.append("GAUGE_AS_GOAL: pushes act on the gauge, not on the conditions that move it")
    elif metric_is_gauge is None:
        void.append(f"is '{metric}' a gauge of something else, or the thing itself?")
    if not couplings:
        void.append("no couplings listed: what does pushing the metric move besides the metric?")
    couplings_known = bool(couplings) and all(c.get("direction") in DIRECTIONS for c in couplings)
    # GPT WO-REVIEW981 break 4: an unknown push target is not "no push on the metric"
    push_unknown = [p for p in pushes if p.get("acts_on") not in ("metric", "condition")]
    for p in push_unknown:
        void.append(f"push '{p.get('action')}': does it act on {metric} or on a condition?")
    if (emerge and not bad and not on_metric and couplings_known  # Gemini WO-REVIEW981 break 4
            and not push_unknown and pushes_given and metric_is_gauge is not None):
        verdict = "EMERGENT_PATH"
    elif bad or (on_metric and metric_is_gauge) or not conditions:
        verdict = "TRAJECTORY_RISK"
    else:
        verdict = VOID
        # a VOID says why (Gemini WO-REVIEW981 notes 1 to 3; Kimi note 8, K5 b)
        if on_metric and metric_is_gauge is False:
            void.append(f"{len(on_metric)} push(es) act on {metric} itself, which is not a gauge: neither an emergent path nor "
                        f"a gauge pushed as the goal; what does the push do to the conditions?")
        if not emerge:
            void.append(f"no listed condition is known to make {metric} come out on its own")
    if not emerge:
        restated = VOID
    elif metric_is_gauge is True:
        restated = f"set {', '.join(c['condition'] for c in emerge)}; read {metric} as the gauge"
    elif metric_is_gauge is False:
        restated = f"set {', '.join(c['condition'] for c in emerge)}; {metric} is the thing itself, not a gauge"
    else:  # GPT WO-REVIEW981 break 4: restatement qualified by gauge status
        restated = (f"set {', '.join(c['condition'] for c in emerge)}; read {metric} as the gauge "
                    f"only if it is one (VOID: gauge status unknown)")
    anc = anchor(energy_base, precedent)
    if anc["status"] != "ANCHORED":
        void.append(f"anchor {anc['status']}: missing {', '.join(anc['missing'])}")
    branches, bad_b = sh.records(branches, "branches", "path") if branches is not None else ([], [])
    void += bad_b
    br = [branch(**{k: v for k, v in b.items() if k in BRANCH_KEYS}) for b in branches]
    void += [f"branch '{b['path']}': unknown key {nu.show(k)}, not read" for b in branches for k in b if k not in BRANCH_KEYS]
    return {"goal": goal, "metric": metric, "verdict": verdict, "flags": flags, "restated": restated,
            "anchor": anc, "branches": br,
            "unanchored_branches": [b["path"] for b in br if b["anchor"]["status"] == "UNANCHORED"],
            "void": void, "note": "a trajectory, not a prediction: it names where pushing bends, not when it fails; "
                                  "the anchor weights it, it does not gatekeep it"}


def seeable(event: str, signals_before: List[dict]) -> dict:
    """Gray rhino vs black swan. signals_before: [{signal, observable_before: True|False|None, source}].
    Black swan only if no listed signal was observable before; an unlisted signal set is VOID, not a swan."""
    signals_before, problems = sh.records(signals_before, "signals_before", "signal")
    for s in signals_before:
        s["observable_before"] = sh.yes_no(s.get("observable_before"), f"signal '{s['signal']}': observable_before", problems)
    if not signals_before:
        return {"event": event, "verdict": VOID, "why": "no signals listed; absence of a list is not absence of signals"}
    seen = [s for s in signals_before if s.get("observable_before") is True]
    unk = [s for s in signals_before if s.get("observable_before") is None]
    if seen:
        v = "GRAY_RHINO: observable before the event; 'unforeseeable' does not hold"
    elif unk:
        v = VOID
    else:
        v = "BLACK_SWAN_CANDIDATE: no listed signal was observable; list may be incomplete"
    return sh.noted({"event": event, "verdict": v, "observable": [s["signal"] for s in seen]}, problems)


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


def worked_cases() -> List[dict]:
    return [
        {"id": "T1", "case": "anti-idling rule (owner 13:42 UTC; fixclaim PR 979)",
         "result": assess("cut truck idling", "idle hours", True,
                          [{"action": "ban idling", "acts_on": "metric"}],
                          [{"condition": "cab and engine kept in range without the engine (APU, shore power, "
                                         "parking with hookups)", "makes_metric_emerge": True}],
                          [{"variable": "cold-start wear, fuel gel", "entity": "engine", "direction": "toward_failure",
                            "delay": "delayed"},
                           {"variable": "cab temperature on rest", "entity": "operator", "direction": "toward_failure",
                            "delay": "immediate"}],
                          energy_base="heat loss from engine and cab at low ambient temperature",
                          precedent="tractor warm-up before plowing (owner 13:42 UTC); Apollo 1 pure-O2 trade "
                                    "(cited, not re-read)")},
        {"id": "T2", "case": "school test scores (owner 14:16-14:26 UTC; her read: desire is the core)",
         "result": assess("raise test scores", "test score", True,
                          [{"action": "test prep, more testing time", "acts_on": "metric"}],
                          [{"condition": "learning coupled to something the kid wants (AI prompts, building, "
                                         "the family field); feedback the same day", "makes_metric_emerge": True},
                           {"condition": "test content matched to this era (label drift, item 9)",
                            "makes_metric_emerge": None}],
                          [{"variable": "desire to learn what the test checks", "entity": "student",
                            "direction": "toward_failure", "delay": "delayed"}],
                          energy_base="the pull: effort flows to the learning with the nearest payoff",
                          precedent="1800s kids walking miles to a one-room school; twelve-year-olds leaving for the "
                                    "family field (owner 14:17-14:19 UTC)")},
        {"id": "T3", "case": "hospital discharge target -> readmissions (named in the talk; details not re-read)",
         "result": assess("shorten length of stay", "discharge time", True,
                          [{"action": "discharge sooner", "acts_on": "metric"}], [],
                          [{"variable": "readmission", "entity": "patient", "direction": "toward_failure",
                            "delay": "delayed"}])},
        {"id": "T4", "case": "onshoring with the same fissured contractor structure (owner 14:45-14:53 UTC)",
         "result": assess("bring manufacturing home", "plants announced", True,
                          [{"action": "tax credits, plant subsidies", "acts_on": "metric"}],
                          [{"condition": "skilled base recruited and kept in house (old-timers as scouts)",
                            "makes_metric_emerge": True}],
                          [{"variable": "tacit knowledge leaving with each contractor handoff", "entity": "plant",
                            "direction": "toward_failure", "delay": "delayed"}],
                          energy_base="cost gradient toward the cheaper contractor layer",
                          precedent="US steel protection rounds while mini-mills changed the work (cited in the "
                                    "talk, not re-read)",
                          branches=[{"path": "patch inflow keeps the system up until a shock it cannot absorb",
                                     "energy_base": "constant subsidy input", "precedent": "US steel 1970s-80s",
                                     "probability": None, "depends_on": ["structure unchanged", "subsidy continues"]},
                                    {"path": "promise-delivery gap feeds a blame story (Weimar shape)",
                                     "energy_base": "unmet promises as pressure", "precedent": "Weimar (cited)",
                                     "probability": None, "probability_by": None,
                                     "depends_on": ["promises unbacked", "economic shocks", "a scapegoat sold"]}])},
        {"id": "T5", "case": "FAA ground stop 2026-11-13, one device floods the network (owner 14:53 UTC)",
         "result": seeable("FAA ground stop", [
             {"signal": "single-point message path, no rate limit at the edge", "observable_before": None,
              "source": "VOID: FAA statement not read in this build"},
             {"signal": "prior outage from one contractor action (Jan 2023 NOTAM)", "observable_before": True,
              "source": "cited in the talk; not re-read here"}])},
        {"id": "T6", "case": "caring maintenance vs box-checking (owner 14:53 UTC, vibration)",
         "result": {"daily_hands_on": pf_interval(30, 1), "quarterly_checklist": pf_interval(30, 90),
                    "inputs": "ILLUSTRATIVE days; the owner gave none"}},
    ]


if __name__ == "__main__":
    print(json.dumps(worked_cases(), indent=1))
