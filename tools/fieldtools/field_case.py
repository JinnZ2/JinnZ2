#!/usr/bin/env python3
"""field_case.py - TN3 field-case intake + TN6 structure read-back (JinnZ2 dispatch/TOOL_NEEDS.md).
Python 3 stdlib only; phone-buildable; no network.
written by: Claude (claude-opus-5-5) · TN3/TN6 build · 2026-12-07 · co-authored, CC0

Slots come from TOOL_NEEDS TN3 as amended by Aisha (WO-X25-AISHA) and Kimi / Indus / Grok (WO-X25):
  free line FIRST; every slot carries its source and who confirms; an empty slot is UNKNOWN, never 0 or "";
  "what I did" and "what would have followed without it" carry the absorbed work; consequence is split
  body / machine / others; a date from a record stays CANDIDATE until the owner confirms it, and never
  overwrites her own account.
TN6 read-back restates STRUCTURE (layout, forces, action, consequence), not wording; every read-back is
marked PARTIAL: TRANSLATED (owner, voice 2026-12-07 15:59-16:00: no AI speaks her culture's language yet;
not a fault in any AI's reasoning; constraint first, physics first).

GPT WO-X33 (adversarial run) tightened check(): a slot or the free line that is not an object, or lacks any of
value / source / confirmed_by / settle_by / recorded_at, is a violation (no traceback); an empty list or object is
blank, not a value; a missing date or readback group is a violation; a CONFIRMED date from ANY source needs the
owner (the owner's rule: records and AIs supply candidates, she confirms); readback marks need marked_by. The
read-back now prints her free line first, unchanged, before the structure.

usage:
  python3 field_case.py new  OUT.json          write an empty case (every slot UNKNOWN)
  python3 field_case.py check CASE.json        list violations; exit 0 clean, 1 violations
  python3 field_case.py readback CASE.json     print the structure read-back for the owner to mark
"""
import json
import re
import sys
import textwrap
from datetime import datetime, timezone

UNKNOWN = "UNKNOWN"
SOURCES = {"OWNER_VOICE", "OWNER_WRITTEN", "RECORD", "RECALL", "DERIVED", UNKNOWN}
DATE_STATES = {"CANDIDATE", "CONFIRMED", "PATTERN", UNKNOWN}   # PATTERN: several dated events, none forced (owner)
MARKS = {"MATCH", "MISMATCH", "PARTLY", "NOT_MARKED"}

# (group, slot, what it holds). Order is the read-back order: layout -> forces -> action -> consequence.
SLOTS = [
    ("layout", "place", "town, road, site"),
    ("layout", "exit_or_mile", "exit, mile marker, turnoff"),
    ("layout", "refuge", "where shelter was or was not"),
    ("forces", "temperature", "air, pavement, wind chill; with units"),
    ("forces", "wind", "speed, gusts, direction; sustained or gust"),
    ("forces", "precipitation_sequence", "e.g. freezing rain, then snow, then cold"),
    ("forces", "road_state", "closed, advisory, ice under snow"),
    ("forces", "load_state", "loaded, empty, light (pallets)"),
    ("forces", "duration", "how long the conditions held"),
    ("action", "what_failed", "machine, building, road, plan"),
    ("action", "what_i_did", "the owner's own action (Aisha: change first)"),
    ("action", "who_helped_whom", "who helped whom"),
    ("action", "what_would_have_followed_without_it", "the counterfactual: the absorbed work"),
    ("consequence", "consequence_body", "cost to bodies"),
    ("consequence", "consequence_machine", "cost to truck, freight, equipment"),
    ("consequence", "consequence_others", "cost moved to others: rescuers, staff, carrier, community"),
]
SLOT_NAMES = [s for _, s, _ in SLOTS]


def _slot(value=UNKNOWN, source=UNKNOWN, confirmed_by=UNKNOWN, settle_by=UNKNOWN):
    return {"value": value, "source": source, "confirmed_by": confirmed_by,
            "settle_by": settle_by, "recorded_at": UNKNOWN}


def new_case():
    return {
        "schema": "jinnz2/field_case/1",
        "free_line": _slot(),           # what she names first, before any slot
        "slots": {name: _slot() for name in SLOT_NAMES},
        "date": {"owner_account": UNKNOWN, "state": UNKNOWN, "value": UNKNOWN,
                 "source": UNKNOWN, "confirmed_by": UNKNOWN},
        "readback": {"marked_by": UNKNOWN, "marks": {}},
    }


CELL_KEYS = ("value", "source", "confirmed_by", "settle_by", "recorded_at")


def _empty(v):
    return v is None or (isinstance(v, str) and not v.strip()) or (isinstance(v, (list, dict)) and not v)


OWNER_FORM = re.compile(r"^(the\s+)?owner(\s*$|\s*[(,:]|\s+(voice|written|said)\b)")


def _is_owner(x):
    """'owner', 'the owner (voice 21:44)', 'owner(voice)' (Kimi WO-X35 E2)."""
    return isinstance(x, str) and bool(OWNER_FORM.match(x.strip().lower()))


def check(case):
    v = []
    if not isinstance(case, dict):
        return ["CASE_NOT_OBJECT: the case file must be a JSON object"]
    if not isinstance(case.get("slots", {}), dict):
        return ["SLOTS_NOT_OBJECT: 'slots' must map slot names to cells"]
    for grp in ("date", "readback"):
        if not isinstance(case.get(grp), dict):
            v.append(f"GROUP_MISSING: '{grp}' absent or not an object; keep it with UNKNOWN values")
    order = list(case.keys())
    if "free_line" not in case:
        v.append("FREE_LINE: missing; the free line comes first (Aisha WO-X25-AISHA)")
    elif order.index("free_line") > order.index("slots") if "slots" in case else False:
        v.append("FREE_LINE: must precede the slots")
    cells = [("free_line", case.get("free_line", {}))]
    cells += [(k, s) for k, s in case.get("slots", {}).items()]
    missing = [n for n in SLOT_NAMES if n not in case.get("slots", {})]
    for n in missing:
        v.append(f"SLOT_DROPPED: '{n}' absent; an empty slot stays as UNKNOWN, never dropped")
    for name, s in cells:
        if not isinstance(s, dict):
            v.append(f"CELL_NOT_OBJECT: '{name}' is {type(s).__name__}; a cell holds {', '.join(CELL_KEYS)}")
            continue
        for k in CELL_KEYS:
            if k not in s:
                v.append(f"CELL_KEY_MISSING: '{name}' lacks '{k}'; keep it as UNKNOWN")
        val, src = s.get("value"), s.get("source")
        if _empty(val):
            v.append(f"EMPTY_NOT_STATE: '{name}' is blank; write UNKNOWN")
        if val in (0, "0", "none", "None", "n/a", "N/A"):
            if src in (None, UNKNOWN):
                v.append(f"MISSING_CONVERTED: '{name}' = {val!r} with no source; a missing value is UNKNOWN")
        if src not in SOURCES:
            v.append(f"SOURCE_UNKNOWN_KIND: '{name}' source {src!r} not in {sorted(SOURCES)}")
        if not _empty(val) and val != UNKNOWN and src in (None, UNKNOWN):
            v.append(f"NO_SOURCE: '{name}' has a value and no source (owner voice, record, recall, derived)")
        if src == "RECALL" and val != UNKNOWN and s.get("confirmed_by") in (None, UNKNOWN):
            v.append(f"RECALL_UNCONFIRMED: '{name}' rests on recall; mark it or have the owner confirm")
        if val == UNKNOWN and s.get("settle_by") in (None, UNKNOWN) and name in (
                "place", "temperature", "wind", "duration"):
            pass  # allowed; listed by open_cells()
    d = case.get("date") if isinstance(case.get("date"), dict) else {}
    st = d.get("state")
    if st not in DATE_STATES:
        v.append(f"DATE_STATE: {st!r} not in {sorted(DATE_STATES)}")
    if st == "CONFIRMED" and d.get("confirmed_by") in (None, UNKNOWN):
        v.append("DATE_CONFIRMED_BY_NOBODY: a date is CONFIRMED only by the owner")
    if st == "CONFIRMED" and d.get("confirmed_by") not in (None, UNKNOWN) and not _is_owner(d.get("confirmed_by")):
        kind = "RECORD_DATE_SELF_CONFIRMED" if d.get("source") == "RECORD" else "DATE_CONFIRMED_BY_OTHER"
        v.append(f"{kind}: a record or an AI supplies a CANDIDATE; the owner confirms it "
                 f"(confirmed_by {d.get('confirmed_by')!r}, source {d.get('source')!r})")
    for k in ("owner_account", "state", "value", "source", "confirmed_by"):
        if isinstance(case.get("date"), dict) and k not in d:
            v.append(f"DATE_KEY_MISSING: date lacks '{k}'; keep it as UNKNOWN")
    if _empty(d.get("owner_account")):
        v.append("DATE_ACCOUNT_BLANK: keep the owner's own phrasing ('about two years ago') or UNKNOWN")
    rb = case.get("readback") if isinstance(case.get("readback"), dict) else {}
    marks = rb.get("marks", {}) if isinstance(rb.get("marks", {}), dict) else {}
    if not isinstance(rb.get("marks", {}), dict):
        v.append("READBACK_MARKS_NOT_OBJECT: marks map group -> MATCH / MISMATCH / PARTLY / NOT_MARKED")
    for k, m in marks.items():
        if m not in MARKS:
            v.append(f"READBACK_MARK: '{k}' = {m!r} not in {sorted(MARKS)}")
    if any(m != "NOT_MARKED" for m in marks.values()) and rb.get("marked_by") in (None, UNKNOWN, ""):
        v.append("MARK_UNATTRIBUTED: readback marks with no marked_by; say who marked them")
    return v


def open_cells(case):
    out = []
    for name, s in [("free_line", case["free_line"])] + list(case["slots"].items()):
        if s.get("value") == UNKNOWN:
            out.append((name, s.get("settle_by", UNKNOWN)))
    return out


def readback(case):
    """Structure, not wording. The owner marks each group MATCH / MISMATCH / PARTLY."""
    lines = ["READ-BACK · PARTIAL: TRANSLATED (structure only; no AI carries the owner's language yet;",
             "  not a fault in any AI's reasoning. Check the physics, not the words.)", ""]
    fl = case.get("free_line", {})
    fl = fl if isinstance(fl, dict) else {"value": fl}
    lines.append("FREE LINE (what she named first, unchanged)")
    lines += [f"  {x}" for x in (textwrap.wrap(f"{fl.get('value', UNKNOWN)}  ({fl.get('source', UNKNOWN)})", 108)
                                 or [""])]
    lines.append("")
    groups = {}
    for g, name, _ in SLOTS:
        groups.setdefault(g, []).append(name)
    titles = {"layout": "WHAT SAT WHERE", "forces": "WHICH FORCES ACTED",
              "action": "WHAT WAS DONE", "consequence": "WHAT IT COST"}
    marks = case.get("readback", {}).get("marks", {})
    for g in ("layout", "forces", "action", "consequence"):
        lines.append(f"{titles[g]}  [{marks.get(g, 'NOT_MARKED')}]")
        for name in groups[g]:
            s = case["slots"][name]
            tag = s["source"] if s["value"] != UNKNOWN else "open"
            # full value, wrapped: a read-back that truncates drops structure (found on the first real case)
            body = textwrap.wrap(f"{s['value']}  ({tag})", 70) or [""]
            lines.append(f"  {name:<38} {body[0]}")
            lines += [f"  {'':<38} {x}" for x in body[1:]]
        lines.append("")
    d = case.get("date") or {}
    lines.append(f"DATE  her account: {d.get('owner_account', UNKNOWN)} · {d.get('state', UNKNOWN)}: "
                 f"{d.get('value', UNKNOWN)} ({d.get('source', UNKNOWN)})")
    oc = open_cells(case)
    if oc:
        lines.append("")
        lines.append("OPEN (UNKNOWN), with what would settle each:")
        for n, how in oc:
            lines.append(f"  {n:<38} {how}")
    return "\n".join(lines)


def main(argv):
    if len(argv) < 3 or argv[1] not in ("new", "check", "readback"):
        print(__doc__)
        return 2
    cmd, path = argv[1], argv[2]
    if cmd == "new":
        try:
            with open(path, "x") as fh:
                fh.write(json.dumps(new_case(), indent=1) + "\n")
        except FileExistsError:
            print(f"refusing to overwrite {path}")
            return 2
        return 0
    with open(path) as fh:
        case = json.load(fh)
    if cmd == "readback":
        bad = check(case)
        if any(b.split(":")[0] in ("CASE_NOT_OBJECT", "SLOTS_NOT_OBJECT", "CELL_NOT_OBJECT", "CELL_KEY_MISSING",
                                   "SLOT_DROPPED", "GROUP_MISSING", "DATE_ACCOUNT_BLANK", "DATE_STATE",
                                   "DATE_KEY_MISSING") for b in bad):      # Kimi WO-X35 E1: refuse, never crash
            print("cannot read back a malformed case; run check:\n" + "\n".join(bad))
            return 1
    if cmd == "check":
        v = check(case)
        print("\n".join(v) if v else "clean")
        return 1 if v else 0
    print(readback(case))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
