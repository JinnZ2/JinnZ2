#!/usr/bin/env python3
"""Weekly visitor counts for the public JinnZ2 repositories (stdlib + the gh CLI). CC0.

  python3 tools/visitorcounts/visitor_counts.py fetch          -> dispatch/visitors/<UTC date>.json
  python3 tools/visitorcounts/visitor_counts.py page           -> dispatch/VISITORS.md (newest raw file)

GitHub keeps 14 days of traffic data; the raw files keep what GitHub drops.
Reading traffic needs push access to each repository. A repository that can't be read is
VOID with the reason, never 0. A repository that is not public is left out and is not
named, in the raw file or on the page: only how many were left out is recorded.
"""
import argparse
import collections
import concurrent.futures
import datetime
import json
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RAW = ROOT / "dispatch" / "visitors"
PAGE = ROOT / "dispatch" / "VISITORS.md"
OWNER = "JinnZ2"
PARTS = {"views": "views", "clones": "clones",
         "paths": "popular/paths", "referrers": "popular/referrers"}


class NotRead(Exception):
    pass


def gh(path):
    """One API read, tried twice. Raises NotRead with a short reason."""
    reason = "UNKNOWN"
    for _ in range(2):
        try:
            p = subprocess.run(["gh", "api", path], capture_output=True, text=True, timeout=40)
        except subprocess.TimeoutExpired:
            reason = "timed out"
            continue
        if p.returncode == 0:
            return json.loads(p.stdout)
        m = re.search(r"HTTP (\d+)", p.stderr)
        code = m.group(1) if m else "UNKNOWN"
        reason = "HTTP " + code
        if "not enabled for this session" in p.stderr + p.stdout:
            reason += ", repository not attached to this session"
        if code in ("403", "404"):
            break
    raise NotRead(reason)


def clean_path(path):
    """Keep the page address only: a query or fragment can hold a person's search or name."""
    return re.split(r"[?#]", path)[0]


def clean_referrer(ref):
    """Keep a site name only."""
    ref = re.sub(r"^https?://", "", ref.strip())
    return re.split(r"[/?#]", ref)[0]


def read_repo(name, get=gh):
    """Returns a record, or None when the repository is not public."""
    try:
        meta = get(f"repos/{OWNER}/{name}")
    except NotRead as e:
        # Visibility unknown, so the name can't be published as a public repository's.
        return {"status": "VOID", "reason": str(e), "public": "UNKNOWN"}
    if meta.get("private") is not False:
        return None
    rec = {"status": "READ"}
    for key, tail in PARTS.items():
        try:
            data = get(f"repos/{OWNER}/{name}/traffic/{tail}")
        except NotRead as e:
            return {"status": "VOID", "reason": f"{key}: {e}"}
        if key in ("views", "clones"):
            rec[key] = {"count": data["count"], "uniques": data["uniques"],
                        "days": {d["timestamp"][:10]: [d["count"], d["uniques"]] for d in data[key]}}
        elif key == "paths":
            rec[key] = [[clean_path(x["path"]), x["count"], x["uniques"]] for x in data]
        else:
            rec[key] = [[clean_referrer(x["referrer"]), x["count"], x["uniques"]] for x in data]
    return rec


def fetch(names, get=gh, now=None):
    now = now or datetime.datetime.now(datetime.timezone.utc)
    with concurrent.futures.ThreadPoolExecutor(8) as ex:
        recs = list(ex.map(lambda n: read_repo(n, get), names))
    repos = {n: r for n, r in zip(names, recs) if r is not None}
    days = sorted({d for r in repos.values() if r["status"] == "READ"
                   for k in ("views", "clones") for d in r[k]["days"]})
    return {"read_at_utc": now.strftime("%Y-%m-%d %H:%M"),
            "window": [days[0], days[-1]] if days else "VOID",
            "days_format": "date (UTC): [count, unique that day]",
            "list_format": "paths and referrers: [name, count, unique]; GitHub gives the top 10 only",
            "listed": len(names), "left_out_not_public": len(names) - len(repos),
            "repos": repos}


def pct(part, whole):
    if not whole:
        return "VOID"
    x = 100 * part / whole
    return "<1%" if 0 < x < 1 else f"{x:.0f}%"


def last7(rec, key, end):
    start = (datetime.date.fromisoformat(end) - datetime.timedelta(days=6)).isoformat()
    return sum(v[0] for d, v in rec[key]["days"].items() if start <= d <= end)


def page(raws):
    """raws: every raw file, oldest first; the last one is the week shown."""
    cur = raws[-1]
    read = {n: r for n, r in cur["repos"].items() if r["status"] == "READ"}
    void = {n: r for n, r in cur["repos"].items() if r["status"] != "READ"}
    if not read:
        raise SystemExit("HOLD: nothing was read; no page written")
    start, end = cur["window"]
    ndays = (datetime.date.fromisoformat(end) - datetime.date.fromisoformat(start)).days + 1
    V = sum(r["views"]["count"] for r in read.values())
    U = sum(r["views"]["uniques"] for r in read.values())
    C = sum(r["clones"]["count"] for r in read.values())
    CU = sum(r["clones"]["uniques"] for r in read.values())
    ref, refu = collections.Counter(), collections.Counter()
    for r in read.values():
        for name, c, u in r["referrers"]:
            ref[name] += c
            refu[name] += u
    named = sum(ref.values())
    seen = sorted((n for n in read if read[n]["views"]["count"]),
                  key=lambda n: (-read[n]["views"]["uniques"], -read[n]["views"]["count"], n.lower()))
    zero = sorted((n for n in read if not read[n]["views"]["count"]), key=str.lower)
    link = lambda n: f"[{n}](https://github.com/{OWNER}/{n})"
    out = [f"""# Visitor counts for the public JinnZ2 repositories

One page, rewritten weekly by `tools/visitorcounts/visitor_counts.py`. Raw numbers for every week: `dispatch/visitors/`.

```text
window     {start} to {end}, {ndays} days, UTC. Read {cur['read_at_utc']} UTC
kept       GitHub keeps only 14 days; the raw files here keep the rest
read       {len(read)} of {len(cur['repos'])} public repositories listed; VOID {len(void)}
views      {V} page views in total
visitors   {U} unique visitors, added up repository by repository. One visitor who opened
           two repositories counts twice, so this is not a number of different people
clones     {C} full clones by {CU} unique cloners, added up the same way
```

## What the counts can and can't say

- **Our own visits are in here.** The AI families' visits and the owner's count too. How many: VOID, GitHub doesn't say who.
- **Clones are mostly not a sign of reading.** Automated clones are counted, our own sessions' included. Their share is VOID.
- **A high count shows where the traffic went.** It is not evidence that the work there is right, and a low count is not evidence that it is wrong.
- **Reading without opening a github.com page may not show.** Whether raw-file links and API reads are counted: NOT TESTED.
- **Zero is a measured zero.** A repository that couldn't be read says VOID.
- **Small numbers move easily.** One extra visitor can change the order below.

## Where readers came from

`{named}` of the `{V}` views have a source in GitHub's lists (top 10 per repository). The other `{V - named}`: source VOID.

| source | views | share of the {V} views | unique visitors, added up by repository |
|---|---|---|---|"""]
    out += [f"| {n} | {c} | {pct(c, V)} | {refu[n]} |" for n, c in sorted(ref.items(), key=lambda x: (-x[1], x[0]))]
    out += [f"""
`github.com` means a link on another GitHub page.

## Repositories with at least one view ({len(seen)} of {len(read)} read)

Most unique visitors first. Shares are of the {U} unique visitors and the {V} views above. Pages and sources are listed as GitHub gives them.

| repository | unique visitors | share | views | share | views, last 7 days | clones | sources (views) |
|---|---|---|---|---|---|---|---|"""]
    for n in seen:
        r = read[n]
        src = ", ".join(f"{a} {c}" for a, c, _ in r["referrers"]) or "VOID"
        out.append(f"| {link(n)} | {r['views']['uniques']} | {pct(r['views']['uniques'], U)} | {r['views']['count']} "
                   f"| {pct(r['views']['count'], V)} | {last7(r, 'views', end)} | {r['clones']['count']} | {src} |")
    out += ["\n## Pages opened more than once\n", "| page | views | unique visitors |", "|---|---|---|"]
    pages = []
    for n in read:
        for p, c, u in read[n]["paths"]:
            if c > 1:
                pre = f"/{OWNER}/{n}".lower()
                short = p[len(pre):] if p.lower().startswith(pre) else p
                short = re.sub(r"^/blob/main/", "", short) or "(front page)"
                pages.append((-c, -u, f"{n}: {short}"))
    out += [f"| {t.replace('|', ' ')} | {-c} | {-u} |" for c, u, t in sorted(pages)] or ["| none | 0 | 0 |"]
    out += [f"\n## Read, with no views in the window ({len(zero)})\n", ", ".join(zero) or "none",
            "\n## VOID: could not be read\n"]
    out += [f"- {n}: {r['reason']}" for n, r in sorted(void.items()) if r.get("public") != "UNKNOWN"]
    hidden = sum(r.get("public") == "UNKNOWN" for r in void.values())
    if hidden:
        out.append(f"- {hidden} more could not be opened at all; not named, because whether they are public wasn't confirmed")
    if not void:
        out.append("none")
    out += ["\n## Week by week\n",
            "Last 7 days of each reading, so weeks don't overlap when the readings are 7 days apart.\n",
            "| 7 days ending (UTC) | repositories read | views | clones |", "|---|---|---|---|"]
    for raw in raws:
        ok = [r for r in raw["repos"].values() if r["status"] == "READ"]
        if ok:
            e = raw["window"][1]
            out.append(f"| {e} | {len(ok)} of {len(raw['repos'])} | {sum(last7(r, 'views', e) for r in ok)} "
                       f"| {sum(last7(r, 'clones', e) for r in ok)} |")
    return "\n".join(out) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("step", choices=["fetch", "page"])
    a = ap.parse_args(argv)
    if a.step == "fetch":
        names = (HERE / "repos.txt").read_text().split()
        raw = fetch(names)
        void = [n for n, r in raw["repos"].items() if r["status"] != "READ"]
        for n in void:
            print("VOID", n, raw["repos"][n]["reason"])
        if raw["window"] == "VOID":
            sys.exit("HOLD: nothing was read; no file written")
        for n in void:  # an unconfirmed name stays on this screen, out of the public file
            if raw["repos"][n].get("public") == "UNKNOWN":
                raw["repos"][f"UNCONFIRMED-{void.index(n) + 1}"] = raw["repos"].pop(n)
        RAW.mkdir(parents=True, exist_ok=True)
        f = RAW / (raw["read_at_utc"][:10] + ".json")
        body = ",\n".join(f"  {json.dumps(n)}: {json.dumps(r)}" for n, r in raw.pop("repos").items())
        head = json.dumps(raw, indent=1)[:-2]
        f.write_text(head + ',\n "repos": {\n' + body + "\n }\n}\n")
        json.loads(f.read_text())
        print(f"wrote {f.relative_to(ROOT)}: {raw['listed'] - raw['left_out_not_public'] - len(void)} read, "
              f"{len(void)} VOID, {raw['left_out_not_public']} left out (not public)")
    else:
        files = sorted(RAW.glob("20*.json"))
        if not files:
            sys.exit("HOLD: no raw file; run fetch first")
        PAGE.write_text(page([json.loads(f.read_text()) for f in files]))
        print(f"wrote {PAGE.relative_to(ROOT)} from {files[-1].name}")


if __name__ == "__main__":
    main()
