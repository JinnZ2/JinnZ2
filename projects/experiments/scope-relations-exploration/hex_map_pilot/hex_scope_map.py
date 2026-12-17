#!/usr/bin/env python3
"""CC0. GPT (GPT-6.2, OpenAI), 2026-12-17 UTC.
Bounded synthetic ABC lattice exploration. Stdlib only; all rows retained.
Run: python3 -I hex_scope_map.py --cmax 100 --out output
Data uses gzip with mtime=0; no runtime network or extra packages.
"""
import argparse
import gzip
import json
import math
from pathlib import Path

DIRECTIONS = [(1,0,1),(0,1,1),(-1,1,0),(-1,0,-1),(0,-1,-1),(1,-1,0)]
FIELDS = ["a","b","c","gcd","a_reduced","b_reduced","c_reduced",
          "rad_reduced","K_reduced","ab_reduced","q_reduced",
          "hit_reduced","neighbors","prime_moves","changed_coord_overlap"]
COLORS = {"nonprimitive":"#d5dce5","q_le_half":"#b3d8e1","q_le_two_thirds":"#77afc5","q_le_four_fifths":"#42779f","q_le_one":"#203d67","primitive_hit":"#dc422d"}
LABELS = {"nonprimitive":"Nonprimitive","q_le_half":"q≤1/2","q_le_two_thirds":"1/2<q≤2/3","q_le_four_fifths":"2/3<q≤4/5","q_le_one":"4/5<q≤1","primitive_hit":"q>1"}

def band(r):
    if r[3]!=1: return "nonprimitive"
    c,R=r[6:8]
    for n,d,key in ((1,2,"q_le_half"),(2,3,"q_le_two_thirds"),(4,5,"q_le_four_fifths"),(1,1,"q_le_one")):
        if c**d<=R**n: return key
    return "primitive_hit"

def factors(n):
    out=[]; p=2
    while p*p<=n:
        if n%p==0:
            e=0
            while n%p==0:
                n//=p;e+=1
            out.append([p,e])
        p+=1
    if n>1: out.append([n,1])
    return out

def coordinates(a,b,c,kind):
    if kind=="lattice":
        return 348 + 6.0*(a-b)/2, 125 + 6.0*math.sqrt(3)*c/2
    return 990 + 65*math.log(a/b), 125 + 105*(math.log(c)-math.log(2))

def make(cmax):
    F=[[]]+[factors(n) for n in range(1,cmax)]
    supports=[set(p for p,e in f) for f in F]
    for n in range(1,cmax):
        assert math.prod(p**e for p,e in F[n])==n
    rows=[]; ids={}
    for c in range(2,cmax):
        for a in range(1,c):
            b=c-a; g=math.gcd(a,b); A,B,C=a//g,b//g,c//g
            s=supports[A]|supports[B]|supports[C]
            assert not (supports[A]&supports[B] or supports[A]&supports[C] or supports[B]&supports[C])
            R=math.prod(s); K=A*B*C//R; threshold=A*B
            assert (R<C)==(K>threshold)
            q=math.log(C)/math.log(R)
            ids[a,b,c]=len(rows)
            rows.append([a,b,c,g,A,B,C,R,K,threshold,q,R<C,[],[],[]])
    assert len(rows)==(cmax-1)*(cmax-2)//2
    for i,row in enumerate(rows):
        a,b,c,g=row[:4]
        for da,db,dc in DIRECTIONS:
            target=(a+da,b+db,c+dc)
            if min(target)<=0: j=-1
            elif target[2]>=cmax: j=-2
            else: j=ids[target]
            row[12].append(j)
            if j<0 or g!=1 or rows[j][3]!=1:
                row[13].append(None);row[14].append(None)
                continue
            # Preserve actual cross-coordinate prime movement and same-coordinate overlaps.
            prev={p:k for k,n in enumerate(row[:3]) for p in supports[n]}
            now={p:k for k,n in enumerate(rows[j][:3]) for p in supports[n]}
            moves=[[p,prev[p],now[p]] for p in sorted(prev.keys()&now.keys()) if prev[p]!=now[p]]
            overlap=[sorted(supports[row[k]]&supports[rows[j][k]]) if (da,db,dc)[k]!=0 else None for k in range(3)]
            assert all(v==[] or v is None for v in overlap)
            row[13].append(moves);row[14].append(overlap)
    primitive=[i for i,r in enumerate(rows) if r[3]==1]
    hits=[i for i in primitive if rows[i][11]]
    for i,r in enumerate(rows):
        for d,j in enumerate(r[12]):
            if j>=0:
                assert rows[j][12][(d+3)%6]==i
        other=rows[ids[r[1],r[0],r[2]]]
        assert r[3:12]==[other[3],other[5],other[4],other[6],*other[7:12]]
    stats=[]
    for d,step in enumerate(DIRECTIONS):
        s={"direction":step,"start_primitive":len(primitive),"outside_nonpositive":0,
           "outside_upper_bounded":0,"target_nonprimitive":0,
           "primitive_to_primitive":0,"HH":0,"HM":0,"MH":0,"MM":0,
           "any_prime_move":0,"total_prime_moves":0,"prime_2_move":0,"other_prime_moves":0,
           "abs_delta_q_sum":0.0}
        for i in primitive:
            r=rows[i]; j=r[12][d]
            if j==-1: s["outside_nonpositive"]+=1; continue
            if j==-2: s["outside_upper_bounded"]+=1; continue
            t=rows[j]
            if t[3]!=1: s["target_nonprimitive"]+=1; continue
            s["primitive_to_primitive"]+=1
            s[("H" if r[11] else "M")+("H" if t[11] else "M")]+=1
            s["any_prime_move"]+=bool(r[13][d])
            s["total_prime_moves"]+=len(r[13][d])
            p2=[m for m in r[13][d] if m[0]==2]
            assert len(p2)==1
            assert DIRECTIONS[d][p2[0][1]]!=0 and DIRECTIONS[d][p2[0][2]]!=0
            s["prime_2_move"]+=len(p2)
            s["other_prime_moves"]+=len(r[13][d])-len(p2)
            s["abs_delta_q_sum"]+=abs(r[10]-t[10])
        assert s["start_primitive"]==sum(s[k] for k in ("outside_nonpositive","outside_upper_bounded","target_nonprimitive","primitive_to_primitive"))
        assert s["primitive_to_primitive"]==sum(s[k] for k in ("HH","HM","MH","MM"))
        s["mean_abs_delta_q"]=s["abs_delta_q_sum"]/s["primitive_to_primitive"] if s["primitive_to_primitive"] else None
        stats.append(s)
    assert all(stats[i]["HH"]==stats[(i+3)%6]["HH"] and stats[i]["HM"]==stats[(i+3)%6]["MH"] for i in range(6))
    if cmax==100:
        assert len(hits)==12 # six unordered high-quality triples at c<100
    return {"params":{"cmax_exclusive":cmax,"lower_a_b":1,"orientation":"all ordered a,b","seed":None,
                      "sampling":"exhaustive finite integer cone slice","directions":DIRECTIONS},
            "schema":{"factor_table_by_integer":"index n contains exact [prime,exponent] pairs, 0 unused",
                      "row_fields":FIELDS,"neighbors":"zero-based row index, -1 nonpositive, -2 outside c bound",
                      "q":"quality of gcd-reduced triple for all rows; only gcd=1 rows enter primitive statistics; hit exact R<c_reduced",
                      "prime_moves":"per direction list [prime,old_coordinate_index,new_coordinate_index]; null unless both endpoints primitive/in bounds; indices 0=a,1=b,2=c",
                      "changed_coord_overlap":"per direction list of shared-prime lists for each changed coordinate; null for unchanged coordinate or ineligible edge",
                      "log_projection":"horizontal log(a/b); vertical log(c); display only, not Euclidean metric of 3D log surface"},
            "factor_table":F,"rows":rows,
            "summary":{"total_points":len(rows),"primitive_points":len(primitive),
                       "nonprimitive_points":len(rows)-len(primitive),"primitive_hits":len(hits),
                       "unordered_hits":sum(rows[i][0]<rows[i][1] for i in hits),
                       "quality_bands":{k:sum(band(r)==k for r in rows) for k in COLORS},
                       "hit_row_indices":hits,"hit_points_with_primitive_hit_neighbor":sum(any(j>=0 and rows[j][3]==1 and rows[j][11] for j in rows[i][12]) for i in hits),
                       "directions":stats},
            "angles":None,"human_interest":None,"ai_interest":None,"compressibility":None,
            "nature_match":None,"divergence_note":None}

def svg(data):
    # Both panels show every in-bound point in its actual category.
    # Left has inherited Euclidean plane metric (up to one scale).
    # Right is the declared two-coordinate logarithmic projection.
    rows=data["rows"]; s=data["summary"]
    if data["params"]["cmax_exclusive"]!=100: return None
    p=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1340 745" width="1340" height="745">',
       '<rect width="1340" height="745" fill="#fafaf8"/>',
       '<g font-family="system-ui,sans-serif" fill="#172d3a">',
       '<text x="24" y="32" font-size="24" font-weight="700">ABC lattice · same points, two representations</text>',
       '<text x="24" y="56" font-size="14">Positive integer a+b=c, c&lt;100; orientation retained; all 4,851 points shown.</text>',
       '<text x="28" y="91" font-size="17" font-weight="600">Additive plane (equal-scale embedding)</text>',
       '<text x="700" y="91" font-size="17" font-weight="600">Logarithmic projection</text>',
       '<text x="28" y="110" font-size="12">Six nearest-neighbor directions before filtering</text>',
       '<text x="700" y="110" font-size="12">Horizontal log(a/b); vertical log(c)</text>',
       '<path d="M348 125 L54 640 L642 640 Z" fill="none" stroke="#aeb9be" stroke-width="1"/>',
       '<line x1="348" y1="125" x2="348" y2="640" stroke="#d8dee0" stroke-dasharray="4 4"/>',
       '<rect x="687" y="125" width="606" height="411" fill="none" stroke="#aeb9be"/>',
       '<line x1="990" y1="125" x2="990" y2="536" stroke="#d8dee0" stroke-dasharray="4 4"/>',
       '<text x="348" y="661" text-anchor="middle" font-size="13">a-b (center: a=b)</text>',
       '<text x="49" y="654" font-size="12">b grows</text><text x="591" y="654" font-size="12">a grows</text>',
       '<text x="990" y="558" text-anchor="middle" font-size="13">log(a/b)</text>',
       '<text x="693" y="141" font-size="12">c=2</text><text x="693" y="529" font-size="12">c=99</text>']
    for kind in ("lattice","log"):
        paths={k:[] for k in COLORS}
        for r in rows:
            key=band(r)
            x,y=coordinates(*r[:3],kind)
            paths[key].append(f"M{x:.2f} {y:.2f}h.01")
        # Hit-hit neighbor edges only, not all edges in the dense plot.
        lines=[]
        for i in s["hit_row_indices"]:
            r=rows[i];x,y=coordinates(*r[:3],kind)
            for j in r[12]:
                if j>i and rows[j][3]==1 and rows[j][11]:
                    X,Y=coordinates(*rows[j][:3],kind);lines.append(f"M{x:.2f} {y:.2f}L{X:.2f} {Y:.2f}")
        p.append(f'<path d="{"".join(lines)}" fill="none" stroke="#b32020" stroke-width="1.5"/>')
        for key in COLORS:
            width= "2.1" if key=="nonprimitive" else "7.2" if key=="primitive_hit" else "3.2"
            p.append(f'<path d="{"".join(paths[key])}" fill="none" stroke="{COLORS[key]}" stroke-linecap="round" stroke-width="{width}"/>')
    for i,key in enumerate(COLORS):
        X=36+215*i
        label=LABELS[key].replace("<","&lt;").replace(">","&gt;")
        p.append(f'<circle cx="{X}" cy="701" r="5" fill="{COLORS[key]}"/><text x="{X+12}" y="706" font-size="13">{label} ({s["quality_bands"][key]})</text>')
    p.extend([
        '<text x="24" y="730" font-size="12">Exact primitive hit: rad(abc)&lt;c. Nonprimitive points retained as controls. Log view is a projection, not an isometry.</text>',
        '</g></svg>'])
    return "".join(p)+"\n"

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--cmax",type=int,default=100)
    ap.add_argument("--out",type=Path,required=True)
    args=ap.parse_args()
    if not 3<=args.cmax<=150: ap.error("use 3<=cmax<=150; larger run not silently clipped")
    args.out.mkdir(parents=True,exist_ok=True)
    data=make(args.cmax)
    raw=json.dumps(data,separators=(",",":"),ensure_ascii=True,allow_nan=False).encode("utf-8")
    compressed=gzip.compress(raw,mtime=0)
    (args.out/"hex_scope_map.json.gz").write_bytes(compressed)
    (args.out/"hex_scope_summary.json").write_text(json.dumps(data["summary"],indent=2)+"\n",encoding="utf-8")
    image=svg(data)
    if image is not None: (args.out/"hex_scope_map.svg").write_text(image,encoding="utf-8")
    print(json.dumps(data["summary"],indent=2))
if __name__=="__main__":
    main()
