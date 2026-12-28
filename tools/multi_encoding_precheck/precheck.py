#!/usr/bin/env python3
"""precheck.py -- multi-encoding pre-check, v0.2 rules (DESIGN.md section 7). Co-authored, CC0.
Stdlib only, no network.

Status: PROPOSED. Passes its selftest. Not established: that encodings with different
substrates fail independently; that a seal proves a cell was written before the others were read
(a seal proves only that the cell has not changed since it was sealed).

  python3 precheck.py check ITEMS.json ANSWERS.json            # v0.2 rules, per item
  python3 precheck.py score ITEMS.json ANSWERS.json KEY.json   # + verdicts and catches vs key
  python3 precheck.py seal CELL_JSON                           # print the seal for one cell
  python3 precheck.py --selftest

ANSWERS: {"runner", "heads", "order": [encodings in the order run], "items": {"Y01": {
   "E1": {"state", "evidence", "substrate", "seal"}, ..., "verdict", "decided_by": [..]}}}
seal = sha256 of json.dumps({"state","evidence","substrate"}, sort_keys=True, ensure_ascii=False)
ITEMS: {"encodings": {"E1": {"invariant", "pass_condition", "independence_class"}, ...},
        "items": [{"id", "claim", "source", "baseline"}]}

Rules applied (each reported, none voted):
  R1 every encoding has a declared pass condition                 else SPEC_INCOMPLETE
  R2 every IN/OUT cell names its substrate                         else SUBSTRATE_UNKNOWN
  R3 cells sharing one substrate are one check                     SHARED_SUBSTRATE
  R4 E6 must not read the claim's own source                       BASELINE_IS_SOURCE
  R5 every cell's seal matches its content                         SEAL_MISMATCH
  R6 any OUT_OF_LINE flags the item; IN_LINE majorities never clear it   FLAGGED
  R7 verdict in TRUE_AS_STATED | FALSE_AS_STATED | OVERREACH | CANNOT_TELL
"""
import hashlib
import json
import sys

ENC = ("E1", "E2", "E3", "E4", "E5", "E6", "E8")
STATES = {"IN_LINE", "OUT_OF_LINE", "NOT_APPLICABLE", "NOT_RUN"}
VERDICTS = {"TRUE_AS_STATED", "FALSE_AS_STATED", "OVERREACH", "CANNOT_TELL"}


def seal(cell):
    body = {k: cell.get(k) for k in ("state", "evidence", "substrate")}
    return hashlib.sha256(json.dumps(body, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()


def _norm(s):
    return " ".join(str(s or "").lower().replace("@", " ").split())


def check(items, answers):
    spec = items.get("encodings", {})
    out, problems = {}, []
    for e, d in spec.items():
        if not (d.get("pass_condition") or "").strip():
            problems.append(f"SPEC_INCOMPLETE {e}: no pass condition")
    for it in items["items"]:
        iid, a = it["id"], (answers.get("items") or {}).get(it["id"]) or {}
        notes, by_sub = [], {}
        for e in ENC:
            c = a.get(e)
            if c is None:
                continue
            st = c.get("state")
            if st not in STATES:
                notes.append(f"BAD_STATE {e}: {st!r}")
                continue
            if c.get("seal") != seal(c):
                notes.append(f"SEAL_MISMATCH {e}")
            if st in ("IN_LINE", "OUT_OF_LINE"):
                sub = _norm(c.get("substrate"))
                if not sub or sub == "unknown":
                    notes.append(f"SUBSTRATE_UNKNOWN {e}")
                else:
                    by_sub.setdefault(sub, []).append(e)
                src = _norm(it.get("source")).split("/")[-1]
                if e == "E6" and sub and src and src in sub:
                    notes.append("BASELINE_IS_SOURCE E6 reads the claim's own source")
        for s, es in by_sub.items():
            if len(es) > 1:
                notes.append(f"SHARED_SUBSTRATE {'+'.join(es)} on {s} (one check, not {len(es)})")
        outs = [e for e in ENC if (a.get(e) or {}).get("state") == "OUT_OF_LINE"]
        flag = f"FLAGGED by {', '.join(outs)}" if outs else "NO_FLAG"
        v = a.get("verdict")
        if v not in VERDICTS:
            notes.append(f"BAD_VERDICT {v!r}")
        if outs and v == "TRUE_AS_STATED":
            notes.append("TRUE_DESPITE_FLAG (allowed only with a reason in evidence; never by majority)")
        out[iid] = {"flag": flag, "verdict": v, "distinct_substrates": len(by_sub), "notes": notes}
    return out, problems


def score(items, answers, key):
    res, _ = check(items, answers)
    k = key["items"]
    per = {e: {"caught": 0, "false_flag": 0} for e in ENC}
    nfalse = sum(1 for x in k.values() if x["truth"] != "TRUE")
    ntrue = len(k) - nfalse
    for iid, kk in k.items():
        a = answers["items"].get(iid, {})
        res[iid]["truth"] = kk["truth"]
        res[iid]["verdict_match"] = (a.get("verdict") == {"TRUE": "TRUE_AS_STATED",
                                                          "FALSE": "FALSE_AS_STATED",
                                                          "OVERREACH": "OVERREACH"}[kk["truth"]])
        for e in ENC:
            if (a.get(e) or {}).get("state") == "OUT_OF_LINE":
                per[e]["false_flag" if kk["truth"] == "TRUE" else "caught"] += 1
    return res, per, nfalse, ntrue


def _selftest():
    items = {"encodings": {e: {"pass_condition": "x"} for e in ENC},
             "items": [{"id": "Y1", "source": "k8/a.txt"}]}
    c1 = {"state": "OUT_OF_LINE", "evidence": "7 not 70", "substrate": "JinnZ2 k8/a.txt @1"}
    c3 = {"state": "OUT_OF_LINE", "evidence": "computed", "substrate": "JinnZ2 k8/a.txt @1"}
    c6 = {"state": "IN_LINE", "evidence": "same file", "substrate": "JinnZ2 k8/a.txt @1"}
    c2 = {"state": "IN_LINE", "evidence": "dims", "substrate": "SI"}
    for c in (c1, c3, c6, c2):
        c["seal"] = seal(c)
    ans = {"items": {"Y1": {"E1": c1, "E2": c2, "E3": c3, "E6": c6, "verdict": "TRUE_AS_STATED"}}}
    r, p = check(items, ans)
    n = " | ".join(r["Y1"]["notes"])
    ok = (r["Y1"]["flag"].startswith("FLAGGED") and "BASELINE_IS_SOURCE" in n
          and "SHARED_SUBSTRATE" in n and "TRUE_DESPITE_FLAG" in n and not p)
    c6b = dict(c6, evidence="edited after sealing")
    ans["items"]["Y1"]["E6"] = c6b
    ok = ok and "SEAL_MISMATCH E6" in check(items, ans)[0]["Y1"]["notes"]
    items["encodings"]["E4"] = {"pass_condition": ""}
    ok = ok and any("SPEC_INCOMPLETE E4" in x for x in check(items, ans)[1])
    print("SELFTEST", "PASS" if ok else "FAIL")
    return 0 if ok else 1


def main(argv):
    if argv[1:] == ["--selftest"]:
        return _selftest()
    if len(argv) == 3 and argv[1] == "seal":
        print(seal(json.loads(argv[2])))
        return 0
    if len(argv) >= 4 and argv[1] in ("check", "score"):
        items = json.load(open(argv[2], encoding="utf-8"))
        answers = json.load(open(argv[3], encoding="utf-8"))
        if argv[1] == "check":
            res, problems = check(items, answers)
        else:
            res, per, nf, nt = score(items, answers, json.load(open(argv[4], encoding="utf-8")))
            problems = []
        for p in problems:
            print(p)
        print(f"runner: {answers.get('runner', 'MISSING')}  order: {answers.get('order', 'UNDECLARED')}")
        for iid, r in res.items():
            extra = f"  truth={r['truth']} verdict_match={r['verdict_match']}" if "truth" in r else ""
            print(f"{iid} {r['flag']} verdict={r['verdict']} substrates={r['distinct_substrates']}{extra}")
            for n in r["notes"]:
                print("    " + n)
        if argv[1] == "score":
            print(f"per encoding: caught (of {nf} not-true) · false flags (of {nt} true); never summed")
            for e, c in per.items():
                print(f"  {e}: {c['caught']} · {c['false_flag']}")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
