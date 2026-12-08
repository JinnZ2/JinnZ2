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
It finds text, not meaning: a reworded copy of the old claim is not found (GPT WO-X25: no semantic entailment).

usage:
  python3 stale_scan.py ROOT --old "TEXT" [--old "TEXT2"] [--ext .md .py .json .txt]
  python3 stale_scan.py ROOT --corrections FILE.json     [{"old": "...", "new": "...", "note": "..."}]
exit: 0 no CURRENT hits; 1 CURRENT hits; 2 usage error
"""
import argparse
import json
import os
import sys

MARKERS = ("superseded", "wrong", "corrected", "withdrawn", "earlier text", "kept as history", "historical",
           "was wrong", "retired", "replaced", "stale", "found wrong", "old line", "no longer")
SKIP_DIRS = {".git", "__pycache__", "node_modules"}
RECORD_DIR = os.path.join("dispatch", "returns")   # returns are records: reported as RECORD, never edited
SELF = {"stale_scan.py", "test_dispatchtools.py"}   # the scanner does not read its own source and fixtures


def scan(root, olds, exts=(".md", ".py", ".json", ".txt", ".sh")):
    hits = []
    for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns if d not in SKIP_DIRS]
        for fn in fns:
            if not fn.endswith(tuple(exts)) or fn in SELF:
                continue
            path = os.path.join(dp, fn)
            try:
                with open(path, encoding="utf-8") as fh:
                    lines = fh.read().splitlines()
            except (UnicodeDecodeError, OSError):
                continue
            for i, line in enumerate(lines, 1):
                low = line.lower()
                for old in olds:
                    if old.lower() in low:
                        rel = os.path.relpath(path, root)
                        if any(m in low for m in MARKERS):
                            state = "MARKED"
                        elif rel.startswith(RECORD_DIR) and not rel.endswith("RESULTS.md"):
                            state = "RECORD"     # inside a family's return: kept as filed; correct it in RESULTS.md
                        else:
                            state = "CURRENT"
                        hits.append({"file": os.path.relpath(path, root), "line": i, "old": old,
                                     "state": state, "text": line.strip()[:200]})
    return hits


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("root")
    ap.add_argument("--old", action="append", default=[])
    ap.add_argument("--corrections")
    ap.add_argument("--ext", nargs="*", default=[".md", ".py", ".json", ".txt", ".sh"])
    a = ap.parse_args(argv)
    olds = list(a.old)
    if a.corrections:
        olds += [c["old"] for c in json.load(open(a.corrections))]
    if not olds:
        ap.error("give --old or --corrections")
    hits = scan(a.root, olds, a.ext)
    cur = [h for h in hits if h["state"] == "CURRENT"]
    for h in hits:
        print(f"{h['state']:8} {h['file']}:{h['line']}  [{h['old']}]  {h['text']}")
    rec = [h for h in hits if h["state"] == "RECORD"]
    print(f"{len(hits)} hits in the whole tree; {len(cur)} CURRENT (read these, RESULTS.md included); "
          f"{len(rec)} RECORD (inside filed returns: kept as filed, correct them in that order's RESULTS.md)")
    return 1 if cur else 0


if __name__ == "__main__":
    sys.exit(main())
