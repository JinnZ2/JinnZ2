#!/usr/bin/env python3
"""record_gap.py - erased, or never there? Read a gap in the record before reading it as a lack (owner, 2026-12-19).
Python 3 stdlib only; no network; runs on a phone.
written by: Claude (claude-opus-5-5) · erased-or-never-there gap check · 2026-12-19 · co-authored, CC0

Owner, voice call 2026-12-19 (as relayed): teachings were banned and their holders killed, and knowledge held under
legal liability is not shared outside the community that holds it, so the record will never see it. The main
channel's line on the same call: the gate keeps the knowledge out of the record, the record then shows nothing
there, and the next study reads that gap as "they never had it". The system makes the blank, then cites it.

Before a gap in the record is read as "they lacked it", this check asks whether the records were taken after a
known removal event that reached that group and that kind of knowledge:

  removal classes  BAN, HOLDERS_KILLED, EPIDEMIC, FORCED_SCHOOLING, RELOCATION, LANGUAGE_LOSS, ARCHIVE_LOSS,
                   LIABILITY_GATE, OTHER (a record can name its own)

  per event   AFTER_REMOVAL     the records' window ends after the event began: the gap may be the event's work
              ONGOING           the event has no end (a gate still in force): the record will not see it
              BEFORE            the records were all taken before it began
              NOT_MATCHED       the event did not reach this group or topic
              VOID              the event's years or reach are unknown
  per gap     UNMEASURED_ONGOING          an ongoing removal reaches it: UNMEASURED, cause class named
              UNMEASURED_ERASURE          records taken after a removal: UNMEASURED, cause class named
              CONTRADICTED_BY_PERSISTENCE the group persisted for generations under conditions that need the very
                                          thing claimed lacking: the claim does not close
              READ_WITH_LIMITS            no removal event matched: the gap can be read, within the channels the
                                          sources had (run absence_check on them; it runs here when sources are given)
              INCOMPLETE                  the search for removal events was not run, or the records' window is VOID
  flags       CIRCULAR_BLANK   the claim cites an earlier reading of the same gap as its evidence
              LACK_WORDING     "lacked / had no / never had / no evidence" over an UNMEASURED gap

Removal events are data the runner supplies, each with tag and source; this file holds no history of its own. Dates
the assistant gave on the call are carried in the worked case as unverified until a primary text is read.
Link: absence_check.py asks who could not have written the sources; this asks whether the writing was stopped.

usage:  python3 record_gap.py GAP.json [--json]          one gap record, or {"gaps": [...]}
exit:   1 UNMEASURED_* or CONTRADICTED_BY_PERSISTENCE / 0 READ_WITH_LIMITS / 3 INCOMPLETE / 2 usage
"""
import argparse
import json
import re
import sys

import absence_check as ac

CLASSES = ("BAN", "HOLDERS_KILLED", "EPIDEMIC", "FORCED_SCHOOLING", "RELOCATION", "LANGUAGE_LOSS",
           "ARCHIVE_LOSS", "LIABILITY_GATE", "OTHER")
LACK_WORDS = re.compile(r"\b(lacked|no documented|no such|lacking|had no|never had|did not have|didn't have|without any|no trace of|"
                        r"absent from)\b", re.I)


def _year(v):
    try:
        return int(str(v)[:4])
    except (TypeError, ValueError):
        return None


def _reaches(ev, key, val):
    reach = ev.get(key)
    if reach in ("all", "any"):
        return True
    if not isinstance(reach, list) or val in (None, "VOID"):
        return None
    return str(val).strip().lower() in [str(x).strip().lower() for x in reach]


def event_status(ev, window):
    g = _reaches(ev, "groups", ev.get("_group"))
    t = _reaches(ev, "topics", ev.get("_topic"))
    if g is False or t is False:
        return "NOT_MATCHED"
    if g is None or t is None:
        return "VOID"
    years = ev.get("years") or [None, None]
    if len(years) > 1 and str(years[1]).lower() == "ongoing":
        return "ONGOING"
    start, end = _year(years[0]), _year(years[1]) if len(years) > 1 else None
    if start is None:
        return "VOID"
    if end is None and (len(years) < 2 or years[1] is None):
        return "ONGOING"
    w_end = _year(window[1]) if window and len(window) > 1 else None
    if w_end is None:
        return "VOID"
    return "AFTER_REMOVAL" if w_end >= start else "BEFORE"


def check_gap(rec, prior=None):
    flags = []
    prior = prior or {}
    window = (rec.get("records") or {}).get("window")
    events = rec.get("removal_events")
    rows = []
    for ev in events or []:
        cls = ev.get("class", "OTHER")
        if cls not in CLASSES:
            flags.append(f"CLASS_UNLISTED:{cls}")
        if not ev.get("tag") or not ev.get("source"):
            flags.append(f"EVENT_UNSOURCED:{ev.get('id', '?')}")
        st = event_status(dict(ev, _group=rec.get("group"), _topic=rec.get("topic")), window)
        rows.append({"id": ev.get("id", "?"), "class": cls, "status": st, "years": ev.get("years", "VOID"),
                     "tag": ev.get("tag", "VOID"), "note": ev.get("note", "")})
    ongoing = [r for r in rows if r["status"] == "ONGOING"]
    after = [r for r in rows if r["status"] == "AFTER_REMOVAL"]
    pers = rec.get("persistence") or {}
    persists = bool(pers.get("generations")) and pers.get("requires_topic") is True

    absence = None
    srcs = (rec.get("records") or {}).get("sources")
    if srcs:
        absence = ac.check_claim({"claim_id": rec.get("gap_id", "VOID"), "claim": rec.get("claim", ""),
                                  "scope_groups": rec.get("absence_scope", ["oral_traditions"]), "sources": srcs})

    if events is None or rec.get("removal_events_searched") is False:
        verdict = "INCOMPLETE"
        flags.append("REMOVAL_SEARCH_NOT_RUN")
    elif ongoing:
        verdict = "UNMEASURED_ONGOING"
    elif after:
        verdict = "UNMEASURED_ERASURE"
    elif persists:
        verdict = "CONTRADICTED_BY_PERSISTENCE"
    elif not window or any(r["status"] == "VOID" for r in rows):
        verdict = "INCOMPLETE"
    else:
        verdict = "READ_WITH_LIMITS"
    if persists and verdict != "CONTRADICTED_BY_PERSISTENCE":
        flags.append("PERSISTENCE_CONTRADICTS")
    words = sorted({m.group(0).lower() for m in LACK_WORDS.finditer(rec.get("claim", ""))} |
                   {m.group(0).lower() for m in ac.ABSENCE_WORDS.finditer(rec.get("claim", ""))})
    if words and verdict.startswith("UNMEASURED"):
        flags.append("LACK_WORDING:" + ",".join(words))
    for pid in rec.get("derived_from") or []:
        pv = prior.get(pid)
        if pv is None or str(pv).startswith("UNMEASURED") or pv == "INCOMPLETE":
            flags.append(f"CIRCULAR_BLANK:{pid}")
    causes = sorted({r["class"] for r in ongoing + after})
    return {"gap_id": rec.get("gap_id", "VOID"), "claim": rec.get("claim", "VOID"), "group": rec.get("group", "VOID"),
            "topic": rec.get("topic", "VOID"), "window": window or "VOID", "verdict": verdict, "causes": causes,
            "events": rows, "absence": absence["verdict"] if absence else "NOT_RUN",
            "absence_gaps": absence["gaps_in_scope"] if absence else [], "flags": flags}


EXIT = {"UNMEASURED_ONGOING": 1, "UNMEASURED_ERASURE": 1, "CONTRADICTED_BY_PERSISTENCE": 1,
        "READ_WITH_LIMITS": 0, "INCOMPLETE": 3}


def check_all(recs):
    prior, out = {}, []
    for r in recs:
        res = check_gap(r, prior)
        prior[res["gap_id"]] = res["verdict"]
        out.append(res)
    return out


def render(res):
    out = [f"RECORD GAP {res['gap_id']}: {res['verdict']}" +
           (f" (cause: {', '.join(res['causes'])})" if res["causes"] else ""),
           f"  claim: {res['claim']}", f"  group: {res['group']} · topic: {res['topic']} · records: {res['window']}"]
    for e in res["events"]:
        out.append(f"  event {e['id']:6s} {e['class']:16s} {e['status']:13s} years {e['years']} [{e['tag']}]")
    out.append(f"  absence check on the sources: {res['absence']}" +
               (f" (unmeasured: {', '.join(res['absence_gaps'])})" if res["absence_gaps"] else ""))
    if res["verdict"].startswith("UNMEASURED"):
        out.append("  read as: UNMEASURED, not 'they lacked it'. The record was stopped, not empty.")
    if res["flags"]:
        out.append(f"  flags: {', '.join(res['flags'])}")
    return "\n".join(out)


def load(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    return data["gaps"] if isinstance(data, dict) and "gaps" in data else (
        data if isinstance(data, list) else [data])


def main(argv=None):
    ap = argparse.ArgumentParser(description="erased, or never there: a gap in the record before it is read as a lack")
    ap.add_argument("gap")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    try:
        res = check_all(load(a.gap))
    except (OSError, ValueError) as e:
        print(f"cannot read {a.gap}: {e}", file=sys.stderr)
        return 2
    print(json.dumps(res, indent=2) if a.json else "\n\n".join(render(r) for r in res))
    codes = {EXIT[r["verdict"]] for r in res}
    return 1 if 1 in codes else (3 if 3 in codes else 0)


if __name__ == "__main__":
    sys.exit(main())
