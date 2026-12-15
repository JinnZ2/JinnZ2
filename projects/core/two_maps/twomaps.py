#!/usr/bin/env python3
"""twomaps.py - lookup and check for the two-maps registry (lived name vs official record).
Python 3 stdlib only; no network.
written by: Claude (claude-opus-5-5) · two-maps registry · 2026-12-07 · co-authored, CC0

usage:
  python3 twomaps.py find TERM        entries whose lived or official name, place or id contains TERM
  python3 twomaps.py check            every entry has every field, a known kind and state; ids unique
exit: find 0 found / 1 none (then: keep the person's name, look for both maps, ask once); check 0 clean / 1 problems
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KINDS = {"road", "exit", "place", "landmark", "water", "plant", "animal", "unit", "term", "institution", "other"}
STATES = {"OBSERVED", "PROPOSED", "UNKNOWN"}


def load(path=None):
    with open(path or os.path.join(HERE, "registry.json"), encoding="utf-8") as fh:
        return json.load(fh)


def find(reg, term):
    t = term.lower()
    keys = ("id", "lived_name", "official_name", "where")
    return [e for e in reg["entries"] if any(t in str(e.get(k, "")).lower() for k in keys)]


def check(reg):
    probs, ids = [], set()
    for i, e in enumerate(reg.get("entries", [])):
        for f in reg["fields"]:
            if f not in e or (isinstance(e[f], str) and not e[f].strip()):
                probs.append(f"entry {i}: missing {f}")
        if e.get("kind") not in KINDS:
            probs.append(f"entry {i}: kind {e.get('kind')!r} not in {sorted(KINDS)}")
        if e.get("state") not in STATES:
            probs.append(f"entry {i}: state {e.get('state')!r}")
        if e.get("id") in ids:
            probs.append(f"entry {i}: duplicate id {e.get('id')}")
        ids.add(e.get("id"))
    return probs


def main(argv):
    reg = load()
    if len(argv) >= 3 and argv[1] == "find":
        hits = find(reg, " ".join(argv[2:]))
        for e in hits:
            print(f"{e['id']}: lived '{e['lived_name']}' / official '{e['official_name']}' ({e['where']}) [{e['state']}]")
            print(f"    shows as: {e['how_it_shows']}")
        if not hits:
            print(f"not in the registry. Rule: {reg['reader_rule']}")
        return 0 if hits else 1
    if len(argv) >= 2 and argv[1] == "check":
        p = check(reg)
        print("\n".join(p) or "clean")
        return 1 if p else 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
