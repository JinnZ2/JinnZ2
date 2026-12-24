#!/usr/bin/env python3
"""rule_check.py - stdlib + git. The machine-checkable part of dispatch/BUS.md B9 (steps a, b, c).

  git fetch origin '+refs/pull/*/head:refs/prx/*'
  python3 dispatch/work/filing-rule/rule_check.py cases_2026-12-24.tsv BASE_CARRIED BASE_OPEN

Input: PR number, head sha, set (carried | open), preflight conclusion as read from the GitHub API.
Checks: preflight success; every commit's Model: trailer names a model; return path absent from the
base and from the other listed PRs; merge conflicts, if any, only in dispatch/BUS_LOG.md.
Not checked here: the other trailers, and steps d (read), e (private) and f (blind). Those need a reader.
Read-only."""
import collections, re, subprocess, sys

TOP = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()

def git(*a):
    # always from the repo root: git reads and prints paths relative to the current directory
    return subprocess.run(["git", *a], capture_output=True, text=True, cwd=TOP)

def main():
    f, bc, bo = sys.argv[1:4]
    base = {"carried": bc, "open": bo}
    rows = [l.rstrip("\n").split("\t") for l in open(f)][1:]
    paths, owner = {}, collections.defaultdict(set)
    for n, h, k, c in rows:
        r = git("diff", "--name-only", f"{base[k]}...{h}", "--", "dispatch/returns")
        if r.returncode:
            sys.exit(f"PR {n}: {r.stderr.strip()}")
        paths[n] = r.stdout.split()
        for p in paths[n]:
            owner[p].add(n)
    # PR 979 is code plus a return, so it is not a case, but its return path counts for step b
    for p in git("diff", "--name-only", f"{bo}...refs/prx/979", "--", "dispatch/returns").stdout.split():
        owner[p].add("979")
    tot = collections.Counter()
    for n, h, k, c in rows:
        why = [] if c == "success" else [f"a preflight {c or 'none'}"]
        for sha in git("rev-list", "--no-merges", f"{base[k]}..{h}").stdout.split():
            m = re.search(r"^Model:[ \t]*(.*)$", git("log", "-1", "--format=%B", sha).stdout, re.M)
            if not m or re.search(r"unknown|unresolved|cannot|^\s*$", m[1], re.I):
                why.append(f"a model not named in {sha[:8]}")
        for p in paths[n]:
            if git("cat-file", "-e", f"{base[k]}:{p}").returncode == 0:
                why.append("b path already on base")
            if len(owner[p]) > 1:
                why.append("b path also in PR " + ", ".join(sorted(owner[p] - {n})))
        out = git("merge-tree", "--write-tree", "--name-only", "--no-messages", base[k], h)
        if out.returncode not in (0, 1):
            sys.exit(f"PR {n}: {out.stderr.strip()}")
        conf = [x for x in out.stdout.split("\n")[1:] if x]
        if set(conf) - {"dispatch/BUS_LOG.md"}:
            why.append("c conflict outside BUS_LOG")
        tot["PASS" if not why else "HOLD"] += 1
        tot["conflict, BUS_LOG only" if conf and not set(conf) - {"dispatch/BUS_LOG.md"} else
            "conflict elsewhere" if conf else "no conflict"] += 1
        print(f"{n:>5} {k:<8} {'log-conflict' if conf else 'clean':<13}"
              f"{'PASS a b c' if not why else 'HOLD: ' + '; '.join(why)}")
    print("TOTAL", len(rows), dict(tot))

if __name__ == "__main__":
    main()
