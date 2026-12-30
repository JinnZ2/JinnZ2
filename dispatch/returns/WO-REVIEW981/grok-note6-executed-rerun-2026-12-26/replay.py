import sys, json, copy
sys.path.insert(0, ".")
import coupling_checks as cc, promise_load as pl, structural_move as sm, scene_scan as ss, cab_case as cab, vision_sequence as vs, stop_check as sc
def show(k, f):
    try:
        r = f()
    except Exception as e:
        r = f"EXC {type(e).__name__}: {e}"
    print(k, "=>", json.dumps(r, default=str)[:400])
show("split_clusters([], False)", lambda: cc.split_clusters([], False))
show("split_clusters(one fact)", lambda: cc.split_clusters([{"claim":"a","cluster":"x"}], False))
show("encoder_loss([], [])", lambda: cc.encoder_loss([], []))
show("encoder_loss(['a'], [])", lambda: cc.encoder_loss(['a'], []))
show("encoder_loss(['a'], None)", lambda: cc.encoder_loss(['a'], None))
chain=[{"link":"symptom","fix":"f0","fix_level":None},{"link":"mid","fix":None,"fix_level":None},{"link":"root","fix":"f2","fix_level":None}]
show("root_cause([], 0)", lambda: cc.root_cause([], 0))
show("root_cause(chain, -1)", lambda: cc.root_cause(chain, -1))
show("root_cause(chain, 3)", lambda: cc.root_cause(chain, 3))
show("root_cause(chain, True)", lambda: cc.root_cause(chain, True))
show("root_cause(chain, 1.0)", lambda: cc.root_cause(chain, 1.0))
show("root_cause(chain, 0)", lambda: cc.root_cause(chain, 0))
cands=[{"move":"A","level":12,"cost":"high"},{"move":"B","level":10,"cost":"low"},{"move":"C","level":6,"cost":"low"}]
show("rank_moves 12/high,10/low,6/low", lambda: sm.rank_moves(cands))
show("promise_gap([])", lambda: pl.promise_gap([]))
g = ss.gate_scene()
g2 = copy.deepcopy(g)
for c in g2["components"]:
    if c.get("kind")=="gate_leaf":
        c.setdefault("observed", []).append({"what":"vehicle push","value":"VOID","unit":"VOID","channel":"voice","source":"test"})
r = ss.scan(g2)
for comp in r.get("components", r.get("COMPONENTS", [])):
    if comp.get("kind")=="gate_leaf":
        for t in comp["TO_BE_ASSESSED"]:
            print("gate_leaf load:", t["load"], "|", t["status"], "|", t.get("matched_on"))
        print("untied:", comp.get("OBSERVED_NOT_TIED_TO_A_LOAD"))
dup = copy.deepcopy(g)
if len(dup["components"])>1:
    dup["components"][1]["id"] = dup["components"][0]["id"]
show("validate_scene dup id", lambda: ss.validate_scene(dup))
show("validate_scene gate", lambda: ss.validate_scene(g))
show("from_above operator_read", lambda: (cab.from_above_check()["operator_read"][:80], cab.from_above_check().get("operator_read_at")))
a={"date":"2025-01-01","parts":{"p1":{"embedding":[1,0],"lean_deg":2.0},"p2":{"embedding":[0,1],"lean_deg":1.0}}}
b={"date":"2026-01-01","parts":{"p1":{"embedding":[1,0],"lean_deg":3.0},"p3":{"embedding":[1,1],"lean_deg":1.0}}}
show("match_rates p2 earlier only", lambda: vs.match_rates(a,b))
for claim in ["risk of steel fracture", "legal risk of a lawsuit", "risky process", "the process", "law of gravity", "cost of steel", "costs money", "physics law", "due process"]:
    r = sc.check(claim)
    print("check", repr(claim), "=> classes", r["classes"], "| two_meanings", [x["word"] for x in r.get("two_meanings",[])], "| matched", r["matched"])
r = sc.check("risk of steel fracture", physical_constraint={"what":"steel yields","physics":"stress above yield"})
print("check risk + named limit =>", r["classes"], r["physical_limit"].get("status") if isinstance(r["physical_limit"],dict) else r["physical_limit"], [x["word"] for x in r.get("two_meanings",[])])
