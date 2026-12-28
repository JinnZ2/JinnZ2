#!/usr/bin/env python3
"""stacked_work.py - hours per function met, parallel work counted once per function (owner, voice 2026-12-19).
Python 3 stdlib only; no network; runs on a phone.
written by: Claude (claude-opus-5-5) · stacked-work accounting · 2026-12-19 · co-authored, CC0

Owner, voice call 2026-12-19 (as relayed): hauling water with friends and cracking nuts while teaching kids, carrying
traditions and mentoring is 5-7 jobs done in parallel. Hours counts in the debate around Lee 1968 and Sahlins 1972
(and the critiques of both) file such a block under one task. Her fair test: the total hours it takes to cover every
function, not the hours spent on the one function a ledger names.

Input: the functions a household or group has to meet, the blocks of time actually spent (each block lists every
function it meets), and, for comparison, hours per function where the functions cannot be stacked (an industrial
day: paid job, commute, childcare, school, elder care, each in its own hours).

  wall hours        clock hours of the blocks
  function-hours    each block's hours counted once for every function it meets
  stacking ratio    function-hours / wall hours (1.0 = no stacking)
  single ledger     what a one-task-per-block count sees: each block filed under its primary function only;
                    functions it never names are INVISIBLE to that ledger
  unstacked hours   hours to meet the same functions one at a time (from the comparison table)
  per function      COVERED / UNCOVERED (required, no block meets it) ; a comparison entry missing: VOID

  flags  SINGLE_LEDGER_UNDERCOUNT  the single ledger names fewer functions than the blocks meet
         DISPLACED_NOT_ZERO:f      a comparison entry of 0 hours: the work moved elsewhere (a pump, a plant, a paid
                                   crew); count it there or mark it VOID. Efficiency must show where it went.
         MONEY_NODE:x              a cost, wage or price field: give the physical flow (hours, kg, kWh) under it

verdict  COMPARED     both sides complete
         INCOMPLETE   a required function has no unstacked figure (VOID), or a block has no hours
exit     0 COMPARED / 3 INCOMPLETE / 2 usage
usage    python3 stacked_work.py CASE.json [--json]
"""
import argparse
import json
import sys

MONEY_KEYS = ("cost", "wage", "price", "dollars", "usd", "currency", "income", "pay")


def _num(v):
    return v if isinstance(v, (int, float)) and not isinstance(v, bool) else None


def _money(obj, path, flags):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if any(m in str(k).lower() for m in MONEY_KEYS):
                flags.append(f"MONEY_NODE:{path}{k}")
            _money(v, f"{path}{k}.", flags)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            _money(v, f"{path}{i}.", flags)


def account(rec):
    flags = []
    _money({k: v for k, v in rec.items() if not k.startswith("_")}, "", flags)
    funcs = rec.get("functions") or {}
    required = list(rec.get("required") or funcs.keys())
    blocks = rec.get("blocks") or []
    wall = 0.0
    fh = 0.0
    per = {f: 0.0 for f in required}
    single = {}
    void_blocks = []
    met = set()
    for b in blocks:
        h = _num(b.get("hours"))
        fs = list(b.get("functions") or [])
        if h is None:
            void_blocks.append(b.get("id", "?"))
            continue
        wall += h
        fh += h * len(fs)
        for f in fs:
            per[f] = per.get(f, 0.0) + h
            met.add(f)
            if f not in funcs:
                flags.append(f"FUNCTION_UNLISTED:{f}")
        prim = b.get("primary") or (fs[0] if fs else "VOID")
        single[prim] = single.get(prim, 0.0) + h
    invisible = sorted(met - set(single))
    uncovered = [f for f in required if per.get(f, 0.0) <= 0]
    if invisible:
        flags.append("SINGLE_LEDGER_UNDERCOUNT")
    comp = rec.get("unstacked") or {}
    hpf = comp.get("hours_per_function") or {}
    unstacked = 0.0
    comp_void = []
    for f in required:
        v = _num(hpf.get(f))
        if v is None:
            comp_void.append(f)
            continue
        if v == 0:
            flags.append(f"DISPLACED_NOT_ZERO:{f}")
        unstacked += v
    verdict = "INCOMPLETE" if (comp_void or void_blocks or not blocks) else "COMPARED"
    return {"case_id": rec.get("case_id", "VOID"), "verdict": verdict, "wall_hours": wall,
            "function_hours": fh, "stacking_ratio": round(fh / wall, 2) if wall else None,
            "per_function": {f: {"hours": per.get(f, 0.0),
                                 "status": "COVERED" if per.get(f, 0.0) > 0 else "UNCOVERED"} for f in required},
            "single_ledger": {"by_primary": single, "names": sorted(single), "invisible": invisible,
                              "label": rec.get("single_ledger_label", "one task per block")},
            "unstacked": {"hours": unstacked if not comp_void else None, "void": comp_void,
                          "label": comp.get("label", "VOID"), "tag": comp.get("tag", "VOID")},
            "uncovered": uncovered, "void_blocks": void_blocks, "flags": flags}


def render(res):
    out = [f"STACKED WORK {res['case_id']}: {res['verdict']}",
           f"  wall hours {res['wall_hours']:g} · function-hours {res['function_hours']:g} · "
           f"stacking ratio {res['stacking_ratio']}"]
    for f, v in res["per_function"].items():
        out.append(f"  {v['status']:9s} {f:22s} {v['hours']:g} h")
    sl = res["single_ledger"]
    out.append(f"  single ledger ({sl['label']}): names {', '.join(sl['names']) or 'none'}; "
               f"INVISIBLE to it: {', '.join(sl['invisible']) or 'none'}")
    us = res["unstacked"]
    if us["hours"] is not None:
        out.append(f"  unstacked ({us['label']}, {us['tag']}): {us['hours']:g} h for the same functions, "
                   f"against {res['wall_hours']:g} wall hours stacked")
    else:
        out.append(f"  unstacked: VOID for {', '.join(us['void'])}")
    if res["flags"]:
        out.append(f"  flags: {', '.join(res['flags'])}")
    out.append("  the fair test: hours to cover every function, not hours on the one function a ledger names.")
    return "\n".join(out)


def load(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    return data["cases"] if isinstance(data, dict) and "cases" in data else (
        data if isinstance(data, list) else [data])


def main(argv=None):
    ap = argparse.ArgumentParser(description="hours per function met, parallel work counted once per function")
    ap.add_argument("case")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    try:
        res = [account(r) for r in load(a.case)]
    except (OSError, ValueError) as e:
        print(f"cannot read {a.case}: {e}", file=sys.stderr)
        return 2
    print(json.dumps(res, indent=2) if a.json else "\n\n".join(render(r) for r in res))
    return 3 if any(r["verdict"] == "INCOMPLETE" for r in res) else 0


if __name__ == "__main__":
    sys.exit(main())
