#!/usr/bin/env python3
"""CC0. Extension: possible next marker, not chosen next direction."""
import collections,itertools,json,random
from pathlib import Path
from probe import marker,D,summarize,evaluate
L=6
rows=[]
for w in itertools.product(range(6),repeat=L):
 a=b=0;t=[marker(a,b)]
 for d in w:
  da,db=D[d];a+=da;b+=db;t.append(marker(a,b))
 rows.append((w,tuple(t),(a,b)))
random.Random(20261221).shuffle(rows)
out=[]
for k in range(1,L+2):
 g=collections.defaultdict(collections.Counter);train=collections.defaultdict(collections.Counter);test=collections.defaultdict(collections.Counter)
 for i,(w,t,(a,b)) in enumerate(rows):
  key=t[-k:]
  for da,db in D:
   m=marker(a+da,b+db);g[key][m]+=1;(test if i%5==0 else train)[key][m]+=1
 prior=collections.Counter()
 for c in train.values():prior.update(c)
 mode=lambda c:min(c,key=lambda z:(-c[z],z))
 correct=sum(c[mode(train.get(key,prior))] for key,c in test.items())
 count=sum(sum(c.values()) for c in test.values())
 out.append(dict(history=k,exact=summarize(g),heldout_accuracy=correct/count,n_test=count))
Path('walkback/next.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print([(d['history'],round(d['exact']['oracle_accuracy'],4),round(d['heldout_accuracy'],4)) for d in out])
