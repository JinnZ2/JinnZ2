#!/usr/bin/env python3
"""date_candidate.py - TN1 date candidate (JinnZ2 dispatch/TOOL_NEEDS.md).
Python 3 stdlib only; offline after the data pull; phone-buildable.
written by: Claude (claude-opus-5-5) · TN1 build · 2026-12-07 · co-authored, CC0
GHCN parsing and spell detection after Kimi's WO-X25 sketch (sketch_tn1_date_candidate.txt), credited.

What it does: the owner gives place, conditions and consequence (she keeps those, not dates); records supply
dates. Output is a RANKED SET of candidates with the evidence that separates them, never one date; the owner
confirms. Rules from the WO-X25 returns:
  - rank by CONDITION SIGNATURE, not calendar distance (Kimi)
  - her time phrase ("about two years ago") is a scored feature with a tolerance, NEVER a filter: the right
    Rothsay storm was one winter off her phrase (Kimi, WO-X24)
  - consequences ("pipes froze", "helped staff out") are matching terms; closure logs lack them, news has them
    (Indus)
  - a condition the record does not carry stays UNKNOWN; GHCN has no wind, so wind is UNKNOWN unless another
    source supplies it; nothing is substituted (Kimi)
  - each candidate lists what would settle it

Inputs (JSON):
  query:  {"place_tags": [...], "conditions": {"min_temp_f_max": -20, "days_min": 3,
           "sequence": ["freezing rain", "snow", "cold"], "wind_gust_mph_min": null, "road": ["closed"]},
           "consequence_terms": ["pipes froze"], "time_hint_days_ago": 730, "time_tolerance_days": 400,
           "as_of": "2026-12-07"}
  events: [{"id", "date_start", "date_end", "source", "read_depth", "place_tags": [...],
            "features": {"min_temp_f": .., "days": .., "sequence": [...], "wind_gust_mph": ..,
            "road": [...]}, "text": "...", "rejected_by": "owner", "why": "..."}]
                                        missing feature = absent key or null = UNKNOWN
          rejected_by: "owner ..." -> state REJECTED, kept, sorted after the open ones; UNKNOWN or empty is ignored;
          any other value is kept as a claim (rejection_claimed_by), not applied. Duplicate ids are an error

usage:
  python3 date_candidate.py rank QUERY.json EVENTS.json
  python3 date_candidate.py pattern PATTERN.json EVENTS.json   each part ranked on its own, linked POSSIBLY_SAME
  python3 date_candidate.py ghcn-spells STATION.csv[.gz] --tmax-f -20 --days 3 [--from 2020-07-01 --to 2026-06-30]
"""
import csv
import gzip
import io
import json
import sys
from datetime import date, timedelta

UNKNOWN = "UNKNOWN"


def _d(s):
    return date.fromisoformat(s)


def score(query, ev):
    """Returns (score, matched, mismatched, unknown, notes). Higher score = better. Nothing is filtered out."""
    c = query.get("conditions", {})
    f = ev.get("features", {}) or {}
    matched, mismatched, unknown, notes = [], [], [], []
    s = 0.0

    def cond(name, ok, weight):
        nonlocal s
        if ok is None:
            unknown.append(name)
        elif ok:
            matched.append(name)
            s += weight
        else:
            mismatched.append(name)
            s -= weight / 2

    if c.get("min_temp_f_max") is not None:
        v = f.get("min_temp_f")
        cond("cold", None if v is None else v <= c["min_temp_f_max"], 3)
    if c.get("days_min") is not None:
        v = f.get("days")
        cond("duration", None if v is None else v >= c["days_min"], 2)
    if c.get("sequence"):
        v = f.get("sequence")
        if v is None:
            cond("sequence", None, 3)
        else:
            want = [x.lower() for x in c["sequence"]]
            got = [x.lower() for x in v]
            it = iter(got)
            in_order = all(any(w in g for g in it) for w in want)
            cond("sequence", in_order, 3)
    if c.get("wind_gust_mph_min") is not None:
        v = f.get("wind_gust_mph")
        cond("wind", None if v is None else v >= c["wind_gust_mph_min"], 2)
    if c.get("road"):
        v = f.get("road")
        cond("road", None if v is None else any(r in v for r in c["road"]), 2)
    tags = set(t.lower() for t in query.get("place_tags", []))
    if tags:
        etags = set(t.lower() for t in ev.get("place_tags", []))
        cond("place", None if not etags else bool(tags & etags), 3)
    text = (ev.get("text") or "").lower()
    for term in query.get("consequence_terms", []):
        if not text:
            unknown.append(f"consequence:{term}")
        elif term.lower() in text:
            matched.append(f"consequence:{term}")
            s += 3
        else:
            notes.append(f"consequence '{term}' not in this source's text (absence in a text is not a mismatch)")
    # time hint: scored, never a filter
    hint = query.get("time_hint_days_ago")
    if hint is not None and ev.get("date_start"):
        as_of = _d(query.get("as_of", date.today().isoformat()))
        ago = (as_of - _d(ev["date_start"])).days
        tol = query.get("time_tolerance_days", 365)
        off = abs(ago - hint)
        if tol <= 0:                            # zero tolerance: exact day only (GPT WO-X28 C: crashed before)
            s += 1.0 if off == 0 else 0.0
        else:
            s += max(0.0, 1.0 - off / tol)      # at most +1: weaker than any one condition
        notes.append(f"{ago} days before as_of vs hint {hint} (off {off}; scored, not filtered)")
    return round(s, 2), matched, mismatched, unknown, notes


def _owner_rejection(ev):
    """An owner's rejection is applied; any other value is kept as a claim, not applied (GPT WO-X28 C)."""
    rb = ev.get("rejected_by")
    if rb is None or not str(rb).strip() or str(rb).strip().upper() == UNKNOWN:
        return None
    return "OWNER" if str(rb).strip().lower().startswith("owner") else "OTHER"


def rank(query, events):
    """Rows in order: open CANDIDATE rows by score, then REJECTED rows. rows[0] is the top NON-REJECTED row,
    not necessarily the top score (Indus WO-X28 C)."""
    ids = [ev.get("id") for ev in events]
    dup = sorted({i for i in ids if ids.count(i) > 1}, key=str)
    if dup:
        raise ValueError(f"duplicate event ids: {dup}")
    rows = []
    for ev in events:
        sc, m, mm, u, n = score(query, ev)
        rows.append({"id": ev.get("id"), "date": f"{ev.get('date_start', UNKNOWN)}..{ev.get('date_end', UNKNOWN)}",
                     "score": sc, "matched": m, "mismatched": mm, "unknown": u, "notes": n,
                     "source": ev.get("source", UNKNOWN), "read_depth": ev.get("read_depth", UNKNOWN),
                     "state": "CANDIDATE",
                     "settle_by": ev.get("settle_by", "owner confirms; or the closure log / station record for "
                                                      "the UNKNOWN conditions listed")})
    for r, ev in zip(rows, events):
        # an owner's rejection is a confirmation in the other direction: kept and shown, never re-ranked above
        # the open candidates (tornado case, WO-X26 test: 2026-04-17 scored first after the owner had ruled it out)
        kind = _owner_rejection(ev)
        if kind == "OWNER":
            r["state"] = "REJECTED"
            r["rejected_by"] = ev["rejected_by"]
            r["why"] = ev.get("why", UNKNOWN)
        elif kind == "OTHER":
            r["rejection_claimed_by"] = ev["rejected_by"]
            r["notes"].append("a rejection by someone other than the owner is kept as a claim, not applied")
    rows.sort(key=lambda r: (r["state"] == "REJECTED", -r["score"]))
    return rows


# --- pattern record (TN1 / TN3; owner 2026-12-07 18:39: one account can carry a PATTERN of recurring events) ---------
def rank_pattern(pattern, events):
    """Each part of the account is ranked on its own against the same events; nothing is merged and no single date
    is forced. Output links the parts' candidates as POSSIBLY_SAME; the owner decides."""
    parts = []
    for part in pattern.get("parts", []):
        rows = rank(part.get("query", {}), events)
        parts.append({"name": part.get("name", UNKNOWN), "owner_words": part.get("owner_words", UNKNOWN),
                      "candidates": rows,
                      "top_open": next((r["id"] for r in rows if r["state"] == "CANDIDATE"), UNKNOWN)})
    tops = {p["name"]: p["top_open"] for p in parts}
    return {"pattern": pattern.get("id", UNKNOWN), "place": pattern.get("place", UNKNOWN),
            "parts": parts, "top_open_per_part": tops,
            "same_event_across_parts": "UNKNOWN" if len(set(tops.values())) > 1 else "ONE_CANDIDATE_LEADS_ALL_PARTS",
            "link": "POSSIBLY_SAME", "single_date_forced": False, "state": "PATTERN"}


# --- GHCN-Daily by_station CSV (after Kimi WO-X25) ---------------------------------------------
def read_ghcn_csv(path):
    raw = open(path, "rb").read()
    if path.endswith(".gz"):
        raw = gzip.decompress(raw)
    obs, flagged = {}, 0
    for row in csv.reader(io.StringIO(raw.decode())):
        if len(row) < 7:
            continue
        _, d, el, val, _mf, qf, _sf = row[:7]
        try:
            v = int(val)
        except ValueError:
            continue
        if v == -9999 or qf.strip():
            flagged += 1
            continue
        obs.setdefault(d, {})[el] = v
    return obs, flagged


def tenths_c_to_f(v):
    return round(v / 10 * 1.8 + 32, 1)


def cold_spells(obs, tmax_f, days_min, start, end):
    """Runs of consecutive days with TMIN <= tmax_f. A missing day breaks a run and is counted, never filled."""
    out, cur, missing, d = [], [], 0, start
    while d <= end:
        day = obs.get(d.strftime("%Y%m%d"))
        tmin = None if day is None else day.get("TMIN")
        if tmin is None:
            missing += 1
        if tmin is not None and tenths_c_to_f(tmin) <= tmax_f:
            cur.append((d, tenths_c_to_f(tmin)))
        else:
            if len(cur) >= days_min:
                out.append(cur)
            cur = []
        d += timedelta(days=1)
    if len(cur) >= days_min:
        out.append(cur)
    return [{"date_start": sp[0][0].isoformat(), "date_end": sp[-1][0].isoformat(), "days": len(sp),
             "min_temp_f": min(t for _, t in sp)} for sp in out], missing


def main(argv):
    if len(argv) >= 4 and argv[1] == "rank":
        q, ev = json.load(open(argv[2])), json.load(open(argv[3]))
        rows = rank(q, ev)
        print(json.dumps({"query": q, "candidates": rows or UNKNOWN,
                          "rule": "ranked set; the owner confirms; a record date never overwrites her account"},
                         indent=1))
        return 0
    if len(argv) >= 4 and argv[1] == "pattern":
        with open(argv[2]) as f2, open(argv[3]) as f3:
            pat, ev = json.load(f2), json.load(f3)
        print(json.dumps(rank_pattern(pat, ev), indent=1))
        return 0
    if len(argv) >= 3 and argv[1] == "ghcn-spells":
        args = dict(zip(argv[3::2], argv[4::2]))
        obs, flagged = read_ghcn_csv(argv[2])
        start = _d(args.get("--from", "1900-01-01"))
        end = _d(args.get("--to", date.today().isoformat()))
        sp, missing = cold_spells(obs, float(args.get("--tmax-f", -20)), int(args.get("--days", 3)), start, end)
        print(json.dumps({"spells": sp or UNKNOWN, "missing_days": missing, "flagged_rows_excluded": flagged},
                         indent=1))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
