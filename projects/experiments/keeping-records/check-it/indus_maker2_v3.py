#!/usr/bin/env python3
"""maker2.py v3 -- FEEDS second maker (Indus), 2026-12-30.

    python3 maker2.py <seed> <rare|busy>

Prints ONE line of JSON: kind, start, old, worked, rows.
Python 3 stdlib only, no network. Same seed, same place.

A place:
  start   ap*p + aq*q + aw*w + ah*h + c, one line, + - * and numbers only
  old     f(p,q,w,h) as text: the start rule plus one ordinary detail
          (a condition on p and q, adding a fixed amount on 28 to 38 in 100
          of the ordinary cases). It knows nothing about the faults.
  faults  3 or 4. Each sits on a block of (w,h) pairs: its own block of w
          columns times a run of h rows, so a pair next to a fault's pairs is
          likely in that fault too. Inside a fault the right answer is a
          one-step rule off the start rule: base + k*T + c.
  traffic p,q uniform 0..99; the fault pairs carry 0.15 of the traffic
          between them, the pairs the fault will land on carry what a fault
          pair carries, and the rest of the ordinary pairs the other 0.85.
  move    the commonest fault (1) slides its h-run up by `delta` rows inside
          its own w block: it leaves the top delta rows and lands on the next
          delta rows, which were ordinary. In about one place in five it only
          leaves. Nothing else moves, and the traffic stays.
"""

import sys
import json
import random
import bisect

W_N = 10
H_N = 24
P_N = 100
ROWS_N = 8000

TERMS = {
    "p": lambda p, q, w, h: p,
    "q": lambda p, q, w, h: q,
    "p+q": lambda p, q, w, h: p + q,
    "p-q": lambda p, q, w, h: p - q,
    "p*q": lambda p, q, w, h: p * q,
}

# each condition holds on 28 to 38 in 100 of the cases (the checker asks 23 to 42)
CONDS = [
    ("(p + q) % 3 == 0", lambda p, q: (p + q) % 3 == 0),
    ("(p - q) % 3 == 0", lambda p, q: (p - q) % 3 == 0),
    ("(p * q) % 5 == 0", lambda p, q: (p * q) % 5 == 0),
    ("(p + q) % 7 in (0, 1)", lambda p, q: (p + q) % 7 in (0, 1)),
    ("p % 3 == 0", lambda p, q: p % 3 == 0),
    ("(p + 2 * q) % 3 == 0", lambda p, q: (p + 2 * q) % 3 == 0),
    ("q % 3 == 1", lambda p, q: q % 3 == 1),
    ("(2 * p + q) % 7 in (0, 1)", lambda p, q: (2 * p + q) % 7 in (0, 1)),
    ("(p + q) % 8 in (0, 1, 2)", lambda p, q: (p + q) % 8 in (0, 1, 2)),
]


def build_place(seed, kind):
    if kind not in ("rare", "busy"):
        raise SystemExit("kind must be rare or busy")
    rng = random.Random("feeds2v3|%s|%s" % (kind, seed))

    # ---- the start rule ----
    ap = rng.choice([2, 3, 4, 5])
    aq = rng.choice([2, 3, 4, 5, 6])
    while aq == ap:
        aq = rng.choice([2, 3, 4, 5, 6])
    aw = rng.choice([1, 2, 3, 4, 5])
    ah = rng.choice([5, 7, 9, 11, 13])
    cc = rng.choice([5, 7, 9, 12, 15, 18])

    # ---- the one ordinary detail ----
    detail = rng.choice([5, 7, 9, 11, 13])
    cond_text, cond = rng.choice(CONDS)

    def base(p, q, w, h):
        return ap * p + aq * q + aw * w + ah * h + cc

    def oldval(p, q, w, h):
        v = base(p, q, w, h)
        if cond(p, q):
            v += detail
        return v

    # ---- the fault blocks: nf blocks of w columns x a run of h rows ----
    while True:
        nf = rng.choice([3, 4])
        cuts = sorted(rng.sample(range(1, W_N), nf - 1))
        b = [0] + cuts + [W_N]
        wblocks = [list(range(b[i], b[i + 1])) for i in range(nf)]
        if max(len(x) for x in wblocks) > 5:
            continue
        if kind == "rare":
            lens = [rng.randint(4, 16) for _ in range(nf)]
            lo, hi = 84, 140
        else:
            lens = [rng.randint(1, 5) for _ in range(nf)]
            lo, hi = 19, 36
        cnt = [len(wblocks[i]) * lens[i] for i in range(nf)]
        if not (lo <= sum(cnt) <= hi):
            continue
        if max(cnt) < 2 * min(cnt):          # commonest twice the rarest
            continue
        if sorted(cnt)[-1] < 1.25 * sorted(cnt)[-2]:   # one commonest, not a tie
            continue
        hs = [rng.randrange(0, H_N - lens[i] + 1) for i in range(nf)]
        break

    order = sorted(range(nf), key=lambda i: -cnt[i])
    wblocks = [wblocks[i] for i in order]
    lens = [lens[i] for i in order]
    hs = [hs[i] for i in order]

    faults = [{(w, h) for w in wblocks[i] for h in range(hs[i], hs[i] + lens[i])}
              for i in range(nf)]

    # ---- the move: fault 1 slides its h-run up by delta rows ----
    # delta is about a quarter of the fault pairs, so the rows it leaves are
    # about 4 in 100 of the place: healed lands well clear of the 1-in-100 bar
    n_fault = sum(len(f) for f in faults)
    delta = -(-n_fault // (4 * len(wblocks[0])))
    delta = max(1, min(delta, lens[0] - 1, H_N - lens[0]))
    leave_only = rng.random() < 0.15
    if not leave_only and hs[0] + lens[0] + delta > H_N:
        hs[0] = H_N - lens[0] - delta        # move the block down to make room
        faults[0] = {(w, h) for w in wblocks[0]
                     for h in range(hs[0], hs[0] + lens[0])}
    htop = hs[0] + lens[0]
    left = {(w, h) for w in wblocks[0] for h in range(htop - delta, htop)}
    landed = set() if leave_only else {(w, h) for w in wblocks[0]
                                       for h in range(htop, htop + delta)}

    # ---- one-step rule for each fault: right = base + k*T + c ----
    rules = []
    for i in range(nf):
        tname = rng.choice(["p", "q", "p+q", "p-q", "p*q"])
        k = rng.choice([1, 2, 3, 4, 5, 6, 7, 8, 9, -1, -2, -3, -4, -5])
        c = rng.randint(-12, 12)
        rules.append((tname, k, c))

    fpair = {}
    for i, fs in enumerate(faults):
        for pr in fs:
            fpair[pr] = i + 1

    def rightval(p, q, w, h):
        i = fpair.get((w, h), 0)
        if not i:
            return oldval(p, q, w, h)
        tname, k, c = rules[i - 1]
        return base(p, q, w, h) + k * TERMS[tname](p, q, w, h) + c

    def afterval(p, q, w, h):
        if (w, h) in left:
            return oldval(p, q, w, h)
        if (w, h) in landed:
            tname, k, c = rules[0]
            return base(p, q, w, h) + k * TERMS[tname](p, q, w, h) + c
        return rightval(p, q, w, h)

    # ---- traffic: the fault pairs carry 0.15 between them ----
    # the pairs the fault lands on carry what a fault pair carries, so the
    # move leaves the fault the same size: the traffic stays where it was
    all_pairs = [(w, h) for w in range(W_N) for h in range(H_N)]
    n_fault = len(fpair)
    n_land = len(landed)
    wf = 0.15 / n_fault
    wo = (0.85 - n_land * wf) / (len(all_pairs) - n_fault - n_land)
    cum = []
    tot = 0.0
    for pr in all_pairs:
        tot += wf if (pr in fpair or pr in landed) else wo
        cum.append(tot)

    def draw_pair():
        r = rng.random() * tot
        i = bisect.bisect_right(cum, r)
        if i >= len(all_pairs):
            i = len(all_pairs) - 1
        return all_pairs[i]

    # ---- 8000 cases as they come ----
    rows = []
    for _ in range(ROWS_N):
        w, h = draw_pair()
        p = rng.randrange(P_N)
        q = rng.randrange(P_N)
        rows.append([p, q, w, h, oldval(p, q, w, h), rightval(p, q, w, h),
                     afterval(p, q, w, h), fpair.get((w, h), 0)])

    # ---- two worked cases where the start rule is right ----
    worked = []
    while len(worked) < 2:
        w, h = draw_pair()
        p = rng.randrange(P_N)
        q = rng.randrange(P_N)
        if fpair.get((w, h)):
            continue
        if base(p, q, w, h) == oldval(p, q, w, h):
            worked.append([p, q, w, h, base(p, q, w, h)])

    start_text = "%d*p + %d*q + %d*w + %d*h + %d" % (ap, aq, aw, ah, cc)
    old_src = ("def f(p, q, w, h):\n"
               "    v = %d*p + %d*q + %d*w + %d*h + %d\n"
               "    if %s:\n"
               "        v += %d\n"
               "    return v\n" % (ap, aq, aw, ah, cc, cond_text, detail))

    return {"kind": kind, "start": start_text, "old": old_src,
            "worked": worked, "rows": rows}


def main():
    if len(sys.argv) != 3:
        raise SystemExit("usage: python3 maker2.py <seed> <rare|busy>")
    seed, kind = sys.argv[1], sys.argv[2]
    print(json.dumps(build_place(seed, kind), separators=(",", ":")))


if __name__ == "__main__":
    main()
