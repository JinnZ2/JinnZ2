"""CC0. Additional relational observables vs fixed coordinates."""
import collections,itertools
from probe import D,marker
from anchors import canon
G=collections.defaultdict(lambda:collections.defaultdict(set))
# use separately computed features for all 46656 paths
for w in itertools.product(range(6),repeat=6):
 a=b=0;t=[marker(0,0)];norm=[0]
 for d in w:
  x,y=D[d];a+=x;b+=y;t.append(marker(a,b));norm.append(a*a+a*b+b*b)
 t=tuple(t);norm=tuple(norm)
 dt=tuple((b-a)%6 for a,b in zip(w,w[1:])); unsigned=tuple(min(x,6-x) for x in dt)
 q=canon(w)
 for k,f in {'marker + norm trajectory':(t,norm),'marker + unsigned turn sequence':(t,unsigned),'marker + directed turn sequence':(t,dt),'marker + directed turns + initial direction':(t,dt,w[0])}.items():
  G[k][f].add(w)
for k,g in G.items():
 print(k,len(g),sum(len(v) for v in g.values() if len(v)==1),sum(len(v) for v in g.values() if len({canon(w) for w in v})==1),max(map(len,g.values())))
