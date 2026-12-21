"""CC0. Exclude immediate reversal and every previously visited relative location."""
import itertools,collections,json
from relay import N,D,T,marks
def run(actions):
 pos=(0,0);visited={pos}
 for d in actions:pos=tuple(a+b for a,b in zip(pos,D[d]));visited.add(pos)
 novel=[a for a,delta in enumerate(D) if tuple(x+y for x,y in zip(pos,delta)) not in visited]
 groups=collections.defaultdict(list)
 for s in range(N):
  i=s;h=[marks[i]]
  for a in actions:i=T[i][a];h.append(marks[i])
  groups[tuple(h)].append(i)
 total=0;unknown=0;correct=0;example=None;all_good_unknown=0
 for h,ss in groups.items():
  if len(ss)<=1:continue
  n=len(ss);unknown+=n
  results={a:{marks[T[i][a]] for i in ss} for a in range(6)}
  good=[a for a in novel if len(results[a])==1]
  total+=n*len(novel);correct+=n*len(good)
  if all(len(x)==1 for x in results.values()):
   all_good_unknown+=n
   if example is None:example=dict(marker_history=h,phases=len(ss),next_markers={str(a):next(iter(v)) for a,v in results.items()})
 return dict(actions=actions,unknown_phases=unknown,novel_actions=novel,conditional_novel_hit=correct/total if total else None,novel_hits=correct,novel_trials=total,all_actions_sufficient_unknown_phases=all_good_unknown,example=example)
def main():
 rows=[]
 for k in (0,1,2):
  r=[run(a) for a in itertools.product(range(6),repeat=k)]
  rows.append(dict(history_steps=k,hits=sum(a['novel_hits'] for a in r),trials=sum(a['novel_trials'] for a in r),first_all_sufficient=next((a for a in r if a['example']),None)))
 selected=[run(w) for w in [(0,)*6,(0,1,2,3,4,5),(0,3,0,3,0,3),(0,1,3,4,2,5)]]
 print(json.dumps(dict(exhaustive=rows,selected=selected),indent=2,sort_keys=True))
if __name__=='__main__':main()
