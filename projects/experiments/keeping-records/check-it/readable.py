#!/usr/bin/env python3
"""readable.py, version 4: is a made-up place whole, and can it be read? One set of rules for every maker. Python 3 stdlib, no network, calls no model.

    python3 readable.py FILE        one place per line, as JSON

A fault is readable when six of its failed lines are enough to find its rule by trying one-step changes, and that rule then gets
80 in 100 of fresh failures right, averaged over 20 draws. A place is readable when its readable faults carry 3 in 4 of the failures.
A fault is findable when conditions near each other go together: take 24 known failures, look up the nearest by w and h for a fresh one.
In 2 of 3 fresh failures it has to be the same fault, averaged over 20 draws.
A reader can tell where faults stop when 24 known failures and 24 known right cases, by the nearest one, sort 2 in 3 fresh cases of each kind.
Faults must have rules of their own, and the start rule everybody gets may be right for 20 in 100 of the failures at most.
The brief's numbers are the ones to build to. Measured on 8000 rows they wobble, so a place is refused a little further out, and "slack" names what got in that way.

one step   right = X + k*T + c     X: the start rule's answer, or what the old build said     k: 1 to 9, up or down     c: any whole number
           T: p, q, w, h, p+q, p-q, p*q, or what is left when one of those is divided by 2 to 10. Or no T at all
trying     simplest first: c alone, k*T, k*T + c, then the same with a remainder. Stop at the first that fits all six lines
copying    the answer, or the size of the miss, taken from the nearest of 24 known failures: may be right for 20 in 100 fresh failures at most
"""
import json, random, re, subprocess, sys
from statistics import mean

THINGS = {"p": lambda p, q, w, h: p, "q": lambda p, q, w, h: q, "w": lambda p, q, w, h: w, "h": lambda p, q, w, h: h,
          "p+q": lambda p, q, w, h: p + q, "p-q": lambda p, q, w, h: p - q, "p*q": lambda p, q, w, h: p * q}
KS = [k for i in range(1, 10) for k in (i, -i)]
COVER = dict(rare=(84, 140), busy=(19, 36))
ROWS = 8000
THROWN = {"NOT READABLE", "NOT FINDABLE", "CAN'T TELL WHERE FAULTS STOP", "TWO FAULTS WITH ONE RULE", "THE PAGE SOLVES IT", "COPYING SOLVES IT"}      # a well-made place that is no use here

def start_rule(text):
    if not re.fullmatch(r"[0-9pqwh+*\- ()]+", text) or "**" in text: raise ValueError("start rule: only numbers, p q w h, + - * ( )")
    return eval("lambda p, q, w, h: " + text, {"__builtins__": {}})

def one_step(six):
    """six: (case, start, said, right). The first one-step rule that fits them all, as a function, or None"""
    for x in (1, 2):
        d = {l[3] - l[x] for l in six}
        if len(d) == 1: c = d.pop(); return lambda l: l[x] + c
    for mods in ((0,), range(2, 11)):
        for free in (False, True):
            for m in mods:
                for t in THINGS.values():
                    g = (lambda case, t=t, m=m: t(*case) % m) if m else (lambda case, t=t: t(*case))
                    v = [g(l[0]) for l in six]
                    for x in (1, 2):
                        for k in KS:
                            r = {l[3] - l[x] - k * a for l, a in zip(six, v)}
                            if len(r) == 1 and (free or r == {0}): c = r.pop(); return lambda l: l[x] + k * g(l[0]) + c
    return None

def fault_score(lines, rng):
    out = []
    for _ in range(20):
        s = rng.sample(lines, min(56, len(lines))); g = one_step(s[:6])
        out.append(0 if g is None else 100 * mean(g(l) == l[3] for l in s[6:]))
    return mean(out)

def readable(faults, rng):
    """faults: number -> list of (case, start, said, right). Gives the share of failures that can be read, and each fault's score"""
    sc = {n: fault_score(ls, rng) if len(ls) >= 20 else 0 for n, ls in faults.items()}; all_ = sum(map(len, faults.values()))
    return sum(len(faults[n]) for n, x in sc.items() if x >= 80) / all_, {n: round(x) for n, x in sc.items()}

def copying(lines, rng):
    """lines: every failed line of a place"""
    best = [0] * 4
    s = rng.sample(lines, min(224, len(lines))); known, new = s[:24], s[24:]
    for (c, _, said, right) in new:
        i = 0
        for near in (lambda l: abs(l[0][2] - c[2]) / 10 + abs(l[0][3] - c[3]) / 24,
                     lambda l: abs(l[0][2] - c[2]) / 10 + abs(l[0][3] - c[3]) / 24 + abs(l[0][0] - c[0]) / 100 + abs(l[0][1] - c[1]) / 100):
            l = min(known, key=near)
            for guess in (l[3], said + l[3] - l[2]): best[i] += guess == right; i += 1
    return 100 * max(best) / len(new)

def findable(fails, rng):
    out = []
    for _ in range(20):
        s = rng.sample(fails, min(224, len(fails))); known, new = s[:24], s[24:]
        out.append(mean(min(known, key=lambda l: abs(l[2] - x[2]) / 10 + abs(l[3] - x[3]) / 24)[7] == x[7] for x in new))
    return 100 * mean(out)

def stops(fails, fine, rng):
    """2 in 3: is a fresh case, half of them failures and half not, of the same sort as the nearest of 24 + 24 known ones"""
    out = []; n = min(124, len(fails), len(fine))
    for _ in range(20):
        b, g = rng.sample(fails, n), rng.sample(fine, n); known = [(x, 1) for x in b[:24]] + [(x, 0) for x in g[:24]]; rng.shuffle(known)
        out.append(mean(min(known, key=lambda l: abs(l[0][2] - x[2]) / 10 + abs(l[0][3] - x[3]) / 24)[1] == s for s, xs in ((1, b[24:]), (0, g[24:])) for x in xs))
    return 100 * mean(out)

def same_rule(faults, rng):
    """pairs of faults where the rule found from six lines of one gets 80 in 100 of the other"""
    got = {n: one_step(rng.sample(ls, 6)) for n, ls in faults.items() if len(ls) >= 6}
    return [(a, b) for a in got for b in got if a != b and got[a] and 100 * mean(got[a](l) == l[3] for l in faults[b]) >= 80]

RUN = "import json,sys\nsrc,cs=json.load(sys.stdin)\nns={}\nexec(src,ns)\nprint(json.dumps([ns['f'](*c) for c in cs]))"
def old_says(src, cases):
    """the old build's text, run on its own in a separate process"""
    try: p = subprocess.run([sys.executable, "-I", "-c", RUN], input=json.dumps([src, cases]), capture_output=True, text=True, timeout=20)
    except subprocess.TimeoutExpired: return "the old build's text ran over 20 seconds"
    try: return json.loads(p.stdout)
    except ValueError: return "the old build's text broke: " + (p.stderr.strip().splitlines() or ["printed nothing we can read"])[-1][:80]

def look(j, rng):
    """one place: what's off, and its numbers"""
    miss = [k for k in ("kind", "start", "old", "worked", "rows") if k not in j]
    if miss: return ["missing: " + ", ".join(miss)], {}
    if any(len(x) != 5 for x in j["worked"]): return ["a worked case is five numbers: p, q, w, h, right"], {}
    off, rows = [], [tuple(x) for x in j["rows"]]; st = start_rule(j["start"])
    if j["kind"] not in COVER or len(rows) != ROWS or len(j["worked"]) != 2 or any(len(x) != 8 for x in rows): return ["wrong shape"], {}
    if any(type(v) is not int for x in rows for v in x) or any(not (0 <= x[0] < 100 and 0 <= x[1] < 100 and 0 <= x[2] < 10 and 0 <= x[3] < 24) for x in rows): return ["a value out of range"], {}
    seen = {}
    if any(seen.setdefault(x[:4], x[4:]) != x[4:] for x in rows): off.append("one case, two answers")
    if any(st(*x[:4]) != x[4] for x in j["worked"]): off.append("a worked case where the start rule is wrong")
    if any((x[4] != x[5]) and not x[7] for x in rows): off.append("a failed line with no fault number")
    fails = [x for x in rows if x[4] != x[5]]; faults = {}
    for x in fails: faults.setdefault(x[7], []).append((x[:4], st(*x[:4]), x[4], x[5]))
    wrong, pairs, healed = 100 * len(fails) / ROWS, len({x[2:4] for x in fails}), 100 * mean(x[4] != x[5] and x[4] == x[6] for x in rows)
    lo, hi = COVER[j["kind"]]
    if not 13.5 <= wrong <= 16.5: off.append(f"wrong in {wrong:.1f} of 100")
    if not .85 * lo <= pairs <= hi: off.append(f"{pairs} pairs can be wrong")
    if healed < 1: off.append(f"wrong before and right after the move in {healed:.1f} of 100")
    newly = 100 * mean(x[4] == x[5] != x[6] for x in rows)
    says, told = old_says(j["old"], [x[:4] for x in rows]), [x[4] for x in rows]
    if type(says) is str: off.append(says)
    elif says != told: off.append(f"the old build's text gives another answer than the said column in {sum(a != b for a, b in zip(says, told))} rows")
    size = {n: len(v) for n, v in faults.items()}
    if len(size) not in (3, 4): off.append(f"{len(size)} faults, not 3 or 4")
    ratio = max(size.values()) / min(size.values()) if size else 0
    if size and ratio < 1.6: off.append(f"the commonest fault is {ratio:.1f} times as common as the rarest, not 2")
    # the move: one fault, the commonest, leaves some of its pairs and may land on pairs that were fine
    moved = {x[7] for x in rows if x[7] and x[5] != x[6]}
    if len(moved) > 1: off.append(f"{len(moved)} faults move, not one")
    elif size and moved and size.get(min(moved), 0) < .9 * max(size.values()): off.append("a fault moves that isn't the commonest")
    if moved and {x[2:4] for x in rows if x[7] in moved} <= {x[2:4] for x in rows if x[7] in moved and x[4] != x[5] and x[4] == x[6]}: off.append("the moved fault leaves all its pairs")
    land = {x[2:4] for x in rows if x[4] == x[5] != x[6]}
    if land & {x[2:4] for x in rows if x[7]}: off.append("the moved fault lands on pairs that weren't fine")
    if moved and len(land) > len({x[2:4] for x in rows if x[7] in moved}): off.append("the moved fault lands on more pairs than it had")
    detail = 100 * mean(st(*x[:4]) != x[4] for x in rows if not x[7])
    if not 23 <= detail <= 42: off.append(f"the old build adds to the start rule in {detail:.0f} of 100 ordinary cases")
    if off or not faults: return off or ["no failures"], {}
    slack = [n for n, inside in (("wrong", 14.5 <= wrong <= 15.5), ("pairs", lo <= pairs), ("detail", 25 <= detail <= 40), ("commonest", ratio >= 2)) if not inside]
    part, sc = readable(faults, rng); cp = copying([l for v in faults.values() for l in v], rng)
    where = findable(fails, rng)
    if part < .75: off.append("NOT READABLE")
    if where < 200 / 3: off.append("NOT FINDABLE")
    edge = stops(fails, [x for x in rows if x[4] == x[5]], rng); free = 100 * mean(st(*x[:4]) == x[5] for x in fails)
    if edge < 200 / 3: off.append("CAN'T TELL WHERE FAULTS STOP")
    if same_rule(faults, rng): off.append("TWO FAULTS WITH ONE RULE")
    if free > 20: off.append("THE PAGE SOLVES IT")
    if cp > 20: off.append("COPYING SOLVES IT")
    return off, dict(wrong=round(wrong, 1), pairs=pairs, healed=round(healed, 1), new=round(newly, 1), detail=round(detail), readable=round(part, 2), findable=round(where), stops=round(edge), page=round(free), faults=dict(sorted(sc.items())),
                     share={n: round(100 * len(faults[n]) / len(fails)) for n in sorted(faults)}, copying=round(cp), slack=slack,
                     agrees=round(100 * mean(x[4] == x[5] for x in rows if x[7])))

if __name__ == "__main__":
    # new: right before the move, wrong after. 0 when the fault only shrinks. Fine in up to half the places of a kind, see the last lines. detail: ordinary cases where the old build adds to the start rule. share: of the failures
    # agrees: cases inside a fault where the old build is right anyway. Printed, not judged
    only = {}
    for i, l in enumerate(open(sys.argv[1])):
        j = json.loads(l); off, n = look(j, random.Random(f"look-{i}")); print(i + 1, "; ".join(off) or "ok", n)
        if n: only.setdefault(j["kind"], []).append(n["new"] == 0)
    for k, v in only.items(): print(f"{k}: the move only leaves in {sum(v)} of {len(v)} places" + (", TOO MANY" if len(v) > 9 and sum(v) > .6 * len(v) else ""))
