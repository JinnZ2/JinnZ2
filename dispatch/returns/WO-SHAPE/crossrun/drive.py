import sys, json, importlib.util, os, io, contextlib
runner, path, cases = sys.argv[1], sys.argv[2], json.load(open(sys.argv[3]))
d = os.path.dirname(path); sys.path.insert(0, d); os.chdir(d)
spec = importlib.util.spec_from_file_location("m_"+runner, path); m = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(m)
def one(c):
    A,B,cl=c["A"],c["B"],c["claim"]
    if runner=="Claude":
        r=m.check({"a":A,"b":B,"claim":cl.upper()}); return r["state"], r.get("reason","")
    if runner=="GPT":
        mode="exact" if all(isinstance(x,int) for p in A+B for x in p) else "approx"
        r=m.check(A,B,cl,mode=mode,tolerance=None if mode=="exact" else 1e-8); return r["verdict"], "mode=%s "%mode+str(r.get("reason",r.get("observed","")))
    if runner=="Indus":
        r=m.check({"name":c["name"],"A":A,"B":B,"claim":cl}); return r["verdict"], str(r.get("reason"))
    if runner=="Kimi":
        r=m.check(A,B,cl); return (r[0],str(r[1:])) if isinstance(r,tuple) else (r.get("verdict"),str(r))
    if runner=="Grok":
        r=m.shape_check(A,B,cl); return r[0], r[1]
    if runner=="GLM":
        class Ns: allow_scale=False; strict_chirality=False; exact=False; tol=1e-9; node_cap=200000; time_cap=30.0
        r=m.judge(dict(name=c["name"],A=A,B=B,claim=cl), m.config_from_args(Ns)); return r.get("verdict"), str(r.get("reason"))
    if runner=="Perplexity":
        r=m.check_shape(A,B,cl); return r["verdict"], str(r.get("reason"))
for c in cases:
    try: v,why=one(c)
    except Exception as e: v,why="CRASH",repr(e)[:150]
    print(json.dumps({"runner":runner,"case":c["name"],"claim":c["claim"],"verdict":v,"why":why[:160]}))
