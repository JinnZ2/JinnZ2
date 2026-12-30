"""CC0. Claude audit of GPT hex_coherence_probe v1. Stdlib only. Usage: python3 audit_hexcoh.py <dir with GPT scripts>"""
import sys, zlib, bz2, lzma, random
from collections import Counter
sys.path.insert(0, sys.argv[1])
import hex_coherence_probe as C
from hex_gradient_probe import W, H, T
N = W*H
SC = ('dense-original','translation','translation-color','mixed-sparse-noise','independent-noise')
def frames(s, Tn=T): return [C.make(s, t) for t in range(Tn)]
def flat(fr): return bytes(v for f in fr for px in f for v in px)

print('A1 shift ambiguity: per candidate shift, sample matches of best delta / 61 (frame 1 vs 0)')
for s in SC[:3]:
    f0, f1 = C.make(s,0), C.make(s,1)
    full = []
    for dx,dy in C.SHIFTS:
        c = Counter(C.diff(f1[i], f0[C.src(i,dx,dy)]) for i in C.SAMPLE)
        d, n = c.most_common(1)[0]
        exact = all(C.add(f0[C.src(i,dx,dy)], d) == f1[i] for i in range(N))
        full.append((dx,dy,d,n,exact))
    nexact = sum(e for *_, e in full); n61 = sum(1 for x in full if x[3]==61)
    print(f'  {s}: shifts giving exact full-frame prediction = {nexact}/25; shifts with 61/61 sample agreement = {n61}; selected = first max = {full[0][:3] if full[0][3]==max(x[3] for x in full) else [x[:3] for x in full if x[3]==max(y[3] for y in full)][0]}')

print('A2 mixed-sparse-noise residual origin (per predicted frame): new noise vs carried noise')
fr = frames('mixed-sparse-noise'); tot=0; per=[]
for t in range(1,T):
    prev, p = fr[t-1], fr[t]
    pred = [C.add(prev[C.src(i,1,0)], ((13),(37),(57))) for i in range(N)]
    mism = sum(pred[i]!=p[i] for i in range(N)); per.append(mism); tot+=mism
print(f'  total {tot} (GPT 1491); per frame min {min(per)} max {max(per)} mean {tot/len(per):.2f}; injected 16/frame')
# clean-reference control: predict from noise-free texture stream
clean = frames('translation-color'); tot2=0
for t in range(1,T):
    pred = [C.add(clean[t-1][C.src(i,1,0)], (13,37,57)) for i in range(N)]
    tot2 += sum(pred[i]!=fr[t][i] for i in range(N))
print(f'  same frames predicted from a noise-free reference: {tot2} residuals')

print('A3 modeled bytes vs T (dense-original family: 1 raw frame + 6 B/frame)')
for Tn in (2,8,48,480,4800):
    b = (8+N*24 + (Tn-1)*48)//8; r = N*Tn*3
    print(f'  T={Tn}: {b} B vs raw {r} B -> {100*(1-b/r):.4f}%')

print('A4 actual byte streams, stdlib codecs (real bytes, container overhead included); modeled GPT bytes for comparison')
GPTB = {'dense-original':3355,'translation':3355,'translation-color':3355,'mixed-sparse-noise':13844,'independent-noise':147504}
def tdiff(fr):
    out = bytearray(flat(fr[:1]))
    for t in range(1,len(fr)):
        out += bytes((a-b)%256 for pa,pb in zip(fr[t],fr[t-1]) for a,b in zip(pa,pb))
    return bytes(out)
def med(a,b,c):
    return max(min(a,b),min(max(a,b),c))
def intra_med(fr):  # FFV1/LOCO-I style median predictor, zero outside frame, per channel
    out = bytearray()
    for f in fr:
        for k in range(3):
            for y in range(H):
                for x in range(W):
                    v=f[y*W+x][k]; L=f[y*W+x-1][k] if x else 0; Tp=f[(y-1)*W+x][k] if y else 0; TL=f[(y-1)*W+x-1][k] if x and y else 0
                    out.append((v-med(L,Tp,L+Tp-TL))%256)
    return bytes(out)
print('  scene | GPT modeled | lzma raw | lzma tdiff | bz2 tdiff | zlib9 tdiff | lzma intra-median')
for s in SC:
    fr = frames(s); raw = flat(fr); td = tdiff(fr); im = intra_med(fr)
    row = [len(lzma.compress(raw,preset=9|lzma.PRESET_EXTREME)), len(lzma.compress(td,preset=9|lzma.PRESET_EXTREME)),
           len(bz2.compress(td,9)), len(zlib.compress(td,9)), len(lzma.compress(im,preset=9|lzma.PRESET_EXTREME))]
    print(' ', s, GPTB[s], *row, sep=' | ')

print('A5 physical-scope variant: brightness step that saturates (clip at 0/255) instead of wrapping mod 256')
rng = random.Random(7); tex=[tuple(rng.randrange(40,216) for _ in range(3)) for _ in range(N)]
def phys(t):  # shift right 1 px/frame, periodic; brightness +6/frame, clipped
    return [tuple(min(255,max(0,v+6*t)) for v in tex[C.src(i,t,0)]) for i in range(N)]
def run_on(gen):
    prev=None; bits=0; res=0; pf=0
    for t in range(T):
        p=gen(t); raw=8+N*24
        if prev is None: bits+=raw; prev=p; continue
        best=None
        for dx,dy in C.SHIFTS:
            c=Counter(C.diff(p[i],prev[C.src(i,dx,dy)]) for i in C.SAMPLE); d,n=c.most_common(1)[0]
            if best is None or n>best[0]: best=(n,dx,dy,d)
        n,dx,dy,d=best; pred=[C.add(prev[C.src(i,dx,dy)],d) for i in range(N)]
        mm=[i for i in range(N) if pred[i]!=p[i]]; cost=8+40+(N+24*len(mm) if mm else 0)
        if cost<raw: bits+=cost; res+=len(mm); pf+=1
        else: bits+=raw
        prev=p
    return bits//8,pf,res
b,pf,res = run_on(phys); fr=[phys(t) for t in range(T)]
print(f'  clipped brightness: modeled {b} B, predictive frames {pf}/47, residual pixels {res}; lzma tdiff {len(lzma.compress(tdiff(fr),preset=9|lzma.PRESET_EXTREME))} B; raw {N*T*3}')
def nonper(t):  # translation with new content entering at left edge (non-periodic), no brightness change
    big = [tuple(random.Random(1000+ (x - t) * 97 + y).randrange(256) for _ in range(3)) for y in range(H) for x in range(W)]
    return big
b,pf,res = run_on(nonper)
print(f'  non-periodic boundary (fresh column enters each frame): modeled {b} B, predictive frames {pf}/47, residual pixels {res} (32/frame expected from the entering column)')
