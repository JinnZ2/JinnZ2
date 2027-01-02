"""Synthetic resource relations: full vs selective recomputation. CC0."""
import heapq, json, random
from collections import defaultdict
BASE=dict(arrival=4,collect=8,departure=20,path=3,rate=1,limit=8,
          slots=6,count=4,mass_unit=2,volume_unit=3,carry=12,storage=15,
          power=1,chilled=1,width=4,height=5,cwidth=3,cheight=4,closure=1,
          mode=1,alt_limit=5)
N=[
("wait","arrival collect",lambda v:max(0,v["collect"]-v["arrival"])),
("arrived","arrival collect",lambda v:v["arrival"]<=v["collect"]),
("return_time","collect path",lambda v:v["collect"]+v["path"]),
("time_ok","return_time departure",lambda v:v["return_time"]<=v["departure"]),
("schedule_ok","arrived time_ok",lambda v:v["arrived"] and v["time_ok"]),
("exposure","wait rate",lambda v:v["wait"]*v["rate"]),
("active_limit","mode limit alt_limit",lambda v:v["limit"] if v["mode"]==1 else v["alt_limit"]),
("exposure_ok","exposure active_limit",lambda v:v["exposure"]<=v["active_limit"]),
("receive_ok","slots count",lambda v:v["count"]<=v["slots"]),
("mass","count mass_unit",lambda v:v["count"]*v["mass_unit"]),
("volume","count volume_unit",lambda v:v["count"]*v["volume_unit"]),
("carry_ok","mass carry",lambda v:v["mass"]<=v["carry"]),
("storage_ok","volume storage",lambda v:v["volume"]<=v["storage"]),
("power_ok","power chilled",lambda v:not v["chilled"] or bool(v["power"])),
("storage_usable","storage_ok power_ok",lambda v:v["storage_ok"] and v["power_ok"]),
("width_margin","width cwidth",lambda v:v["width"]-v["cwidth"]),
("height_margin","height cheight",lambda v:v["height"]-v["cheight"]),
("fit","width_margin height_margin",lambda v:v["width_margin"]>=0 and v["height_margin"]>=0),
("closed","closure",lambda v:bool(v["closure"])),
("container_usable","fit closed",lambda v:v["fit"] and v["closed"]),
("receipt_usable","schedule_ok exposure_ok receive_ok",lambda v:v["schedule_ok"] and v["exposure_ok"] and v["receive_ok"]),
("transport_usable","carry_ok storage_usable",lambda v:v["carry_ok"] and v["storage_usable"]),
("condition_vector","receipt_usable transport_usable container_usable",lambda v:(v["receipt_usable"],v["transport_usable"],v["container_usable"])),
("all_conditions_hold","condition_vector",lambda v:all(v["condition_vector"]))]
class Tracked(dict):
    def __init__(self,v):
        super().__init__(v);self.reads=set()
    def __getitem__(self,k):
        self.reads.add(k);return super().__getitem__(k)
def evaluate(node,v):
    name,deps,f=node
    t=Tracked(v);x=f(t)
    if t.reads-set(deps.split()):raise ValueError((name,sorted(t.reads-set(deps.split()))))
    return x
def full(s):
    v=dict(s)
    for n in N:v[n[0]]=evaluate(n,v)
    return v
class Delta:
    def __init__(self,ns=N):
        self.ns=ns;self.v=full(BASE);self.users=defaultdict(list)
        seen=set(BASE)
        for i,(name,deps,_) in enumerate(ns):
            assert set(deps.split())<=seen and name not in seen
            for d in deps.split():self.users[d].append(i)
            seen.add(name)
    def update(self,cs,audit=True):
        q=[];scheduled=set();touched=[]
        def schedule(k):
            for i in self.users[k]:
                if i not in scheduled:
                    scheduled.add(i);heapq.heappush(q,i)
        for k,x in cs.items():
            assert k in BASE
            if self.v[k]!=x:self.v[k]=x;schedule(k)
        while q:
            i=heapq.heappop(q);n=self.ns[i];name=n[0]
            x=evaluate(n,self.v) if audit else n[2](self.v);touched.append(name)
            if x!=self.v[name]:self.v[name]=x;schedule(name)
        return touched
def main():
    d=Delta();s=dict(BASE);examples=[]
    for label,cs in [
        ("delivery_delay",{"arrival":10}),
        ("container_height",{"cheight":7}),
        ("environment",{"rate":3}),
        ("rule_scope",{"mode":2}),
        ("no_change",{"mode":2}),
        ("coupled_changes",{"arrival":3,"collect":12,"departure":14,"count":8,"power":0}),
        ("restore",BASE)]:
        s.update(cs);ops=d.update(cs);assert d.v==full(s)
        examples.append(dict(case=label,full=len(N),incremental=len(ops),recomputed=ops))
    rng=random.Random(20261217);total=10000;count=0;zero=0;maximum=0;buckets={}
    for i in range(total):
        width=[1,1,1,2,4,len(BASE)][i%6]
        keys=rng.sample(list(BASE),width)
        cs={k:rng.choice(range(2) if k in ("power","chilled","closure") else range(1,3) if k=="mode" else range(21)) for k in keys}
        if i%17==0:cs={k:s[k] for k in keys}
        s.update(cs);ops=d.update(cs);assert d.v==full(s),i
        count+=len(ops);zero+=not ops;maximum=max(maximum,len(ops))
        a=buckets.setdefault(str(width),dict(updates=0,full=0,incremental=0))
        a["updates"]+=1;a["full"]+=len(N);a["incremental"]+=len(ops)
    broken=[(n,d.replace(" rate","") if n=="exposure" else d,f) for n,d,f in N]
    b=Delta(broken);touched=b.update({"rate":3},audit=False)
    target=full(dict(BASE,rate=3));mismatch=sorted(k for k in target if b.v[k]!=target[k])
    assert "exposure" in mismatch and "all_conditions_hold" in mismatch
    try:evaluate(next(n for n in broken if n[0]=="exposure"),dict(BASE,wait=4))
    except ValueError as e:audit=str(e)
    else:raise AssertionError("missing dependency not discovered")
    print(json.dumps(dict(scope="synthetic fixed DAG, exact ordinal values, count of node evaluations only",
        sources=len(BASE),nodes=len(N),examples=examples,random_updates=total,equality_failures=0,
        full_evals=total*len(N),incremental_evals=count,saved_fraction=1-count/(total*len(N)),
        max_incremental=maximum,zero_eval_updates=zero,by_width=buckets,
        break_probe=dict(omitted_edge=["rate","exposure"],mismatches=mismatch,touched=touched,direct_read_audit=audit)),
        indent=2,sort_keys=True))
if __name__=="__main__":main()
