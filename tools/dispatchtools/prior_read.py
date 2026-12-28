#!/usr/bin/env python3
"""prior_read.py - TN26 prior-read gate (JinnZ2 dispatch/TOOL_NEEDS.md TN26; owner, chat 2026-12-11).
Python 3 stdlib only; no network.
written by: Claude (claude-opus-5-5) · TN26 build · 2026-12-14 · co-authored, CC0

Before any model cites a source against the owner's material, or presents a source to her, it searches what it can
reach of her record for that source and starts from where the record left it. Specimen (TN26): Karst, Jones &
Hoeksema 2023 cited from a search snippet as new information; her full-read audit of the paper was on record and
unopened.

The four steps of the entry, as the tool runs them:
  1. search  every ROOT given (JinnZ2 and any linked repo clones, or single files such as a TN9 ledger) for the
             source's terms, in file text and in file paths; audit/repositories/<repo>.json listings count, so a
             linked repo that is not cloned is still found by its file names
  2. found   -> hits ranked so the reader starts where the record left it: audit records, then owner records,
             then filed returns, then the bus log, then the rest; newest date first inside each; status tags
             (OBSERVED, DERIVED, UNASSESSED, WITHDRAWN ...) read within two lines of each hit
  3. claims  --claim "text": each point the reader means to present is held against the files that hold the
             source: ON RECORD <where> (all its key words in one file), PARTIAL <where> (half or more), NEW (less)
  4. parts the tool cannot search (memory, past chats) are declared by the runner: --searched NAME (searched it
             itself, no hit), --found NAME=WHERE, --unreachable NAME=WHY. An undeclared part is UNCHECKED.
Output per source, one line:  PRIOR-READ: FOUND <where> | NOT FOUND <what was searched> | UNCHECKED <why>
Choices this build made where the entry left one open (named in README.md):
  - NOT FOUND needs every part checked: repos searched with no hit, every text file read, memory and past chats
    declared searched. Anything short of that is UNCHECKED ("never assume unread").
  - terms are case-insensitive substrings (whitespace-normalized); --near WORD keeps a hit only when WORD is within
    five lines of it or in its path ("karst" near "mycorrhiz" drops cave-karst hits)
  - a file the tool cannot decode is listed UNREAD; a non-text file is matched by name only, never read
It finds text, not meaning: a reworded copy is not found, and ON RECORD does not say the record agrees.

usage:
  python3 prior_read.py ROOT [ROOT ...] --source "Karst 2023" --term karst --term s41559-023-01986-1 \
      [--near mycorrhiz] [--claim "26 field studies"] [--searched memory] [--unreachable "chats=no chat tool"] \
      [--json]
exit: 0 FOUND · 1 NOT FOUND · 3 UNCHECKED · 2 usage error
"""
import argparse
import json
import os
import re
import sys

TEXT_EXTS = (".md", ".txt", ".json", ".jsonl", ".py", ".csv", ".tsv", ".yml", ".yaml", ".bib", ".tex", ".sh",
             ".cpat", ".cbl", ".cob")
SKIP_DIRS = {".git", "__pycache__", "node_modules"}
SELF_PATHS = {os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), f))
              for f in ("prior_read.py", "test_dispatchtools.py")}
DECLARED_PARTS = ("memory", "chats")      # parts of the record the tool cannot search; the runner declares them
TAGS = re.compile(r"\b(OBSERVED|DERIVED|PROPOSED|VOID|UNASSESSED|UNSUPPORTED|SUPERSEDED|WITHDRAWN|WRONG|CORRECTED|"
                  r"BUILT|CLOSED|RETURNED|PARTIAL|REJECTED|UNKNOWN|CONTESTED|DISPUTED|NOT_COMPARABLE|CONFIRMED|"
                  r"VERIFIED|PASS|FAIL|OPEN|BLOCKED|NONE_FOUND|POSSIBLY_SAME)\b")
DATE = re.compile(r"20\d\d[-_][01]\d(?:[-_][0-3]\d)?")
WORD = re.compile(r"[a-z0-9]+")
STOP = set("the and for with that this from into have been were they them their there than then also only "
           "which while when what where would could should about after before over under between does done".split())
CLASS_ORDER = ("audit", "owner", "return", "bus log", "record")
NEAR_LINES = 5
TAG_LINES = 2


def _norm(s):
    return re.sub(r"\s+", " ", s).lower()


def _decode(raw):
    if b"\x00" in raw[:4096] and raw[:2] not in (b"\xff\xfe", b"\xfe\xff"):
        return None
    for enc in (("utf-16",) if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else ()) + ("utf-8-sig",):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            pass
    return None


def _files(root):
    if os.path.isfile(root):
        yield root, os.path.basename(root)
        return
    for dp, dns, fns in os.walk(root):
        dns[:] = sorted(d for d in dns if d not in SKIP_DIRS)
        for fn in sorted(fns):
            p = os.path.join(dp, fn)
            if os.path.realpath(p) not in SELF_PATHS:
                yield p, os.path.relpath(p, root)


def _klass(rel, line, listed=None):
    """by PATH: an audit record lives under an audit folder or carries audit in its name (a line that only says
    'audit' is not one). An index line takes the class of the file it lists."""
    low_rel, low = (listed or rel).lower(), line.lower()
    if "audit" in low_rel:
        return "audit"
    if "owner" in low_rel or re.search(r"\bowner\b|\bowner's\b", low):
        return "owner"
    parts = rel.replace("\\", "/").split("/")
    if "returns" in parts:
        return "return"
    if parts[-1] == "BUS_LOG.md":
        return "bus log"
    return "record"


def _listing(rel, line):
    """audit/repositories/<repo>.json and REPOSITORY_STATUS.json lines name files in linked repos that may not be
    cloned here. Returns (label, listed path) or (None, None)."""
    parts = rel.replace("\\", "/").split("/")
    m = re.search(r'"([^"]+)"', line)
    listed = m.group(1) if m else line.strip()[:80]
    if len(parts) >= 3 and parts[-2] == "repositories" and parts[-1].endswith(".json"):
        return "linked repo %s: %s (file listing)" % (parts[-1][:-5], listed), listed
    if parts[-1] == "REPOSITORY_STATUS.json":
        return "repository index: %s" % listed, listed
    return None, None


def search(roots, terms, near=()):
    terms = [_norm(t) for t in terms if t.strip()]
    near = [_norm(n) for n in near if n.strip()]
    hits, unread, missing, nfiles = [], [], [], 0
    for root in roots:
        if not os.path.exists(root):
            missing.append(root)
            continue
        label = os.path.basename(os.path.normpath(root))
        for p, rel in _files(root):
            shown = "%s/%s" % (label, rel) if len(roots) > 1 else rel
            rel_low = _norm(rel)
            ext = os.path.splitext(p)[1].lower()
            if ext not in TEXT_EXTS:
                t = next((t for t in terms if t in rel_low), None)
                if t and (not near or any(n in rel_low for n in near)):
                    hits.append({"where": shown, "line": 0, "class": _klass(rel, ""), "term": t,
                                 "text": "name match; content not read (%s)" % (ext or "no extension"),
                                 "tags": [], "dates": DATE.findall(rel)})
                continue
            nfiles += 1
            try:
                with open(p, "rb") as f:
                    text = _decode(f.read())
            except OSError:
                text = None
            if text is None:
                unread.append(shown)
                continue
            lines = text.splitlines()
            low = [_norm(l) for l in lines]
            for i, l in enumerate(low):
                t = next((t for t in terms if t in l or (i == 0 and t in rel_low)), None)
                if not t:
                    continue
                if near:
                    win = " ".join(low[max(0, i - NEAR_LINES):i + NEAR_LINES + 1]) + " " + rel_low
                    if not any(n in win for n in near):
                        continue
                tagwin = " ".join(lines[max(0, i - TAG_LINES):i + TAG_LINES + 1])
                label, listed = _listing(rel, lines[i])
                if not label and t not in l:
                    label = "name match; line 1: " + lines[i].strip()[:150]
                hits.append({"where": shown, "line": i + 1, "class": _klass(rel, lines[i], listed), "term": t,
                             "text": label or lines[i].strip()[:200],
                             "tags": sorted(set(TAGS.findall(tagwin))),
                             "dates": DATE.findall(rel + " " + lines[i]), "_file": p})
    hits.sort(key=lambda h: (CLASS_ORDER.index(h["class"]), [-int((re.sub(r"[-_]", "", x) + "00")[:8]) for x in
                             sorted(h["dates"], reverse=True)[:1]] or [0], h["where"], h["line"]))
    return {"hits": hits, "unread": unread, "missing_roots": missing, "files_read": nfiles}


def _key_words(claim):
    return sorted({w for w in WORD.findall(claim.lower()) if len(w) >= 4 and w not in STOP} or
                  set(WORD.findall(claim.lower())))


def check_claims(claims, hits):
    files, texts = {}, {}
    for h in hits:
        if h.get("_file") and h["_file"] not in files:
            files[h["_file"]] = "%s:%d" % (h["where"], h["line"])
    for p in files:
        with open(p, "rb") as f:
            texts[p] = _norm(_decode(f.read()) or "")
    out = []
    for c in claims:
        kw = _key_words(c)
        best, score = None, 0.0
        for p, t in texts.items():
            s = sum(1 for w in kw if w in t) / len(kw) if kw else 0.0
            if s > score:
                best, score = p, s
        if best and score == 1.0:
            state = "ON RECORD"
        elif best and score >= 0.5:
            state = "PARTIAL"
        else:
            state = "NEW"
        out.append({"claim": c, "state": state, "where": files.get(best) if state != "NEW" else None,
                    "key_words_found": round(score, 2), "key_words": kw})
    return out


def gate(roots, source, terms, near=(), claims=(), searched=(), found=(), unreachable=()):
    r = search(roots, terms or [source], near)
    parts = {}
    for name in DECLARED_PARTS:
        parts[name] = {"state": "NOT DECLARED", "detail": "not searched by this tool; runner did not declare it"}
    for name in searched:
        parts[name] = {"state": "SEARCHED, NO HIT", "detail": "declared by the runner"}
    for item in found:
        name, _, where = item.partition("=")
        parts[name] = {"state": "FOUND", "detail": where or "declared by the runner"}
    for item in unreachable:
        name, _, why = item.partition("=")
        parts[name] = {"state": "UNREACHABLE", "detail": why or "declared by the runner"}
    searched_txt = "terms %s%s in %s" % (" | ".join(terms or [source]),
                                         (" near " + " | ".join(near)) if near else "",
                                         ", ".join(roots))
    elsewhere = [(n, p["detail"]) for n, p in parts.items() if p["state"] == "FOUND"]
    gaps = [(n, p) for n, p in parts.items() if p["state"] in ("NOT DECLARED", "UNREACHABLE")]
    if r["hits"]:
        h = r["hits"][0]
        verdict = "FOUND %s:%d" % (h["where"], h["line"]) + (" (+%d more)" % (len(r["hits"]) - 1)
                                                               if len(r["hits"]) > 1 else "")
    elif elsewhere:
        verdict = "FOUND %s: %s" % elsewhere[0]
    elif gaps or r["unread"] or r["missing_roots"] or not r["files_read"]:
        why = ["%s %s (%s)" % (n, p["state"].lower(), p["detail"]) for n, p in gaps]
        if r["unread"]:
            why.append("%d file(s) unread: %s" % (len(r["unread"]), ", ".join(r["unread"][:3])))
        if r["missing_roots"]:
            why.append("root(s) not present: " + ", ".join(r["missing_roots"]))
        if not r["files_read"]:
            why.append("no text file read")
        verdict = "UNCHECKED %s; searched without a hit: %s" % ("; ".join(why), searched_txt)
    else:
        verdict = "NOT FOUND " + searched_txt + "; memory and past chats declared searched"
    state = verdict.split(" ", 1)[0]
    if state == "NOT":
        state = "NOT FOUND"
    # TN9 hook: open items in the ledger's own split (BLOCKED kept apart from NONE_FOUND)
    open_items = [{"item": "prior read of %s in %s" % (source, n), "state": "BLOCKED", "why": p["detail"],
                   "tries": []} for n, p in gaps]
    if state == "NOT FOUND":
        open_items.append({"item": "prior read of %s" % source, "state": "NONE_FOUND", "why": "",
                           "tries": [searched_txt] + ["%s searched" % n for n in searched]})
    claim_rows = check_claims(claims, r["hits"]) if claims else []
    for h in r["hits"]:
        h.pop("_file", None)
    return {"source": source, "state": state, "line": "PRIOR-READ: " + verdict, "hits": r["hits"],
            "parts": parts, "unread": r["unread"], "missing_roots": r["missing_roots"],
            "files_read": r["files_read"], "claims": claim_rows, "open_items": open_items,
            "g9": "a cited review does not override the owner's direct observation by default (G9 case b); "
                  "name the channel each one reads"}


def render(res, limit=12):
    out = ["SOURCE " + res["source"], res["line"]]
    if res["hits"]:
        out.append("  start here (audit, owner, returns, bus log, rest; newest first):")
        for h in res["hits"][:limit]:
            tags = (" [" + " ".join(h["tags"]) + "]") if h["tags"] else ""
            out.append("    %-7s %s:%d%s | %s" % (h["class"], h["where"], h["line"], tags, h["text"]))
        if len(res["hits"]) > limit:
            out.append("    ... %d more (--json for all)" % (len(res["hits"]) - limit))
    out.append("  record parts: repos searched (%d text files read)%s; %s" % (
        res["files_read"], (", UNREAD %d" % len(res["unread"])) if res["unread"] else "",
        "; ".join("%s %s" % (n, p["state"]) for n, p in res["parts"].items())))
    for c in res["claims"]:
        where = (" " + c["where"]) if c["where"] else ""
        note = "" if c["state"] == "ON RECORD" else " (%d%% of key words; text match, not meaning)" % (
            100 * c["key_words_found"])
        out.append("  claim %s%s%s | %s" % (c["state"], where, note, c["claim"]))
    if res["claims"]:
        out.append("  present as new only the NEW claims; mark the rest \"on record: <where>\"")
    out.append("  G9: " + res["g9"])
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description="TN26 prior-read gate: search the record before citing a source")
    ap.add_argument("roots", nargs="+", help="JinnZ2 checkout, linked repo clones, single files (e.g. a TN9 ledger)")
    ap.add_argument("--source", required=True, help="the source as the reader names it")
    ap.add_argument("--term", action="append", default=[], help="author, title words, DOI; default: --source")
    ap.add_argument("--near", action="append", default=[], help="keep a hit only with this word within 5 lines")
    ap.add_argument("--claim", action="append", default=[], help="a point the reader means to present")
    ap.add_argument("--searched", action="append", default=[], help="record part the runner searched, no hit")
    ap.add_argument("--found", action="append", default=[], help="NAME=WHERE the runner found it itself")
    ap.add_argument("--unreachable", action="append", default=[], help="NAME=WHY the runner cannot search it")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    for item in a.found + a.unreachable:
        if "=" not in item:
            ap.error("--found and --unreachable take NAME=TEXT: " + item)
    res = gate(a.roots, a.source, a.term, a.near, a.claim, a.searched, a.found, a.unreachable)
    print(json.dumps(res, indent=1, ensure_ascii=False) if a.json else render(res))
    return {"FOUND": 0, "NOT FOUND": 1, "UNCHECKED": 3}[res["state"]]


if __name__ == "__main__":
    sys.exit(main())
