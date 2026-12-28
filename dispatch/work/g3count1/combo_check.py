"""WO-G3COUNT1 class-combination check (stdlib only).

Enumerates every agreement of k = 2..9 readers. Each reader's state for one seed:
  Ra Rb Rc  REACHED (depth + [C] quote + host) with a stated surface (a, b, c)
  Rv        REACHED with surface VOID
  N         not REACHED, not BLOCKED (snippet, press release, no quote, ...)
  B         BLOCKED on the primary
  U         depth or quote not stated, so REACHED/not is unknown (never BLOCKED: BLOCKED is recorded)
Operator VOID changes no class (R15a: class follows path only) and is left out.
Order of readers does not matter, so agreements are multisets.

For each agreement it computes
  truth   the set of classes the agreement can take once every U reader is resolved
          to Ra/Rb/Rc/Rd(new surface)/Rv/N, with the lowest pair ranked VI>VS>VX>AS>CS
  each counter reading listed in READINGS, and whether it is
    UNSAFE  calls a headline status (verified / not verified) the truth set does not force
    LOOSE   calls UK where every resolution gives the same headline status (moves a known row
            into U and widens HIGH or LOW)
  and whether two readings differ.
"""
import itertools, collections, json, sys

STATES = ['Ra', 'Rb', 'Rc', 'Rv', 'N', 'B', 'U']
RESOLVE = ['Ra', 'Rb', 'Rc', 'Rd', 'Rv', 'N']
RANK = {'VI': 5, 'VS': 4, 'VX': 3, 'AS': 2, 'CS': 1}
VER = {'VI', 'VS', 'VX'}

def reached(s): return s.startswith('R')

def pair_known(x, y):
    """class of a pair with no U reader"""
    if x == 'B' or y == 'B': return 'CS'
    if reached(x) and reached(y):
        if x == 'Rv' or y == 'Rv': return 'VX'
        return 'VS' if x == y else 'VI'
    return 'AS'

def lowest(classes):
    return min(classes, key=lambda c: RANK[c])

def status(c):
    return 'V' if c in VER else ('UK' if c == 'UK' else 'N')

def truth(agr):
    """headline status the agreement can take once every U reader resolves.
    Verified needs every pair verified, i.e. every reader REACHED (any surface)."""
    if any(s in ('N', 'B') for s in agr): return {'N'}
    if 'U' in agr: return {'V', 'N'}
    return {'V'}

# pair readings for a pair with a U reader
def pair_literal(x, y):
    # "UK: a depth or a quote the rule needs is not stated" read as: any U reader -> UK
    if 'U' in (x, y): return 'UK'
    return pair_known(x, y)

def pair_needed(x, y):
    # UK only when resolving the U reader(s) could change the pair class
    if 'U' not in (x, y): return pair_known(x, y)
    opts = set()
    xs = RESOLVE if x == 'U' else [x]
    ys = RESOLVE if y == 'U' else [y]
    for a in xs:
        for b in ys: opts.add(pair_known(a, b))
    return opts.pop() if len(opts) == 1 else 'UK'

# agreement readings
def agr_R16b(pcs):
    # R16b as posted: rank VI>VS>VX>AS>CS>UK, lowest pair
    order = {'VI': 6, 'VS': 5, 'VX': 4, 'AS': 3, 'CS': 2, 'UK': 1}
    return min(pcs, key=lambda c: order[c])

def agr_R16c(pcs):
    known = [c for c in pcs if c != 'UK']
    if 'UK' in pcs and all(c in VER for c in known): return 'UK'
    return lowest(known)

READINGS = {
    'R16b+literal': (pair_literal, agr_R16b),
    'R16b+needed':  (pair_needed,  agr_R16b),
    'R16c+literal': (pair_literal, agr_R16c),
    'R16c+needed':  (pair_needed,  agr_R16c),
}

def judge(cls, tr):
    ts = tr
    if cls == 'UK':
        return 'LOOSE' if len(ts) == 1 else 'OK'
    if len(ts) > 1 or status(cls) not in ts: return 'UNSAFE'
    return 'OK'

def main():
    stats = {r: collections.Counter() for r in READINGS}
    split = collections.Counter(); examples = collections.defaultdict(list)
    n = 0
    for k in range(2, 10):
        for agr in itertools.combinations_with_replacement(STATES, k):
            n += 1
            tr = truth(agr)
            got = {}
            for name, (pf, af) in READINGS.items():
                c = af([pf(x, y) for x, y in itertools.combinations(agr, 2)])
                got[name] = c
                v = judge(c, tr); stats[name][v] += 1
                if v != 'OK' and len(examples[(name, v)]) < 3:
                    examples[(name, v)].append((' '.join(agr), c, sorted(tr)))
            for a, b in [('R16c+literal', 'R16c+needed'), ('R16b+literal', 'R16b+needed')]:
                if got[a] != got[b]:
                    split[(a, b)] += 1
                    if len(examples[('split', a)]) < 3:
                        examples[('split', a)].append((' '.join(agr), got[a], got[b]))
    print('agreements enumerated:', n)
    for name in READINGS: print(f'{name:14s}', dict(stats[name]))
    for k, v in split.items(): print('counters split', k, v)
    for k, v in examples.items():
        for e in v: print(k, e)

if __name__ == '__main__':
    main()

def runB_check():
    """R16a run B: VX counted as UK. Reader-level: Rv behaves as U for status.
    Check run B never calls a status that run A's truth does not allow, and never
    narrows the band: status_B in {UK} or status_B == status_A."""
    pf, af = READINGS['R16c+needed']
    bad = 0; n = 0
    for k in range(2, 10):
        for agr in itertools.combinations_with_replacement(STATES, k):
            n += 1
            a = af([pf(x, y) for x, y in itertools.combinations(agr, 2)])
            pcsB = []
            for x, y in itertools.combinations(agr, 2):
                c = pf(x, y)
                pcsB.append('UK' if c == 'VX' else c)
            b = af(pcsB)
            if not (b == 'UK' or status(b) == status(a)): bad += 1
    print('run B check (R16c+needed):', n, 'agreements,', bad, 'where run B narrows or contradicts run A')

if __name__ == '__main__':
    runB_check()
