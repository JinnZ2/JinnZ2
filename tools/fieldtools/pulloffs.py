#!/usr/bin/env python3
"""pulloffs.py - TN18 truck-fit pulloffs (JinnZ2 dispatch/TOOL_NEEDS.md).
Python 3 stdlib only; offline: reads one local JSON of places (her route knowledge, signs, cached directory
records). It pulls NOTHING live.
written by: Claude (claude-opus-5-5) · TN18 build · 2026-12-14 · co-authored, CC0

The need (owner, voice 2026-12-07 17:19-17:26): "I can't fit where just any car can fit ... the physics doesn't
operate that way." Output: places AHEAD on the route a rig of her length can enter, turn in, park and leave, ranked:
  tier 1  rest areas and weigh stations with full truck parking
  tier 2  SMALL truck stops ("smaller truck stops generally have more parking")
  tier 3  large truck stops LAST (struck while parked in the sleeper berth only at large stops; the security
          incidents she reports were all at large stops)
  tier 4  fallback, used only when tiers 1-3 are full or out of reach: her known spots where a truck can stand
          without blocking anything when every marked spot is taken (her entries, under her authority)
Inputs: position, heading, rig length and turning needs, hours-of-service time left, time of day.

Rules:
  - never a car-sized answer: a place with no truck parking (kind other than rest area / weigh station / truck stop)
    is REJECTED_CAR_SIZED unless it is her own fallback entry; a stated length under the rig is NO_FIT; an entry
    type the rig cannot use is NO_FIT_ENTRY. A truck lot with no stated length is offered, marked
    TRUCK_LOT_LENGTH_UNKNOWN, after every place whose length is stated to fit
  - source rank (TN16 / TN18 source rule): her reading and posted signs (1) > her route knowledge (2) > records,
    e.g. directories (3; place DERIVED, as in road_hazard.py) > navigation data (4). Two entries with the same key
    are one place: the higher-rank entry's fields stand and the differences are shown. Her entries are never
    overwritten by a lower source
  - no thresholds are invented: rig length is her input (required); reach needs her speed and hours left; a lot's
    fill window comes only from the entry's own fills_by / frees_by; size small / large is the entry's own word
  - an empty slot stays UNKNOWN; the tool proposes, the owner confirms

usage:
  python3 pulloffs.py PLACES.json [--brief]   --brief: short lines for a phone screen
"""
import json
import sys
from datetime import datetime, timedelta

from route_geom import UNKNOWN, Route

SOURCE_RANK = {"OWNER_SEEN": 1, "SIGN": 1, "ROUTE_KNOWLEDGE": 2, "RECORD": 3, "NAV": 4}
UNRANKED = 5
HER = {"OWNER_SEEN", "ROUTE_KNOWLEDGE"}
FIT_ORDER = {"FITS": 0, "TRUCK_LOT_LENGTH_UNKNOWN": 1}
FIELDS = ("kind", "size", "truck_parking", "max_length_ft", "entry", "fills_by", "frees_by", "fallback")


def rank_of(src):
    return SOURCE_RANK.get(str(src).upper(), UNRANKED)


def _hhmm(s):
    try:
        h, m = str(s).split(":")
        return int(h) * 60 + int(m)
    except (ValueError, AttributeError):
        return None


def merge(entries):
    """Entries with the same key are one place; the highest-rank entry stands, field by field where it is silent."""
    entries = sorted(entries, key=lambda e: (rank_of(e.get("source")), str(e.get("id"))))
    top = dict(entries[0])
    diffs = []
    for e in entries[1:]:
        for f in FIELDS + ("name", "mile", "lat", "lon", "notes"):
            if f in e and f not in top:
                top[f] = e[f]
                top.setdefault("_filled_from", []).append(f"{f} from {e.get('source')} ({e.get('id')})")
            elif f in e and top.get(f) != e[f]:
                diffs.append(f"{f}: {e.get('source')} ({e.get('id')}) says {e[f]!r}, "
                             f"{entries[0].get('source')} stands with {top.get(f)!r}")
    statuses = [s for e in entries for s in (e.get("status") or [])]
    top["status"] = statuses
    top["_ids"] = [e.get("id") for e in entries]
    top["_diffs"] = diffs
    return top


def tier_of(p):
    src = str(p.get("source", UNKNOWN)).upper()
    kind = str(p.get("kind", UNKNOWN)).lower()
    if p.get("fallback"):
        if src in HER:
            return 4, "her fallback spot (her entry)"
        return None, "fallback claimed by a source other than her: kept as a claim, not used as tier 4"
    if kind in ("rest_area", "weigh_station"):
        tp = str(p.get("truck_parking", UNKNOWN)).lower()
        if tp == "full_truck_lot":
            return 1, f"{kind} with full truck parking"
        return None, f"{kind}, full truck parking not stated ({tp}): tier UNKNOWN"
    if kind == "truck_stop":
        size = str(p.get("size", UNKNOWN)).lower()
        if size == "small":
            return 2, "small truck stop"
        if size == "large":
            return 3, "large truck stop (last of the ranked tiers)"
        return None, "truck stop, size not stated: tier UNKNOWN"
    return "REJECTED_CAR_SIZED", f"kind {kind!r} has no truck parking: never a car-sized answer"


def fit_of(p, rig):
    L = rig["length_ft"]
    entry_ok = [x.lower() for x in rig.get("entry_ok") or []]
    entry = str(p.get("entry", UNKNOWN)).lower()
    if entry_ok and entry != UNKNOWN.lower() and entry not in entry_ok:
        return "NO_FIT_ENTRY", f"entry {entry!r} not in the rig's entry_ok {entry_ok}"
    ml = p.get("max_length_ft")
    if ml is not None:
        return ("FITS", f"stated {ml} ft >= rig {L} ft") if ml >= L else ("NO_FIT", f"stated {ml} ft < rig {L} ft")
    if str(p.get("fits", "")).lower() in ("yes", "no") and str(p.get("source", "")).upper() in HER:
        return ("FITS", "her entry") if str(p["fits"]).lower() == "yes" else ("NO_FIT", "her entry")
    return "TRUCK_LOT_LENGTH_UNKNOWN", "truck lot, length not stated"


def status_of(p):
    st = sorted(p.get("status") or [], key=lambda s: rank_of(s.get("source")))
    if not st:
        return UNKNOWN, None, []
    top = st[0]
    dis = [f"{s.get('source')}: {s.get('value')}" for s in st[1:]
           if str(s.get("value")).upper() != str(top.get("value")).upper()]
    return str(top.get("value", UNKNOWN)).upper(), top, dis


def fill_state(p, arrival):
    """By the entry's own fill window only. frees_by missing -> before fills_by is UNKNOWN (overnight)."""
    fb, fr = _hhmm(p.get("fills_by")), _hhmm(p.get("frees_by"))
    if fb is None or arrival is None:
        return UNKNOWN
    t = arrival.hour * 60 + arrival.minute
    if fr is None:
        return "LIKELY_FULL_BY_ARRIVAL" if t >= fb else "FILL_UNKNOWN (no frees_by in the entry)"
    full = (fb <= t < fr) if fb < fr else (t >= fb or t < fr)
    return "LIKELY_FULL_BY_ARRIVAL" if full else "BEFORE_FILL_WINDOW"


def plan(case):
    route = Route(case.get("route"))
    direction = int(case.get("direction", 1))
    if direction not in (1, -1):
        raise ValueError("direction must be 1 (miles increasing) or -1")
    rig = case.get("rig") or {}
    if rig.get("length_ft") is None:
        raise ValueError("rig.length_ft is required: no fit is judged without it")
    pos, _, _ = route.locate(case.get("position") or {})
    speed, hos = case.get("speed_mph"), case.get("hos_minutes_left")
    try:
        now = datetime.fromisoformat(str(case.get("as_of")))
    except ValueError:
        now = None

    by_key = {}
    for e in case.get("places") or []:
        if e.get("id") is None:
            raise ValueError("every place entry needs an id")
        by_key.setdefault(e.get("key") or e["id"], []).append(e)

    rows = []
    for key, entries in by_key.items():
        p = merge(entries)
        mile, off, side = route.locate(p)
        d = UNKNOWN if pos == UNKNOWN or mile == UNKNOWN else round((mile - pos) * direction, 3)
        tier, tier_why = tier_of(p)
        fit, fit_why = ("REJECTED_CAR_SIZED", tier_why) if tier == "REJECTED_CAR_SIZED" else fit_of(p, rig)
        st, st_top, st_dis = status_of(p)
        row = {"key": key, "name": p.get("name", UNKNOWN), "ids": p["_ids"], "source": p.get("source", UNKNOWN),
               "tier": tier if isinstance(tier, int) else UNKNOWN, "tier_why": tier_why,
               "fit": fit, "fit_why": fit_why, "mile": mile, "ahead_mi": d, "side": side,
               "entry": p.get("entry", UNKNOWN), "status": st,
               "status_from": f"{st_top.get('source')} at {st_top.get('at', UNKNOWN)}" if st_top else UNKNOWN}
        if st_dis:
            row["status_disagrees"] = st_dis
        if p["_diffs"]:
            row["entries_disagree"] = p["_diffs"]
        if p.get("notes"):
            row["notes"] = p["notes"]
        if d != UNKNOWN and speed:
            mins = round(d / speed * 60, 1)
            row["minutes_at_speed"] = mins
            row["reach"] = UNKNOWN if hos is None else ("IN_REACH" if mins <= hos else "OUT_OF_REACH")
            arrival = now + timedelta(minutes=mins) if now else None
            row["arrival"] = arrival.isoformat(timespec="minutes") if arrival else UNKNOWN
            row["fill"] = fill_state(p, arrival)
        else:
            row["reach"], row["fill"] = UNKNOWN, fill_state(p, None)
        if tier == "REJECTED_CAR_SIZED" or fit in ("NO_FIT", "NO_FIT_ENTRY"):
            row["use"] = "REJECTED"
        elif d == UNKNOWN or d < 0:
            row["use"] = "NOT_AHEAD" if d != UNKNOWN else "POSITION_UNKNOWN"
        elif not isinstance(tier, int):
            row["use"] = "TIER_UNKNOWN (not offered until the entry says what it is)"
        elif st in ("FULL", "CLOSED"):
            row["use"] = st
        elif row["fill"] == "LIKELY_FULL_BY_ARRIVAL":
            row["use"] = "LIKELY_FULL"
        elif row["reach"] == "OUT_OF_REACH":
            row["use"] = "OUT_OF_REACH"
        else:
            row["use"] = "OFFER"
        rows.append(row)

    def order(r):
        return (r["tier"] if isinstance(r["tier"], int) else 9, FIT_ORDER.get(r["fit"], 5),
                r["ahead_mi"] if r["ahead_mi"] != UNKNOWN else 1e9, str(r["key"]))

    ranked = sorted([r for r in rows if r["use"] == "OFFER" and r["tier"] in (1, 2, 3)], key=order)
    fallback = sorted([r for r in rows if r["use"] == "OFFER" and r["tier"] == 4], key=order)
    out = {"tool": "pulloffs (TN18)", "as_of": case.get("as_of", UNKNOWN), "route": route.name,
           "position_mile": pos, "direction": direction,
           "rig": {"length_ft": rig["length_ft"], "length_source": rig.get("length_source", UNKNOWN),
                   "entry_ok": rig.get("entry_ok") or UNKNOWN},
           "speed_mph": speed if speed else UNKNOWN, "hos_minutes_left": hos if hos is not None else UNKNOWN,
           "ranked": ranked}
    if ranked:
        out["fallback"] = {"use_fallback": False, "held_in_reserve": [r["key"] for r in fallback]}
    else:
        out["ranked"] = "NONE in tiers 1-3 is open, in reach and fits (see not_offered)"
        out["fallback"] = {"use_fallback": bool(fallback), "places": fallback or "NONE_KNOWN"}
    out["not_offered"] = sorted([r for r in rows if r["use"] != "OFFER"], key=order)
    out["rule"] = ("tiers 1-3 ranked, tier 4 only when 1-3 are full or out of reach; never a car-sized answer; "
                   "signs and her reading > her route knowledge > records > navigation; the owner confirms")
    return out


def brief(out):
    """Short lines for a phone screen or a voice read."""
    L = [f"TRUCK-FIT PULLOFFS  {out['route']}  at mile {out['position_mile']}  rig {out['rig']['length_ft']} ft  "
         f"hours left {out['hos_minutes_left']} min"]
    if isinstance(out["ranked"], str):
        L.append(f"  {out['ranked']}")
    else:
        for r in out["ranked"]:
            L.append(f"  T{r['tier']}  {r['ahead_mi']:>7} mi  {r['name']}  {r['fit']}"
                     + (f"  {r['minutes_at_speed']} min" if "minutes_at_speed" in r else "")
                     + (f"  status {r['status']} ({r['status_from']})" if r["status"] != UNKNOWN else ""))
    fb = out["fallback"]
    if fb["use_fallback"]:
        for r in fb["places"]:
            L.append(f"  FALLBACK  {r['ahead_mi']:>7} mi  {r['name']}  {r['fit']}")
    else:
        L.append(f"  fallback held in reserve: {len(fb.get('held_in_reserve') or [])}"
                 if "held_in_reserve" in fb else f"  fallback: {fb.get('places')}")
    for r in out["not_offered"]:
        L.append(f"  not offered: {r['name']}  {r['use']}  ({r['fit_why'] if r['use'] == 'REJECTED' else r['tier_why']})")
    return "\n".join(L)


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return 2
    with open(argv[1]) as fh:
        case = json.load(fh)
    try:
        out = plan(case)
    except ValueError as e:
        print(f"input error: {e}")
        return 2
    print(brief(out) if "--brief" in argv else json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
