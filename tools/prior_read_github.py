#!/usr/bin/env python3
"""prior_read_github.py - TN26 prior-read gate (GitHub search + local clone + iPhone Code Pad).
written by: Perplexity Computer (Gemini 4 Carbon, self-report) - 2026-12-14 - CC0

Spec: JinnZ2/JinnZ2 dispatch/TOOL_NEEDS.md TN26 (owner, 2026-12-11).
Standalone network and mobile companion to tools/dispatchtools/prior_read.py (JinnZ2 PR #736,
48c9a37, 2026-12-14, Claude claude-opus-5-5, offline / no network). Kept outside dispatchtools/
so dispatchtools retains its strict no-network invariant. Adds GitHub Code Search across all
JinnZ2 repos, a zero-token public GitHub fallback for iPhone Python Code Pad (marks absent
sources UNCHECKED when /search/code returns HTTP 401/403), zip-packet scanning in
dispatch/returns/, and one-tap Run with no CLI arguments.

Output per source (one line):
  PRIOR-READ: FOUND <where> | NOT FOUND <what was searched> | UNCHECKED <why>
"""

import argparse, json, os, re, shutil, ssl, subprocess, sys, zipfile
import urllib.error, urllib.parse, urllib.request

# --- Editable settings for one-tap Run in Python Code Pad on iPhone ---
GITHUB_OWNER = "JinnZ2"
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
LOCAL_ROOTS = []   # Optional local clone paths, e.g. ["/path/to/JinnZ2"]
USE_GITHUB = True
VERBOSE = False    # True prints ranked snippets and the G9 channel rule below each line

DEFAULT_SOURCES = [
    {
        "author": "Karst, Jones & Hoeksema 2023",
        "title": "Positive citation bias and overinterpreted results lead to misinformation on common mycorrhizal networks in forests",
        "doi": "10.1038/s41559-023-01986-1",
    },
    {
        "author": "Roper, Seminara, Bandi, Cobb, Dillard & Pringle 2010",
        "title": "Dispersal of fungal spores on a cooperatively generated wind",
        "doi": "10.1073/pnas.1003577107",
    },
]
# ----------------------------------------------------------------------

TEXT_EXTS = (".md", ".txt", ".json", ".jsonl", ".py", ".yml", ".yaml", ".csv", ".tsv", ".bib", ".tex", ".sh", ".cpat", ".rst")
SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv", "venv"}
SELF_NAMES = {
    "prior_read.py", "test_dispatchtools.py",
    "prior_read_github.py", "test_prior_read_github.py",
    "tn26_prior_read.py", "prior_read_phone.py",
}
STOPWORDS = {"the", "and", "for", "with", "that", "this", "from", "into", "over", "under", "between", "through", "lead", "leads", "common", "results", "study", "studies", "paper", "review", "analysis", "using", "based", "about", "their", "there"}
AUTHOR_NOISE = {"et", "al", "and", "jr", "sr", "ii", "iii", "ed", "eds"}
STATUS_RE = re.compile(r"\b(OBSERVED|DERIVED|PROPOSED|VOID|UNASSESSED|UNMEASURED|UNSUPPORTED|SUPERSEDED|WITHDRAWN|WRONG|CORRECTED|PARTIAL|REJECTED|UNKNOWN|CONTESTED|DISPUTED|NOT_COMPARABLE|CONFIRMED|VERIFIED|BLOCKED|NONE_FOUND)\b")
DATE_RE = re.compile(r"20\d\d[-_][01]\d(?:[-_][0-3]\d)?")
YEAR_RE = re.compile(r"\b(18\d\d|19\d\d|20\d\d)\b")
WORD_RE = re.compile(r"[a-z0-9]+")
CLASS_ORDER = ("audit", "owner", "return", "bus", "repo")
PUBLIC_FALLBACK_RAW = (
    ("JinnZ2", "main", "audit/REPOSITORY_STATUS.json"),
    ("JinnZ2", "main", "dispatch/BUS_LOG.md"),
    ("JinnZ2", "main", "dispatch/TOOL_NEEDS.md"),
    ("JinnZ2", "main", "dispatch/OPEN_ITEMS.jsonl"),
    ("JinnZ2", "main", "dispatch/STUDY_WATCH_2026-12-10.md"),
    ("thermodynamic-accountability-framework", "main", "docs/audits_2026_11/README.md"),
)
_HTTP_CACHE = {}


def _norm(s):
    return re.sub(r"\s+", " ", s or "").strip()


def _tokens(s):
    return WORD_RE.findall((s or "").lower())


def parse_source(author="", title="", doi="", query="", near=""):
    raw_doi = _norm(doi) or (re.search(r"(10\.\d{4,9}/\S+)", query or "") or [None, ""])[1]
    clean_doi = re.sub(r"^(https?://(dx\.)?doi\.org/|doi:\s*)", "", raw_doi, flags=re.I).rstrip(".,;:)]}>\"'").lower()
    suf = clean_doi.split("/", 1)[1] if "/" in clean_doi else ""
    doi_suffix = suf if (len(suf) >= 8 and any(c.isdigit() for c in suf)) else ""

    auth_src = _norm(author or (query if not title and not clean_doi else ""))
    years = YEAR_RE.findall(auth_src + " " + (title or "") + " " + (query or ""))
    year = years[0] if years else ""
    surnames = []
    for ch in re.split(r"[,;&/]+|\band\b|\bet\s+al\.?", auth_src, flags=re.I):
        words = [w.lower() for w in re.findall(r"[A-Za-z][A-Za-z'-]+", ch) if len(w) > 2 and w.lower() not in AUTHOR_NOISE]
        if words:
            cand = words[-1] if ("," not in auth_src and len(words) >= 2) else words[0]
            if cand not in surnames:
                surnames.append(cand)

    clean_title = _norm(title)
    title_words = [w for w in dict.fromkeys(_tokens(clean_title)) if len(w) >= 5 and w not in STOPWORDS and not w.isdigit()]
    if not surnames and not clean_title and not clean_doi and query:
        surnames = [w for w in dict.fromkeys(_tokens(query)) if len(w) >= 3 and w not in STOPWORDS and w != year]

    head = _norm(author) or _norm(query) or clean_title[:45]
    label = ("%s (doi:%s)" % (head, clean_doi) if head else "doi:" + clean_doi) if (clean_doi and clean_doi not in head.lower()) else (head or "unnamed-source")
    anchors = [a for a in dict.fromkeys([clean_doi, doi_suffix] + surnames + title_words[:6]) if a]
    return {
        "label": label, "surnames": surnames, "year": year, "title_norm": re.sub(r"[^a-z0-9]+", " ", clean_title.lower()).strip(),
        "title_words": title_words, "doi": clean_doi, "doi_suffix": doi_suffix, "near": _tokens(near), "anchors": anchors,
    }


def window_matches(spec, window_text, path_text=""):
    low = (window_text + " " + path_text).lower()
    if spec["near"] and not any(n in low for n in spec["near"]):
        return None
    if spec["doi"] and spec["doi"] in low:
        return "doi"
    if spec["doi_suffix"] and spec["doi_suffix"] in low:
        return "doi_suffix"
    if len(spec["title_norm"]) >= 20 and spec["title_norm"] in re.sub(r"[^a-z0-9]+", " ", low):
        return "title"
    toks = set(_tokens(low))
    if len(spec["title_words"]) >= 4 and sum(1 for w in spec["title_words"] if w in toks) >= max(4, int(len(spec["title_words"]) * 0.75)):
        return "title_words"
    sn = spec["surnames"]
    if sn:
        pres = [s for s in sn if s in toks]
        if len(sn) >= 2 and len(pres) >= 2 and (not spec["year"] or spec["year"] in toks or len(pres) >= 3):
            return "authors"
        if sn[0] in toks and spec["year"] and spec["year"] in toks:
            return "author_year"
        if len(sn) == 1 and not spec["year"] and not spec["doi"] and not spec["title_words"] and sn[0] in toks:
            return "author"
    return None


def classify_hit(path, snippet=""):
    lp, ls = path.lower(), (snippet or "").lower()
    base = lp.rsplit("/", 1)[-1]
    if "audit" in lp:
        return "audit"
    if "owner" in lp or "owner's correction" in ls or "owner observed" in ls:
        return "owner"
    if "/returns/" in lp or lp.startswith("dispatch/returns/"):
        return "return"
    if base in ("bus_log.md", "tool_needs.md", "open_items.jsonl", "open_items.md") or "/dispatch/" in lp:
        return "bus"
    return "repo"


def _is_self(p):
    if p.replace("\\", "/").rsplit("/", 1)[-1] in SELF_NAMES:
        return True
    me = globals().get("__file__")
    return bool(me and os.path.exists(p) and os.path.realpath(p) == os.path.realpath(me))


def _is_index_json(rel):
    r = rel.replace("\\", "/")
    return r.endswith("audit/REPOSITORY_STATUS.json") or ("/audit/repositories/" in ("/" + r) and r.endswith(".json"))


def _make_hit(where, fkey, klass, tags=(), dates=(), snippet="", is_index=False):
    return {"where": where, "file_key": fkey, "class": klass, "tags": list(tags), "dates": list(dates), "snippet": snippet, "is_index": is_index}


def _scan_index_json(src, text, spec):
    if spec["anchors"] and not any(a in text.lower() for a in spec["anchors"]):
        return []
    try:
        obj = json.loads(text)
    except ValueError:
        return []
    entries = obj if isinstance(obj, list) else ([obj] if isinstance(obj, dict) else [])
    hits = []
    for e in entries:
        if not isinstance(e, dict):
            continue
        rname = e.get("repository") or src
        for k in ("existing_audit_paths", "test_candidate_paths", "doc_paths", "code_paths", "paths"):
            for lp in (e.get(k) or []):
                if isinstance(lp, str) and not _is_self(lp) and window_matches(spec, "", lp):
                    loc = "%s:%s" % (rname, lp)
                    hits.append(_make_hit(loc, loc, classify_hit(lp), dates=DATE_RE.findall(lp), snippet="indexed in " + src, is_index=True))
    return hits


def _scan_text(repo, rel, text, spec):
    rel = rel.replace("\\", "/")
    if _is_index_json(rel):
        return _scan_index_json("%s:%s" % (repo, rel), text, spec)
    if spec["anchors"] and not any(a in (text + "\n" + rel).lower() for a in spec["anchors"]):
        return []
    hits, lines = [], (text.splitlines() or [""])
    for i, ln in enumerate(lines):
        win = " ".join(lines[max(0, i - 1): min(len(lines), i + 2)])
        if window_matches(spec, win, rel if i == 0 else ""):
            tw = " ".join(lines[max(0, i - 2): min(len(lines), i + 3)])
            hits.append(_make_hit("%s:%s:%d" % (repo, rel, i + 1), "%s:%s" % (repo, rel), classify_hit(rel, ln),
                                  sorted(set(STATUS_RE.findall(tw))), DATE_RE.findall(rel + " " + tw), _norm(ln)[:180]))
    return hits


def _decode(raw):
    if b"\x00" in raw[:4096] and raw[:2] not in (b"\xff\xfe", b"\xfe\xff"):
        return None
    for enc in (("utf-16",) if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else ()) + ("utf-8-sig",):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            pass
    return None


def search_local_roots(roots, spec):
    hits, unread, missing, nf, nz = [], [], [], 0, 0
    for root in roots:
        if not os.path.exists(root):
            missing.append(root)
            continue
        rlabel = os.path.basename(os.path.normpath(root)) or root
        base = os.path.dirname(root) or "." if os.path.isfile(root) else root
        walker = [(base, [], [os.path.basename(root)])] if os.path.isfile(root) else os.walk(root)
        for dp, dns, fns in walker:
            dns[:] = sorted(d for d in dns if d not in SKIP_DIRS)
            for fn in sorted(fns):
                full = os.path.join(dp, fn)
                if _is_self(full):
                    continue
                rel = os.path.relpath(full, base).replace("\\", "/")
                ext = os.path.splitext(fn)[1].lower()
                if ext == ".zip" and ("returns" in rel or "audit" in rel):
                    try:
                        with zipfile.ZipFile(full, "r") as zf:
                            for zn in sorted(zf.namelist()):
                                if _is_self(zn):
                                    continue
                                zrel, zext = "%s!%s" % (rel, zn), os.path.splitext(zn)[1].lower()
                                if zext not in TEXT_EXTS:
                                    if window_matches(spec, "", zrel):
                                        loc = "%s:%s" % (rlabel, zrel)
                                        hits.append(_make_hit(loc, loc, classify_hit(zrel), dates=DATE_RE.findall(zrel), snippet="zip filename match"))
                                    continue
                                nz += 1
                                zt = _decode(zf.read(zn))
                                unread.append("%s:%s" % (rlabel, zrel)) if zt is None else hits.extend(_scan_text(rlabel, zrel, zt, spec))
                    except (OSError, zipfile.BadZipFile):
                        unread.append("%s:%s" % (rlabel, rel))
                elif ext not in TEXT_EXTS:
                    if window_matches(spec, "", rel):
                        loc = "%s:%s" % (rlabel, rel)
                        hits.append(_make_hit(loc, loc, classify_hit(rel), dates=DATE_RE.findall(rel), snippet="filename match (%s)" % (ext or "binary")))
                else:
                    nf += 1
                    try:
                        with open(full, "rb") as f:
                            txt = _decode(f.read())
                    except OSError:
                        txt = None
                    unread.append("%s:%s" % (rlabel, rel)) if txt is None else hits.extend(_scan_text(rlabel, rel, txt, spec))
    return {"hits": hits, "unread": unread, "missing": missing, "files_read": nf, "zip_entries_read": nz}


def _http_get(url, headers=None, timeout=15):
    key = (url, tuple(sorted((headers or {}).items())))
    if key not in _HTTP_CACHE:
        hdrs = {"User-Agent": "JinnZ2-TN26-PriorRead/0.1"}
        hdrs.update(headers or {})
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=hdrs), timeout=timeout, context=ssl.create_default_context()) as r:
                _HTTP_CACHE[key] = (r.status, r.read().decode("utf-8", errors="replace"), None)
        except urllib.error.HTTPError as e:
            _HTTP_CACHE[key] = (e.code, "", "HTTP %d" % e.code)
            e.close()
        except (urllib.error.URLError, ssl.SSLError, TimeoutError, OSError) as e:
            _HTTP_CACHE[key] = (0, "", str(getattr(e, "reason", e)))
    return _HTTP_CACHE[key]


def _gh_search_call(query, token):
    path = "/search/code?q=%s&per_page=30" % urllib.parse.quote(query)
    accept = "application/vnd.github.text-match+json"
    if token:
        st, body, err = _http_get("https://api.github.com" + path, {"Accept": accept, "Authorization": "Bearer " + token})
        return "urllib+token", (json.loads(body) if st == 200 else None), (None if st == 200 else (err or "HTTP %d" % st))
    gh_bin = shutil.which("gh")
    if gh_bin:
        try:
            p = subprocess.run([gh_bin, "api", "-H", "Accept: " + accept, path], capture_output=True, text=True, timeout=20)
            if p.returncode == 0 and p.stdout.strip():
                return "gh-cli", json.loads(p.stdout), None
            return "gh-cli", None, _norm(p.stderr or p.stdout)[:120] or ("gh exit %d" % p.returncode)
        except (OSError, subprocess.SubprocessError, ValueError) as e:
            return "gh-cli", None, str(e)[:120]
    st, body, err = _http_get("https://api.github.com" + path, {"Accept": accept})
    return "urllib-unauth", (json.loads(body) if st == 200 else None), (None if st == 200 else (err or "HTTP %d" % st))


def _public_fallback(owner, spec):
    hits, checked, errs, extra_raw = [], [], [], []
    st, body, err = _http_get("https://api.github.com/repos/%s/JinnZ2/git/trees/main?recursive=1" % owner, {"Accept": "application/vnd.github+json"})
    if st == 200:
        entries = json.loads(body).get("tree", [])
        checked.append("%s/JinnZ2 tree (%d paths)" % (owner, len(entries)))
        for it in entries:
            p = it.get("path", "")
            if p and not _is_self(p) and window_matches(spec, "", p):
                if os.path.splitext(p)[1].lower() in TEXT_EXTS and len(extra_raw) < 6:
                    extra_raw.append(("JinnZ2", "main", p))
                else:
                    loc = "%s/JinnZ2:%s" % (owner, p)
                    hits.append(_make_hit(loc, loc, classify_hit(p), dates=DATE_RE.findall(p), snippet="path in JinnZ2 git tree"))
    else:
        errs.append("tree %s" % (err or st))
    for repo, br, rel in list(PUBLIC_FALLBACK_RAW) + extra_raw:
        rst, rbody, rerr = _http_get("https://raw.githubusercontent.com/%s/%s/%s/%s" % (owner, repo, br, rel))
        if rst == 200:
            checked.append("%s/%s:%s" % (owner, repo, rel))
            hits.extend(_scan_text("%s/%s" % (owner, repo), rel, rbody, spec))
        elif rst != 404:
            errs.append("%s:%s %s" % (repo, rel, rerr or rst))
    return hits, checked, errs


def search_github(owner, spec, token=""):
    scope = "user:%s" % owner
    queries = []
    if spec["doi_suffix"] or spec["doi"]:
        queries.append("%s %s" % (spec["doi_suffix"] or ('"%s"' % spec["doi"]), scope))
    if spec["surnames"]:
        lead = spec["surnames"][0] if spec["year"] else " ".join(spec["surnames"][:2])
        q = "%s%s %s" % (lead, (" " + spec["year"]) if spec["year"] else "", scope)
        if q not in queries:
            queries.append(q)
    if len(queries) < 2 and spec["title_words"]:
        queries.append("%s %s" % (" ".join(spec["title_words"][:5]), scope))
    queries = queries[:2]
    if not queries:
        return {"mode": "none", "hits": [], "queries": [], "incomplete": False, "error": "empty query"}

    hits, incomplete, route = [], False, "github"
    for q in queries:
        route, data, err = _gh_search_call(q, token)
        if err is not None:
            fb_hits, fb_chk, fb_err = _public_fallback(owner, spec)
            return {"mode": "public-fallback", "hits": fb_hits, "queries": queries, "incomplete": True,
                    "auth_error": err, "fallback_checked": fb_chk, "fallback_errors": fb_err}
        incomplete = incomplete or bool(data.get("incomplete_results"))
        for it in data.get("items", []):
            rfull = (it.get("repository") or {}).get("full_name") or owner
            p = it.get("path") or ""
            if not p or _is_self(p) or _is_index_json(p):
                continue
            matched = False
            for tm in (it.get("text_matches") or []):
                frag = tm.get("fragment") or ""
                if window_matches(spec, frag, p):
                    matched = True
                    best = next((ln for ln in frag.splitlines() if any(a in ln.lower() for a in spec["anchors"])), frag)
                    loc = "%s:%s" % (rfull, p)
                    hits.append(_make_hit(loc, loc, classify_hit(p, frag), sorted(set(STATUS_RE.findall(frag))),
                                          DATE_RE.findall(p + " " + frag), _norm(best)[:180]))
            if not matched and window_matches(spec, "", p):
                loc = "%s:%s" % (rfull, p)
                hits.append(_make_hit(loc, loc, classify_hit(p), dates=DATE_RE.findall(p), snippet="path match"))

    rst, rbody, _ = _http_get("https://raw.githubusercontent.com/%s/JinnZ2/main/audit/REPOSITORY_STATUS.json" % owner)
    if rst == 200:
        hits.extend(_scan_index_json("%s/JinnZ2:audit/REPOSITORY_STATUS.json" % owner, rbody, spec))
    return {"mode": route, "hits": hits, "queries": queries, "incomplete": incomplete, "error": None}


def _rank_and_dedupe(hits):
    def _dkey(ds):
        return -int((sorted(re.sub(r"[-_]", "", d) for d in ds)[-1] + "00")[:8]) if ds else 0
    seen, out = {}, []
    for h in sorted(hits, key=lambda x: (CLASS_ORDER.index(x["class"]), _dkey(x["dates"]), 1 if x["is_index"] else 0, x["where"])):
        fk = h["file_key"]
        if fk not in seen:
            seen[fk] = dict(h)
            out.append(seen[fk])
        else:
            seen[fk]["tags"] = sorted(set(seen[fk]["tags"]) | set(h["tags"]))
    return out


def check_prior_read(author="", title="", doi="", query="", near="", local_roots=None, use_github=True, owner=GITHUB_OWNER, token=""):
    spec = parse_source(author, title, doi, query, near)
    if not spec["surnames"] and not spec["title_words"] and not spec["doi"]:
        return {"state": "UNCHECKED", "line": "PRIOR-READ: UNCHECKED [%s] empty author/title/DOI query" % spec["label"], "hits": []}
    all_hits, searched, unchecked = [], [], []
    if local_roots:
        loc = search_local_roots(local_roots, spec)
        all_hits.extend(loc["hits"])
        if loc["missing"]:
            unchecked.append("missing local root(s): " + ", ".join(loc["missing"]))
        if loc["unread"]:
            unchecked.append("%d unreadable file(s)" % len(loc["unread"]))
        if loc["files_read"] or loc["zip_entries_read"]:
            searched.append("local (%s: %d text files, %d zip entries, linked-repo path index)" % (", ".join(local_roots), loc["files_read"], loc["zip_entries_read"]))
        elif not loc["missing"]:
            unchecked.append("local root had 0 readable text files")
    if use_github:
        gh = search_github(owner, spec, token)
        all_hits.extend(gh["hits"])
        if gh["mode"] == "public-fallback":
            nfb = len(gh.get("fallback_checked") or [])
            unchecked.append("GitHub unreachable (%s)" % ("; ".join((gh.get("fallback_errors") or [])[:2]) or gh["auth_error"]) if nfb == 0
                             else "GitHub /search/code unavailable (%s; set GITHUB_TOKEN for full cross-repo text search); 0 hits in %d public index/tree sources" % (gh["auth_error"], nfb))
        elif gh.get("error"):
            unchecked.append("GitHub search failed: " + gh["error"])
        else:
            searched.append("GitHub code search (%s: %s + REPOSITORY_STATUS.json)" % (gh["mode"], " ; ".join(gh["queries"])))
            if gh.get("incomplete"):
                unchecked.append("GitHub code search reported incomplete_results=true")

    ranked = _rank_and_dedupe(all_hits)
    if ranked:
        chosen, classes = [], set()
        for h in ranked:
            if h["class"] not in classes and len(chosen) < 3:
                chosen.append(h)
                classes.add(h["class"])
        for h in ranked:
            if h not in chosen and len(chosen) < 3:
                chosen.append(h)
        shown = ["%s (%s)%s" % (h["where"], h["class"], (" [" + " ".join(h["tags"][:4]) + "]") if h["tags"] else "") for h in chosen]
        more = (" (+%d more files)" % (len(ranked) - len(shown))) if len(ranked) > len(shown) else ""
        return {"state": "FOUND", "hits": ranked,
                "line": "PRIOR-READ: FOUND [%s] %s%s (memory, past chats not reachable by script)" % (spec["label"], "; ".join(shown), more)}

    if unchecked or not searched:
        why = "; ".join(unchecked) if unchecked else "no search channel enabled"
        if searched:
            why += "; 0 hits in " + "; ".join(searched)
        return {"state": "UNCHECKED", "hits": [], "line": "PRIOR-READ: UNCHECKED [%s] %s (memory, past chats also not reachable by script)" % (spec["label"], why)}

    unreach = ("uncloned repo bodies, " if not use_github else "") + "memory, past chats, binary interiors"
    return {"state": "NOT FOUND", "hits": [], "line": "PRIOR-READ: NOT FOUND [%s] searched %s (%s not reachable by script)" % (spec["label"], "; ".join(searched), unreach)}


def format_verbose(res):
    lines = [res["line"]]
    for h in res["hits"][:8]:
        t = (" [" + " ".join(h["tags"]) + "]") if h["tags"] else ""
        lines.append("  %-6s %s%s -> %s" % (h["class"], h["where"], t, h["snippet"]))
    if len(res["hits"]) > 8:
        lines.append("  ... %d additional file(s) omitted" % (len(res["hits"]) - 8))
    lines.append("  G9 note: a cited review does not override the owner's direct observation by default; state each channel's scope.")
    return "\n".join(lines)


def run_selftest():
    import tempfile
    d = tempfile.mkdtemp(prefix="tn26_")
    os.makedirs(os.path.join(d, "audit"))
    os.makedirs(os.path.join(d, "dispatch", "returns", "WO-T"))
    with open(os.path.join(d, "audit", "REPOSITORY_STATUS.json"), "w", encoding="utf-8") as f:
        json.dump([{"repository": "JinnZ2/thermodynamic-accountability-framework", "existing_audit_paths": [
            "docs/audits_2026_11/decision_model_blind_spots_jev_llm.pdf",
            "docs/audits_2026_11/scope_audit_karst_2023_mycorrhizal_networks.pdf"]}], f)
    with open(os.path.join(d, "dispatch", "BUS_LOG.md"), "w", encoding="utf-8") as f:
        f.write("2026-12-11 BUS NOTE | Owner OBSERVED; WITHDRAWN; Karst, Jones & Hoeksema 2023 doi 10.1038/s41559-023-01986-1\n")
    with zipfile.ZipFile(os.path.join(d, "dispatch", "returns", "WO-T", "p.zip"), "w") as zf:
        zf.writestr("return.md", "Draft cited Karst et al. 2023 [UNMEASURED].\n")
    rf = check_prior_read(author="Karst, Jones & Hoeksema 2023", doi="10.1038/s41559-023-01986-1", local_roots=[d], use_github=False)
    assert rf["state"] == "FOUND" and "scope_audit_karst_2023_mycorrhizal_networks.pdf" in rf["hits"][0]["where"]
    assert not any("decision_model_blind_spots" in h["where"] for h in rf["hits"]) and any("p.zip!return.md" in h["where"] for h in rf["hits"])
    rn = check_prior_read(author="Roper, Seminara et al. 2010", doi="10.1073/pnas.1003577107", local_roots=[d], use_github=False)
    ru = check_prior_read(author="Roper, Seminara et al. 2010", local_roots=[os.path.join(d, "missing")], use_github=False)
    assert rn["state"] == "NOT FOUND" and ru["state"] == "UNCHECKED"
    shutil.rmtree(d, ignore_errors=True)
    print("SELFTEST PASS: FOUND (audit PDF + owner + zip return), NOT FOUND, and UNCHECKED verified.")
    return 0


def run_codepad_defaults():
    for s in DEFAULT_SOURCES:
        r = check_prior_read(s.get("author", ""), s.get("title", ""), s.get("doi", ""), s.get("query", ""), s.get("near", ""),
                             LOCAL_ROOTS, USE_GITHUB, GITHUB_OWNER, GITHUB_TOKEN)
        print(format_verbose(r) if VERBOSE else r["line"])


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if not argv:
        return run_codepad_defaults() or 0
    ap = argparse.ArgumentParser(description="TN26 prior-read gate (GitHub search + local clone)")
    ap.add_argument("query", nargs="*")
    ap.add_argument("--author", default="")
    ap.add_argument("--title", default="")
    ap.add_argument("--doi", default="")
    ap.add_argument("--near", default="")
    ap.add_argument("--local", action="append", default=[])
    ap.add_argument("--no-github", action="store_true")
    ap.add_argument("--owner", default=GITHUB_OWNER)
    ap.add_argument("--token", default="")
    ap.add_argument("--verbose", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(argv)
    if a.selftest:
        return run_selftest()
    r = check_prior_read(a.author, a.title, a.doi, " ".join(a.query), a.near, a.local or LOCAL_ROOTS, not a.no_github, a.owner, a.token or GITHUB_TOKEN)
    print(json.dumps(r, indent=2, ensure_ascii=False) if a.json else (format_verbose(r) if a.verbose else r["line"]))
    return {"FOUND": 0, "NOT FOUND": 1, "UNCHECKED": 3}[r["state"]]


if __name__ == "__main__":
    if len(sys.argv) <= 1:
        run_codepad_defaults()
    else:
        sys.exit(main())
