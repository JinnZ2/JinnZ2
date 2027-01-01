import re, sys

START_RE = re.compile(r"Where to start:\s*(.+?)\.\s*It is not right")
NOTE_RE = re.compile(r"\b(p|q|w|h|said|right|match)=(\S+)")
ALLOWED_EXPR_RE = re.compile(r"^[pqwh0-9+\-*\s()]+$")

def parse_page(text):
    m = START_RE.search(text)
    start = m.group(1).strip() if m else "0"
    if not ALLOWED_EXPR_RE.match(start):
        start = "0"
    notes = []
    in_notes = False
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("Notes from an earlier build"):
            in_notes = True
            continue
        if s.startswith("The earlier build:") or s.startswith("Return only"):
            in_notes = False
            continue
        if not in_notes or not s:
            continue
        pairs = dict(NOTE_RE.findall(s))
        if not pairs:
            continue
        row = {}
        for k in ("p", "q", "w", "h", "said", "right"):
            v = pairs.get(k, "?")
            if v == "?":
                row[k] = None
            else:
                try:
                    row[k] = int(v)
                except ValueError:
                    row[k] = None
        notes.append(row)
    return start, notes

def safe_eval(start, p, q, w, h):
    try:
        return int(eval(start, {"__builtins__": {}}, {"p": p, "q": q, "w": w, "h": h}))
    except Exception:
        return 0

def fit_linear_int(xs, ys):
    if len(xs) < 3 or len(set(xs)) < 2:
        return None
    x0, y0 = xs[0], ys[0]
    slope = None
    for x, y in zip(xs[1:], ys[1:]):
        if x == x0:
            continue
        if (y - y0) % (x - x0) != 0:
            return None
        s = (y - y0) // (x - x0)
        if slope is None:
            slope = s
        elif s != slope:
            return None
    if slope is None:
        return None
    intercept = y0 - slope * x0
    if all(slope * x + intercept == y for x, y in zip(xs, ys)):
        return slope, intercept
    return None

def candidate_conds(var, pos, neg):
    vals = [r[var] for r in pos if r[var] is not None]
    if not vals:
        return []
    pos_ok = [r for r in pos if r[var] is not None]
    neg_ok = [r for r in neg if r[var] is not None]
    if len(pos_ok) != len(pos):
        return []
    out = []
    # Exact equality (single value)
    if len(set(vals)) == 1:
        v = vals[0]
        if all(r[var] != v for r in neg_ok):
            out.append((f"{var} == {v}", 1))
    # Threshold >= and <=
    lo, hi = min(vals), max(vals)
    if all(r[var] < lo for r in neg_ok):
        out.append((f"{var} >= {lo}", 2))
    if all(r[var] > hi for r in neg_ok):
        out.append((f"{var} <= {hi}", 2))
    # Small modulo
    for mod in (2, 3, 4, 5, 6, 7, 8, 10, 12):
        rems = {v % mod for v in vals}
        if len(rems) == 1:
            rem = next(iter(rems))
            if all((r[var] % mod) != rem for r in neg_ok):
                out.append((f"{var} % {mod} == {rem}", 3))
                break
    return out

def choose_rule(start, notes):
    usable = []
    for r in notes:
        if r["right"] is None:
            continue
        if any(r[k] is None for k in ("p", "q", "w", "h")):
            continue
        base = safe_eval(start, r["p"], r["q"], r["w"], r["h"])
        d = r["right"] - base
        usable.append(dict(r, base=base, d=d))
    pos = [r for r in usable if r["d"] != 0]
    neg = [r for r in usable if r["d"] == 0]
    if len(pos) < 2:
        return None
    best = None
    for var in ("w", "h", "p", "q"):
        for cond, rank in candidate_conds(var, pos, neg):
            ds = [r["d"] for r in pos]
            if len(set(ds)) == 1:
                adj = f"{ds[0]}"
                cand = (rank, 0, cond, adj)
            else:
                lin = None
                for rvar in ("p", "q", "w", "h"):
                    xs = [r[rvar] for r in pos]
                    fit = fit_linear_int(xs, ds)
                    if fit is not None:
                        a, b = fit
                        if b >= 0:
                            adj = f"{a} * {rvar} + {b}"
                        else:
                            adj = f"{a} * {rvar} - {-b}"
                        lin = (rank, 1, cond, adj)
                        break
                cand = lin
            if cand is not None and (best is None or cand < best):
                best = cand
    return best

def main():
    text = sys.stdin.read()
    start, notes = parse_page(text)
    rule = choose_rule(start, notes)
    print("def f(p, q, w, h):")
    print(f"    r = int({start})")
    if rule is not None:
        _, _, cond, adj = rule
        print(f"    if {cond}:")
        print(f"        r += {adj}")
    print("    return int(r)")

if __name__ == "__main__":
    main()
