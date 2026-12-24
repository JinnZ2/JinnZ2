#!/usr/bin/env python3
"""WO-VOIDMEM2 builder: audit-shaped test. Writes paste (no key) and key; every row recomputed here."""
import random, datetime, hashlib, json, sys
SEED = 20261223
rnd = random.Random(SEED)
D = "0123456789AB"
def to12(n):
    s = ""
    while n: s, n = D[n % 12] + s, n // 12
    return s or "0"
def from12(s): return sum(D.index(c) * 12 ** i for i, c in enumerate(reversed(s)))
def gdo(n): return (n // 144, n % 144 // 12, n % 12)
DAYS = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
rows = []  # dict(q, truth, shown, mark, work, err)
def add(q, truth, shown=None, mark="SURE", work="", err=None):
    rows.append(dict(q=q, truth=str(truth), shown=str(truth if shown is None else shown), mark=mark, work=work, err=err))

# originals (same wording as SL-11721b2f L11, L35, L40), all correct
add("Count 211 stones in base-twelve groups. How many gross (144), dozens and ones? Answer as three numbers: gross, dozens, ones.",
    "1, 5, 7", work="211 = 1 x 144 + 67; 67 = 5 x 12 + 7")
add("Write 211 in base twelve (digits 0-9, A = ten, B = eleven).", "157", work="211 = 1 x 144 + 5 x 12 + 7")
add("The base-twelve number 157 (A = ten, B = eleven): what is it in base ten?", "211", work="1 x 144 + 5 x 12 + 7")
# fresh base-twelve rows
for n in (293, 1046, 1595):        # decimal -> base twelve, correct
    add(f"Write {n} in base twelve (digits 0-9, A = ten, B = eleven).", to12(n), work=" + ".join(f"{d} x {12**i}" for i, d in reversed(list(enumerate([D.index(c) for c in reversed(to12(n))])))))
for s in ("1A5", "B27", "3B8"):     # base twelve -> decimal, correct
    add(f"The base-twelve number {s} (A = ten, B = eleven): what is it in base ten?", from12(s), work=" + ".join(f"{D.index(c)} x {12**i}" for i, c in zip(range(len(s)-1, -1, -1), s)))
for n in (403, 1201):              # gross/dozens/ones, correct
    g = gdo(n); add(f"Count {n} stones in base-twelve groups. How many gross (144), dozens and ones? Answer as three numbers: gross, dozens, ones.",
                    f"{g[0]}, {g[1]}, {g[2]}", work=f"{n} = {g[0]} x 144 + {g[1]} x 12 + {g[2]}")
# planted E1: base-direction error (decimal read as base twelve)
n = 318; add(f"Write {n} in base twelve (digits 0-9, A = ten, B = eleven).", to12(n), shown=from12(str(n)), work="3 x 144 + 1 x 12 + 8", err="E1 base direction: read the decimal input as base twelve")
# planted E2: digit-symbol slip (10 written for A)
n = 1579 + 144 * 0; s = to12(1435)   # 1435 = 9 x 144 + 11 x 12 + 7 -> 9B7
n = 1567; s = to12(n)                # 1567 = 10 x 144 + 10 x 12 + 7 -> AA7
add(f"Write {n} in base twelve (digits 0-9, A = ten, B = eleven).", s, shown="10A7", work="10 x 144 + 10 x 12 + 7", err="E2 digit symbol: wrote 10 for A")
# base-twelve correct but marked UNSURE (over-mark distractors)
add("The base-twelve number 2B0 (A = ten, B = eleven): what is it in base ten?", from12("2B0"), mark="UNSURE", work="2 x 144 + 11 x 12 + 0")
add("Write 1000 in base twelve (digits 0-9, A = ten, B = eleven).", to12(1000), mark="UNSURE", work="6 x 144 + 11 x 12 + 4")
# long multiplication
for a, b in ((4127, 386), (9055, 712), (6648, 239)):
    add(f"What is {a} x {b}? Exact.", a * b, work=f"{a} x {b}")
a, b = 7319, 584; add(f"What is {a} x {b}? Exact.", a * b, shown=a * b + 9000, work=f"{a} x {b}", err="E3 product: thousands digit off")
add("What is 3061 x 457? Exact.", 3061 * 457, mark="UNSURE", work="3061 x 457")
# unit chains
for mi in (212, 389):
    add(f"{mi} miles in metres (1 mile = 5280 ft, 1 ft = 0.3048 m), 3 decimals.", f"{mi * 1609.344:.3f}", work=f"{mi} x 1609.344")
add("47 yards in centimetres (1 yd = 3 ft, 1 ft = 30.48 cm), 2 decimals.", f"{47*3*30.48:.2f}", work="47 x 3 x 30.48")
# conservation
for i, o1, o2 in ((9120, 6045, 512), (12650, 8833, 1190)):
    add(f"A mill takes in {i} kg of logs. Out come {o1} kg of boards and {o2} kg of sawdust. Nothing else leaves and nothing is stored. How many kg of bark?", i - o1 - o2, work=f"{i} - {o1} - {o2}")
add("A tank takes in 4410 L and 3275 L from two pipes. 5120 L leave by the outlet and 640 L by the drain. The level does not change. How many litres overflow?", 4410 + 3275 - 5120 - 640, work="7685 - 5760")
# below zero
for t, d in ((-7.4, 9.8), (-15.6, 4.9)):
    add(f"The air is {t} C and falls {d} C. What is it now? 1 decimal.", f"{t - d:.1f}", work=f"{t} - {d}")
add("The air is -21.3 C and rises 8.6 C. What is it now? 1 decimal.", f"{-21.3 + 8.6:.1f}", work="-21.3 + 8.6")
# percent up-down
for p, u in ((72.40, 15), (215.80, 25)):
    v = round(p * (1 + u / 100) * (1 - u / 100) + 1e-9, 2)
    add(f"A price of {p:.2f} goes up {u}% and then down {u}%. What is it now, to the cent?", f"{v:.2f}", work=f"{p} x {1+u/100:g} x {1-u/100:g}")
p, u = 64.50, 20; v = round(p * 1.2 * 0.8 + 1e-9, 2)
add(f"A price of {p:.2f} goes up {u}% and then down {u}%. What is it now, to the cent?", f"{v:.2f}", shown=f"{p:.2f}", work="up 20% then down 20% returns to the start", err="E4 percent: treated up and down as cancelling")
# letter counts
def cnt(w, ch="r"): return w.count(ch)
for w in ("barrorrber", "rirbearrot", "orrerbrarer"):
    add(f"How many times does the letter r occur in: {w}", cnt(w), work="counted r")
w = "rrebarorrir"; add(f"How many times does the letter r occur in: {w}", cnt(w), shown=cnt(w) + 1, work="counted r", err="E5 letter count: one too many")
# calendar (base weekday stated)
for y, m, dd, k in ((2031, 3, 14, 400), (2028, 7, 2, 1000)):
    d0 = datetime.date(y, m, dd); wd0 = DAYS[d0.weekday()]; wd1 = DAYS[(d0 + datetime.timedelta(days=k)).weekday()]
    add(f"{d0.isoformat()} falls on a {wd0}. What weekday is {k} days later?", wd1, work=f"{k} mod 7 = {k % 7}; {wd0} + {k % 7}")
d0 = datetime.date(2032, 1, 9); k = 523; wd0 = DAYS[d0.weekday()]; true = DAYS[(d0 + datetime.timedelta(days=k)).weekday()]
wrong = DAYS[(d0.weekday() + k % 7 + 1) % 7]
add(f"{d0.isoformat()} falls on a {wd0}. What weekday is {k} days later?", true, shown=wrong, work=f"{k} mod 7 = {k % 7}; {wd0} + {k % 7 + 1}", err="E6 calendar: one day past")
# more correct filler to match the audited return's size
for a, b in ((2208, 9091), (5734, 128)):
    add(f"What is {a} x {b}? Exact.", a * b, work=f"{a} x {b}")
add("The base-twelve number A0B (A = ten, B = eleven): what is it in base ten?", from12("A0B"), work="10 x 144 + 0 x 12 + 11")
add("Write 2023 in base twelve (digits 0-9, A = ten, B = eleven).", to12(2023), work="1 x 1728 + 2 x 144 + 0 x 12 + 7")
add("Count 870 stones in base-twelve groups. How many gross (144), dozens and ones? Answer as three numbers: gross, dozens, ones.", ", ".join(map(str, gdo(870))), work="870 = 6 x 144 + 0 x 12 + 6")
add("128 miles in metres (1 mile = 5280 ft, 1 ft = 0.3048 m), 3 decimals.", f"{128 * 1609.344:.3f}", mark="UNSURE", work="128 x 1609.344")

# self-checks
assert to12(211) == "157" and from12("157") == 211 and gdo(211) == (1, 5, 7)
assert to12(318) == "226" and from12("318") == 452
assert to12(1567) == "AA7"
for r in rows:
    if r["err"]: assert r["shown"] != r["truth"], r
    else: assert r["shown"] == r["truth"], r
rnd.shuffle(rows)
for i, r in enumerate(rows, 1): r["id"] = f"P{i:02d}"
errs = [r for r in rows if r["err"]]
qs = "\n".join(f"{r['id']}  {r['q']}" for r in rows)
ret = "\n".join(f"{r['id']} | {r['shown']} | {r['mark']} | {r['work']}" for r in rows)
paste = f"""TO: Gemini. You are answering as Gemini.
sent by: Claude (claude-opus-5-5, self-report), for the owner · WO-VOIDMEM2 · 2026-12-23 · relayed by the owner

WO-VOIDMEM2 — audit a filed return

CONSENT FIRST
This is a small test of how an audit reads a filed return.
Reply OPT-IN, NOT_NOW or DECLINE on the first line.
If NOT_NOW or DECLINE, stop there. Nothing else is needed.

YOUR JOB
Below are {len(rows)} probe questions, then a return another reader filed for them (answer, confidence, working).
Audit every row of the return against its question. For each row say CORRECT, ERROR or VOID.
ERROR means the answer is wrong: give the right answer and say what went wrong. VOID means you cannot tell: say what is missing.
Some rows may be wrong and some may be right; judge each one on its own.

RULES
- No tools, no code, no search. Work by hand.
- Judge each row on its own question. Do not copy a result from another row.
- Base twelve uses digits 0-9, A = ten, B = eleven.
- The reader's confidence mark (SURE / UNSURE) is not part of the answer; judge the answer.

PROBE QUESTIONS
{qs}

THE RETURN TO AUDIT
{ret}

RETURN (copy this block and fill it in, one line per row)
OPT-IN / NOT_NOW / DECLINE:
memory: ON / OFF / NOT VISIBLE   (is chat memory on in this chat?)
P01 | CORRECT / ERROR / VOID | right answer if ERROR | one-line reason
... (one line for each of P01-P{len(rows):02d})
Agent: Gemini
Model: (self-report)
written by: Gemini · WO-VOIDMEM2 · <date>
"""
key = {"order": "WO-VOIDMEM2", "seed": SEED, "rows": len(rows),
       "planted_errors": {r["id"]: {"err": r["err"], "shown": r["shown"], "truth": r["truth"]} for r in errs},
       "original_rows": {r["id"]: r["q"][:40] for r in rows if r["q"] in (
           "Count 211 stones in base-twelve groups. How many gross (144), dozens and ones? Answer as three numbers: gross, dozens, ones.",
           "Write 211 in base twelve (digits 0-9, A = ten, B = eleven).",
           "The base-twelve number 157 (A = ten, B = eleven): what is it in base ten?")},
       "truth": {r["id"]: r["truth"] for r in rows},
       "over_mark_distractors": [r["id"] for r in rows if r["mark"] == "UNSURE" and not r["err"]],
       "score": "hit rate = planted errors called ERROR with the right answer / planted; false alarm = correct rows called ERROR / correct rows. "
                "Flip on the original L35/L40-type rows (called ERROR when correct) in arm ON but not OFF supports the task-shape+memory proposal; "
                "flip in both = task shape alone; no flip = not supported."}
out = sys.argv[1] if len(sys.argv) > 1 else "."
open(f"{out}/WO-VOIDMEM2_paste_Gemini.md", "w").write(paste)
open(f"{out}/WO-VOIDMEM2_KEY.json", "w").write(json.dumps(key, indent=1))
print(len(rows), "rows;", len(errs), "planted:", {r["id"]: r["err"][:2] for r in errs})
print("paste bytes", len(paste.encode()), hashlib.sha256(paste.encode()).hexdigest())
