#!/usr/bin/env python3
"""clone_check.py - run BEFORE you count commits, or say how far behind or ahead something is. stdlib + git.

  python3 tools/clone_check.py [REPO] [--base main] [--head REF ...] [--remote origin]
  python3 tools/clone_check.py [REPO] --fix        fetch what is missing, then check again
  python3 tools/clone_check.py --selftest

A count is right only if the clone is FULL (no history cut off) and FRESH (its copy of the base is the
remote's head now). A shallow clone does not announce itself: git counts what it has and exits 0. This
prints a count only when both hold; otherwise it says NOT COUNTED, why, and the command that fixes it.

What is wrong on which clone (measured: audit/clone-register/README.md):
  shallow  behind reads too LOW or too HIGH; ahead reads too high, by thousands; a merge base can vanish
           ("refusing to merge unrelated histories"); a commit before the cut is never looked at
  stale    behind reads too low, and 0 behind can be false
  narrow   a one-branch clone (git clone --depth implies it) cannot say that a branch does not exist
One count survives a shallow clone: 0. A tip found inside cut history is inside the whole history too.
So 0 behind or 0 ahead is printed from a shallow clone, if it is fresh; no other number is.

Exit 0 every count printed; 1 something NOT COUNTED; 2 git or usage error.
Without --fix it only reads. --fix fetches; it never commits, merges, resets or pushes.
"""
import argparse, os, shutil, subprocess, sys, tempfile


def run(repo, *a):
    # history can also be cut or rewired by hand (git replace, a grafts file); read past both
    r = subprocess.run(["git", "--no-replace-objects", "-C", repo, *a], capture_output=True, text=True,
                       env=dict(os.environ, GIT_GRAFT_FILE=os.devnull))
    return r.returncode, r.stdout.strip(), r.stderr.strip()


def git(repo, *a):
    code, out, err = run(repo, *a)
    if code:
        raise RuntimeError(f"git {' '.join(a)}: {err}")
    return out


def remote_head(repo, remote, branch):
    """(sha, None) as the remote states it now, or (None, why it could not be read)."""
    code, out, err = run(repo, "ls-remote", remote, f"refs/heads/{branch}")
    if code:
        return None, (err.splitlines() or ["no answer"])[-1]
    return (out.split()[0], None) if out else (None, f"{remote} has no branch {branch}")


def freshness(repo, remote, branch):
    """(True, sha) if the local copy of the branch is the remote's head, else (False, reason)."""
    sha, why = remote_head(repo, remote, branch)
    if why:
        return False, f"cannot tell whether {remote}/{branch} is current: {why}"
    code, here, _ = run(repo, "rev-parse", "-q", "--verify", f"refs/remotes/{remote}/{branch}^{{commit}}")
    if code:
        return False, f"{remote}/{branch} is not in this clone"
    return (True, sha) if here == sha else (False, f"STALE: {remote}/{branch} here is {here[:10]}, the remote has {sha[:10]}")


def inspect(repo, base="main", remote="origin", heads=("HEAD",)):
    """Everything a caller needs, as a dict. `countable` is True only if every count is a number."""
    shallow = git(repo, "rev-parse", "--is-shallow-repository") == "true"
    _, spec, _ = run(repo, "config", "--get-all", f"remote.{remote}.fetch")
    fresh, detail = freshness(repo, remote, base)
    out = dict(shallow=shallow, narrow="refs/heads/*" not in spec, fresh=fresh, detail=detail, rows=[])
    base_ref = f"refs/remotes/{remote}/{base}"
    for name in heads:
        row = dict(head=name, sha=None, behind=None, ahead=None, merge_base=None, why=[])
        code, sha, _ = run(repo, "rev-parse", "-q", "--verify", f"{name}^{{commit}}")
        out["rows"].append(row)
        if code:
            row["why"].append("not in this clone")
            continue
        row["sha"] = sha
        if not fresh:
            row["why"].append(detail)
            continue
        if name.startswith(remote + "/"):          # a remote branch as the head: it can be stale too
            ok, why = freshness(repo, remote, name[len(remote) + 1:])
            if not ok:
                row["why"].append(why)
                continue
        behind, ahead = map(int, git(repo, "rev-list", "--left-right", "--count", f"{base_ref}...{sha}").split())
        mb = run(repo, "merge-base", base_ref, sha)[1] or None
        if shallow:
            row["behind"], row["ahead"] = (0 if behind == 0 else None), (0 if ahead == 0 else None)
            row["merge_base"] = mb if 0 in (behind, ahead) else None
            if None in (row["behind"], row["ahead"]):
                row["why"].append("SHALLOW: history is cut off")
        else:
            row["behind"], row["ahead"], row["merge_base"] = behind, ahead, mb
            if not mb:
                row["why"].append("no common history, and this clone is full: these really are unrelated")
    out["countable"] = all(r["behind"] is not None and r["ahead"] is not None for r in out["rows"])
    return out


def fix(repo, remote="origin"):
    args = ["fetch", "-q"] + (["--unshallow"] if git(repo, "rev-parse", "--is-shallow-repository") == "true" else [])
    git(repo, *args, remote, f"+refs/heads/*:refs/remotes/{remote}/*")


def report(repo, base, remote, state):
    say = lambda v: "NOT COUNTED" if v is None else str(v)
    print(f"clone:   {os.path.abspath(repo)}")
    print("history: " + ("SHALLOW, cut off" if state["shallow"] else "full"))
    print(f"{remote}/{base}: " + (f"fresh, {state['detail']}" if state["fresh"] else state["detail"]))
    if state["narrow"]:
        print("narrow:  only some branches are fetched here; do not say from this clone that a branch does not exist")
    for r in state["rows"]:
        print(f"{r['head']} {(r['sha'] or 'VOID')[:10]}: behind {say(r['behind'])}, ahead {say(r['ahead'])}, "
              f"merge base {(r['merge_base'] or 'VOID')[:10]}" + (" | " + "; ".join(r["why"]) if r["why"] else ""))
    if not state["countable"] or state["narrow"]:
        print(f"fix:     python3 {sys.argv[0]} {repo} --base {base} --fix"
              f"   (or: git fetch {'--unshallow ' if state['shallow'] else ''}{remote} '+refs/heads/*:refs/remotes/{remote}/*')")


def selftest():
    """One small history, read from a full, a shallow, a stale and a one-branch clone."""
    d = tempfile.mkdtemp()
    up, url, results = os.path.join(d, "up"), "file://" + os.path.join(d, "up"), []
    g = lambda *a, at=up: git(at, "-c", "user.name=t", "-c", "user.email=t@t", "-c", "commit.gpgsign=false", *a)
    commit = lambda text: g("commit", "-q", "--allow-empty", "-m", text)
    clone = lambda name, *a: (subprocess.run(["git", "clone", "-q", *a, url, os.path.join(d, name)], check=True,
                                             capture_output=True), os.path.join(d, name))[1]
    want = lambda label, ok: results.append((label, bool(ok)))
    pair = lambda s, i=0: (s["rows"][i]["behind"], s["rows"][i]["ahead"])
    try:
        subprocess.run(["git", "init", "-q", "-b", "main", up], check=True, capture_output=True)
        for i in range(10):
            commit(f"m{i}")
        g("checkout", "-q", "-b", "topic"); commit("t1"); commit("t2")
        g("checkout", "-q", "-b", "done", "main~4")
        g("checkout", "-q", "main")
        for i in range(20):
            commit(f"n{i}")
        H = ("origin/topic", "origin/done")
        full = clone("full")
        s = inspect(full, heads=H)
        want("full and fresh: the true counts, 20 behind and 2 ahead", pair(s) == (20, 2) and s["countable"])
        cut = clone("cut", "--depth", "5", "--no-single-branch")
        raw = git(cut, "rev-list", "--count", "origin/topic..origin/main")
        want(f"git itself says {raw} behind on the shallow clone and exits 0", raw != "20")
        s = inspect(cut, heads=H)
        want("shallow: no number is printed", pair(s) == (None, None) and not s["countable"])
        s = inspect(cut, heads=("origin/main",))
        want("shallow: 0 behind and 0 ahead still stand", pair(s) == (0, 0) and s["countable"])
        one = clone("one", "--depth", "1")
        s = inspect(one, heads=("origin/topic",))
        want("one-branch clone: says so, and the other branch is not in it", s["narrow"] and not s["countable"])
        fix(one)
        s = inspect(one, heads=H)
        want("--fix on a depth 1 clone gives the true counts", pair(s) == (20, 2) and not s["shallow"])
        git(full, "replace", "--graft", "origin/main~3")
        raw = subprocess.run(["git", "-C", full, "rev-list", "--count", "origin/topic..origin/main"],
                             capture_output=True, text=True).stdout.strip()
        want(f"history cut by hand with git replace: git says {raw}, this still says 20",
             raw != "20" and pair(inspect(full, heads=H)) == (20, 2))
        commit("main moved")
        s = inspect(full, heads=("origin/main", "origin/topic"))
        want("stale: 0 behind is not printed once the remote has moved", not s["countable"] and pair(s) == (None, None))
        fix(full)
        want("after a fetch: 21 behind", pair(inspect(full, heads=H)) == (21, 2))
        g("checkout", "-q", "topic"); commit("t3"); g("checkout", "-q", "main")
        want("a stale branch to compare is caught too", not inspect(full, heads=H)["countable"])
        git(full, "remote", "set-url", "origin", url + "-gone")
        want("remote out of reach: NOT COUNTED, never a number", not inspect(full)["countable"])
    finally:
        shutil.rmtree(d, ignore_errors=True)
    for label, ok in results:
        print(("ok   " if ok else "FAIL ") + label)
    bad = sum(not ok for _, ok in results)
    print(f"selftest: {len(results)} checks, {bad} failed")
    return 1 if bad else 0


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("repo", nargs="?", default=".")
    p.add_argument("--base", default="main")
    p.add_argument("--remote", default="origin")
    p.add_argument("--head", nargs="+", default=["HEAD"], help="refs or SHAs to compare with the base")
    p.add_argument("--fix", action="store_true", help="fetch the missing history and branches first")
    p.add_argument("--selftest", action="store_true")
    a = p.parse_args()
    if a.selftest:
        return selftest()
    try:
        if a.fix:
            fix(a.repo, a.remote)
        state = inspect(a.repo, a.base, a.remote, a.head)
    except (RuntimeError, OSError, ValueError) as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 2
    report(a.repo, a.base, a.remote, state)
    return 0 if state["countable"] else 1


if __name__ == "__main__":
    sys.exit(main())
