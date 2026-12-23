#!/usr/bin/env python3
"""Base 2/10/12/16 representability, rounding, conversion. Stdlib, exact Fraction truth."""
from fractions import Fraction
from decimal import Decimal, getcontext
import math

def terminates(fr, base):
    d = fr.denominator
    # remove prime factors of base
    b = base; primes=set()
    p=2
    while p*p<=b:
        if b%p==0:
            primes.add(p)
            while b%p==0: b//=p
        p+=1
    if b>1: primes.add(b)
    for p in primes:
        while d%p==0: d//=p
    return d==1

def rounded(fr, base, digits):
    """Round fr to `digits` fractional digits in base; return (value Fraction, abs err, rel err)"""
    scale = base**digits
    n = fr*scale
    # round half even on Fraction
    fl = math.floor(n); rem = n-fl
    if rem>Fraction(1,2) or (rem==Fraction(1,2) and fl%2==1): fl+=1
    val = Fraction(fl, scale)
    err = abs(val-fr)
    return val, err, (err/abs(fr) if fr else err)

print("==1 exact termination by base (denominator prime factors subset of base)==")
fracs=[Fraction(1,3),Fraction(1,5),Fraction(1,10),Fraction(1,6),Fraction(1,7),Fraction(1,8),Fraction(1,12),Fraction(1,16),Fraction(1,100),Fraction(3,10)]
for f in fracs:
    print(f, {b: terminates(f,b) for b in (2,10,12,16)})

print("\n==2 rounding error, 12 fractional digits each base (digit count equal, bits differ)==")
for f in fracs:
    row=[]
    for b in (2,10,12,16):
        v,e,r=rounded(f,b,12); row.append(f"b{b}:rel={float(r):.2e}")
    print(f, " ".join(row))

print("\n==3 rounding error, equal information ~40 bits: digits=floor(40/log2(base))==")
for b in (2,10,12,16):
    d=int(40/math.log2(b)); print(f"base{b} digits={d} ulp={b**-d:.3e} bits/digit={math.log2(b):.3f}")
for f in fracs:
    row=[]
    for b in (2,10,12,16):
        d=int(40/math.log2(b)); v,e,r=rounded(f,b,d); row.append(f"b{b}:rel={float(r):.2e}")
    print(f, " ".join(row))

print("\n==4 divisibility / terminating unit fractions 1/2..1/24 count==")
for b in (2,10,12,16):
    ok=[n for n in range(2,25) if terminates(Fraction(1,n),b)]
    print(f"base{b}: {len(ok)}/23 terminate {ok}")

print("\n==5 IBM hex float wobbling precision (base16 exponent, 24-bit fraction)==")
# hex float: value = f * 16^e, f in [1/16,1), 24 bits => effective bits 21..24 by leading hex digit
for lead in range(1,16):
    eff = 24-(4-lead.bit_length())
    print(f"leading hex digit {lead:X}: effective bits={eff} u~2^-{eff}={2**-eff:.3e} ratio_vs_best={2**(24-eff)}")
print("binary float 24-bit: effective bits=24 always (normalized leading 1), u=2^-24=5.96e-08")

print("\n==6 decimal float (base10 exponent) wobble analogue, 7 decimal digits ~23.25 bits==")
for lead in range(1,10):
    # fraction in [0.1,1), leading digit d: relative ulp = 10^-7 / (d/10 approx) scale
    rel_ulp = 1e-7/(lead/10)
    print(f"leading dec digit {lead}: rel ulp~{rel_ulp:.2e} effective bits~{-math.log2(rel_ulp):.1f}")
print("0.1 decimal exact in decimal float; in binary64:", Fraction(0.1), "err=", float(abs(Fraction(0.1)-Fraction(1,10))))
getcontext().prec=28
print("Decimal 0.1+0.2 =", Decimal('0.1')+Decimal('0.2'), " float 0.1+0.2 =", 0.1+0.2)

print("\n==7 conversion boundary: decimal string -> binary64 -> decimal, exact vs rounded==")
for s in ['0.1','0.3','1.1','123456789.123456789','1e22','9007199254740993']:
    f=float(s); back=repr(f)
    exact = Fraction(Decimal(s))==Fraction(f)
    print(s, "-> float", back, "exact=",exact, "roundtrip_same_string=", back==s)

print("\n==8 base16 is notation for binary, not new grid: hex float exact conversion==")
for x in [0.1, 1/3, math.pi, 2**53+1]:
    hx=float.hex(float(x)); back=float.fromhex(hx)
    print(x, hx, "roundtrip_exact=", back==float(x))
print("base12 conversion: 1/3 exact 0.4_12 ; in binary64 err", float(abs(Fraction(1/3)-Fraction(1,3))))
print("1/10 exact base10/ ? base12 terminates?", terminates(Fraction(1,10),12), " base16?", terminates(Fraction(1,10),16))
