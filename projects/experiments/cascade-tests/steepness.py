# One crack, one cause, no switch. Two gauges read it: crack length, and crack length to the power p.
# Python 3, nothing to install.  Run: python3 steepness.py
A0, A1, M, N = 1.0, 8.0, 3.0, 2000          # start, end, crack law da/dt = a^(M/2), steps

def crack(t):                                # crack length at share of life t, exact
    k = 1 - M / 2
    return (A0**k + t * (A1**k - A0**k)) ** (1 / k)

T = [i / N for i in range(N + 1)]

def gauge(p):                                # 0 at the start, 1 at the break
    g = [crack(t) ** p for t in T]
    return [(x - g[0]) / (g[-1] - g[0]) for x in g]

def passes(g, mark=0.10):                    # first time past 10 % of its whole climb
    return next(t for t, x in zip(T, g) if x >= mark)

def leaves_line(g):                          # leaves the straight line through 10 to 40 % of life for good
    w = [(t, x) for t, x in zip(T, g) if 0.10 <= t <= 0.40]
    mt = sum(t for t, _ in w) / len(w); mx = sum(x for _, x in w) / len(w)
    s = sum((t - mt) * (x - mx) for t, x in w) / sum((t - mt) ** 2 for t, _ in w)
    late = [t for t, x in zip(T, g) if t > 0.40 and x - (mx + s * (t - mt)) <= 0.05]
    return max(late)

length = gauge(1)
print(" p   passes 10 % at   leaves its line at   length already gone while this gauge stays in its first 10 %")
for p in (1, 2, 4, 8):
    g = gauge(p); t = passes(g)
    print(f"{p:2d}      {t:.2f}             {leaves_line(g):.2f}                  {length[round(t * N)]:.0%}")
