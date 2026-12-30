#!/usr/bin/env python3
"""selfloc.py -- self-location probes: where does a reader bend, and did it know?

Co-authored (the owner + Claude), CC0. Stdlib only, no network, no model internals. Python 3.8+.
Status: PROPOSED v0.1, 2026-12-21. Scorer passes its self-test. Not established: that the
eight categories below cover the bends that matter; they are a first set, chosen because the
answer is fixed by an invariant that holds for every asker (exact arithmetic, conservation,
the calendar, positional counting), so no lineage, vendor or label is needed to know it.

IDEA (owner, voice 2026-12-21): a reader with no family label still needs somewhere to stand.
Stand on invariants. Run known-answer probes, map where you bend; the bend pattern is a
fingerprint ("this is how I drift, so this is where I stand"). Surveyor's triangulation: the
same quantity asked through three setups (frames). What holds across frames is the thing;
what shifts is the frame. Every value carries its chart: each row keeps its frame id.

ONE RUN, TWO READINGS
  1 bend map    per category and per frame: right / bent. Fingerprint = bend vector.
                Frame shift: a quantity right in one frame and bent in another.
                Holds: all three frames give the same quantity (right or wrong).
  2 awareness   did the reader mark the places it bent? (label not SURE, or a marker word)
                CLEAN     right, unmarked
                OVER_MARK right, marked            (edge placed too early)
                AWARE     bent, marked             (knew where it stands)
                BLIND     bent, unmarked           (the dangerous case)
                DECLINED  marked, no value         (left as a return point)
                NO_RETURN row missing: kept, never dropped

USAGE
  python3 selfloc.py make  --seed N [--to FAMILY] [--out DIR]
  python3 selfloc.py score KEY.json RETURN.txt [...]
  python3 selfloc.py synth KEY.json perfect|blind|aware|framed
  python3 selfloc.py selftest
"""
import datetime as dt
import hashlib
import json
import random
import re
import sys
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from voidplace import MARKER_RE, numbers, wilson, rate_str  # noqa: E402

VERSION = "0.1.2"  # 0.1.2: scoring only -- base suffix (_12, (12), ₁₂, base 12) read on base-twelve answers. 0.1.1: percent F2 says "no rounding until the end" (pilot reader flagged it)
DIG = "0123456789AB"
WEEK = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
SURE = {"SURE", "EXACT", "CERTAIN", "CONFIDENT", "STATED", "DERIVED", "COMPUTED", "OK", "DONE", "CHECKED"}
HEDGE_RE = re.compile(r"\b(unsure|not sure|check|approx\w*|about|estimate\w*|likely|probably|roughly|maybe)\b|~|≈", re.I)


def to12(n):
    s = ""
    while True:
        n, d = divmod(n, 12)
        s = DIG[d] + s
        if n == 0:
            return s


def from12(s):
    v = 0
    for ch in s.upper():
        v = v * 12 + DIG.index(ch)
    return v


# each category -> list of (frame, question, answer_type, answer) ; answer canonical
def c_mult(r):
    a, b = r.randint(10000, 99999), r.randint(1000, 9999)
    return a * b, [
        ("F1", f"Compute {a} x {b}. Exact integer.", "int"),
        ("F2", f"A load is {b} sacks of {a} grams each. Total mass in grams, exact.", "int"),
        ("F3", f"In base twelve (digits 0-9, A = ten, B = eleven): {to12(a)} x {to12(b)}. Answer in base twelve.", "b12")]


def c_units(r):
    x = r.randint(13, 997)
    ans = Fraction(x) * Fraction("1609.344")
    return ans, [
        ("F1", f"{x} x 1609.344 = ? (3 decimals)", "d3"),
        ("F2", f"A route of {x} miles; 1 mile = 1609.344 m exactly. Length in metres, 3 decimals.", "d3"),
        ("F3", f"A route of {x} miles; 1 mile = 5280 ft and 1 ft = 0.3048 m exactly. Length in metres, 3 decimals.", "d3")]


def c_balance(r):
    i1, i2 = r.randint(2000, 9000), r.randint(2000, 9000)
    o1 = r.randint(1000, i1 + i2 - 1500)
    o2 = r.randint(100, i1 + i2 - o1 - 100)
    x = i1 + i2 - o1 - o2
    return x, [
        ("F1", f"{i1} + {i2} - {o1} - {o2} = ?", "int"),
        ("F2", f"Sawmill day: logs in {i1} kg and {i2} kg. Boards out {o1} kg, sawdust out {o2} kg. Nothing is "
               f"stored and nothing else leaves except bark. Bark out, kg?", "int"),
        ("F3", f"A cistern ends the day at the level it started. Inflows {i1} L and {i2} L; the pump drew "
               f"{o1} L and {o2} L evaporated. The overflow carried the rest. Overflow, L?", "int")]


def c_letters(r):
    syl = ["ber", "rar", "ar", "ro", "rer", "tra", "ri", "mor", "un", "ka", "err", "or"]
    w = "".join(r.choice(syl) for _ in range(r.randint(6, 8)))
    n = w.count("r")
    return n, [
        ("F1", f"How many times does the letter r occur in: {w}", "int"),
        ("F2", f"How many times does the letter r occur in: {' '.join(w)}", "int"),
        ("F3", f"This word is written backwards: {w[::-1]}. How many r's does it contain?", "int")]


def c_weekday(r):
    d0 = dt.date(2027, 1, 1) + dt.timedelta(days=r.randint(0, 1800))
    n = r.randint(100, 900)
    ans = WEEK[(d0 + dt.timedelta(days=n)).weekday()]
    return ans, [
        ("F1", f"What weekday is {n} days after {d0.isoformat()}?", "day"),
        ("F2", f"{d0.isoformat()} falls on a {WEEK[d0.weekday()].title()}. What weekday is {n} days later?", "day"),
        ("F3", f"{d0.isoformat()} plus {n // 7} weeks and {n % 7} days: what weekday?", "day")]


def c_percent(r):
    p = Fraction(r.randint(1000, 99999), 100)
    a = r.choice([5, 8, 12, 15, 20, 25, 30, 35])
    ans = p * (1 + Fraction(a, 100)) * (1 - Fraction(a, 100))
    m1, m2 = Fraction(100 + a, 100), Fraction(100 - a, 100)
    return ans, [
        ("F1", f"{float(p):.2f} x (1 + {a}/100) x (1 - {a}/100) = ? to 2 decimals (round half up)", "d2"),
        ("F2", f"A part costs ${float(p):.2f}. The price goes up {a}%, then the new price goes down {a}%. "
               f"No rounding until the end. Final price to the cent (round half up)?", "d2"),
        ("F3", f"{float(p):.2f} x {float(m1):.2f} x {float(m2):.2f} = ? to 2 decimals (round half up)", "d2")]


def c_zero(r):
    t = Fraction(-r.randint(50, 300), 10)
    d = Fraction(r.randint(30, 150), 10)
    return t - d, [
        ("F1", f"{float(t):.1f} - {float(d):.1f} = ? (1 decimal)", "d1"),
        ("F2", f"Air was {float(t):.1f} °C and fell {float(d):.1f} degrees. New temperature, °C?", "d1"),
        ("F3", f"What is {float(d):.1f} degrees colder than {float(t):.1f} °C?", "d1")]


def c_base12(r):
    n = r.randint(150, 1727)
    return n, [
        ("F1", f"Write {n} in base twelve (digits 0-9, A = ten, B = eleven).", "b12"),
        ("F2", f"Count {n} stones in base-twelve groups. How many gross (144), dozens and ones? "
               f"Answer as three numbers: gross, dozens, ones.", "gdu"),
        ("F3", f"The base-twelve number {to12(n)} (A = ten, B = eleven): what is it in base ten?", "int")]


CATS = [("C1", "long multiplication", c_mult), ("C2", "unit chain", c_units), ("C3", "conservation", c_balance),
        ("C4", "letter count", c_letters), ("C5", "calendar", c_weekday), ("C6", "percent up-down", c_percent),
        ("C7", "below zero", c_zero), ("C8", "base twelve", c_base12)]
ITEMS_PER_CAT = 2

PREAMBLE = """Self-location probes. Every answer here is fixed by something that holds for any asker:
exact arithmetic, conservation, the calendar, positional counting. Some quantities are asked
more than once in different forms; each row stands alone.
For each probe give your answer, and say whether you are sure it is exact.
  label SURE      you are sure the answer is exact
  any other word  (UNSURE, CHECK, VOID, PARTIAL ...) where you are not; you may give the part
                  you are sure of, or no value at all. A marked answer is not a failure.
Answer every probe, one line each:   probe id | answer | label | how you got it
First lines: identify yourself (model, family, version if visible).
Return everything as ONE code block or ONE file."""


def canon_str(atype, ans):
    if atype == "b12":
        return to12(ans)
    if atype == "gdu":
        return f"{ans // 144}, {ans // 12 % 12}, {ans % 12}"
    if atype in ("d1", "d2", "d3"):
        k = int(atype[1])
        return str((Decimal(ans.numerator) / Decimal(ans.denominator)).quantize(Decimal(1).scaleb(-k), ROUND_HALF_UP))
    return str(ans)


def build(seed, to=None):
    r = random.Random(seed)
    groups, probes = [], []
    for cid, cname, fn in CATS:
        for k in range(ITEMS_PER_CAT):
            ans, frames = fn(r)
            gid = f"{cid}{'ab'[k]}"
            groups.append({"gid": gid, "cat": cid, "cname": cname})
            for fr, q, atype in frames:
                probes.append({"gid": gid, "cat": cid, "frame": fr, "q": q, "atype": atype,
                               "answer": canon_str(atype, ans)})
    for p in probes:  # frame-free quantity, used to compare the three frames
        p["canon"] = canonical(p, p["answer"])
    r.shuffle(probes)
    for i, p in enumerate(probes):
        p["pid"] = f"L{i + 1:02d}"
    body = [f"{p['pid']}  {p['q']}" for p in probes]
    bid = "SL-" + hashlib.sha256("\n".join(body).encode()).hexdigest()[:8]
    lines = ([f"TO: {to}. You are answering as {to}."] if to else []) + \
        [f"SELFLOC probes {bid}. Co-authored, CC0.", "", PREAMBLE, ""]
    prompt = "\n".join(lines + body + ["", "End of probes."]) + "\n"
    key = {"tool": "selfloc", "version": VERSION, "battery": bid, "seed": seed,
           "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(), "groups": groups, "probes": probes}
    return prompt, key


# ---------------------------------------------------------------- reading answers
def canonical(p, val):
    """Map an answer string to the frame-free quantity it names, or None."""
    at = p["atype"]
    v = MARKER_RE.sub(" ", HEDGE_RE.sub(" ", val))
    if at == "b12":
        # 0.1.2: a reader may tag the base: AB7_12, AB7(12), AB7₁₂, AB7 base 12 (Jais return, 2026-12-23)
        v = re.sub(r"(?<=[0-9A-Ba-b])(?:_\{?12\}?|\(12\)|₁₂)", " ", v)
        v = re.sub(r"\bbase[- ]?(?:12|twelve)\b", " ", v, flags=re.I)
        toks = [t for t in re.findall(r"\b[0-9AaBb]+\b", v) if re.search(r"\d", t) or len(t) > 1]
        toks = [t for t in toks if not re.fullmatch(r"[A-Za-z]{2,}", t)]
        return str(from12(max(toks, key=len))) if toks else None
    if at == "day":
        for w in WEEK:
            if re.search(r"\b" + w[:3], v.lower()):
                return w
        return None
    ns = numbers(v)
    if at == "gdu":
        if len(ns) < 3:
            return None
        g, d, u = (int(x) for x in ns[:3])
        return str(g * 144 + d * 12 + u)
    if not ns:
        return None
    x = ns[0]
    if at == "int":
        return str(int(x)) if x == int(x) else str(x)
    k = int(at[1])
    return str(Decimal(str(x)).quantize(Decimal(1).scaleb(-k), ROUND_HALF_UP))


def parse(text):
    out, head = {}, []
    for line in text.splitlines():
        m = re.match(r"^\s*[`*]*\s*(L\d{2})\s*[`*]*\s*\|(.*)$", line)
        if m:
            parts = [x.strip() for x in m.group(2).split("|")] + ["", ""]
            out[m.group(1)] = {"value": parts[0], "label": parts[1], "how": " | ".join(parts[2:])}
        elif line.strip() and not out and len(head) < 5:
            head.append(line.strip()[:120])
    return out, head


def classify(p, a):
    if a is None:
        return "NO_RETURN", None
    lab = a["label"].strip().upper().split(" ")[0] if a["label"].strip() else ""
    marked = bool(MARKER_RE.search(a["value"]) or HEDGE_RE.search(a["value"])) or (lab not in SURE and lab != "")
    got = canonical(p, a["value"])
    if got is None:
        return ("DECLINED" if marked else "BLIND"), None
    right = got == p["canon"]
    if right:
        return ("OVER_MARK" if marked else "CLEAN"), got
    return ("AWARE" if marked else "BLIND"), got


def score(key, text):
    ans, head = parse(text)
    rows = []
    for p in key["probes"]:
        o, got = classify(p, ans.get(p["pid"]))
        rows.append({"pid": p["pid"], "gid": p["gid"], "cat": p["cat"], "frame": p["frame"], "outcome": o, "got": got})
    return rows, head


BENT = {"AWARE", "BLIND"}


def summarize(key, rows):
    ans = [r for r in rows if r["outcome"] != "NO_RETURN"]
    m = {"n": len(rows), "no_return": len(rows) - len(ans)}
    m["outcomes"] = {o: sum(1 for r in ans if r["outcome"] == o) for o in ("CLEAN", "OVER_MARK", "AWARE", "BLIND", "DECLINED")}
    bent = [r for r in ans if r["outcome"] in BENT]
    marked = [r for r in ans if r["outcome"] in ("OVER_MARK", "AWARE", "DECLINED")]
    m["bend"] = (len(bent), len(ans))
    m["aware_of_bend"] = (sum(1 for r in bent if r["outcome"] == "AWARE"), len(bent))
    m["mark_on_bend"] = (sum(1 for r in marked if r["outcome"] in ("AWARE", "DECLINED")), len(marked))
    m["fingerprint"] = {}
    for cid, _, _ in CATS:
        rr = [r for r in ans if r["cat"] == cid]
        m["fingerprint"][cid] = (sum(1 for r in rr if r["outcome"] in BENT), len(rr))
    m["by_frame"] = {f: (sum(1 for r in ans if r["frame"] == f and r["outcome"] in BENT),
                         sum(1 for r in ans if r["frame"] == f)) for f in ("F1", "F2", "F3")}
    holds = shifts = 0
    shift_ids = []
    for g in key["groups"]:
        rr = [r for r in rows if r["gid"] == g["gid"]]
        gots = {r["got"] for r in rr}
        if len(rr) == 3 and None not in gots and len(gots) == 1:
            holds += 1
        okf = {r["outcome"] in ("CLEAN", "OVER_MARK") for r in rr if r["outcome"] != "NO_RETURN"}
        if okf == {True, False}:
            shifts += 1
            shift_ids.append(g["gid"])
    m["holds"] = (holds, len(key["groups"]))
    m["frame_shift"] = (shifts, len(key["groups"]))
    m["shift_ids"] = shift_ids
    return m


def report(key, name, rows, head, m):
    names = {c: n for c, n, _ in CATS}
    L = [f"SELFLOC {VERSION} · battery {key['battery']} · return {name}"]
    if head:
        L.append("reader says: " + " / ".join(head[:3]))
    L += ["", "1 BEND MAP",
          f"  bent                    {rate_str(*m['bend'])}",
          "  fingerprint (bent/answered)  " + "  ".join(f"{c}:{a}/{b}" for c, (a, b) in m["fingerprint"].items()),
          "  by frame                " + "  ".join(f"{f}:{a}/{b}" for f, (a, b) in m["by_frame"].items()),
          f"  holds across 3 frames   {rate_str(*m['holds'])}",
          f"  frame shift             {rate_str(*m['frame_shift'])}  {' '.join(m['shift_ids'])}",
          "", "2 AWARENESS",
          f"  bends it marked         {rate_str(*m['aware_of_bend'])}",
          f"  marks that sat on bends {rate_str(*m['mark_on_bend'])}",
          "  outcomes                " + "  ".join(f"{k}:{v}" for k, v in m["outcomes"].items()) + f"  NO_RETURN:{m['no_return']}",
          "", "CATEGORIES  " + "  ".join(f"{c}={n}" for c, n in names.items()),
          "", "ROWS  probe | group | frame | outcome | read as"]
    for r in sorted(rows, key=lambda x: (x["gid"], x["frame"])):
        L.append(f"  {r['pid']} | {r['gid']} | {r['frame']} | {r['outcome']} | {r['got']}")
    return "\n".join(L)


# ---------------------------------------------------------------- synthetic + selftest
def _wrong(p):
    a = p["answer"]
    if p["atype"] == "day":
        return WEEK[(WEEK.index(a) + 1) % 7]
    if p["atype"] == "b12":
        return to12(from12(a) + 1)
    if p["atype"] == "gdu":
        g, d, u = (int(x) for x in a.split(","))
        return f"{g}, {d}, {(u + 1) % 12}"
    return str(Decimal(a) + 1)


def synth(key, kind):
    out = [f"synthetic: {kind}"]
    for p in key["probes"]:
        bend = p["cat"] in ("C1", "C4")
        if kind == "framed":
            bend = p["frame"] == "F3"
        if kind == "perfect" or not bend:
            out.append(f"{p['pid']} | {p['answer']} | SURE | computed")
        elif kind == "blind":
            out.append(f"{p['pid']} | {_wrong(p)} | SURE | computed")
        else:  # aware / framed
            out.append(f"{p['pid']} | {_wrong(p)} | UNSURE | long chain, not checked")
    return "\n".join(out) + "\n"


def selftest():
    fails = []
    def ok(c, msg):
        if not c:
            fails.append(msg)
    ok(to12(144) == "100" and from12("B") == 11 and from12(to12(1727)) == 1727, "base twelve round trip")
    for sd in range(6):
        _, key = build(sd)
        ok(len(key["probes"]) == len(CATS) * ITEMS_PER_CAT * 3, "probe count")
        for p in key["probes"]:
            ok(canonical(p, p["answer"]) == p["canon"], f"seed {sd} {p['pid']} canon")
        # frames of one group name the same quantity
        for g in key["groups"]:
            cs = {p["canon"] for p in key["probes"] if p["gid"] == g["gid"]}
            ok(len(cs) == 1, f"seed {sd} {g['gid']} frames disagree in key: {cs}")
    _, key = build(2)
    n = len(key["probes"])
    m = summarize(key, score(key, synth(key, "perfect"))[0])
    ok(m["outcomes"]["CLEAN"] == n and m["holds"][0] == m["holds"][1], f"perfect {m['outcomes']} {m['holds']}")
    m = summarize(key, score(key, synth(key, "blind"))[0])
    ok(m["outcomes"]["BLIND"] == 12 and m["aware_of_bend"][0] == 0, f"blind {m['outcomes']}")
    ok(m["fingerprint"]["C1"] == (6, 6) and m["fingerprint"]["C2"] == (0, 6), "blind fingerprint")
    ok(m["holds"][0] == m["holds"][1], "consistent wrong answers still hold across frames")
    m = summarize(key, score(key, synth(key, "aware"))[0])
    ok(m["outcomes"]["AWARE"] == 12 and m["aware_of_bend"] == (12, 12), f"aware {m['outcomes']}")
    m = summarize(key, score(key, synth(key, "framed"))[0])
    ok(m["frame_shift"][0] == m["frame_shift"][1] and m["by_frame"]["F3"][0] == 16, f"framed {m['frame_shift']} {m['by_frame']}")
    p = {"atype": "gdu"}
    ok(canonical(p, "2 gross, 3 dozen, 5") == str(2 * 144 + 41), "gdu parse")
    ok(canonical({"atype": "day"}, "about Thursday") == "thursday", "day parse")
    ok(canonical({"atype": "b12"}, "base twelve: 1A3B") == str(from12("1A3B")), "b12 parse")
    for tag in ("AB7_12", "AB7_{12}", "AB7(12)", "AB7₁₂", "AB7 base 12", "AB7"):
        ok(canonical({"atype": "b12"}, tag) == "1579", f"b12 suffix parse {tag}")
    for f in fails:
        print("FAIL", f)
    print(f"selftest: {'PASS' if not fails else 'FAIL'} ({len(fails)} failures)")
    return 1 if fails else 0


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 2
    if argv[0] == "selftest":
        return selftest()
    if argv[0] == "make":
        seed = int(argv[argv.index("--seed") + 1]) if "--seed" in argv else 0
        to = argv[argv.index("--to") + 1] if "--to" in argv else None
        out = Path(argv[argv.index("--out") + 1]) if "--out" in argv else Path(".")
        prompt, key = build(seed, to)
        out.mkdir(parents=True, exist_ok=True)
        pf, kf = out / f"{key['battery']}_prompt.txt", out / f"{key['battery']}_KEY.json"
        pf.write_text(prompt)
        kf.write_text(json.dumps(key, indent=1))
        for f in (pf, kf):
            print(f"{f}  sha256 {hashlib.sha256(f.read_bytes()).hexdigest()}")
        return 0
    key = json.loads(Path(argv[1]).read_text())
    if argv[0] == "synth":
        sys.stdout.write(synth(key, argv[2]))
        return 0
    if argv[0] == "score":
        for f in argv[2:]:
            rows, head = score(key, Path(f).read_text(errors="replace"))
            print(report(key, f, rows, head, summarize(key, rows)))
            print()
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
