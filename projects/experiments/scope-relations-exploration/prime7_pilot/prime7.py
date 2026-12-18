#!/usr/bin/env python3
"""CC0 · GPT (GPT-6.2, OpenAI), 2026-12-17 UTC.
Exhaustive prime-7 residue-cell geometry. Python stdlib, no network.
Run: python3 -I prime7.py --out out
"""
import argparse,json,math
from pathlib import Path

P=7
D=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
M=((2,-1),(1,3))
N=((3,1),(-1,2))
def matmul(A,B):
    return [[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def apply(A,v):
    return tuple(sum(A[i][j]*v[j] for j in range(2)) for i in range(2))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def Q(a,b):return a*a+a*b+b*b
def term(a,b):
    if a==0 and b==0:return "origin"
    z=[k for k,n in zip(("a","b","c"),(a,b,(a+b)%P)) if n==0]
    assert len(z)<=1
    return z[0] if z else "none"
def norm(a,b):
    if a==0 and b==0:return "origin"
    m=(a-2*b)%P==0;n=(a-4*b)%P==0
    assert not (m and n)
    assert (Q(a,b)%P==0)==(m or n)
    return "M" if m else "N" if n else "none"
def make():
    assert matmul(M,N)==matmul(N,M)==[[7,0],[0,7]]
    assert det(M)==det(N)==7
    R=[(a,b) for a in range(P) for b in range(P)]
    residues=[]
    for a,b in R:
        t=term(a,b); n=norm(a,b)
        assert t=="origin" or t=="none" or n=="none"
        residues.append({"a":a,"b":b,"c":(a+b)%P,"Q_mod_7":Q(a,b)%P,"ordinary_support":t,"norm_support":n})
    im={tuple(x%P for x in apply(M,v)) for v in R}
    jn={tuple(x%P for x in apply(N,v)) for v in R}
    assert len(im)==len(jn)==7 and im&jn=={(0,0)}
    assert im=={(r["a"],r["b"]) for r in residues if r["norm_support"] in ("M","origin")}
    assert jn=={(r["a"],r["b"]) for r in residues if r["norm_support"] in ("N","origin")}
    edges=[]
    for i,(da,db) in enumerate(D):
        for a,b in R:
            A,B=(a+da)%P,(b+db)%P
            t=term(a,b);T=term(A,B)
            eligible="origin" not in (t,T)
            move=eligible and t!="none" and T!="none" and t!=T
            edges.append({"direction":i,"source":[a,b],"target":[A,B],"eligible7":eligible,
                          "before":t,"after":T,"transfer7":move})
    count={k:sum(r["ordinary_support"]==k for r in residues) for k in ("origin","a","b","c","none")}
    ncount={k:sum(r["norm_support"]==k for r in residues) for k in ("origin","M","N","none")}
    disjoint={"ordinary_term_only":sum(r["ordinary_support"] in ("a","b","c") for r in residues),
              "norm_only":sum(r["norm_support"] in ("M","N") for r in residues),
              "neither":sum(r["ordinary_support"]==r["norm_support"]=="none" for r in residues)}
    assert list(disjoint.values())==[18,12,18]
    directions=[]
    for i,d in enumerate(D):
        es=[e for e in edges if e["direction"]==i]
        transfers=[e for e in es if e["transfer7"]]
        eligible=sum(e["eligible7"] for e in es)
        assert len(es)==49 and eligible==47 and len(transfers)==2
        directions.append({"step":d,"edges":len(es),"eligible7":eligible,"transfer7":len(transfers),
                           "transfer_cases":[[e["source"],e["target"],e["before"],e["after"]] for e in transfers]})
    return {"params":{"p":P,"scope":"all 49 residues in F7^2, wraps modulo 7; local p=7 filter only, not global primitive"},
            "basis":"e1,e2 length 1 in drawn plane, angle 60 deg; inherited 3D squared length=2Q",
            "M":M,"N":N,"M_times_N":matmul(M,N),
            "residues":residues,"directed_residue_edges":edges,
            "summary":{"ordinary":count,"norm":ncount,"disjoint_nonzero":disjoint,
                       "directions":directions,"angle_deg":math.degrees(math.atan(math.sqrt(3)/5))},
            "human_interest":None,"ai_interest":None,"nature_match":None,"divergence_note":None}
def svg(data):
    rows=data["residues"]
    colors={"a":"#187baf","b":"#c95440","c":"#c58b27","M":"#077952","N":"#7c4dba","none":"#cfd5d9","origin":"#26313b"}
    def coord(a,b,x,y,k):return x+k*(a+b/2),y-k*math.sqrt(3)/2*b
    def path(vectors,x,y,k):
        pts=[coord(a,b,x,y,k) for a,b in vectors]
        return "M"+"L".join(f"{a:.2f} {b:.2f}" for a,b in pts)+"Z"
    p=['<svg xmlns="http://www.w3.org/2000/svg" width="1320" height="520" viewBox="0 0 1320 520">',
       '<rect width="1320" height="520" fill="#fafaf8"/>',
       '<g font-family="system-ui,sans-serif" fill="#1b3040">',
       '<text x="26" y="34" font-size="24" font-weight="700">Prime 7 · distinct arithmetic and geometric relations</text>',
       '<text x="26" y="58" font-size="14">49 residue classes in the triangular additive lattice; each view has its own scope.</text>',
       '<text x="30" y="100" font-size="18" font-weight="600">1. Seven divides a, b or c</text>',
       '<text x="460" y="100" font-size="18" font-weight="600">2. Seven divides Q = a²+ab+b²</text>',
       '<text x="895" y="100" font-size="18" font-weight="600">3. Two rotated sublattices</text>']
    for col,kind in enumerate(("ordinary_support","norm_support")):
        x=45+430*col;y=350;k=33
        border=[(0,0),(6,0),(6,6),(0,6)]
        p.append(f'<path d="{path(border,x,y,k)}" fill="none" stroke="#b8c1c6"/>')
        for r in rows:
            A,B=coord(r["a"],r["b"],x,y,k)
            key=r[kind]
            p.append(f'<circle cx="{A:.2f}" cy="{B:.2f}" r="{5.3 if key=="none" else 8.0}" fill="{colors[key]}"/>')
        for a,b,text in ((0,0,"0"),(6,0,"a=6"),(0,6,"b=6")):
            A,B=coord(a,b,x,y,k)
            p.append(f'<text x="{A:.2f}" y="{B+19:.2f}" text-anchor="middle" font-size="11">{text}</text>')
    p.extend([
      '<text x="30" y="401" font-size="14" font-weight="600">18 of 48 nonzero classes</text>',
      '<circle cx="35" cy="423" r="6" fill="#187baf"/><text x="47" y="428" font-size="12">a ≡ 0</text>',
      '<circle cx="122" cy="423" r="6" fill="#c95440"/><text x="134" y="428" font-size="12">b ≡ 0</text>',
      '<circle cx="207" cy="423" r="6" fill="#c58b27"/><text x="219" y="428" font-size="12">c ≡ 0</text>',
      '<text x="460" y="401" font-size="14" font-weight="600">12 of 48 nonzero classes, disjoint from panel 1</text>',
      '<circle cx="465" cy="423" r="6" fill="#077952"/><text x="477" y="428" font-size="12">a ≡ 2b</text>',
      '<circle cx="558" cy="423" r="6" fill="#7c4dba"/><text x="570" y="428" font-size="12">a ≡ 4b</text>',
      '<circle cx="35" cy="455" r="6" fill="#26313b"/><text x="47" y="460" font-size="12">origin: a,b both 0; excluded by local 7 filter</text>',
      '<circle cx="465" cy="455" r="5" fill="#cfd5d9"/><text x="477" y="460" font-size="12">other classes (gray)</text>'])
    x,y,k=1100,277,23
    for a in range(-9,10):
        for b in range(-9,10):
            if Q(a,b)<=49:
                X,Y=coord(a,b,x,y,k)
                p.append(f'<circle cx="{X:.2f}" cy="{Y:.2f}" r="2" fill="#cfd5d9"/>')
    for vectors,key,width in (([(7*a,7*b) for a,b in D],"origin",2),
                              ([apply(M,v) for v in D],"M",3),
                              ([apply(N,v) for v in D],"N",3)):
        p.append(f'<path d="{path(vectors,x,y,k)}" fill="none" stroke="{colors[key]}" stroke-width="{width}"/>')
    p.extend([
      '<circle cx="1100" cy="277" r="4" fill="#26313b"/>',
      '<text x="895" y="461" font-size="12" fill="#077952">M: +19.11°, scale √7, index 7</text>',
      '<text x="895" y="479" font-size="12" fill="#7c4dba">N: −19.11°, scale √7, index 7</text>',
      '<text x="895" y="497" font-size="12">M·N = 7I, outer hexagon: scale 7, index 49</text>',
      '</g></svg>'])
    return "".join(p)+"\n"
def main():
    ap=argparse.ArgumentParser();ap.add_argument("--out",type=Path,required=True);args=ap.parse_args()
    args.out.mkdir(parents=True,exist_ok=True);d=make()
    (args.out/"prime7_residues.json").write_text(json.dumps(d,indent=2)+"\n")
    (args.out/"prime7.svg").write_text(svg(d))
    print(json.dumps(d["summary"],indent=2))
if __name__=="__main__":main()
