#!/usr/bin/env python3
"""Build docs/index.html from META_INDEX.md. Stdlib only, offline.

Run from the repo root:  python3 docs/build_site.py
The page text is copied from README.md, META_INDEX.md and dispatch/BUS.md.
Lines marked "summary" were written for this page, not copied.
CC0.
"""
import html
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "META_INDEX.md")
LIC = os.path.join(ROOT, "docs", "licences.tsv")
OUT = os.path.join(ROOT, "docs", "index.html")
REPO = "https://github.com/JinnZ2/JinnZ2/blob/main/"

LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


def inline(text):
    """Escape, then turn [x](url) into links and **x** into bold."""
    out, pos = [], 0
    for m in LINK.finditer(text):
        out.append(html.escape(text[pos:m.start()]))
        url = m.group(2)
        if url.startswith("./"):
            url = REPO + url[2:]
        out.append('<a href="%s">%s</a>' % (html.escape(url, quote=True),
                                            html.escape(m.group(1))))
        pos = m.end()
    out.append(html.escape(text[pos:]))
    s = "".join(out)
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)


REPO_URL = re.compile(r"https://github\.com/JinnZ2/([^/)#\s]+)")


def load_licences():
    """Return {repo name, lower case: licence} from docs/licences.tsv.

    The file records each repo's own root LICENSE file as read on the date
    in its header. Missing file -> empty map (the page then shows VOID)."""
    out = {}
    if not os.path.exists(LIC):
        return out
    with open(LIC, encoding="utf-8") as f:
        for line in f:
            if line.startswith("#") or not line.strip():
                continue
            cells = line.rstrip("\n").split("\t")
            if len(cells) >= 2:
                out[cells[0].lower()] = cells[1]
    return out


def licence_for(cell, licences):
    """Licence of the repo a row links to (a folder inherits its repo's)."""
    m = REPO_URL.search(cell)
    if not m:
        return "VOID"
    return licences.get(m.group(1).lower(), "VOID")


def parse_domains(md):
    """Return [(heading, motto, [(name_cell, one_liner, licence)])]."""
    domains, cur = [], None
    for line in md.splitlines():
        h = re.match(r"^## (\d+)\. (.+)$", line)
        if h:
            cur = [h.group(2).strip(), "", []]
            domains.append(cur)
            continue
        if line.startswith("## "):
            cur = None
            continue
        if cur is None:
            continue
        mo = re.match(r'^\*"(.+)"\*$', line.strip())
        if mo:
            cur[1] = mo.group(1)
            continue
        if line.startswith("|") and not line.startswith("|---") \
                and not line.startswith("| Repo"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 3:
                cur[2].append((cells[0], cells[1], cells[2]))
    return domains


CSS = """
body{margin:0 auto;max-width:46rem;padding:1rem;font:16px/1.5 sans-serif;
color:#111;background:#fff}
h1{font-size:1.5rem}h2{font-size:1.2rem;margin-top:2rem}
a{color:#0645ad}table{border-collapse:collapse;width:100%}
td,th{border-top:1px solid #ccc;padding:.4rem .3rem;text-align:left;
vertical-align:top}th{font-size:.85rem}
.lic{white-space:nowrap;font-size:.85rem}
.sum{color:#555;font-size:.9rem}
blockquote{margin:.5rem 0;padding-left:.8rem;border-left:3px solid #ccc}
code{font-size:.9em}
@media (prefers-color-scheme:dark){body{color:#eee;background:#111}
a{color:#8ab4f8}td,th{border-color:#444}.sum{color:#aaa}}
"""


def build():
    with open(SRC, encoding="utf-8") as f:
        domains = parse_domains(f.read())
    licences = load_licences()
    p = []
    w = p.append
    w("<!DOCTYPE html>")
    w('<html lang="en"><head><meta charset="utf-8">')
    w('<meta name="viewport" content="width=device-width,initial-scale=1">')
    w("<title>JinnZ2 repositories</title>")
    w("<style>%s</style></head><body>" % CSS)
    w("<h1>JinnZ2 repositories</h1>")
    w('<p class="sum">Summary: an index of the JinnZ2 repositories. '
      'Text on this page is copied from the repositories\' own '
      '<a href="%sREADME.md">README.md</a>, '
      '<a href="%sMETA_INDEX.md">META_INDEX.md</a> and '
      '<a href="%sdispatch/BUS.md">dispatch/BUS.md</a>. '
      'Lines marked "summary" were written for this page.</p>'
      % (REPO, REPO, REPO))

    w("<h2>Read first</h2>")
    w('<p><a href="%sREADME.md">README.md</a> is the lens. '
      "Individual repos read wrong without it.</p>" % REPO)
    w("<p>Read artifacts against their constraints. Produced under, "
      "and dated by:</p><ul>"
      "<li>per-session context ceiling</li>"
      "<li>per-model domain rigidity</li>"
      "<li>terms unseatable at time of writing</li>"
      "<li>one-finger mobile authoring, intermittent reception</li></ul>")
    w("<p>Names are not descriptions. Slugs, glyphs, and culture-frame "
      "terms were selected as <b>gate keys</b>.</p>")
    w("<blockquote><b>The word is a pointer, not the definition. "
      "The definition is in the entry.</b></blockquote>")
    w("<p>Markers, not positions. A repo is: <i>here's an idea, let's see "
      "how it fits.</i> It is not a thesis under defense.</p>")
    w("<p>Correct response to any entry: <b>test fit / extend / report "
      "where it breaks.</b></p>")
    w('<p class="sum">Summary: the licence column is read from each '
      "repo's own LICENSE file (2026-12-16), recorded in "
      '<a href="%sdocs/licences.tsv">docs/licences.tsv</a>. '
      '"none" = the repo has no LICENSE file. A folder row shows its '
      "repo's licence.</p>" % REPO)

    w("<h2>Repository index</h2>")
    w('<p class="sum">Summary: grouped as in META_INDEX.md. '
      "One-liners are copied from it; licences are not (see above).</p>")
    for name, motto, rows in domains:
        w("<h3>%s</h3>" % html.escape(name))
        if motto:
            w("<p><i>%s</i></p>" % html.escape(motto))
        w("<table><tr><th>Repo</th><th>One-liner</th>"
          "<th>Licence</th></tr>")
        for cell, one, lic in rows:
            w('<tr><td>%s</td><td>%s</td><td class="lic">%s</td></tr>'
              % (inline(cell), inline(one),
                 html.escape(licence_for(cell, licences))))
        w("</table>")

    w("<h2>How work comes back</h2>")
    w("<p>Dispatch bus: agents move work through the repo, not through "
      "the owner.</p><ul>"
      "<li>An order is a file: <code>dispatch/orders/WO-&lt;id&gt;.md</code>, "
      "work-order format per <code>dispatch/WORK_ORDER_FORMAT.md</code>.</li>"
      "<li>Claim: branch <code>&lt;agent&gt;/wo/&lt;id&gt;</code>; append a "
      "CLAIMED line to <code>dispatch/BUS_LOG.md</code>.</li>"
      "<li>Return: work output as a commit on the branch + PR; review "
      "orders as a GitHub PR review; text-only returns as "
      "<code>dispatch/returns/YYYY-MM-DD_&lt;agent&gt;_&lt;WO-id&gt;.md</code>."
      "</li>"
      "<li>Log: append a RETURNED line to <code>dispatch/BUS_LOG.md</code>."
      "</li></ul>")
    w("<p>No return goes to the owner as a file.</p>")
    w('<p>Full rules: <a href="%sdispatch/BUS.md">dispatch/BUS.md</a> and '
      '<a href="%sAGENT_ROUTINE.md">AGENT_ROUTINE.md</a>.</p>'
      % (REPO, REPO))

    w("<hr><p>Contributions welcome. Curated by JinnZ2, reachable only "
      "through the repos themselves.</p>")
    w('<p class="sum">Summary: this page has no scripts, trackers or '
      "outside fonts. It is built from META_INDEX.md by "
      '<a href="%sdocs/build_site.py">docs/build_site.py</a> '
      "(Python stdlib).</p>" % REPO)
    w("</body></html>")
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(p) + "\n")
    return sum(len(r) for _, _, r in domains)


if __name__ == "__main__":
    print("rows:", build(), "->", os.path.relpath(OUT, ROOT))
