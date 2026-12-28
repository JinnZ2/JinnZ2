#!/usr/bin/env python3
"""open_items.py - TN9 open-items ledger (JinnZ2 dispatch/TOOL_NEEDS.md; asked for by Kimi and Indus).
Python 3 stdlib only; no network. git is used only if present, to date files that carry no date.
written by: Claude (claude-opus-5-5) · TN9 build · 2026-12-14 · co-authored, CC0

Returns on the bus leave items open: UNKNOWN, VOID, BLOCKED, NOT_READ, "not checked:", GAP-n ... Each return marks
its own, and nothing carries them across orders, so an item left open in WO-X12 is not seen again unless someone
re-reads WO-X12. This tool reads every filed return, pulls each open-item marker with its locator, order, family
and date, and keeps one ledger the next run (or any reader) can fill from.

Classes (TN9: BLOCKED kept apart from NONE_FOUND):
  UNKNOWN     not known yet / slot unfilled: UNKNOWN, VOID, MISSING, UNVERIFIED, UNMEASURED, UNRESOLVED, PENDING,
              DEFERRED, INCOMPLETE, NOT_DERIVABLE, NOT_EVALUABLE, NOT_COMPARABLE, NO_DATA, GAP-n
  NOT_LOOKED  not looked at in that run: NOT_READ, NOT_CHECKED, UNCHECKED, NOT_RUN, NOT_FETCHED, UNREAD, NOT_OPENED,
              NOT_INDEXED, UNTESTED, NOT_TESTED, NOT_ADDRESSED, and every "not checked:" line of a return block
  BLOCKED     tried and refused: BLOCKED, UNREACHABLE, UNAVAILABLE
  NONE_FOUND  searched, nothing found: NONE_FOUND, NOT_FOUND, NOT_FOUND_INDEXED
Vocabulary taken from the bus (2026-12-14 count over dispatch/returns/): WORK_ORDER_FORMAT.md missing-value states,
FIELD_HEADER.txt codes, the return block, and the upper-case states the returns use most. NOT_APPLICABLE closes a
question, so it is not an open item. OPEN is not read as a marker (it is mostly a bus status word).

Not counted, but reported with their counts so nothing is dropped unseen:
  DEFINITION  a line that defines or lists the states (three DIFFERENT upper-case words joined by | · /, "STATE = ...",
              "expected ... or NONE_FOUND") rather than reporting one
  HEADER      "authenticated: UNKNOWN": WORK_ORDER_FORMAT makes it UNKNOWN by default on every return
  CODE        marker lines inside .py / .sh / .js / .ts / COBOL files: code that sets a state is not a report of one

One item = one marker class on one line, keyed by order, family, class, marker and the line's text with spaces
collapsed. The same line filed twice (a zip and its extracted .md) is one item with two locators. Rows of a pipe- or
tab-separated data file (station|year|UNKNOWN|...) are one item per file name, order, family and marker ("412 data
rows carry UNKNOWN"): the fill is the table, and a zip copy of the same file joins it. Up to 10 locators are stored; locator_count holds the full count.

The ledger (default dispatch/OPEN_ITEMS.jsonl, one JSON object per line) is regenerated on every run; the fields
people and agents add are kept by id across runs:
  filler   what would fill it (a return's "Close by:" text is copied in, filler_source "return")
  tries    list of {"date", "by", "what"}: each attempt to fill it
  state    OPEN (default) | FILLED | NOT_APPLICABLE; anything but OPEN needs "evidence"
An item whose file is gone stays in the ledger with seen false: an open item never vanishes without an observation.
Age: age_orders = orders first seen on the bus (BUS_LOG first line, else a dated return) after the item's date;
age_days = days from the item's date to the run date. Date from the file name, else BUS_LOG RETURNED line for that
order and family, else the order's first BUS_LOG line, else the git add date, else UNKNOWN (age UNKNOWN, not 0).

It finds marker words, not meaning: a state written in plain words ("we could not find it") is not found, and a
marker quoted inside code or a command line is counted as written. Read the line before acting on it.

usage:
  python3 open_items.py ROOT                       print the summary; write nothing
  python3 open_items.py ROOT --write               regenerate dispatch/OPEN_ITEMS.jsonl and dispatch/OPEN_ITEMS.md
  python3 open_items.py ROOT --show ID
  python3 open_items.py ROOT --try ID "what was tried" --by NAME
  python3 open_items.py ROOT --fill ID "what would fill it" --by NAME
  python3 open_items.py ROOT --close ID "evidence" --by NAME [--state FILLED|NOT_APPLICABLE]
  options: --dir dispatch/returns (repeatable) --ledger PATH --summary PATH --today YYYY-MM-DD
exit: 0 done, every file read; 3 done but some files UNREAD (listed); 1 ID not found; 2 usage error
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys
import zipfile

CLASSES = {
    "UNKNOWN": ("UNKNOWN", "VOID", "MISSING", "UNVERIFIED", "UNMEASURED", "UNRESOLVED", "PENDING", "DEFERRED",
                "INCOMPLETE", "NOT_DERIVABLE", "NOT_EVALUABLE", "NOT_COMPARABLE", "NO_DATA"),
    "NOT_LOOKED": ("NOT_READ", "NOT_CHECKED", "UNCHECKED", "NOT_RUN", "NOT_FETCHED", "UNREAD", "NOT_OPENED",
                   "NOT_INDEXED", "UNTESTED", "NOT_TESTED", "NOT_ADDRESSED"),
    "BLOCKED": ("BLOCKED", "UNREACHABLE", "UNAVAILABLE"),
    "NONE_FOUND": ("NONE_FOUND", "NOT_FOUND", "NOT_FOUND_INDEXED"),
}
CLASS_OF = {m: c for c, ms in CLASSES.items() for m in ms}
# longest first so NOT_FOUND_INDEXED is not read as NOT_FOUND; (?<![A-Z_]) keeps KNOWING_UNSETTLED-style compounds out
MARKER_RE = re.compile(r"(?<![A-Za-z0-9_])(" + "|".join(sorted(CLASS_OF, key=len, reverse=True))
                       + r"|GAP-\d+)(?![A-Za-z0-9_])")
NOT_CHECKED_FIELD = re.compile(r"^\W*not checked\s*:\s*(.*)$", re.I)
NOTHING = re.compile(r"^\W*(none|nothing|n/a|-|—)?\W*$", re.I)
CLOSE_BY = re.compile(r"\b(?:close by|filler|to fill it)\s*:\s*(.+)$", re.I)
UPPER = r"[A-Z][A-Z_]{2,}"
DEF_RUN = re.compile(rf"\b{UPPER}(?:\s*[|·/]\s*{UPPER}){{2,}}\b")
CODE_EXTS = (".py", ".sh", ".js", ".ts", ".cob", ".cbl", ".cpy")
DEF_EQ = re.compile(r"(?<![A-Za-z0-9_])(" + "|".join(CLASS_OF) + r")\s*=\s")
DEF_SPACED = re.compile(r"^\s*(" + "|".join(CLASS_OF) + r")\s{3,}\S")      # "UNKNOWN        cannot be ..."
DEF_EXPECTED = re.compile(r"\bexpected\b[^·|]*\bor\s+(NONE_FOUND|NOT_FOUND|UNKNOWN|BLOCKED)\b")
HEADER = re.compile(r"^\W*authenticated\s*:\s*UNKNOWN\b", re.I)
TEXT_EXTS = (".md", ".txt", ".json", ".jsonl", ".tsv", ".csv", ".yml", ".yaml", ".py", ".sh", ".html", ".xml",
             ".cob", ".cbl", ".cpy", ".out", ".fixed", ".sha256", ".log", ".toml", ".cfg", ".rst", ".adoc", ".tex")
FAMILIES = ("GPT", "Kimi", "Indus", "Grok", "Luna", "Perplexity", "Aisha", "Jais", "LeChat", "Gemini", "Claude",
            "GLM", "Muse", "DeepSeek", "Qwen", "Manus", "Mistral", "Llama", "Gemma", "Copilot", "Meta")
WO_RE = re.compile(r"WO-[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*")
DATE_RE = re.compile(r"(20\d\d-\d\d-\d\d)")
SIGN_RE = re.compile(r"written by:\s*([^(\n·]+?)\s*\(")
LEDGER_DEFAULT = os.path.join("dispatch", "OPEN_ITEMS.jsonl")
SUMMARY_DEFAULT = os.path.join("dispatch", "OPEN_ITEMS.md")
HUMAN_FIELDS = ("filler", "filler_source", "tries", "state", "evidence", "closed_by", "closed_on")
STATES = ("OPEN", "FILLED", "NOT_APPLICABLE")
MAX_LOCATORS = 10
# fields left out of a ledger line when they hold their default (keeps the file small enough for a phone)
DEFAULTS = {"filler": "", "filler_source": "", "tries": (), "seen": True, "table": False, "locator_count": 1,
            "state": "OPEN"}
TEXT_MAX = 240


def _collapse(t):
    return re.sub(r"\s+", " ", t).strip()


def _decode(raw):
    for enc in (("utf-16",) if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else ()) + ("utf-8-sig",):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return None


def _docx_text(raw):
    """Paragraph text of a .docx (zip of XML), stdlib only. None if it is not one."""
    import io
    try:
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            xml = z.read("word/document.xml").decode("utf-8", "replace")
    except (zipfile.BadZipFile, KeyError):
        return None
    paras = []
    for p in re.findall(r"<w:p[ >].*?</w:p>", xml, re.S):
        paras.append("".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", p)))
    return "\n".join(paras)


def iter_texts(root, dirs, unread):
    """Yields (locator, text) for every readable text in the dirs; appends what it could not read to unread."""
    for d in dirs:
        base = os.path.join(root, d)
        for dp, dns, fns in os.walk(base):
            dns[:] = sorted(x for x in dns if x not in (".git", "__pycache__"))
            for fn in sorted(fns):
                full = os.path.join(dp, fn)
                rel = os.path.relpath(full, root).replace(os.sep, "/")
                low = fn.lower()
                try:
                    raw = open(full, "rb").read()
                except OSError as e:
                    unread.append(f"{rel} ({e.__class__.__name__})")
                    continue
                if low.endswith(TEXT_EXTS) or "sha256sums" in low:
                    t = _decode(raw)
                    if t is None:
                        unread.append(f"{rel} (not UTF-8/UTF-16)")
                    else:
                        yield rel, t
                elif low.endswith(".docx"):
                    t = _docx_text(raw)
                    if t is None:
                        unread.append(f"{rel} (docx without word/document.xml)")
                    else:
                        yield rel, t
                elif low.endswith(".zip"):
                    try:
                        z = zipfile.ZipFile(full)
                    except zipfile.BadZipFile:
                        unread.append(f"{rel} (bad zip)")
                        continue
                    with z:
                        for info in z.infolist():
                            name = info.filename
                            if name.endswith("/"):
                                continue
                            loc = f"{rel}!{name}"
                            if name.lower().endswith(TEXT_EXTS) or "sha256sums" in name.lower():
                                t = _decode(z.read(info))
                                if t is None:
                                    unread.append(f"{loc} (not UTF-8/UTF-16)")
                                else:
                                    yield loc, t
                            elif name.lower().endswith(".docx"):
                                t = _docx_text(z.read(info))
                                if t is None:
                                    unread.append(f"{loc} (docx unreadable)")
                                else:
                                    yield loc, t
                            else:
                                unread.append(f"{loc} (not a text type)")
                else:
                    unread.append(f"{rel} (not a text type)")


def bus_chronology(root):
    """From dispatch/BUS_LOG.md: first date per order, and RETURNED date per (order, family)."""
    first, returned = {}, {}
    p = os.path.join(root, "dispatch", "BUS_LOG.md")
    if not os.path.exists(p):
        return first, returned
    for line in open(p, encoding="utf-8", errors="replace"):
        m = re.match(r"^(20\d\d-\d\d-\d\d)\b.*?\b(WO-[A-Za-z0-9-]+)\s+([A-Z]+)\s*(.*)$", line)
        if not m:
            continue
        date, wo, verb, rest = m.groups()
        if wo not in first or date < first[wo]:
            first[wo] = date
        if verb == "RETURNED":
            fam = _family(rest.split("|")[0])
            if fam and ((wo, fam) not in returned or date < returned[(wo, fam)]):
                returned[(wo, fam)] = date
    return first, returned


def git_add_dates(root):
    """path -> date the file was first added, from one git log call; {} if git is not there."""
    try:
        out = subprocess.run(["git", "-C", root, "log", "--diff-filter=A", "--format=@%as", "--name-only",
                              "--", "dispatch"], capture_output=True, text=True, timeout=60).stdout
    except (OSError, subprocess.SubprocessError):
        return {}
    dates, cur = {}, None
    for line in out.splitlines():
        if line.startswith("@"):
            cur = line[1:]
        elif line.strip() and cur:
            dates[line.strip()] = cur          # log runs newest first: the last write is the oldest add
    return dates


def _family(s):
    for f in sorted(FAMILIES, key=len, reverse=True):
        if re.search(rf"(?<![A-Za-z]){re.escape(f)}(?![a-z])", s, re.I):
            return {"lechat": "LeChat", "deepseek": "DeepSeek"}.get(f.lower(), f)
    return None


def _order(locator, known):
    path = locator.split("!")[0]
    for part in path.split("/"):
        for m in WO_RE.finditer(part):
            cand = m.group(0)
            pieces = cand.split("-")
            for k in range(len(pieces), 1, -1):          # longest known prefix: WO-FELT2-GPT -> WO-FELT2
                if "-".join(pieces[:k]) in known:
                    return "-".join(pieces[:k])
            if not known:
                return cand
            return "-".join(pieces[:2])
    return None


def _data_row(line):
    """A row of a pipe- or tab-separated data file (station|year|...): its empty cells are grouped into one item per
    file and marker, since the fill is the table, not each row. Markdown table rows (opening with |) stay one each."""
    st = line.lstrip()
    return not st.startswith("|") and (st.count("|") >= 3 or st.count("\t") >= 3)


def item_id(order, family, cls, marker, text):
    key = "\n".join((order or "UNKNOWN", family or "UNKNOWN", cls, marker, _collapse(text).lower()))
    return "OI-" + hashlib.sha1(key.encode("utf-8")).hexdigest()[:10]


def _def_list(line):
    """Three or more DIFFERENT upper-case states joined by | · / ("MISSING / BLOCKED / UNKNOWN") list the choices.
    A data row repeating one state ("UNKNOWN|UNKNOWN|UNKNOWN") reports empty cells and is counted."""
    for m in DEF_RUN.finditer(line):
        if len(set(re.findall(UPPER, m.group(0)))) >= 3:
            return True
    return False


def classify_line(line):
    """[(class, marker)] for one line, or the reason it is not counted ('DEFINITION' / 'HEADER')."""
    if HEADER.search(line):
        return "HEADER"
    if _def_list(line) or DEF_EQ.search(line) or DEF_SPACED.search(line) or DEF_EXPECTED.search(line):
        return "DEFINITION"
    out = []
    m = NOT_CHECKED_FIELD.match(line)
    if m and not NOTHING.match(m.group(1)):
        out.append(("NOT_LOOKED", "not checked:"))
    seen = set()
    for mm in MARKER_RE.finditer(line):
        tok = mm.group(1)
        cls = "UNKNOWN" if tok.startswith("GAP-") else CLASS_OF[tok]
        mk = "GAP" if tok.startswith("GAP-") else tok
        if tok.startswith("GAP-") and not re.match(r"^\W*" + re.escape(tok) + r"\b", line):
            continue                       # a GAP-n named in passing; the item is the line that opens with it
        if (cls, mk) in seen or any(c == cls for c, _ in out if _ == "not checked:"):
            continue
        seen.add((cls, mk))
        out.append((cls, mk))
    return out


def scan(root, dirs=(os.path.join("dispatch", "returns"),), today=None, git=True):
    today = today or datetime.date.today().isoformat()
    first, returned = bus_chronology(root)
    known = set(first)
    od = os.path.join(root, "dispatch", "orders")
    if os.path.isdir(od):
        for fn in os.listdir(od):
            for m in WO_RE.finditer(fn):
                known.add(m.group(0))
    gdates = git_add_dates(root) if git else {}
    items, skipped, unread = {}, {"DEFINITION": 0, "HEADER": 0, "CODE": 0}, []
    order_dates = dict(first)
    for loc, text in iter_texts(root, dirs, unread):
        path = loc.split("!")[0]
        order = _order(loc, known)
        fam = _family(path.split("/", 2)[-1]) or _family((SIGN_RE.search(text) or [None, ""])[1] or "")
        dm = DATE_RE.search(os.path.basename(path)) or DATE_RE.search(path)
        if dm:
            date, basis = dm.group(1), "file name"
        elif order and (order, fam) in returned:
            date, basis = returned[(order, fam)], "BUS_LOG RETURNED"
        elif order and order in first:
            date, basis = first[order], "BUS_LOG first line of the order"
        elif path in gdates:
            date, basis = gdates[path], "git add date"
        else:
            date, basis = None, "UNKNOWN"
        if order and date and (order not in order_dates or date < order_dates[order]):
            order_dates[order] = date
        lines = text.splitlines()
        if loc.lower().endswith(CODE_EXTS):
            skipped["CODE"] += sum(1 for ln in lines if not isinstance(classify_line(ln), str) and classify_line(ln))
            continue
        for i, line in enumerate(lines, 1):
            got = classify_line(line)
            if isinstance(got, str):
                skipped[got] += 1
                continue
            table = _data_row(line)
            for cls, mk in got:
                iid = item_id(order, fam, cls, mk, ("TABLE " + os.path.basename(loc.split("!")[-1])) if table else line)
                if iid in items:
                    it = items[iid]
                    it["locator_count"] += 1
                    if len(it["locators"]) < MAX_LOCATORS:
                        it["locators"].append(f"{loc}:{i}")
                    if table:
                        it["text"] = f"{it['locator_count']} data rows in {loc} carry {mk}; first: {it['first_row']}"
                    continue
                filler = ""
                cb = CLOSE_BY.search(line)
                if cb:
                    filler = cb.group(1).strip()
                elif mk == "GAP" and i < len(lines):
                    cb = CLOSE_BY.search(lines[i])           # "Close by:" on the next line
                    filler = cb.group(1).strip() if cb else ""
                items[iid] = {"id": iid, "class": cls, "marker": mk, "order": order or "UNKNOWN",
                              "family": fam or "UNKNOWN", "date": date or "UNKNOWN", "date_basis": basis,
                              "text": _collapse(line)[:TEXT_MAX], "locators": [f"{loc}:{i}"], "locator_count": 1,
                              "seen": True, "table": table,
                              "filler": filler, "filler_source": "return" if filler else "",
                              "tries": [], "state": "OPEN"}
                if table:
                    items[iid]["first_row"] = _collapse(line)[:120]
                    items[iid]["text"] = f"1 data rows in {loc} carry {mk}; first: {items[iid]['first_row']}"
    chron = sorted(d for d in order_dates.values() if d)
    for it in items.values():
        d = it["date"]
        if d == "UNKNOWN":
            it["age_orders"] = it["age_days"] = "UNKNOWN"
        else:
            it["age_orders"] = sum(1 for x in chron if x > d)
            it["age_days"] = (datetime.date.fromisoformat(today) - datetime.date.fromisoformat(d)).days
    return {"items": items, "skipped": skipped, "unread": unread,
            "today": today, "orders_dated": len(chron)}


def load_ledger(path):
    old = {}
    if os.path.exists(path):
        for n, line in enumerate(open(path, encoding="utf-8"), 1):
            line = line.strip()
            if line:
                try:
                    rec = dict(DEFAULTS)
                    rec.update(json.loads(line))
                    rec["tries"] = list(rec["tries"])
                    old[rec["id"]] = rec
                except (ValueError, KeyError):
                    raise SystemExit(f"ledger {path} line {n} is not a ledger record; fix it before regenerating")
    return old


def merge(new, old):
    """New scan + kept human fields. Items the scan no longer finds stay, seen false."""
    out = {}
    for iid, it in new.items():
        prev = old.get(iid)
        if prev:
            for f in HUMAN_FIELDS:
                if f in prev and not (f.startswith("filler") and prev.get("filler_source") == "return"):
                    it[f] = prev[f]
            if prev.get("filler_source") == "return" and not it.get("filler"):
                it["filler"], it["filler_source"] = prev.get("filler", ""), "return"
        out[iid] = it
    for iid, prev in old.items():
        if iid not in out:
            prev = dict(prev)
            prev["seen"] = False
            out[iid] = prev
    return out


def write_ledger(path, items):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    order = sorted(items.values(), key=lambda r: (r.get("date", "UNKNOWN"), r["order"], r["id"]))
    with open(path, "w", encoding="utf-8") as f:
        for r in order:
            slim = {k: v for k, v in r.items() if k not in DEFAULTS or v != DEFAULTS[k]}
            slim.pop("first_row", None)
            f.write(json.dumps(slim, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n")


def summary(res, items):
    by = lambda key, rows: sorted(((k, sum(1 for r in rows if r[key] == k)) for k in {r[key] for r in rows}),
                                  key=lambda kv: (-kv[1], kv[0]))
    open_rows = [r for r in items.values() if r.get("state", "OPEN") == "OPEN" and r.get("seen", True)]
    L = [f"OPEN_ITEMS (TN9 open-items ledger) · run {res['today']} · regenerated by tools/dispatchtools/open_items.py",
         "written by: Claude (claude-opus-5-5) · TN9 open_items.py output · co-authored, CC0",
         "", "Generated file: do not edit by hand. Add a try, a filler or a closing with the tool (bottom of this "
         "file); those fields live in dispatch/OPEN_ITEMS.jsonl and are kept across runs.", "",
         "```text",
         f"open items      {len(open_rows)}   (one marker class on one line; same line filed twice = one item)",
         f"filled/closed   {sum(1 for r in items.values() if r.get('state', 'OPEN') != 'OPEN')}",
         f"file gone       {sum(1 for r in items.values() if not r.get('seen', True))}   (kept, seen false)",
         f"not counted     DEFINITION {res['skipped']['DEFINITION']} (lines that define or list the states) · "
         f"HEADER {res['skipped']['HEADER']} (authenticated: UNKNOWN, the default on every return) · "
         f"CODE {res['skipped']['CODE']} (marker lines in code files: code that sets states, not a report)",
         f"unread          {len(res['unread'])} files or zip members (not a text type, or undecodable; listed below)",
         f"age basis       orders dated: {res['orders_dated']} (BUS_LOG first line, else a dated return)",
         "", "by class (TN9: BLOCKED kept apart from NONE_FOUND)"]
    L += [f"  {k:<11} {v}" for k, v in by("class", open_rows)]
    L += ["", "by family"] + [f"  {k:<11} {v}" for k, v in by("family", open_rows)]
    L += ["", "by order (top 25)"] + [f"  {k:<22} {v}" for k, v in by("order", open_rows)[:25]]
    with_filler = [r for r in open_rows if r.get("filler")]
    L += ["", f"items with a filler named: {len(with_filler)}"]
    for r in with_filler[:20]:
        L.append(f"  {r['id']} {r['order']} {r['family']} {r['marker']}: {r['filler'][:110]}")
    aged = sorted((r for r in open_rows if isinstance(r.get("age_orders"), int)),
                  key=lambda r: (-r["age_orders"], r["id"]))
    L += ["", "oldest open (age in orders since its date; 20 shown)"]
    for r in aged[:20]:
        L.append(f"  {r['id']} age {r['age_orders']} orders / {r['age_days']} d · {r['order']} {r['family']} "
                 f"{r['marker']} · {r['locators'][0]}")
    L += ["", "unread (first 40)"] + [f"  {u}" for u in res["unread"][:40]]
    L += ["```", "", "## Add to it (no hand edit of the .jsonl needed)", "", "```text",
          "python3 tools/dispatchtools/open_items.py . --show OI-xxxxxxxxxx",
          "python3 tools/dispatchtools/open_items.py . --try   OI-xxxxxxxxxx \"what was tried, result\" --by <runner>",
          "python3 tools/dispatchtools/open_items.py . --fill  OI-xxxxxxxxxx \"what would fill it\" --by <runner>",
          "python3 tools/dispatchtools/open_items.py . --close OI-xxxxxxxxxx \"evidence, locator\" --by <runner>",
          "python3 tools/dispatchtools/open_items.py . --write          (regenerate after new returns)",
          "```", "",
          "Return path for a runner without the tool: open a PR on the bus that edits only that item's line in "
          "dispatch/OPEN_ITEMS.jsonl (fields tries / filler / state + evidence), with the gate's provenance lines "
          "(Agent, Model, Session, Based-on); or return one self-contained file naming each OI- id and what was tried.",
          "", "Marker words, not meaning: a state written in plain words is not found; a marker inside code or a "
          "command line is counted as written. Read the line before acting on it."]
    return "\n".join(L) + "\n"


def _edit(root, ledger, iid, fn):
    old = load_ledger(ledger)
    if iid not in old:
        print(f"{iid} not in {ledger}; run --write first", file=sys.stderr)
        return 1
    fn(old[iid])
    write_ledger(ledger, old)
    print(json.dumps(old[iid], ensure_ascii=False, indent=1))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description="TN9 open-items ledger")
    ap.add_argument("root")
    ap.add_argument("--dir", action="append", help="directory under ROOT to read (default dispatch/returns)")
    ap.add_argument("--ledger")
    ap.add_argument("--summary")
    ap.add_argument("--today")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--show")
    ap.add_argument("--try", dest="try_", nargs=2, metavar=("ID", "WHAT"))
    ap.add_argument("--fill", nargs=2, metavar=("ID", "FILLER"))
    ap.add_argument("--close", nargs=2, metavar=("ID", "EVIDENCE"))
    ap.add_argument("--state", default="FILLED", choices=STATES[1:])
    ap.add_argument("--by", default="UNKNOWN")
    a = ap.parse_args(argv)
    root = a.root
    ledger = a.ledger or os.path.join(root, LEDGER_DEFAULT)
    today = a.today or datetime.date.today().isoformat()
    if a.today:
        try:
            datetime.date.fromisoformat(a.today)
        except ValueError:
            ap.error("--today wants YYYY-MM-DD")
    if a.show:
        old = load_ledger(ledger)
        if a.show not in old:
            print(f"{a.show} not in {ledger}", file=sys.stderr)
            return 1
        print(json.dumps(old[a.show], ensure_ascii=False, indent=1))
        return 0
    if a.try_:
        iid, what = a.try_
        return _edit(root, ledger, iid, lambda r: r.setdefault("tries", []).append(
            {"date": today, "by": a.by, "what": what}))
    if a.fill:
        iid, what = a.fill
        return _edit(root, ledger, iid, lambda r: r.update(filler=what, filler_source=f"note: {a.by} {today}"))
    if a.close:
        iid, ev = a.close
        return _edit(root, ledger, iid, lambda r: r.update(state=a.state, evidence=ev, closed_by=a.by,
                                                           closed_on=today))
    res = scan(root, a.dir or [os.path.join("dispatch", "returns")], today=today)
    items = merge(res["items"], load_ledger(ledger))
    text = summary(res, items)
    if a.write:
        write_ledger(ledger, items)
        sp = a.summary or os.path.join(root, SUMMARY_DEFAULT)
        with open(sp, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"wrote {ledger} ({len(items)} items) and {sp}")
    else:
        sys.stdout.write(text)
    return 3 if res["unread"] else 0


if __name__ == "__main__":
    sys.exit(main())
