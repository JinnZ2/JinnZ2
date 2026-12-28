"""CC0. Identify deterministic three-marker classes in all length-six paths."""
import itertools,collections,json
from probe import D,marker,turn
g=collections.defaultdict(collections.Counter)
for w in itertools.product(range(6),repeat=6):
 a=b=0;t=[marker(0,0)]
 for d in w:
  da,db=D[d];a+=da;b+=db;t.append(marker(a,b))
 g[tuple(t[-3:])][turn(w[-1],w[-2])]+=1
print(json.dumps([dict(history=k,turn_histogram=dict(sorted(v.items()))) for k,v in sorted(g.items())],indent=2,sort_keys=True))
