#!/usr/bin/env python3
"""binary_sweep.py - list CANDIDATE binary gates in a repository. A candidate is not a defect.

written by: Claude (claude-opus-5-5, self-report) · 2026-12-08 · co-authored, CC0
owner:      voice 2026-12-08 17:08 CST: binary choices were coded "for the model's comfort ... it was the only
            thing within that model's capability of coding at the time ... a lot of that binary thing is going
            to have to be fixed"; 17:08 "the pattern worth finding systematically across the repos"
first fix:  JinnZ2/ai-human-audit-protocol #33 (sentinel: one trust number -> per-domain matrix with UNREAD)

Four signature classes, each a LEXICAL pattern (so it misses paraphrase and fires on some legitimate cuts):
  S1 scalar_score   one score moved by a fixed step: `trust_score -= 0.05`, `credibility += 1`
  S2 one_way_rule   prose that puts one party permanently in charge: "humans must always", "at all times",
                    "human-in-the-loop must", "must never be overridden"
  S3 two_label      a label chosen from two strings by a threshold: `kind = "flow" if x >= 0.5 else "static"`
  S4 config_cut     a JSON key ending in _threshold, max_violations, or a boolean auto_* policy
Each hit carries: class, file:line, the quoted line. Nothing scores, ranks or sums hits beyond a per-class count.
Whether a cut was set for a model's comfort is the owner's reading; this tool does not and cannot decide it.

usage:  python3 tools/binary_sweep.py <repo_dir> [<repo_dir> ...]     # report
        python3 tools/binary_sweep.py --json <repo_dir> ...            # one JSON list of hits
        python3 tools/binary_sweep.py --selftest
"""
import json
import os
import re
import sys
import tempfile

SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", "legacy", "specimens", "memory-archive", "personal"}
SKIP_FILES = {"binary_sweep.py"}   # its own patterns and fixtures
MAX_BYTES = 2_000_000

S1 = re.compile(r"\b\w*(trust|score|credib\w*|reliab\w*|reputation)\w*\s*(-=|\+=)\s*[0-9.]+", re.I)
S2 = re.compile(r"\b(humans?|the human|operators?|users?)\b[^.\n]{0,40}\b(must|shall|should)\s+(always|be in (charge|control))"
                r"|\b(humans?|the human|operators?|users?)\b[^.\n]{0,60}\bat all times\b|\bhuman[- ]in[- ]the[- ]loop\b[^.\n]{0,30}\bmust\b|\bmust never be overridden\b", re.I)
S3 = re.compile(r"=\s*[\"'][A-Za-z_ ]{1,30}[\"']\s+if\s+[^\n]{1,120}?\s+else\s+[\"'][A-Za-z_ ]{1,30}[\"']")
S4 = re.compile(r"\"(\w*_threshold|max_violations|auto_\w+)\"\s*:\s*(true|false|[0-9.]+)")

CLASSES = (("S1", "scalar_score", S1, (".py",)),
           ("S2", "one_way_rule", S2, (".md", ".txt")),
           ("S3", "two_label", S3, (".py",)),
           ("S4", "config_cut", S4, (".json",)))


def scan(repo):
    hits = []
    for root, dirs, files in os.walk(repo):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for name in sorted(files):
            if name in SKIP_FILES:
                continue
            path = os.path.join(root, name)
            try:
                if os.path.getsize(path) > MAX_BYTES:
                    continue
                with open(path, encoding="utf-8", errors="replace") as f:
                    lines = f.read().splitlines()
            except OSError:
                continue
            rel = os.path.relpath(path, repo)
            for cid, label, rx, exts in CLASSES:
                if not name.endswith(exts):
                    continue
                for i, line in enumerate(lines, 1):
                    if rx.search(line):
                        hits.append({"repo": os.path.basename(os.path.abspath(repo)), "class": cid,
                                     "label": label, "where": f"{rel}:{i}", "line": line.strip()[:200]})
    return hits


def report(all_hits, repos):
    out = ["binary_sweep: CANDIDATES only (lexical); a candidate is not a defect; reason left for the owner", ""]
    for repo in repos:
        name = os.path.basename(os.path.abspath(repo))
        hs = [h for h in all_hits if h["repo"] == name]
        counts = {cid: sum(1 for h in hs if h["class"] == cid) for cid, *_ in CLASSES}
        out.append(f"== {name}  " + "  ".join(f"{c}={n}" for c, n in counts.items()))
        for h in hs:
            out.append(f"   {h['class']} {h['where']}  {h['line']}")
        out.append("")
    return "\n".join(out)


def selftest():
    checks = []
    with tempfile.TemporaryDirectory() as d:
        os.makedirs(os.path.join(d, "pkg"))
        os.makedirs(os.path.join(d, "specimens"))
        files = {
            "pkg/a.py": "self.trust_score -= 0.05\nkind = \"flow\" if s >= 0.5 else \"static\"\nx = y - 1\n",
            "pkg/b.py": "label = compute(x)\nscore = 3\n",
            "doc.md": "Humans must always be in charge.\nThe gauge reads at all times.\nThe operator stays in control at all times.\n",
            "cfg.json": "{\"trust_threshold\": 0.85, \"auto_override_return\": true, \"name\": \"x\"}\n",
            "specimens/old.py": "self.trust_score -= 0.05\n",
        }
        for rel, text in files.items():
            with open(os.path.join(d, rel), "w") as f:
                f.write(text)
        hits = scan(d)
        by = lambda c: [h for h in hits if h["class"] == c]
        checks.append(("c1 S1 finds a fixed-step score", len(by("S1")) == 1 and by("S1")[0]["where"] == "pkg/a.py:1"))
        checks.append(("c2 S3 finds a two-label ternary", len(by("S3")) == 1 and by("S3")[0]["where"] == "pkg/a.py:2"))
        checks.append(("c3 S2 finds both prose rules", len(by("S2")) == 2))
        checks.append(("c4 S4 finds threshold and auto_ key, not name", len(by("S4")) == 1))
        checks.append(("c5 specimens/ skipped", not any("specimens" in h["where"] for h in hits)))
        checks.append(("c6 plain lines not hit", not any(h["where"].startswith("pkg/b.py") for h in hits)))
        rep = report(hits, [d])
        checks.append(("c7 report names candidates, not defects", "CANDIDATES only" in rep))
        checks.append(("c8 no score field in a hit", all(set(h) == {"repo", "class", "label", "where", "line"} for h in hits)))
    failed = [n for n, ok in checks if not ok]
    for n, ok in checks:
        print(("ok   " if ok else "FAIL ") + n)
    print(f"selftest: {len(checks)} checks, {len(failed)} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["--selftest"]:
        sys.exit(selftest())
    as_json = args[:1] == ["--json"]
    repos = args[1:] if as_json else args
    if not repos:
        print(__doc__)
        sys.exit(2)
    hits = [h for r in repos for h in scan(r)]
    print(json.dumps(hits, indent=1) if as_json else report(hits, repos))
