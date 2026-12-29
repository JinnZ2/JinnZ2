#!/usr/bin/env python3
"""build_index.py - read every data file in a folder of repos and write the index a reader needs.

  python3 build_index.py index  CLONES_DIR OUT_DIR [--only repo,repo]
  python3 build_index.py check  CLONES_DIR OUT_DIR     (re-reads the CSV copies against the originals)
  python3 build_index.py --selftest

CLONES_DIR holds one git checkout per repo. Python standard library only; read-only on the clones.
What it will not do: guess. A unit, a method or a meaning is written only when a file says it,
and the column beside it names that file. Otherwise the slot reads VOID. What a field's name suggests
about its unit goes in its own column, name_suggests, and never counts as a unit.
"""
import csv, hashlib, io, json, os, re, subprocess, sys
from collections import Counter, OrderedDict

csv.field_size_limit(1 << 30)
VOID = "VOID"
DATA_EXT = {".json": "json", ".jsonl": "jsonl", ".csv": "csv", ".tsv": "tsv", ".yaml": "yaml", ".yml": "yaml"}
BINARY_DATA = {".xlsx", ".npy", ".npz", ".u16", ".parquet", ".db", ".sqlite", ".pkl"}
# Left out of the field index, each with its reason. Every one is listed in left_out.csv.
SKIP = [
    (re.compile(r"(^|/)(node_modules|vendor|third_party)/"), "copy of someone else's package"),
    (re.compile(r"(^|/)atlas/remote/"), "copy of a file kept in another JinnZ2 repo"),
    (re.compile(r"(^|/)(superseded|v\d+_superseded|legacy)/"), "superseded by a later version in the same repo"),
    (re.compile(r"(^|/)snapshots/(original-head|base|main)/"), "frozen copy taken for a review"),
    (re.compile(r"(^|/)(package(-lock)?|tsconfig[^/]*|composer|deno)\.json$"), "build settings, not data"),
    (re.compile(r"(^|/)(\.github|\.vscode|\.claude|\.devcontainer)/"), "tool settings, not data"),
    (re.compile(r"(^|/)(\.pre-commit-config|mkdocs|docker-compose[^/]*|environment)\.ya?ml$"), "tool settings, not data"),
    (re.compile(r"^runs/(station_|necedah_|diffusion_phase|growth_in_place)"), "held: not indexed yet"),
    (re.compile(r"(^|/)AI_INDEX\.json$"), "file listing written by a script, not data"),
    (re.compile(r"^audit/PROJECT_STATUS\.json$"), "audit status card, same shape in every repo; described once in README.md"),
]
THIRD_PARTY_REPOS = {"gods-eye-view-fork": "fork of another author's project"}
# Units read off a field's own name. Longest suffix wins. Only suffixes with one common reading.
NAME_UNITS = OrderedDict(sorted({
    "_mg_l": "mg/L", "_ng_l": "ng/L", "_ug_l": "ug/L", "_mg_kg": "mg/kg", "_ppm": "ppm", "_ppb": "ppb",
    "_mt": "Mt", "_kg": "kg", "_km": "km", "_mm": "mm", "_cm": "cm", "_nm": "nm", "_um": "um",
    "_km2": "km^2", "_m2": "m^2", "_m3": "m^3", "_cfs": "ft^3/s", "_ft": "ft", "_acres": "acres",
    "_hz": "Hz", "_khz": "kHz", "_mhz": "MHz", "_ghz": "GHz", "_kwh": "kWh", "_mwh": "MWh", "_gwh": "GWh",
    "_twh": "TWh", "_kw": "kW", "_mw": "MW", "_gw": "GW", "_mj": "MJ", "_gj": "GJ", "_kj": "kJ", "_ev": "eV",
    "_kpa": "kPa", "_mpa": "MPa", "_gpa": "GPa", "_psi": "psi", "_deg": "degree of angle", "_rad": "rad",
    "_deg_c": "degC", "_temp_c": "degC", "_t_c": "degC", "_degc": "degC", "_celsius": "degC",
    "_sec": "s", "_seconds": "s", "_ms": "ms", "_hours": "h", "_minutes": "min", "_days": "d", "_years": "yr",
    "_pct": "percent", "_percent": "percent", "_%": "percent", "_frac": "fraction, 0 to 1", "_usd": "US dollars",
    "_db": "dB", "_bytes": "bytes", "_mb": "MB", "_kv": "kV", "_mv": "mV", "_ma": "mA", "_wh": "Wh",
    "_utc": "date and time, UTC", "_elev_m": "m", "_length_m": "m", "_delta_m": "m", "_depth_m": "m", "_height_m": "m",
}.items(), key=lambda kv: -len(kv[0])))
MISSING_TEXT = {"void", "na", "n/a", "nan", "none", "null", "unknown", "not_recorded", "not recorded", "tbd", "?", "-", "--"}
MAX_CSV_BYTES = 1_000_000
# JSON is already plain text. A CSV copy is made for tables of data, not for these working listings:
NO_COPY = re.compile(r"(^|/)(data/training|number-provenance[^/]*|test-discovery|schedules|snapshots|manifest[^/]*|AI_[A-Z]+)(/|\.|$)")


# Letters that stand for more than one unit in these repos. The hint says so instead of choosing.
TWO_READINGS = {"ms": "ms, or m/s, or mS", "MW": "MW or mW", "Mt": "Mt (million tonnes) or t (metric tonne)"}


def unit_from_name(field, lo=None, hi=None):
    """what the name suggests. A hint, never written in the units column."""
    parts = field.replace("[]", "").split(".")
    if re.search(r"_per_|_M[23]$", parts[-1]) or any(p.startswith("corr") for p in parts) or parts[-2:] == ["polynomial", "max_deg"]:
        return None                          # a rate, a model number, a table of correlations, the degree of a polynomial
    u = _unit_from_suffix(parts[-1].lower())
    if u == "percent" and hi is not None and 0 < hi <= 1:
        return "percent, or a fraction: no value is above 1"
    if u and u.startswith("fraction") and hi is not None and hi > 1:
        return "fraction, but a value is above 1"
    return TWO_READINGS.get(u, u)


def _unit_from_suffix(last):
    for suf, u in NAME_UNITS.items():
        if last.endswith(suf) or last == suf[1:]:
            if last == suf[1:] and len(suf) < 5:
                continue
            return u
    return None


def skip_reason(repo, path):
    if repo in THIRD_PARTY_REPOS:
        return THIRD_PARTY_REPOS[repo]
    for rx, why in SKIP:
        if rx.search(path):
            return why
    return None


def git(repo_dir, *a):
    return subprocess.run(["git", "-C", repo_dir, *a], capture_output=True, text=True, errors="replace").stdout


def sniff_delim(text):
    head = [l for l in text.splitlines()[:40] if l.strip() and not l.startswith("#")][:1]
    if not head:
        return ","
    return "\t" if head[0].count("\t") > head[0].count(",") else ","


def read_records(path, kind):
    """-> (records, list_key, delimiter, note). records is a list of dicts."""
    raw = open(path, "rb").read()
    text = raw.decode("utf-8-sig", errors="replace")
    if kind in ("csv", "tsv"):
        d = sniff_delim(text)
        lines = text.splitlines()
        i = 0
        while i < len(lines) and (not lines[i].strip() or lines[i].startswith("#")):
            i += 1
        rows = [r for r in csv.reader(io.StringIO("\n".join(lines[i:])), delimiter=d) if r]
        if not rows:
            return [], "", d, "empty file"
        head = [h.strip() or f"(column {n + 1}, no name)" for n, h in enumerate(rows[0])]
        odd = sum(len(r) != len(head) for r in rows[1:])
        notes = []
        if i:
            notes.append(f"{i} comment line(s) above the header")
        if odd:
            notes.append(f"{odd} row(s) with a different number of cells than the header")
        if (d == "\t") != (kind == "tsv"):
            notes.append("cells are separated by TABS although the file is named .csv" if d == "\t" else "cells are separated by commas although the file is named .tsv")
        return [dict(zip(head, r)) for r in rows[1:]], "", d, "; ".join(notes)
    if kind == "jsonl":
        out, bad = [], 0
        for l in text.splitlines():
            if l.strip():
                try:
                    out.append(json.loads(l))
                except ValueError:
                    bad += 1
        return [x if isinstance(x, dict) else {"(value)": x} for x in out], "", "", f"{bad} line(s) that are not valid JSON" if bad else ""
    if kind == "json":
        j = json.loads(text)
        if isinstance(j, list):
            return [x if isinstance(x, dict) else {"(value)": x} for x in j], "", "", ""
        if isinstance(j, dict):
            return [j], "", "", ""
        return [{"(value)": j}], "", "", ""
    # YAML: no parser in the standard library, so only top-level names are read
    keys = re.findall(r"^([A-Za-z_][\w .-]*):", text, re.M)
    return [dict.fromkeys(keys, "")] if keys else [], "", "", "YAML: top-level field names only"


def flatten(obj, prefix="", depth=0, out=None):
    if out is None:
        out = []
    if isinstance(obj, dict) and depth < 4:
        if len(obj) > 40 or (len(obj) > 6 and sum(bool(re.search(r"\d|[/ ]", str(k))) for k in obj) > 0.6 * len(obj)):
            for k, v in obj.items():       # a lookup: names are data, not fields
                flatten(v, prefix + ".*" if prefix else "*", depth + 1, out)
        elif obj:
            for k, v in obj.items():
                flatten(v, f"{prefix}.{k}" if prefix else str(k), depth + 1, out)
        else:
            out.append((prefix, {}))
    elif isinstance(obj, list) and depth < 4:
        if obj and all(isinstance(x, dict) for x in obj):
            for x in obj:
                flatten(x, prefix + "[]", depth + 1, out)
        else:
            out.append((prefix, obj))
    else:
        out.append((prefix, obj))
    return out


class Field:
    __slots__ = ("seen", "filled", "empty", "missing", "types", "lo", "hi", "sample")

    def __init__(self):
        self.seen = self.filled = self.empty = 0
        self.missing, self.types = Counter(), Counter()
        self.lo = self.hi = self.sample = None

    def add(self, v):
        self.seen += 1
        if v is None or v == "" or v == [] or v == {}:
            self.empty += 1
            if v is None:
                self.missing["null"] += 1
            return
        if isinstance(v, str) and v.strip().lower() in MISSING_TEXT:
            self.missing[v.strip()] += 1
            return
        self.filled += 1
        n = None
        if isinstance(v, bool):
            t = "true/false"
        elif isinstance(v, (int, float)):
            t, n = "number", v
        elif isinstance(v, str):
            try:
                n = float(v); t = "number"
            except ValueError:
                t = "date" if re.match(r"^\d{4}-\d\d-\d\d", v) else "true/false" if v.lower() in ("true", "false") else "text"
        else:
            t = "list" if isinstance(v, list) else "group"
        self.types[t] += 1
        if n is not None and n == n and abs(n) != float("inf"):
            self.lo = n if self.lo is None else min(self.lo, n)
            self.hi = n if self.hi is None else max(self.hi, n)
        if self.sample is None and t != "group":
            s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
            self.sample = re.sub(r"\s+", " ", s)[:48]


def schema_objects(repo_dir, files):
    """every object described in the repo's own schema files: [(all its property names, {name: description}, file)]"""
    objs = []
    def walk(node, path):
        if isinstance(node, dict):
            pr = node.get("properties")
            if isinstance(pr, dict) and pr:
                d = {k: re.sub(r"\s+", " ", v["description"]).strip()[:240] for k, v in pr.items()
                     if isinstance(v, dict) and isinstance(v.get("description"), str)}
                if d:
                    objs.append((set(pr), d, path))
            for v in node.values():
                walk(v, path)
        elif isinstance(node, list):
            for v in node:
                walk(v, path)
    for f in files:
        if f.endswith(".json") and "schema" in f.lower() and not skip_reason("", f):
            try:
                walk(json.load(open(os.path.join(repo_dir, f), encoding="utf-8")), f)
            except (ValueError, OSError):
                pass
    return objs


def schema_text(objs, siblings, name):
    """a schema speaks for a field only when it describes the field's whole group: 3+ names shared and 60% of the group"""
    hits = {}
    for names, d, path in objs:
        both = len(names & siblings)
        if name in d and both >= 3 and both >= 0.6 * len(siblings):
            hits.setdefault(d[name], path)
    return next(iter(hits.items())) if len(hits) == 1 else None


NAME = r"[A-Za-z_][A-Za-z0-9_.\[\]]*"
FIELD_HEAD = {"field", "fields", "column", "columns", "key", "keys", "slot", "slots", "variable", "attribute", "property", "parameter", "name"}
UNIT_IN_TEXT = re.compile(r"[(\[](mg/L|ng/L|ug/L|µg/L|mg/kg|kg|km|mm|cm|nm|m|s|ms|h|min|yr|years|days|d|Hz|kHz|MHz|GHz|W|kW|MW|GW|J|kJ|MJ|GJ|kWh|MWh|GWh|"
                          r"TWh|eV|Pa|kPa|MPa|GPa|K|degC|°C|deg|degrees|rad|V|mV|kV|A|mA|T|mT|ppm|ppb|%|percent|USD|\$|tonnes|t|Mt|bits|bytes|dB|1/s|m/s|m²|m³|m\^2|m\^3|W/m²|W/m\^2|J/K)[)\]]")


def text_descriptions(repo_dir, files):
    """{folder: {field: {(text, "file:line")}}} from field tables and lists in .md, and comments beside a field in .py"""
    out = {}
    def put(f, n, name, text):
        text = re.sub(r"\s+", " ", re.sub(r"[*`]", "", text)).strip(" -:|.")
        if len(text) > 4 and not re.match(r"(noqa|type:|pragma|TODO)", text):
            out.setdefault(os.path.dirname(f), {}).setdefault(name, {}).setdefault(text[:240], f"{f}:{n}")
    for f in files:
        if skip_reason("", f) or not f.endswith((".md", ".py")):
            continue
        try:
            lines = open(os.path.join(repo_dir, f), encoding="utf-8", errors="replace").read().splitlines()
        except OSError:
            continue
        head = None
        for n, l in enumerate(lines, 1):
            if f.endswith(".md"):
                if l.lstrip().startswith("|"):
                    c = [x.strip() for x in l.strip().strip("|").split("|")]
                    if head is None:
                        head = c[0].strip("`* ").lower() in FIELD_HEAD and len(c) > 1
                        want = next((i for i, x in enumerate(c) if re.match(r"(meaning|description|what|definition|notes?|content|holds)", x.strip("`* ").lower())), 1) if head else 1
                    elif head and len(c) > want:
                        for m in re.findall(rf"`({NAME})`", c[0]) or ([c[0]] if re.fullmatch(NAME, c[0]) else []):
                            put(f, n, m, c[want])
                    continue
                head = None
                m = re.match(rf"\s*[-*]\s+\**`({NAME})`\**\s*(?:\([^)]*\))?\s*(?::|—|–|-|=)\s+(.+)", l)
                if m:
                    put(f, n, m[1], m[2])
            else:
                m = re.match(rf"""\s*(?:["']({NAME})["']\s*:|({NAME})\s*:\s*[A-Za-z][\w\[\], .|]*(?:=[^#]*)?)[^#]*#\s*(.+)""", l)
                if m:
                    put(f, n, m[1] or m[2], m[3])
    return out


GENERIC = {"id", "name", "note", "notes", "source", "sources", "label", "status", "type", "kind", "date", "title", "description", "value",
           "path", "file", "tags", "version", "url", "text", "summary", "data", "state", "class", "category", "key", "n", "x", "y", "scope", "claim"}


def find_text(desc, d, name):
    """a table, list or comment speaks for files in its own folder, and for folders under it except from the repo's top page.
    Everyday names (id, note, status) are taken from the same folder only. Two different texts = no answer."""
    first = d
    while True:
        t = desc.get(d, {}).get(name)
        if t and (d or not first):
            return next(iter(t.items())) if len(t) == 1 else None
        if not d or name in GENERIC:
            return None
        d = d.rpartition("/")[0]


def nearest_readme(files, d):
    while True:
        for n in ("README.md", "CLAIM_TABLE.md"):
            p = f"{d}/{n}" if d else n
            if p in files:
                return p
        if not d:
            return VOID
        d = d.rpartition("/")[0]


def group_files(paths):
    """One dataset per file, except a folder of 4+ files of one kind (numbers in folder names folded) = one dataset."""
    by = {}
    for p in paths:
        d, f = os.path.split(p)
        by.setdefault((re.sub(r"\d{2,}|(?<=_)\d+", "N", d), os.path.splitext(f)[1].lower()), []).append(p)
    out = {}
    for (d, ext), ps in by.items():
        if len(ps) >= 4 and DATA_EXT[ext] not in ("csv", "tsv"):
            out[f"{d}/*{ext}" if d else f"*{ext}"] = sorted(ps)
        else:
            for p in ps:
                out[p] = [p]
    return out


def table_in(records, whole_file_is_one):
    """the record list worth copying to CSV: (key, rows) - top level, or the one list of records inside a single object"""
    if not whole_file_is_one:
        return "", records
    best = ("", [])
    for k, v in records[0].items():
        if isinstance(v, list) and len(v) > len(best[1]) and all(isinstance(x, dict) for x in v):
            best = (k, v)
    return best


def cell(v):
    """how a value is written in a CSV copy. Text stays as it is; everything else is JSON, so 1 and "1" stay apart
    by the types row in fields.csv, and a missing key is an empty cell while JSON null is written null."""
    return v if isinstance(v, str) else json.dumps(v, ensure_ascii=False, sort_keys=True)


def write_copy(rows, path):
    names = list(OrderedDict((k, 1) for r in rows for k in r))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(names)
        for r in rows:
            w.writerow([cell(r[k]) if k in r else "" for k in names])
    return names


def copy_matches(rows, path):
    back = list(csv.reader(open(path, encoding="utf-8", newline="")))
    if not back or len(back) - 1 != len(rows):
        return False
    names = back[0]
    return all(b == [cell(r[k]) if k in r else "" for k in names] for r, b in zip(rows, back[1:])) \
        and set(names) == {k for r in rows for k in r}


def load_read_defs(here):
    """definitions.jsonl: slots filled by a reader who opened the source and names it"""
    out = {}
    p = os.path.join(here, "definitions.jsonl")
    if os.path.exists(p):
        for l in open(p, encoding="utf-8"):
            if l.strip():
                d = json.loads(l)
                out[(d["repo"], d["dataset"], d.get("field", ""))] = d
    return out


DS_COLS = ["repo", "dataset", "files", "format", "records", "what_it_is", "kind", "kind_from", "read_beside",
           "commit", "sha256", "plain_copy", "warning"]
F_COLS = ["repo", "dataset", "field", "type", "records_with_field", "filled", "left_empty", "missing_marks",
          "lowest", "highest", "example", "units", "units_from", "name_suggests", "how_obtained", "how_from", "meaning", "meaning_from"]
L_COLS = ["repo", "path", "why"]


def index_repo(root, repo, defs, out_dir):
    rd = os.path.join(root, repo)
    files = [f for f in git(rd, "ls-files", "-z").split("\0") if f]
    fset, head = set(files), git(rd, "rev-parse", "HEAD").strip()[:12]
    ds, fl, left, keep = [], [], [], []
    for f in files:
        ext = os.path.splitext(f)[1].lower()
        if ext in BINARY_DATA:
            if not skip_reason(repo, f):
                left.append((repo, f, f"{ext} is not plain text; see plain_copies.csv if it has a copy"))
        elif ext in DATA_EXT and not f.lower().endswith(".schema.json"):
            why = skip_reason(repo, f)
            (left.append((repo, f, why)) if why else keep.append(f))
    objs, tdesc = schema_objects(rd, files), text_descriptions(rd, files)
    for name, paths in sorted(group_files(keep).items()):
        fields, nrec, warn, h = OrderedDict(), 0, [], hashlib.sha256()
        kind = DATA_EXT[os.path.splitext(paths[0])[1].lower()]
        copy, inner = "", ""
        for p in paths:
            full = os.path.join(rd, p)
            raw = open(full, "rb").read()
            h.update(hashlib.sha256(raw).digest() if len(paths) > 1 else raw)
            try:
                recs, _, _, note = read_records(full, kind)
            except (ValueError, RecursionError) as e:
                warn.append(f"{os.path.basename(p)} does not parse: {str(e)[:60].replace("; ", ", ")}")
                continue
            if note:
                warn.append(note if len(paths) == 1 else f"{os.path.basename(p)}: {note}")
            nrec += len(recs)
            for r in recs:
                cnt = {}
                for k, v in flatten(r):
                    cnt.setdefault(k, []).append(v)
                for k, vs in cnt.items():
                    F = fields.setdefault(k, Field())
                    for v in vs:
                        F.add(v)
            if len(paths) == 1 and kind in ("json", "jsonl") and recs and not NO_COPY.search(p):
                one = kind == "json" and raw.lstrip()[:1] == b"{"
                key, rows = table_in(recs, one)
                if len(rows) >= 5:
                    dst = os.path.join(out_dir, "csv", repo, p + (f".{re.sub(r'[^A-Za-z0-9_-]', '_', key)}" if key else "") + ".csv")
                    write_copy(rows, dst)
                    big = os.path.getsize(dst) > MAX_CSV_BYTES
                    if big or not copy_matches(rows, dst):
                        os.remove(dst)
                        warn.append("no CSV copy: over 1 MB, read the original" if big else "no CSV copy: did not read back equal")
                    else:
                        copy, inner = os.path.relpath(dst, out_dir), key
            elif len(paths) == 1 and kind == "csv" and "TABS" in note and "different number" not in note:
                dst = os.path.join(out_dir, "csv", repo, p)
                write_copy(recs, dst)
                copy = os.path.relpath(dst, out_dir)
        D = defs.get((repo, name, ""), {})
        ds.append([repo, name, len(paths), kind, nrec, D.get("what", VOID), D.get("kind", VOID), D.get("from", VOID),
                   nearest_readme(fset, os.path.dirname(paths[0])), head, h.hexdigest(), copy,
                   "; ".join(OrderedDict.fromkeys(warn))])
        group = {}
        for k in fields:
            parts = k.replace("[]", "").split(".")
            for i in range(len(parts)):
                group.setdefault(".".join(parts[:i]), set()).add(parts[i])
        for k, F in fields.items():
            d = defs.get((repo, name, k), {})
            base = k.replace("[]", "").split(".")[-1]
            u, uf = d.get("units"), d.get("from")
            uf = uf if u else VOID
            hint = None if u or not (F.types.get("number") or "utc" in k.lower()) else unit_from_name(k, F.lo, F.hi)
            m, mf = d.get("meaning"), d.get("from")
            if not m:
                hit = find_text(tdesc, os.path.dirname(paths[0]), base) or schema_text(objs, group[k.replace("[]", "").rpartition(".")[0]], base)
                if hit:
                    m, mf = hit
                    q = UNIT_IN_TEXT.search(m)
                    if q and not d.get("units") and F.types.get("number"):
                        u, uf, hint = q[1], mf, None
            fl.append([repo, name, k, "+".join(t for t, _ in F.types.most_common()) or "always empty", F.seen, F.filled, F.empty,
                       "; ".join(f"{a} x{b}" for a, b in F.missing.most_common(4)),
                       "" if F.lo is None else repr(F.lo), "" if F.hi is None else repr(F.hi), F.sample or "",
                       u or VOID, uf or VOID, hint or "", d.get("how") or VOID, d.get("from") if d.get("how") else VOID, m or VOID, mf if m else VOID])
    return ds, fl, left


def write_csv(path, cols, rows):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(cols)
        w.writerows(rows)


def cmd_index(root, out, only):
    here = os.path.dirname(os.path.abspath(__file__))
    defs = load_read_defs(here)
    DS, FL, LO = [], [], []
    os.makedirs(os.path.join(out, "fields"), exist_ok=True)
    repos = sorted((r for r in os.listdir(root) if os.path.isdir(os.path.join(root, r, ".git"))), key=str.lower)
    for r in repos:
        if only and r not in only:
            continue
        a, b, c = index_repo(root, r, defs, out)
        DS += a; LO += c; FL += b
        if b:
            write_csv(os.path.join(out, "fields", r + ".csv"), F_COLS[1:], [x[1:] for x in b])
    write_csv(os.path.join(out, "datasets.csv"), DS_COLS, DS)
    write_csv(os.path.join(out, "left_out.csv"), L_COLS, LO)
    write_csv(os.path.join(out, "damaged.csv"), ["repo", "dataset", "what_is_wrong"],
              [(d[0], d[1], w) for d in DS for w in d[12].split("; ") if re.search(r"does not parse|not valid JSON|different number", w)])
    used = {(d[0], d[1]) for d in DS}
    lost = sorted({(a, b) for a, b, _ in defs if (a, b) not in used})
    fk = {(x[0], x[1], x[2]) for x in FL}
    lostf = sorted(k for k in defs if k[2] and k not in fk)
    print(f"repos {len(repos)}  datasets {len(DS)}  fields {len(FL)}  left out {len(LO)}  csv copies {sum(bool(d[11]) for d in DS)}")
    print(f"units stated {sum(x[11] != VOID for x in FL)}  only suggested by a name {sum(x[13] != '' for x in FL)}  "
          f"how filled {sum(x[14] != VOID for x in FL)}  meaning filled {sum(x[16] != VOID for x in FL)}")
    for x in lost + lostf:
        print("DEFINITION WITH NO DATA:", x)
    return 1 if lost or lostf else 0


def cmd_check(root, out):
    n = bad = 0
    for d in csv.DictReader(open(os.path.join(out, "datasets.csv"), encoding="utf-8", newline="")):
        if d["plain_copy"]:
            n += 1
            src = os.path.join(root, d["repo"], d["dataset"])
            recs = read_records(src, d["format"])[0]
            rows = recs if d["format"] in ("csv", "tsv") else table_in(recs, d["format"] == "json" and open(src, "rb").read().lstrip()[:1] == b"{")[1]
            if not copy_matches(rows, os.path.join(out, d["plain_copy"])):
                bad += 1
                print("DIFFERS", d["repo"], d["dataset"])
    print(f"copies read back {n}, equal {n - bad}, different {bad}")
    return 1 if bad else 0


def selftest():
    import tempfile
    ok = []
    ok.append(unit_from_name("sulfate_mg_l") == "mg/L" and unit_from_name("a.site_elev_m") == "m" and unit_from_name("beam") is None)
    ok.append(unit_from_name("team") is None and unit_from_name("comma") is None and unit_from_name("kg") is None)
    ok.append(unit_from_name("wind_speed_ms") == "ms, or m/s, or mS" and unit_from_name("gwh_per_km") is None
              and unit_from_name("x.no_M3") is None and unit_from_name("corr_spearman.a.pub_days") is None
              and unit_from_name("a_pct", 0.1, 0.9) != "percent" and unit_from_name("a_pct", 0.1, 30) == "percent")
    with tempfile.TemporaryDirectory() as t:
        rows = [{"a": 1, "b": "x,\"y\"\nz"}, {"a": None, "c": [1, 2]}, {"b": ""}]
        p = os.path.join(t, "q", "r.csv")
        write_copy(rows, p)
        ok.append(copy_matches(rows, p))
        ok.append(not copy_matches([{"a": 2, "b": "x"}] + rows[1:], p))      # a changed value is caught
        q = os.path.join(t, "s.csv")
        open(q, "w").write("# note\nyear\tx_mg_l\n1\t2\n2\tVOID\n")
        r, _, d, note = read_records(q, "csv")
        ok.append(d == "\t" and len(r) == 2 and "TABS" in note and "comment" in note)
        F = Field(); [F.add(x["x_mg_l"]) for x in r]
        ok.append(F.filled == 1 and F.missing["VOID"] == 1 and F.lo == 2.0)
    ok.append([k for k, _ in flatten({"a": {"b": 1}, "c": [{"d": 1}, {"d": 2}]})] == ["a.b", "c[].d", "c[].d"])
    ok.append(set(group_files([f"r/seed_{i}/x.json" for i in range(5)])) == {"r/seed_N/*.json"})
    print(f"selftest {sum(ok)}/{len(ok)}")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--selftest"]:
        sys.exit(selftest())
    if len(a) >= 3 and a[0] == "index":
        sys.exit(cmd_index(a[1], a[2], set(a[4].split(",")) if len(a) > 4 and a[3] == "--only" else None))
    if len(a) == 3 and a[0] == "check":
        sys.exit(cmd_check(a[1], a[2]))
    print(__doc__)
    sys.exit(2)
