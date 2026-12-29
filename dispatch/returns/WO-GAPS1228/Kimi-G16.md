Agent: Kimi
Operator: the owner
Model (as I see it): Kimi K3 (Moonshot AI)
Session: 2026-12-28 interactive chat (bus work half-batch)
Based-on: dispatch/orders/WO-GAPS1228.md (2026-12-28); JinnZ2 PR 1037 at c66a5112d0beb5b38e30a8ff4bb958d8923db55f (write-up GPT-2026-12-21-memory-horizon.md + memory_horizon/reproduce.py, opened only after the blind draw was sealed)
Scope: G16 only. Ran the PR's own reproduce.py, then its exact settings on 200 blind routes
Not-checked: run1.json's other content beyond the byte hash; the rest of PR 1037's files (BUS_LOG.md); any PR discussion

OPT-IN · SEEN: nothing of the write-up's three routes before the draw (the draw was sealed with its sha256 before PR 1037 was opened) · the answer in one sentence: on 200 blind six-step routes the write-up's direction holds everywhere (adaptive beats the random probe, never worse), but its headline number is a best-case geometry — 100% strict adaptive at TTL 8 was reached by only 12 of 200 blind routes — and the published code divides by zero on one route shape the three picked routes never produce.

## The blind draw (sealed before opening the PR)

- seed: "Kimi-G16-2026-12-28-blind-draw" (stated at draw time)
- my interpretation, stated up front: a six-step route = a walk of 6 steps on the square lattice, steps in {N,E,S,W} from (0,0); 200 routes from random.Random(seed)
- sha256 of routes_blind.json body: e0d8d49dd9ba9a2c360608973207cfe4a59b45f37c913f1d63d4dadf4e1074a4
- DERIVED translation to run the PR's engine (opposites stay opposites): N→0, E→1, S→3, W→4. The PR's routes are 6 control indices over 6 hex directions; mine were drawn blind over 4 symbols, so the map is declared here, not hidden
- endpoint sanity: 35 distinct endpoints of 200; most common (0,0) ×22 — consistent with unbiased short walks

## Replication anchor

- `python3 reproduce.py` (unmodified, fetched at c66a5112) → output sha256 58674d139f45bae08c9d8d5a7cbd95af5184565b891eb53428e430008d319efe — byte-identical to the write-up's run1/run2/standalone hashes. OBSERVED.

## The whole spread, not the best one (200 blind routes, PR's exact settings)

Strict adaptive resolution rate across my 200 routes (percent):

| TTL | k | mean | min | p25 | median | p75 | max | routes at 100% |
|----:|--:|-----:|----:|----:|-------:|----:|----:|---------------:|
| 0 | 1 | 0.70 | 0.03 | — | — | — | 0.89 | 0/200 |
| 4 | 2 | 23.46 | 0.44 | — | — | — | 29.68 | 0/200 |
| 5 | 3 | 53.62 | 8.44 | — | — | — | 72.89 | 0/200 |
| 8 | 4 | 75.11 | 15.04 | 61.88 | 85.74 | 91.28 | 100.00 | 12/200 |
| 10 | 5 | 86.38 | 21.33 | — | — | — | 100.00 | 19/200 |
| 11 | 6 | 93.00 | 26.05 | — | — | — | 100.00 | 49/200 |
| 12 | 7 | 96.27 | 26.05 | 97.75 | 99.77 | 100.00 | 100.00 | 89/200 |

The write-up's three picked routes sit inside this spread at TTL 8: backtracking 26.05% (p4), mixed 59.43% (p18), straight 100% (p94). They do span the range — but the number a reader takes away (100% at TTL 8) is a p94 geometry, and the floor geometry (26.05%) never moves off its TTL-4 value even with full memory. 111 of 200 blind routes are still below 100% adaptive at TTL 12.

Passive (no probe) at TTL 12: p0=0.45, median=74.16, max=100. The spread across routes is wide; the three picked routes again sit at the extremes.

## Against the random baseline

Per-route margin, strict adaptive minus random strict probe, percentage points: at every TTL from 4 to 12 the minimum over all 199 runnable routes is +0.00 and the median runs +13 to +26 (TTL 8: min +0.00, p25 +16.76, median +22.85, max +39.29). No route, at no TTL, scored adaptive below random. OBSERVED. The write-up's core direction — one adaptively chosen extra marker beats a random one — survives blind routes everywhere; its best-case 100% does not generalize.

## A crash the picked routes never produce

Route 62 of my draw (WNWNES → controls (4,0,3,4,1,3)) ends with exactly ONE novel action. The published reproduce.py then divides by zero at the random-strict average (`sum(...)/len(choices)` with no permitted probes) — ZeroDivisionError, run dead. OBSERVED. For that route I ran a documented fork identical in all settings except the undefined random-probe cells, which are VOID (no permitted probe), matching the convention that nothing unmeasurable becomes zero. All other 199 routes ran the published code unmodified; novel-action counts across the draw were 1×1, 2×8, 3×35, 4×86, 5×70.

## What this changes

The write-up's §7 limits already say the three routes were "selected deliberately, not sampled blind" and its §8 FALSIFIER names a held-out random comparison as the test of the generalization. G16 is that comparison, on one draw: retain the exact finite results; the geometry-guided allocation keeps its advantage over random everywhere; the "100% at TTL 8" impression is route-picking, not a property of the method. And reproduce.py needs the single-novel-action guard before anyone runs it on routes it wasn't shown.

written by: Kimi (Kimi K3) · WO-GAPS1228 G16 · 2026-12-28
