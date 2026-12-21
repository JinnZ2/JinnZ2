# CC0; Python 3 standard library only; no network.
import itertools,collections,json,random,math
D=((1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1))
M=105
def marker(a,b):
 P=a*b*(a+b);Q=a*a+a*b+b*b;H=(a-b)*(2*a+b)*(a+2*b)
 return tuple(8 if a%p==b%p==0 else (P%p==0)+2*(Q%p==0)+4*(H%p==0) for p in (3,5,7))
S=list(itertools.product(range(M),repeat=2))
N=len(S)
marks=[marker(*s) for s in S]
T=[tuple(((a+x)%M)*M+(b+y)%M for x,y in D) for a,b in S]
from collections import defaultdict,Counter
import json,random,math
# Fixed selected sequence and comparison straight path; control known.
seqs=[(0,1,3,4,2,5),(0,)*6,(0,3,0,3,0,3)]
times=(0,1,2,4,7,8,12)
TTLs=(0,4,5,8,10,11,12)
Y=[tuple(marks[j] for j in t) for t in T]
def groups(seq,k):
 g=defaultdict(list)
 for s in range(N):
  i=s;h=[marks[i]]
  for a in seq:i=T[i][a];h.append(marks[i])
  g[tuple(h[-k:])].append(i)
 return list(g.values())
def good(ss,a):return len({Y[s][a] for s in ss})==1
# Choice of adjacent probe minimizes number of cases remaining ambiguous, ties by direction.
def partition(ss,q):
 p=defaultdict(list)
 for s in ss:p[Y[s][q]].append(s)
 return list(p.values())
def outcome(ss,a,probes):
 if good(ss,a):return len(ss),0
 if not probes:return 0,0
 choices=[]
 for q in probes:
  p=partition(ss,q)
  hit=sum(len(v) for v in p if good(v,a))
  # secondary criterion expected remaining candidate count
  choices.append((-hit,sum(len(v)**2 for v in p),q,p))
 _,_,q,p=min(choices,key=lambda z:z[:3])
 h=sum(len(v) for v in p if good(v,a))
 return h,len(ss)
def run(seq):
 # novel destinations exclude all past positions
 pos=(0,0);visited={pos}
 for a in seq:pos=tuple(x+y for x,y in zip(pos,D[a]));visited.add(pos)
 novel=[a for a,d in enumerate(D) if tuple(x+y for x,y in zip(pos,d)) not in visited]
 # use novel actions only to avoid trivial revisit.
 rows=[]; min_k=[8]*N
 for ttl in TTLs:
  k=sum(12-t<=ttl for t in times);g=groups(seq,k)
  hit=relay=probes=full=localized=strict=randomhit=unloc=0
  for ss in g:
   localized+=len(ss) if len(ss)==1 else 0
   if all(good(ss,a) for a in novel):
    full+=len(ss)
    for s in ss:min_k[s]=min(min_k[s],k)
   for a in novel:
    if good(ss,a):hit+=len(ss)
    h,c=outcome(ss,a,[q for q in range(6) if q!=a]);relay+=h;probes+=c
    qs=[q for q in novel if q!=a]
    sh,_=outcome(ss,a,qs);strict+=sh
    if good(ss,a):
     randomhit+=len(ss)
     if len(ss)>1:unloc+=len(ss)
    else:
     choices=[]
     for q in qs:
      p=partition(ss,q)
      h=sum(len(v) for v in p if good(v,a))
      u=sum(len(v) for v in p if len(v)>1 and good(v,a))
      choices.append((-h,sum(len(v)**2 for v in p),q,u))
     randomhit+=sum(-z[0] for z in choices)/len(choices)
     unloc+=min(choices)[3]
  n=N*len(novel)
  rows.append(dict(ttl=ttl,k=k,passive=hit/n,relay=relay/n,probes=probes/n,all_novel=full/N,localized=localized/N,strict_relay=strict/n,random_novel_probe=randomhit/n,strict_unlocalized_success=unloc/n))
 # spatial smoothness compared against exact shuffled expected match probability and within-marker permutation null
 edges=[(s,T[s][a]) for s in range(N) for a in (0,1,2)]
 agree=sum(min_k[s]==min_k[t] for s,t in edges)/len(edges)
 c=Counter(min_k); null=sum(v*(v-1) for v in c.values())/(N*(N-1))
 # Marker conditional shuffle: preserve min-k distribution by current marker
 mg=defaultdict(list)
 for s in range(N):mg[marks[s]].append(s)
 rng=random.Random(73419); ns=[]
 for _ in range(40):
  shuffled=min_k.copy()
  for ss in mg.values():
   vs=[shuffled[s] for s in ss];rng.shuffle(vs)
   for s,v in zip(ss,vs):shuffled[s]=v
  ns.append(sum(shuffled[s]==shuffled[t] for s,t in edges)/len(edges))
 return dict(seq=seq,novel=novel,rows=rows,map_hist=dict(c),neighbor_agree=agree,null_global=null,null_marker_mean=sum(ns)/len(ns),null_marker_range=[min(ns),max(ns)])
print(json.dumps([run(s) for s in seqs],indent=2))
