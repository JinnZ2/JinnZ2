#!/usr/bin/env python3
"""stale_scan.py - TN22 correction impact scanner (JinnZ2 dispatch/TOOL_NEEDS.md; GPT WO-X25 TN-GPT4).
Python 3 stdlib only; no network.
written by: Claude (claude-opus-5-5) · TN22 build · 2026-12-07 · co-authored, CC0

A correction lands in one place; the old line lives on elsewhere (the stale Rothsay "Date UNKNOWN" GPT found;
"70-82 mph in the record are gusts" repeated after it was found wrong). Give the scanner the superseded text; it lists
every line in the tree that still carries it, and sorts each hit:
  MARKED   the same line says it is historical (SUPERSEDED, WRONG, CORRECTED, withdrawn, superseded, earlier, kept
           as history, was WRONG) -> a kept record, not an error
  CURRENT  no such marker on the line -> a line that may still state the old claim as current: read it
  RECORD   inside a filed return under dispatch/returns/ (not RESULTS.md): kept as filed, listed so it is seen
The whole tree is read, returns included (Indus WO-X32 follow-up: a skipped directory certified clean while a
live copy sat in it); the scanner skips only its own source and test fixtures.
Kimi WO-X35: markers are phrases or upper-case flags (WRONG, found wrong, superseded), read in the hit's sentence, so
"WRONG, see X: <claim>" is MARKED and "the wrong way" is not; "not only wrong" is a marker, "not even remotely wrong"
is a negation; a hit split over up to three lines is found; the scanner skips its own files by path, not name; .csv,
.tsv, .jsonl and .yml are read by default and the run prints the extensions read and how many files it did not read.
It finds text, not meaning: a reworded copy of the old claim is not found (GPT WO-X25: no semantic entailment).
GPT WO-X33 tightened it: whitespace and one line break inside the old text no longer hide a hit; a marker counts only
in the same clause as the hit (comma, semicolon, sentence end) and not negated ("; not wrong" is CURRENT); a file that cannot be decoded is listed as
UNREAD and the run reports COVERAGE_INCOMPLETE (exit 3), never clean; the records folder is matched by path
components, so dispatch/returns_live is not a record.

usage:
  python3 stale_scan.py ROOT --old "TEXT" [--old "TEXT2"] [--ext .md .py .json .txt]
  python3 stale_scan.py ROOT --corrections FILE.json     [{"old": "...", "new": "...", "note": "..."}]
exit: 0 no CURRENT hits and every file read; 1 CURRENT hits; 3 no CURRENT hits but files UNREAD; 2 usage error
"""
import argparse
import json
import os
import re
import sys

# Kimi WO-X35: markers are PHRASES, not the bare word "wrong" (which also means "the wrong way"):
#   strong phrases (any case) anywhere in the hit's sentence, not negated
#   upper-case flags WRONG / SUPERSEDED / CORRECTED / STALE anywhere in the sentence
#   a copula + wrong ("is wrong", "was not only wrong") in the sentence
MARKERS = ("superseded", "corrected", "withdrawn", "earlier text", "kept as history", "historical",
           "retired", "replaced", "stale", "found wrong", "old line", "no longer", "[wrong", "(wrong")
UPPER_FLAGS = re.compile(r"\b(WRONG|SUPERSEDED|CORRECTED|STALE|WITHDRAWN)\b")
COPULA_WRONG = re.compile(r"\b(is|was|are|were|been)\s+(not only\s+|not just\s+)?wrong\b", re.I)
SKIP_DIRS = {".git", "__pycache__", "node_modules"}
RECORD_PARTS = ("dispatch", "returns")   # returns are records: reported as RECORD, never edited
NEGATION = re.compile(r"\b(not|never|no|isn't|wasn't)\s+(\w+\s+){0,3}$", re.I)
NOT_A_NEGATION = re.compile(r"\bnot (only|just)\s+$", re.I)
SENTENCE_END = re.compile(r";|\.\s|\n")
# the scanner skips its own source and test file by PATH, not by basename (Kimi B7: a filed copy named
# stale_scan.py inside a return was skipped too)
SELF_PATHS = {os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), f))
              for f in ("stale_scan.py", "test_dispatchtools.py")}
DEFAULT_EXTS = (".md", ".py", ".json", ".txt", ".sh", ".csv", ".tsv", ".jsonl", ".yml", ".yaml")


def _decode(raw):
    for enc in (("utf-16",) if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else ()) + ("utf-8-sig",):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return None


def _collapse(t):
    return re.sub(r"\s+", " ", t).strip()


def _norm(t):
    return _collapse(t).lower()


def _marked(text, start, end, raw=None):
    """A marker counts in the hit's own sentence (split on ; . and line ends), not negated. Phrases and
    upper-case flags only: GPT WO-X33 B06/B10 (other sense, negated), Indus B5 ("the wrong way"),
    Kimi WO-X35 B1/B2 (flag across a comma), B5 ("not only wrong"), B6 ("not even remotely wrong")."""
    lo = max((m.end() for m in SENTENCE_END.finditer(text, 0, start)), default=0)
    m_hi = SENTENCE_END.search(text, end)
    hi = m_hi.start() if m_hi else len(text)
    sent = text[lo:hi]
    raw_sent = (raw or text)[lo:hi] if raw is not None and len(raw) == len(text) else sent
    if UPPER_FLAGS.search(raw_sent):
        return True
    if COPULA_WRONG.search(sent):
        return True
    for mk in MARKERS:
        for m in re.finditer(re.escape(mk), sent):
            before = sent[:m.start()]
            if NEGATION.search(before) and not NOT_A_NEGATION.search(before):
                continue
            return True
    return False


def _is_record(rel):
    parts = rel.replace("\\", "/").split("/")
    return tuple(parts[:2]) == RECORD_PARTS and parts[-1] != "RESULTS.md"


def scan(root, olds, exts=DEFAULT_EXTS, unread=None, skipped=None):
    hits = []
    for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns if d not in SKIP_DIRS]
        for fn in fns:
            if os.path.realpath(os.path.join(dp, fn)) in SELF_PATHS:
                continue
            if not fn.endswith(tuple(exts)):
                if skipped is not None:
                    skipped.append(os.path.relpath(os.path.join(dp, fn), root))
                continue
            path = os.path.join(dp, fn)
            rel = os.path.relpath(path, root)
            try:
                with open(path, "rb") as fh:
                    text = _decode(fh.read())
            except OSError:
                text = None
            if text is None:
                if unread is not None:
                    unread.append(rel)
                continue
            lines = text.splitlines()
            for i, line in enumerate(lines, 1):
                for old in olds:
                    want = _norm(old)
                    one = _norm(line)
                    raw = _collapse(line)
                    pos = one.find(want)
                    if pos < 0:
                        # the old text broken across one or two line ends (Kimi WO-X35 B4: three lines)
                        for extra in (1, 2):
                            if i - 1 + extra >= len(lines):
                                break
                            joined = " ".join(lines[i - 1: i + extra])
                            cand = _norm(joined)
                            p2 = cand.find(want)
                            if 0 <= p2 < len(one) < p2 + len(want):   # starts on this line, ends below
                                one, raw, pos = cand, _collapse(joined), p2
                                break
                    if pos < 0:
                        continue
                    if _marked(one, pos, pos + len(want), raw):
                        state = "MARKED"
                    elif _is_record(rel):
                        state = "RECORD"     # inside a family's return: kept as filed; correct it in RESULTS.md
                    else:
                        state = "CURRENT"
                    hits.append({"file": rel, "line": i, "old": old, "state": state, "text": line.strip()[:200]})
    return hits


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("root")
    ap.add_argument("--old", action="append", default=[])
    ap.add_argument("--corrections")
    ap.add_argument("--ext", nargs="*", default=list(DEFAULT_EXTS))
    a = ap.parse_args(argv)
    olds = list(a.old)
    if a.corrections:
        olds += [c["old"] for c in json.load(open(a.corrections))]
    if not olds:
        ap.error("give --old or --corrections")
    unread, skipped = [], []
    hits = scan(a.root, olds, a.ext, unread, skipped)
    cur = [h for h in hits if h["state"] == "CURRENT"]
    for h in hits:
        print(f"{h['state']:8} {h['file']}:{h['line']}  [{h['old']}]  {h['text']}")
    rec = [h for h in hits if h["state"] == "RECORD"]
    print(f"{len(hits)} hits in the files read; {len(cur)} CURRENT (read these, RESULTS.md included); "
          f"{len(rec)} RECORD (inside filed returns: kept as filed, correct them in that order's RESULTS.md)")
    for u in unread:
        print(f"UNREAD   {u}  (could not decode: not scanned)")
    print(f"read extensions: {' '.join(a.ext)}; {len(skipped)} files of other types not read"
          + (f" (e.g. {', '.join(skipped[:3])})" if skipped else "") + " (Kimi WO-X35 C2)")
    if unread:
        print(f"COVERAGE_INCOMPLETE: {len(unread)} files not read; a zero here is not 'no stale line'")
    return 1 if cur else (3 if unread else 0)


if __name__ == "__main__":
    sys.exit(main())
