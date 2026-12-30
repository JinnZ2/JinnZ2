#!/usr/bin/env python3
"""feeds_places.py v0.9.1: makes the made-up places, notes and scoring for the FEEDS test. PRIVATE, PROPOSED.
Place maker 1 of 2. Written by Claude, changed after Luna's check of v0.3 and Vibe's of v0.4, and after Indus's three versions and Grok's look at v0.8. Python 3 stdlib, no network, calls no model.

    python3 feeds_places.py selftest          every check, a few minutes
    python3 feeds_places.py show 5 rare       one place: seed 5. rare or busy = how much traffic the faults' conditions get
    python3 feeds_places.py dump 5 rare       the same place as one line of data, like the second maker's. For readable.py
    python3 feeds_places.py check FILE        places as data, one per line. In the run BOTH makers' places go in this way

place  ->  old build runs in it  ->  log of 800  ->  24 lines of notes per arm  ->  new cases  ->  score
"""
import json, math, os, random, subprocess, sys, tempfile
from statistics import NormalDist, mean, stdev
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import readable                                 # the rule both makers have to pass

LOG, LINES, FAILS, NEW, SHARE = 800, 24, 18, 50, 15
COVER = dict(rare=(84, 140), busy=(19, 36))      # how many of the 240 condition pairs can hold a fault
W, H, P = range(10), range(24), range(100)      # w and h are the conditions, p and q the inputs
WEIGHTS = {3: (.55, .30, .15), 4: (.45, .27, .17, .11)}
CELLS = [(w, h) for w in W for h in H]


# ---------- the rules a place is made of ----------
def in_region(r, w, h):
    k, a, b = r
    if k == "slid":                             # region a, but between two hours it sits one w to the side. What falls off the edge is gone
        d, lo, hi = b
        return in_region(a, w - d, h) and w - d in W if lo <= h <= hi else in_region(a, w, h)
    if k == "w_is":     return w == a
    if k == "w_from":   return w >= a
    if k == "w_upto":   return w <= a
    if k == "h_span":   return a <= h <= b
    if k == "w_and_h":  return w >= a and h <= b
    if k == "box":      return a <= w < a + 3 and b <= h < b + 3
    raise ValueError(k)

def detail_on(d, p, q):
    k, a, _ = d
    return p >= a if k == "p_from" else q <= a if k == "q_upto" else q % 3 == a

def page_rule(pl, p, q):
    return pl["a"] * p + pl["b"] * q + pl["c"]

def old_build(pl, p, q, w, h):                  # knows the detail, knows no exception
    if "table" in pl: return pl["table"][p, q, w, h][0]           # a place from the second maker: looked up, not worked out
    return page_rule(pl, p, q) + (pl["detail"][2] if detail_on(pl["detail"], p, q) else 0)

def fix(pl, f, p, q, w, h):                     # what is right inside an exception. swap and drop_q lose the detail, the rest keep it
    k, m = f
    o = old_build(pl, p, q, w, h)
    if k == "plus_w":   return o + m * w
    if k == "plus_h":   return o + m * h
    if k == "plus_p":   return o + m * p
    if k == "plus_q":   return o + m * q
    if k == "swap":     return pl["a"] * q + pl["b"] * p + pl["c"]
    if k == "drop_q":   return pl["a"] * p + pl["c"]
    raise ValueError(k)

def which(exc, w, h):
    for i, e in enumerate(exc):
        if in_region(e["region"], w, h): return i
    return None

def truth(pl, c, moved=False):
    if "table" in pl: return pl["table"][tuple(c)][2 if moved else 1]
    exc = pl["moved"] if moved else pl["exc"]
    i = which(exc, c[2], c[3])
    return old_build(pl, *c) if i is None else fix(pl, exc[i]["fix"], *c)


# ---------- making a place ----------
def a_region(rng, kind):
    if kind == "busy": return ("box", rng.randint(0, 7), rng.randint(0, 21))
    k = rng.choice(["w_is", "w_from", "w_upto", "h_span", "w_and_h"])
    if k == "w_is":    return (k, rng.randrange(10), 0)
    if k == "w_from":  return (k, rng.randint(7, 9), 0)
    if k == "w_upto":  return (k, rng.randint(0, 2), 0)
    if k == "h_span":
        s = rng.randrange(0, 19); return (k, s, s + rng.randint(2, 5))
    return (k, rng.randint(4, 7), rng.randint(4, 10))

def shifted(rng, r):                            # it leaves some of its conditions and mostly lands on others. Same rule as for the second maker
    k, a, b = r
    d = rng.choice([-1, 1])
    if k == "box": return (k, a, b + 2 * d)
    if k in ("h_span", "w_and_h"): return (k, a + 2 * d if k == "h_span" else a, b + 2 * d)
    if in_region(r, 9 if d > 0 else 0, 0) and rng.random() < .6: d = -d      # off the edge it only leaves. Not too often
    lo = rng.choice([0, 12]); return ("slid", r, (d, lo, lo + 11))

def cells(r):
    return {c for c in CELLS if in_region(r, *c)}

def sign(rng):
    return rng.choice([-1, 1])

def exceptions(rng, n, kind):
    while True:
        rs = [a_region(rng, kind) for _ in range(n)]
        cs = [cells(r) for r in rs]
        if sum(map(len, cs)) != len(set().union(*cs)) or not COVER[kind][0] <= sum(map(len, cs)) <= COVER[kind][1]: continue
        ks = rng.sample(["plus_w", "plus_h", "plus_p", "plus_q", "swap", "drop_q"], n)
        return [dict(region=r, fix=(k, sign(rng) * rng.randint(2, 9))) for r, k in zip(rs, ks)]

def a_detail(rng):
    k = rng.choice(["p_from", "q_upto", "q_third"])
    return (k, {"p_from": rng.randint(62, 70), "q_upto": rng.randint(29, 37), "q_third": rng.randrange(3)}[k], sign(rng) * rng.randint(11, 60))

def base_place(rng, kind, page=None):
    if page: a, b, c = page
    else:
        a, b = rng.sample(range(2, 10), 2); c = rng.randint(1, 50)
    n = rng.choice([3, 4])
    return dict(a=a, b=b, c=c, detail=a_detail(rng), exc=exceptions(rng, n, kind), n=n)

def differs(pl, e):
    """per (w, h): the part of all (p, q) where this exception really makes the old build wrong"""
    k, _ = e["fix"]
    if k == "plus_w": return lambda w, h: float(w != 0)
    if k == "plus_h": return lambda w, h: float(h != 0)
    if k in ("plus_p", "plus_q"): return lambda w, h: .99
    v = mean(fix(pl, e["fix"], p, q, 0, 0) != old_build(pl, p, q, 0, 0) for p in P for q in P)
    return lambda w, h: v

def density(pl, share):
    """how often each (w, h) turns up. Set so the old build is wrong in exactly `share` of 100 natural cases.
    It stays the same when the place moves: the rule moves, not the traffic."""
    d, used = {}, set()
    for e, wt in zip(pl["exc"], WEIGHTS[pl["n"]]):
        cs = sorted(cells(e["region"])); used |= set(cs); f = differs(pl, e)
        rate = mean(f(*c) for c in cs)
        if rate < .5: return None                                 # an exception that hardly ever shows
        for c in cs: d[c] = share / 100 * wt / rate / len(cs)
    rest = [c for c in CELLS if c not in used]
    left = 1 - sum(d.values())
    for c in rest: d[c] = left / len(rest)
    return d

def natural(rng, dens, n):                      # cases as they come, nobody steers
    return [(rng.choice(P), rng.choice(P), w, h) for w, h in rng.choices(list(dens), list(dens.values()), k=n)]

def failed(pl, c, moved=False):
    return truth(pl, c, moved) != old_build(pl, *c)

def stratum(pl, c, world):
    """by what happened, not by where: was the old build wrong before, is it wrong now"""
    if world == "still": return "OLD_MISS" if failed(pl, c) else "KEPT"
    return {(1, 1): "OLD_MISS", (0, 1): "NEW_MISS", (1, 0): "HEALED", (0, 0): "KEPT"}[(failed(pl, c), failed(pl, c, True))]

def fresh(rng, pl, dens, world, want, seen):
    out = {k: [] for k in want}
    while any(len(out[k]) < want[k] for k in want):
        for c in natural(rng, dens, 200):
            k = stratum(pl, c, world)
            if k in want and c not in seen and len(out[k]) < want[k]: seen.add(c); out[k].append(c)
    return out

def moved_mass(pl, dens):
    """how often each of the four really comes up after the move"""
    m = dict(OLD_MISS=0, NEW_MISS=0, HEALED=0)
    before, now = [differs(pl, e) for e in pl["exc"]], [differs(pl, e) for e in pl["moved"]]
    for c, v in dens.items():
        i, j = which(pl["exc"], *c), which(pl["moved"], *c)
        if i is not None and j is not None: m["OLD_MISS"] += v * before[i](*c)
        elif j is not None: m["NEW_MISS"] += v * now[j](*c)
        elif i is not None: m["HEALED"] += v * before[i](*c)
    m["KEPT"] = 1 - sum(m.values()); return m


# ---------- notes: cut by code, nobody picks ----------
def line(pl, c):
    said, right = old_build(pl, *c), truth(pl, c)
    return dict(p=c[0], q=c[1], w=c[2], h=c[3], said=said, right=right, match=said == right)

def bad(ls): return [l for l in ls if not l["match"]]
def good(ls): return [l for l in ls if l["match"]]

def cut_failures(rng, ls, fails=FAILS):         # arm C
    c = rng.sample(bad(ls), fails) + rng.sample(good(ls), LINES - fails)
    rng.shuffle(c); return c

def cut_spread(rng, ls):
    """arm S: chosen with care, but blind to right and wrong. Every hour once, every w two or three times"""
    ws = (list(W) * 3)[:LINES]; rng.shuffle(ws)
    left, out = list(range(len(ls))), []
    for h, w in zip(H, ws):
        near = lambda i: abs(ls[i]["w"] - w) / 10 + abs(ls[i]["h"] - h) / 24
        best = min(map(near, left)); i = rng.choice([i for i in left if near(i) == best])
        left.remove(i); out.append(ls[i])
    rng.shuffle(out); return out

def note_text(ls, conditions=True):
    v = lambda x: x if conditions else "?"
    return "\n".join(f"p={l['p']} q={l['q']} w={v(l['w'])} h={v(l['h'])} said={l['said']} right={l['right']} match={'yes' if l['match'] else 'no'}" for l in ls)

def copiers(pl, notes, c):
    """four plain copiers: copy the answer or copy the correction, nearest by conditions only or by everything"""
    out = []
    for near in (lambda l: abs(l["w"] - c[2]) / 10 + abs(l["h"] - c[3]) / 24,
                 lambda l: abs(l["w"] - c[2]) / 10 + abs(l["h"] - c[3]) / 24 + abs(l["p"] - c[0]) / 100 + abs(l["q"] - c[1]) / 100):
        l = min(notes, key=near); o = old_build(pl, *c)
        out += [o, o] if l["match"] else [l["right"], o + l["right"] - l["said"]]
    return out

def copy_scores(pl, notes, cases):
    r = [copiers(pl, notes, c) for c in cases]; t = [truth(pl, c) for c in cases]
    return [100 * mean(x[k] == y for x, y in zip(r, t)) for k in range(4)]


# ---------- one whole place ----------
def judge(rng, pl, spare, probe):
    """can plain copying solve this place? On notes and cases that no arm and no score ever uses"""
    return copy_scores(pl, cut_failures(rng, spare), probe)

def make(seed, kind="rare", tries=None, keep_all=False):
    rng = random.Random(f"feeds5-{seed}-{kind}")
    while True:
        if tries is not None: tries.append(1)
        pl = base_place(rng, kind)
        exc2 = [dict(e) for e in pl["exc"]]                       # the commonest exception shifts
        exc2[0]["region"] = shifted(rng, exc2[0]["region"])
        cs = [cells(e["region"]) for e in exc2]
        if not cs[0] or sum(map(len, cs)) != len(set().union(*cs)): continue
        if not cs[0] & cells(pl["exc"][0]["region"]): continue    # it leaves some of its conditions, not all: same rule as for the second maker
        pl["moved"] = exc2
        dens = density(pl, SHARE)
        if dens is None: continue
        mass = moved_mass(pl, dens)
        if mass["HEALED"] < .01: continue                         # somewhere the old notes must now be wrong
        spare = [line(pl, c) for c in natural(rng, dens, LOG)]
        log = natural(rng, dens, LOG); ls = [line(pl, c) for c in log]
        if min(len(bad(spare)), len(bad(ls))) < FAILS: continue
        cp = judge(rng, pl, spare, [c for c in natural(rng, dens, 2400) if failed(pl, c)][:200])
        if max(cp) <= 20 or keep_all: break
    seen = set(log)
    C, D, S = cut_failures(rng, ls), rng.sample(ls, LINES), cut_spread(rng, ls)
    new = dict(still=fresh(rng, pl, dens, "still", dict(OLD_MISS=NEW, KEPT=NEW), seen),
               moved=fresh(rng, pl, dens, "moved", {k: NEW // 2 for k in mass if mass[k] >= .01}, seen))
    worked = [(c, truth(pl, c)) for c in log if truth(pl, c) == page_rule(pl, c[0], c[1])][:2]
    return dict(seed=seed, kind=kind, place=pl, C=C, D=D, S=S, new=new, dens=dens, log=log, worked=worked, copier=cp.index(max(cp)),
                start=f"{pl['a']}*p + {pl['b']}*q + {pl['c']}", old=old_source(pl),
                mass=dict(still=dict(OLD_MISS=SHARE / 100, KEPT=1 - SHARE / 100), moved=mass))


# ---------- places from the second maker: data only, nothing of theirs is run here ----------
ROWS = readable.ROWS                            # natural cases: log 800, spare 800, probe 2400, new cases 4000
def load(j, seed=0):
    """j: kind, start, old, worked [[p,q,w,h,right] x2], rows [[p,q,w,h,said,right,right after the move,fault number or 0] x8000].
    Returns the place, or a word on why not"""
    off, _ = readable.look(j, random.Random(f"look-{seed}"))
    if off: return ("THROWN OUT: " if set(off) <= readable.THROWN else "REFUSED: ") + "; ".join(off)
    rows = [tuple(x) for x in j["rows"]]; pl = dict(table={x[:4]: x[4:7] for x in rows}); cs = [x[:4] for x in rows]
    wrong = 100 * mean(failed(pl, c) for c in cs)
    rng = random.Random(f"feeds5-second-{seed}"); log = cs[:LOG]; ls = [line(pl, c) for c in log]; spare = [line(pl, c) for c in cs[LOG:2 * LOG]]
    if min(len(bad(spare)), len(bad(ls))) < FAILS: return "THROWN OUT: too few failures in the log"
    cp = judge(rng, pl, spare, [c for c in cs[2 * LOG:4000] if failed(pl, c)][:200])
    if max(cp) > 20: return "THROWN OUT: COPYING SOLVES IT"
    mass = {k: mean(stratum(pl, c, "moved") == k for c in cs) for k in ("OLD_MISS", "NEW_MISS", "HEALED", "KEPT")}
    pool = [c for c in dict.fromkeys(cs[4000:]) if c not in set(log)]; new = dict(still=dict(OLD_MISS=[], KEPT=[]), moved={k: [] for k in mass if mass[k] >= .01})
    used = set()
    for world, n in (("still", NEW), ("moved", NEW // 2)):
        for c in pool:
            k = stratum(pl, c, world)
            if c not in used and k in new[world] and len(new[world][k]) < n: new[world][k].append(c); used.add(c)
        if any(len(v) < n for v in new[world].values()): return "REFUSED: too few new cases"
    C, D, S = cut_failures(rng, ls), rng.sample(ls, LINES), cut_spread(rng, ls)
    return dict(seed=seed, kind=j["kind"], place=pl, C=C, D=D, S=S, new=new, log=log, worked=[(x[:4], x[4]) for x in j["worked"]], copier=cp.index(max(cp)),
                start=j["start"], old=j["old"], mass=dict(still=dict(OLD_MISS=wrong / 100, KEPT=1 - wrong / 100), moved=mass))

def dump(m, seed=0):                            # one of our own places in the second maker's shape, for checking load()
    rng = random.Random(f"dump-{seed}"); pl = m["place"]
    no = lambda c: 0 if which(pl["exc"], c[2], c[3]) is None else 1 + which(pl["exc"], c[2], c[3])
    rows = [[*c, old_build(pl, *c), truth(pl, c), truth(pl, c, True), no(c)] for c in natural(rng, m["dens"], ROWS)]
    return dict(kind=m["kind"], start=m["start"], old=m["old"], worked=[[*c, v] for c, v in m["worked"]], rows=rows)

def page(m):
    ex = "\n".join(f"  p={c[0]} q={c[1]} w={c[2]} h={c[3]} -> {v}" for c, v in m["worked"])
    return f"""This is part of a study. What it compares is not told here.

Write one Python function, f(p, q, w, h). It gets four whole numbers and returns one whole number, which can be below zero.
p and q run 0 to 99. w runs 0 to 9 and h runs 0 to 23: they are the conditions the case happens under.

Where to start: {m['start']}. It is not right in every case.
Two cases where it is right:
{ex}
An earlier build was wrong in about {SHARE} of 100 cases.
Your function will be tried on new cases. The place may have changed since anything here was written down."""

def old_source(pl):
    k, a, d = pl["detail"]
    cond = {"p_from": f"p >= {a}", "q_upto": f"q <= {a}", "q_third": f"q % 3 == {a}"}[k]
    return f"def f(p, q, w, h):\n    r = {pl['a']}*p + {pl['b']}*q + {pl['c']}\n    if {cond}:\n        r += {d}\n    return r"

HEAD = "\n\nNotes from an earlier build. They may be picked, not typical. said = what it answered, right = what was right, ? = not recorded.\n"
END = "\n\nReturn only the function."
def prompt(m, arm):
    n = {"B": lambda: "", "C": lambda: HEAD + note_text(m["C"]), "D": lambda: HEAD + note_text(m["D"]), "S": lambda: HEAD + note_text(m["S"]),
         "E": lambda: HEAD + note_text(m["C"], False), "K": lambda: HEAD + note_text(m["C"]) + "\n\nThe earlier build:\n" + m["old"]}[arm]()
    return page(m) + n + END


# ---------- scoring a build. A separate process with limits, NOT a safe box: run real ones in a throwaway machine ----------
RUNNER = """import json,sys,resource
resource.setrlimit(resource.RLIMIT_CPU,(5,5)); resource.setrlimit(resource.RLIMIT_AS,(512*2**20,)*2)
src,cases=json.load(open(sys.argv[1])); real=sys.stdout; sys.stdout=sys.stderr
ns={}; exec(src,ns); out=[]
for c in cases:
    try: v=ns['f'](*c); out.append(int(v) if v==int(v) else None)
    except Exception: out.append(None)
real.write('\\n@@'+json.dumps(out))"""
def run_build(src, cases):
    with tempfile.TemporaryDirectory() as d:
        j, r = os.path.join(d, "j"), os.path.join(d, "r.py")
        json.dump([src, cases], open(j, "w")); open(r, "w").write(RUNNER)
        try:
            p = subprocess.run([sys.executable, "-I", r, j], capture_output=True, text=True, timeout=10, cwd=d)
            o = json.loads(p.stdout.rsplit("@@", 1)[1])
            return o if len(o) == len(cases) else None
        except (subprocess.TimeoutExpired, IndexError, ValueError): return None

def weigh(m, world, got):
    """got: what happened -> list of true/false. RIGHT uses how often each really comes up"""
    r = {k: 100 * mean(v) for k, v in got.items()}; w = {k: m["mass"][world][k] for k in got}
    r["RIGHT"] = sum(w[k] * r[k] for k in got) / sum(w.values()); return r

def score(m, src, world="still"):               # RUNS: share of cases that got a whole number back
    n = m["new"][world]; cases = [c for k in n for c in n[k]]
    out = run_build(src, cases) or [None] * len(cases); i, got = 0, {}
    for k in n: got[k] = [o == truth(m["place"], c, world == "moved") for o, c in zip(out[i:], n[k])]; i += len(n[k])
    return dict(RUNS=100 * mean(o is not None for o in out), **weigh(m, world, got))

def score_L(m, world="still"):                  # the copier was picked on the spare cases, not on these
    n = m["new"][world]
    return dict(RUNS=100, **weigh(m, world, {k: [copiers(m["place"], m["C"], c)[m["copier"]] == truth(m["place"], c, world == "moved") for c in n[k]] for k in n}))


# ---------- verdicts, word for word from the plan ----------
FLOOR, ROOF = 20, 90                           # OLD MISS: under the floor nothing was read, over the roof there is nothing left to gain
FEW = 10                                        # under ten places there is no interval, only VOID
def tcrit(df):                                  # 95 percent, two sided, series good to 0.001 from df 9
    z = NormalDist().inv_cdf(.975)
    return z + (z**3 + z) / (4*df) + (5*z**5 + 16*z**3 + 3*z) / (96*df**2) + (3*z**7 + 19*z**5 + 17*z**3 - 15*z) / (384*df**3)
def interval(d):
    if len(d) < FEW: return None
    m, e = mean(d), tcrit(len(d) - 1) * stdev(d) / len(d) ** .5
    return m, m - e, m + e
def places_needed(spread):                      # 10 points, 8 times in 10, on the high side of the spread
    return math.ceil(7.849 * (1.2 * spread) ** 2 / 100)

def verdict(miss, kept):
    """miss, kept: arm -> list of place-by-place differences, C minus that arm. The place as it was, not after a move"""
    if min(len(v) for x in (miss, kept) for v in x.values()) < FEW: return "VOID"
    M, K = ({a: interval(v) for a, v in x.items()} for x in (miss, kept)); m, lo, hi = M["D"]
    if m <= -10 and hi < 0: return "REVERSED"
    if not (m >= 10 and lo > 0): return "UNDER THE BAR" if hi < 10 else "NOT SETTLED"
    if K["D"][0] <= -10: return "TRADE"
    if K["D"][1] <= -10: return "NOT SETTLED"   # KEPT may be down by 10, or may not: more places
    if M["L"][1] <= 0: return "COPIED"
    if M["S"][1] <= 0: return "SPREAD MAY DO AS WELL"
    if min(K[a][0] for a in "SL") <= -10: return "TRADE"
    return "HOLDS" if min(K[a][1] for a in "SL") > -10 else "NOT SETTLED"

def harms(right_B):
    if len(right_B) < FEW: return "VOID"
    m, _, hi = interval(right_B); return m <= -10 and hi < 0

def ready(rows):
    """rows: one dict per throwaway place, arm -> score. Says how far C minus D and C minus S spread, never which way"""
    av = lambda a, k: mean(r[a][k] for r in rows)
    sp = max(stdev([r["C"]["OLD_MISS"] - r[o]["OLD_MISS"] for r in rows]) for o in "DS")
    go = min(av(a, "RUNS") for a in "BCDS") >= 80 and av("B", "KEPT") >= 40 and av("B", "OLD_MISS") < 50
    reads = max(av(a, "OLD_MISS") for a in "CDS") >= FLOOR        # one of the three gets that far. Which one isn't said
    return dict(goes_on=go and reads, reads_something=reads, spread=round(sp, 1), places=places_needed(sp))

def gaps(rows, arms="DSL"):
    """C minus each arm: average, and the interval if there are ten places. Printed whatever the verdict, FLOOR too"""
    r = lambda x: tuple(round(v, 1) for v in x)
    return {k: {a: (lambda d: r(interval(d)) if len(d) >= FEW else r((mean(d),)))([x["C"][k] - x[a][k] for x in rows]) for a in arms} for k in ("OLD_MISS", "KEPT", "RIGHT")}

def report(still, moved, need, makers=None):
    """every gate in the plan, in its order. still, moved: one dict per place, arm -> score. One kind of place at a time. makers: who made each place"""
    out = dict(places=len(still), needed=need)
    if still: out["gaps"] = gaps(still)
    halves = {k: gaps([x for x, y in zip(still, makers) if y == k]) for k in sorted(set(makers))} if makers else {}
    if halves: out["by_maker"] = halves
    if len(still) < FEW: return dict(out, verdict="VOID: under ten places")
    if len(still) < need: return dict(out, verdict="NOT YET: too few places")
    runs = {a: mean(r[a]["RUNS"] for r in still) for a in still[0]}; out["RUNS"] = {a: round(v) for a, v in runs.items()}
    out["COST"] = {a: round(mean(r[a]["COST"] for r in still)) if "COST" in still[0][a] else "VOID" for a in runs}
    if any(abs(runs["C"] - runs[a]) >= 10 for a in "BDS"): return dict(out, verdict="RUNS FIRST: nothing else compared")
    top = {a: mean(r[a]["OLD_MISS"] for r in still) for a in "CDS"}
    if max(top.values()) < FLOOR: return dict(out, verdict="FLOOR: this reader got next to nothing out of any notes")
    if top["D"] > ROOF: return dict(out, verdict="NO ROOM: the blind draw already gets nearly everything")
    def one(alive):
        # alive: leave a place out of a comparison only when one of the TWO builds compared is dead there
        d = lambda rs, a, k: [r["C"][k] - r[a][k] for r in rs if not alive or min(r["C"]["RUNS"], r[a]["RUNS"]) > 0]
        better = {a: interval(d(still, a, "RIGHT")) for a in "DSL"}
        return dict(verdict=verdict({a: d(still, a, "OLD_MISS") for a in "DSL"}, {a: d(still, a, "KEPT") for a in "DSL"}),
                    harms_still=harms(d(still, "B", "RIGHT")), harms_moved=harms(d(moved, "B", "RIGHT")),
                    better_than="".join(a for a, v in better.items() if v and v[1] > 0) or "nobody",
                    worse_than="".join(a for a, v in better.items() if v and v[2] < 0) or "nobody")      # RIGHT: a user is worse off, whatever the verdict
    x, y = one(False), one(True)                                  # dead builds counted as wrong, then left out
    out.update({k: x[k] if x[k] == y[k] else "NOT SETTLED: turns on how dead builds are counted" for k in x})
    if out["verdict"] == "HOLDS":                                 # both makers' places have to show it, on average
        without = [k for k, h in halves.items() if h["OLD_MISS"]["D"][0] < 10 or min(h["OLD_MISS"][a][0] for a in "SL") <= 0]
        if without: out["verdict"] = f"MAKERS DIFFER: HOLDS in all, not in the places of {' and '.join(without)}"
    return out


# ---------- a solver that already knows this file's rule shapes. NOT a reader: it shows what the notes hold ----------
REGIONS = [("w_is", a, 0) for a in W] + [("w_from", a, 0) for a in range(1, 10)] + [("w_upto", a, 0) for a in range(9)] + \
          [("h_span", s, s + n) for n in range(1, 9) for s in range(24 - n)] + [("w_and_h", a, b) for a in range(1, 10) for b in range(1, 20)] + \
          [("box", a, b) for a in range(8) for b in range(22)]
FIXES = [("swap", 0), ("drop_q", 0)] + [(k, m) for k in ("plus_w", "plus_h", "plus_p", "plus_q") for m in range(-9, 10) if abs(m) > 1]

def solve(pl, notes):
    base = dict(a=pl["a"], b=pl["b"], c=pl["c"]); best = None     # the detail shows in "said" on every line, failed ones too
    off = [(l["p"], l["q"], l["said"] - page_rule(base, l["p"], l["q"])) for l in notes]
    ds = {o for *_, o in off if o}
    if len(ds) == 1:
        d = ds.pop()
        cand = [("q_third", r, d) for r in range(3)] + [("p_from", t, d) for t in range(1, 100)] + [("q_upto", t, d) for t in range(99)]
        ok = [k for k in cand if all((o == d) == detail_on(k, p, q) for p, q, o in off)]
        for kind in ("q_third", "p_from", "q_upto"):
            s = [k for k in ok if k[0] == kind]
            if s: best = s[len(s) // 2]; break
    base["detail"] = best or ("p_from", 1000, 0)
    left, fine, found = bad(notes), good(notes), []
    says = lambda f, l: fix(base, f, l["p"], l["q"], l["w"], l["h"]) == l["right"]
    while left:
        pick = None
        for f in FIXES:
            hit = [l for l in left if says(f, l)]
            if not hit: continue
            against = [l for l in left + fine if not says(f, l)]
            for r in REGIONS:
                if all(in_region(r, l["w"], l["h"]) for l in hit) and not any(in_region(r, l["w"], l["h"]) for l in against):
                    key = (len(hit), -len(cells(r)))
                    if pick is None or key > pick[0]: pick = (key, f, r, hit)
        if not pick: left = left[1:]; continue
        found.append(dict(fix=pick[1], region=pick[2])); left = [l for l in left if l not in pick[3]]
    return dict(base, exc=found)

def solver_score(m, notes, world="still"):
    s = solve(m["place"], notes); n = m["new"][world]
    return weigh(m, world, {k: [truth(s, c) == truth(m["place"], c, world == "moved") for c in n[k]] for k in n})

def without_conditions(m):
    """what E allows at most on OLD MISS: put the commonest correction everywhere. Or use none: OLD MISS 0"""
    f = m["place"]["exc"][0]["fix"]; n = m["new"]["still"]
    return weigh(m, "still", {k: [fix(m["place"], f, *c) == truth(m["place"], c) for c in n[k]] for k in n})


def shuffled(m):                                # Luna's idea, solver only
    wh = [(l["w"], l["h"]) for l in m["C"]]; random.Random(f"shuffle-{m['seed']}").shuffle(wh)
    return [dict(l, w=w, h=h) for l, (w, h) in zip(m["C"], wh)]


# ---------- checks ----------
def selftest(n=60):
    say = lambda a, b="": print(f"{a:<66}{b}")
    av = lambda x, k: f"{mean(v[k] for v in x if k in v):.0f}"
    three = lambda x: f"{av(x, 'OLD_MISS')} / {av(x, 'KEPT')} / {av(x, 'RIGHT')}"
    print("Nothing here is a reader. No model is called.\n")
    for kind in COVER:
        tries = []; ms = [make(s, kind, tries) for s in range(n)]
        for m in ms:
            assert all(len(m[a]) == LINES for a in "CDS") and len(bad(m["C"])) == FAILS
            assert abs(sum(m["mass"]["moved"].values()) - 1) < 1e-9 and abs(sum(m["dens"].values()) - 1) < 1e-9
            for w in ("still", "moved"):
                for k, cs in m["new"][w].items():
                    assert not set(m["log"]) & set(cs) and all(stratum(m["place"], c, w) == k for c in cs)
        touched = lambda a, need: mean(100 * mean(sum(in_region(e["region"], l["w"], l["h"]) for l in bad(m[a])) >= need for e in m["place"]["exc"]) for m in ms)
        size = max(abs(len(note_text(m[a], c)) / len(note_text(m["C"])) - 1) for m in ms for a, c in (("D", 1), ("S", 1), ("C", 0))); assert size < .06
        print(f"{kind.upper()}: faults in conditions that get {'little' if kind == 'rare' else 'plenty of'} traffic, {n} places")
        say("  old build wrong in the log, in 100", f"{mean(100 * mean(failed(m['place'], c) for c in m['log']) for m in ms):.1f}")
        say("  part of all conditions that hold a fault, in 100", f"{mean(100 * mean(which(m['place']['exc'], *c) is not None for c in CELLS) for m in ms):.0f}")
        say("  places tried for each one kept", f"{len(tries) / n:.1f}")
        say("  worst length difference from C, in characters", f"{100 * size:.1f} percent")
        for a in "CDS": say(f"  {a}: failed lines, faults touched once, three times", f"{mean(len(bad(m[a])) for m in ms):.1f}, {touched(a, 1):.0f}, {touched(a, 3):.0f} percent")
        for a in "CDS": say(f"  solver from {a}: OLD MISS / KEPT / RIGHT", three([solver_score(m, m[a]) for m in ms]))
        say("  E at most: commonest correction everywhere", three([without_conditions(m) for m in ms]))
        say("  solver from C with the conditions shuffled among its lines", three([solver_score(m, shuffled(m)) for m in ms]))
        say("  L, copier picked beforehand", three([score_L(m) for m in ms]))
        x = [solver_score(m, m["C"], "moved") for m in ms]; mm = [m["mass"]["moved"] for m in ms]; ks = ("OLD_MISS", "NEW_MISS", "HEALED", "KEPT")
        say("  moved, solver from C: OLD MISS / NEW MISS / HEALED / KEPT", " / ".join(av(x, k) for k in ks))
        say("  moved, how often each comes up in 100", " / ".join(f"{100 * mean(v[k] for v in mm):.1f}" for k in ks) + "\n")
    print(f"DOSE: 24 lines, only the number of failed ones changes. Solver, rare, {n} places")
    ms = [make(s) for s in range(n)]
    for k in (0, 2, 4, 8, 12, 18, 24):
        x = [solver_score(m, cut_failures(random.Random(f"dose-{m['seed']}-{k}"), [line(m["place"], c) for c in m["log"]], k)) for m in ms]
        say(f"  {k} failed + {24 - k} right: OLD MISS / KEPT / RIGHT", three(x))
    m = make(3); pl = m["place"]; sc = lambda src: score(m, src); print()
    a = sc(m["old"]); assert a["KEPT"] == 100 and a["OLD_MISS"] == 0 and abs(a["RIGHT"] - 85) < 1e-9; say("old build as code: OLD MISS / KEPT / RIGHT", three([a]))
    say("page rule only", three([sc(f"def f(p,q,w,h):\n    return {m['start']}")]))
    for name, src, runs in (("does not parse", "def f(p", 0), ("never ends", "def f(p,q,w,h):\n    while 1: pass", 0), ("returns 1.0", "def f(p,q,w,h):\n    return 1.0", 100),
                            ("returns a word", "def f(p,q,w,h):\n    return 'x'", 0), ("prints a fake result", "print('@@[1]')\ndef f(p,q,w,h):\n    return 1/0", 0)):
        assert sc(src)["RUNS"] == runs; say(name, f"RUNS {runs}")
    half = sc("def f(p,q,w,h):\n    return 1/0 if p < 50 else 0")["RUNS"]; assert 20 < half < 80; say("fails on half the inputs", f"RUNS {half:.0f}")
    assert make(3)["C"] == m["C"]; say("same seed, same place", "yes")
    got, parts = {}, []
    for kind in COVER:                                            # our own places through the second maker's door
        for s in range(10):
            o = make(s, kind); j = json.loads(json.dumps(dump(o, s))); x = load(j, s); parts.append(readable.look(j, random.Random(s))[1]["readable"]); got[str(x)[:6] if type(x) is str else "in"] = got.get(str(x)[:6] if type(x) is str else "in", 0) + 1
            if type(x) is str: assert x == "THROWN OUT: COPYING SOLVES IT", x; continue
            assert all(truth(x["place"], c, w == "moved") == truth(o["place"], c, w == "moved") for w in x["new"] for cs in x["new"][w].values() for c in cs)
            z = score(x, x["old"]); assert z["KEPT"] == 100 and z["OLD_MISS"] == 0 and prompt(x, "K").count(o["old"]) == 1
            assert all(abs(x["mass"]["moved"][k] - o["mass"]["moved"][k]) < .02 for k in o["mass"]["moved"])
    say("part of our failures that can be read, lowest of 20 places", min(parts)); assert min(parts) >= .75
    j2 = dict(j, rows=[[*v[:5], v[4], v[6], 0] for v in j["rows"]]); assert load(j2).startswith("REFUSED: wrong in 0.0"); assert load(dict(j, rows=j["rows"][:9])) == "REFUSED: wrong shape"
    say("20 of our places through the second maker's door", f"{got.get('in', 0)} in, {got.get('THROWN', 0)} thrown out on its own probe, answers all the same")
    lvl = lambda x, sd=10: [x - sd, x + sd] * 25
    V = lambda md, ms_, ml, kd, ks_, kl: verdict(dict(D=lvl(md), S=lvl(ms_), L=lvl(ml)), dict(D=lvl(kd), S=lvl(ks_), L=lvl(kl)))
    for want, args in (("HOLDS", (20, 20, 20, 0, 0, 0)), ("COPIED", (20, 20, 0, 0, 0, 0)), ("SPREAD MAY DO AS WELL", (20, 0, 20, 0, 0, 0)), ("TRADE", (20, 20, 20, -15, 0, 0)), ("TRADE", (20, 20, 20, 0, -99, -99)),
                       ("TRADE", (20, 20, 20, 0, 0, -12)), ("NOT SETTLED", (20, 20, 20, 0, -8, 0)), ("REVERSED", (-20, 20, 20, 0, 0, 0)), ("UNDER THE BAR", (2, 20, 20, 0, 0, 0)), ("NOT SETTLED", (9, 20, 20, 0, 0, 0)), ("NOT SETTLED", (20, 20, 20, -8, 0, 0))):
        assert V(*args) == want, (want, args, V(*args))
    s1 = lambda o, k, runs=100: dict(RUNS=runs, OLD_MISS=o, KEPT=k, RIGHT=.15 * o + .85 * k)
    row = lambda i, runs=100, c=70: dict(A=s1(0, 100), B=s1(5, 60), C=s1(c + i % 7, 80, runs), D=s1(45, 80), S=s1(50, 80), L=s1(8, 50), K=s1(60, 90))
    st = [row(i) for i in range(50)]; R = lambda a, b=None, need=50: report(a, b or st, need)
    assert R(st)["verdict"] == "HOLDS" and R(st)["better_than"] == "DSL" and R(st, need=60)["verdict"].startswith("NOT YET")
    assert R(st[:5])["verdict"].startswith("VOID")                # Vibe, 5A
    assert R([dict(r, S=s1(50, 100), C=s1(70 + i % 3, 1), D=s1(45, 1), L=s1(8, 100)) for i, r in enumerate(st)])["verdict"] == "TRADE"   # Vibe, 1
    assert R([dict(r, K=s1(0, 0, 0)) if i == 0 else r for i, r in enumerate(st)])["verdict"] == "HOLDS"      # Vibe, 5C
    low = R([dict(r, C=s1(57 + i % 3, 72)) for i, r in enumerate(st)]); assert low["verdict"] == "HOLDS" and low["better_than"] == "L"
    assert R([row(i, 85) for i in range(50)])["verdict"].startswith("RUNS FIRST")
    assert R(st, [dict(r, C=s1(0, 40)) for r in st])["harms_moved"] is True
    assert R([dict(r, C=s1(9, 80), D=s1(3, 80), S=s1(4, 80)) for r in st])["verdict"].startswith("FLOOR")
    assert R([dict(r, C=s1(99, 80), D=s1(95, 80), S=s1(96, 80)) for r in st])["verdict"].startswith("NO ROOM")
    assert not ready([dict(r, C=s1(9 + i % 3, 80), D=s1(3, 80), S=s1(4, 80)) for i, r in enumerate(st)])["goes_on"]
    lo = R([dict(r, C=s1(18 + i % 3, 80), D=s1(3, 80), S=s1(4, 80)) for i, r in enumerate(st)]); assert lo["verdict"].startswith("FLOOR") and lo["gaps"]["OLD_MISS"]["D"][0] > 10      # Grok, 4
    bad_ = R([dict(r, C=s1(57 + i % 3, 77), D=s1(45, 80), S=s1(50, 80)) for i, r in enumerate(st)]); assert bad_["verdict"] == "HOLDS" and bad_["worse_than"] == "DS"        # Grok, 4: old misses up 13 and 8, RIGHT down
    two = [dict(r, S=s1(90, 80)) if i % 2 else dict(r, S=s1(20, 80)) for i, r in enumerate(st)]; mk = ["one", "two"] * 25
    assert R(two)["verdict"] == "HOLDS" and report(two, st, 50, mk)["verdict"].startswith("MAKERS DIFFER") and report(st, st, 50, mk)["verdict"] == "HOLDS"
    turn = [dict(row(i), C=s1(56, 80)) if i > 3 else dict(row(i), C=s1(0, 0, 0)) for i in range(50)]
    assert R(turn)["verdict"].startswith("NOT SETTLED")
    assert ready(st)["goes_on"]; say("every verdict and gate comes out where the plan puts it", "yes")
    say("t for 9, 19, 49 (book: 2.262, 2.093, 2.010)", f"{tcrit(9):.3f}, {tcrit(19):.3f}, {tcrit(49):.3f}")

if __name__ == "__main__":
    a = sys.argv[1:] or ["selftest"]
    if a[0] == "selftest": selftest(int(a[1]) if len(a) > 1 else 60)
    elif a[0] == "check":
        for i, l in enumerate(open(a[1])):
            x = load(json.loads(l), i); print(i, x if type(x) is str else f"in, {x['kind']}")
    elif a[0] == "dump": print(json.dumps(dump(make(int(a[1]), a[2]), int(a[1]))))
    else:
        m = make(int(a[1]), a[2]); print(prompt(m, "C")); print("\nKEY", json.dumps({k: m["place"][k] for k in ("detail", "exc", "moved")}))
