"""CC0. Anchor ablation at length six; complete paths, no network."""
import itertools,collections,json
from probe import D,marker
L=6
# D6 quotient represents same route up to one rigid rotation/reflection.
def canon(w):
 return min(tuple((s*x+r)%6 for x in w) for r in range(6) for s in (-1,1))
def rel(w):return tuple((x-w[0])%6 for x in w)
def chirality(w):
 # First noncollinear move relative to the initial heading: 1/-1 or 0 if none.
 for d in rel(w)[1:]:
  if d in (1,2):return 1
  if d in (4,5):return -1
 return 0
g=collections.defaultdict(lambda:collections.defaultdict(collections.Counter))
for w in itertools.product(range(6),repeat=L):
 a=b=0;t=[marker(0,0)];pts=[(0,0)]
 for d in w:
  da,db=D[d];a+=da;b+=db;pts.append((a,b));t.append(marker(a,b))
 t=tuple(t)
 features={'marker history':t,'history + initial heading':(t,w[0]),'history + initial heading + chirality':(t,w[0],chirality(w)),'history + signed endpoint':(t,pts[-1]),'history + signed midpoint and endpoint':(t,pts[3],pts[-1]),'history + signed residue at each step':(t,tuple((a%3,b%3) for a,b in pts))}
 for k,x in features.items():
  g[k][x][w]+=1
for k in g:
 c=g[k];cnt=sum(sum(v.values()) for v in c.values())
 uq=sum(sum(v.values()) for v in c.values() if len(v)==1)
 orb=sum(sum(v.values()) for v in c.values() if len({canon(w) for w in v})==1)
 print(k,len(c),uq,orb,max(map(len,c.values())))
print('N',cnt)
