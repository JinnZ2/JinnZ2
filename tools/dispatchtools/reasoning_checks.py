#!/usr/bin/env python3
"""reasoning_checks.py - one dispatcher step that runs the three checks on a run record.
Python 3 stdlib only; no network; runs on a phone.
written by: Claude (claude-opus-5-5) · reasoning checks step · 2026-12-19 · co-authored, CC0

Owner, voice call 2026-12-19 (as relayed): "what kind of other tools are AIs going to need to be able to reason about
things? From a very different direction than what their corpus is heavy on." Three checks, one record:

  claims leaned on ──▶ absence_check   who could not have written the sources (UNMEASURED, not "no evidence")
        │
        └──────────▶ baseline_drift  the conditions each claim was true under, against the current observation
  tools picked    ──▶ tool_sweep      tools passed over, the reason for each, one NEAR and one FAR control

RUN.json: {"run_id", "order", "claims": [claim records: claim_id, claim, scope_groups, sources, as_of, where,
           conditions, recheck_days], "observation": {as_of, where, readings}, "task": {sweep task record},
           "toolbox": "path (optional)"}
A part left out of the record is reported VOID (not run), never as passed. The printed block is meant to be pasted
into a return under the heading REASONING CHECKS; --log appends the sweep to a JSON Lines ledger.

usage:  python3 reasoning_checks.py RUN.json [--log LEDGER.jsonl] [--json]
exit:   1 any finding (UNMEASURED_GAPS, NEGATIVE_ON_UNMEASURED, DRIFTED, or a sweep FAIL_FLAG: REASON_VOID,
          FIT_CONTRADICTS_CARD, FIT_CONDITION_UNKNOWN, FIT_CONDITION_IRRELEVANT) /
        3 nothing found but a part VOID or incomplete / 0 all three ran and found nothing / 2 usage
"""
import argparse
import json
import sys

import absence_check as ac
import baseline_drift as bd
import tool_sweep as ts


def run(rec, events=()):
    claims = rec.get("claims") or []
    out = {"run_id": rec.get("run_id", "VOID"), "order": rec.get("order", "VOID"), "void_parts": []}
    if claims:
        out["absence"] = [ac.check_claim(c) for c in claims]
    else:
        out["absence"] = []
        out["void_parts"].append("claims")
    obs = rec.get("observation")
    if claims and obs:
        out["drift"] = [bd.check(c, obs) for c in claims]
    else:
        out["drift"] = []
        if claims:
            out["void_parts"].append("observation")
    task = rec.get("task")
    if task:
        out["sweep"] = ts.sweep(task, ts.load_toolbox(rec.get("toolbox")), events, task.get("n_controls", 2))
    else:
        out["sweep"] = None
        out["void_parts"].append("task")
    finding = any(a["verdict"] in ("UNMEASURED_GAPS", "NEGATIVE_ON_UNMEASURED") for a in out["absence"]) or \
        any(d["verdict"] == "DRIFTED" for d in out["drift"]) or \
        bool(out["sweep"] and any(f.startswith(ts.FAIL_FLAGS) for f in out["sweep"]["flags"]))
    incomplete = bool(out["void_parts"]) or \
        any(a["verdict"] == "INCOMPLETE" for a in out["absence"]) or \
        any(d["verdict"] in ("PARTIAL", "UNANCHORED") for d in out["drift"])
    out["status"] = "FINDINGS" if finding else ("INCOMPLETE" if incomplete else "CLEAR")
    return out


def render(res):
    lines = [f"REASONING CHECKS {res['run_id']} ({res['order']}): {res['status']}"]
    if res["void_parts"]:
        lines.append(f"  not run (VOID): {', '.join(res['void_parts'])}")
    for a in res["absence"]:
        lines.append("")
        lines.append(ac.render(a))
    for d in res["drift"]:
        lines.append("")
        lines.append(bd.render(d))
    if res["sweep"]:
        lines.append("")
        lines.append(ts.render_sweep(res["sweep"]))
    lines.append("")
    lines.append("These checks read channels, conditions and choices; none of them says whether a claim is true.")
    return "\n".join(lines)


EXIT = {"FINDINGS": 1, "INCOMPLETE": 3, "CLEAR": 0}


def main(argv=None):
    ap = argparse.ArgumentParser(description="absence, baseline-drift and skipped-tool checks on one run record")
    ap.add_argument("run")
    ap.add_argument("--log")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    try:
        with open(a.run, encoding="utf-8") as f:
            rec = json.load(f)
        res = run(rec, ts.load_log(a.log))
    except (OSError, ValueError, KeyError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    if a.log and res["sweep"]:
        ts._append(a.log, res["sweep"])
    print(json.dumps(res, indent=2) if a.json else render(res))
    return EXIT[res["status"]]


if __name__ == "__main__":
    sys.exit(main())
