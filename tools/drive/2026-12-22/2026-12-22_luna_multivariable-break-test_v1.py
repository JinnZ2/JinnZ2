#!/usr/bin/env python3
"""Multivariable break test: linear systems, least squares, Newton.
Stdlib only. Exact ground truth via Fraction. float64 u=2^-53.
"""
import math
from fractions import Fraction as F

U = 2.0**-53

def solve_exact(A, b):
    n = len(b); M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c] / M[c][c]
                M[r] = [v - f * w for v, w in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]

def solve_float(A, b):
    n = len(b); M = [[float(v) for v in row] + [float(b[i])] for i, row in enumerate(A)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        M[c], M[p] = M[p], M[c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]
            for k in range(c, n + 1):
                M[r][k] -= f * M[c][k]
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        x[i] = (M[i][n] - sum(M[i][k] * x[k] for k in range(i + 1, n))) / M[i][i]
    return x

def kappa_inf_exact(A):
    n = len(A)
    normA = max(sum(abs(v) for v in row) for row in A)
    inv_cols = [solve_exact(A, [F(1) if i == j else F(0) for i in range(n)]) for j in range(n)]
    normInv = max(sum(abs(inv_cols[j][i]) for j in range(n)) for i in range(n))
    return float(normA * normInv)

def relerr(xf, xe):
    return max(abs(a - float(b)) for a, b in zip(xf, xe)) / max(abs(float(b)) for b in xe)

print(f"float64 u={U:.3e}, ~{ -math.log10(U):.1f} decimal digits in format")
print("\n1 HILBERT Hx=b, x_exact=ones. digits lost ~ log10(kappa_inf)")
print(" n   kappa_inf      log10(kappa)  kappa*u      float relerr   digits correct")
for n in range(2, 13):
    H = [[F(1, i + j + 1) for j in range(n)] for i in range(n)]
    b = [sum(row) for row in H]
    kap = kappa_inf_exact(H)
    xf = solve_float(H, b)
    err = relerr(xf, [F(1)] * n)
    print(f"{n:2d}  {kap:12.4e}   {math.log10(kap):8.2f}     {kap*U:10.3e}  {err:12.3e}   {-math.log10(err) if err>0 else 16:6.2f}")

print("\n2 LEAST SQUARES: fit Vandermonde deg d, x_exact=ones, m=20 points in [0,1]")
print("  normal equations square kappa: kappa(A^T A)=kappa(A)^2")
def qr_lstsq(A, b):
    m, n = len(A), len(A[0])
    R = [[float(v) for v in row] for row in A]; y = [float(v) for v in b]
    for c in range(n):
        norm = math.sqrt(sum(R[r][c]**2 for r in range(c, m)))
        if R[c][c] > 0: norm = -norm
        v = [0.0]*c + [R[c][c] - norm] + [R[r][c] for r in range(c+1, m)]
        vv = sum(t*t for t in v)
        if vv == 0: continue
        for k in range(c, n):
            f = 2*sum(v[r]*R[r][k] for r in range(c, m))/vv
            for r in range(c, m): R[r][k] -= f*v[r]
        f = 2*sum(v[r]*y[r] for r in range(c, m))/vv
        for r in range(c, m): y[r] -= f*v[r]
    x = [0.0]*n
    for i in range(n-1, -1, -1):
        x[i] = (y[i] - sum(R[i][k]*x[k] for k in range(i+1, n)))/R[i][i]
    return x

for d in (3, 6, 9, 12):
    m = 20; n = d + 1
    A = [[F(i, m-1)**j for j in range(n)] for i in range(m)]
    b = [sum(row) for row in A]
    AtA = [[sum(A[k][i]*A[k][j] for k in range(m)) for j in range(n)] for i in range(n)]
    Atb = [sum(A[k][i]*b[k] for k in range(m)) for i in range(n)]
    kapAtA = kappa_inf_exact(AtA)
    xn = solve_float(AtA, Atb); xq = qr_lstsq(A, b)
    print(f"deg {d:2d}: kappa(AtA)={kapAtA:.3e} log10={math.log10(kapAtA):5.2f} "
          f"normal relerr={relerr(xn,[F(1)]*n):.3e}  QR relerr={relerr(xq,[F(1)]*n):.3e}")

print("\n3 OVERFLOW by formulation: A entries ~1e200, least squares x_exact=[1]")
A = [[F(10)**200], [2*F(10)**200]]; b = [F(10)**200, 2*F(10)**200]
try:
    ata = float(A[0][0])**2 + float(A[1][0])**2
except OverflowError:
    ata = math.inf
print(f"  A^T A in float64 = {ata}  (exact 5e400, finite; formulation overflowed)")
print(f"  QR/scaled route: x = {qr_lstsq([[1.0],[2.0]],[1.0,2.0])[0]} after row scaling by 1e-200")

print("\n4 NEWTON: inside vs double-root / ill-conditioned Jacobian")
x = 1.5
for _ in range(6): x = x - (x*x - 2)/(2*x)
print(f"  sqrt2 Newton from 1.5: x={x:.17g} err={abs(x-math.sqrt(2)):.3e} (quadratic, kappa small)")
x = 1.1
for i in range(8): x = x - (x-1)**2/(2*(x-1))
print(f"  double root (x-1)^2 Newton 8 steps from 1.1: x={x:.17g} err={abs(x-1):.3e} (linear halving, Jacobian->0)")
# multivariable Newton step = linear solve with Jacobian; near-parallel rows
for eps in (1e-4, 1e-8, 1e-12, 1e-15):
    J = [[F(1), F(1)], [F(1), F(1) + F(eps).limit_denominator(10**18)]]
    rhs = [F(2), F(2) + F(eps).limit_denominator(10**18)]  # exact step [1,1]
    kap = kappa_inf_exact(J); xf = solve_float(J, rhs)
    print(f"  Jacobian rows differ eps={eps:.0e}: kappa={kap:.3e} kappa*u={kap*U:.3e} step relerr={relerr(xf,[F(1)]*2):.3e}")

print("\n5 NEWTON DEEP: h knob, cycling, overshoot, basin boundary")
print("5a finite-difference derivative f=exp at x=1, exact e. trunc ~h/2, roundoff ~u/h")
for h in (1e-2, 1e-4, 1e-6, 1e-8, 1e-10, 1e-12, 1e-14):
    fd = (math.exp(1+h) - math.exp(1)) / h
    print(f"  h={h:.0e}: fd={fd:.15f} relerr={abs(fd-math.e)/math.e:.3e}")
print(f"  optimal h ~ sqrt(u) = {math.sqrt(U):.3e}; smaller h = cancellation eats derivative")
# exact check: f=x^2 at x=1, FD exact rational vs float
hF = F(1, 10**12); exact_fd = ((1+hF)**2 - 1) / hF
fd = ((1+1e-12)**2 - 1) / 1e-12
print(f"  exact FD x^2 h=1e-12: {float(exact_fd):.15f}; float FD: {fd:.15f}; float relerr vs exact FD {abs(fd-float(exact_fd))/float(exact_fd):.3e}")

print("5b cycling: f=x^3-2x+2, Newton from 0")
x = 0.0; seq = []
for _ in range(6):
    seq.append(x); x = x - (x**3 - 2*x + 2) / (3*x*x - 2)
print(f"  iterates {seq} -> cycle 0<->1, never converges (root exists ~-1.769)")
print("5c overshoot: f=arctan(x), Newton from 2")
x = 2.0
for i in range(5):
    x = x - math.atan(x) * (1 + x*x)
    print(f"  step {i+1}: x={x:.6g}")
print("  |x| grows: step overshoots basin, diverges though root 0, f smooth")
print("5d fractal basin: complex Newton z^3-1, two starts 1e-9 apart near boundary")
def cnewton(z):
    for _ in range(60):
        z = z - (z**3 - 1) / (3*z*z)
    return z
for dz in (0.0, 1e-9):
    z = cnewton(complex(0.2356650165589258 + dz, -0.1195343115418499))
    print(f"  start 0.2356650165589258{dz:+.0e}-0.1195343115418499i -> root {z.real:+.4f}{z.imag:+.4f}i")
print("  near basin boundary, ULP-scale start change can flip which root: kappa -> inf")

print("\nTripwire: kappa*u >= tolerance = digits gone before algorithm choice.")
print("Normal equations pay kappa^2; QR pays kappa. Same problem, formulation knob.")
