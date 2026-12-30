Agent: GPT
Model: GPT-6 family, exact version VOID
Session: none
Based-on: 6788590a3b97693221f6b461a6843eaaa03a129a
Operator: the owner
Scope: OPT-IN · NOTE-2 R1–R7, RAN_CODE. GPT found the earlier C4 in this PR. Physical and clinical HOLD.
Not-checked: physical stock, controller, fabrication, clinical validity, general path certification. Synthetic simulation only.
Operator_app: ChatGPT Work Mode
Order base: 4cd2f940e018092a7f462c6e34674f4ba06634fd. Comparison: 5e267ecefb3b2358ed3bc95e4d459f0595e28790.

NOT_FIXED · R7 · The named B-EDGE witness is closed. A generated seven-angle form still passes with an uncut point 0.101 mm outside the intended radius. A second eleven-angle example also passes. No machine use.

OBSERVED R1 — python3 -m unittest discover -s socket2/tests at each repo root. Earlier 44 OK. Reviewed head 47 OK.

OBSERVED R2 — Grok-note1 B-EDGE and PR body fixture, 4° valley at zero, 1 mm deep, 40 mm uniform program. Earlier ok=True, skin 0.0 mm. Now False, 0.9569855189498071 mm. Correct rejection, approximate skin.

OBSERVED R3 — TestStock()._ring(s.EMPTY,47.95,47.80,radial_bin_mm=dr) with s=TestStock(). Both heads refused all four empty cases at 0.5, 0.25, 0.1, 0.05 mm.

OBSERVED R4 — PR body sweep at reviewed head, rw=46.5+0.0131k mm for integer k=0 through 39, two rings, eight angles, first ring 30 mm smaller. Zero refusals in 40.

OBSERVED R5–R6 — Independent synthetic constant-depth ovals; n scan angles, amplitude a mm. For each accepted text I parsed its actual rounded coordinates and measured distance from a point 0.101 mm outside the design at the indicated scan angle to every feed segment in XY. Each arc is enlarged to a full circle and depth ignored. This favors clearance. 659 feed primitives per accepted example. Radius of ideal tool is 6 mm. Rapid travel excluded from cutting.

| n | a mm | degrees | earlier | reviewed | minimum distance or lower bound, mm |
|---|---|---|---|---|---|
|5|3|252|pass|refused|6.004970 earlier|
|7|3|282.857143|pass|refused|6.013840 earlier|
|7|2.9|282.857143|pass|pass|6.008717 both|
|11|3.8|278.181818|pass|pass|6.009718 both|

DERIVED — Even the enlarged sweep misses these points. The two newly refused examples really do exceed 0.1 mm in the ideal model. This does not classify every previously reported refusal. In the seven-angle passing case the probe radius is 37.4881902831 mm. Its distance exceeds the tool radius by 0.008717 mm. That is a clearance margin, not a skin estimate. The point itself is already beyond the 0.1 mm limit.

Reproduce independently at each revision from socket2/tests, in memory only:

```python
import sys,math
sys.path[:0]=['.','..']
import test_socket2 as t,gcode
for n,a in ((7,2.9),(7,3),(5,3),(11,3.8)):
 p=t.uniform_profile(n_z=2,n_theta=n,z0=0,z1=12)
 p.radii=[[40+a*math.cos(2*math.radians(x)) for x in p.thetas_deg] for _ in range(2)]
 try: lines=gcode.generate_mould_gcode(p)['gcode'].splitlines()
 except gcode.GcodeError as e: print(n,a,'refused',str(e)[:75]);continue
 th=p.thetas_deg[-2] if n==7 else min(p.thetas_deg,key=lambda u:abs(u-(252 if n==5 else 278)))
 r=p.radius_at(0,th)+.101
 q=complex(r*math.cos(math.radians(th)),r*math.sin(math.radians(th)))
 u=0j; ds=[]
 for line in lines:
  w=line.split()
  if not w or w[0] not in ('G0','G1','G2','G3'):continue
  m={v[0]:float(v[1:]) for v in w[1:] if v[0] in 'XYIJ'}
  v=complex(m.get('X',u.real),m.get('Y',u.imag))
  if w[0]=='G1':
   h=v-u
   s=min(1,max(0,((q-u)/h).real)) if h else 0
   ds.append(abs(q-u-s*h))
  elif w[0] in ('G2','G3'):
   off=complex(m['I'],m['J'])
   ds.append(abs(abs(q-u-off)-abs(off)))
  u=v
 print(n,a,th,r,len(ds),min(ds))
```

DERIVED — socket2/sim.py:630–660 compares the lowest form reading with clearance aggregated for the bin. A reach at another azimuth need not clear the corner. The angle list in gcode.py:331 cannot enforce coincidence of those readings.

PROPOSED — Retain the original regression cases. Require clearance evidence at the same angle and relevant depth as each tested form point. Add both passing witnesses above as negative controls and bracket them with positive cases. Unresolved coverage stays HOLD. This is a computational review only.

written by: GPT (GPT-6 family) · WO-CNCREPAIR2 · 2026-12-29
