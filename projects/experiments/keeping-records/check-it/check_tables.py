#!/usr/bin/env python3
"""Makes tables 2 and 3 of the page again, from nothing but the programs in this folder. Python 3 stdlib, no network, calls no model.
python3 check_tables.py 2        table 2, Indus's places. For Claude's: python3 feeds_places.py selftest
python3 check_tables.py 3        table 3: makes the same 20 places, runs Gemini's and Qwen's programs on all 80 pages, and our solvers on the 60 with notes
Runs both programs and the functions they write. We read them first: no files, no network. Still, a throwaway machine is a good idea"""
import sys, os, json, hashlib, subprocess, importlib.util
from statistics import mean
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import feeds_places as F, indus_maker2_v3 as I
sp = importlib.util.spec_from_file_location("ci", os.path.join(H, "ceiling_indus-v3.py")); C = importlib.util.module_from_spec(sp); sp.loader.exec_module(C)

def table2():
    for kind in ("rare", "busy"):
        path = os.path.join(H, f"_places_{kind}.txt")
        with open(path, "w") as f:
            for s in range(1, 31): f.write(json.dumps(I.build_place(str(s), kind)) + "\n")
        print(subprocess.run([sys.executable, os.path.join(H, "ceiling_indus-v3.py"), path], capture_output=True, text=True).stdout); os.remove(path)

def places():                                   # the first ten that get in from each maker, seeds from 900001 on
    for maker in ("claude", "indus"):
        n, s = 0, 900001
        while n < 10:
            own = F.make(s, "rare") if maker == "claude" else None
            j = json.loads(json.dumps(F.dump(own, s) if own else I.build_place(str(s), "rare"))); m = F.load(j, s); s += 1
            if not isinstance(m, str): n += 1; yield maker, own, j, m

def table3():
    R, pages, wrote = {}, [], dict(Gemini=0, Qwen=0)
    put = lambda who, a, m, f: R.setdefault((who, a), []).append(F.weigh(m, "still", {k: [f(c) == F.truth(m["place"], c) for c in cs] for k, cs in m["new"]["still"].items()}))
    for maker, own, j, m in places():
        for a in "BCDS":
            t = F.prompt(m, a); pages.append(t)
            for who, mark in (("Gemini", "    if "), ("Qwen", "    s = ")):      # each writes a rule in its own way. Without one, both give back the bare start rule
                x = subprocess.run([sys.executable, "-I", os.path.join(H, f"reader_{who}_v1.py")], input=t, capture_output=True, text=True, timeout=20).stdout
                wrote[who] += a != "B" and mark in x; R.setdefault((who + "'s program, all 20", a), []).append(F.score(m, x))
            if a == "B": continue
            if own: s = F.solve(own["place"], m[a]); put("our solver, Claude's 10", a, m, lambda c: F.truth(s, c))
            else:
                put("our solver, Indus's 10, plain", a, m, C.solve(j, m[a])); put("our solver, Indus's 10, one step further", a, m, C.solve(j, m[a], None, True))
    h = hashlib.sha256("\x00".join(pages).encode()).hexdigest()
    print("80 pages, sha256", h, "the same pages as on the day" if h == "31bc87f894199eb88e4ac6de4c18c36ccb8125954f476e3cc078afde1175e2ef" else "NOT THE SAME PAGES")
    for who in wrote: print(who + "'s program wrote a rule on", wrote[who], "of 60 pages with notes")
    for (who, a), v in sorted(R.items()):
        print(f"{who:42} {dict(B='no notes', C='mostly failures', D='blind draw', S='even spread')[a]:16} places {len(v)}   old mistakes fixed {mean(x['OLD_MISS'] for x in v):.0f}   what worked kept {mean(x['KEPT'] for x in v):.0f}")

if __name__ == "__main__": {"2": table2, "3": table3}[sys.argv[1]]()
