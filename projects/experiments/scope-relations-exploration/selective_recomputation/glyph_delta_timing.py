"""Timing calibration: deliberately injected per-node work, no physical model."""
import json, random, time, statistics
from glyph_delta import BASE,N,Delta
rng=random.Random(61);changes=[]
for i in range(3000):
    keys=rng.sample(list(BASE),[1,1,1,2,4,len(BASE)][i%6])
    changes.append({k:rng.choice(range(2) if k in ("power","chilled","closure") else range(1,3) if k=="mode" else range(21)) for k in keys})
def wrap(f,work):
    if not work:return f
    def run(v):
        x=0
        for j in range(work):x=(x*33+j)%65521
        return f(v)
    return run
def measure(work):
    ns=[(name,deps,wrap(f,work)) for name,deps,f in N]
    def full_fast():
        v=dict(BASE)
        for cs in changes:
            v.update(cs)
            for n,_,f in ns:v[n]=f(v)
        return v
    def delta_fast():
        d=Delta(ns)
        for cs in changes:d.update(cs,audit=False)
        return d.v
    assert full_fast()==delta_fast()
    times={}
    for i in range(5):
        pair=[('full',full_fast),('delta',delta_fast)]
        if i%2:pair.reverse()
        for name,fn in pair:
            t=time.perf_counter();fn();times.setdefault(name,[]).append(time.perf_counter()-t)
    a=statistics.median(times['full']);b=statistics.median(times['delta'])
    return dict(injected_iterations=work,full_seconds=a,delta_seconds=b,full_over_delta=a/b,samples=times)
print(json.dumps({"scope":"host-specific timing, artificial work injection, 3000 updates, five repeats, audit disabled; no general speedup claim","rows":[measure(n) for n in (0,16,128)]},indent=2))
