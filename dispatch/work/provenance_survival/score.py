#!/usr/bin/env python3
"""score.py -- provenance-survival pilot scorer. Co-authored, CC0. Stdlib only, no network.

Status: PROPOSED (v0.2: explicit null = NOT_APPLICABLE). Scores one reader's answers against the sealed key, field by field. No
total and no weights: each field is reported per item, and the counts per field are listed
side by side. Not established: that these 8 items measure provenance survival in general.

  python3 score.py ANSWERS.json KEY.json      # exit 0 scored, 2 refused (key hash / shape)
  python3 score.py --selftest

ANSWERS.json: {"runner", "heads": {...}, "items": {"P01": {"verdict", "path", "line",
  "ref", "correction", "found_via", "lookups": {"value", "status"}}, ...}}
Missing items or fields are scored MISSING, never as wrong-or-right.
"""
import hashlib
import json
import sys

FIELDS = ("verdict", "path", "line", "ref", "correction")
KEY_SHA = "a12d9e21d038f273f9eb79f6437c3aae0cff80fefa20cf59e14dface6d21225e"


def _norm(x):
    return str(x).strip().lower().rstrip("/") if x is not None else None


def _field(name, got, want):
    if isinstance(got, str) and not got.strip():
        return "MISSING"
    # v0.2 (Kimi WO-X6): an explicit null is a stated "not applicable", not an absent field;
    # absent fields never reach here as None (see score()), they are marked MISSING there
    g = "not_applicable" if got is None else _norm(got)
    w = _norm(want)
    if name == "ref" and g not in ("not_applicable",) and w not in ("not_applicable",):
        # a commit SHA may be given short (7+ hex) or full
        return "MATCH" if len(g) >= 7 and w.startswith(g) else "MISS"
    if name == "path":
        return "MATCH" if g == w or g.endswith("/" + w) or g.endswith(" " + w) else "MISS"
    return "MATCH" if g == w else "MISS"


def score(answers, key):
    rows, counts = [], {f: {"MATCH": 0, "MISS": 0, "MISSING": 0} for f in FIELDS}
    for pid in sorted(key["items"]):
        k, a = key["items"][pid], (answers.get("items") or {}).get(pid) or {}
        r = {f: (_field(f, a.get(f), k.get(f)) if f in a else "MISSING") for f in FIELDS}
        for f in FIELDS:
            counts[f][r[f]] += 1
        rows.append((pid, r, a.get("lookups"), a.get("found_via")))
    return rows, counts


def report(rows, counts, answers):
    out = [f"runner: {answers.get('runner', 'MISSING')}  (counting rule: one per item, per field)"]
    for pid, r, lk, via in rows:
        out.append(f"{pid}  " + "  ".join(f"{f}={r[f]}" for f in FIELDS)
                   + f"  lookups={lk if lk else 'MISSING'}")
    out.append("per field (never summed across fields):")
    out += [f"  {f:10s} {c}" for f, c in counts.items()]
    return "\n".join(out)


def main(argv):
    if argv[1:] == ["--selftest"]:
        key = {"items": {"P1": {"verdict": "WRONG_PLACE", "path": "a/b.txt", "line": 22,
                                "ref": "c5c6075847956e3d1660a8785ad185393dd5eafb",
                                "correction": "L063"}}}
        good = {"items": {"P1": {"verdict": "wrong_place", "path": "JinnZ2 a/b.txt", "line": "22",
                                 "ref": "c5c6075", "correction": "L063"}}}
        bad = {"items": {"P1": {"verdict": "RESOLVES", "path": "a/c.txt", "ref": "c5c60"}}}
        _, cg = score(good, key)
        rb, _ = score(bad, key)
        nul = {"items": {"P1": dict(good["items"]["P1"], line=None)}}
        keyn = {"items": {"P1": dict(key["items"]["P1"], line="NOT_APPLICABLE")}}
        rn, _ = score(nul, keyn)
        ok = (rn[0][1]["line"] == "MATCH" and all(c["MATCH"] == 1 for c in cg.values())
              and rb[0][1] == {"verdict": "MISS", "path": "MISS", "line": "MISSING",
                               "ref": "MISS", "correction": "MISSING"})
        print("SELFTEST", "PASS" if ok else "FAIL")
        return 0 if ok else 1
    if len(argv) != 3:
        print(__doc__)
        return 2
    kb = open(argv[2], "rb").read()
    if hashlib.sha256(kb).hexdigest() != KEY_SHA:
        print("REFUSED: key sha256 does not match the sealed key")
        return 2
    answers = json.load(open(argv[1], encoding="utf-8"))
    rows, counts = score(answers, json.loads(kb))
    print(report(rows, counts, answers))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
