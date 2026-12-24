#!/usr/bin/env python3
"""Bounded, exact independent model of eight-state Mandala relations. CC0.
No dependencies, no network. Not a call into Mandala production functions.
Twice the normalized pair energy is 0,1,2,1 according to phase difference.
"""
from collections import Counter, deque
from fractions import Fraction
from heapq import heappush, heappop
from itertools import combinations, permutations, product

S = range(8)
def phase(s): return s % 4
def bit(s): return s // 4
def C(a,b): return (0,1,2,1)[(a-b)%4]
def edge(a,b): return tuple(sorted((a,b)))

def sat_penalty(bits, clauses):
    return 4*sum(not any(bool(bits[abs(l)-1])==(l>0) for l in c)
                 for c in clauses)  # twice the root penalty of 2

def sat_sweep():
    clauses = [(1,),(-1,),(2,),(-2,)]+list(product((1,-1),(2,-2)))
    failures=0; counts=Counter(); satisfiable=0
    for mask in range(1<<len(clauses)):
        cs=[c for i,c in enumerate(clauses) if mask>>i&1]
        B={bits:sat_penalty(bits,cs) for bits in product(range(2),repeat=2)}
        R={r:C(*r) for r in product(range(4),repeat=2)}
        F={s:C(*s)+sat_penalty(tuple(map(bit,s)),cs)
           for s in product(S,repeat=2)}
        actual={s for s,v in F.items() if v==min(F.values())}
        expected={tuple(x+4*y for x,y in zip(r,b)) for r,rv in R.items()
                  for b,bv in B.items() if rv==min(R.values()) and bv==min(B.values())}
        failures += min(F.values())!=min(R.values())+min(B.values()) or actual!=expected
        counts[len(actual)]+=1
        satisfiable += min(B.values())==0
    print("SAT formulas:",1<<len(clauses),"states/formula: 64",
          "SAT:",satisfiable,"failures:",failures,"multiplicities:",sorted(counts.items()))
    assert failures==0

def barrier(start,end,energy,adj):
    queue=[(energy(start),start)]; best={start:energy(start)}
    while queue:
        c,s=heappop(queue)
        if c!=best[s]: continue
        if s==end: return c-energy(start)
        for t in adj(s):
            nxt=max(c,energy(t))
            if t not in best or nxt<best[t]:
                best[t]=nxt; heappush(queue,(nxt,t))
    raise ValueError("unreachable")

def barrier_sweep():
    ring=lambda s:((s-1)%8,(s+1)%8)
    free=lambda s:S
    for d in (1,2,3,4,5,8):
        pure=[]; sat=[]
        for p in range(4):
            E=lambda t:Fraction(d*C(p,t),2)
            F=lambda t:E(t)+2*(not bit(t))
            pure.append(tuple(str(barrier(p,p+4,E,a)) for a in (ring,free)))
            sat.append(tuple(str(barrier(p,p+4,F,a)) for a in (ring,free)))
        print("fixed aligned neighbors",d,"pure ring/free:",pure,"SAT-unit ring/free:",sat)

def graph_sweep():
    ring={edge(s,(s+1)%8) for s in S}
    flip={edge(s,s^4) for s in S}
    layer={edge(s,(s//4)*4+(s%4+1)%4) for s in S}
    for name,edges in (("ring",ring),("ring+flips",ring|flip),
                       ("square x bit",layer|flip),("all proposals",set(combinations(S,2)))):
        adj={s:set() for s in S}
        for a,b in edges: adj[a].add(b);adj[b].add(a)
        color={0:0}; q=deque([0]); bip=True
        while q:
            s=q.popleft()
            for t in adj[s]:
                if t not in color: color[t]=1-color[s];q.append(t)
                elif color[t]==color[s]: bip=False
        counts={}
        for k in (3,4,5,6,8):
            n=0
            for subset in combinations(S,k):
                a,*tail=subset
                for p in permutations(tail):
                    if p[0]>p[-1]: continue
                    path=(a,)+p+(a,)
                    n+=all(edge(x,y) in edges for x,y in zip(path,path[1:]))
            counts[k]=n
        print(name,"edges:",len(edges),"degrees:",sorted(set(map(len,adj.values()))),
              "bipartite:",bip,"cycles:",counts,"2E/J:",sorted(Counter(C(a,b) for a,b in edges).items()))

def observer_sweep():
    flip_errors=sum(C(a,b)!=C(a^u,b^v) for a,b in product(S,repeat=2)
                    for u,v in product((0,4),repeat=2))
    print("coupling pairs: 64; independent flips: 256; failures:",flip_errors)
    assert flip_errors==0
    for p in S:
        hist=Counter(C(p,s) for s in S if s!=p)
        assert hist=={0:1,1:4,2:2}
    print("eighth observer: all 8 choices give seven others, 2E/J multiplicities [(0,1),(1,4),(2,2)]")
    classes=Counter()
    for p,q in product(S,repeat=2):
        signature=lambda s:(C(p,s),C(q,s))
        distinct=len({signature(s) for s in S})
        classes[(int((p-q)%2!=0),distinct)]+=1
        assert distinct==(4 if (p-q)%2 else 3)
    print("two observer positions (ordered, equality allowed): (opposite phase parity, distinct signatures), counts:",sorted(classes.items()))
    sig=lambda s:tuple(C(p,s) for p in S)
    fibers=sorted(sorted(s for s in S if sig(s)==v) for v in {sig(s) for s in S})
    print("all eight coupling observers, fibers:",fibers)
    assert fibers==[[0,4],[1,5],[2,6],[3,7]]
    carry_fail=0
    for p,q,s in product(S,repeat=3):
        a=(q-p)%8; b=(s-q)%8; direct=(s-p)%8
        r=(phase(a)+phase(b))%4
        h=bit(a)^bit(b)^int(phase(a)+phase(b)>=4)
        carry_fail+=r+4*h!=direct
    print("relative-coordinate composition: 512 triples; failures:",carry_fail)
    assert carry_fail==0
    assert all((s+4)%4==s%4 and bit((s+4)%8)!=bit(s) and (s+8)%8==s for s in S)
    print("ring cover: four positive steps switch hidden coordinate; eight return; all 8 starts")
    for q in range(2,9):
        phase_only=all(s%q==(s^4)%q for s in S)
        bit_only=all(s%q==t%q for s,t in product(S,repeat=2) if bit(s)==bit(t))
        print("color modulus",q,"phase-only",phase_only,"bit-only",bit_only,"labels",len({s%q for s in S}))

if __name__=="__main__":
    observer_sweep()
    sat_sweep()
    graph_sweep()
    barrier_sweep()
