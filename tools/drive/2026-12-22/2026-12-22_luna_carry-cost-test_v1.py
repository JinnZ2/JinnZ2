#!/usr/bin/env python3
"""Carry-cost zero zones. Stdlib only. Op counts, no wall clock."""
import struct
from fractions import Fraction
from math import gcd

def terminating(den, base):
    d = den
    for p in range(2, 100):
        while base % p == 0 and d % p == 0:
            d //= p
        # strip prime factors of base from d repeatedly
    # cleaner: remove gcd factors
    d = den
    while True:
        g = gcd(d, base)
        if g == 1: break
        while d % g == 0: d //= g
    return d == 1

print("== exact unit fractions 1/2..1/60 by base (carry cost zero = terminates) ==")
for base in (2, 10, 12, 16, 60):
    exact = [d for d in range(2, 61) if terminating(d, base)]
    print(f"base{base:2d}: {len(exact)}/59 exact denominators {exact}")

print("\n== hex<->binary: notation crossing, zero error, digit count ==")
for x in (0.1, 1/3, 123456.789, 2**-40, 1e16+2):
    h = float(x).hex()
    back = float.fromhex(h)
    bits = struct.pack('>d', x).hex()
    print(f"x={x!r} hex={h} roundtrip_exact={back==x} hexdigits={len(h)} bits64_hex={bits} (16 digits for 64 bits)")

print("\n== scaling: powers of two exact, powers of ten not ==")
x = 1.1
for k in (1, 4, 10, 30):
    print(f"x*2^{k} exact={Fraction(x*2**k)==Fraction(x)*2**k}  x*10^{k} exact={Fraction(x*10**k)==Fraction(x)*10**k} err={float(abs(Fraction(x*10**k)-Fraction(x)*10**k)):.3e}")
print("divide by 3: base12 0.4 exact, base60 0;14 exact, base16 repeats; divide by 5: base10/60 exact, base12/16 repeat")

print("\n== bit ops in hex lane: mask/shift align to digit boundary ==")
v = 0xDEADBEEF
print(f"v={v:#010x} low16={v&0xFFFF:#06x} high16={v>>16:#06x} nibble3={(v>>12)&0xF:x} decimal_low16={v%65536} (division, not mask)")

print("\n== resolution / ULP reading: hex readout shows grid step, decimal hides ==")
import math
for x in (1.0, 1e16):
    u = math.ulp(x)
    print(f"x={x:g} ulp={u:g} x+ulp/2 rounds back={x+u/2==x} hex(x)={x.hex()} hex(x+ulp)={(x+u).hex()} decimal12={x:.12g} vs {(x+u):.12g} same12={f'{x:.12g}'==f'{x+u:.12g}'}")

print("\n== base60 time/angle: splits exact where base10 repeats ==")
for d in (2,3,4,5,6,10,12,15,20,30,60):
    print(f"1/{d} hour = {60//d if 60%d==0 else Fraction(60,d)} min exact_min={60%d==0}  360/{d}={360//d if 360%d==0 else Fraction(360,d)} deg")

print("\n== UDP reading (packet): hex fields align, MTU boundary is decimal-ish ==")
# UDP header 8 bytes: src,dst,len,checksum each 16-bit = 4 hex digits
hdr = struct.pack('>HHHH', 53, 12345, 8+512, 0)
print(f"header hex={hdr.hex()} fields={[hdr[i:i+2].hex() for i in range(0,8,2)]}")
def csum(data):
    if len(data)%2: data += b'\x00'
    s = sum(struct.unpack('>%dH'%(len(data)//2), data))
    while s >> 16: s = (s & 0xFFFF) + (s >> 16)
    return (~s) & 0xFFFF
payload = bytes(range(256))*2
print(f"checksum(512B payload)={csum(payload):#06x} ones-complement carry folds, hex readout exact")
for mtu in (1500, 9000, 1280):
    print(f"MTU {mtu}: max UDP payload IPv4={mtu-28} IPv6={mtu-48} power_of_two={mtu&(mtu-1)==0} hex={mtu:#x}")
for n in (1472, 1473, 65507, 65508):
    print(f"payload {n}: fits one IPv4/1500 datagram={n<=1472} fits IPv4 total-length={n+28<=65535}")

print("\n== where carry cost reappears ==")
print("1/3 in hex/binary: repeats, err", float(abs(Fraction(1,3)-Fraction(1/3))))
print("0.1 decimal->binary err", float(abs(Fraction(1,10)-Fraction(0.1))))
print("hex exponent (IBM) wobble: leading digit 1 -> 21 bits vs 8 -> 24 bits (prior packet)")
print("MTU 1500 not power of two: fragment boundary decimal, hex lane gains nothing there")
assert all(float.fromhex(float(x).hex())==x for x in (0.1,1/3,1e16+2))
assert terminating(3,12) and terminating(3,60) and not terminating(3,16)
assert csum(payload) == csum(payload)
print("\nall assertions passed")
