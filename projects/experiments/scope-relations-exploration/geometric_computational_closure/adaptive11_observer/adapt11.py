"""Adaptive half-window observer vs fixed reads. CC0. Finite toy, exact integer."""
from functools import lru_cache
import json
def experiment(m):
    n=2*m
    allmask=(1<<n)-1
    halves=[sum(1<<s for s in range(n) if ((s-p)%n)//m==0) for p in range(n)]
    dist=lambda a,b:min((a-b)%n,(b-a)%n)
    impossible=10**9
    choice={}
    @lru_cache(None)
    def opt(c,p,q):
        if c.bit_count()<=1:return 0
        if q==0 or c.bit_count()>2**q:return impossible
        best=impossible
        for a,h in enumerate(halves):
            left=c&h;right=c&~h
            if not left or not right:continue
            v=dist(p,a)+max(opt(left,a,q-1),opt(right,a,q-1))
            if v<best:best=v;choice[(c,p,q)]=a
        return best
    first=halves[0]
    table=[]
    for q in range(1,m+1):
        v=max(opt(first,0,q-1),opt(allmask^first,0,q-1))
        table.append(dict(reads=q,min_worst_movement=None if v>=impossible else v))
    qmin=next(x['reads'] for x in table if x['min_worst_movement'] is not None)
    leaf=[]
    def trace(s):
        c=allmask;p=0;q=qmin;travel=0;path=[]
        while True:
            r=((s-p)%n)//m
            c&=halves[p] if r==0 else allmask^halves[p]
            path.append(dict(anchor=p,read=r,remaining=c.bit_count()))
            q-=1
            if c.bit_count()==1:
                assert c==1<<s
                return dict(target=s,reads=len(path),movement=travel,trace=path)
            a=choice[c,p,q]
            travel+=dist(p,a);p=a
    leaf=[trace(s) for s in range(n)]
    assert max(x['reads'] for x in leaf)==qmin
    assert max(x['movement'] for x in leaf)==table[qmin-1]['min_worst_movement']
    fixed=[]
    for k in (1,2):
        signatures={tuple(((s-j*k)%n)//m for j in range(m)) for s in range(n)}
        fixed.append(dict(stride=k,reads=m,movement=(m-1)*dist(0,k),distinct=len(signatures)))
    return dict(m=m,n=n,minimum_worst_reads=qmin,frontier=table,selected_policy=leaf,
                average_reads=sum(x["reads"] for x in leaf)/n,
                mean_movement=sum(x["movement"] for x in leaf)/n,
                fixed= fixed)
if __name__=="__main__":
    print(json.dumps({"scope":"C(2m), fixed unknown target, initial anchor 0, noiseless half-window reads, free choice of next anchor, movement cost shortest graph distance, no physical claim",
        "results":[experiment(m) for m in (5,7,8,9,11,12,13)]},separators=(",",":"),sort_keys=True))
