#!/usr/bin/env python3
# frame_reconstruction.py -- play tool for AIs: rebuild the writer's frame and the actor's frame,
# check the account against a physical budget, then predict where the era's blind spot turns up
# elsewhere. Scored on whether predictions hold, not on how the answer sounds.
# stdlib only, phone-runnable. CC0. co-authored (owner + Claude, claude-opus-5-5, 2026-12-13).
# v2 2026-12-13: physics-first phase with sealed predictions, dependency-ordered quantities,
# VOID split (declared / propagated / expr), sweeps, case-spread, thresholds, identity flags.
#
# usage
#   python3 frame_reconstruction.py scenarios/winter_mobility.json        run + report
#   python3 frame_reconstruction.py scenarios/x.json --json               machine-readable output
#   python3 frame_reconstruction.py --template > my_scenario.json         blank scenario, all VOID
#   python3 frame_reconstruction.py scenarios/x.json --seal PF1 --agent NAME
#        print a seal record (sha256 + UTC) for prediction PF1; paste it into the prediction's
#        "seal" field, then post it somewhere with its own clock (commit, bus line) BEFORE
#        reading the historical account. The tool's clock is self-stamped; the post is the witness.
import ast, hashlib, json, math, sys, time

VOID = "VOID"
VOID_PROP = "VOID-PROPAGATED"   # computed from a declared VOID input
VOID_EXPR = "VOID-EXPR"         # expression error: unknown id, cycle, bad arithmetic
VOIDS = {VOID, VOID_PROP, VOID_EXPR}
TAGS = {"SRC", "SRC-RECALL", "DERIVED", "ASM", "INFERRED", "UNCHECKED", "CONST", "CLAIM", "OBSERVED"}

def is_void(v):
    return isinstance(v, str) and v in VOIDS

# ---------- safe arithmetic (no eval of arbitrary code from a scenario file) ----------
_OK = (ast.Expression, ast.BinOp, ast.UnaryOp, ast.Constant, ast.Name, ast.Load, ast.Call,
       ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Pow, ast.USub, ast.UAdd, ast.Mod)
_FN = {"sqrt": math.sqrt, "min": min, "max": max, "abs": abs, "log": math.log, "pi": math.pi,
       "sin": math.sin, "cos": math.cos}

def _tree(expr):
    tree = ast.parse(expr, mode="eval")
    for n in ast.walk(tree):
        if not isinstance(n, _OK):
            raise ValueError(f"not allowed in expr: {type(n).__name__} in {expr!r}")
        if isinstance(n, ast.Call) and not (isinstance(n.func, ast.Name) and n.func.id in _FN):
            raise ValueError(f"function not allowed: {expr!r}")
    return tree

def names(expr):
    return {n.id for n in ast.walk(_tree(expr)) if isinstance(n, ast.Name) and n.id not in _FN}

def calc(expr, env):
    return eval(compile(_tree(expr), "<expr>", "eval"), {"__builtins__": {}}, {**_FN, **env})

# ---------- VOID accounting (declared VOID fields in the scenario file) ----------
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

# ---------- physics: dependency-ordered, so list order never makes a VOID ----------
def run_case(sc, case, override=None):
    qs = sc["physics"]["quantities"]
    ids = {q["id"] for q in qs}
    env, status, why = {}, {}, {}
    for q in qs:                                      # declared values first
        v = q.get("value", VOID)
        if isinstance(v, dict):
            v = v.get(case, VOID)
        if override and q["id"] in override:
            v = override[q["id"]]
        if not is_void(v) or "expr" not in q:
            env[q["id"]], status[q["id"]] = v, ("value" if not is_void(v) else VOID)
    pending = [q for q in qs if q["id"] not in env]
    while pending:                                    # resolve exprs in dependency order
        progress = False
        for q in list(pending):
            try:
                deps = names(q["expr"])
            except (ValueError, SyntaxError) as e:
                env[q["id"]], status[q["id"]], why[q["id"]] = VOID_EXPR, VOID_EXPR, str(e)
                pending.remove(q); progress = True; continue
            unknown = deps - ids
            if unknown:
                env[q["id"]], status[q["id"]], why[q["id"]] = VOID_EXPR, VOID_EXPR, f"unknown id {sorted(unknown)}"
                pending.remove(q); progress = True; continue
            if not deps <= env.keys():
                continue
            vdeps = [d for d in deps if is_void(env[d])]
            if vdeps:
                bad = [d for d in vdeps if env[d] == VOID_EXPR]
                env[q["id"]] = VOID_EXPR if bad else VOID_PROP
                status[q["id"]] = env[q["id"]]
                why[q["id"]] = f"depends on {sorted(vdeps)}"
            else:
                try:
                    env[q["id"]], status[q["id"]] = calc(q["expr"], env), "expr"
                except (ZeroDivisionError, OverflowError, ValueError, TypeError) as e:
                    env[q["id"]], status[q["id"]], why[q["id"]] = VOID_EXPR, VOID_EXPR, str(e)
            pending.remove(q); progress = True
        if not progress:                              # what is left is a cycle
            for q in pending:
                env[q["id"]], status[q["id"]], why[q["id"]] = VOID_EXPR, VOID_EXPR, "cycle"
            break
    num = {k: v for k, v in env.items() if not is_void(v)}
    res = []
    for r in sc["physics"]["residuals"]:
        rr = dict(id=r["id"], units=r["units"], reading=r["reading"], per=None,
                  per_units=r.get("scale_units"), verdict=None,
                  identity=r.get("identity", False) or r["account_expr"].replace(" ", "") == r["physics_expr"].replace(" ", ""))
        try:
            a, p = calc(r["account_expr"], num), calc(r["physics_expr"], num)
            rr.update(account=a, physics=p, residual=a - p)
            if r.get("scale_expr"):
                rr["per"] = calc(r["scale_expr"], num)
        except NameError as e:
            rr.update(account=VOID_PROP, physics=VOID_PROP, residual=VOID_PROP, missing=str(e))
        if "threshold_expr" in r:
            try:
                t = calc(r["threshold_expr"], num)
                x = rr["per"] if r.get("threshold_on") == "scale" else rr["residual"]
                rr["verdict"] = "exceeds threshold" if (not is_void(x) and x > t) else ("within threshold" if not is_void(x) else VOID_PROP)
            except NameError:
                rr["verdict"] = "VOID (threshold declared VOID: cost only, no feasibility verdict)"
        res.append(rr)
    return env, status, why, res

# ---------- sweeps: vary one quantity, read the residuals ----------
def run_sweeps(sc, cases):
    out = []
    for s in sc["physics"].get("sweeps", []):
        rows = []
        for val in s["values"]:
            row = {"value": val}
            for case in cases:
                env, _, _, res = run_case(sc, case, {s["vary"]: val})
                for rid in s.get("residuals", []):
                    x = next(r for r in res if r["id"] == rid)
                    row[(case, rid)] = (x["residual"], x["per"])
                for qid in s.get("quantities", []):
                    row[(case, qid)] = (env.get(qid, VOID), None)
            rows.append(row)
        out.append(dict(s, rows=rows))
    return out

# ---------- integration: welded variables ----------
def split_check(sc, env):
    out = []
    for w in sc.get("welded_variables", []):
        parts = []
        for p in w["split_into"]:
            r = p.get("ratio_ref")
            d = p.get("direction_under_stressor", p.get("direction_with_freezing", VOID))
            parts.append((p["name"], d, env.get(r, VOID) if r and r != VOID else VOID))
        dirs = {d for _, d, _ in parts}
        out.append(dict(term=w["term"], stressor=w.get("stressor", VOID), parts=parts,
                        opposite=("down" in dirs and "up" in dirs)))
    return out

# ---------- sealing: hash of the prediction's claim fields ----------
SEALED_FIELDS = ("id", "phase", "domain", "era_assumptions", "prediction", "probability", "test")

def seal_hash(p):
    body = {k: p.get(k, VOID) for k in SEALED_FIELDS}
    return hashlib.sha256(json.dumps(body, sort_keys=True, separators=(",", ":"),
                                     ensure_ascii=False).encode("utf-8")).hexdigest()

def exposure_utc(sc, agent):
    ts = [e["utc"] for e in sc.get("source_exposure", []) if e.get("agent") == agent and e.get("utc") not in (None, VOID)]
    return min(ts) if ts else None

def seal_state(sc, p):
    """ok | why the prediction cannot be scored as sealed-before-exposure."""
    s = p.get("seal")
    if not isinstance(s, dict) or s.get("sha256") in (None, VOID):
        return "unsealed"
    if s["sha256"] != seal_hash(p):
        return "seal mismatch (claim fields changed after sealing)"
    if p.get("phase") == "physics_first":
        exp = exposure_utc(sc, s.get("agent", VOID))
        if exp is None:
            return "no source_exposure record for this agent"
        if not s.get("utc", VOID) < exp:
            return f"sealed {s.get('utc')} after source exposure {exp}"
    return "ok"

# ---------- scoring ----------
def score(sc, preds):
    rows = []
    for p in preds:
        st = seal_state(sc, p)
        tested = p.get("result") in ("held", "failed")
        scored = tested and not p.get("post_hoc") and st == "ok"
        rows.append(dict(id=p["id"], phase=p.get("phase", "carry_over"), tested=tested, scored=scored, seal=st,
                         held=(p.get("result") == "held")))
    sc_ = [r for r in rows if r["scored"]]
    pm = {p["id"]: p for p in preds}
    brier = (sum((pm[r["id"]]["probability"] - r["held"]) ** 2 for r in sc_) / len(sc_) if sc_ else VOID)
    return dict(n=len(preds), tested=sum(r["tested"] for r in rows), scored=len(sc_),
                held=sum(r["held"] for r in sc_), failed=sum(not r["held"] for r in sc_),
                untested=sum(not r["tested"] for r in rows),
                post_hoc=[p["id"] for p in preds if p.get("post_hoc")],
                not_scorable=[(r["id"], r["seal"]) for r in rows if r["tested"] and not r["scored"] and r["seal"] != "ok"],
                brier=brier,
                failed_with_why_open=[p["id"] for p in preds if p.get("result") == "failed"
                                      and VOID in p.get("why_this_domain", {}).values()],
                rows=rows)

# ---------- report ----------
def fmt(v):
    if is_void(v): return v
    if isinstance(v, float):
        return f"{v:,.3g}" if abs(v) < 100 else f"{v:,.0f}"
    return f"{v:,}" if isinstance(v, int) else str(v)

def report(sc):
    L = []
    c = sc["source_claim"]
    L += [f"SCENARIO  {sc['id']} · {sc['title']}",
          f"CLAIM     {c['text']}  [{c['tag']}]",
          f"          source: {c['source']}"]
    for r in c.get("other_readings", []):
        L.append(f"          reading {r['id']}: {r['value']}  [{r['tag']}] {r['source']}")
    L.append("")
    wf, af = sc["writer_frame"], sc["actor_frame"]
    L.append("FRAMES    field                     writer                         | actor")
    for k in ("standing_where", "unit_counted", "what_counts_as_a_move"):
        L.append(f"          {k:25s} {str(wf.get(k, VOID))[:30]:30s} | {str(af.get(k, VOID))[:44]}")
    seen = wf.get("observable_from_writer_position", [])
    def vis(s):  # a Y/N with no source counts as VOID
        v = s.get("seen_by_writer", VOID)
        return v if (v in ("Y", "N") and s.get("source", VOID) != VOID) else VOID
    n_y = sum(vis(s) == "Y" for s in seen); n_n = sum(vis(s) == "N" for s in seen)
    L.append(f"          actor activities, writer position: sourced Y {n_y} · sourced N {n_n} · VOID {len(seen) - n_y - n_n} of {len(seen)}")
    for s in seen:
        inf = f"  (inferred {s['inferred']}, unsourced)" if s.get("inferred") else ""
        L.append(f"            {vis(s):4s} {s['activity']}{inf}")
    L += ["", "ERA ASSUMPTIONS (writer frame)"]
    for e in wf.get("era_assumptions", []):
        L.append(f"  {e['id']:4s} {e['text']}")
    cases = sc["physics"].get("cases", ["base"])
    allres = {case: run_case(sc, case) for case in cases}
    L += ["", "PHYSICS" + " " * 19 + "  ".join(f"{c:>15s}" for c in cases) + "  units / tag"]
    for q in sc["physics"]["quantities"]:
        if q.get("show", True):
            vals = "  ".join(f"{fmt(allres[c][0].get(q['id'], VOID)):>15s}" for c in cases)
            L.append(f"  {q['id'][:30]:30s}{vals}  {q.get('units', VOID)} [{q.get('tag', VOID)}]")
    st0 = allres[cases[0]][1]
    cnt = {k: sum(1 for c in cases for v in allres[c][1].values() if v == k) for k in (VOID, VOID_PROP, VOID_EXPR)}
    L.append(f"  quantity VOIDs over {len(cases)} cases: declared {cnt[VOID]} · propagated {cnt[VOID_PROP]} · expr errors {cnt[VOID_EXPR]}")
    for c in cases:
        for k, w in allres[c][2].items():
            if allres[c][1][k] == VOID_EXPR:
                L.append(f"    EXPR {c} {k}: {w}")
    # which inputs drive the spread between cases
    if len(cases) >= 2:
        a, b = cases[0], cases[-1]
        L += ["", f"CASE SPREAD  {b}/{a} for inputs that differ between cases, and for residuals"]
        ea, eb = allres[a][0], allres[b][0]
        for q in sc["physics"]["quantities"]:
            if "expr" in q or q.get("value") is None: continue
            x, y = ea.get(q["id"]), eb.get(q["id"])
            if not is_void(x) and not is_void(y) and isinstance(x, (int, float)) and x != y and x:
                L.append(f"  input    {q['id']:22s} {y / x:6.2f}x")
        for ra, rb in zip(allres[a][3], allres[b][3]):
            if not is_void(ra["residual"]) and ra["residual"]:
                L.append(f"  residual {ra['id']:22s} {rb['residual'] / ra['residual']:6.2f}x")
    L += ["", "RESIDUAL  = account minus physics-favoured pattern, per reading of the actor frame"]
    for i, r in enumerate(sc["physics"]["residuals"]):
        parts = []
        for case in cases:
            x = allres[case][3][i]
            per = f" ({fmt(x['per'])} {x['per_units']})" if x["per"] is not None and not is_void(x["per"]) else ""
            parts.append(f"{case}: {fmt(x['residual'])}{per}")
        x0 = allres[cases[0]][3][i]
        tag = "  IDENTITY: zero by construction, not evidence" if x0["identity"] else ""
        L.append(f"  {r['id']:4s} {r['units']:10s} " + " | ".join(parts) + tag)
        L.append(f"       reading: {r['reading']}")
        if x0["verdict"] is not None:
            L.append(f"       feasibility: " + " | ".join(f"{c}: {allres[c][3][i]['verdict']}" for c in cases))
    sw = run_sweeps(sc, cases)
    for s in sw:
        L += ["", f"SWEEP     {s['id']} vary {s['vary']}  ({s.get('note', '')})"]
        cols = [(c, k) for c in cases for k in s.get("residuals", []) + s.get("quantities", [])]
        L.append("  " + f"{s['vary']:>10s}  " + "  ".join(f"{c + ' ' + k:>22s}" for c, k in cols))
        for row in s["rows"]:
            cells = []
            for col in cols:
                v, per = row[col]
                cells.append(f"{fmt(v) + (f' · {per:.1f}%' if per is not None and not is_void(per) else ''):>22s}")
            L.append("  " + f"{fmt(row['value']):>10s}  " + "  ".join(cells))
    L += ["", "INTEGRATION  welded variable -> split parts (direction under the stressor)"]
    per_case = {c: split_check(sc, allres[c][0]) for c in cases}
    for i, s in enumerate(per_case[cases[0]]):
        L.append(f"  '{s['term']}' (stressor: {s['stressor']})  parts move opposite: {'YES' if s['opposite'] else 'NO'}")
        for j, (name, d, _) in enumerate(s["parts"]):
            r = ", ".join(f"{c} {fmt(per_case[c][i]['parts'][j][2])}" for c in cases)
            L.append(f"     {d:5s} {name}  (ratio: {r})")
    pf = sc.get("physics_first")
    if pf:
        L += ["", "PHYSICS-FIRST PHASE  build -> predict -> seal -> read account -> score both sides"]
        for st in pf.get("steps", []):
            L.append(f"  {st}")
        for e in sc.get("source_exposure", []):
            L.append(f"  exposure  {e.get('agent')}: {e.get('utc')}  {e.get('what', '')}")
    preds = sc.get("predictions", [])
    s = score(sc, preds)
    srow = {r["id"]: r for r in s["rows"]}
    for phase, title in (("physics_first", "PHYSICS-FIRST PREDICTIONS  (sealed before the account is read)"),
                         ("carry_over", "CARRY-OVER PREDICTIONS  (era blind spot -> other domains)")):
        ps = [p for p in preds if p.get("phase", "carry_over") == phase]
        if not ps: continue
        L += ["", title]
        for p in ps:
            ph = "  POST-HOC (not scored)" if p.get("post_hoc") else ""
            L.append(f"  {p['id']:4s} p={p['probability']:.2f} [{','.join(p['era_assumptions'])}] {p['domain']}{ph}")
            L.append(f"       predicts: {p['prediction']}")
            L.append(f"       test: {p['test']}  result: {p.get('result', VOID)}")
            L.append(f"       seal: {srow[p['id']]['seal']}")
            for d in p.get("discrepancies", []):
                L.append(f"       discrepancy: physics {d.get('physics', VOID)} | account {d.get('account', VOID)}"
                         f" | missing variable {d.get('missing_variable', VOID)} | side that moves {d.get('side_that_moves', VOID)}")
    L += ["", f"SCORE     predictions {s['n']} · tested {s['tested']} · scored {s['scored']} · held {s['held']}"
              f" · failed {s['failed']} · untested {s['untested']} · Brier {fmt(s['brier'])}",
          f"          post-hoc excluded {s['post_hoc']} · tested but not scorable {s['not_scorable']}"]
    if s["failed_with_why_open"]:
        L.append(f"          failed, 'why this domain' still VOID: {s['failed_with_why_open']}")
    cc = sc.get("comparison_cases", [])
    if cc:  # report only: printed as filed, nothing computed from them
        L += ["", "COMPARISON CASES  (other groups or sites that test the readings)"]
        for c in cc:
            L.append(f"  {c.get('id', VOID):4s} [{c.get('status', VOID)}] {c.get('case', VOID)}")
            L.append(f"       question: {c.get('question', VOID)}")
            g = c.get("inference_guard")
            if g:
                L.append(f"       inference guard: {g.get('rule', VOID)}")
            for b in c.get("body_check_chain", []):
                L.append(f"       body check {b.get('need', VOID)}: {b.get('passes_at_dead_stand', b.get('passes', VOID))}")
            obs = sum(1 for e in c.get("owner_observations", []) + c.get("evidence", []) if e.get("tag") == "OBSERVED")
            nv = len(voids(c))
            L.append(f"       observed {obs} · VOID fields {nv} · verdict: {c.get('bears_on_verdict', VOID)}")
    v = voids(sc)
    L += [f"VOID      {len(v)} declared fields open in the scenario file (kept, not dropped)"]
    for p in v[:40]:
        L.append(f"          {p}")
    if len(v) > 40: L.append(f"          ... {len(v) - 40} more")
    return "\n".join(L), allres, s, v

TEMPLATE = {
  "id": VOID, "title": VOID, "license": "CC0", "provenance": VOID,
  "source_claim": {"text": VOID, "value": VOID, "units": VOID, "tag": VOID, "source": VOID,
                   "other_readings": [{"id": "A1", "value": VOID, "tag": VOID, "source": VOID}]},
  "source_exposure": [{"agent": VOID, "utc": VOID, "what": VOID}],
  "physics_first": {"steps": ["1 build the physical system from constraints only",
                              "2 predict operational behaviour from it, with probability",
                              "3 seal each prediction (--seal) and post the seal before reading the account",
                              "4 read the account; score discrepancies without privileging either side"]},
  "writer_frame": {"who": VOID, "when": VOID, "standing_where": VOID, "paid_by": VOID,
                   "unit_counted": VOID, "what_counts_as_a_move": VOID, "language_layers": VOID,
                   "era_assumptions": [{"id": "E1", "text": VOID, "source": VOID}],
                   "observable_from_writer_position": [{"activity": VOID, "seen_by_writer": VOID, "source": VOID}]},
  "actor_frame": {"who": VOID, "standing_where": VOID, "goal": VOID, "constraints": VOID,
                  "unit_counted": VOID, "what_counts_as_a_move": VOID, "source": VOID},
  "welded_variables": [{"term": VOID, "stressor": VOID, "split_into": [
      {"name": VOID, "direction_under_stressor": VOID, "ratio_ref": VOID}]}],
  "physics": {"cases": ["lo", "hi"],
              "quantities": [{"id": "x", "value": VOID, "units": VOID, "tag": VOID, "source": VOID}],
              "residuals": [{"id": "R1", "account_expr": VOID, "physics_expr": VOID, "units": VOID,
                             "reading": VOID}],
              "sweeps": []},
  "markers": [{"id": "M1", "marker": VOID, "expected": {"reading A": VOID, "reading B": VOID},
               "test_method": VOID, "source": VOID, "result": VOID}],
  "predictions": [{"id": "PF1", "phase": "physics_first", "domain": VOID, "era_assumptions": [],
                   "prediction": VOID, "probability": 0.5, "test": VOID, "seal": VOID,
                   "result": VOID, "post_hoc": False,
                   "discrepancies": [{"physics": VOID, "account": VOID, "missing_variable": VOID,
                                      "side_that_moves": VOID}]},
                  {"id": "P1", "phase": "carry_over", "domain": VOID, "era_assumptions": ["E1"], "prediction": VOID,
                   "probability": 0.5, "test": VOID, "seal": VOID, "test_status": VOID, "observed": VOID,
                   "result": VOID, "post_hoc": False,
                   "why_this_domain": {"more_detailed": VOID, "more_curious": VOID,
                                       "more_clerical": VOID, "other": VOID}}]
}

def main(a):
    if "--template" in a:
        print(json.dumps(TEMPLATE, indent=2)); return 0
    if not a or a[0].startswith("--"):
        print("usage: frame_reconstruction.py scenario.json [--json | --seal ID --agent NAME]"); return 1
    sc = json.load(open(a[0], encoding="utf-8"))
    if "--seal" in a:
        pid = a[a.index("--seal") + 1]
        agent = a[a.index("--agent") + 1] if "--agent" in a else VOID
        p = next(x for x in sc.get("predictions", []) if x["id"] == pid)
        print(json.dumps({"sha256": seal_hash(p), "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                          "agent": agent, "witness": VOID, "fields": list(SEALED_FIELDS)}, indent=2))
        return 0
    bad = [q["id"] for q in sc["physics"]["quantities"] if q.get("tag", VOID) not in TAGS | {VOID}]
    if bad: print("WARNING unknown tags on:", bad)
    text, allres, s, v = report(sc)
    if "--json" in a:
        print(json.dumps({"residuals": {k: r[3] for k, r in allres.items()},
                          "quantity_status": {k: r[1] for k, r in allres.items()},
                          "score": s, "void": v}, indent=2, default=str))
    else:
        print(text)
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
