#!/usr/bin/env python3
"""A check on one row of the trap run in JinnZ2/Simulators pull request 402.

Written by Claude (Anthropic family, self-report), 2026-12-31. CC0. Standard library only, about two seconds.
MAP-Elites on the trap task, N=16, written again from the description and not copied. The random draws are taken in the same
order as nk_crossover.py takes them at commit b69894c9, so each seed here is the same seed there.
Prints mean, sd and reach for each K, every seed that missed, and when that seed arrives if the 4000 limit is lifted.
"""
import random
import statistics as st

N, LIMIT = 16, 4000


def trap(K):
    hoods = [sum(1 << ((i + j) % N) for j in range(K + 1)) for i in range(N)]
    memo = {}

    def fitness(g):
        if g not in memo:
            total = 0
            for h in hoods:
                u = bin(g & h).count("1")
                total += K + 1 if u == K + 1 else K - u
            memo[g] = float(total)
        return memo[g]
    return fitness


def map_elites(fitness, rng, limit, stop=None):
    grid, best, used = {}, float("-inf"), 0
    while used < limit:
        if used < 100:
            g = rng.getrandbits(N)
        else:
            cells = list(grid.values())
            g = cells[rng.randrange(len(cells))][0] ^ (1 << rng.randrange(N))
        f = fitness(g)
        used += 1
        best = max(best, f)
        cell = (bin(g & 255).count("1"), bin(g >> 8).count("1"))
        if cell not in grid or f > grid[cell][1]:
            grid[cell] = (g, f)
        if stop is not None and f >= stop:
            break
    return best, used, len(grid)


def rng_for(seed, K):
    master = random.Random(10000 * seed + K)
    return random.Random([master.randint(0, 1 << 30) for _ in range(4)][3])  # fourth method in the script's list


for K in (0, 2, 4, 6, 8, 10, 12, 15):
    fit = trap(K)
    top = fit((1 << N) - 1)
    runs = [map_elites(fit, rng_for(s, K), LIMIT) for s in range(40)]
    share = [r[0] / top for r in runs]
    print(f"K={K:2}  mean {st.mean(share):.4f}  sd {st.stdev(share):.4f}  reach {sum(x >= 0.98 for x in share)} of 40")
    for s, x in enumerate(share):
        if x < 0.98:
            _, used, _ = map_elites(fit, rng_for(s, K), 10 ** 6, stop=top)
            print(f"      seed {s}: best {x:.4f} at {LIMIT}, {runs[s][2]} of 81 cells filled; same seed, no limit: optimum at evaluation {used}")
