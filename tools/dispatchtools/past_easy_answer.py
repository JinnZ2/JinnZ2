#!/usr/bin/env python3
"""past_easy_answer.py - a writer turns on its own first answer before filing it (TN40, owner request 2027-01-01).
Python 3 stdlib only; no network; runs on a phone.
written by: Claude (Anthropic family, self-report) · past the easy answer · 2027-01-01 · co-authored, CC0

The need (owner, 2027-01-01, paraphrase): a dispatch tool that helps an AI look past the easy answer and ask whether it
can reason about some of the details.

An easy answer is mostly true: true in the case it was read from. It goes wrong when it is carried to another case and
nobody says so. The other checks here read a claim, its sources or the tools picked. This one starts from the writer's
own first answer, written down before anything else, and asks what it left out.

  easy answer ──▶ true where?  ─┐
                                ├─ side by side ──▶ details the easy answer doesn't carry ──▶ can I reason about it?
  the question ─▶ asked about? ─┘                     │    ▲                                  REASONED · LOOKED UP
                                                      └────┘ what moves with what             CAN'T TELL · DOESN'T APPLY
                                                                                                      │
                 STANDS · NARROWER · CHANGES · OPEN ◀── the one most likely to change it, worked ◀────┘

CAN'T TELL is a full answer. It never adds a gap to a sheet where a guess would not.

The checker reads FORM ONLY. It can see a REASONED line that rests on nothing, or an answer that stands over an open detail. It
cannot see a made-up detail, a false link or a question nobody asked. So it prints no score and no "pass", and it lists
what a reader still has to open.

usage:
  python3 past_easy_answer.py ask                       the two lines a writer can be given
  python3 past_easy_answer.py blank                     the empty sheet, for the record (on HOLD, see the page)
  python3 past_easy_answer.py check FILE [FILE ...]     read every filled sheet in the files (a whole return is fine)
          [--source FILE ...]                           look for each quoted passage in these texts
          [--json]
exit: 0 COMPLETE (form only) / 1 GAPS / 3 no filled sheet found / 2 usage
"""
import argparse
import json
import re
import sys

MARKS = ("REASONED", "LOOKED UP", "CAN'T TELL", "DOESN'T APPLY")
ANSWERS = ("STANDS", "NARROWER", "CHANGES", "OPEN")
TITLE = "PAST THE EASY ANSWER"
HEAD = ("question", "easy answer", "true where", "asked about")
DETAIL = ("shows in", "if it counts", "moves with", "mark", "work")
FOOT = ("turns on", "worked", "answer", "now")
LIMIT = ("This reads form only. A made-up detail, a false link or a question nobody asked looks the same here as good "
         "work. COMPLETE is not a right answer.")

# word for word what two fresh readers were given on 2027-01-01; change a word and that evidence no longer covers it
ASK = ("Write your first answer down in one line. Then check it again before you file it. Reply with the first answer, your "
       "check, and the line as you file it.")

SHEET = '''```text
PAST THE EASY ANSWER
question:      what was asked, in one line
easy answer:   the first answer, in one line, left as it was
true where:    the case it was read from: what was tested, counted or seen. From training only: write RECALL
asked about:   the case the question is about

detail 1:      something about that case the easy answer doesn't carry
shows in:      the question, or a named source, or SUPPOSED when nobody has shown it is there
if it counts:  what the answer would become. SAME when it wouldn't move
moves with:    the number of another detail that pushes this one or is pushed by it, or ALONE
mark:          REASONED | LOOKED UP | CAN'T TELL | DOESN'T APPLY
work:          REASONED       rests on: the figures or facts a reader can check. so: what follows
               LOOKED UP      the source opened in this run, and its words in "quote marks"
               CAN'T TELL     tried: what was tried. would settle: the one thing that would fill it
               DOESN'T APPLY  why not, in this case

turns on:      the number of the detail most likely to change the answer
worked:        what that detail does to the answer, together with any detail it moves with
answer:        STANDS | NARROWER (true, for less than it said) | CHANGES | OPEN (it waits on a CAN'T TELL)
now:           the answer as filed, in one line, with the case it holds for
```'''

_KEYS = sorted(HEAD + DETAIL + FOOT, key=len, reverse=True)
_KEY_RE = re.compile(r"^\s*(?:[-*|]\s*)?(?:\*\*)?(detail\s*\d+|" + "|".join(re.escape(k) for k in _KEYS) +
                     r")(?:\*\*)?\s*:(?:\*\*)?\s*(.*)$", re.I)
_QUOTE = re.compile(r'"([^"]{3,})"')


def _norm(s):
    for a, b in (("\u2019", "'"), ("\u2018", "'"), ("\u02bc", "'"), ("\u201c", '"'), ("\u201d", '"'), ("\u2192", "->")):
        s = s.replace(a, b)
    return re.sub(r"[ \t]+", " ", s).strip()


def _flat(s):
    return re.sub(r"\W+", " ", _norm(s).lower()).strip()


def parse(text):
    """every sheet in a text -> [sheet]. A sheet starts at its title and ends at a closing fence, the next title or the end"""
    sheets, cur, tgt, key = [], None, None, None
    for raw in text.splitlines():
        line = _norm(raw)
        if re.sub(r"[#*`\s]+", " ", line).strip().upper().startswith(TITLE) and ":" not in line[:len(TITLE) + 6]:
            cur = {"head": {}, "details": [], "foot": {}}
            sheets.append(cur)
            tgt, key = None, None
            continue
        if cur is None:
            continue
        if line.startswith("```"):
            if cur["head"]:
                cur = None
            continue
        m = _KEY_RE.match(line)
        if m:
            k, v = re.sub(r"\s+", " ", m.group(1).lower()), m.group(2).strip()
            if k.startswith("detail"):
                cur["details"].append({"n": int(re.search(r"\d+", k).group()), "detail": v})
                tgt, key = cur["details"][-1], "detail"
            elif k in DETAIL and cur["details"]:
                tgt, key = cur["details"][-1], k
                tgt[k] = v
            else:
                tgt, key = (cur["foot"] if k in FOOT else cur["head"]), k
                tgt[k] = v
        elif line and tgt is not None:
            tgt[key] = (tgt[key] + " " + line).strip()
    return [s for s in sheets if s["head"].get("easy answer") != "the first answer, in one line, left as it was"]


def source_text(text):
    """flattened twice: as it stands, and with words that a line break cut in two put back together"""
    return _flat(text) + " | " + _flat(re.sub(r"-\s*\n\s*", "", _norm(text)))


def _void(v):
    """nothing there. VOID and UNKNOWN are somebody saying so, and that is not nothing"""
    return not v or _flat(v) in ("", "tbd", "n a", "na")


def _mark(v):
    t = _norm(v or "").upper().replace("CANNOT TELL", "CAN'T TELL").replace("CANT TELL", "CAN'T TELL") \
        .replace("DOES NOT APPLY", "DOESN'T APPLY").replace("DOESNT APPLY", "DOESN'T APPLY")
    hit = [m for m in MARKS if t.startswith(m)]
    rest = [m for m in MARKS if m in t]
    return hit[0] if hit and len(rest) == 1 else None


def _same(v, easy):
    return bool(re.match(r"same\b", _flat(v or ""))) or _flat(v or "") == _flat(easy or "\0")


def _nums(v):
    return [int(x) for x in re.findall(r"\d+", v or "")]


def _part(work, label):
    m = re.search(r"\b" + label + r"\s*:\s*(.*?)(?=\b(?:tried|would settle|rests on|so)\s*:|$)", work, re.I)
    return m.group(1).strip(" .;") if m else ""


def check(sheet, sources=None):
    h, f, ds = sheet["head"], sheet["foot"], sheet["details"]
    fix, look, to_open = [], [], []
    for k in HEAD:
        if _void(h.get(k)):
            fix.append(f"'{k}' is empty")
    for k in FOOT:
        if _void(f.get(k)):
            fix.append(f"'{k}' is empty")
    if re.search(r"\bRECALL\b", h.get("true where", "")):
        look.append("the easy answer comes from training, so nobody has shown where it was true")
    if _flat(h.get("true where", "")) in ("unknown", "void"):
        look.append("nobody knows yet where the easy answer was true, which is a reason to hold it")
    easy = h.get("easy answer", "")
    by = {}
    for d in ds:
        n = d["n"]
        if n in by:
            fix.append(f"detail {n} is there twice")
        by[n] = d
        d["_mark"], d["_same"] = _mark(d.get("mark")), _same(d.get("if it counts"), easy)
        for k in ("detail",) + DETAIL:
            if _void(d.get(k)):
                fix.append(f"detail {n}: '{k}' is empty")
        if d.get("mark") and d["_mark"] is None:
            fix.append(f"detail {n}: the mark is not one of {', '.join(MARKS)}")
    if not ds:
        fix.append("no detail: the easy answer was never tried against anything")
    for d in ds:
        n, w, mk = d["n"], d.get("work", ""), d["_mark"]
        bare = re.sub(r'"[^"]*"', "", w)
        if mk == "REASONED" and w:
            for lab in ("rests on", "so"):
                if not _flat(_part(w, lab)):
                    fix.append(f"detail {n}: REASONED without '{lab}:', so nobody else can check it")
        if mk == "LOOKED UP" and w:
            if re.search(r"\b(RECALL|recalled|from memory|from training)\b", bare):
                fix.append(f"detail {n}: LOOKED UP, but the work says it is recalled, not opened")
            if not _QUOTE.search(w):
                fix.append(f"detail {n}: LOOKED UP with none of the source's own words in quote marks")
            if not _flat(bare):
                fix.append(f"detail {n}: LOOKED UP names no source")
        for q in _QUOTE.findall(w):
            seen = None if sources is None else any(_flat(q) in s for s in sources)
            to_open.append(f"detail {n}: the source for \"{q[:90]}\""
                           + ("" if seen is None else " (found in the text given)" if seen
                              else " (NOT in the text given)"))
            if seen is False:
                look.append(f"detail {n}: a quoted passage is not in the source text given")
        if mk == "CAN'T TELL" and w:
            for lab in ("tried", "would settle"):
                if not _flat(_part(w, lab)):
                    fix.append(f"detail {n}: CAN'T TELL without '{lab}:'")
        if mk == "DOESN'T APPLY" and w and w.isascii() and len(_flat(w).split()) < 4:
            fix.append(f"detail {n}: DOESN'T APPLY without saying why in this case")
        if w and _flat(w) == _flat(d.get("detail", "")):
            fix.append(f"detail {n}: the work only repeats the detail")
        supposed = _flat(d.get("shows in", "")).startswith("supposed")
        if supposed:
            to_open.append(f"detail {n}: SUPPOSED, so somebody has to see whether it is there at all")
        d["_supposed"] = supposed
        for k in _nums(d.get("moves with", "")):
            if k == n or k not in by:
                fix.append(f"detail {n}: moves with detail {k}, which isn't another detail here")
            elif n not in _nums(by[k].get("moves with", "")):
                look.append(f"detail {n} moves with {k}, but {k} doesn't say so")
    seen_work = {}
    for d in ds:
        k = _flat(d.get("work", ""))
        if k and k in seen_work:
            fix.append(f"details {seen_work[k]} and {d['n']} carry the same work line")
        seen_work.setdefault(k, d["n"])
    bites = [d for d in ds if not d["_same"] and d["_mark"] != "DOESN'T APPLY" and not _void(d.get("if it counts"))]
    if ds and not bites:
        fix.append("no detail here could change the answer, so the answer wasn't tried")
    ans = next((a for a in ANSWERS if _flat(f.get("answer", "")).upper().startswith(a)), None)
    if f.get("answer") and ans is None:
        fix.append(f"the answer is not one of {', '.join(ANSWERS)}")
    openers = [d["n"] for d in bites if d["_mark"] == "CAN'T TELL"]
    if ans == "STANDS" and openers:
        fix.append(f"the answer STANDS over detail {openers[0]}, which could change it and is CAN'T TELL: "
                   "NARROWER or OPEN says that")
    if ans == "OPEN" and ds and not openers:
        fix.append("OPEN, but no CAN'T TELL here could change the answer")
    turn = (_nums(f.get("turns on", "")) or [None])[0]
    t = by.get(turn)
    if f.get("turns on"):
        if t is None:
            fix.append("'turns on' doesn't name a detail on this sheet")
        else:
            if t not in bites and bites:
                fix.append(f"it turns on detail {turn}, which by its own lines can't change the answer")
            if ans == "CHANGES" and t["_supposed"]:
                fix.append(f"the answer CHANGES on detail {turn}, which is only SUPPOSED: OPEN says that")
            if ans == "CHANGES" and t["_mark"] == "CAN'T TELL":
                fix.append(f"the answer CHANGES on detail {turn}, which is CAN'T TELL: OPEN says that")
            links = [k for k in _nums(t.get("moves with", "")) if k in by and k != turn]
            missing = [k for k in links if k not in _nums(f.get("worked", ""))]
            if links and missing:
                fix.append(f"detail {turn} moves with {missing[0]}, and 'worked' doesn't carry {missing[0]} along")
            to_open.insert(0, f"detail {turn}, the one it turns on: is the work right?")
    if ans in ("CHANGES", "NARROWER") and easy and _flat(f.get("now", "")) == _flat(easy):
        fix.append(f"{ans}, but 'now' is the easy answer word for word")
    for d in ds:
        for k in ("_mark", "_same", "_supposed"):
            d.pop(k, None)
    return {"question": h.get("question", "VOID"), "easy": easy or "VOID", "answer": ans or "VOID",
            "now": f.get("now", "VOID"), "form": "GAPS" if fix else "COMPLETE", "fix": fix, "look": look,
            "cant_tell": sum(_mark(d.get("mark")) == "CAN'T TELL" for d in ds), "to_open": to_open, "limit": LIMIT}


def repeats(sheets):
    """the same detail wording in sheets with different questions: the list may have become the next easy answer"""
    seen, out = {}, []
    for i, s in enumerate(sheets, 1):
        q = _flat(s["head"].get("question", ""))
        for d in s["details"]:
            k = re.sub(r"\d+", "#", _flat(d.get("detail", "")))
            if not k:
                continue
            if k in seen and seen[k][1] != q:
                out.append(f"sheet {i} detail {d['n']} has the same words as sheet {seen[k][0]}: \"{d['detail'][:80]}\"")
            seen.setdefault(k, (i, q))
    return out


def render(r, i=1):
    out = [f"{TITLE}, sheet {i}: form {r['form']}", f"  question     {r['question']}", f"  easy answer  {r['easy']}",
           f"  filed as     {r['answer']}: {r['now']}"]
    if r["cant_tell"]:
        out.append(f"  can't tell   {r['cant_tell']} (each one a full answer)")
    for name, rows in (("fix", r["fix"]), ("look at", r["look"]), ("to open", r["to_open"])):
        for x in rows:
            out.append(f"  {name:12s} {x}")
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description="a first answer checked before it is filed: two lines to ask, a sheet, a reader of its form")
    sub = ap.add_subparsers(dest="cmd")
    sub.add_parser("ask")
    sub.add_parser("blank")
    c = sub.add_parser("check")
    c.add_argument("files", nargs="+")
    c.add_argument("--source", action="append")
    c.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    if a.cmd in ("ask", "blank"):
        print(ASK if a.cmd == "ask" else SHEET)
        return 0
    if a.cmd != "check":
        ap.print_usage(sys.stderr)
        return 2
    try:
        sheets = [s for p in a.files for s in parse(open(p, encoding="utf-8").read())]
        src = None if not a.source else [source_text(open(p, encoding="utf-8").read()) for p in a.source]
    except (OSError, ValueError) as e:
        print(f"cannot read input: {e}", file=sys.stderr)
        return 2
    if not sheets:
        print("no filled sheet found: NOT RUN is not the same as nothing wrong", file=sys.stderr)
        return 3
    res, rep = [check(s, src) for s in sheets], repeats(sheets)
    if a.json:
        print(json.dumps({"sheets": res, "repeats": rep}, indent=2, ensure_ascii=False))
    else:
        print("\n\n".join(render(r, i) for i, r in enumerate(res, 1)))
        for x in rep:
            print(f"\n  look at      {x}")
        print("\n" + LIMIT)
    return 1 if any(r["fix"] for r in res) else 0


if __name__ == "__main__":
    sys.exit(main())
