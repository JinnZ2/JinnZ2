#!/usr/bin/env python3
"""CC0. Parameterized extension of prime7.py and symmetry.py from PR 915.
Python stdlib; no network. Full residue and directed-edge data, integer identity checks."""
import argparse, json, math
from pathlib import Path
D=((1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1))
def vals(a,b):
    P=a*b*(a+b); Q=a*a+a*b+b*b; H=(a-b)*(2*a+b)*(a+2*b)
    assert H*H+27*P*P==4*Q**3
    return P,Q,H
def mm(A,B):return [[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def mat(a,b):return [[a,-b],[b,a+b]]
def det(M):return M[0][0]*M[1][1]-M[0][1]*M[1][0]
def make(p):
    R=[(a,b) for a in range(p) for b in range(p)]
    def term(a,b):
        if (a,b)==(0,0):return 'origin'
        z=[k for k,n in zip(('a','b','c'),(a,b,(a+b)%p)) if n==0]
        assert len(z)<=1
        return z[0] if z else 'none'
    def slope(a,b):return 'inf' if b==0 else str(a*pow(b,-1,p)%p)
    def rot(a,b):return (-b)%p,(a+b)%p
    def ref(a,b):return (a+b)%p,(-b)%p
    def group(a,b):return [k for k,v in zip('PQH',vals(a,b)) if v%p==0]
    rows=[]; dirs={}
    for a,b in R:
        P,Q,H=vals(a,b);g=group(a,b); u,v=rot(a,b);x,y=ref(a,b)
        assert g==group(u,v)==group(x,y)
        k=None if (a,b)==(0,0) else slope(a,b)
        row=dict(a=a,b=b,c=a+b,P_abc=P,Q_norm=Q,H_cubic=H,P_mod=P%p,Q_mod=Q%p,H_mod=H%p,ordinary_support=term(a,b),norm_support=Q%p==0,classes=g,projective=k,rotated_residue=[u,v],reflected_residue=[x,y])
        rows.append(row)
        if k is not None:
            d=dirs.setdefault(k,dict(classes=g,count=0,rotation=slope(u,v),reflection=slope(x,y)))
            assert d['classes']==g and d['rotation']==slope(u,v) and d['reflection']==slope(x,y)
            d['count']+=1
    assert len(dirs)==p+1 and all(d['count']==p-1 for d in dirs.values())
    seen=set();orbits=[]
    for k in sorted(dirs):
        if k in seen:continue
        cycle=[];v=k
        while v not in seen:
            cycle.append(v);seen.add(v);v=dirs[v]['rotation']
        assert v==k
        orbits.append(cycle)
    edges=[];summary=[]
    for i,(da,db) in enumerate(D):
        es=[]
        for a,b in R:
            A,B=(a+da)%p,(b+db)%p;t,T=term(a,b),term(A,B)
            eligible='origin' not in (t,T)
            transfer=eligible and t!='none' and T!='none' and t!=T
            es.append(dict(direction=i,source=[a,b],target=[A,B],eligible=eligible,before=t,after=T,transfer=transfer))
        edges+=es
        summary.append(dict(step=[da,db],edges=len(es),eligible=sum(e['eligible'] for e in es),transfers=sum(e['transfer'] for e in es),transfer_cases=[[e['source'],e['target'],e['before'],e['after']] for e in es if e['transfer']]))
    nonzero=rows[1:]
    assert len(edges)==6*p*p and all(s['eligible']==p*p-2 for s in summary)
    count={k:sum(k in r['classes'] for r in nonzero) for k in 'PQH'}
    partition={}
    for r in nonzero:
        key=''.join(r['classes']) or 'none';partition[key]=partition.get(key,0)+1
    # Q >= (a^2+b^2)/2 gives exhaustive bound for Q=p over integers.
    B=math.isqrt(2*p); factors=[]
    for a in range(-B,B+1):
        for b in range(-B,B+1):
            if vals(a,b)[1]!=p:continue
            M,N=mat(a,b),mat(a+b,-b)
            assert det(M)==det(N)==p and mm(M,N)==mm(N,M)==[[p,0],[0,p]]
            image=sorted({tuple(sum(M[i][j]*w[j] for j in range(2))%p for i in range(2)) for w in R})
            assert len(image)==p and all(vals(*w)[1]%p==0 for w in image)
            factors.append(dict(generator=[a,b],matrix=M,conjugate=N,determinant=p,angle_deg=math.degrees(math.atan2(math.sqrt(3)*b/2,a+b/2)),image_mod_p=image))
    return dict(p=p,scope='local nonzero residue filter; signed triangular basis at 60 degrees',residues=rows,directed_edges=edges,projective_directions=dirs,rotation_orbits=orbits,summary=dict(counts=count,partition=partition,directions=summary,norm_factor_bound=B,similarity_sublattices=factors,scalar_pL_index=p*p))
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    data=[make(p) for p in (3,5,7)]
    for d in data:
        (a.out/f"prime{d['p']}.json").write_text(json.dumps(d,separators=(',',':'),sort_keys=True)+'\n')
    print(json.dumps([{k:d[k] for k in ('p','summary','rotation_orbits')} for d in data],indent=2))
if __name__=='__main__':main()
