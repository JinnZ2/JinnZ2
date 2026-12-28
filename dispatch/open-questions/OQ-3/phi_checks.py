"""OQ-3 stdlib checks of four phi properties and the base-12 split. CC0.
Exact integer arithmetic where possible; floats only for the golden-angle gap check.
Run: python3 phi_checks.py   (no arguments, no network)"""
from fractions import Fraction
from math import gcd, isqrt

def fib(n):
    a, b = 0, 1
    out = []
    for _ in range(n):
        out.append(a)
        a, b = b, a + b
    return out

F = fib(92)  # F[0]=0, F[1]=1, ... F[91] < 2**63

print("P1 ratio F(n+1)/F(n) -> phi; error |r^2 - r - 1| (exact Fraction)")
for n in (5, 10, 20, 40):
    r = Fraction(F[n + 1], F[n])
    print(f"   n={n:2d}  |r^2-r-1| = {abs(r*r - r - 1)}  (= 1/F(n)^2: {abs(r*r - r - 1) == Fraction(1, F[n]**2)})")

print("P2 golden-angle points k*phi mod 1: distinct gap lengths and max/min gap ratio")
phi = (1 + 5 ** 0.5) / 2
worst = 0.0
maxgaps = 0
for n in range(2, 2001):
    pts = sorted((k * phi) % 1.0 for k in range(n))
    gaps = [b - a for a, b in zip(pts, pts[1:])] + [1.0 - pts[-1] + pts[0]]
    distinct = len({round(g, 9) for g in gaps})
    maxgaps = max(maxgaps, distinct)
    worst = max(worst, max(gaps) / min(gaps))
print(f"   n=2..2000: most distinct gap lengths = {maxgaps} (three-gap theorem says <=3); worst max/min ratio = {worst:.6f}")
print(f"   phi^2 = {phi*phi:.6f}")

print("P3 consecutive Fibonacci numbers are coprime; CRT pair (t mod F(n), t mod F(n+1)) fixes t mod F(n)F(n+1)")
bad = [n for n in range(1, 91) if gcd(F[n], F[n + 1]) != 1]
print(f"   gcd(F(n),F(n+1)) != 1 for n=1..90: {bad if bad else 'none'}")
for n in (4, 5, 6, 7):
    a, b = F[n], F[n + 1]
    pairs = {(t % a, t % b) for t in range(a * b)}
    print(f"   F({n})={a}, F({n+1})={b}: {len(pairs)} distinct pairs over {a*b} positions")

print("P4 Zeckendorf: every whole number 1..N has exactly one sum of non-adjacent Fibonacci numbers")
N = 20000
Z = [f for f in F[2:] if f <= N]  # 1, 2, 3, 5, 8, ...
count = [0] * (N + 1)
def walk(i, total, last_used):
    if total > N:
        return
    if i == len(Z):
        if total:
            count[total] += 1
        return
    walk(i + 1, total, False)
    if not last_used:
        walk(i + 1, total + Z[i], True)
walk(0, 0, False)
print(f"   N={N}: numbers with 0 reps = {sum(1 for v in count[1:] if v == 0)}, with >1 reps = {sum(1 for v in count[1:] if v > 1)}")
def greedy(n):
    parts = []
    for f in reversed(Z):
        if f <= n:
            parts.append(f); n -= f
    return parts
print(f"   walk-back of 2026 by largest-Fibonacci-first: {greedy(2026)}")

print("B12 base twelve: Z/12 = Z/3 x Z/4 (coprime pair)")
print(f"   gcd(3,4) = {gcd(3,4)}; distinct (t mod 3, t mod 4) over 12 positions = {len({(t%3, t%4) for t in range(12)})}")
