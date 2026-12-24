# MOSFET condition → binary readout (exploratory bridge)

Date: 2026-12-16 CST. CC0; co-creative exploration, GPT writing.
Agent: GPT
Operator: ChatGPT app
Model: GPT-6.2 (self-report; deployment variant UNKNOWN)
Session: current ChatGPT conversation; URL UNKNOWN
Based-on: JinnZ2/JinnZ2 main 036c85cbb2eaff30afee223e03c3cb846baf982c; previous Mandala exploration commit 6cee50e4552cc8bed3512c3b070877e9fdacd776.
Scope: isolated idealized mathematical model only. No electrical build, control deployment or physical measurement.
Not-checked: hardware, actual threshold/current calibration, short-channel and subthreshold physics, temperature/body-effect model, independent review, full repository preflight or applicability to other geometries.

Kavik's shape pointer, chat (raw as received): "Think of a mofset…" GPT read this as MOSFET; Kavik then replied "Yes let’s do" to the proposed exploration of conditions producing a binary coordinate. This is not a claim that the original Mandala binary coordinate is physically a MOSFET.

## Source / model

MIT OCW 6.012 Fall 2009, lecture 11, [gradual channel approximation](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/eeb94eab00ebb62a3fde0eec1484bc08_MIT6_012F09_lec11_gradual.pdf), especially pp. 1 and 5, read through web retrieval: a long-channel nMOS has terminal-relative biases, with current depending on gate overdrive, drain potential and threshold affected by bulk bias. The simplified textbook form here sets the body correction coefficient to 1 and normalizes the positive device gain; body tied to source, fixed threshold and temperature, nonnegative drain potential. Subthreshold conduction, leakage, channel-length modulation, finite detector precision and actual apparatus loading are omitted. No extrapolation to a real device.

Let u=V_G−V_S−V_T, d=V_D−V_S>=0. Use normalized units and define m=min(max(u,0),d), and normalized current i=max(u,0)*m−m²/2.
For u>0, this gives i=u*d−d²/2 for d<u and i=u²/2 for d>=u. It gives zero below threshold in this *ideal model*, not a literal zero-current assertion about real MOSFETs.

Two observation operators on the same underlying state:
- A(u,d)=1 if u>0, otherwise 0 — modeled gate inversion criterion at source.
- B(u,d)=1 if i>=1/4, otherwise 0 — ideal current detector at an illustrative normalized threshold, selected by GPT, not a physical specification.
Observer relation and threshold travel with binary result. A is a gate-condition read, not a direct observation of physical channel charge. The gate itself is a physical intervention; in this static synthetic probe the observation maps do not change state.

## DERIVED

B=1 implies A=1 in this model, but A=1 does not imply B=1. At d=0, i=0 for every u, including above-threshold u: no drain-potential excitation, no drain-current information about overdrive. For the positive-current region, varying the detector threshold moves the boundary in the u,d plane; it is not an intrinsic distinction in the continuous state.

At known d>0 and exact i>0 one can reconstruct u uniquely within this model:
- if i<=d²/2: u=sqrt(2i) (saturated branch including boundary);
- if i>d²/2: u=i/d+d/2 (linear branch).
Without d, the same current can represent distinct configurations and operating regions (u=1/2,d=1 versus u=5/8,d=1/4, both i=1/8). With i=0 and d=0 overdrive is unidentifiable; at i=0,d>0 only u<=0 is determined. An exact current read is different from a thresholded one-bit read.

A common shift of all terminal voltages (including body) leaves differential biases unchanged in the stated model. Changing the source while holding the other terminals fixed is a change of conditions, not merely a reference substitution. To reconstruct absolute gate voltage from u also retain V_S and the applicable V_T. Gate overdrive reference, physical operating point, read instrument and detector threshold are distinct slots.

## OBSERVED (exact independent Python enumeration, not production code)

u=-1..2 in steps 1/4 (13); d=0..2 in steps 1/4 (9), 117 states. Detector threshold 1/4. Counts:
- A=0,B=0: 45.
- A=1,B=0: 26 (8 at zero drain potential, 18 at positive current below detector threshold).
- A=1,B=1: 46.
- A=0,B=1: 0.
Zero-current fiber consists of 53 grid states, including 8 above threshold. Positive current with known drain: 64 states, zero reconstruction failures. Common terminal shift comparisons: 1053, zero failures.

The following 13×9 map is raw from the run, descending u with columns d=0,1/4,...,2. "." neither; "x" gate above threshold, current detector below threshold; "+" both.

```text
   2 x++++++++
 7/4 x++++++++
 3/2 x++++++++
 5/4 x++++++++
   1 xx+++++++
 3/4 xx+++++++
 1/2 xxxxxxxxx
 1/4 xxxxxxxxx
   0 .........
-1/4 .........
-1/2 .........
-3/4 .........
  -1 .........
```

Exact reproduction (Python stdlib, no runtime network):
```python
from fractions import Fraction as F
from collections import Counter, defaultdict
us=[F(n,4) for n in range(-4,9)]
ds=[F(n,4) for n in range(9)]
tau=F(1,4)
def I(u,d):
    m=min(max(u,0),d)
    return max(u,0)*m-m*m/2
counts=Counter(); rows=[]; fibers=defaultdict(list)
for u in us:
    row=[]
    for d in ds:
        i=I(u,d); a=int(u>0); b=int(i>=tau)
        counts[a,b]+=1; fibers[i].append((u,d))
        row.append('.' if not a else 'x' if not b else '+')
    rows.append((u,''.join(row)))
print('counts:',sorted(counts.items()))
for u,row in reversed(rows):
    print(f'{str(u):>4} {row}')
print('zero fiber:',len(fibers[0]),'above threshold:',sum(u>0 for u,d in fibers[0]))
assert I(F(1,2),F(1))==I(F(5,8),F(1,4))==F(1,8)
bad=0; tested=0
for u in us:
    for d in ds:
        i=I(u,d)
        if i>0 and d>0:
            tested+=1
            if i<=d*d/2: bad+=u*u!=2*i or u>d
            else: bad+=u!=i/d+d/2 or u<=d
print('positive current + known drain:',tested,'failures:',bad)
shifts=0; mismatch=0
for vs in (-2,0,2):
    for u in us:
        for d in ds:
            vg=vs+1+u;vd=vs+d
            for k in (-5,3,7):
                shifts+=1
                # Body follows source in this model; normalized threshold fixed at 1.
                mismatch+=I(vg+k-(vs+k)-1,vd+k-(vs+k))!=I(u,d)
print('common-reference shifts:',shifts,'failures:',mismatch)
```

## NEXT (proposed, not checked)

Transfer the same continuous state as several instruments' binary observations, then as exact observations with reference, conditions and uncertainty. Compare how many state candidates remain, and whether independently situated readers correctly join the observations. Test detector thresholds, threshold uncertainty or body-bias-dependent calibrated threshold. Compare against the Mandala phase/bit projection without asserting identical physical mechanisms. Keep sample bounds, apparatus/model conditions, and unresolved fields distinct.

Falsifier: a state inside the defined ideal model with B=1 but A=0, erroneous inverse at i>0 and known d, non-invariance under a common terminal shift within fixed threshold assumptions, or discrepancies in finite enumeration. Out-of-model physics is a reason to scope or revise, not silently transport the ideal result. No proof of real switching performance.
