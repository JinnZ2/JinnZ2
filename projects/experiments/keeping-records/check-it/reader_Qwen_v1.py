import sys,re,math
N=re.compile(r"p=([?]|-?\d+)\s+q=([?]|-?\d+)\s+w=([?]|-?\d+)\s+h=([?]|-?\d+)\s+said=([?]|-?\d+)\s+right=([?]|-?\d+)\s+match=(yes|no)")
E=re.compile(r"p=([?]|-?\d+)\s+q=([?]|-?\d+)\s+w=([?]|-?\d+)\s+h=([?]|-?\d+)\s+->\s+([?]|-?\d+)")
def v(x):
 try:return None if x=='?' else int(x)
 except:return None
def ok(e):
 e=' '.join(e.split()) if e else ''
 if not e or '..' in e or not re.fullmatch(r"[0-9pqwh ()+\-*]+",e):return None
 try:
  z=eval(e,{'__builtins__':{}},{'p':1,'q':2,'w':3,'h':4}); z=int(z) if abs(z-int(z))<1e-9 else None
 except:return None
 if z is None:return None
 return e
def mk(se):
 def g(p,q,w,h):
  if not se:return 0
  try:return int(eval(se,{'__builtins__':{}},{'p':p,'q':q,'w':w,'h':h}))
  except:return 0
 return g
def solve(A,b):
 n=len(b); M=[A[i]+[b[i]] for i in range(n)]
 for i in range(n):
  p=max(range(i,n),key=lambda j:abs(M[j][i]))
  if abs(M[p][i])<1e-12:return None
  M[i],M[p]=M[p],M[i]
  pv=M[i][i]; M[i]=[x/pv for x in M[i]]
  for r in range(n):
   if r!=i and abs(M[r][i])>1e-15:
    fac=M[r][i]
    for c in range(i,n+1):M[r][c]-=fac*M[i][c]
 return [M[i][n] for i in range(n)]
def fit(pts,sf):
 if not pts:return None
 M=[[0.0]*5 for _ in range(5)];b=[0.0]*5
 for p,q,w,h,r in pts:
  y=r-sf(p,q,w,h); x=[p,q,w,h,1]
  for i in range(5):
   b[i]+=x[i]*y
   for j in range(5):M[i][j]+=x[i]*x[j]
 for i in range(5):M[i][i]+=0.001
 c=solve(M,b)
 if not c or any(not math.isfinite(z) or abs(z)>10000 for z in c):return None
 return c
def agg(pts,key,sf):
 d={};c={}
 for pt in pts:
  k=key(pt[:4]); y=pt[4]-sf(*pt[:4])
  d[k]=d.get(k,0)+y; c[k]=c.get(k,0)+1
 return {k:int(round(d[k]/c[k])) for k in d}
def build(t,pts,sf):
 if t=='s' or not pts:return (t,None)
 if t=='wh':return (t,agg(pts,lambda a:(a[2],a[3]),sf))
 if t=='w':return (t,agg(pts,lambda a:a[2],sf))
 if t=='h':return (t,agg(pts,lambda a:a[3],sf))
 if t=='exact':return (t,agg(pts,lambda a:a,sf))
 if t=='lin':
  c=fit(pts,sf); return ('lin',c) if c else None
 return (t,[(a[0],a[1],a[2],a[3],a[4]-sf(*a[:4])) for a in pts])
def predict(m,pt,sf):
 if m is None:return sf(*pt[:4])
 t,d=m; s=sf(*pt[:4])
 if t=='s':return s
 if t=='wh':return s+d.get((pt[2],pt[3]),0)
 if t=='w':return s+d.get(pt[2],0)
 if t=='h':return s+d.get(pt[3],0)
 if t=='exact':return s+d.get(pt[:4],0)
 if t=='lin':return int(round(s+sum(d[i]*pt[i] for i in range(4))+d[4]))
 lim=1 if t=='n1' else 2; best=0; bd=lim+1
 for a,b,cw,ch,e in d:
  dd=abs(pt[0]-a)+abs(pt[1]-b)+3*abs(pt[2]-cw)+3*abs(pt[3]-ch)
  if dd<bd:bd=dd;best=e
 return s+(best if bd<=lim else 0)
def score(t,pts,sf):
 if not pts:return 0.0
 errs=[]
 for i in range(len(pts)):
  pt=pts[i]; tr=pts[:i]+pts[i+1:]
  m=build(t,tr,sf) if tr else None
  errs.append(abs(predict(m,pt,sf)-pt[4]))
 return sum(errs)/len(pts)
def parse(t):
 se=None
 m=re.search(r"Where to start:\s*([^\r\n]+)",t)
 if m:se=ok(m.group(1).split('.')[0])
 i=t.find('The earlier build:'); tail=t[i:] if i>=0 else ''; area=t[:i] if i>=0 else t
 if not se and tail:
  for mm in re.finditer(r"return\s+([^\n#]+)",tail):
   se=ok(mm.group(1))
   if se:break
 pts=[]; seen=set()
 for rg in (E,N):
  last=5 if rg is E else 6
  for mm in rg.finditer(area):
   xs=[v(mm.group(k)) for k in (1,2,3,4,last)]
   if all(x is not None for x in xs):
    pt=tuple(xs)
    if pt not in seen:pts.append(pt);seen.add(pt)
 return se,pts
def startsrc(se):return "def f(p,q,w,h):\n    return %s\n" % (se or "0")
def fmt(c):
 r=int(round(c)); return str(r) if abs(c-r)<1e-6 else repr(round(c,12))
def source(t,d,se):
 if d is None or (t in ('wh','w','h','exact') and not d):return startsrc(se)
 b='def f(p,q,w,h):\n    s = %s\n' % (('(%s)'%se) if se else '0')
 if t in ('wh','w','h','exact'):
  k={'wh':'(w,h)','w':'w','h':'h','exact':'(p,q,w,h)'}[t]
  return b+'    return s + %s' % ('%s.get(%s,0)' % (repr(d),k))
 if t=='lin':
  terms=[]
  for c,x in zip(d[:4],('p','q','w','h')):
   if abs(c)>1e-12:terms.append('(%s)*%s'%(fmt(c),x))
  if abs(d[4])>1e-12:terms.append('(%s)'%fmt(d[4]))
  return b+'    return s + int(round(%s))\n'%(' + '.join(terms) if terms else '0')
 lim='1' if t=='n1' else '2'
 lines=[b,'    lim=%s\n'%lim,'    pts=%s\n'%repr(d),'    best=0; bd=lim+1\n','    for a,b,cw,ch,e in pts:\n','        dd=abs(p-a)+abs(q-b)+3*abs(w-cw)+3*abs(h-ch)\n','        if dd<bd:bd=dd;best=e\n','    return s+(best if bd<=lim else 0)\n']
 return ''.join(lines)
def main():
 text=sys.stdin.read(); se,pts=parse(text); sf=mk(se)
 if not pts:sys.stdout.write(startsrc(se));return
 comp={'s':0,'wh':1,'w':1,'h':1,'n1':2,'n2':2,'exact':5,'lin':6}
 ss=score('s',pts,sf); best='s'; bs=ss; bc=0
 for t in comp:
  if t=='s':continue
  sc=score(t,pts,sf)
  if sc<bs-1e-9 or (abs(sc-bs)<1e-9 and comp[t]<bc):bs=sc;best=t;bc=comp[t]
 if best!='s' and ss-bs<max(1.0,0.02*max(1.0,ss)):best='s'
 m=build(best,pts,sf) if best!='s' else ('s',None)
 sys.stdout.write(source(best,m[1] if m else None,se))
main()
