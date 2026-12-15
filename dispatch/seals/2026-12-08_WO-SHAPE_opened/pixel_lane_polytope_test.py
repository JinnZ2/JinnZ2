import sys, math, itertools
sys.path.insert(0, sys.argv[1]); import vision_lane as V
def raster(verts, edges, n=64):
    g=[[0.0]*n for _ in range(n)]
    for a,b in edges:
        (x0,y0),(x1,y1)=verts[a],verts[b]
        for t in range(200):
            s=t/199; x=x0+(x1-x0)*s; y=y0+(y1-y0)*s
            i=int((y+3)/6*(n-1)); j=int((x+3)/6*(n-1))
            if 0<=i<n and 0<=j<n: g[i][j]=1.0
    return g
def rot(p,i,j,th):
    p=list(p); a,b=p[i],p[j]; p[i]=a*math.cos(th)-b*math.sin(th); p[j]=a*math.sin(th)+b*math.cos(th); return p
def proj(pts,dim):  # perspective down to 2D
    out=[]
    for p in pts:
        p=list(p)
        while len(p)>2:
            w=p.pop(); f=2.5/(2.5-w); p=[c*f for c in p]
        out.append(p)
    return out
cube=[list(v) for v in itertools.product([-1,1],repeat=3)]
cube_e=[(a,b) for a in range(8) for b in range(a+1,8) if sum(x!=y for x,y in zip(cube[a],cube[b]))==1]
octa=[[s if k==i else 0 for k in range(3)] for i in range(3) for s in (-1.4,1.4)]
octa_e=[(a,b) for a in range(6) for b in range(a+1,6) if abs(sum(x*y for x,y in zip(octa[a],octa[b])))<1e-9]
tess=[list(v) for v in itertools.product([-1,1],repeat=4)]
tess_e=[(a,b) for a in range(16) for b in range(a+1,16) if sum(x!=y for x,y in zip(tess[a],tess[b]))==1]
def view(pts,e,rots):
    q=[p[:] for p in pts]
    for i,j,th in rots: q=[rot(p,i,j,th) for p in q]
    return raster(proj(q,len(pts[0])),e)
R=[(0,2,0.5),(1,2,0.4)]
cases=[("cube vs same cube, 90deg turn about view axis (in lane scope)",view(cube,cube_e,R),view(cube,cube_e,R+[(0,1,math.pi/2)]),"NEAR"),
 ("cube vs same cube turned 35deg in depth (3D rotation)",view(cube,cube_e,R),view(cube,cube_e,R+[(0,2,0.6)]),"NEAR"),
 ("cube vs octahedron (its dual)",view(cube,cube_e,R),view(octa,octa_e,R),"FAR"),
 ("tesseract vs same tesseract turned in the xw plane (4D rotation)",view(tess,tess_e,[(0,3,0.3)]+R),view(tess,tess_e,[(0,3,0.9)]+R),"NEAR"),
 ("tesseract vs cube",view(tess,tess_e,[(0,3,0.3)]+R),view(cube,cube_e,R),"FAR")]
for name,a,b,c in cases:
    r=V.check({"a":a,"b":b,"claim":c}) if hasattr(V,'check') else None
    print(name,"| claim",c,"|",r)
