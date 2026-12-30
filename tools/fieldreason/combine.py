#!/usr/bin/env python3
"""combine.py - run any subset of the fieldreason tools on one decision record, alone or together.
Python 3 stdlib only; no network; phone-buildable.
written by: Claude (Anthropic family) · fieldreason decision tools · 2026-12-19 · co-authored, CC0
owner request (voice 2026-12-19 15:00 UTC): "They can be individual and they can be combined. ... whatever decision
or thing that an AI wants to look at, they're able to be picked up, utilized, looked at, assessed"

DECISION RECORD (JSON): {"decision": "...", "<tool>": {kwargs for that tool}, ...}
  a key present = that tool runs; a key absent = not run (listed as NOT_RUN, never as a pass)
TOOLS
  decision tools               trajectory · seeable · pf_interval · rank_moves · time_constant · promise_gap · gradient
  scanner                      scene_scan (scene record + optional requirements; assessment only)
  PR 981 set                   motivation · goal_envelope · root_cause · prevention_ledger · quiet_sensor ·
                               decision_channel · redundancy_layer · activation · capacity · label_revision ·
                               selection_basis · encoder_loss · split_clusters
CROSS-LINKS (DERIVED; only when both tools ran)
  PATCH_ON_PATCH   trajectory at risk + first proposed move pushes on numbers
  GAP_WIDENING     unbacked promises + no low-cost structural move on the list
  PULL_MISSING     gauge pushed as goal + motivation broken (the next step the metric needs is not being taken)

usage:
  python3 combine.py --list
  python3 combine.py record.json [--only trajectory,rank_moves]
  python3 combine.py --demo                     school test scores, five tools together
"""
import json
import sys
from dataclasses import fields
from datetime import date

import coupling_checks as cc
import motivation as mo
import numeric as nu
import promise_load as pl
import scene_scan as ss
import shapes as sh
import structural_move as sm
import trajectory as tr


VOID = "VOID"


def _motivation(process: dict, actor: dict, segmented: bool = False) -> dict:
    """Reads the JSON record into motivation's Process and Actor. A slot that can't be read is VOID there, and said."""
    (pr,), problems = sh.records(process if isinstance(process, dict) else [process], "process", "name", "goes_toward")
    (ac,), bad = sh.records(actor if isinstance(actor, dict) else [actor], "actor", "who", "kind")
    steps, bad_s = sh.records(pr.get("steps"), "steps", "id", "action") if pr.get("steps") is not None else ([], [])
    problems += bad + bad_s

    def fill(cls, rec, name, flags, words):
        slots = {k: sh.yes_no(rec.get(k), f"{name}: {k}", problems) for k in flags}
        for k in words:
            if rec.get(k) is not None and not isinstance(rec[k], str):
                problems.append(f"{name}: {k} is not text: {nu.show(rec[k])}")
            slots[k] = rec[k] if isinstance(rec.get(k), str) else None
        known = {f.name for f in fields(cls)}
        problems.extend(f"{name}: unknown key {nu.show(k)}, not read" for k in rec if k not in known)
        return slots

    done = []
    for s in steps:
        f = fill(mo.Step, s, f"step '{s['id']}'", ("main_line", "known_by_actor", "taken"), ("feeds_back_to", "box", "held_by"))
        if "main_line" not in s:  # left out is the main line; null or unreadable is unknown (GPT WO-REVIEW981 note 9)
            f["main_line"] = True
        done.append(mo.Step(s["id"], s["action"], **f))
    a = mo.Actor(ac["who"], ac["kind"], **fill(mo.Actor, ac, "actor", ("knows_process",), ("box",)))
    p = mo.Process(pr["name"], pr["goes_toward"], done)
    segmented = sh.yes_no(segmented, "segmented", problems)
    for name, given, x in [("actor", ac, a)] + [(f"step '{s['id']}'", s, x) for s, x in zip(steps, done)]:
        if given.get("box") is not None and not isinstance(given["box"], str):  # a box that can't be read may be any box
            x.box = f"({name}: box not readable)"
            segmented = None if segmented else segmented
    return sh.noted(mo.trace_segmented(p, a, segmented), problems)


def _label_revision(label, label_revised=None, contents_changed=None, interval_days=None, today=None):
    return cc.label_revision(label, label_revised, contents_changed, interval_days, date.today() if today is None else today)


TOOLS = {
    "trajectory": tr.assess, "seeable": tr.seeable, "pf_interval": tr.pf_interval,
    "scene_scan": ss.scan,
    "rank_moves": sm.rank_moves, "time_constant": sm.time_constant,
    "promise_gap": pl.promise_gap, "gradient": pl.gradient,
    "motivation": _motivation, "goal_envelope": cc.goal_envelope, "root_cause": cc.root_cause,
    "prevention_ledger": cc.prevention_ledger, "quiet_sensor": cc.quiet_sensor,
    "decision_channel": cc.decision_channel, "redundancy_layer": cc.redundancy_layer,
    "activation": cc.activation, "capacity": cc.capacity, "label_revision": _label_revision,
    "selection_basis": cc.selection_basis, "encoder_loss": cc.encoder_loss, "split_clusters": cc.split_clusters,
}


def run(record: dict, only=None) -> dict:
    if not isinstance(record, dict):
        return {"decision": VOID, "ran": [], "errors": {"record": f"VOID: the decision record is not a record: {nu.show(record)}"},
                "not_run": sorted(TOOLS), "results": {}, "cross_links": []}
    results, errors = {}, {}
    for name, fn in TOOLS.items():
        if name not in record or (only and name not in only):
            continue
        if not isinstance(record[name], dict):
            errors[name] = f"VOID: bad input (arguments are not a record: {nu.show(record[name])})"
            continue
        try:
            results[name] = fn(**record[name])
        except Exception as e:  # any error in one tool is that tool's VOID, never the end of the run (Kimi note 8, K3)
            errors[name] = f"VOID: bad input ({type(e).__name__}: {e})"
    links = []
    t, m, p, mot = (results.get(k) for k in ("trajectory", "rank_moves", "promise_gap", "motivation"))
    if t and m and t["verdict"] == "TRAJECTORY_RISK" and any(f.startswith("PROGRAM_FIRST") for f in m["flags"]):
        links.append("PATCH_ON_PATCH: the fix pushes numbers on a goal whose trajectory already bends")
    if p and m and p["verdict"].startswith("UNBACKED") and not m["small_structural_first"]:
        links.append("GAP_WIDENING: promises out, no low-cost structural move on the list")
    if t and mot and any(f.startswith("GAUGE_AS_GOAL") for f in t["flags"]) and mot["state"] == "BROKEN":
        links.append(f"PULL_MISSING: the gauge is pushed while the step it needs is broken at {mot['first_break'] or mot['first_break_text'] or 'a node not settled'}")
    return {"decision": record.get("decision", "VOID"), "ran": sorted(results), "errors": errors,
            "not_run": sorted(set(TOOLS) - set(results) - set(errors)), "results": results, "cross_links": links}


def demo_record() -> dict:
    """School test scores (owner 14:16-14:26 UTC). Inputs are Claude's reading of her account (DERIVED)."""
    return {
        "decision": "raise school test scores",
        "trajectory": {"goal": "raise test scores", "metric": "test score", "metric_is_gauge": True,
                       "pushes": [{"action": "test prep", "acts_on": "metric"}],
                       "conditions": [{"condition": "learning coupled to what the kid wants; same-day feedback",
                                       "makes_metric_emerge": True}],
                       "couplings": [{"variable": "desire to learn", "entity": "student",
                                      "direction": "toward_failure", "delay": "delayed"}]},
        "rank_moves": {"candidates": [
            {"move": "more test-prep hours and score targets", "level": 12, "cost": "medium"},
            {"move": "tie each lesson to something the kid is building or asking an AI for", "level": 6,
             "cost": "low"},
            {"move": "teach the tool switch (calculator then, AI now) with the hand-worked model under it",
             "level": 6, "cost": "low"}]},
        "motivation": {"process": {"name": "learning the tested skill", "goes_toward": "skill the kid can use",
                                   "steps": [{"id": "practice", "action": "work the next problem",
                                              "known_by_actor": True, "taken": False,
                                              "held_by": "signal_not_delivered"}]},
                       "actor": {"who": "student", "kind": "human", "knows_process": False}},
        "label_revision": {"label": "test content", "label_revised": None, "contents_changed": None,
                           "interval_days": None, "today": "2026-12-19"},
        "promise_gap": {"promises": [{"promise": "scores will rise with more testing",
                                      "backed_by_structure": False, "delivered_fraction": None, "outlet": None}]},
    }


def main(argv):
    if "--list" in argv:
        print("\n".join(TOOLS))
        return 0
    if "--demo" in argv:
        print(json.dumps(run(demo_record()), indent=1, default=str))
        return 0
    if len(argv) < 2:
        print(__doc__)
        return 1
    only = None
    if "--only" in argv:
        only = set(argv[argv.index("--only") + 1].split(","))
    with open(argv[1]) as fh:
        rec = json.load(fh)
    print(json.dumps(run(rec, only), indent=1, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
