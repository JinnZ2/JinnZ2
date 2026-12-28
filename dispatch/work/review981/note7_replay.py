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
