"""CC0; synthetic lossless motion/color/noise separation probe. Python stdlib."""
import random
from hex_gradient_probe import W,H,T,frame
N=W*H
SHIFTS=[(0,0)]+[(x,y) for y in range(-2,3) for x in range(-2,3) if (x,y)!=(0,0)]
SAMPLE=[i for i in range(0,N,17)]
rng=random.Random(881)
texture=[tuple(rng.randrange(256) for _ in range(3)) for i in range(N)]
def src(i,dx,dy):
    x=i%W;y=i//W
    return ((y-dy)%H)*W+(x-dx)%W
def add(p,d):
    return tuple((v+w)%256 for v,w in zip(p,d))
def diff(a,b):
    return tuple((v-w)%256 for v,w in zip(a,b))
def make(s,t):
    if s=='dense-original':return frame('dense',t)
    if s=='independent-noise':
        r=random.Random(982+t);return [tuple(r.randrange(256) for _ in range(3)) for i in range(N)]
    d=(0,0,0) if s=='translation' else ((t*13)%256,(t*37)%256,(t*57)%256)
    p=[add(texture[src(i,t,0)],d) for i in range(N)]
    if s=='mixed-sparse-noise':
        r=random.Random(983+t)
        for i in r.sample(range(N),16):p[i]=tuple(r.randrange(256) for _ in range(3))
    return p
def run(s):
    prev=None; bits=checks=full=predframes=rawframes=residuals=0
    classes={}
    for t in range(T):
        p=make(s,t)
        raw=8+N*24 # mode byte + RGB
        if prev is None:
            bits+=raw;rawframes+=1;prev=p;continue
        # Candidate transforms, inferred from samples, not supplied the scene generation rule.
        # Find most common modular color delta per translation.
        from collections import Counter
        best=None
        for dx,dy in SHIFTS:
            c=Counter(diff(p[i],prev[src(i,dx,dy)]) for i in SAMPLE)
            d,n=c.most_common(1)[0];checks+=len(SAMPLE)
            if best is None or n>best[0]:best=(n,dx,dy,d)
        n,dx,dy,d=best
        pred=[add(prev[src(i,dx,dy)],d) for i in range(N)]
        full+=N
        mismatch=[i for i in range(N) if pred[i]!=p[i]]
        # Mode byte includes no-residual / residual marker.
        # Prediction params: 2 signed shift bytes + 3 modular delta bytes.
        # Residual mask N bits, plus 24 bits per exact replacement only when needed.
        cost=8+5*8+(N+24*len(mismatch) if mismatch else 0)
        if cost<raw:
            bits+=cost;predframes+=1;residuals+=len(mismatch)
            for i in mismatch:pred[i]=p[i]
            kind=('translation+' if (dx,dy)!=(0,0) else '')+('color' if d!=(0,0,0) else 'identity')
            classes[kind]=classes.get(kind,0)+1
            assert pred==p
            prev=pred
        else:
            bits+=raw;rawframes+=1;prev=p
    assert predframes+rawframes==T
    fixed=N*T*24
    return (bits//8,round(100*(1-bits/fixed),4),predframes,rawframes,residuals,checks,full,classes)
if __name__=='__main__':
    print('scene | modeled bytes | reduction_vs_raw_percent | predictive_frames | raw_frames | residual_pixels | sampled_candidate_pixel_checks | full_prediction_pixels | selected_transform_counts')
    for s in ('dense-original','translation','translation-color','mixed-sparse-noise','independent-noise'):
        print(s,*run(s),sep=' | ')
