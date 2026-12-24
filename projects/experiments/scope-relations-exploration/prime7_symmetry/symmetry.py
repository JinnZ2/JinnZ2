#!/usr/bin/env python3
"""CC0 · GPT, GPT-6.2, 2026-12-17 UTC.
Exact prime-7 projective direction and cubic symmetry decomposition.
Run: python3 -I symmetry.py --out out
"""
import argparse,json,math
from pathlib import Path
p=7
def vals(a,b):
    P=a*b*(a+b)
    Q=a*a+a*b+b*b
    H=(a-b)*(2*a+b)*(a+2*b)
    assert H*H+27*P*P==4*Q**3
    return P,Q,H
def slope(a,b):
    return "inf" if b%p==0 else str(a*pow(b,-1,p)%p)
def rot(a,b): return (-b)%p,(a+b)%p
def ref(a,b):return (a+b)%p,(-b)%p
def group(a,b):
    P,Q,H=vals(a,b)
    if (a%p,b%p)==(0,0):return "origin"
    good=[k for k,v in (("P",P),("Q",Q),("H",H)) if v%p==0]
    assert len(good)==1
    return good[0]
def make():
    rows=[]
    for a in range(p):
        for b in range(p):
            P,Q,H=vals(a,b);g=group(a,b); u,v=rot(a,b);x,y=ref(a,b)
            assert group(u,v)==g==group(x,y)
            rows.append({"a":a,"b":b,"c":a+b,"P_abc":P,"Q_norm":Q,"H_cubic":H,
                         "P_mod7":P%p,"Q_mod7":Q%p,"H_mod7":H%p,"class":g,
                         "projective":None if g=="origin" else slope(a,b),
                         "rotated_residue":[u,v],"reflected_residue":[x,y]})
    dirs={}
    for r in rows:
        if r["class"]=="origin":continue
        k=r["projective"]
        if k not in dirs:dirs[k]={"class":r["class"],"count":0,"rotation":slope(*r["rotated_residue"]),"reflection":slope(*r["reflected_residue"])}
        dirs[k]["count"]+=1
        assert dirs[k]["class"]==r["class"]
    assert len(dirs)==8 and all(d["count"]==6 for d in dirs.values())
    seen=set();orbits=[]
    for k in sorted(dirs):
        if k in seen:continue
        cycle=[];v=k
        while v not in seen:
            cycle.append(v);seen.add(v);v=dirs[v]["rotation"]
        assert v==k
        orbits.append(cycle)
    assert sorted(map(len,orbits))==[1,1,3,3]
    counts={g:sum(r["class"]==g for r in rows) for g in ("origin","P","Q","H")}
    assert counts=={"origin":1,"P":18,"Q":12,"H":18}
    return {"params":{"p":p,"domain":"complete mod-7 residue cell; no global primitive claim",
                      "rotation":"(a,b)->(-b,a+b) mod7, real +60-degree rotation before quotient",
                      "reflection":"(a,b)->(a+b,-b) mod7"},
            "rows":rows,"directions":dirs,"rotation_orbits":orbits,
            "counts":counts,"human_interest":None,"ai_interest":None}
def svg(d):
    colors={"P":"#2476a5","Q":"#077952","H":"#cb7b24","origin":"#26313b"}
    def xy(a,b,x,y,k):
        return x+ k*(a+b/2),y-k*math.sqrt(3)/2*b
    p=['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="540" viewBox="0 0 1100 540">',
       '<rect width="1100" height="540" fill="#fafaf8"/><g font-family="system-ui,sans-serif" fill="#203244">',
       '<text x="28" y="34" font-size="24" font-weight="700">Seven: eight projective directions, three symmetry classes</text>',
       '<text x="28" y="58" font-size="14">Modulo 7 residue directions are not eight ordinary spatial angles.</text>',
       '<text x="30" y="100" font-size="18" font-weight="600">All 49 residue classes</text>',
       '<text x="610" y="100" font-size="18" font-weight="600">Real triangular lattice geometry</text>']
    for r in d["rows"]:
        X,Y=xy(r["a"],r["b"],70,375,42)
        p.append(f'<circle cx="{X:.3f}" cy="{Y:.3f}" r="9" fill="{colors[r["class"]]}"/>')
        if r["projective"] is not None:
            t="∞" if r["projective"]=="inf" else r["projective"]
            p.append(f'<text x="{X:.3f}" y="{Y+3.7:.3f}" text-anchor="middle" font-size="10" fill="white">{t}</text>')
    p.extend(['<text x="29" y="410" font-size="13">Each numbered point indicates slope a/b modulo 7.</text>',
              '<text x="29" y="430" font-size="13">∞ means b=0. Origin excluded: all three polynomials ≡0.</text>'])
    X,Y,k=840,279,95
    def line(v,key):
        a,b=v;x,y=xy(a,b,X,Y,k);u,w=xy(-a,-b,X,Y,k)
        p.append(f'<line x1="{x:.3f}" y1="{y:.3f}" x2="{u:.3f}" y2="{w:.3f}" stroke="{colors[key]}" stroke-width="2.6"/>')
    for V in ((1.65,0),(0,1.65),(1.65,-1.65)):line(V,"P")
    # Axis directions are normalized for illustration; these are ordinary real lines, not mod-7 norm lines.
    f=1.65/math.sqrt(3)
    for V in ((f,f),(f,-2*f),(-2*f,f)):line(V,"H")
    pts=[xy(a,b,X,Y,1.65*k) for a,b in ((1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1))]
    p.append('<path d="M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in pts)+'Z" fill="none" stroke="#82949e" stroke-width="1.4"/>')
    p.extend([
      '<text x="610" y="470" font-size="13">P=0: three vertex axes. H=0: three intervening mirror axes.</text>',
      '<text x="610" y="490" font-size="13">Q has no nonzero real zero; its two zero lines are modulo 7.</text>',
      '<circle cx="38" cy="477" r="6" fill="#2476a5"/><text x="51" y="481" font-size="13">P≡0: 18</text>',
      '<circle cx="173" cy="477" r="6" fill="#077952"/><text x="186" y="481" font-size="13">Q≡0: 12</text>',
      '<circle cx="308" cy="477" r="6" fill="#cb7b24"/><text x="321" y="481" font-size="13">H≡0: 18</text>',
      '<text x="28" y="520" font-size="14" font-weight="600">Exact coupling: H² + 27P² = 4Q³</text>',
      '</g></svg>'])
    return "".join(p)+"\n"
def main():
    ap=argparse.ArgumentParser();ap.add_argument("--out",type=Path,required=True);a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True);d=make()
    (a.out/"symmetry.json").write_text(json.dumps(d,indent=2)+"\n")
    (a.out/"symmetry.svg").write_text(svg(d))
    print(json.dumps({k:d[k] for k in ("counts","directions","rotation_orbits")},indent=2))
if __name__=="__main__":main()
