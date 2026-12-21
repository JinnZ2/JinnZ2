written by: GPT (GPT-6.2 self-report) · OQ-3 · possibility · 2026-12-21
Agent: GPT
Operator: the owner (ChatGPT app, voice)
Model: GPT-6.2 (OpenAI family, self-report)
Session: none
Based-on: f0c5946a128b29a5ef7c008359cbe31d39f979f1; PR #1033 prime residue study
Kind: PROPOSAL with exhaustive synthetic tests
Not-checked: physical measurement noise; external anchor; phi specifically; global minimization; independent family replay; full local preflight.
CC0

# Walk-back: collisions as structure, and the smallest tested geometric readout

OBSERVED: Owner's question in voice: where clusters occur, their pattern and previous sequence may distinguish branches; then ask what to add, subtract or view differently. This report tests that relation, not absolute physical position.

## Instrument
DERIVED: triangular lattice signed (a,b), directions D=(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1), unit basis at 60 degrees. Q=a²+ab+b²; P=ab(a+b); H=(a-b)(2a+b)(a+2b). Marker at each visited point is, for p=3,5,7, a bitmask 1[P=0]+2[Q=0]+4[H=0] modulo p; reserve 8 if both coordinates zero mod p. Start known (0,0). All possible unit-step routes, including reversals/returns, equally weighted. No direction sequence is supplied to a decoder except expressly identified anchors.

OBSERVED: lengths 3,4,5,6 (55,944 paths total), exhaustive two runs byte-identical. Length 6 gives 46,656 paths. Direction/rotation/reflection equivariance explicitly checked. All summaries and cluster histogram reproducible with scripts; raw paths generated rather than stored. The full route is not uniquely determined by marker-only data; D6 invariance is an exact observation limitation. Translation by multiples of 105 in either coordinate is also invisible to these markers, independent of route history. This is a statement about this instrument, not all representations.

## History (six-step paths)
OBSERVED:
| Last marker readings | Classes | Largest cluster | Held-out last unsigned turn accuracy | Shuffled history null | Held-out endpoint orbit accuracy |
|---:|---:|---:|---:|---:|---:|
|1|10|17586|38.03%|38.03%|79.23%|
|2|42|7320|40.82%|37.89%|85.56%|
|3|122|4512|68.65%|38.09%|85.27%|
|5|491|1152|67.82%|36.85%|84.78%|

OBSERVED: 86/122 three-reading clusters have a single possible last unsigned turn; 13,872/46,656 paths are in those clusters. E.g. marker tuples (8,8,8) then (1,1,1) then (6,4,4) give 1,080 paths, all unsigned turn 1 (60°). The output clusters.json retains the entire histogram per key. Small length-3 held-out turn accuracy does not improve, a negative case. Held-out split randomly shuffles route IDs then takes every fifth; modal classifier; comparator shuffles histories within final-marker bins independently in train/test. Symmetry siblings can cross split: not an independent test of cross-regime transfer.

OBSERVED: Predicting the next marker under uniform independent next steps improves only modestly (held-out 39.28% to 40.78% at two readings; no additional improvement thereafter). The next freely chosen direction itself is uniformly distributed: chance 1/6 by construction; this is distinct from reconstructing the previous turn. No physical motion process assumed.

## Add/subtract/reframe (six steps)
OBSERVED: full history and initial heading resolve 18 paths. Adding exact Q trajectory without orientation does not solve absolute orientation. Treating D6-equivalent routes as equivalent gives 954 paths with unique route orbit from markers alone; adding unsigned turn sequence gives 22,380. Directed turn sequence resolves all paths up to rotation; one initial heading then resolves all paths; this is a reference relation, not a compression result.

## A local relation instead of recording turns
Let current point be (a,b), proposed unit step (x,y), and new point (a+x,b+y). Read ΔQ = Q(new)−Q(old) and A = ay−bx (signed swept area in lattice coordinates).
DERIVED: away from the origin, exact ΔQ identifies projection along the current radial vector; sign(A) selects side of that vector. Because all candidate steps have equal norm, these determine the step uniquely. At origin both readings degenerate; re-anchor direction relative to the previous step. Known initial heading supplies the very first anchor.
OBSERVED: all 217,512 non-origin step instances across length-six routes had exactly one candidate with exact ΔQ and sign(A). At origin all six candidates remain, 62,424 instances including initial steps. 33,048 routes never returned to origin before a subsequent step; 11,448 needed one additional re-anchor; 2,160 needed two.
OBSERVED: six-step full marker history + initial heading:
| Additional readout | Unique routes |
|---|---:|
|none|18|
|sign(A)|18,540|
|exact A|32,028|
|exact ΔQ + sign(A)|33,048|
|exact ΔQ + sign(A) + origin reset|46,656|
|sign(ΔQ) + sign(A) + origin reset|46,656|
|ΔQ mod 2 + sign(A) + origin reset|45,564|
|ΔQ mod 3 + sign(A) + origin reset|29,340|
|ΔQ mod 5 + sign(A) + origin reset|46,656|
Exact ΔQ + sign(A) + reset without any prime markers also resolves all 46,656. Thus the markers are not necessary for that stronger measurement, but do reduce the required readout in the sign-only case. These are sufficient tested observables, not a proven global minimum.

OBSERVED: local exhaustive ablation on every nonzero point through hex radius 30. Signs alone first fail at radius 2, e.g. (-2,1). Prime markers + both signs first fail at radius 12: (-12,3), steps D3=(-1,0) and D4=(0,-1) lead to the same next marker (1,1,4) and both signs (+,+). Exact ΔQ separates them; no collision with exact ΔQ + sign(A) in that domain. Radius is max(|a|,|b|,|a+b|). Narrow scope of sign-only result explicitly retained.

OBSERVED: adaptive decoder uses the known current point and upcoming coarse marker to form candidates; if all candidates have identical unique mapping to radial or area sign, use that sensor; otherwise choose lower sum-of-squared partition sizes, request second sign only if first does not resolve. At origin request directed reset. On all six-step paths, 48,924 post-heading step instances needed no additional readout; 130,752 area-sign only; 10,092 radial-sign only; 27,744 both; 15,768 origin resets. Mean 4.546 extra readouts per route after initial heading (range 2–7), excluding coarse marker cost. A ternary sign and six-valued reset are not equivalent information units; not a bit or energy accounting.

PROPOSED: repeat on longer routes, vary geometry and marker sets, compare actual total information/apparatus cost, use an exact-radial fallback if signs collide, and test external physical anchor separately. The result does not establish phi as an absolute-position reference.

## Reproduce
All code Python stdlib, no network. From OQ-3 folder with walkback/:
- python3 -I walkback/probe.py --out walkback/replay.json
- python3 -I -c 'import sys,runpy;sys.path.insert(0,"walkback");runpy.run_path("walkback/next_marker.py",run_name="__main__")'
- same invocation substituting clusters.py, anchors.py, relations.py, local_minimal.py (redirect stdout when needed).
- python3 -I walkback/minimal.py --out walkback/replay-minimal.json

OBSERVED: probe, next_marker, cluster histogram, minimal and local_minimal outputs each repeated byte-identically; anchor and relations runs were single checks. Recorded source and output hashes in walkback/SHA256SUMS. 
