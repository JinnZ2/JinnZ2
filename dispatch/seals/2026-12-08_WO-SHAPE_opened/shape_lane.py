"""written by: Claude (claude-opus-5-5, configured) · WO-SHAPE sealed run · 2026-12-08 · co-authored, CC0
SHAPE lane. Language-free check that two point configurations are the same shape, in any dimension.
"Same shape" = similar: equal after some rotation, reflection, translation and uniform scale.
Reflection counts as same unless case["chirality"] is True; then a mirror-only match reads DIFFERENT
is NOT claimed (determinant test is out of scope here): chirality=True returns NOT_EVALUABLE. [SCOPE]
Steps: (1) invariants: point count, affine dimension, sorted scale-normalised squared distances,
per-point sorted profiles. Any mismatch proves DIFFERENT. (2) exact search for a bijection that
preserves every normalised squared distance (backtracking, profile-pruned). Found -> SAME (proved
to tolerance). Not found -> DIFFERENT (proved: invariants can match on non-congruent sets).
Queries for holding a shape: neighbours(i) = points at the smallest distance; opposite(i) = the
point at the largest distance, if unique.
Tolerance TOL 1e-9 relative to the largest squared distance [CHOICE]. Points must be finite numbers.
Verdicts for {"a": pts, "b": pts, "claim": "SAME"|"DIFFERENT"}: PASS / FAIL / NOT_EVALUABLE."""
import math, sys, json
LANE, TOL, MAXN = "SHAPE", 1e-9, 40

def result(state, reason, **detail):
    return {"lane": LANE, "state": state, "reason": reason, "detail": detail}

def _pts(p):
    if not isinstance(p, list) or len(p) < 2:
        raise ValueError("need a list of at least 2 points")
    d = len(p[0])
    if d < 1 or any(not isinstance(q, list) or len(q) != d for q in p):
        raise ValueError("points must be equal-length coordinate lists")
    out = [[float(x) for x in q] for q in p]
    if any(not math.isfinite(x) for q in out for x in q):
        raise ValueError("non-finite coordinate")
    return out

def _d2(p):
    n = len(p)
    m = [[sum((a - b) ** 2 for a, b in zip(p[i], p[j])) for j in range(n)] for i in range(n)]
    top = max(max(r) for r in m)
    if top == 0:
        raise ValueError("all points coincide")
    return [[x / top for x in r] for r in m]

def affine_dim(p, tol=1e-9):
    base = p[0]; rows = [[x - y for x, y in zip(q, base)] for q in p[1:]]
    rank, cols = 0, len(base)
    rows = [r[:] for r in rows]
    scale = max((abs(x) for r in rows for x in r), default=0) or 1
    for c in range(cols):
        piv = max(range(rank, len(rows)), key=lambda r: abs(rows[r][c]), default=None)
        if piv is None or abs(rows[piv][c]) <= tol * scale:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        for r in range(len(rows)):
            if r != rank:
                f = rows[r][c] / rows[rank][c]
                rows[r] = [x - f * y for x, y in zip(rows[r], rows[rank])]
        rank += 1
    return rank

def _close(x, y):
    return abs(x - y) <= TOL

def _ms_equal(a, b):
    return len(a) == len(b) and all(_close(x, y) for x, y in zip(sorted(a), sorted(b)))

def invariants(p):
    m = _d2(p); n = len(p)
    return {"n": n, "dim": affine_dim(p),
            "multiset": sorted(m[i][j] for i in range(n) for j in range(i + 1, n)),
            "profiles": sorted(tuple(sorted(r)) for r in m), "matrix": m}

def _profiles_equal(a, b):
    return all(_ms_equal(x, y) for x, y in zip(a, b))

def find_bijection(ma, mb):
    n = len(ma)
    pa = [sorted(r) for r in ma]; pb = [sorted(r) for r in mb]
    cand = [[j for j in range(n) if _ms_equal(pa[i], pb[j])] for i in range(n)]
    order = sorted(range(n), key=lambda i: len(cand[i]))
    perm, used = {}, set()
    def go(k):
        if k == n:
            return True
        i = order[k]
        for j in cand[i]:
            if j in used:
                continue
            if all(_close(ma[i][i2], mb[j][j2]) for i2, j2 in perm.items()):
                perm[i] = j; used.add(j)
                if go(k + 1):
                    return True
                del perm[i]; used.discard(j)
        return False
    return dict(perm) if go(0) else None

def compare(a, b):
    a, b = _pts(a), _pts(b)
    if len(a) > MAXN or len(b) > MAXN:
        return "NOT_EVALUABLE", f"more than {MAXN} points (search bound) [SCOPE]", {}
    ia, ib = invariants(a), invariants(b)
    for key in ("n", "dim"):
        if ia[key] != ib[key]:
            return "DIFFERENT", f"{key} differs: {ia[key]} vs {ib[key]}", {}
    if not _ms_equal(ia["multiset"], ib["multiset"]):
        return "DIFFERENT", "pairwise-distance multiset differs", {}
    if not _profiles_equal(ia["profiles"], ib["profiles"]):
        return "DIFFERENT", "per-point distance profiles differ (multiset matched)", {"invariants_matched": "multiset"}
    perm = find_bijection(ia["matrix"], ib["matrix"])
    if perm is None:
        return "DIFFERENT", "invariants match but no distance-preserving bijection exists", {"invariants_matched": "all"}
    return "SAME", "distance-preserving bijection found", {"bijection": perm}

def check(case):
    try:
        if case.get("chirality"):
            return result("NOT_EVALUABLE", "chirality test not built: mirror images read SAME [SCOPE]")
        claim = case.get("claim")
        if claim not in ("SAME", "DIFFERENT"):
            return result("NOT_EVALUABLE", "claim must be SAME or DIFFERENT")
        unknown = set(case) - {"a", "b", "claim", "chirality", "id", "note"}
        if unknown:
            return result("NOT_EVALUABLE", f"unknown keys refused: {sorted(unknown)}")
        measured, why, det = compare(case["a"], case["b"])
    except (ValueError, KeyError, TypeError) as e:
        return result("NOT_EVALUABLE", f"input refused: {e}")
    if measured not in ("SAME", "DIFFERENT"):
        return result("NOT_EVALUABLE", why)
    return result("PASS" if measured == claim else "FAIL", f"measured {measured}: {why}", measured=measured, **det)

def neighbours(p, i):
    m = _d2(_pts(p)); row = [(x, j) for j, x in enumerate(m[i]) if j != i]
    lo = min(x for x, _ in row); return sorted(j for x, j in row if _close(x, lo))

def opposite(p, i):
    m = _d2(_pts(p)); row = [(x, j) for j, x in enumerate(m[i]) if j != i]
    hi = max(x for x, _ in row); far = [j for x, j in row if _close(x, hi)]
    return far[0] if len(far) == 1 else None

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: python3 -I shape_lane.py case.json"); sys.exit(2)
    r = check(json.load(open(sys.argv[1]))); print(json.dumps(r)); sys.exit({"PASS": 0, "FAIL": 1}.get(r["state"], 3))
