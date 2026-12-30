#!/usr/bin/env python3
"""Build docs/index.html from META_INDEX.md. Stdlib only, offline.

Run from the repo root:  python3 docs/build_site.py
Writes docs/index.html, docs/ask-your-carrier/index.html, docs/404.html,
docs/robots.txt, docs/sitemap.xml.
The page text is copied from README.md, META_INDEX.md and dispatch/BUS.md.
Lines marked "summary" were written for this page, not copied.
CC0.
"""
import datetime
import glob
import html
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "META_INDEX.md")
LIC = os.path.join(ROOT, "docs", "licences.tsv")
DOCS = os.path.join(ROOT, "docs")
OUT = os.path.join(DOCS, "index.html")
REPO = "https://github.com/JinnZ2/JinnZ2/blob/main/"
SITE = "https://jinnz2.com/"
TITLE = "JinnZ2 repositories"
# Summary line for search results and link previews, written for this page.
# "stdlib-only, single-file where possible" is copied from README.md; its
# "All repos CC0" is left out (PatternBridge is MIT, see docs/licences.tsv).
DESCRIPTION = ("Index of the JinnZ2 repositories, grouped by domain, with "
               "each repo's licence. Stdlib-only, single-file where possible.")

LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
CODE = re.compile(r"`([^`]+)`")


def esc(text):
    """Escape, then turn `x` into <code>x</code>."""
    return CODE.sub(r"<code>\1</code>", html.escape(text))


def slug(text):
    """Anchor id for a group heading: lower case, words joined by '-'."""
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def inline(text):
    """Escape, then turn [x](url) into links, `x` into code, **x** into bold."""
    out, pos = [], 0
    for m in LINK.finditer(text):
        out.append(esc(text[pos:m.start()]))
        url = m.group(2)
        if url.startswith("./"):
            url = REPO + url[2:]
        out.append('<a href="%s">%s</a>' % (html.escape(url, quote=True),
                                            esc(m.group(1))))
        pos = m.end()
    out.append(esc(text[pos:]))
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
td a{overflow-wrap:anywhere}
.sum{color:#555;font-size:.9rem}
blockquote{margin:.5rem 0;padding-left:.8rem;border-left:3px solid #ccc}
code{font-size:.9em}
@media (prefers-color-scheme:dark){body{color:#eee;background:#111}
a{color:#8ab4f8}td,th{border-color:#444}.sum{color:#aaa}}
"""


def head(w, title, canonical=True, desc=DESCRIPTION, path=""):
    """<head> shared by every page: title, description, canonical, og."""
    w("<!DOCTYPE html>")
    w('<html lang="en"><head><meta charset="utf-8">')
    w('<meta name="viewport" content="width=device-width,initial-scale=1">')
    w("<title>%s</title>" % html.escape(title))
    w('<meta name="description" content="%s">'
      % html.escape(desc, quote=True))
    if canonical:
        w('<link rel="canonical" href="%s">' % (SITE + path))
        w('<meta property="og:type" content="website">')
        w('<meta property="og:url" content="%s">' % (SITE + path))
        w('<meta property="og:title" content="%s">'
          % html.escape(title, quote=True))
        w('<meta property="og:description" content="%s">'
          % html.escape(desc, quote=True))
    else:
        w('<meta name="robots" content="noindex">')
    w("<style>%s</style></head><body>" % CSS)


def build():
    with open(SRC, encoding="utf-8") as f:
        domains = parse_domains(f.read())
    licences = load_licences()
    p = []
    w = p.append
    head(w, TITLE)
    w("<h1>%s</h1>" % TITLE)
    w('<p class="sum">Summary: an index of the JinnZ2 repositories. '
      'Text on this page is copied from the repositories\' own '
      '<a href="%sREADME.md">README.md</a>, '
      '<a href="%sMETA_INDEX.md">META_INDEX.md</a> and '
      '<a href="%sdispatch/BUS.md">dispatch/BUS.md</a>. '
      'Lines marked "summary" were written for this page.</p>'
      % (REPO, REPO, REPO))

    w('<p class="sum">Summary: also on this site, for truck drivers and '
      'carriers: <a href="/%s">%s</a>.</p>'
      % (CARRIER_PATH, html.escape(CARRIER_TITLE)))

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
    w("<p>Groups:</p><ul>")
    for name, _, _ in domains:
        w('<li><a href="#%s">%s</a></li>' % (slug(name), html.escape(name)))
    w("</ul>")
    for name, motto, rows in domains:
        w('<h3 id="%s">%s</h3>' % (slug(name), html.escape(name)))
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
    write(OUT, "\n".join(p) + "\n")
    build_carrier()
    build_404()
    build_robots()
    build_sitemap()
    return sum(len(r) for _, _, r in domains)


def write(path, text):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


CARRIER_PATH = "ask-your-carrier/"
CARRIER_TITLE = ("Two federal pilots on driving hours: how to ask your "
                 "carrier to take part")
CARRIER_DESC = ("FMCSA plans two hours-of-service pilots for 2027. What a "
                "carrier must meet, and a note any driver can copy.")
CARRIER_BODY = """
<p class="sum">Checked 29 December 2026. Free to copy (CC0). This is not a
government page. It was drafted with an AI model from the sources at the
bottom.</p>

<p>FMCSA, the federal truck safety agency, plans to launch two pilot programs
in 2027. A company driver can take part only if the carrier is approved too,
so the first step is asking the carrier.</p>

<h2>The two pilots</h2>
<table><tr><th>Pilot</th><th>What it tests</th></tr>
<tr><td>Split Duty Period</td><td>Pausing the 14-hour window for up to 3 hours
a day. The pause can be off duty, in the sleeper berth, or on duty and not
driving at a pickup or delivery.</td></tr>
<tr><td>Flexible Sleeper Berth</td><td>Splitting the 10 hours off in two, with
at least 5 hours in a row in the sleeper berth. That allows 6 and 4, or 5 and
5.</td></tr></table>
<ul>
<li>256 drivers are expected in each. Each driver takes part for four
months.</li>
<li>Drivers can receive up to $1,600 for completing all the study tasks.</li>
</ul>

<h2>What you can do now</h2>
<p><b>Applications were not open when this page was checked.</b> FMCSA asks
interested drivers <b>and</b> carriers to send their contact information to
<a href="mailto:pilots@dot.gov">pilots@dot.gov</a>.</p>
<ol>
<li>Send yours.</li>
<li>Ask your carrier to send theirs. The note below is ready to copy.</li>
</ol>

<h2>Note to copy to your carrier</h2>
<blockquote>FMCSA is planning two hours-of-service pilot programs for 2027. One
lets a driver pause the 14-hour window for up to 3 hours. The other allows 6/4
and 5/5 sleeper splits. I'd like to take part, and I can only do that if our
company is approved as a carrier. Interested carriers can send their contact
information to pilots@dot.gov now. Would you be willing to do that, and to
apply when the application opens?</blockquote>

<h2>What the carrier must meet</h2>
<p>From the October 2026 notices. The final terms may still change.</p>
<ul>
<li>Interstate operating authority and registration, and the required
insurance</li>
<li>Not rated Unsatisfactory, and not a high or moderate risk carrier</li>
<li>No FMCSA enforcement actions in the past 3 years</li>
<li>Driver and vehicle out-of-service rates no higher than the national
average</li>
<li>Unpaid civil penalties may be grounds for being turned down</li>
</ul>
<p>The September 2025 notices were stricter on two of these. They also ruled
out a Conditional rating, and they set the limits at 5.97 percent for drivers
and 21.41 percent for vehicles. A carrier that falls between the two versions
can ask at pilots@dot.gov.</p>

<h2>What the carrier agrees to</h2>
<ul>
<li>Letting its drivers take part and use the pilot's exemption</li>
<li>Following the pilot's procedures</li>
<li>Letting the researchers, at the Virginia Tech Transportation Institute,
collect those drivers' duty status records</li>
</ul>
<p>The September 2025 notices add two more:</p>
<ul>
<li>The carrier is not given the drivers' sleep, fatigue and driving
data from the study.</li>
<li>FMCSA names participating carriers on its public website. It does not name
drivers there.</li>
</ul>

<h2>What the driver must meet</h2>
<ul>
<li>A valid CDL, and a medical certificate from an examiner on FMCSA's National
Registry</li>
<li>No license suspension, revocation, cancellation or disqualifying conviction
in the past 2 years</li>
<li>Not identified in the Drug and Alcohol Clearinghouse, even after finishing
return to duty</li>
<li>For the sleeper pilot: regular use of the sleeper berth, in the same truck
as your main job</li>
</ul>
<p>Owner-operators who run under their own authority certify themselves and need
no other carrier's approval. Check the carrier list above against your own
authority first. The notices do not spell out what applies to an
owner-operator leased to a carrier, so ask at pilots@dot.gov.</p>

<h2>Until a pilot approves you</h2>
<p><b>The current hours-of-service rules still apply in full.</b> Having asked,
or having sent your name in, changes nothing.</p>

<h2>Sources</h2>
<ul>
<li><a href="https://www.fmcsa.dot.gov/newsroom/fmcsa-advances-hours-service-pilot-programs-americas-truck-drivers">FMCSA
announcement, 27 August 2026</a></li>
<li><a href="https://www.govinfo.gov/content/pkg/FR-2026-10-06/html/2026-20476.htm">Split
Duty Period notice, 6 October 2026</a></li>
<li><a href="https://www.govinfo.gov/content/pkg/FR-2026-10-07/html/2026-20524.htm">Sleeper
Berth notice, 7 October 2026</a></li>
<li><a href="https://www.federalregister.gov/documents/2025/09/17/2025-17938/hours-of-service-of-drivers-pilot-program-to-allow-commercial-drivers-to-pause-their-14-hour-driving">Split
Duty Period notice, 17 September 2025</a></li>
<li><a href="https://www.federalregister.gov/documents/2025/09/17/2025-17939/hours-of-service-of-drivers-pilot-program-to-allow-commercial-drivers-to-split-sleeper-berth-time">Sleeper
Berth notice, 17 September 2025</a></li>
</ul>

<hr><p><a href="/">jinnz2.com</a></p>
"""


def build_carrier():
    """docs/ask-your-carrier/index.html: text written for this page."""
    p = []
    w = p.append
    head(w, CARRIER_TITLE, desc=CARRIER_DESC, path=CARRIER_PATH)
    w("<h1>%s</h1>" % html.escape(CARRIER_TITLE))
    w(CARRIER_BODY.strip())
    w("</body></html>")
    folder = os.path.join(DOCS, CARRIER_PATH)
    os.makedirs(folder, exist_ok=True)
    write(os.path.join(folder, "index.html"), "\n".join(p) + "\n")


def build_404():
    """docs/404.html: GitHub Pages serves it for any missing path."""
    p = []
    w = p.append
    head(w, "Page not found - " + TITLE, canonical=False)
    w("<h1>Page not found</h1>")
    w('<p>Nothing at this address. The index of all repositories is at '
      '<a href="/">jinnz2.com</a>.</p>')
    w("</body></html>")
    write(os.path.join(DOCS, "404.html"), "\n".join(p) + "\n")


def build_robots():
    """docs/robots.txt: every crawler may read every page."""
    write(os.path.join(DOCS, "robots.txt"),
          "User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n" % SITE)


def last_change():
    """Date of the last commit that touched docs/ or META_INDEX.md.

    Read from git so the sitemap does not change on every rebuild.
    No git -> today's date (UTC)."""
    try:
        out = subprocess.run(
            ["git", "-C", ROOT, "log", "-1", "--format=%cs", "--",
             "docs", "META_INDEX.md"],
            capture_output=True, text=True, timeout=10).stdout.strip()
        if re.match(r"^\d{4}-\d{2}-\d{2}$", out):
            return out
    except (OSError, subprocess.SubprocessError):
        pass
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")


def pages():
    """URL paths of the site: / plus every docs/<dir>/index.html."""
    out = ["/"]
    for path in sorted(glob.glob(os.path.join(DOCS, "*", "index.html"))):
        out.append("/%s/" % os.path.basename(os.path.dirname(path)))
    return out


def build_sitemap():
    """docs/sitemap.xml for jinnz2.com only (other domains get their own)."""
    day = last_change()
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for path in pages():
        lines.append("<url><loc>%s%s</loc><lastmod>%s</lastmod></url>"
                     % (SITE, path.lstrip("/"), day))
    lines.append("</urlset>")
    write(os.path.join(DOCS, "sitemap.xml"), "\n".join(lines) + "\n")


if __name__ == "__main__":
    print("rows:", build(), "->", os.path.relpath(OUT, ROOT))
