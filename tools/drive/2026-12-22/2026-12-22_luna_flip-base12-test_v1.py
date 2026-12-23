#!/usr/bin/env python3
"""Flip to base 12 after first pass: difficulty measured, op counts.
Stdlib. Uses base_shift_tool. No wall-clock, joules UNKNOWN."""
import sys, math
sys.path.insert(0, "workspace/proactivity")
from fractions import Fraction
from base_shift_tool import route, convert, represent, digits_str, exact_in_lane, Tagged

print("== flip once on exact hub vs per-element (N thirds) ==")
for N in (3, 12, 60, 360):
    terms=[Fraction(1,3)]*N
    once=route(sum(terms,Fraction(0)),"divide",Fraction(0))
    per=None
    for t in terms:
        r=route(t,"divide",Fraction(0)); per=r if per is None else per+r
    print(f"N={N} once conv={once.conversions} pred={once.ops['predicate']} digit={once.ops['digit']} bound={float(once.bound):.1e} exact={once.exact} | per-elem conv={per.conversions} pred={per.ops['predicate']} digit={per.ops['digit']} bound={float(per.bound):.1e}")

print("\n== digit counts ~53 bits by lane ==")
for lane in (2,10,12,16):
    d=math.ceil(53/math.log2(lane)); print(f"lane {lane}: digits={d} bits/digit={math.log2(lane):.3f}")
for v in (Fraction(1,3),Fraction(1,6),Fraction(1,12),Fraction(5,12),Fraction(1,10),Fraction(1,7)):
    print(f"{v} base12={digits_str(v,12)} exact12={exact_in_lane(v,12)} bound2={float(represent(v,2)[1]):.3e} bound12={float(represent(v,12)[1]):.3e}")

print("\n== thirds gain: stay binary vs flip 12 ==")
for tol in (Fraction(0),Fraction(1,10**12),Fraction(1,10**6)):
    t=route(Fraction(1,3),"divide",tol)
    print(f"tol={float(tol):.0e} lane={t.lane} conv={t.conversions} bound={float(t.bound):.3e}")

print("\n== image: first pass dyadic, flip for thirds/angle ==")
# 256px, thirds of width, 360/12 sectors, dyadic mip denominators
for name,v in [("width/3",Fraction(256,3)),("sector 360/12",Fraction(360,12)),("third turn",Fraction(1,3)),("mip /4",Fraction(1,4)),("mip /16",Fraction(1,16)),("resize /10",Fraction(1,10))]:
    t=route(v,"angle" if "sector" in name or "turn" in name else "divide",Fraction(0))
    print(f"{name}={v} lane={t.lane} conv={t.conversions} shown12={digits_str(v,12)} bound={float(t.bound):.1e} exact12={exact_in_lane(v,12)}")
# per-pixel flip cost illustration: 256x256 pixels thirds overlay
N=256*256
print(f"pixels={N} per-pixel conv={N} vs flip-once conv=1 ratio={N}:1")

print("\n== when flip does NOT pay ==")
for v,op,tol in [(Fraction(1,7),"divide",Fraction(1,10**6)),(Fraction(1,10),"divide",Fraction(0)),(Fraction(1,2),"divide",Fraction(0))]:
    t=route(v,op,tol); print(f"{v} op={op} tol={float(tol):.0e} lane={t.lane} conv={t.conversions} bound={float(t.bound):.3e}")
assert route(Fraction(1,3),"divide",Fraction(0)).lane==12
assert route(Fraction(1,7),"divide",Fraction(1,10**6)).conversions==0
print("\nall assertions passed; joules UNKNOWN")
