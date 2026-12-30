#!/usr/bin/env python3
"""owed_lists.py -- one short list of open lines per family, made from dispatch/orders/OWED.md.

    python3 tools/owed_lists.py --write    make or refresh dispatch/orders/open/<Family>.md
    python3 tools/owed_lists.py --check    exit 1 if a list and the board don't match; changes nothing

OWED.md stays the one source. The lists are copies of its open lines, word for word, and are never edited by hand.

What counts as open: a line that starts with "<Family> to do |" or "<Family> look |" and isn't struck, with the lines
under it. A line that starts with ~~ is finished. Lines under a finished line are finished too.
"EVERY ORDER, standing" is a rule, not an order, so it goes at the top and is not counted.

Stdlib only, no network. Status: PROPOSED. Co-authored, CC0.
Not established: that the board itself is right. The check compares the lists with the board and nothing else.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

BOARD = "dispatch/orders/OWED.md"
OUT = "dispatch/orders/open"
RAW = "https://raw.githubusercontent.com/JinnZ2/JinnZ2/main/"
FAMILIES = ("Kimi", "Grok", "Indus", "GLM", "Luna", "Gemini", "GPT", "Vibe", "Manus", "Jais", "DeepSeek", "Aisha")
# the board's opening lines that every family needs in a run, by their first word
RULES = ("labels", "how", "many", "apart", "name", "return")
# rule lines that stand inside a section and hold for the families named here
SECTION_RULES = {"Manus to do": ("Manus",), "Link-readers": ("Jais", "DeepSeek", "Aisha")}
SECTION_KEYS = ("how", "why", "return")

LABEL = re.compile(r"^(.+?) +(to do|look) *\|(.*)$")
KEY = re.compile(r"^([a-z]+) {2,}\S")
MADE = re.compile(r"^made from  .*$", re.M)
COMMIT = re.compile(r"^made from  dispatch/orders/OWED\.md on commit [0-9a-f]{40}( with the board change filed beside this list)?$")


def is_struck(line):
    return line.startswith("~~")


def parse(text):
    """-> (rules, standing, orders, strays, errors); the last two are lines no family's list can show."""
    rules, standing, orders = [], {f: [] for f in FAMILIES}, {f: [] for f in FAMILIES}
    notes = {f: [] for f in FAMILIES}
    strays, errors = [], []
    section, block = "", None              # block: the list that lines under the current line go to, or None
    for n, line in enumerate(text.split("\n"), 1):
        if line.startswith("## "):
            section, block = line[3:], None
        elif line.startswith("```") or not line.strip():
            block = None
        elif is_struck(line):
            if not line[2:3].isspace():     # a finished order: what stands under it is finished too
                block = None
            elif block is not None and not line.rstrip().endswith("~~"):
                block.append(line)          # part of an open order is struck and has a note after it
        elif line[0].isspace():
            if block is not None and line.strip() != "(no items yet)":
                block.append(line)
        else:
            block = None
            m, k = LABEL.match(line), KEY.match(line)
            if m and m.group(1) in FAMILIES:
                block = [line]
                kind = standing if m.group(3).strip().startswith("EVERY ORDER, standing") else orders
                kind[m.group(1)].append(block)
            elif m:
                strays.append((n, line))
            elif k and not section and k.group(1) in RULES:
                block = [line]
                rules.append(block)
            elif k and k.group(1) in SECTION_KEYS:
                who = next((v for s, v in SECTION_RULES.items() if section.startswith(s)), ())
                block = [line]
                for f in who:
                    notes[f].append(block)
            elif re.match(r"^\S+ (to ?do|looks?)\b", line, re.I) and "|" in line:
                errors.append((n, line))    # looks like a label and isn't one: no list would show it
    missing = [r for r in RULES if r not in {b[0].split()[0] for b in rules}]
    if missing:
        errors.append((0, "opening rule lines not found on the board: " + ", ".join(missing)))
    return rules, notes, standing, orders, strays, errors


def render(family, parsed, made):
    rules, notes, standing, orders = parsed[:4]
    blocks = orders[family]
    todo = sum(1 for b in blocks if LABEL.match(b[0]).group(2) == "to do")
    out = [f"# {family}: your open lines",
           "",
           "```text",
           f"open       {len(blocks)} ({todo} to do, {len(blocks) - todo} look)",
           made,
           "made by    tools/owed_lists.py. Copied word for word from the board. Never edit this file by hand",
           f"board      {RAW}{BOARD}",
           "           The board has every family's lines and the finished ones. If this list and the board differ, the board wins",
           "end        the last line of this file is END OF LIST. If you can't see it, your copy was cut off: say how far you got",
           "```",
           "",
           "## Rules that hold for every line",
           "```text"]
    for b in standing[family] + rules + notes[family]:
        out += b
    out += ["```", "", "## Open"]
    if blocks:
        out.append("```text")
        for b in blocks:
            out += b
        out.append("```")
    else:
        out.append("Nothing is open for you.")
    return "\n".join(out + ["", f"END OF LIST: {family}, {len(blocks)} open", ""])


def git(root, *a):
    p = subprocess.run(["git", "-C", str(root), *a], capture_output=True, text=True)
    return p.stdout.strip() if p.returncode == 0 else ""


def made_line(root):
    head = git(root, "rev-parse", "HEAD")
    if not re.fullmatch(r"[0-9a-f]{40}", head):
        raise SystemExit("owed_lists: no commit to name; run this inside a clone")
    same = git(root, "hash-object", BOARD) == git(root, "rev-parse", f"HEAD:{BOARD}")
    return f"made from  {BOARD} on commit {head}" + ("" if same else " with the board change filed beside this list")


def without_commit(text):
    return MADE.sub("made from", text, count=1)


def run(root, write, made=None):
    root = Path(root)
    text = (root / BOARD).read_text(encoding="utf-8")
    parsed = parse(text)
    strays, errors = parsed[4], parsed[5]
    for n, line in strays:
        print(f"NOTE   line {n} names no single family, so it is on no list: {line[:100]}")
    bad = [f"line {n} looks like a family's label and isn't one: {line[:100]}" if n else line for n, line in errors]
    folder = root / OUT
    if write and not bad:
        folder.mkdir(parents=True, exist_ok=True)
    for f in FAMILIES:
        path = folder / f"{f}.md"
        have = path.read_bytes().decode("utf-8", "replace") if path.is_file() else None
        want = render(f, parsed, "made from")
        fresh = have is not None and without_commit(have) == want
        if write and not bad and not fresh:    # a list whose lines didn't change keeps its file, so pull requests don't collide
            made = made or made_line(root)
            path.write_bytes(render(f, parsed, made).encode("utf-8"))
            print(f"WROTE  {OUT}/{f}.md  {len(parsed[3][f])} open")
        elif not write:
            if have is None:
                bad.append(f"{OUT}/{f}.md is missing")
            elif not fresh:
                a, b = without_commit(have).split("\n"), want.split("\n")
                i = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
                bad.append(f"{OUT}/{f}.md doesn't match the board, from its line {i + 1}")
            elif not COMMIT.match(MADE.search(have).group(0)):
                bad.append(f"{OUT}/{f}.md doesn't name the commit it was made from")
    if folder.is_dir():
        for p in sorted(folder.iterdir()):
            if p.name != "README.md" and p.name not in {f"{f}.md" for f in FAMILIES}:
                bad.append(f"{OUT}/{p.name} is no family's list")
    for b in bad:
        print(f"FAIL   {b}")
    if bad:
        print("To mend a list: python3 tools/owed_lists.py --write, then commit it with the board change.")
        return 1
    print("PASS   " + ", ".join(f"{f} {len(parsed[3][f])}" for f in FAMILIES))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--write", action="store_true")
    g.add_argument("--check", action="store_true")
    ap.add_argument("--root", default=str(Path(__file__).resolve().parents[1]))
    a = ap.parse_args(argv)
    return run(a.root, a.write)


if __name__ == "__main__":
    sys.exit(main())
