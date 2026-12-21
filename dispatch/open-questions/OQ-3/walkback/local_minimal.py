"""CC0. Local collision boundaries and adaptive sign readout."""
import collections,itertools,json, math
from pathlib import Path
from minimal import D,q,marker,sign
def r(a,b):return max(abs(a),abs(b),abs(a+b))
B=30
bins=collections.defaultdict(collections.Counter); first={}
for a,b in itertools.product(range(-B,B+1),repeat=2):
 if (a,b)==(0,0) or r(a,b)>B:continue
 options=collections.defaultdict(list); bare=collections.defaultdict(list); signed=collections.defaultdict(list)
 for d,(x,y) in enumerate(D):
  dq=q(a+x,b+y)-q(a,b);area=a*y-b*x;m=marker(a+x,b+y)
  options[(m,sign(dq),sign(area))].append(d)
  bare[(sign(dq),sign(area))].append(d)
  signed[(m,dq,sign(area))].append(d)
 for name,g in [('markers+signs',options),('signs only',bare),('markers+exact radial+area sign',signed)]:
  fails=[(k,v) for k,v in g.items() if len(v)>1]
  bins[name][r(a,b),bool(fails)]+=1
  if fails and (name not in first or r(a,b)<first[name]['radius']):
   first[name]=dict(radius=r(a,b),point=[a,b],key=list(fails[0][0]),directions=fails[0][1])
# Adaptive readout: know start/heading and previous decoded position. Observe next coarse marker for each step.
# One scalar mark (radial sign or area sign) if sufficient on the candidate subset; otherwise both, then exact radial delta if needed.
L=6
freq=collections.Counter();path_cost=collections.Counter()
for w in itertools.product(range(6),repeat=L):
 a=b=0;cost=0
 for i,d in enumerate(w):
  x,y=D[d]
  if i==0:kind='heading known'
  elif a==b==0:kind='origin reset';cost+=1
  else:
   m=marker(a+x,b+y)
   S=[j for j,(u,v) in enumerate(D) if marker(a+u,b+v)==m]
   feats=lambda j:(sign(q(a+D[j][0],b+D[j][1])-q(a,b)),sign(a*D[j][1]-b*D[j][0]))
   radial=[j for j in S if feats(j)[0]==feats(d)[0]]
   area=[j for j in S if feats(j)[1]==feats(d)[1]]
   if len(S)==1:kind='marker alone'
   elif len({feats(j)[0] for j in S})==len(S):kind='radial sign alone';cost+=1
   elif len({feats(j)[1] for j in S})==len(S):kind='area sign alone';cost+=1
   else:
    # Choose one sensor based only on known point and candidate set; then second if needed.
    split=lambda z:sum(n*n for n in collections.Counter(feats(j)[z] for j in S).values())
    z=min((0,1),key=split)
    S2=radial if z==0 else area
    cost+=1
    if len(S2)==1:kind='radial first' if z==0 else 'area first'
    else:
     cost+=1;kind='both signs'
     assert [j for j in S2 if feats(j)[1-z]==feats(d)[1-z]]==[d]
  freq[kind]+=1;a+=x;b+=y
 path_cost[cost]+=1
o=dict(bound=B,first_collision=first,local_counts={k:{str(rad):dict(safe=v[rad,False],ambiguous=v[rad,True]) for rad in range(1,B+1)} for k,v in bins.items()},adaptive_length=L,adaptive_events=dict(freq),adaptive_path_readout_count=dict(sorted(path_cost.items())),mean_additional_readouts=sum(k*v for k,v in path_cost.items())/6**L)
print(json.dumps(o,indent=2,sort_keys=True))
