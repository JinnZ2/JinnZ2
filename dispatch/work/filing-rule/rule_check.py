#!/usr/bin/env python3
"""rule_check.py - stdlib + git. The machine-checkable part of dispatch/BUS.md B9 (steps a, b, c).

  git fetch origin '+refs/pull/*/head:refs/prx/*'
  python3 dispatch/work/filing-rule/rule_check.py CASES BASE_CARRIED BASE_OPEN OPEN_PRS

CASES     tsv: pr, head sha, set (carried | open), preflight conclusion as read from the GitHub API
OPEN_PRS  tsv: every PR open that day, not only the cases. Line 1 "# open PRs: <count GitHub gives>", then
          "pr  read  return_files": read is "ok" or why its files could not be read; files are space-separated
Checks: preflight success; every commit, merge commits included, names a model; return path absent from the base,
from the other cases and from every other open PR; merge conflicts, if any, only in dispatch/BUS_LOG.md.
Not checked here: the other trailers, and steps d (whole), e (private) and f (blind). Those need a reader.
Anything git or the list cannot answer stops the run or holds the row. It never passes. Read-only."""
import collections, importlib.util, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOP = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()

def load_g10():
    """The bus's own G10 reading, from tools/agent_preflight.py beside this file, so the two can't drift apart."""
    p = os.path.join(HERE, "..", "..", "..", "tools", "agent_preflight.py")
    spec = importlib.util.spec_from_file_location("agent_preflight", p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.g10_state

# g10_state() reads these as a name; they say that there is none
NO_NAME = re.compile(r"(void|unresolved|cannot|can't|could not|not|no model|withheld|undisclosed)\b|self-?report(ed)?\W*$", re.I)

def model_named(body, g10_state):
    m = re.search(r"^Model:[ \t]*(.*)$", body, re.M)
    return bool(m) and g10_state(body) == "NAMED" and not NO_NAME.match(m[1].strip())

def git(*a, ok=(0,)):
    # always from the repo root: git reads and prints paths relative to the current directory
    r = subprocess.run(["git", *a], capture_output=True, text=True, cwd=TOP)
    if r.returncode not in ok:
        sys.exit(f"STOP: git {' '.join(a)}: {r.stderr.strip()}")
    return r

def read_open(path):
    """{pr: [return files]} and the list of reasons that the set of open PRs is not complete."""
    lines = [l for l in open(path).read().split("\n") if l.strip()]
    m = re.fullmatch(r"# open PRs: (\d+)", lines[0].strip()) if lines else None
    if not m:
        sys.exit(f"STOP: {path}: line 1 is not '# open PRs: <count>'")
    files, gaps = {}, []
    for l in lines[2:]:
        n, read, *rest = l.split("\t")
        if n in files:
            gaps.append(f"PR {n} listed twice")
        files[n] = rest[0].split() if rest else []
        if read != "ok":
            gaps.append(f"files of PR {n} not read")
    if len(files) != int(m[1]):
        gaps.append(f"{len(files)} open PRs listed, GitHub counts {m[1]}")
    return files, gaps

def main():
    if len(sys.argv) != 5:
        sys.exit("STOP: usage: rule_check.py CASES BASE_CARRIED BASE_OPEN OPEN_PRS")
    f, bc, bo, op = sys.argv[1:]
    g10_state = load_g10()
    base = {"carried": bc, "open": bo}
    for b in base.values():
        git("rev-parse", "--verify", "--quiet", b + "^{commit}")
    rows = [l.split("\t") for l in open(f).read().split("\n")[1:] if l.strip()]
    others, gaps = read_open(op)
    paths, owner = {}, collections.defaultdict(set)
    for n, h, k, c in rows:
        paths[n] = git("diff", "--name-only", f"{base[k]}...{h}", "--", "dispatch/returns").stdout.split()
        for p in paths[n]:
            owner[p].add(n)
    for n in set(others) - set(paths):
        for p in others[n]:
            owner[p].add(n)
    tot = collections.Counter()
    for n, h, k, c in rows:
        why = [] if c == "success" else [f"a preflight {c or 'none'}"]
        for sha in git("rev-list", f"{base[k]}..{h}").stdout.split():
            if not model_named(git("log", "-1", "--format=%B", sha).stdout, g10_state):
                why.append(f"a model not named in {sha[:8]}")
        why += [f"b not checked: {g}" for g in gaps]
        if k == "open" and n not in others:
            why.append("b not checked: this PR is missing from the list of open PRs")
        for p in paths[n]:
            if git("cat-file", "-e", f"{base[k]}:{p}", ok=(0, 1, 128)).returncode == 0:
                why.append("b path already on base")
            if len(owner[p]) > 1:
                why.append("b path also in PR " + ", ".join(sorted(owner[p] - {n})))
        out = git("merge-tree", "--write-tree", "--name-only", "--no-messages", base[k], h, ok=(0, 1))
        conf = [x for x in out.stdout.split("\n")[1:] if x]
        if set(conf) - {"dispatch/BUS_LOG.md"}:
            why.append("c conflict outside BUS_LOG")
        tot["PASS" if not why else "HOLD"] += 1
        tot["conflict, BUS_LOG only" if conf and not set(conf) - {"dispatch/BUS_LOG.md"} else
            "conflict elsewhere" if conf else "no conflict"] += 1
        print(f"{n:>5} {k:<8} {'log-conflict' if conf else 'clean':<13}"
              f"{'PASS a b c' if not why else 'HOLD: ' + '; '.join(why)}")
    print("TOTAL", len(rows), dict(tot))
    print("d whole, e private, f blind: NOT CHECKED here. A PASS above is not a yes to merge")

if __name__ == "__main__":
    main()
