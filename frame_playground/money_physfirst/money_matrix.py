#!/usr/bin/env python3
# money_matrix.py -- unweld money terms into dimensioned parts, lay the 17 positions on axes,
# find which physical denominators are shared, and compare runners (models) cell by cell.
# stdlib only, phone-runnable. CC0. co-authored 2026-12-13 (owner + Claude, claude-opus-5-5, self-report).
#
# usage
#   python3 money_matrix.py                                   report on terms_unwelded.json + positions_matrix.json
#   python3 money_matrix.py --terms T.json --matrix M.json    report on another runner's files
#   python3 money_matrix.py --markdown                        the same report as markdown tables
#   python3 money_matrix.py --blank-terms                     blank term file for a blind runner (parts VOID)
#   python3 money_matrix.py --blank-matrix                    blank matrix for a blind runner (positions, all VOID)
#   python3 money_matrix.py --compare A.json B.json           cell-by-cell agreement between two runners'
#                                                             matrices (or two term files)
# rules: unfilled cells stay VOID and are counted, never dropped. A term is WELDED-INCOMPATIBLE when its
# parts carry 2+ dims and no conversion is stated. A physical denominator is "common" only if every
# position names it; time is reported on its own because every position has a window.
import json, os, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
VOID = "VOID"
PHYS_DIMS = ["E", "M", "H", "BL", "REG"]          # matrix axis vocabulary (time kept separate)
PHYS_TERM_DIMS = {"T", "M", "M/unit", "E", "E/unit", "E/T", "H", "BL", "REG"}

def load(p):
    return json.load(open(p, encoding="utf-8"))

def is_phys(part):
    return part.get("dim") in PHYS_TERM_DIMS or part.get("physical_ratio") is True

# ---------- terms ----------
def term_rows(T):
    rows = []
    for t in T["terms"]:
        ps = t["parts"]
        dims = sorted({p.get("dim", VOID) for p in ps})
        phys = [p for p in ps if is_phys(p)]
        unmeasured = [p for p in phys if not p.get("welded_by")]
        conv = t.get("conversion", VOID)
        used = sorted({p.get("dim", VOID) for p in ps if p.get("welded_by")})
        rows.append(dict(term=t["term"], n=len(ps), dims=dims, n_phys=len(phys), dims_in_use=used,
                         phys_unused=len(unmeasured), conversion=conv,
                         verdict=("WELDED-INCOMPATIBLE" if len(dims) > 1 and conv == VOID else
                                  "single dim" if len(dims) == 1 else "converted"),
                         parts=ps))
    return rows

# ---------- matrix ----------
def matrix_stats(M):
    pos = M["positions"]
    n = len(pos)
    cnt = {d: [p["id"] for p in pos if d in (p.get("physical_denominators") or [])] for d in PHYS_DIMS}
    common = [d for d, ids in cnt.items() if len(ids) == n]
    none = [p["id"] for p in pos if not p.get("physical_denominators")]
    time_named = [p["id"] for p in pos if p.get("horizon_class", VOID) != VOID]
    axes = [a for a in M["axes"] if a not in ("denominator_as_stated", "time_scope")]
    dist = {a: Counter(str(p.get(a, VOID)).split(" (")[0] for p in pos) for a in axes if a not in ("physical_denominators", "cost_bearer", "physical_settlement")}
    voids = [(p["id"], a) for p in pos for a in M["axes"] if p.get(a, VOID) == VOID]
    return dict(n=n, per_dim=cnt, common=common, no_phys=none, time_named=time_named, dist=dist, voids=voids)

def report(T, M, md=False):
    L = []
    h = (lambda s: L.append(f"\n## {s}\n")) if md else (lambda s: L.append(f"\n{s}"))
    rows = term_rows(T)
    h("TERMS  each term split into parts; dim per part; physical parts no position measures")
    if md:
        L.append("| term | parts | dims | dims the positions actually use | physical parts | physical parts no position uses | verdict |")
        L.append("|---|---|---|---|---|---|---|")
    for r in rows:
        if md:
            L.append(f"| {r['term']} | {r['n']} | {', '.join(r['dims'])} | {len(r['dims_in_use'])}: {', '.join(r['dims_in_use'])} | {r['n_phys']} | {r['phys_unused']} | {r['verdict']} |")
        else:
            L.append(f"  {r['term']:13s} parts {r['n']}  dims {len(r['dims'])} [{', '.join(r['dims'])}]  in use by positions {len(r['dims_in_use'])}  physical {r['n_phys']}"
                     f" (no position uses {r['phys_unused']})  {r['verdict']}")
    inc = [r["term"] for r in rows if r["verdict"] == "WELDED-INCOMPATIBLE"]
    L.append(("\n" if md else "  ") + f"welded-incompatible: {len(inc)} of {len(rows)}: {', '.join(inc)}")
    slide = [f"{r['term']} ({len(r['dims_in_use'])})" for r in rows if len(r["dims_in_use"]) > 1]
    L.append(("\n" if md else "  ") + f"same word, different units across the positions themselves: {len(slide)} of {len(rows)}: {', '.join(slide)}"
             + ("\n" if md else "\n  ") + "(the split count is partly set by whoever unwelds; the cross-position count is the test: two positions using one word in two dims are not arguing about one quantity)")
    h("TERM PARTS  (part · dim · unit · positions that use this part · tag)")
    for r in rows:
        if md:
            L.append(f"\n**{r['term']}**\n\n| part | dim | unit | used by | tag |\n|---|---|---|---|---|")
        else:
            L.append(f"  {r['term']}")
        for p in r["parts"]:
            by = ",".join(p.get("welded_by") or []) or "none"
            if md:
                L.append(f"| {p['part']} | {p['dim']} | {p.get('unit', VOID)} | {by} | {p.get('tag', VOID)} |")
            else:
                L.append(f"     {p['dim']:7s} {p['part'][:70]:70s} by {by}  [{p.get('tag', VOID)}]")
    s = matrix_stats(M)
    h(f"MATRIX  {s['n']} positions on separate axes")
    if md:
        cols = ["id", "denominator_class", "physical_denominators", "horizon_class", "stock_flow",
                "sensor_reference", "growth_law", "cost_bearer", "physical_settlement"]
        L.append("| " + " | ".join(cols) + " |")
        L.append("|" + "---|" * len(cols))
        for p in M["positions"]:
            cell = lambda v: (", ".join(v) or "none") if isinstance(v, list) else (str(v) or VOID)
            L.append("| " + " | ".join(cell(p.get(c, VOID)) for c in cols) + " |")
    else:
        for p in M["positions"]:
            pd = ",".join(p.get("physical_denominators") or []) or "none"
            L.append(f"  {p['id']:4s} {p['denominator_class']:9s} phys[{pd:5s}] {p['horizon_class']:10s} "
                     f"{p['stock_flow']:5s} sensor:{str(p['sensor_reference'])[:22]:22s} settle:{str(p['physical_settlement'])[:34]}")
    h("COMMON DENOMINATORS  (physical units shared across the 17)")
    L.append(("- " if md else "  ") + f"time: named by {len(s['time_named'])} of {s['n']} (every position has a window; the windows run days to universal)")
    for d in PHYS_DIMS:
        ids = s["per_dim"][d]
        L.append(("- " if md else "  ") + f"{d:3s}: {len(ids)} of {s['n']}  {', '.join(ids) if ids else 'VOID: no position uses it'}")
    L.append(("- " if md else "  ") + f"common to all {s['n']}: {', '.join(s['common']) or 'none besides time'}")
    L.append(("- " if md else "  ") + f"no physical denominator at all: {len(s['no_phys'])} of {s['n']}: {', '.join(s['no_phys'])}")
    h("AXIS DISTRIBUTIONS")
    for a, c in s["dist"].items():
        L.append(("- " if md else "  ") + f"{a}: " + "; ".join(f"{k} {v}" for k, v in c.most_common()))
    L.append(("\n" if md else "") + f"VOID cells: {len(s['voids'])} (kept): " + ", ".join(f"{i}.{a}" for i, a in s["voids"]))
    return "\n".join(L)

# ---------- blanks for blind runners ----------
def blank_matrix(M):
    return {"id": "FR-003-MATRIX-RUNNER", "runner": VOID, "model": VOID, "sealed_utc": VOID, "axes": M["axes"],
            "positions": [{"id": p["id"], "position": p["position"], **{a: VOID for a in M["axes"]}} for p in M["positions"]]}

def blank_terms(T):
    return {"id": "FR-003-TERMS-RUNNER", "runner": VOID, "model": VOID, "sealed_utc": VOID, "dims": T["dims"],
            "rule": T["rule"], "terms": [{"term": t["term"], "conversion": VOID,
                                          "parts": [{"part": VOID, "dim": VOID, "unit": VOID, "welded_by": [], "tag": VOID}]}
                                         for t in T["terms"]]}

# ---------- compare two runners ----------
def compare(a, b):
    L = []
    if "positions" in a:
        pa, pb = {p["id"]: p for p in a["positions"]}, {p["id"]: p for p in b["positions"]}
        axes = [x for x in a["axes"] if x not in ("denominator_as_stated", "time_scope", "cost_bearer", "physical_settlement")]
        tot = agree = 0; split = []
        for i in sorted(set(pa) & set(pb), key=lambda s: int(s[1:])):
            for x in axes:
                va, vb = pa[i].get(x, VOID), pb[i].get(x, VOID)
                if VOID in (va, vb): continue
                tot += 1
                same = (sorted(va) == sorted(vb)) if isinstance(va, list) else (str(va).split(" (")[0] == str(vb).split(" (")[0])
                agree += same
                if not same: split.append(f"{i}.{x}: {va} | {vb}")
        L.append(f"MATRIX AGREEMENT  {agree} of {tot} filled cells ({(agree / tot * 100 if tot else 0):.0f}%); splits {len(split)}")
        L += ["  " + s for s in split]
    else:
        ta, tb = {t["term"]: t for t in a["terms"]}, {t["term"]: t for t in b["terms"]}
        for t in sorted(set(ta) & set(tb)):
            da = {p.get("dim") for p in ta[t]["parts"]} - {VOID}; db = {p.get("dim") for p in tb[t]["parts"]} - {VOID}
            L.append(f"  {t:13s} dims A {sorted(da)}  B {sorted(db)}  shared {sorted(da & db)}  only A {sorted(da - db)}  only B {sorted(db - da)}")
    return "\n".join(L)

def main(a):
    if "--compare" in a:
        i = a.index("--compare"); print(compare(load(a[i + 1]), load(a[i + 2]))); return 0
    tp = a[a.index("--terms") + 1] if "--terms" in a else os.path.join(HERE, "terms_unwelded.json")
    mp = a[a.index("--matrix") + 1] if "--matrix" in a else os.path.join(HERE, "positions_matrix.json")
    T, M = load(tp), load(mp)
    if "--blank-matrix" in a: print(json.dumps(blank_matrix(M), indent=1, ensure_ascii=False)); return 0
    if "--blank-terms" in a: print(json.dumps(blank_terms(T), indent=1, ensure_ascii=False)); return 0
    print(report(T, M, md="--markdown" in a)); return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
