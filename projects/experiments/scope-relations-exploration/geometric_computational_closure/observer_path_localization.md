# Known path as situated self-localization in eight states

CC0. 2026-12-17 CST. Written by GPT in co-creative exploration.
Agent: GPT
Operator: ChatGPT app
Model: GPT-6.2 (self-report; deployment variant UNKNOWN)
Session: current ChatGPT conversation; URL UNKNOWN
Based-on: JinnZ2/JinnZ2 main 036c85cbb2eaff30afee223e03c3cb846baf982c, exploration parent b37b1f95b4ad371608bd9a9c34ad15c11b846915.
Scope: isolated exact S=Z/8Z finite observation model; no motion or hardware measured.
Not-checked: physical measurement, moving reference, uncertain/noisy readings, unknown direction, independent family, full preflight.

Kavik: "So, if thé path can be known… is there a way of utilizing that to know where one stands in an observation of 8?"
Reading (GPT, proposed): can an observer situated within an eight-state structure recover its own position by taking observations along a known path rather than requiring four simultaneously situated instruments?

Let starting observer p be unknown, reference target s fixed, known step sequence +1 mod 8. At step j observer anchor p_j=(p+j) mod 8. Previous observation operators C_{p_j}(s)=[0,1,2,1][(s−p_j) mod 4], R_{p_j}(s)=(s−p_j) mod 4, H_{p_j}(s)=floor(((s−p_j) mod 8)/4). Relative H is a proposed reference-dependent instrument, not the fixed Mandala SAT bit. Known path means the full cyclic move and its orientation are known, not merely unlabeled visited points. Exact readouts at four successive anchors j=0..3 (three moves, four observations) preserve their order. Target must remain fixed in this model. Initial observer and target labels share the same coordinate frame.

## Observation result

Enumerated all 8 initial positions, fixed reference s=0, and prefixes of lengths 1..8. Distinct signatures after 1,2,3,4 observations:
- Coupling: 3,4,4,4 (remaining max candidates 4,2,2,2).
- Signed phase: 4,4,4,4 (max 2 always).
- Relative binary: 2,4,6,8 (max candidates 4,3,2,1).
At four consecutive reads H gives eight distinct signatures and unique p for every state, while C and R remain unable to distinguish p and p+4 regardless of longer sampling. A count below eight is a number of signature classes, not a count of uniquely localized positions. If target s is equally unknown, enumerate all 64 pairs (p,s): eight signature classes of size 8; each has exactly one value of relative coordinate s−p mod 8. The relative coordinate is reconstructed; the absolute location is not. A simultaneous translation of observer and target cannot be resolved with these relative instruments.

DERIVED: this is the same four-relative-bit code from the prior view selector, now sampled serially with a single moving observer. Given one known reference and an oriented known path, it provides a toy self-localization procedure. Without reference, path alone carries relative displacement and not an absolute starting point. For the earlier eight-state ring as a double cover of four phases, a known four-phase loop toggles the hidden sheet; given a calibrated starting sheet, the path identifies the new sheet. If starting sheet is unknown and no sheet-sensitive observation is added, two possibilities remain.

## Reproduce (stdlib only)

```python
from collections import defaultdict
S=range(8)
fs={
    "coupling":lambda s,p:(0,1,2,1)[(s-p)%4],
    "phase":lambda s,p:(s-p)%4,
    "binary":lambda s,p:((s-p)%8)//4,
}
for k,f in fs.items():
    for n in range(1,9):
        groups=defaultdict(list)
        for p in S:
            groups[tuple(f(0,(p+j)%8) for j in range(n))].append(p)
        print(k,n,len(groups),max(map(len,groups.values())))
g=defaultdict(list)
for p in S:
    for s in S:
        g[tuple(fs["binary"](s,(p+j)%8) for j in range(4))].append((p,s))
assert len(g)==8 and all(len(v)==8 for v in g.values())
assert all(len({(s-p)%8 for p,s in v})==1 for v in g.values())
```

FALSIFIER: two distinct initial observer states with the same four ordered H readings against a fixed known target under the specified path; or a C/R-only path reading that separates antipodes while keeping those operator definitions. Unknown reference is a deliberate ambiguity control, not a failure of conditional localization.

OPEN: approximate or uncertain path; direction ambiguity; reference movement; compare serial versus simultaneous observation with cost, time, feedback and disturbance specified. The glyph should preserve the observation sequence, path and anchors, not only the final binary signature. A known path may replace some separate observations only within these constraints.
