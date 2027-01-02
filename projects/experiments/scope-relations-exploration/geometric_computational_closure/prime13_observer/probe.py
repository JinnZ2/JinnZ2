#!/usr/bin/env python3
"""Odd 13-state ring, binary lift, situated stride observations (CC0).
Exact finite integer classes, no floating energies, no network.
"""
from collections import defaultdict
from itertools import product, combinations
from math import gcd
import json

def groups(states, f):
    out=defaultdict(list)
    for s in states: out[f(s)].append(s)
    return list(out.values())

def coupling_class(s,p,m):
    # Exact equality class of sin^2(pi*(s-p)/m) on mod-m phase.
    d=(s-p)%m
    return min(d,m-d)

def half(s,p,m):
    return ((s-p)%(2*m))//m

def stride_classes(m,k,nsamples):
    # Unknown initial observer p, fixed target s=0, known movement k.
    return groups(range(2*m),
                  lambda p:tuple(half(0,(p+j*k)%(2*m),m)
                                 for j in range(nsamples)))

def stride_sweep(m):
    rows=[]
    for k in range(2*m):
        signatures=[len(stride_classes(m,k,j)) for j in range(1,m+1)]
        expected=2*(m//gcd(m,k))
        assert signatures[-1]==expected
        assert signatures==[2*min(j,m//gcd(m,k)) for j in range(1,m+1)]
        rows.append({"stride":k,"actual_path_period":2*m//gcd(2*m,k),
                     "distinct_anchor_partitions":m//gcd(m,k),
                     "signature_count":signatures[-1],
                     "prefix_counts":signatures,
                     "unique_localization":signatures[-1]==2*m})
    return rows

def metric_sweep(m):
    code={s:tuple(half(s,p,m) for p in range(m)) for s in range(2*m)}
    assert len(set(code.values()))==2*m
    bad=0
    for a,b in product(range(2*m),repeat=2):
        distance=min((a-b)%(2*m),(b-a)%(2*m))
        hamming=sum(x!=y for x,y in zip(code[a],code[b]))
        bad+=distance!=hamming
    assert bad==0
    return {"m":m,"pair_checks":(2*m)**2,"failures":bad,
            "ambient_bits":m,
            "valid_codes":2*m,
            "invalid_codes":2**m-2*m,
            "codebook":{str(s):"".join(map(str,c)) for s,c in code.items()}}

def main():
    m=13
    # Base shape C13 and lifted C26; coupling equality classes only.
    base=list(range(m)); lifted=list(range(2*m))
    one=len(groups(base,lambda s:coupling_class(s,0,m)))
    two_counts=[len(groups(base,lambda s:(coupling_class(s,p,m),coupling_class(s,q,m))))
                for p,q in product(base,repeat=2) if p!=q]
    assert one==7 and all(k==13 for k in two_counts)
    lift_classes=groups(lifted,lambda s:tuple(coupling_class(s,p,m) for p in lifted))
    assert len(lift_classes)==13 and all(len(g)==2 for g in lift_classes)
    # Toggle h on every projected elementary step. A lift t has
    # projected phase r=t%m, sheet b=t//m, path-toggle bit h=t%2.
    # For odd m, h=(r+b)%2. Do not substitute b for h.
    for t in lifted:
        r=t%m;b=t//m;h=t%2
        assert h==(r+b)%2
        assert (t+m)%m==r and (t+m)%2!=h and (t+2*m)%(2*m)==t
    rows13=stride_sweep(13);rows12=stride_sweep(12)
    all_rows=sum(len(stride_sweep(k)) for k in range(2,21))
    result={"scope":{"m":m,"base_states":m,"lift_states":2*m,
                     "relative_H":"floor(((s-p) mod 2m)/m)",
                     "coupling":"equality class only, not a numeric energy",
                     "known_reference_s":0,"known_oriented_stride":True,
                     "feedback":"not modeled","cost":"UNKNOWN"},
            "base_coupling":{"single_anchor_classes":one,
                             "two_distinct_anchor_cases":len(two_counts),
                             "two_distinct_anchor_unique":sum(x==13 for x in two_counts),
                             "lift_all_coupling_fibers":lift_classes},
            "lift_relation":{"r":"t mod 13","b":"floor(t/13)","h_path":"t mod 2",
                             "h_relation":"h_path=(r+b) mod 2",
                             "first_return_visible":13,"first_return_full":26},
            "stride13":rows13,"stride12_control":rows12,
            "general_stride_rows_checked_m2_to20":all_rows,
            "metric_26":metric_sweep(13)}
    print(json.dumps(result,sort_keys=True,indent=2))
if __name__=="__main__":main()
