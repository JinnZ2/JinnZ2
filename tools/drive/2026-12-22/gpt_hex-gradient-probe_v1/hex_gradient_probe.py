"""CC0. Isolated synthetic test; no dependencies, network, or biological claims."""
from itertools import product
from math import sqrt
W=H=32
T=48
B=4
SCENES=('smooth','moving','dense')
def frame(s,t):
    p=[]
    for y in range(H):
        for x in range(W):
            if s=='smooth':
                rgb=(30+x//4,60+y//4,90+(t//12))
            elif s=='moving':
                # Roughly equal luminance red and green object, moving across background.
                rgb=(190,40,50) if (x-(t%25))%32<6 and 10<=y<18 else (30,88,50)
            else:
                rgb=((17*x+31*y+13*t)%256,(71*x+19*y+37*t)%256,(11*x+7*y+57*t)%256)
            p.append(rgb)
    return p
def quant(v,b):
    q=(1<<b)-1
    return round(round(v*q/255)*255/q)
TILES=[[y*W+x for y in range(yy,yy+B) for x in range(xx,xx+B)] for yy in range(0,H,B) for xx in range(0,W,B)]
def encode(p,idx,side,bits):
    # Tile layout implied by tile mode; each sample has three channels.
    if side==1: return [tuple(quant(c,bits) for c in p[i]) for i in idx]
    a=tuple(quant(round(sum(p[i][k] for i in idx)/len(idx)),bits) for k in range(3))
    return [a]*len(idx)
def motionmask(a,b):
    return [max(abs(x-y) for x,y in zip(p,q))>=20 for p,q in zip(a,b)]
def run(s,mode,sp,bits,cad,st=12,tt=8,ct=5):
    dec=[(0,0,0)]*(W*H); mae=sq=0; tp=fp=fn=0; payload=checks=updates=0; prev=prevdec=None
    for t in range(T):
        p=frame(s,t)
        for idx in TILES:
            if mode=='fixed':
                if t%cad: continue
                side=sp; depth=bits
                # analytic payload: fixed schedule and mode, no per-tile flags.
            else:
                # full scan required, no claim of reduced input reads.
                checks+=len(idx)*3
                diff=max(abs(p[i][k]-dec[i][k]) for i in idx for k in range(3))
                # 1-bit change/unchanged flag per tile per frame; 2-bit mode on updates.
                payload+=1
                if t and diff<=tt: continue
                side=1 if max(max(p[i][k] for i in idx)-min(p[i][k] for i in idx) for k in range(3))>st else B
                depth=8 if max(abs(p[i][k]-quant(p[i][k],4)) for i in idx for k in range(3))>ct else 4
                payload+=2
            out=encode(p,idx,side,depth)
            payload+=(len(idx) if side==1 else 1)*3*depth
            updates+=1
            for i,v in zip(idx,out): dec[i]=v
        for a,b in zip(p,dec):
            for x,y in zip(a,b): mae+=abs(x-y); sq+=(x-y)**2
        if prev is not None:
            truth=motionmask(p,prev); pred=motionmask(dec,prevdec)
            tp+=sum(x and y for x,y in zip(truth,pred)); fp+=sum((not x) and y for x,y in zip(truth,pred)); fn+=sum(x and (not y) for x,y in zip(truth,pred))
        prev=p; prevdec=dec[:]
    n=W*H*T*3
    return (payload/8,mae/n,sqrt(sq/n),tp/(tp+fp+fn) if tp+fp+fn else None,checks,updates)
if __name__=='__main__':
    print('scene | mode | spatial block | bits/channel | cadence | bytes | MAE | RMSE | motion IoU | detector channel comparisons | tile updates')
    for scene in SCENES:
        for sp,bits,cad in product((1,4),(4,8),(1,2,4)):
            r=run(scene,'fixed',sp,bits,cad)
            print(scene,'fixed',sp,bits,cad,*[round(v,3) if v is not None else 'N/A' for v in r],sep=' | ')
        for st,tt,ct in ((0,0,0),(12,8,5),(24,16,8)):
            r=run(scene,'adaptive',1,8,1,st,tt,ct)
            print(scene,'adaptive',f'st={st}',f'ct={ct}',f'tt={tt}',*[round(v,3) if v is not None else 'N/A' for v in r],sep=' | ')
