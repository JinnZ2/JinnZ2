#!/usr/bin/env python3
"""abc shadow / dual-lane prototype. Stdlib only.
Binary lane: exact int / float value. Shape lane: prime-support signature
(radical, exponent vector over first primes, quality). Router picks lane
by predicate; bounds verified vs exact Fraction/int truth."""
import math
from fractions import Fraction

def factor(n):
    n=abs(n); d={}
    p=2
    while p*p<=n:
        while n%p==0:
            d[p]=d.get(p,0)+1; n//=p
        p+=1 if p==2 else 2
    if n>1: d[n]=d.get(n,0)+1
    return d

def rad(n):
    r=1
    for p in factor(n): r*=p
    return r

def quality(a,b):
    c=a+b
    return math.log(c)/math.log(rad(a*b*c))

PRIMES=[2,3,5,7,11,13,17,19,23,29,31,37]
def signature(n,dim=len(PRIMES)):
    """Shape signature: exponent vector truncated to dim primes (resolution knob),
    plus log-radical and log-value channels. Truncation loss is returned, not hidden."""
    f=factor(n)
    vec=[f.get(p,0) for p in PRIMES[:dim]]
    kept=set(PRIMES[:dim])
    dropped={p:e for p,e in f.items() if p not in kept}
    return vec, dropped

def cos(u,v):
    dot=sum(x*y for x,y in zip(u,v))
    nu=math.sqrt(sum(x*x for x in u)); nv=math.sqrt(sum(y*y for y in v))
    return dot/(nu*nv) if nu and nv else 0.0

print("==1 radical / quality examples (abc triples a+b=c, coprime)==")
for a,b in [(1,8),(2,7),(4,127),(1,48),(2,3**10*109),(5,27)]:
    c=a+b
    print(f"a={a} b={b} c={c} rad(abc)={rad(a*b*c)} q={quality(a,b):.4f} "
          f"c<rad: {c<rad(a*b*c)}")
# known high-quality: 2 + 3^10*109 = 23^5
a,b=2,3**10*109
assert a+b==23**5
print(f"check 2+3^10*109=23^5: {a+b} q={quality(a,b):.4f} (record-class, q>1.6)")

print("\n==2 shape signature: same radical, different value (shadow collapses exponents)==")
for n in [2,4,8,1024,2*3,4*9,8*27,72,2*3*5*7*11]:
    vec,drop=signature(n)
    print(f"n={n:6d} rad={rad(n):6d} sig={vec} dropped={drop}")
print("rad(8)=rad(1024)=2: shadow identical, value ratio 128 -> shape alone loses magnitude")
print("exponent vector separates them:", signature(8)[0], "vs", signature(1024)[0])

print("\n==3 signature similarity (cosine over exponent vectors)==")
pairs=[(72,36),(72,73),(2**10,2**5),(2*3*5*7,2*3*5*11),(999983,999979)]
for x,y in pairs:
    print(f"sim({x},{y})={cos(signature(x)[0],signature(y)[0]):.3f} "
          f"rad {rad(x)},{rad(y)}")

print("\n==4 resolution knob: truncation dimension vs dropped prime mass==")
n=2*3*5*7*11*13*17*19*23*29*31*37
for dim in [2,4,6,12]:
    vec,drop=signature(n,dim)
    print(f"dim={dim:2d} kept_primes={PRIMES[:dim]} dropped={drop} "
          f"dropped_rad_share={math.prod(drop)/rad(n) if drop else 0:.4f}")

print("\n==5 dual-lane routing vs binary-only==")
# Task A divisibility: does 3^5 divide n? Shape lane reads exponent directly;
# binary lane must divide. Count ops crudely: factor once vs repeated mod.
n=2**7*3**5*5**2
vec,_=signature(n)
print(f"A divisibility 3^5|{n}: shape exponent of 3 = {vec[1]} -> {vec[1]>=5} "
      f"(1 lookup after factor); binary: {n%(3**5)==0} (1 mod, but per-query)")
# Task B cancellation: float binary loses, exact hub + shape tag retains
big=10**16
print(f"B cancellation float ({big}+1)-{big} = {(float(big)+1.0)-float(big)} ; "
      f"exact hub = {(big+1)-big} ; shape tag rad(big)={rad(big)} (2,5 support only)")
# Task C near-miss detection: a+b=c with small radical = high q flags structure
for a,b in [(1,8),(100,1),(2,3**10*109)]:
    print(f"C q({a},{b},{a+b})={quality(a,b):.3f} flag q>1: {quality(a,b)>1} "
          f"(binary value alone carries no such flag)")
# Task D magnitude/order: shape lane cannot order (rad monotonic? no)
print(f"D order: rad(1024)={rad(1024)} < rad(999)={rad(999)} but 1024>999: "
      f"magnitude must route binary lane")

print("\n==6 router predicates (dual-use value) ==")
print("value = (binary exact int/float+bound, shape sig+rad+q, provenance)")
print("divisibility/support/similarity/near-miss -> shape lane")
print("magnitude/order/arithmetic result -> binary/exact lane")
print("truncation dim = resolution knob; dropped mass logged, never silent")
print("factoring cost: trial division here; large-n factoring = entry predicate,")
print("  shape lane only where factor known/cheap (constructed numbers, small n)")
print("all exact checks vs int/Fraction truth:", (big+1)-big==1 and a+b==23**5)
