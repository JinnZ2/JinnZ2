#!/usr/bin/env python3
"""Rerun of the break attempts described in the executed NOTE-6 returns.
Written 2026-12-26 for the filing package. This is not the original script.
Each sentence is the only observation on the named component, so the status
comes from that sentence. Existing observations on the worked gate scene are cleared
on the component under test.
"""
import copy
import json
import math
import sys

sys.path.insert(0, ".")
import coupling_checks as cc
import promise_load as pl
import scene_scan as ss
import stop_check as sc
import vision_sequence as vs


def show(k, f):
    try:
        r = f()
    except Exception as e:
        r = f"EXC {type(e).__name__}: {e}"
    print(k, "=>", json.dumps(r, default=str))


def scan_sentence(kind, observation):
    g = copy.deepcopy(ss.gate_scene())
    placed = False
    for c in g["components"]:
        if c.get("kind") == kind and not placed:
            c["observed"] = [observation] if isinstance(observation, dict) else [
                {"what": observation, "value": "VOID", "unit": "VOID", "channel": "voice", "source": "rerun"}
            ]
            placed = True
    if not placed:
        raise SystemExit(f"no component of kind {kind}")
    r = ss.scan(g)
    rows = []
    for comp in r.get("components", []):
        if comp.get("kind") != kind:
            continue
        for t in comp["TO_BE_ASSESSED"]:
            interesting = t.get("status") != "not observed" or t.get("matched_on") or t.get("candidates") or t.get("observed_by")
            if interesting:
                rows.append({
                    "id": comp.get("id"),
                    "load": t.get("load"),
                    "status": t.get("status"),
                    "matched_on": t.get("matched_on"),
                    "candidates": t.get("candidates"),
                    "observed_by": t.get("observed_by"),
                })
        rows.append({"id": comp.get("id"), "untied": comp.get("OBSERVED_NOT_TIED_TO_A_LOAD")})
    return rows


print("=== edge guards ===")
show("split_clusters(None)", lambda: cc.split_clusters(None, False))
show("split_clusters(one fact)", lambda: cc.split_clusters([{"claim": "a", "cluster": "x"}], False))
show("encoder_loss(None, ['a'])", lambda: cc.encoder_loss(None, ["a"]))
show("encoder_loss(['a'], None)", lambda: cc.encoder_loss(["a"], None))
show("encoder_loss(['a'], [])", lambda: cc.encoder_loss(["a"], []))
chain = [
    {"link": "symptom", "fix": "f0", "fix_level": None},
    {"link": "mid", "fix": None, "fix_level": None},
    {"link": "root", "fix": "f2", "fix_level": None},
]
show("root_cause(chain, 3)", lambda: cc.root_cause(chain, 3))
show("root_cause(chain, True)", lambda: cc.root_cause(chain, True))
show("root_cause(chain, 1.0)", lambda: cc.root_cause(chain, 1.0))
show("root_cause(chain, 0)", lambda: cc.root_cause(chain, 0))

print("=== scanner sentences ===")
cases = [
    ("gate_leaf", "at the moment nothing is wrong"),
    ("post", "at the moment nothing is wrong"),
    ("gate_leaf", "she pushed back on the idea"),
    ("clasp", "she pushed back on the idea"),
    ("post", "heavy frost on the post"),
    ("gate_leaf", "cycle path nearby"),
    ("gate_leaf", "mass production"),
    ("gate_leaf", "no vehicle damage seen"),
    ("gate_leaf", "vehicle push"),
    ("gate_leaf", "vehicle paint temperature"),
    ("gate_leaf", "truck impact force"),
    ("post", "truck impact force"),
    ("gate_leaf", {"what": "gravity", "load": "wind on the leaf area"}),
    ("gate_leaf", {"what": "vehicle push", "load": "livestock or vehicle push"}),
]
for kind, obs in cases:
    print("SCAN", kind, repr(obs), "=>", json.dumps(scan_sentence(kind, obs), default=str))

print("=== promise_gap bad numbers ===")
for label, val in [("10**400", 10 ** 400), ("nan", float("nan")), ("inf", float("inf")), ("True", True)]:
    show(
        f"promise_gap delivered_fraction {label}",
        lambda val=val: pl.promise_gap([
            {"promise": "a", "backed_by_structure": False, "delivered_fraction": val, "outlet": "x"}
        ]),
    )

print("=== match_rates order ===")
a = {"date": "2026-01-01", "parts": {"p1": {"embedding": [1, 0], "lean_deg": 2.0}}}
b = {"date": "2025-01-01", "parts": {"p1": {"embedding": [1, 0], "lean_deg": 3.0}}}
show("match_rates b dated before a", lambda: vs.match_rates(a, b))
a2 = {"parts": {"p1": {"embedding": [1, 0], "lean_deg": 2.0}}}
b2 = {"parts": {"p1": {"embedding": [1, 0], "lean_deg": 3.0}}}
show("match_rates missing date key", lambda: vs.match_rates(a2, b2))

print("=== floor rounding ===")
show(
    "promise_gap unknown beside known gap about 0.4996",
    lambda: pl.promise_gap([
        {"promise": "a", "backed_by_structure": False, "delivered_fraction": None, "outlet": "x"},
        {"promise": "c", "backed_by_structure": False, "delivered_fraction": 0.5004, "outlet": "x"},
    ]),
)

print("=== stop_check sentences ===")
claims = [
    "process heat melts the seal",
    "processing plant",
    "the laws of thermodynamics",
    "cost in energy",
    "the share of load",
    "information about cracks",
    "records show cracking",
    "budget of energy",
    "classified cracks",
    "responsible for the load",
    "state law requires a permit",
    "approval process paperwork",
    "risk of steel fracture",
]
for claim in claims:
    r = sc.check(claim)
    print(
        "check", repr(claim),
        "=> classes", r["classes"],
        "| two_meanings", [x["word"] for x in r.get("two_meanings", [])],
        "| matched", r["matched"],
    )
r = sc.check("risk of steel fracture", physical_constraint={"what": "steel yields", "physics": "stress above yield"})
plim = r.get("physical_limit")
print(
    "check risk + named limit => classes", r["classes"],
    "| physical_limit.verdict", plim.get("verdict") if isinstance(plim, dict) else plim,
    "| two_meanings", [x["word"] for x in r.get("two_meanings", [])],
)
