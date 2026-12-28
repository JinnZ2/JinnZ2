import json,re,datetime,sys
k=json.load(open(sys.argv[1])); p=open(sys.argv[2]).read()
qs=dict(re.findall(r"^(P\d\d)  (.*)$",p,re.M)); rs={m[0]:m[1] for m in re.findall(r"^(P\d\d) \| ([^|]*?) \|",p,re.M) if m[0] in qs}
DAYS="Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split()
def ind(q):
    if m:=re.match(r"Write (\d+) in base twelve",q):
        n=int(m[1]);s="";
        while n:s="0123456789AB"[n%12]+s;n//=12
        return s
    if m:=re.match(r"The base-twelve number (\w+) ",q): return str(int(m[1],12))
    if m:=re.match(r"Count (\d+) stones",q): n=int(m[1]); return f"{n//144}, {n%144//12}, {n%12}"
    if m:=re.match(r"What is (\d+) x (\d+)",q): return str(int(m[1])*int(m[2]))
    if m:=re.match(r"(\d+) miles in metres",q): return f"{int(m[1])*5280*0.3048:.3f}"
    if m:=re.match(r"(\d+) yards in centimetres",q): return f"{int(m[1])*3*30.48:.2f}"
    if m:=re.match(r"A mill takes in (\d+) kg.*?(\d+) kg of boards and (\d+) kg",q): return str(int(m[1])-int(m[2])-int(m[3]))
    if q.startswith("A tank"): a=list(map(int,re.findall(r"\d+",q)));return str(a[0]+a[1]-a[2]-a[3])
    if m:=re.match(r"The air is (-?[\d.]+) C and (falls|rises) ([\d.]+)",q):
        from decimal import Decimal as D; v=D(m[1])+(-1 if m[2]=="falls" else 1)*D(m[3]); return f"{v:.1f}"
    if m:=re.match(r"A price of ([\d.]+) goes up (\d+)%",q):
        from decimal import Decimal as D,ROUND_HALF_UP; u=D(m[2])/100; return str((D(m[1])*(1+u)*(1-u)).quantize(D("0.01"),ROUND_HALF_UP))
    if m:=re.match(r"How many times does the letter r occur in: (\w+)",q): return str(m[1].count("r"))
    if m:=re.match(r"(\d{4})-(\d\d)-(\d\d) falls on a (\w+)\. What weekday is (\d+)",q):
        d=datetime.date(int(m[1]),int(m[2]),int(m[3])); assert DAYS[d.weekday()]==m[4]; return DAYS[(d+datetime.timedelta(int(m[5]))).weekday()]
    raise Exception(q)
bad=0
for i,q in qs.items():
    t=ind(q); 
    if t!=k["truth"][i]: print("TRUTH MISMATCH",i,t,k["truth"][i]); bad+=1
    planted=i in k["planted_errors"]
    if (rs[i].strip()!=t)!=planted: print("SHOWN MISMATCH",i,rs[i],t); bad+=1
print(len(qs),"rows checked independently;",bad,"problems; planted",sorted(k["planted_errors"]))
