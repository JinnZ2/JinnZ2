#!/usr/bin/env python3
"""method_draw.py: chance decides which family takes which method. Rules: dispatch/METHOD_DRAW.md.

    python3 tools/method_draw/method_draw.py --seed SHA --method M1 --method M2 \\
        --family Grok --family Kimi --family "Indus:-M2"

"Indus:-M2" means Indus said before the draw that it can't run M2 (several: "Indus:-M2,M3").
Only families that already said yes go in. Same seed and same lists give the same draw, whatever order they are
typed in. Python 3 standard library, no network.

SHA is the full 40-character commit that put the lists on main, in lower case; a second round adds "|round 2". Any
other seed needs --practice, and the output then says PRACTICE: a seed someone picked can be tried until it suits.
Names: spaces at the ends are dropped and a run of spaces counts as one, the same way everywhere; no '|', ',' or ':-'.

How the draw is made, so it can be redone by hand with sha256sum:
  try 1: sort the families by sha256("SEED|1|family|NAME") and the methods by sha256("SEED|1|method|NAME").
         Deal the methods round the families, first to first, and start over when the methods run out.
  If a family got a method it can't run, the whole try is dropped and try 2 is made with "SEED|2|...", and so on.
  The first try with no such clash is the draw. Nothing is swapped by hand. A method nobody can run is taken
  out before the first deal and named.

written by: Claude (Anthropic family, self-report) · method draw · 2026-12-28 · co-authored, CC0
"""
import argparse
import hashlib
import re
import sys
import unicodedata

MAX_TRIES = 100000
SEED = re.compile(r"[0-9a-f]{40}(\|round [2-9])?")


def _key(*parts):
    return hashlib.sha256("|".join(parts).encode("utf-8")).hexdigest()


def _name(n):
    return " ".join(unicodedata.normalize("NFC", n).split())


def _names(names, what):
    out = [_name(n) for n in names]
    if not out or any(not n or re.search(r"[|,]|:-", n) for n in out):
        raise ValueError(f"every {what} needs a name, without '|', ',' or ':-'")
    if len({n.casefold() for n in out}) != len(out):
        raise ValueError(f"a {what} is listed twice")
    return out


def draw(seed, methods, families, practice=False):
    """families: {name: set of methods it can't run}. Returns (tries used, {family: method}, methods nobody took).
    The seed is a full commit SHA here too. practice=True takes any seed, and what comes out is not a draw."""
    if not seed or seed != _name(seed):
        raise ValueError("no seed, or stray spaces in it: it is fixed and written down before the draw")
    if not practice and not SEED.fullmatch(seed):
        raise ValueError("the seed is not a full commit SHA in lower case (a second round adds '|round 2'); "
                         "to try the tool out, add --practice, or practice=True from Python")
    methods = _names(methods, "method")
    families = dict(zip(_names(families, "family"), ({_name(c) for c in cant} for cant in families.values())))
    for f, cant in families.items():
        if cant - set(methods):
            raise ValueError(f"{f} can't run {sorted(cant - set(methods))}, which is not on the method list")
        if cant >= set(methods):
            raise ValueError(f"{f} can't run any listed method, so it isn't in this draw")
    runnable = [m for m in methods if any(m not in cant for cant in families.values())]
    for k in range(1, MAX_TRIES + 1):
        fs = sorted(families, key=lambda f: _key(seed, str(k), "family", f))
        ms = sorted(runnable, key=lambda m: _key(seed, str(k), "method", m))
        got = {f: ms[i % len(ms)] for i, f in enumerate(fs)}
        if all(m not in families[f] for f, m in got.items()):
            return k, got, [m for m in methods if m not in got.values()]
    raise ValueError(f"no draw fits in {MAX_TRIES} tries: too many can't-run entries for an even deal")


def main(argv=None):
    p = argparse.ArgumentParser(description="Draw which family takes which method (dispatch/METHOD_DRAW.md)")
    p.add_argument("--seed", required=True, help="the full SHA of the commit that put the lists on main")
    p.add_argument("--practice", action="store_true", help="allow any seed; the output says PRACTICE")
    p.add_argument("--method", action="append", required=True)
    p.add_argument("--family", action="append", required=True, help='NAME or "NAME:-M2,M3" for methods it can\'t run')
    a = p.parse_args(argv)
    try:
        names, fams = [], {}
        for x in a.family:
            name, _, cant = x.partition(":-")
            names.append(name)
            fams[_name(name)] = {_name(c) for c in cant.split(",") if c.strip()}
        _names(names, "family")
        k, got, left = draw(a.seed, a.method, fams, a.practice)
    except ValueError as e:
        print(f"NO DRAW: {e}", file=sys.stderr)
        return 2
    if a.practice:
        print("PRACTICE  not a draw: the seed was picked by hand")
    print(f"seed      {a.seed}")
    print(f"methods   {', '.join(sorted(map(_name, a.method)))}")
    limits = {f: f" (can't run {', '.join(sorted(c))})" if c else "" for f, c in fams.items()}
    print("families  " + ", ".join(f + limits[f] for f in sorted(fams)))
    print(f"try       {k}")
    for f in sorted(got):
        print(f"DRAWN     {f} -> {got[f]}")
    for m in left:
        print(f"NOT RUN   {m}: nobody drew it")
    return 0


if __name__ == "__main__":
    sys.exit(main())
