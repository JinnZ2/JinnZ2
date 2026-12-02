#!/usr/bin/env python3
"""agent_preflight.py - stdlib + git. Checks AGENT_ROUTINE.md gates G1, G3 (local refs), G4, G5.

  python3 tools/agent_preflight.py REPO [--base main] [--remote origin]
                                   [--id-regex 'GAP-\\d+|NP-\\d+'] [--no-fetch]
  python3 tools/agent_preflight.py --selftest

Prints PASS or HOLD with one line per reason. Exit 0 PASS, 1 HOLD, 2 usage/git error.
Read-only: it fetches, it never commits, rebases or pushes.
"""
import argparse, os, re, subprocess, sys, tempfile

TRAILERS = ["Agent", "Model", "Session", "Based-on", "Scope", "Not-checked"]


def git(repo, *a, ok=False):
    r = subprocess.run(["git", "-C", repo, *a], capture_output=True, text=True)
    if r.returncode and not ok:
        raise RuntimeError(f"git {' '.join(a)}: {r.stderr.strip()}")
    return r.stdout.strip()


def check(repo, base="main", remote="origin", id_regex=None, fetch=True):
    holds, notes = [], []
    if fetch:
        git(repo, "fetch", "-q", remote, base, ok=True)
    head_ref = f"{remote}/{base}" if git(repo, "rev-parse", "-q", "--verify", f"{remote}/{base}", ok=True) else base
    mb = git(repo, "merge-base", "HEAD", head_ref, ok=True)
    tip = git(repo, "rev-parse", head_ref)
    branch = git(repo, "rev-parse", "--abbrev-ref", "HEAD")
    if branch in (base, "HEAD"):
        holds.append(f"on {branch}: work belongs on a branch")
    # G1
    if mb != tip:
        behind = git(repo, "rev-list", "--count", f"HEAD..{head_ref}")
        holds.append(f"G1 behind {head_ref} by {behind} commit(s): resync and re-read your scope")
    mine = set(filter(None, git(repo, "diff", "--name-only", f"{mb}..HEAD").splitlines())) if mb else set()
    if mb and mb != tip:
        theirs = set(filter(None, git(repo, "diff", "--name-only", f"{mb}..{head_ref}").splitlines()))
        both = sorted(mine & theirs)
        if both:
            holds.append("G1 paths changed on both sides: " + ", ".join(both[:10]))
    # G3 (local and fetched remote branches only)
    for ref in git(repo, "for-each-ref", "--format=%(refname:short)", f"refs/remotes/{remote}", "refs/heads").splitlines():
        if ref in (branch, head_ref, f"{remote}/HEAD", base, remote) or ref.endswith("/" + branch):
            continue
        rb = git(repo, "merge-base", ref, head_ref, ok=True)
        if not rb:
            continue
        other = set(filter(None, git(repo, "diff", "--name-only", f"{rb}..{ref}", ok=True).splitlines()))
        ov = sorted(mine & other)
        if ov:
            notes.append(f"G3 branch {ref} also touches: {', '.join(ov[:6])} (name it in the PR or reconcile)")
    # G4
    if id_regex and mb:
        rx = re.compile(id_regex)
        added = set(rx.findall("\n".join(l[1:] for l in git(repo, "diff", f"{mb}..HEAD").splitlines()
                                       if l.startswith("+") and not l.startswith("+++"))))
        removed = set(rx.findall("\n".join(l[1:] for l in git(repo, "diff", f"{mb}..HEAD").splitlines()
                                         if l.startswith("-") and not l.startswith("---"))))
        new_ids = added - removed
        if new_ids:
            pat = "|".join(re.escape(i) for i in sorted(new_ids))
            hits = git(repo, "grep", "-l", "-E", pat, head_ref, ok=True)
            if hits:
                holds.append(f"G4 id(s) already on {head_ref}: " + ", ".join(sorted(new_ids)[:10]) + f" in {hits.splitlines()[0]}…")
    # G5
    if mb:
        for sha in git(repo, "rev-list", f"{mb}..HEAD").splitlines():
            body = git(repo, "log", "-1", "--format=%B", sha)
            missing = [t for t in TRAILERS if not re.search(rf"^{t}:\s*\S", body, re.M)]
            if missing:
                holds.append(f"G5 commit {sha[:7]} missing trailer(s): {', '.join(missing)}")
            if re.search(r"Co-authored-by:.*users\.noreply\.github\.com", body, re.I):
                holds.append(f"G5 commit {sha[:7]} names a GitHub account as co-author; check it is a system that committed")
    return holds, notes


def selftest():
    d = tempfile.mkdtemp()
    run = lambda *a: subprocess.run(["git", "-C", d, *a], capture_output=True, check=True)
    run("init", "-q", "-b", "main"); run("config", "user.email", "t@t"); run("config", "user.name", "t")
    open(os.path.join(d, "a.txt"), "w").write("ID-001\n"); run("add", "."); run("commit", "-qm", "base")
    run("checkout", "-qb", "work")
    open(os.path.join(d, "a.txt"), "a").write("ID-001 again\n")
    run("commit", "-qam", "x\n\nAgent: t\nModel: t\nSession: none\nBased-on: x\nScope: a.txt\nNot-checked: none")
    h, _ = check(d, fetch=False, id_regex=r"ID-\d+")
    c1 = any(x.startswith("G4") for x in h)
    open(os.path.join(d, "b.txt"), "w").write("ok\n"); run("add", "."); run("commit", "-qm", "no trailers")
    h, _ = check(d, fetch=False)
    c2 = any(x.startswith("G5") for x in h)
    run("checkout", "-q", "main"); open(os.path.join(d, "a.txt"), "a").write("main moved\n"); run("commit", "-qam", "m")
    run("checkout", "-q", "work"); h, _ = check(d, fetch=False)
    c3 = any(x.startswith("G1") for x in h)
    ok = [c1, c2, c3]
    print(f"selftest: {len(ok)} checks, {ok.count(False)} failed")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    if sys.argv[1:2] == ["--selftest"]:
        sys.exit(selftest())
    p = argparse.ArgumentParser()
    p.add_argument("repo"); p.add_argument("--base", default="main"); p.add_argument("--remote", default="origin")
    p.add_argument("--id-regex"); p.add_argument("--no-fetch", action="store_true")
    a = p.parse_args()
    try:
        holds, notes = check(a.repo, a.base, a.remote, a.id_regex, not a.no_fetch)
    except RuntimeError as e:
        print("ERROR", e); sys.exit(2)
    print("HOLD" if holds else "PASS")
    for x in holds + notes:
        print(" -", x)
    print(" - G2 CI, G6 repo rules, G7 destructive ops, G8 user decisions: checked by the agent, not here")
    sys.exit(1 if holds else 0)
