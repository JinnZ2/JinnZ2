#!/usr/bin/env python3
"""Make DOIS.tsv for WO-RETRACT1: every DOI written in this repo's .md, .json and .py files.

Run from the repo root, before this folder's own list exists or with it left out (it is):
    python3 dispatch/work/retract1/make_list.py > /tmp/DOIS.tsv
Reads tracked files only. No network. Standard library only.
"""
import re
import subprocess
import sys
import unicodedata
import urllib.parse

DOI = re.compile(r"(?<![\w.])10\.\d{4,9}/[^\s\"'<>`|,;{}*\\\]\[]+", re.I)
CUT = re.compile(r"(?:%22|%3E|&quot|&gt|&lt|\)\*|\)\.|→|·|…|–$|—)")
BROKEN = {"10.1006/anbe", "10.1109/jrd", "10.1038/41557"}      # cut off where they were written
PREPRINT = re.compile(r"10\.(48550|64898|21203|22541|31234|31223|31224|20944|2139|36227|60566)/"
                      r"|10\.5194/(egusphere|essd-2026)")
DEPOSIT = re.compile(r"10\.(5281|5061|6084|5066|17603|17605|18160|25923|13140|60752)/")
SKIP = "dispatch/work/retract1/", "dispatch/orders/WO-RETRACT1", "dispatch/returns/WO-RETRACT1/"


def clean(text):
    d = CUT.split(text)[0]
    d = urllib.parse.unquote(d)
    d = "".join(c for c in d if unicodedata.category(c) not in ("Cf", "So", "Co") and c not in "“”")
    d = d.split("~")[0].split("/suppl_file")[0]
    while True:
        n = d.rstrip(".:!?=~_-/")
        if n.endswith(")") and n.count("(") < n.count(")"):
            n = n[:-1]
        n = re.sub(r"(/full|/pdf|\.full|\.pdf)$", "", n)
        if n == d:
            break
        d = n
    d = d.lower().replace("10.1037//", "10.1037/")
    d = re.sub(r"(ycaf011)/\d+$", r"\1", d)                    # an Oxford page number, not part of the DOI
    d = re.sub(r"^(10\.1201/9781420040807-14)/.*", r"\1", d)   # a page title, not part of the DOI
    return re.sub(r"(10\.64898/[\d.]+)v\d+$", r"\1", d)


def kind(d):
    return "preprint" if PREPRINT.match(d) else "deposit" if DEPOSIT.match(d) else "published"


def main():
    files = subprocess.run(["git", "ls-files"], capture_output=True, text=True, check=True).stdout.split("\n")
    found = set()
    for f in files:
        if not f.endswith((".md", ".json", ".py")) or f.startswith(SKIP):
            continue
        try:
            with open(f, encoding="utf-8") as h:
                text = h.read()
        except (OSError, UnicodeDecodeError):
            continue
        found |= {clean(x) for x in DOI.findall(text)}
    found -= BROKEN
    for d in list(found):                                      # the same preprint with and without its version
        if re.search(r"/v\d+$", d) and d.rsplit("/", 1)[0] in found:
            # 10.22541 (ESS Open Archive, Authorea) registers the DOI with its /v1, so there the short form is the broken one
            found.discard(d.rsplit("/", 1)[0] if d.startswith("10.22541/") else d)
    order = {"published": 0, "preprint": 1, "deposit": 2}
    rows = sorted(found, key=lambda d: (order[kind(d)], d))
    print("n\tdoi\tkind")
    for i, d in enumerate(rows, 1):
        print(f"{i}\t{d}\t{kind(d)}")
    count = {k: sum(kind(d) == k for d in rows) for k in order}
    print(len(rows), count, file=sys.stderr)


if __name__ == "__main__":
    main()
