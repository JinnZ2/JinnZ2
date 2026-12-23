#!/usr/bin/env python3
"""Zero-carry image calculation prototype. Stdlib only.
Dyadic grid: coordinates i/2^k, integer pixels, mip/quadtree, hex readout.
Exact truth = Fraction. Op counts counted, not timed. Joules UNKNOWN."""
from fractions import Fraction
import math, struct, zlib, os

OUT = os.path.dirname(os.path.abspath(__file__))
ops = {"dyadic": 0, "decimal": 0}

print("== 1. coordinate scaling: exactness (256-grid positions) ==")
for name, s in [("x2", Fraction(2)), ("x1/2", Fraction(1,2)), ("x4", Fraction(4)),
                ("x1/4", Fraction(1,4)), ("x10", Fraction(10)), ("x1/10", Fraction(1,10)),
                ("x3", Fraction(3)), ("x1/3", Fraction(1,3))]:
    maxerr = 0.0
    for i in range(257):
        exact = Fraction(i, 256) * s
        got = Fraction(float(i/256) * float(s))  # binary64 route
        maxerr = max(maxerr, float(abs(got - exact)))
        ops["dyadic" if s.denominator & (s.denominator-1) == 0 and s.numerator & (s.numerator-1) == 0 else "decimal"] += 1
    print(f"scale {name:>5}: max binary64 err vs exact = {maxerr:.3e}  {'ZERO-CARRY' if maxerr==0 else 'carry paid'}")

print("\n== 2. resize mapping 256 -> N (pixel-center coords) ==")
for N in (128, 64, 512, 100, 1000, 1920):
    maxerr = 0.0; exact_hits = 0
    for j in range(N):
        exact = Fraction(2*j+1, 2*N) * 256 - Fraction(1,2)   # source coord
        got = (j + 0.5) / N * 256 - 0.5
        e = abs(got - float(exact)); maxerr = max(maxerr, e)
        if e == 0: exact_hits += 1
    print(f"256->{N:>4}: max coord err {maxerr:.3e} px, exact coords {exact_hits}/{N}")

print("\n== 3. image: 64x64 gradient + disc shape, integer pixels ==")
W = 64
img = []
for y in range(W):
    row = []
    for x in range(W):
        gx = x * 255 // (W-1)                      # horizontal gradient
        d2 = (x-32)**2 + (y-32)**2
        disc = 255 if d2 < 18**2 else 0            # shape interior
        edge = 128 if 18**2 <= d2 < 20**2 else 0   # boundary ring
        row.append((gx, disc, edge))
    img.append(row)
print(f"pixels {W*W}, coords integer, hex readout corner (0x3f,0x3f) center (0x20,0x20)")

print("\n== 4. mip downsample 2x: integer sums, exact mean ==")
def mip(im):
    n = len(im)//2; out = []
    for y in range(n):
        row = []
        for x in range(n):
            px = [im[2*y+dy][2*x+dx] for dy in (0,1) for dx in (0,1)]
            row.append(tuple(Fraction(sum(p[c] for p in px), 4) for c in range(3)))
        out.append(row)
    return out
lvl = [[tuple(Fraction(v) for v in p) for p in r] for r in img]
for k in range(1, 5):
    lvl = mip(lvl)
    tot = sum(p[0] for r in lvl for p in r)
    print(f"mip level {k}: {len(lvl)}x{len(lvl)} sum(R)={tot} exact-rational, "
          f"denominators divide {4**k} (power of two: binary-exact)")
# decimal resize comparison: mean over 10x10 block -> /100
blk = sum(img[y][x][0] for y in range(10) for x in range(10))
exact = Fraction(blk, 100); got = blk / 100
print(f"10x10 block mean: exact {exact} binary64 err {abs(Fraction(got)-exact):.3e} (denominator 100=2^2*5^2, 5s carry)")
blk4 = sum(img[y][x][0] for y in range(4) for x in range(4))
print(f" 4x4 block mean: exact {Fraction(blk4,16)} binary64 err {abs(Fraction(blk4/16)-Fraction(blk4,16)):.3e} (denominator 16=2^4)")

print("\n== 5. quadtree shape cells: split where range > tol (local gradient) ==")
def quad(x0, y0, n, tol, leaves):
    vals = [img[y][x][1] for y in range(y0, y0+n) for x in range(x0, x0+n)]
    if max(vals) - min(vals) <= tol or n == 1:
        leaves.append((x0, y0, n)); return
    h = n//2
    for dy in (0, h):
        for dx in (0, h):
            quad(x0+dx, y0+dy, h, tol, leaves)
for tol in (255, 64, 0):
    leaves = []; quad(0, 0, W, tol, leaves)
    print(f"tol {tol:>3}: {len(leaves)} leaf cells vs {W*W} pixels "
          f"(ratio {len(leaves)/(W*W):.3f}); cells split only at shape boundary")
leaves = []; quad(0, 0, W, 0, leaves)
sizes = {}
for _,_,n in leaves: sizes[n] = sizes.get(n,0)+1
print("leaf sizes (tol 0):", dict(sorted(sizes.items(), reverse=True)))

print("\n== 6. pixel boundary predicates ==")
print("P1 coord denominator power of two -> exact; else carry")
print("P2 cell range <= tol -> one shape cell, no per-pixel work")
print("P3 scale factor 2^k -> shift, exact; 10^k/3 -> resample predicate fires")
print("P4 coverage fraction denominator = samples n; n=4/16 dyadic exact, n=10 carry")
for n in (4, 16, 10, 100):
    errs = [abs(Fraction(k/n) - Fraction(k, n)) for k in range(n+1)]
    print(f"  coverage n={n:>3}: max binary64 err {float(max(errs)):.3e}")

print("\n== 7. render files ==")
ppm = os.path.join(OUT, "2026-12-22-zero-carry-image.ppm")
with open(ppm, "wb") as f:
    f.write(f"P6\n{W} {W}\n255\n".encode())
    for r in img:
        for p in r: f.write(bytes(p))
def chunk(t, d): return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t+d) & 0xffffffff)
raw = b"".join(b"\x00" + b"".join(bytes(p) for p in r) for r in img)
png = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", W, W, 8, 2, 0, 0, 0))
       + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))
pngp = os.path.join(OUT, "2026-12-22-zero-carry-image.png")
open(pngp, "wb").write(png)
print(f"{ppm} {os.path.getsize(ppm)} bytes; {pngp} {len(png)} bytes")
print(f"\nop counts (counted, not timed): {ops}; joules UNKNOWN")
