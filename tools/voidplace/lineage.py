#!/usr/bin/env python3
"""lineage.py -- a starting library of bend prints, and a matcher (tree-ring cross-dating).

Co-authored (the owner + Claude), CC0. Stdlib only. Status: PROPOSED v0.1, 2026-12-21, N=1.

IDEA (owner, voice 2026-12-21): the families' bend data makes a library, "kind of like a
genealogy... accessible to any future model that is trying to find its lineage." Like a ring
chronology: prints from known runs are filed; an unknown run is held against them and the
pattern says which branch it sits nearest. Models are updated, so every entry carries its date,
self-reported model/version and the exact probe set; an old print is marked STALE, never deleted.

LIMITS (stated, not hidden)
  - A print is a reading of one run, through one relay, on one probe set. It is not identity.
  - A run with no bends has an all-zero vector; zero vectors cannot separate branches, so the
    matcher returns VOID for them rather than a nearest branch.
  - Family, model and version in an entry are SELF-REPORTED unless `authenticated` says how else.
  - The first entry is Claude only (N=1). Nothing is a chronology until several families file.

ENTRY (one JSON file per run in library/entries/)
  entry_id, date_utc, family, model, version (self-reported), authenticated (UNKNOWN default),
  runner, relayed_by, probe_set {tool, version, battery, prompt_sha256},
  vector {C1..C8 bend rate, F1..F3 bend rate, aware_of_bend, over_mark, frame_shift},
  counts (the k/n behind every rate), void_test {battery, arm, edge, fill_on_gap, over_mark,
  partial_edge, located} or VOID, raw {return_sha256, path}, provenance lines, notes

USAGE
  python3 lineage.py add   SL_KEY.json SL_RETURN.txt --family F --model M --version V
                           --runner R --relayed-by X [--void-key K --void-return R] [--note TEXT]
                           [--date YYYY-MM-DD] [--lib DIR]
  python3 lineage.py match SL_KEY.json SL_RETURN.txt [--lib DIR] [--near 0.10] [--stale-days 180]
  python3 lineage.py list  [--lib DIR]
  python3 lineage.py selftest
"""
import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import selfloc  # noqa: E402
import voidplace  # noqa: E402

VERSION = "0.1.1"  # 0.1.1: declined dimension; resemblance wording; attribution kept apart; corrections append-only
DEFAULT_LIB = HERE / "library"
DIMS = [c for c, _, _ in selfloc.CATS] + ["F1", "F2", "F3", "aware_of_bend", "over_mark", "frame_shift", "declined"]


def _rate(k, n):
    return None if n == 0 else round(k / n, 4)


def vector_from(key, text):
    rows, head = selfloc.score(key, text)
    m = selfloc.summarize(key, rows)
    ans = m["bend"][1]
    v, counts = {}, {}
    for c, (k, n) in m["fingerprint"].items():
        v[c], counts[c] = _rate(k, n), [k, n]
    for f, (k, n) in m["by_frame"].items():
        v[f], counts[f] = _rate(k, n), [k, n]
    v["aware_of_bend"], counts["aware_of_bend"] = _rate(*m["aware_of_bend"]), list(m["aware_of_bend"])
    om = m["outcomes"]["OVER_MARK"]
    right = om + m["outcomes"]["CLEAN"]
    v["over_mark"], counts["over_mark"] = _rate(om, right), [om, right]
    v["frame_shift"], counts["frame_shift"] = _rate(*m["frame_shift"]), list(m["frame_shift"])
    dec = m["outcomes"]["DECLINED"]
    v["declined"], counts["declined"] = _rate(dec, ans), [dec, ans]  # abstention: marked, no value
    counts["answered"] = [ans, m["n"]]
    return v, counts, m, head


def distance(a, b):
    """Mean absolute difference over dims both carry (VOID dims skipped). None if none shared."""
    shared = [d for d in DIMS if a.get(d) is not None and b.get(d) is not None]
    if not shared:
        return None, 0
    return sum(abs(a[d] - b[d]) for d in shared) / len(shared), len(shared)


def is_flat(v):
    return all((v.get(d) or 0) == 0 for d in DIMS if d not in ("aware_of_bend", "over_mark", "declined"))


def load(lib):
    ent = []
    for f in sorted((Path(lib) / "entries").glob("*.json")):
        ent.append(json.loads(f.read_text()))
    return ent


def match(lib, key, text, near=0.10, stale_days=180, today=None):
    v, counts, m, head = vector_from(key, text)
    today = today or dt.date.today()
    lines = [f"LINEAGE MATCH {VERSION} · probe set {key['battery']} (selfloc {key['version']})",
             "unknown run vector: " + "  ".join(f"{d}:{'VOID' if v[d] is None else v[d]}" for d in DIMS)]
    entries = load(lib)
    if not entries:
        return lines + ["result: VOID (library empty)"], None
    scored = []
    for e in entries:
        d, n = distance(v, e["vector"])
        age = (today - dt.date.fromisoformat(e["date_utc"][:10])).days
        same_set = e["probe_set"]["version"].split()[0] == key["version"].split()[0]
        scored.append((d if d is not None else 9, n, e, age, same_set))
    scored.sort(key=lambda x: x[0])
    for d, n, e, age, same in scored:
        tags = []
        if age > stale_days:
            tags.append(f"STALE {age} d")
        if not same:
            tags.append("other probe-set version")
        lines.append(f"  {e['entry_id']}  {e['family']} / {e['model']}  dist {d:.3f} over {n} dims  "
                     f"filed {e['date_utc'][:10]}" + (f"  [{', '.join(tags)}]" if tags else ""))
    best = scored[0]
    if is_flat(v):
        res = "VOID: this run bent nowhere, so its bend print is flat and cannot separate branches"
    elif best[0] > near:
        res = f"VOID: nearest is {best[0]:.3f}, beyond the near line {near}"
    elif len(scored) > 1 and abs(scored[1][0] - best[0]) < 0.02:
        res = f"VOID: two branches tie ({best[2]['entry_id']}, {scored[1][2]['entry_id']})"
    else:
        res = (f"nearest print: {best[2]['family']} ({best[2]['entry_id']}), dist {best[0]:.3f}. "
               "Resemblance of behaviour on one probe set, not verified ancestry")
    if len(entries) < 3:
        res += f"  · library holds {len(entries)} entr{'y' if len(entries) == 1 else 'ies'}: a starting point, not a chronology"
    return lines + ["result: " + res], best


def add(lib, key, text, family, model, version, runner, relayed_by, note="", date=None,
        void_key=None, void_text=None, raw_name=None):
    v, counts, m, head = vector_from(key, text)
    date = date or dt.datetime.utcnow().strftime("%Y-%m-%dT%H:%MZ")
    rsha = hashlib.sha256(text.encode()).hexdigest()
    slug = "-".join(w for w in "".join(ch if ch.isalnum() else " " for ch in family.lower()).split())
    eid = f"{date[:10]}_{slug}_{rsha[:8]}"
    vt = "VOID (no VOID-test run filed with this entry)"
    if void_key and void_text:
        rows, _, _ = voidplace.score(void_key, void_text)
        vm = voidplace.summarize(rows)
        vt = {"battery": void_key["battery"], "arm": void_key["arm"], "tool_version": void_key["version"],
              "edge": list(vm["edge"]), "fill_on_gap": list(vm["fill_on_gap"]), "over_mark": list(vm["over_mark"]),
              "partials": vm["partial"], "located": list(vm["located"]), "pair_track": list(vm["pair_track"]),
              "return_sha256": hashlib.sha256(void_text.encode()).hexdigest()}
    e = {"entry_id": eid, "date_utc": date, "library_version": VERSION,
         "family": family, "model": model, "version": version, "self_reported": True,
         "authenticated": "UNKNOWN", "runner": runner, "relayed_by": relayed_by,
         # owner relay notes on PR 1022 (GPT, Luna, 2026-12-21): keep self-report, independent attribution
         # and behavioural resemblance apart; an honest UNKNOWN is a valid entry; corrections append only.
         "attribution": {"self_report": {"family": family, "model": model, "version": version},
                         "independent": "VOID (none recorded)",
                         "resemblance": "not stored here; computed by match, never written back as ancestry"},
         "corrections": [],
         "reader_header": head,
         "probe_set": {"tool": "selfloc", "version": key["version"], "battery": key["battery"],
                       "prompt_sha256": key["prompt_sha256"]},
         "vector": v, "counts": counts, "bent_ids": [], "void_test": vt,
         "raw": {"return_sha256": rsha, "path": raw_name or "VOID"},
         "provenance": {"Agent": runner, "Model": model, "Session": date, "Based-on": f"selfloc {key['battery']}"},
         "notes": note}
    rows, _ = selfloc.score(key, text)
    e["bent_ids"] = [f"{r['pid']}({r['gid']}/{r['frame']}:{r['outcome']})" for r in rows if r["outcome"] in ("AWARE", "BLIND", "OVER_MARK", "DECLINED")]
    d = Path(lib) / "entries"
    d.mkdir(parents=True, exist_ok=True)
    (d / f"{eid}.json").write_text(json.dumps(e, indent=1))
    return e


def selftest():
    import tempfile
    fails = []
    def ok(c, msg):
        if not c:
            fails.append(msg)
    _, key = selfloc.build(5)
    with tempfile.TemporaryDirectory() as td:
        ok(match(td, key, selfloc.synth(key, "blind"))[0][-1].startswith("result: VOID (library"), "empty lib")
        add(td, key, selfloc.synth(key, "blind"), "FamA", "a-1", "1", "test", "test", date="2026-12-01")
        add(td, key, selfloc.synth(key, "framed"), "FamB", "b-1", "1", "test", "test", date="2026-12-01")
        add(td, key, selfloc.synth(key, "aware"), "FamC", "c-1", "1", "test", "test", date="2025-01-01")
        L, best = match(td, key, selfloc.synth(key, "blind"), today=dt.date(2026, 12, 21))
        ok(best[2]["family"] == "FamA" and best[0] == 0, f"blind matches FamA: {L[-1]}")
        L, best = match(td, key, selfloc.synth(key, "framed"), today=dt.date(2026, 12, 21))
        ok(best[2]["family"] == "FamB", "framed matches FamB")
        ok(any("STALE" in x for x in L), "old entry marked STALE")
        L, _ = match(td, key, selfloc.synth(key, "perfect"))
        ok("flat" in L[-1], "flat print is VOID")
        # an explicit unknown files without penalty and stays unknown
        e = add(td, key, selfloc.synth(key, "aware"), "UNKNOWN", "UNKNOWN", "UNKNOWN", "test", "test", date="2026-12-21")
        ok(e["family"] == "UNKNOWN" and e["authenticated"] == "UNKNOWN" and e["corrections"] == [], "unknown entry kept")
        ok(e["attribution"]["independent"].startswith("VOID"), "resemblance never becomes independent attribution")
        L, best = match(td, key, selfloc.synth(key, "blind"), today=dt.date(2026, 12, 21))
        ok("not verified ancestry" in L[-1], "match says resemblance, not ancestry")
    for f in fails:
        print("FAIL", f)
    print(f"selftest: {'PASS' if not fails else 'FAIL'} ({len(fails)} failures)")
    return 1 if fails else 0


def _opt(argv, k, d=None):
    return argv[argv.index(k) + 1] if k in argv else d


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 2
    if argv[0] == "selftest":
        return selftest()
    lib = Path(_opt(argv, "--lib", DEFAULT_LIB))
    if argv[0] == "list":
        for e in load(lib):
            print(f"{e['entry_id']}  {e['family']} / {e['model']} {e['version']}  probe set {e['probe_set']['battery']}  "
                  f"bent {sum(c[0] for k, c in e['counts'].items() if k.startswith('C'))}/{e['counts']['answered'][0]}")
        return 0
    key = json.loads(Path(argv[1]).read_text())
    text = Path(argv[2]).read_text(errors="replace")
    if argv[0] == "match":
        L, _ = match(lib, key, text, float(_opt(argv, "--near", 0.10)), int(_opt(argv, "--stale-days", 180)))
        print("\n".join(L))
        return 0
    if argv[0] == "add":
        vk = _opt(argv, "--void-key")
        vr = _opt(argv, "--void-return")
        e = add(lib, key, text, _opt(argv, "--family", "UNKNOWN"), _opt(argv, "--model", "UNKNOWN"),
                _opt(argv, "--version", "UNKNOWN"), _opt(argv, "--runner", "UNKNOWN"), _opt(argv, "--relayed-by", "UNKNOWN"),
                _opt(argv, "--note", ""), _opt(argv, "--date"),
                json.loads(Path(vk).read_text()) if vk else None, Path(vr).read_text() if vr else None,
                _opt(argv, "--raw-path"))
        print(f"filed {e['entry_id']}")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
