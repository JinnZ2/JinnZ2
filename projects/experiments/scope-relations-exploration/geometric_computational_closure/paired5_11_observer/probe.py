#!/usr/bin/env python3
"""5 and 11 paired observation instruments. CC0, stdlib only."""
import json
from collections import Counter
from itertools import product

def H(t,m):
    return (t % (2*m))//m

def sig(t,m,k,j):
    return tuple(H(t+i*k,m) for i in range(j))

def count(f):
    return len({f(t) for t in range(110)})

def main():
    rows=[]
    for j in range(1,12):
        a=count(lambda t:sig(t,5,2,j))
        b=count(lambda t:sig(t,11,2,j))
        g=Counter((sig(t,5,2,j),sig(t,11,2,j)) for t in range(110))
        rows.append(dict(samples=j,mod10=a,mod22=b,paired=len(g),
                         fiber_sizes=dict(sorted(Counter(g.values()).items()))))
    assert rows[4]['paired']==100 and rows[4]['fiber_sizes']=={1:90,2:10}
    assert rows[5]['paired']==110 and rows[5]['fiber_sizes']=={1:110}
    # Distinct modular coordinates for the shared state: parity compatibility.
    coordinates={(t%10,t%22) for t in range(110)}
    assert coordinates=={(a,b) for a,b in product(range(10),range(22)) if a%2==b%2}
    # Contrast: two strides on the SAME m=55 readout, not two modular instruments.
    direct=[count(lambda t:sig(t,55,k,55)) for k in (5,11)]
    union=count(lambda t:(sig(t,55,5,55),sig(t,55,11,55)))
    assert direct==[22,10] and union==30
    # Modular pair does not preserve the full C110 nearest-path metric.
    bad=0
    for a,b in product(range(110),repeat=2):
        ring=min((a-b)%110,(b-a)%110)
        d=sum(H(a+i,m)!=H(b+i,m) for m in (5,11) for i in range(m))
        bad+=ring!=d
    assert bad==11550
    print(json.dumps({'scope':{'shared_states':110,'moduli':[10,22],
        'stride':2,'known_reference':0,'direction_known':True,'feedback':False,
        'cost':'UNKNOWN'},'prefixes':rows,'direct_m55_strides_5_11':direct,
        'direct_m55_paired':union,'compatible_coordinate_pairs':len(coordinates),
        'incompatible_coordinate_pairs':220-len(coordinates),
        'full_ring_metric_mismatches':bad,'metric_pairs':110**2},
        sort_keys=True,indent=2))
if __name__=='__main__':
    main()
