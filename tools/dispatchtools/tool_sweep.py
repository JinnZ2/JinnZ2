#!/usr/bin/env python3
"""tool_sweep.py - skipped-tool sweep (owner request, voice call 2026-12-19).
Python 3 stdlib only; no network; runs on a phone.
written by: Claude (claude-opus-5-5) · skipped-tool sweep · 2026-12-19 · co-authored, CC0

Owner, voice call 2026-12-19 (as relayed): "some might not automatically take them because the corpus weight again
... lateral thinking. Think about the tools that are not being used and why it wouldn't seem to fit it, but maybe it
should be run." A toolbox does not help if the weight always reaches for the same few tools. So every time an AI
picks its tools it also lists the ones it passed over, with a reason for each, and runs one or two of those anyway,
as a control. The reasons are logged as data: over time the log shows which tools get skipped for reasons that look
like weight, and the conditions under which a skipped tool turned out to matter.

  reason codes   DOES_NOT_FIT (names a condition: a task condition the tool does not serve, or the condition the
                 tool is for that this task lacks) · NOT_AVAILABLE · COST · UNFAMILIAR ·
                 UNUSUAL (not usually used for this) · NOT_CONSIDERED · VOID (no reason given)
  weight-shaped  UNFAMILIAR, UNUSUAL, NOT_CONSIDERED, VOID, a DOES_NOT_FIT that names no condition, a
                 DOES_NOT_FIT naming a task condition that the tool's own card lists under fits (FIT_CONTRADICTS_CARD),
                 a DOES_NOT_FIT naming a condition outside the toolbox vocabulary (FIT_CONDITION_UNKNOWN), and a
                 DOES_NOT_FIT naming a condition that is neither this task's nor on the tool's card
                 (FIT_CONDITION_IRRELEVANT): an invalid reason counts as no reason.
                 PROPOSED: these are the reasons that say more about the picker than about the task
  availability   NOT_AVAILABLE keeps a DRAFT_PR or CARD tool out of the controls. A BUILT tool is on disk, so
                 NOT_AVAILABLE on it is a claim to test, not a reason to skip the test: the tool stays a control
                 candidate (UNAVAILABLE_BUT_BUILT), and a control that truly cannot run is recorded COULD_NOT_RUN.
                 With no detail it is weight-shaped too.
  controls       NEAR: a skipped tool whose card fits a condition of this task (the one most likely wrongly skipped)
                 FAR:  a skipped tool that fits none of them (the lateral run), rotated by fewest past control runs
                 so every tool gets run in time. Choice is reproducible (ties broken by a hash of task + tool)
  outcomes       CHANGED_RESULT · ADDED_INFO · NO_CHANGE · COULD_NOT_RUN; VOID until recorded
  log            JSON Lines, append only: sweep events and outcome events; never edited

usage:
  python3 tool_sweep.py sweep TASK.json [--toolbox toolbox.json] [--log LEDGER.jsonl] [--controls 2] [--json]
  python3 tool_sweep.py outcome LEDGER.jsonl --task ID --tool ID --result CHANGED_RESULT [--detail TEXT] [--by WHO]
  python3 tool_sweep.py report LEDGER.jsonl [--toolbox toolbox.json] [--json]
Fixes 2026-12-21 (Claude, from the WO-REASONCHECK1 Gemini review, PR 1008, breaks B8-B9): a DOES_NOT_FIT naming an
unknown or irrelevant condition is weight-shaped and fails like a missing reason (B8); NOT_AVAILABLE no longer removes
a BUILT tool from the controls (B9).
TASK.json: {"task_id", "task", "conditions": [tags], "picked": [tool ids],
            "skipped_reasons": {tool_id: {"reason": CODE, "condition": tag, "detail": text}}, "by": who}
A reason is required for every skipped tool whose card fits a condition of the task (REASON_VOID flag); for the
rest a missing reason is logged as VOID (weight-shaped) without failing the sweep.
exit (sweep): 0 every fitting skip has a valid reason and none contradicts its card / 1 REASON_VOID,
              FIT_CONTRADICTS_CARD, FIT_CONDITION_UNKNOWN or FIT_CONDITION_IRRELEVANT on a tool whose card fits the
              task / 2 usage. Controls are printed either way.
"""
import argparse
import collections
import datetime as dt
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_TOOLBOX = os.path.join(HERE, "toolbox.json")

REASONS = ("DOES_NOT_FIT", "NOT_AVAILABLE", "COST", "UNFAMILIAR", "UNUSUAL", "NOT_CONSIDERED", "VOID")
WEIGHT_REASONS = {"UNFAMILIAR", "UNUSUAL", "NOT_CONSIDERED", "VOID"}
RESULTS = ("CHANGED_RESULT", "ADDED_INFO", "NO_CHANGE", "COULD_NOT_RUN")
MATTERED = {"CHANGED_RESULT", "ADDED_INFO"}
RUNNABLE = {"BUILT", "DRAFT_PR", "CARD"}
# sweep flags that make the sweep fail (exit 1); shared with reasoning_checks.py
FAIL_FLAGS = ("REASON_VOID", "FIT_CONTRADICTS_CARD", "FIT_CONDITION_UNKNOWN", "FIT_CONDITION_IRRELEVANT")
# reason notes that count as a missing reason where the tool's card fits the task
INVALID_REASON = ("REASON_VOID", "FIT_CONDITION_UNKNOWN", "FIT_CONDITION_IRRELEVANT")

# report thresholds, PROPOSED (no data yet to set them from)
MIN_SKIPS = 3
WEIGHT_SHARE = 2 / 3
MIN_CONTROLS = 2
MATTER_SHARE = 0.5


def load_toolbox(path=None):
    with open(path or DEFAULT_TOOLBOX, encoding="utf-8") as f:
        return json.load(f)


def _h(task_id, tool_id):
    return hashlib.sha256(f"{task_id}|{tool_id}".encode()).hexdigest()


def load_log(path):
    events = []
    if path and os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    events.append(json.loads(line))
    return events


def past_controls(events):
    c = collections.Counter()
    for e in events:
        if e.get("event") == "sweep":
            for k in e.get("controls", []):
                c[k["tool"]] += 1
    return c


def sweep(task, toolbox, events=(), n_controls=2):
    tools = {t["id"]: t for t in toolbox["tools"]}
    vocab = set(toolbox.get("conditions", {}))
    conds = list(task.get("conditions") or [])
    flags = []
    for c in conds:
        if c not in vocab:
            flags.append(f"CONDITION_UNKNOWN:{c}")
    if not conds:
        flags.append("CONDITIONS_VOID")
    picked = list(task.get("picked") or [])
    for p in picked:
        if p not in tools:
            flags.append(f"PICKED_NOT_IN_TOOLBOX:{p}")
    reasons_in = task.get("skipped_reasons") or {}
    for k in reasons_in:
        if k not in tools:
            flags.append(f"REASON_FOR_UNKNOWN_TOOL:{k}")
    tid = task.get("task_id", "VOID")
    skipped = []
    for t in toolbox["tools"]:
        if t["id"] in picked or t["status"] == "SELF":
            continue
        r = reasons_in.get(t["id"]) or {}
        code = r.get("reason", "VOID")
        if code not in REASONS:
            flags.append(f"REASON_CODE_UNKNOWN:{t['id']}={code}")
            code = "VOID"
        overlap = [c for c in conds if c in t.get("fits", [])]
        notes = []
        weight = code in WEIGHT_REASONS
        if code == "VOID":
            notes.append("REASON_VOID")
        if code == "DOES_NOT_FIT":
            named = r.get("condition")
            if not named:
                notes.append("FIT_UNNAMED")
                weight = True
            elif named in conds and named in t.get("fits", []):
                notes.append("FIT_CONTRADICTS_CARD")
                weight = True
            elif named not in vocab:
                notes.append("FIT_CONDITION_UNKNOWN")  # B8: a made-up condition is no reason
                weight = True
            elif named not in conds and named not in t.get("fits", []):
                notes.append("FIT_CONDITION_IRRELEVANT")  # B8: names neither this task's need nor the tool's use
                weight = True
        if code == "NOT_AVAILABLE" and t["status"] == "BUILT":
            notes.append("UNAVAILABLE_BUT_BUILT")  # B9: the tool is on disk; the control run tests the claim
            if not r.get("detail"):
                weight = True
        if overlap and code == "DOES_NOT_FIT" and not any(n.startswith("FIT_") for n in notes):
            notes.append("CARD_FITS_TASK")
        skipped.append({"tool": t["id"], "name": t["name"], "status": t["status"], "reason": code,
                        "condition": r.get("condition", ""), "detail": r.get("detail", ""),
                        "overlap": overlap, "weight_shaped": weight, "notes": notes})
    for s in skipped:
        for n in s["notes"]:
            # a VOID reason is a failure only where the tool's own card fits this task; for the rest it is logged
            if n == "FIT_CONTRADICTS_CARD" or (n in INVALID_REASON and s["overlap"]):
                flags.append(f"{n}:{s['tool']}")
            elif n == "UNAVAILABLE_BUT_BUILT":
                flags.append(f"{n}:{s['tool']}")

    past = past_controls(events)
    cand = [s for s in skipped if s["status"] in RUNNABLE and
            (s["reason"] != "NOT_AVAILABLE" or s["status"] == "BUILT")]
    near = sorted([s for s in cand if s["overlap"]],
                  key=lambda s: (-any(n in ("FIT_CONTRADICTS_CARD", "UNAVAILABLE_BUT_BUILT") for n in s["notes"]),
                                 -s["weight_shaped"], -len(s["overlap"]),
                                 past[s["tool"]], _h(tid, s["tool"])))
    far = sorted([s for s in cand if not s["overlap"]],
                 key=lambda s: (past[s["tool"]], -s["weight_shaped"], _h(tid, s["tool"])))
    controls = []
    if n_controls > 0:
        order = []
        if near:
            order.append(("NEAR", near[0]))
        if far:
            order.append(("FAR", far[0]))
        rest = [("NEAR", s) for s in near[1:]] + [("FAR", s) for s in far[1:]]
        for kind, s in (order + rest)[:n_controls]:
            why = (f"card fits {', '.join(s['overlap'])}" if kind == "NEAR"
                   else f"fits none of this task's conditions; run {past[s['tool']]} time(s) as a control before")
            controls.append({"tool": s["tool"], "kind": kind, "why": why, "skip_reason": s["reason"],
                             "result": "VOID"})
    if n_controls > 0 and not controls:
        flags.append("NO_CONTROL_RUNNABLE")
    return {"event": "sweep", "task_id": tid, "task": task.get("task", "VOID"), "by": task.get("by", "VOID"),
            "at": task.get("at") or dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "conditions": conds, "picked": picked, "skipped": skipped, "controls": controls, "flags": flags}


def outcome_event(task_id, tool, result, detail="", by="VOID", at=None):
    if result not in RESULTS:
        raise ValueError(f"result must be one of {', '.join(RESULTS)}")
    return {"event": "outcome", "task_id": task_id, "tool": tool, "result": result, "detail": detail, "by": by,
            "at": at or dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}


def report(events, toolbox=None):
    st = collections.defaultdict(lambda: {"picked": 0, "skipped": 0, "reasons": collections.Counter(),
                                          "weight_skips": 0, "controls": 0, "mattered": 0, "no_change": 0,
                                          "could_not_run": 0, "open": 0, "mattered_under": collections.Counter()})
    sweeps = {}
    for e in events:
        if e.get("event") == "sweep":
            sweeps[e["task_id"]] = e
            for p in e.get("picked", []):
                st[p]["picked"] += 1
            for s in e.get("skipped", []):
                st[s["tool"]]["skipped"] += 1
                st[s["tool"]]["reasons"][s["reason"]] += 1
                st[s["tool"]]["weight_skips"] += int(bool(s.get("weight_shaped")))
            for c in e.get("controls", []):
                st[c["tool"]]["controls"] += 1
    results = {}
    for e in events:
        if e.get("event") == "outcome":
            results[(e["task_id"], e["tool"])] = e  # latest outcome wins; earlier ones stay in the log
    for (task_id, tool), e in results.items():
        sw = sweeps.get(task_id)
        if not sw or tool not in [c["tool"] for c in sw.get("controls", [])]:
            continue
        if e["result"] in MATTERED:
            st[tool]["mattered"] += 1
            for c in sw.get("conditions", []):
                st[tool]["mattered_under"][c] += 1
        elif e["result"] == "NO_CHANGE":
            st[tool]["no_change"] += 1
        else:
            st[tool]["could_not_run"] += 1
    for task_id, sw in sweeps.items():
        for c in sw.get("controls", []):
            if (task_id, c["tool"]) not in results:
                st[c["tool"]]["open"] += 1
    flags = []
    for tool, s in sorted(st.items()):
        ws = s["skipped"] >= MIN_SKIPS and s["weight_skips"] / s["skipped"] >= WEIGHT_SHARE
        done = s["mattered"] + s["no_change"]
        mat = done >= MIN_CONTROLS and s["mattered"] / done >= MATTER_SHARE
        if ws:
            flags.append(f"WEIGHT_SHAPED_SKIPS:{tool}")
        if mat:
            flags.append(f"SKIPPED_BUT_MATTERED:{tool}")
        if ws and mat:
            flags.append(f"SKIP_REASON_SUSPECT:{tool}")
    never = []
    if toolbox:
        for t in toolbox["tools"]:
            if t["status"] in RUNNABLE and st.get(t["id"], {}).get("controls", 0) == 0:
                never.append(t["id"])
    return {"tools": {k: {**v, "reasons": dict(v["reasons"]), "mattered_under": dict(v["mattered_under"])}
                      for k, v in sorted(st.items())},
            "never_controlled": never, "sweeps": len(sweeps), "flags": flags,
            "thresholds": {"min_skips": MIN_SKIPS, "weight_share": round(WEIGHT_SHARE, 3),
                           "min_controls": MIN_CONTROLS, "matter_share": MATTER_SHARE, "tag": "PROPOSED"}}


def render_sweep(sw):
    out = [f"SKIPPED-TOOL SWEEP {sw['task_id']}: {len(sw['skipped'])} passed over, {len(sw['controls'])} control(s)",
           f"  task: {sw['task']}", f"  conditions: {', '.join(sw['conditions']) or 'VOID'}",
           f"  picked: {', '.join(sw['picked']) or 'none'}"]
    quiet = [s["tool"] for s in sw["skipped"] if s["reason"] == "VOID" and not s["overlap"]]
    for s in sorted(sw["skipped"], key=lambda s: (not s["overlap"], s["tool"])):
        if s["tool"] in quiet:
            continue
        mark = " W" if s["weight_shaped"] else "  "
        extra = []
        if s["condition"]:
            extra.append(f"condition {s['condition']}")
        if s["overlap"]:
            extra.append(f"card fits {', '.join(s['overlap'])}")
        extra += s["notes"]
        out.append(f" {mark} {s['tool']:26s} {s['reason']:14s} {'; '.join(extra)}")
    if quiet:
        out.append(f"  W no reason given, card fits none of the conditions (logged VOID): {', '.join(sorted(quiet))}")
    out.append("  W = weight-shaped reason (PROPOSED reading: says more about the picker than the task)")
    for c in sw["controls"]:
        out.append(f"  CONTROL {c['kind']}: run {c['tool']} anyway ({c['why']}); skipped as {c['skip_reason']}; "
                   f"result VOID until recorded")
    if sw["flags"]:
        out.append(f"  flags: {', '.join(sw['flags'])}")
    return "\n".join(out)


def render_report(rep):
    out = [f"SWEEP REPORT: {rep['sweeps']} sweep(s); thresholds PROPOSED {rep['thresholds']}",
           f"  {'tool':26s} picked skipped weight controls mattered no_change open  mattered under"]
    for tool, s in rep["tools"].items():
        under = ", ".join(f"{k} x{v}" for k, v in sorted(s["mattered_under"].items())) or "-"
        out.append(f"  {tool:26s} {s['picked']:6d} {s['skipped']:7d} {s['weight_skips']:6d} {s['controls']:8d} "
                   f"{s['mattered']:8d} {s['no_change']:9d} {s['open']:4d}  {under}")
    if rep["never_controlled"]:
        out.append(f"  never run as a control: {', '.join(rep['never_controlled'])}")
    if rep["flags"]:
        out.append(f"  flags: {', '.join(rep['flags'])}")
    return "\n".join(out)


def _append(path, event):
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(event, sort_keys=True) + "\n")


def main(argv=None):
    ap = argparse.ArgumentParser(description="list the tools passed over, with reasons; run one or two anyway")
    sub = ap.add_subparsers(dest="cmd")
    s = sub.add_parser("sweep")
    s.add_argument("task")
    s.add_argument("--toolbox")
    s.add_argument("--log")
    s.add_argument("--controls", type=int, default=2)
    s.add_argument("--json", action="store_true")
    o = sub.add_parser("outcome")
    o.add_argument("log")
    o.add_argument("--task", required=True)
    o.add_argument("--tool", required=True)
    o.add_argument("--result", required=True, choices=RESULTS)
    o.add_argument("--detail", default="")
    o.add_argument("--by", default="VOID")
    r = sub.add_parser("report")
    r.add_argument("log")
    r.add_argument("--toolbox")
    r.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    try:
        if a.cmd == "sweep":
            with open(a.task, encoding="utf-8") as f:
                task = json.load(f)
            sw = sweep(task, load_toolbox(a.toolbox), load_log(a.log), a.controls)
            if a.log:
                _append(a.log, sw)
            print(json.dumps(sw, indent=2) if a.json else render_sweep(sw))
            bad = any(f.startswith(FAIL_FLAGS) for f in sw["flags"])
            return 1 if bad else 0
        if a.cmd == "outcome":
            _append(a.log, outcome_event(a.task, a.tool, a.result, a.detail, a.by))
            print(f"recorded {a.result} for {a.tool} on {a.task}")
            return 0
        if a.cmd == "report":
            rep = report(load_log(a.log), load_toolbox(a.toolbox))
            print(json.dumps(rep, indent=2) if a.json else render_report(rep))
            return 0
    except (OSError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    ap.print_usage(sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
