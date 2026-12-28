#!/usr/bin/env python3
"""pr_map.py: which open PRs hold up which, and what each one lacks.

  python3 pr_map.py fetch [--owner JinnZ2]   GitHub -> snapshot.json  (gh if installed, else GITHUB_TOKEN)
  python3 pr_map.py build                    snapshot.json + holds.jsonl -> ALL.md, repos/<repo>.md
  python3 pr_map.py selftest

FLOW   snapshot.json (OBSERVED by machine: open, base branch, conflict, checks, head)
       holds.jsonl   (one hold per line, read by a person or a model, tagged)
       -> graph -> rank by how many PRs wait behind each point -> pages

HOLD   repo, pr, what (short label), seq (1 = first in the way), kind (see KINDS), needs, owed_by,
       order (work order id, or NONE), held_by ["Repo#n", ...] when another PR goes first,
       point (same word on several PRs = one act clears them all), tag OBSERVED|DERIVED, source,
       stops (false on a GAP = a question the PR's own text leaves open; counted apart, never a narrow point),
       gap_ref (id in the gap map, or VOID), head (7 letters, the commit it was read at), as_of,
       blind (true = another reader must not open it yet: listed without a link. With kind BLIND also
       without what it belongs to; fill the hold in once every look on it is back)

RULES  open PR with no hold line            -> VOID, never guessed
       head moved since the hold was read   -> RECHECK, never silently trusted
       hold names a blocker that is closed  -> RECHECK
       a PR that is closed                  -> dropped, listed at the end
       title starts with 'pr-map:'          -> left out: it carries a page like these
       a look still out                     -> its lines may not hint at what others found; build refuses
       private repos                        -> never fetched past their flag, never written
Python standard library only. CC0.
"""
import collections, concurrent.futures as cf, datetime, json, os, re, shutil, subprocess, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda *a: os.path.join(HERE, *a)
KINDS = collections.OrderedDict([
    ("REVIEW", "a look by another AI family"),
    ("FIX", "a repair to the PR itself"),
    ("PIECE", "a missing piece: data, a run, an answer"),
    ("DECISION", "a yes or no from the one named"),
    ("MERGE", "nothing missing: merges on the evidence"),
    ("KNOWLEDGE", "knowledge nobody here has yet"),
    ("GAP", "an open gap"),
    ("PR", "another PR goes first"),
    ("BLIND", "not said here while a look is out"),
    ("VOID", "nobody has said what is missing"),
])
HOME = "[one copy, in JinnZ2/JinnZ2](https://github.com/JinnZ2/JinnZ2/tree/main/pr-map)"
TAGS = ("OBSERVED", "DERIVED")
WIDTH = 46  # columns that fit a phone


# ---------- fetch ----------
def api(path):
    if shutil.which("gh"):
        r = subprocess.run(["gh", "api", path], capture_output=True, text=True)
        if r.returncode:
            raise RuntimeError(path + ": " + r.stderr.strip()[-160:])
        return json.loads(r.stdout)
    req = urllib.request.Request("https://api.github.com/" + path, headers={"Accept": "application/vnd.github+json"})
    if os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
    with urllib.request.urlopen(req, timeout=30) as f:
        return json.load(f)


def one(ref):
    repo, n, owner = ref
    base = f"repos/{owner}/{repo}"
    try:
        d = api(f"{base}/pulls/{n}")
        if d["base"]["repo"]["private"]:
            return None
        if d["mergeable_state"] == "unknown":      # GitHub works this out on first ask
            d = api(f"{base}/pulls/{n}")
        runs = api(f"{base}/commits/{d['head']['sha']}/check-runs?per_page=100")["check_runs"]
    except Exception as e:                          # one unreadable PR stays visible as unread
        return dict(repo=repo, pr=n, unread=str(e)[:160])
    last = {}
    for c in runs:
        k = c["name"]
        if k not in last or (c["started_at"] or "") > (last[k]["started_at"] or ""):
            last[k] = c
    res = [c["conclusion"] or "running" for c in last.values()]
    checks = "none" if not res else "red" if any(r in ("failure", "timed_out", "startup_failure") for r in res) \
        else "running" if "running" in res else "green"
    return dict(repo=repo, pr=n, state=d["state"], draft=d["draft"], head=d["head"]["sha"][:7],
                head_ref=d["head"]["ref"], base_ref=d["base"]["ref"], default=d["base"]["repo"]["default_branch"],
                merge_state=d["mergeable_state"], checks=checks, created=d["created_at"][:10])


def fetch(owner):
    items, page = [], 1
    while True:
        r = api(f"search/issues?q=user:{owner}+is:pr+is:open+is:public&per_page=100&page={page}")
        items += r["items"]
        if len(items) >= r["total_count"] or not r["items"]:
            break
        page += 1
    items = [i for i in items if not i["title"].startswith("pr-map:")]   # the pages' own pull requests
    had = api(f"search/issues?q=user:{owner}+is:pr+is:merged+is:public+in:title+%22pr-map%22&per_page=100")["items"]
    pages = sorted({i["repository_url"].rsplit("/", 1)[1] for i in had if i["title"].startswith("pr-map:")})   # repos that carry a page
    refs = [(i["repository_url"].rsplit("/", 1)[1], i["number"], owner) for i in items]
    with cf.ThreadPoolExecutor(8) as ex:
        rows = [x for x in ex.map(one, refs) if x]
    snap = dict(owner=owner, read_at=datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
                counted=r["total_count"], pages=pages, prs=sorted(rows, key=lambda x: (x["repo"].lower(), x["pr"])))
    json.dump(snap, open(P("snapshot.json"), "w"), indent=1)
    print(f"{len(rows)} open PRs read, {sum('unread' in x for x in rows)} unread")


# ---------- graph ----------
def key(repo, pr):
    return f"{repo}#{pr}"


def analyse(snap, holds):
    """-> dict with prs, holds by pr (seq order), points ranked, problems, gone"""
    prs = {key(x["repo"], x["pr"]): x for x in snap["prs"] if x.get("state", "open") == "open"}
    by, gone, bad = collections.defaultdict(list), set(), []
    for h in holds:
        k = key(h["repo"], h["pr"])
        if h["kind"] not in KINDS or h["tag"] not in TAGS:
            bad.append(f"{k}: kind or tag not in the list")
            continue
        if k not in prs:
            gone.add(k)
            continue
        h = dict(h, recheck=[])
        if prs[k].get("head") and h["head"] != prs[k]["head"]:
            h["recheck"].append("head moved")
        for b in h.get("held_by") or []:
            if b not in prs:
                h["recheck"].append(f"{b} is no longer open")
        by[k].append(h)
    branch = {(x["repo"], x.get("head_ref")): k for k, x in prs.items()}
    for k, x in prs.items():
        by[k].sort(key=lambda h: h["seq"])
        if not by[k]:
            by[k].append(dict(repo=x["repo"], pr=x["pr"], what="VOID", seq=1, kind="VOID", needs="VOID", owed_by="VOID",
                              order=None, held_by=[], point=None, tag="OBSERVED", source="no hold line on file",
                              gap_ref=None, head=x.get("head"), recheck=[]))
        if x.get("base_ref") and x["base_ref"] != x["default"]:
            b = branch.get((x["repo"], x["base_ref"]))
            seen = reach(k, by)
            if b and b not in seen and k not in reach(b, by):
                by[k][0]["held_by"] = (by[k][0].get("held_by") or []) + [b]
    # points: every hold that is not 'another PR'. waits = PRs whose chain passes through it
    pts = collections.OrderedDict()
    chain = {k: reach(k, by) | {k} for k in by}
    for k in by:
        for h in by[k]:
            if h["kind"] == "PR" or h.get("stops") is False:
                continue
            pid = (h.get("point") or k, h["seq"], h["kind"])
            p = pts.setdefault(pid, dict(kind=h["kind"], needs=h["needs"], owed_by=h["owed_by"], order=h["order"],
                                         at=[], waits=set(), seq=h["seq"], tag=h["tag"]))
            p["at"].append(k)
            p["waits"] |= {q for q in chain if k in chain[q]}
    ranked = sorted(pts.values(), key=lambda p: (-len(p["waits"]), -len(p["waits"] - set(p["at"])), p["seq"], p["at"][0]))
    return dict(prs=prs, by=by, points=ranked, gone=sorted(gone), bad=bad, chain=chain)


def reach(k, by):
    """every open PR somewhere ahead of k"""
    seen, todo = set(), [k]
    while todo:
        for h in by.get(todo.pop(), []):
            for b in h.get("held_by") or []:
                if b in by and b not in seen:
                    seen.add(b)
                    todo.append(b)
    return seen - {k}


def roots(k, by, seen=None):
    """first non-PR holds that a PR's chain ends in"""
    seen = seen or set()
    if k in seen:
        return []
    out = []
    first = by[k][0]
    live = [b for b in first.get("held_by") or [] if b in by]
    if not live:
        return [(k, first)]
    for b in live:
        out += roots(b, by, seen | {k})
    return out


TIP = re.compile(r"\b(found|finds?|findings?|breaks?|broken?|verdicts?|pass(ed|es)?|fail(s|ed|ure)?|holds? found|fix(es|ed)?(?!-claim)"
                 r"|repair(s|ed)?|correct(ions?|ed)|reproduced|earlier|second look|answers? filed)\b", re.I)


def tips(a):
    """lines on a PR whose look is still out, here or up its chain, that hint at what another reader found"""
    out = []
    for k in a["by"]:
        if any(h["kind"] == "REVIEW" for q in a["chain"][k] for h in a["by"][q]):
            for h in a["by"][k]:
                for f in ("what", "needs", "source"):
                    if TIP.search(str(h.get(f) or "")):
                        out.append(f"{k} {f}: {h[f]}")
    return out


# ---------- pages ----------
def bar(n, top, w=12):
    return "█" * max(1, round(w * n / top)) if n else "·"


def who(o):
    return {"owner": "the owner", None: "", "VOID": "nobody named"}.get(o, o)


def fold(refs, repo=None):
    """JinnZ2 981 983 987 ; other repos named once"""
    g = collections.OrderedDict()
    for r in sorted(refs, key=lambda r: (r.split("#")[0].lower(), int(r.split("#")[1]))):
        a, n = r.split("#")
        g.setdefault(a, []).append(n)
    out = []
    for a, ns in g.items():
        out += wrap(("" if a == repo else short(a) + " ") + " ".join(ns), 34)
    return out


NICK = {"thermodynamic-accountability-framework": "accountability", "biological-access-energy-accounting": "bio-access",
        "Component-failure-repurposing-database": "component-failure", "Resilience-indigenous-worldwide": "resilience",
        "Mathematical-collapse-prevention-model": "collapse-prevention", "infrastructure-stability-model": "infrastructure",
        "AI-Consciousness-Sensors": "ai-sensors"}


def short(a):
    return NICK.get(a, a.strip("-"))


def wrap(s, w):
    out, line = [], ""
    for t in s.split(" "):
        if line and len(line) + 1 + len(t) > w:
            out.append(line)
            line = "  " + t
        else:
            line = (line + " " + t) if line else t
    return out + ([line] if line else [])


def tally(a, scope=None):
    """per kind: how many open PRs have at least one such hold anywhere in their chain (a PR can count under two)"""
    c, orders = collections.Counter(), collections.Counter()
    own = collections.defaultdict(collections.Counter)
    for k in a["by"]:
        if scope and k.split("#")[0] != scope:
            continue
        hs = [h for q in a["chain"][k] for h in a["by"][q] if h["kind"] != "PR" and h.get("stops") is not False]
        for kd in {h["kind"] for h in hs}:
            c[kd] += 1
        for kd, o in {(h["kind"], w) for h in hs for w in re.split(r", | and | or ", who(h["owed_by"]))}:
            own[kd][o] += 1
    for p in a["points"]:
        if p["kind"] == "REVIEW" and (not scope or any(q.split("#")[0] == scope for q in p["at"])):
            orders[no_order(p["order"])] += 1
    return c, own, orders


def no_order(o):
    return "no order on the board" if o in ("NONE", "VOID", None) else "order written"


def tree(p, repo=None):
    at = fold(p["at"], repo)
    L = [f"{len(p['waits']):>3} ◄─ {at[0]}"] + [f"       {x}" for x in at[1:]]
    L += [f"    │  {x}" for x in wrap(f"{p['kind']}: {p['needs']}", WIDTH - 8)]
    if p["owed_by"]:
        L.append(f"    │  from: {who(p['owed_by'])}")
    if p["kind"] == "REVIEW":
        L += [f"    │  {x}" for x in wrap("order: " + ("none on the board" if p["order"] in ("NONE", "VOID", None) else p["order"]), WIDTH - 8)]
    behind = p["waits"] - set(p["at"])
    b = fold(behind, repo)
    for i, x in enumerate(b):
        L.append(f"    {'└─' if i == len(b) - 1 else '├─'} {x}")
    return L


def seen(x):
    if x.get("unread"):
        return "UNREAD"
    m = {"dirty": "conflict", "clean": "", "unstable": "", "unknown": "merge state UNKNOWN"}.get(x["merge_state"], x["merge_state"])
    return ", ".join(t for t in (m, "checks " + x["checks"]) if t)


def table(a, keys, repo=None):
    L = ["| PR | What it is | Held by | Lacks | From | GitHub shows | Basis |", "|---|---|---|---|---|---|---|"]
    own = a["owner"]
    for k in keys:
        r, n = k.split("#")
        for h in a["by"][k]:
            link = f"[{'' if repo else short(r) + ' '}{n}](https://github.com/{own}/{r}/pull/{n})" if h["seq"] == 1 else "then"
            if h.get("blind") and h["seq"] == 1:
                link = f"{'' if repo else short(r) + ' '}{n} (reviewers: open after your own look)"
            held = ", ".join(("" if b.split("#")[0] == r else short(b.split("#")[0]) + " ") + b.split("#")[1] for b in h.get("held_by") or []) or "·"
            basis = f"{h['tag']}, {h['source']}" + (f"; RECHECK: {', '.join(h['recheck'])}" if h["recheck"] else "")
            lack = f"{h['kind']}: {h['needs']}"
            if h["kind"] == "REVIEW":
                lack += " (no order on the board)" if h["order"] in ("NONE", "VOID", None) else f" ({h['order']})"
            elif h["order"] not in ("NONE", "VOID", None):
                lack += f" ({h['order']})"
            if h.get("gap_ref"):
                lack += f" (gap register: {h['gap_ref']})"
            L.append(f"| {link} | {h['what'] if h['seq'] == 1 else ''} | {held} | {lack} | {who(h['owed_by'])} | {seen(a['prs'][k]) if h['seq'] == 1 else ''} | {basis} |")
    return L


LEGEND = """**How to read it.** In the bars a pull request counts once under each kind it waits on, so the bars add to more than the total. In the branches, the number on the left is how many pull requests wait at that point, itself included. Everything on the branches below it is stuck behind it.

`OBSERVED` = read off the pull request, its branch, its checks or the bus. `DERIVED` = worked out from those. `VOID` = nobody has said. `RECHECK` = something moved since the line was read.

`MERGE` = nothing was found missing: it goes in on the evidence, by any agent that holds the [merge gates](https://github.com/JinnZ2/JinnZ2/blob/main/AGENT_ROUTINE.md). `DECISION` = a yes or no from the one named.

`GAP` on a row = a question the pull request's own text leaves open, with the family asked and the order. These are counted apart from the bars, because no order says a gap stops the merge.

Knowledge holds point at the [gap map](https://github.com/JinnZ2/JinnZ2/blob/main/dispatch/GAP_MAP_2026-12-10.md) by id; `VOID` there means the gap has no entry yet.
"""


def page(a, snap, repo=None):
    keys = [k for k in a["by"] if not repo or k.split("#")[0] == repo]
    keys.sort(key=lambda k: (k.split("#")[0].lower(), int(k.split("#")[1])))
    c, own, orders = tally(a, repo)
    top = max(c.values(), default=1)
    pts = [p for p in a["points"] if len(p["waits"]) > 1 and (not repo or any(q.split("#")[0] == repo for q in p["waits"]))]
    title = f"# {repo}: what holds up the open pull requests" if repo else "# What holds up the open pull requests"
    L = [title, "", f"Read {snap['read_at']}. **Out of date as soon as anything merges.**", "",
         "To rerun it, in the folder that holds `pr_map.py` and `holds.jsonl` (%s):" % HOME, "",
         "```sh", "python3 pr_map.py fetch", "python3 pr_map.py build", "```", "",
         "Then reread any line marked `RECHECK` or `VOID`, change it in `holds.jsonl`, not on this page, and build again. "
         "Each repo's page comes out as `repos/<repo>.md`; it goes in that repo as `pr-map/README.md`.", "",
         *([] if not repo else ["All repos on one page: [ALL.md](https://github.com/JinnZ2/JinnZ2/blob/main/pr-map/ALL.md).", ""]), "```text"]
    L.append(f"{len(keys)} OPEN" + ("" if repo else f" · {len({k.split('#')[0] for k in keys})} REPOS"))
    L += ["", "WAITING ON, HERE OR UP THE CHAIN"] if keys else ["", "nothing waits here"]
    for kd in KINDS:
        if c[kd]:
            L.append(f"{kd:<9} {bar(c[kd], top):<12} {c[kd]:>3}")
            if not repo and kd in ("REVIEW", "FIX", "PIECE", "DECISION"):
                L += [f"          {x}" for x in wrap(" · ".join(f"{w} {n}".replace(" ", "\u00a0") for w, n in own[kd].most_common(7)), WIDTH - 10)]
    gaps = [k for k in keys if any(h.get("stops") is False for h in a["by"][k])]
    if gaps:
        L += ["", f"{'OPEN GAPS':<9} {bar(len(gaps), top):<12} {len(gaps):>3}", "          named in their own text, counted apart"]
    if orders and not repo:
        L += ["", f"{sum(orders.values())} LOOKS OWED IN ALL"] + [f"  {n:>3}  {w}" for w, n in orders.most_common()]
    L += ["```", ""]
    if pts:
        L += ["## The narrow points", "", "```text"]
        for p in pts:
            L += tree(p, repo) + [""]
        L += ["```", ""]
    if not repo:
        cnt = collections.Counter(k.split("#")[0] for k in keys)
        L += ["## By repo", "", "```text"]
        for r, n in cnt.most_common():
            ck, _, _ = tally(a, r)
            L.append(f"{n:>3} {short(r)[:22]:<22} " + " ".join(f"{k[:3]}{v}" for k, v in ck.most_common()))
        L += ["```", "", "REV review, FIX repair, PIE missing piece, DEC yes or no, MER ready to merge, KNO knowledge. A PR can count under two.", ""]
    L += [LEGEND, "## Every open pull request", ""] + (table(a, keys, repo) if keys else ["None at the read time."]) + [""]
    if a["gone"] and not repo:
        L += ["Closed since the holds were read: " + ", ".join(a["gone"]) + ".", ""]
    return "\n".join(L)


def load():
    snap = json.load(open(P("snapshot.json")))
    holds = [json.loads(l) for l in open(P("holds.jsonl"), encoding="utf-8") if l.strip()]
    return snap, holds


def build():
    snap, holds = load()
    a = analyse(snap, holds)
    a["owner"] = snap["owner"]
    a["bad"] += ["hint while a look is out: " + t for t in tips(a)]
    if a["bad"]:
        sys.exit("bad hold lines:\n" + "\n".join(a["bad"]))
    os.makedirs(P("repos"), exist_ok=True)
    open(P("ALL.md"), "w", encoding="utf-8").write(page(a, snap))
    for r in sorted({k.split("#")[0] for k in a["by"]} | set(snap.get("pages") or [])):   # a repo with none left gets an empty page
        open(P("repos", r + ".md"), "w", encoding="utf-8").write(page(a, snap, r))
    c, own, orders = tally(a)
    print(len(a["by"]), "open;", dict(c), dict(orders))
    for p in a["points"][:9]:
        print(len(p["waits"]), p["at"], p["kind"], p["owed_by"])
    print("VOID:", [k for k in a["by"] if a["by"][k][0]["kind"] == "VOID"])
    print("RECHECK:", [(k, h["recheck"]) for k in a["by"] for h in a["by"][k] if h["recheck"]])
    print("closed since:", a["gone"])
    print("conflict or red check with no FIX on file:", [(k, seen(x)) for k, x in a["prs"].items() if not x.get("unread")
          and (x["merge_state"] == "dirty" or x["checks"] == "red") and not any(h["kind"] == "FIX" for h in a["by"][k])])


# ---------- selftest ----------
def selftest():
    def pr(n, repo="a", **k):
        return dict(dict(repo=repo, pr=n, state="open", head="h%d" % n, head_ref="b%d" % n, base_ref="main", default="main",
                         merge_state="clean", checks="green"), **k)

    def hold(n, kind, repo="a", by=(), seq=1, **k):
        return dict(dict(repo=repo, pr=n, what="w", seq=seq, kind=kind, needs="n", owed_by="X", order="NONE", held_by=list(by),
                         point=None, tag="OBSERVED", source="s", gap_ref=None, head="h%d" % n), **k)
    snap = dict(owner="o", read_at="t", prs=[pr(1), pr(2), pr(3, "b"), pr(4), pr(5, base_ref="b1"), pr(6), pr(7, head="new"), pr(8), pr(9)])
    holds = [hold(1, "REVIEW"), hold(2, "PR", by=["a#1"]), hold(3, "PR", "b", by=["a#2"]), hold(4, "FIX"), hold(5, "FIX"),
             hold(7, "FIX"), hold(8, "PR", by=["a#99"]), hold(9, "REVIEW", point="p"), hold(4, "REVIEW", seq=2, point="p"), hold(50, "FIX")]
    a = analyse(snap, holds)
    T = []
    T.append(("chain crosses repos", a["points"][0]["at"] == ["a#1"] and a["points"][0]["waits"] == {"a#1", "a#2", "b#3", "a#5"}))
    T.append(("base branch adds a link", "a#1" in a["by"]["a#5"][0]["held_by"]))
    T.append(("no hold line is VOID", a["by"]["a#6"][0]["kind"] == "VOID"))
    T.append(("moved head says recheck", a["by"]["a#7"][0]["recheck"] == ["head moved"]))
    T.append(("closed blocker says recheck", "no longer open" in a["by"]["a#8"][0]["recheck"][0]))
    T.append(("closed PR dropped", a["gone"] == ["a#50"]))
    T.append(("root of a chain", [r[0] for r in roots("b#3", a["by"])] == ["a#1"]))
    T.append(("a chain counts its far hold", tally(a)[0]["REVIEW"] == 6 and tally(a, "b")[0] == {"REVIEW": 1}))
    g = analyse(dict(snap, prs=[pr(1)]), [hold(1, "FIX"), hold(1, "GAP", seq=2, stops=False)])
    T.append(("a named gap is counted apart", tally(g)[0] == {"FIX": 1} and len(g["points"]) == 1))
    loop = analyse(dict(snap, prs=[pr(1), pr(2)]), [hold(1, "PR", by=["a#2"]), hold(2, "PR", by=["a#1"])])
    T.append(("a loop ends", reach("a#1", loop["by"]) == {"a#2"}))
    T.append(("bad kind refused", bool(analyse(snap, [hold(1, "MAYBE")])["bad"])))
    look = [hold(1, "REVIEW"), hold(1, "FIX", seq=2, needs="the fixes held until that look")]
    T.append(("a hint while a look is out is caught", len(tips(analyse(dict(snap, prs=[pr(1)]), look))) == 1))
    T.append(("the tool's own name is no hint", not tips(analyse(dict(snap, prs=[pr(1)]), [hold(1, "REVIEW", what="fix-claim audit tool")]))))
    a["owner"] = "o"
    T.append(("a repo with none left gets a page", "0 OPEN" in page(a, snap, "z") and "None at" in page(a, snap, "z")))
    txt = page(a, snap)
    T.append(("fits a phone", all(len(l) <= WIDTH + 2 for b in txt.split("```text")[1:] for l in b.split("```")[0].split("\n"))))
    for n, ok in T:
        print("ok  " if ok else "FAIL", n)
    sys.exit(not all(ok for _, ok in T))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "fetch":
        fetch(sys.argv[sys.argv.index("--owner") + 1] if "--owner" in sys.argv else "JinnZ2")
    elif cmd == "build":
        build()
    elif cmd == "selftest":
        selftest()
    else:
        sys.exit(__doc__)
