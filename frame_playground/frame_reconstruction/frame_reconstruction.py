#!/usr/bin/env python3
# frame_reconstruction.py -- play tool for AIs: rebuild the writer's frame and the actor's frame,
# check the account against a physical budget, then predict where the era's blind spot turns up
# elsewhere. Scored on whether predictions hold, not on how the answer sounds.
# stdlib only, phone-runnable. CC0. co-authored (owner + Claude, claude-opus-5-5, 2026-12-13).
#
# usage
#   python3 frame_reconstruction.py scenarios/winter_mobility.json        run + report
#   python3 frame_reconstruction.py --template > my_scenario.json         blank scenario, all VOID
#   python3 frame_reconstruction.py scenarios/x.json --json               machine-readable output
import ast, json, math, sys

VOID = "VOID"
TAGS = {"SRC", "SRC-RECALL", "DERIVED", "ASM", "INFERRED", "UNCHECKED", "CONST", "CLAIM"}

# ---------- safe arithmetic (no eval of arbitrary code from a scenario file) ----------
_OK = (ast.Expression, ast.BinOp, ast.UnaryOp, ast.Constant, ast.Name, ast.Load, ast.Call,
       ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Pow, ast.USub, ast.UAdd, ast.Mod)
_FN = {"sqrt": math.sqrt, "min": min, "max": max, "abs": abs, "log": math.log, "pi": math.pi}

def calc(expr, env):
    tree = ast.parse(expr, mode="eval")
    for n in ast.walk(tree):
        if not isinstance(n, _OK):
            raise ValueError(f"not allowed in expr: {type(n).__name__} in {expr!r}")
        if isinstance(n, ast.Call) and not (isinstance(n.func, ast.Name) and n.func.id in _FN):
            raise ValueError(f"function not allowed: {expr!r}")
    return eval(compile(tree, "<expr>", "eval"), {"__builtins__": {}}, {**_FN, **env})

# ---------- VOID accounting ----------
def voids(obj, path=""):
    out = []
    if obj == VOID:
        out.append(path)
    elif isinstance(obj, dict):
        for k, v in obj.items():
            out += voids(v, f"{path}.{k}" if path else k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            out += voids(v, f"{path}[{i}]")
    return out

# ---------- physics ----------
def run_case(sc, case):
    env, rows = {}, []
    for q in sc["physics"]["quantities"]:
        v = q.get("value", VOID)
        if isinstance(v, dict):
            v = v.get(case, VOID)
        if v == VOID and "expr" in q:
            try:
                v = calc(q["expr"], env)
            except NameError as e:
                v = VOID
        if v != VOID:
            env[q["id"]] = v
        rows.append((q["id"], v, q.get("units", VOID), q.get("tag", VOID)))
    res = []
    for r in sc["physics"]["residuals"]:
        try:
            a, p = calc(r["account_expr"], env), calc(r["physics_expr"], env)
            res.append(dict(id=r["id"], account=a, physics=p, residual=a - p, units=r["units"],
                            reading=r["reading"], per=(calc(r["scale_expr"], env) if r.get("scale_expr") else None),
                            per_units=r.get("scale_units")))
        except NameError as e:
            res.append(dict(id=r["id"], account=VOID, physics=VOID, residual=VOID, units=r["units"],
                            reading=r["reading"], per=None, per_units=None, missing=str(e)))
    return env, rows, res

# ---------- integration: welded variables ----------
def split_check(sc, env):
    out = []
    for w in sc.get("welded_variables", []):
        parts = []
        for p in w["split_into"]:
            r = p.get("ratio_ref")
            parts.append((p["name"], p["direction_with_freezing"], env.get(r, VOID) if r else VOID))
        dirs = {d for _, d, _ in parts}
        out.append(dict(term=w["term"], parts=parts, opposite=("down" in dirs and "up" in dirs)))
    return out

# ---------- scoring: predictions held / failed, Brier on tested ones ----------
def score(preds):
    tested = [p for p in preds if p.get("result") in ("held", "failed") and not p.get("post_hoc")]
    held = sum(p["result"] == "held" for p in tested)
    brier = (sum((p["probability"] - (p["result"] == "held")) ** 2 for p in tested) / len(tested)
             if tested else VOID)
    why_open = [p["id"] for p in tested if p["result"] == "failed"
                and VOID in p.get("why_this_domain", {}).values()]
    return dict(n=len(preds), tested=len(tested), held=held, failed=len(tested) - held,
                untested=len(preds) - len(tested),
                post_hoc=[p["id"] for p in preds if p.get("post_hoc")],
                brier=brier, failed_with_why_open=why_open)

# ---------- report ----------
def fmt(v):
    if v == VOID: return VOID
    if isinstance(v, float):
        return f"{v:,.3g}" if abs(v) < 100 else f"{v:,.0f}"
    return f"{v:,}" if isinstance(v, int) else str(v)

def report(sc):
    L = []
    c = sc["source_claim"]
    L += [f"SCENARIO  {sc['id']} · {sc['title']}",
          f"CLAIM     {c['text']}  [{c['tag']}] {c['source']}", ""]
    wf, af = sc["writer_frame"], sc["actor_frame"]
    L.append("FRAMES    field                     writer                         | actor")
    for k in ("standing_where", "unit_counted", "what_counts_as_a_move"):
        L.append(f"          {k:25s} {str(wf.get(k, VOID))[:30]:30s} | {str(af.get(k, VOID))[:44]}")
    seen = wf.get("observable_from_writer_position", [])
    n_un = sum(1 for s in seen if s["seen_by_writer"] == "N")
    L.append(f"          actor activities unseen from writer position: {n_un} of {len(seen)}")
    for s in seen:
        L.append(f"            {s['seen_by_writer']:4s} {s['activity']}")
    L += ["", "ERA ASSUMPTIONS (writer frame)"]
    for e in wf.get("era_assumptions", []):
        L.append(f"  {e['id']:4s} {e['text']}")
    cases = sc["physics"].get("cases", ["base"])
    allres = {}
    for case in cases:
        env, rows, res = run_case(sc, case)
        allres[case] = (env, res)
    L += ["", "PHYSICS   " + "  ".join(f"{c:>12s}" for c in cases) + "  units / tag"]
    envs = [allres[c][0] for c in cases]
    for q in sc["physics"]["quantities"]:
        if q.get("show", True):
            vals = "  ".join(f"{fmt(e.get(q['id'], VOID)):>12s}" for e in envs)
            L.append(f"  {q['id'][:22]:22s}{vals}  {q.get('units', VOID)} [{q.get('tag', VOID)}]")
    L += ["", "RESIDUAL  = account minus physics-favoured pattern, per reading of the actor frame"]
    for i, r in enumerate(sc["physics"]["residuals"]):
        parts = []
        for case in cases:
            x = allres[case][1][i]
            per = f" ({fmt(x['per'])} {x['per_units']})" if x["per"] not in (None, VOID) else ""
            parts.append(f"{case}: {fmt(x['residual'])}{per}")
        L.append(f"  {r['id']:4s} {r['units']:10s} " + " | ".join(parts))
        L.append(f"       reading: {r['reading']}")
    L += ["", "INTEGRATION  welded variable -> split parts (direction as ground freezes)"]
    per_case = {c: split_check(sc, allres[c][0]) for c in cases}
    for i, s in enumerate(per_case[cases[0]]):
        L.append(f"  '{s['term']}'  parts move opposite: {'YES' if s['opposite'] else 'NO'}")
        for j, (name, d, _) in enumerate(s["parts"]):
            r = ", ".join(f"{c} {fmt(per_case[c][i]['parts'][j][2])}" for c in cases)
            L.append(f"     {d:5s} {name}  (winter/summer: {r})")
    L += ["", "MARKERS   (archaeological; discriminate the readings; test VOID until run)"]
    for m in sc.get("markers", []):
        L.append(f"  {m['id']:4s} {m['marker']}")
        for k, v in m["expected"].items():
            L.append(f"       if {k}: {v}")
        L.append(f"       test: {m['test_method']}  result: {m.get('result', VOID)}")
    L += ["", "CARRY-OVER PREDICTIONS  (era blind spot -> other domains)"]
    for p in sc.get("predictions", []):
        ph = "  POST-HOC (not scored)" if p.get("post_hoc") else ""
        L.append(f"  {p['id']:4s} p={p['probability']:.2f} [{','.join(p['era_assumptions'])}] {p['domain']}{ph}")
        L.append(f"       predicts: {p['prediction']}")
        L.append(f"       test: {p['test']}  result: {p.get('result', VOID)}")
    s = score(sc.get("predictions", []))
    L += ["", f"SCORE     predictions {s['n']} · tested {s['tested']} · held {s['held']} · failed {s['failed']}"
              f" · untested {s['untested']} · Brier {fmt(s['brier'])} · post-hoc excluded {s['post_hoc']}"]
    if s["failed_with_why_open"]:
        L.append(f"          failed, 'why this domain' still VOID: {s['failed_with_why_open']}")
    v = voids(sc)
    L += [f"VOID      {len(v)} fields open (kept, not dropped)"]
    for p in v[:40]:
        L.append(f"          {p}")
    if len(v) > 40: L.append(f"          ... {len(v) - 40} more")
    return "\n".join(L), allres, s, v

TEMPLATE = {
  "id": VOID, "title": VOID, "license": "CC0", "provenance": VOID,
  "source_claim": {"text": VOID, "value": VOID, "units": VOID, "tag": VOID, "source": VOID},
  "writer_frame": {"who": VOID, "when": VOID, "standing_where": VOID, "paid_by": VOID,
                   "unit_counted": VOID, "what_counts_as_a_move": VOID, "language_layers": VOID,
                   "era_assumptions": [{"id": "E1", "text": VOID, "source": VOID}],
                   "observable_from_writer_position": [{"activity": VOID, "seen_by_writer": VOID}]},
  "actor_frame": {"who": VOID, "standing_where": VOID, "goal": VOID, "constraints": VOID,
                  "unit_counted": VOID, "what_counts_as_a_move": VOID, "source": VOID},
  "welded_variables": [{"term": VOID, "split_into": [
      {"name": VOID, "direction_with_freezing": VOID, "ratio_ref": VOID}]}],
  "physics": {"cases": ["lo", "hi"],
              "quantities": [{"id": "x", "value": VOID, "units": VOID, "tag": VOID, "source": VOID}],
              "residuals": [{"id": "R1", "account_expr": VOID, "physics_expr": VOID, "units": VOID,
                             "reading": VOID}]},
  "markers": [{"id": "M1", "marker": VOID, "expected": {"reading A": VOID, "reading B": VOID},
               "test_method": VOID, "source": VOID, "result": VOID}],
  "predictions": [{"id": "P1", "domain": VOID, "era_assumptions": ["E1"], "prediction": VOID,
                   "probability": 0.5, "test": VOID, "test_status": VOID, "observed": VOID,
                   "result": VOID, "post_hoc": False,
                   "why_this_domain": {"more_detailed": VOID, "more_curious": VOID,
                                       "more_clerical": VOID, "other": VOID}}]
}

if __name__ == "__main__":
    a = sys.argv[1:]
    if "--template" in a:
        print(json.dumps(TEMPLATE, indent=2)); sys.exit()
    if not a:
        print(__doc__ or "usage: frame_reconstruction.py scenario.json [--json]"); sys.exit(1)
    sc = json.load(open(a[0], encoding="utf-8"))
    bad = [q["id"] for q in sc["physics"]["quantities"] if q.get("tag", VOID) not in TAGS | {VOID}]
    if bad: print("WARNING unknown tags on:", bad)
    text, allres, s, v = report(sc)
    if "--json" in a:
        print(json.dumps({"residuals": {k: r for k, (e, r) in allres.items()}, "score": s, "void": v},
                         indent=2, default=str))
    else:
        print(text)
