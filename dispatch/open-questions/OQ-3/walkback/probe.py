#!/usr/bin/env python3
"""CC0 · exhaustive synthetic walk-back audit; stdlib, no network."""
import itertools, collections, random, math, json, argparse
from pathlib import Path
D=((1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1))
PRIMES=(3,5,7)
def marker(a,b):
    P=a*b*(a+b); Q=a*a+a*b+b*b; H=(a-b)*(2*a+b)*(a+2*b)
    return tuple(8 if a%p==b%p==0 else (P%p==0)+2*(Q%p==0)+4*(H%p==0) for p in PRIMES)
def rotate(pt):a,b=pt;return (-b,a+b)
def reflect(pt):a,b=pt;return (a+b,-b)
def orbit(pt):
    a=pt; o=[]
    for _ in range(6):o.extend((a,reflect(a)));a=rotate(a)
    return min(o)
def turn(a,b):t=(a-b)%6;return min(t,6-t)
def entropy(c):
    z=sum(c.values())
    return -sum(n/z*math.log2(n/z) for n in c.values())
def summarize(groups):
    n=sum(sum(v.values()) for v in groups.values())
    return dict(classes=len(groups),unique_samples=sum(sum(v.values()) for v in groups.values() if sum(v.values())==1),max_cluster=max(sum(v.values()) for v in groups.values()),conditional_entropy_bits=sum(sum(v.values())*entropy(v) for v in groups.values())/n,oracle_accuracy=sum(max(v.values()) for v in groups.values())/n)
def evaluate(records,k,field,shuffle=False):
    # deterministic disjoint route-ID split; shuffled training/testing histories separately within final marker, preserving endpoint.
    train=[r for i,r in enumerate(records) if i%5!=0];test=[r for i,r in enumerate(records) if i%5==0]
    # use seeded random route ordering before split; randomization is reference null, not independent family
    rng=random.Random(735+k)
    def pairs(rows):
        traces=[r['trace'][-k:] for r in rows]
        if shuffle:
            ix=collections.defaultdict(list)
            for i,t in enumerate(traces):ix[t[-1]].append(i)
            for ids in ix.values():
                vals=[traces[i] for i in ids];rng.shuffle(vals)
                for i,v in zip(ids,vals):traces[i]=v
        return [(t,r[field]) for t,r in zip(traces,rows)]
    tab=collections.defaultdict(collections.Counter);prior=collections.Counter()
    for x,y in pairs(train):tab[x][y]+=1;prior[y]+=1
    correct=seen=0
    def mode(c):return min(c,key=lambda z:(-c[z],z))
    for x,y in pairs(test):
        seen+=x in tab;correct+=mode(tab.get(x,prior))==y
    return dict(n_train=len(train),n_test=len(test),coverage=seen/len(test),accuracy=correct/len(test))
def run(L):
    rows=[]
    for w in itertools.product(range(6),repeat=L):
        a=b=0;t=[marker(a,b)];signed=[(0,0)]
        for d in w:
            da,db=D[d];a+=da;b+=db;t.append(marker(a,b)); signed.append((a%3,b%3))
        w2=tuple(D.index(((y[0]-x[0]+1)%3-1,(y[1]-x[1]+1)%3-1)) for x,y in zip(signed,signed[1:]))
        assert w2==w
        rows.append(dict(path=w,trace=tuple(t),end=(a,b),end_orbit=orbit((a,b)),last_dir=w[-1],last_turn=turn(w[-1],w[-2]),signed=tuple(signed)))
    # exact equivariance test over all routes, rotation and reflection generators
    idx={r['path']:r for r in rows}
    for r in rows:
        assert r['trace']==idx[tuple((x+1)%6 for x in r['path'])]['trace']==idx[tuple((-x)%6 for x in r['path'])]['trace']
    random.Random(20261221).shuffle(rows)
    out=[]
    for k in range(1,L+2):
        groups={field:collections.defaultdict(collections.Counter) for field in ('path','end','end_orbit','last_dir','last_turn')}
        for r in rows:
            key=r['trace'][-k:]
            for f,g in groups.items():g[key][r[f]]+=1
        a={f:summarize(g) for f,g in groups.items()}
        clusters=collections.Counter(sum(c.values()) for c in groups['path'].values())
        out.append(dict(history=k,exact=a,cluster_size_histogram=dict(sorted(clusters.items())),heldout_turn=evaluate(rows,k,'last_turn'),shuffled_turn=evaluate(rows,k,'last_turn',True),heldout_endpoint_orbit=evaluate(rows,k,'end_orbit'),shuffled_endpoint_orbit=evaluate(rows,k,'end_orbit',True)))
    # exact future choice null: append any of 6 steps to each existing path
    # uniform independent step implies exactly equal direction counts for every prefix; unsigned turn counts 1,2,2,1.
    return dict(length=L,paths=len(rows),history=out,absolute_orientation_symmetry_checked=len(rows),signed_mod3_walkback_verified=len(rows),future_direction_oracle=1/6,future_unsigned_turn_oracle=1/3,translation_alias_period=105)
def main():
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    result=[run(L) for L in (3,4,5,6)]
    a.out.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
