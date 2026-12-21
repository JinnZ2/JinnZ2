#!/usr/bin/env python3
"""CC0. Exhaustive local relational readout ablation, triangular unit steps."""
import itertools,collections,math,json, argparse
from pathlib import Path
D=((1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1))
def q(a,b):return a*a+a*b+b*b
def marker(a,b):
 P=a*b*(a+b);Q=q(a,b);H=(a-b)*(2*a+b)*(a+2*b)
 return tuple(8 if a%p==b%p==0 else (P%p==0)+2*(Q%p==0)+4*(H%p==0) for p in (3,5,7))
def sign(n):return (n>0)-(n<0)
def run(L):
 groups=collections.defaultdict(collections.Counter)
 reset_count=collections.Counter()
 local=collections.Counter()
 max_reset=0
 for w in itertools.product(range(6),repeat=L):
  a=b=0;marks=[];dq=[];ar=[];sg=[];reset=[];changes=[]
  for i,d in enumerate(w):
   x,y=D[d];delta=q(a+x,b+y)-q(a,b);cross=a*y-b*x
   dq.append(delta);ar.append(cross);sg.append(sign(cross))
   reset.append((d-w[i-1])%6 if i and a==b==0 else None)
   if i and a==b==0:max_reset=max(max_reset,sum(v is not None for v in reset))
   # local check with known preceding point + radial and handedness
   opts=[j for j,(u,v) in enumerate(D) if q(a+u,b+v)-q(a,b)==delta and sign(a*v-b*u)==sign(cross)]
   local[(a==b==0,len(opts))]+=1
   a+=x;b+=y;marks.append(marker(a,b))
   if i:changes.append((d-w[i-1])%6)
  M=tuple(marks);R=tuple(dq);A=tuple(ar);S=tuple(sg);T=tuple(reset);h=w[0]
  reset_count[sum(x is not None for x in T)]+=1
  reads={
  'markers':(M,h),
  'radial':(M,h,R),
  'area magnitude and sign':(M,h,A),
  'area sign':(M,h,S),
  'radial + area sign':(M,h,R,S),
  'radial + area sign + origin reset':(M,h,R,S,T),
  'radial modulo 2 + area sign + reset':(M,h,tuple(x%2 for x in R),S,T),
  'radial modulo 3 + area sign + reset':(M,h,tuple(x%3 for x in R),S,T),
  'radial modulo 5 + area sign + reset':(M,h,tuple(x%5 for x in R),S,T),
  'radial sign + area sign + reset':(M,h,tuple(sign(x) for x in R),S,T),
  'radial + area sign + reset (no markers)':(h,R,S,T),
  'directed turns + heading (control)':(h,tuple(changes))}
  for k,v in reads.items():groups[k][v]+=1
 out={}
 for k,g in groups.items():
  n=sum(g.values())
  out[k]=dict(classes=len(g),unique_paths=sum(v for v in g.values() if v==1),max_cluster=max(g.values()),conditional_entropy_bits=sum(v*math.log2(v) for v in g.values())/n)
 assert out['radial + area sign + origin reset']['unique_paths']==6**L
 assert out['radial + area sign + reset (no markers)']['unique_paths']==6**L
 return dict(length=L,paths=6**L,results=out,origin_resets=dict(sorted(reset_count.items())),local_checks={str(k):v for k,v in local.items()})
def main():
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);args=p.parse_args()
 args.out.write_text(json.dumps([run(L) for L in (3,4,5,6)],indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
