#!/usr/bin/env python3
"""CC0. Hidden-origin finite state and local predictive sufficiency. Python stdlib."""
import itertools, collections, json, argparse, math
from pathlib import Path
D=((1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1))
M=105
def marker(a,b):
 P=a*b*(a+b);Q=a*a+a*b+b*b;H=(a-b)*(2*a+b)*(a+2*b)
 return tuple(8 if a%p==b%p==0 else (P%p==0)+2*(Q%p==0)+4*(H%p==0) for p in (3,5,7))
S=list(itertools.product(range(M),repeat=2))
N=len(S)
marks=[marker(*s) for s in S]
T=[tuple(((a+x)%M)*M+(b+y)%M for x,y in D) for a,b in S]
def classes(keys):
 d={};out=[]
 for k in keys:
  if k not in d:d[k]=len(d)
  out.append(d[k])
 return out
def refine():
 label=classes(marks);out=[]
 for n in range(30):
  new=classes((label[i],tuple(label[j] for j in T[i])) for i in range(N))
  out.append(dict(depth=n+1,classes=max(new)+1,max_group=max(collections.Counter(new).values())))
  if new==label:return out
  label=new
 raise AssertionError('did not stabilize')
def stats(actions):
 groups=collections.defaultdict(list)
 for s in range(N):
  i=s; h=[marks[i]]
  for a in actions:i=T[i][a];h.append(marks[i])
  groups[tuple(h)].append(i)
 known=all_next=next_hits=next_total=nonlocal_next=nonlocal_all=0
 examples=[]
 for h,states in groups.items():
  n=len(states)
  known+=n if n==1 else 0
  outputs=[collections.Counter(marks[T[i][a]] for i in states) for a in range(6)]
  good=sum(len(x)==1 for x in outputs)
  all_next+=n if good==6 else 0
  next_hits+=n*good;next_total+=n*6
  if n>1:
   nonlocal_next+=n*good
   nonlocal_all+=n if good==6 else 0
   if good and len(examples)<4:
    examples.append(dict(history=h,phase_count=n,determinate_actions=[a for a,c in enumerate(outputs) if len(c)==1],next_markers={str(a):next(iter(c)) for a,c in enumerate(outputs) if len(c)==1}))
 return dict(actions=actions,clusters=len(groups),unique_phase_fraction=known/N,all_next_marker_fraction=all_next/N,per_action_next_marker_fraction=next_hits/next_total,unlocalized_but_next_marker_fraction=nonlocal_next/next_total,unlocalized_but_all_next_fraction=nonlocal_all/N,max_cluster=max(map(len,groups.values())),examples=examples)
def avg(rows,fields):
 return {f:sum(r[f] for r in rows)/len(rows) for f in fields}
def main():
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);args=p.parse_args()
 fields=['unique_phase_fraction','all_next_marker_fraction','per_action_next_marker_fraction','unlocalized_but_next_marker_fraction','unlocalized_but_all_next_fraction']
 exhaustive=[]
 for k in range(3):
  rows=[stats(w) for w in itertools.product(range(6),repeat=k)]
  exhaustive.append(dict(history_steps=k,action_strings=len(rows),mean=avg(rows,fields),min={f:min(r[f] for r in rows) for f in fields},max={f:max(r[f] for r in rows) for f in fields},first=rows[0]))
 selected=[stats(w) for w in [(0,)*k for k in (3,4,6,8,12)]+[(0,1,2,3,4,5),(0,3,0,3,0,3),(0,1,3,4,2,5)]]
 out=dict(period=M,states=N,initial_marker_classes=len(set(marks)),controlled_future_partition=refine(),exhaustive_short=exhaustive,selected_long=selected)
 args.out.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
