#!/usr/bin/env python3
"""conditions_physics.py - a claim about past people: conditions of that time first, then physics, then the story.
Python 3 stdlib only; no network; runs on a phone.
written by: Claude (claude-opus-5-5) · conditions-then-physics check · 2026-12-19 · co-authored, CC0

Owner, voice call 2026-12-19 (as relayed): run a claim about how people lived through the conditions known at the
time, then the physics, then the story. Worked case, her account (paraphrase): "nomads in winter" fails. Wood cut
in fall is not dry by January (creosote, smoke); trees are stripped and left standing over a year before cutting;
snow then was far deeper (drifts to the roof in her childhood); digging down to trunks leaves high stumps that trip
sleighs in spring. People kept several winter sites prepared ahead, and a group split to a backup site when the
conditions differed from what was prepared a year before.

Three steps, always in this order:

  1 CONDITIONS  the conditions the claim leans on (often silently, from today's baseline) against the conditions
                of that time and place. Uses baseline_drift.compare: HOLDS / SHIFTED / UNREAD.
                An input taken from today for a past claim: BASELINE_FROM_NOW (shifting baseline: Pauly 1995).
  2 PHYSICS     each hypothesis carries budget checks: have <cmp> need, written as arithmetic over its inputs and
                the conditions of the time. CLOSES / FAILS / VOID (an input missing or VOID: never counted as closing)
  3 STORY       read last. A hypothesis with no physics check at all is STORY_ONLY.

  per hypothesis  CLOSES            every check closes and no condition it leans on shifted
                  FAILS_PHYSICS     a check fails
                  BASELINE_SHIFTED  nothing failed, but a condition it leans on is not the condition of that time
                  INCOMPLETE        nothing failed, a check or condition is VOID / UNREAD
                  STORY_ONLY        no physics checks
  per claim       the claim's own hypothesis verdict; CONFIDENT_FAILS when the claim is stated without hedge and
                  does not close. Alternatives that close are listed beside it: the claim is not left as a blank.
  notes           OSTEOLOGICAL_PARADOX when a rate or health claim rests on a skeletal sample (Wood et al. 1992:
                  the sample is the dead, selected, with hidden variation; not the living population)

Numbers in the worked case are PROPOSED or DERIVED and say so; the check is the arithmetic, not the numbers.
Related: frame_playground/frame_reconstruction (physics-first sealed predictions; its winter scenario computes the
fuel budget). This tool is the short gate a reader runs before repeating a confident claim.

usage:  python3 conditions_physics.py CLAIM.json [--json]      one claim, or {"claims": [...]}
exit:   0 CLOSES / 1 FAILS_PHYSICS, BASELINE_SHIFTED or STORY_ONLY / 3 INCOMPLETE / 2 usage
"""
import argparse
import ast
import json
import operator
import sys

import baseline_drift as bd

OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv,
       ast.Pow: operator.pow, ast.USub: operator.neg, ast.UAdd: operator.pos}
FUNCS = {"min": min, "max": max, "abs": abs}
CMPS = {">=": operator.ge, "<=": operator.le, ">": operator.gt, "<": operator.lt, "==": operator.eq}
RATE_WORDS = ("rate", "health", "mortality", "life expectancy", "died young", "disease", "violence")


class VoidInput(Exception):
    pass


def calc(expr, env):
    """safe arithmetic: numbers, names, + - * / **, min, max, abs. A missing or non-number name -> VoidInput"""
    def ev(n):
        if isinstance(n, ast.Expression):
            return ev(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)):
            return n.value
        if isinstance(n, ast.Name):
            v = env.get(n.id)
            if not isinstance(v, (int, float)) or isinstance(v, bool):
                raise VoidInput(n.id)
            return v
        if isinstance(n, ast.BinOp) and type(n.op) in OPS:
            return OPS[type(n.op)](ev(n.left), ev(n.right))
        if isinstance(n, ast.UnaryOp) and type(n.op) in OPS:
            return OPS[type(n.op)](ev(n.operand))
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in FUNCS and not n.keywords:
            return FUNCS[n.func.id](*[ev(a) for a in n.args])
        raise ValueError(f"not allowed in a check: {ast.dump(n)[:60]}")
    return ev(ast.parse(str(expr), mode="eval"))


def _val(entry):
    return entry.get("value") if isinstance(entry, dict) else entry


def run_check(chk, env):
    try:
        have, need = calc(chk["have"], env), calc(chk["need"], env)
    except VoidInput as e:
        return {"id": chk.get("id", "?"), "what": chk.get("what", "VOID"), "status": "VOID",
                "note": f"input {e} missing or VOID"}
    op = chk.get("cmp", ">=")
    ok = CMPS[op](have, need)
    return {"id": chk.get("id", "?"), "what": chk.get("what", "VOID"), "status": "CLOSES" if ok else "FAILS",
            "have": have, "need": need, "cmp": op, "units": chk.get("units", "VOID"),
            "note": f"{have:g} {op} {need:g} {chk.get('units', '')}".rstrip() + (" holds" if ok else " does not hold")}


def check(rec):
    flags = []
    then = {c.get("var"): c for c in rec.get("conditions_then") or []}
    for v, c in then.items():
        if not c.get("source") or c.get("tag") not in bd.TAGS:
            flags.append(f"CONDITION_UNSOURCED:{v}")
        if str(c.get("era", "then")).lower() == "now":
            flags.append(f"BASELINE_FROM_NOW:{v}")

    # step 1: conditions the hypotheses lean on, against the conditions of the time
    hyp_out = []
    for h in rec.get("hypotheses") or []:
        crow = []
        for a in h.get("assumes") or []:
            var = a.get("var")
            if var not in then or _val(then[var]) in (None, "VOID"):
                crow.append({"var": var, "status": "UNREAD", "note": "no reading of this condition for that time"})
                continue
            st, note = bd.compare(a, then[var])
            crow.append({"var": var, "status": st, "note": note, "basis": a.get("basis", "VOID")})
        env = {k: _val(v) for k, v in then.items()}
        now_inputs = []
        for k, v in (h.get("inputs") or {}).items():
            env[k] = _val(v)
            if isinstance(v, dict) and str(v.get("era", "")).lower() == "now":
                now_inputs.append(k)
        for k in now_inputs:
            flags.append(f"BASELINE_FROM_NOW:{h.get('id', '?')}.{k}")
        # step 2: physics
        checks = [run_check(c, env) for c in h.get("checks") or []]
        st = [c["status"] for c in checks]
        if not checks:
            verdict = "STORY_ONLY"
        elif "FAILS" in st:
            verdict = "FAILS_PHYSICS"
        elif any(c["status"] == "SHIFTED" for c in crow) or now_inputs:
            verdict = "BASELINE_SHIFTED"
        elif "VOID" in st or any(c["status"] == "UNREAD" for c in crow):
            verdict = "INCOMPLETE"
        else:
            verdict = "CLOSES"
        hyp_out.append({"id": h.get("id", "?"), "text": h.get("text", "VOID"), "is_claim": bool(h.get("is_claim")),
                        "conditions": crow, "checks": checks, "verdict": verdict,
                        "story": h.get("story", "VOID")})

    claim_h = [h for h in hyp_out if h["is_claim"]]
    if not claim_h:
        flags.append("NO_CLAIM_HYPOTHESIS")
        verdict = "INCOMPLETE"
    else:
        verdict = claim_h[0]["verdict"]
    confident = str(rec.get("confidence", "stated")).lower() == "stated"
    if confident and verdict in ("FAILS_PHYSICS", "BASELINE_SHIFTED", "STORY_ONLY"):
        flags.append("CONFIDENT_FAILS")
    closing = [h["id"] for h in hyp_out if not h["is_claim"] and h["verdict"] == "CLOSES"]
    kinds = {str(s.get("kind", "")).lower() for s in rec.get("sources") or []}
    text = str(rec.get("claim", "")).lower()
    if "skeletal_sample" in kinds and any(w in text for w in RATE_WORDS):
        flags.append("OSTEOLOGICAL_PARADOX")
    return {"claim_id": rec.get("claim_id", "VOID"), "claim": rec.get("claim", "VOID"),
            "era": rec.get("era", "VOID"), "place": rec.get("place", "VOID"), "verdict": verdict,
            "hypotheses": hyp_out, "alternatives_that_close": closing, "persisted": rec.get("persisted"),
            "flags": flags}


EXIT = {"CLOSES": 0, "FAILS_PHYSICS": 1, "BASELINE_SHIFTED": 1, "STORY_ONLY": 1, "INCOMPLETE": 3}


def render(res):
    out = [f"CONDITIONS-THEN-PHYSICS {res['claim_id']}: {res['verdict']}",
           f"  claim: {res['claim']}  ({res['era']}, {res['place']})"]
    for h in res["hypotheses"]:
        out.append(f"  {'CLAIM' if h['is_claim'] else 'ALT  '} {h['id']}: {h['verdict']}  {h['text']}")
        for c in h["conditions"]:
            out.append(f"    1 condition {c['var']:18s} {c['status']:8s} {c['note']}")
        for c in h["checks"]:
            out.append(f"    2 physics   {c['id']:4s} {c['what']:30s} {c['status']:7s} {c['note']}")
        out.append(f"    3 story     {h['story']}")
    if res["alternatives_that_close"]:
        out.append(f"  closes instead: {', '.join(res['alternatives_that_close'])}")
    if res["flags"]:
        out.append(f"  flags: {', '.join(res['flags'])}")
    if "OSTEOLOGICAL_PARADOX" in res["flags"]:
        out.append("  a skeletal sample is the dead, selected and varied (Wood et al. 1992): it limits rate claims")
    if res.get("persisted"):
        out.append(f"  persisted: {res['persisted']}. Survival over generations in those conditions is itself a "
                   "reading: their budgets closed.")
    return "\n".join(out)


def load(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    return data["claims"] if isinstance(data, dict) and "claims" in data else (
        data if isinstance(data, list) else [data])


def main(argv=None):
    ap = argparse.ArgumentParser(description="conditions of the time, then physics, then the story")
    ap.add_argument("claim")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    try:
        recs = load(a.claim)
        res = [check(r) for r in recs]
    except (OSError, ValueError, KeyError, SyntaxError) as e:
        print(f"cannot run {a.claim}: {e}", file=sys.stderr)
        return 2
    print(json.dumps(res, indent=2) if a.json else "\n\n".join(render(r) for r in res))
    codes = {EXIT[r["verdict"]] for r in res}
    return 1 if 1 in codes else (3 if 3 in codes else 0)


if __name__ == "__main__":
    sys.exit(main())
