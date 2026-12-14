#!/usr/bin/env python3
"""road_hazard.py - TN16 road hazard ahead (JinnZ2 dispatch/TOOL_NEEDS.md).
Python 3 stdlib only; offline: reads a local case JSON and, optionally, a cached NASA FIRMS active-fire CSV pulled
earlier where there was reception. It pulls NOTHING live; a pull is a separate step at reception.
written by: Claude (claude-opus-5-5) · TN16 build · 2026-12-14 · co-authored, CC0

The need (owner, voice 2026-12-07 16:29-16:31): wildfire, washout, flooded road; "I have to back up two miles if I
can't get accuracy of whether it's jumped across the road or not." Output, per the register:
  1. has each hazard crossed or reached the road ahead (fire perimeter, fire detections by side of road, river
     gauge against its own flood stage, bridge / washout / closure reports)
  2. which closures are live, by the source that stands
  3. the last place a rig of her length can turn around before it is committed, and the nearest one behind

Rules carried from the register (TN15 / TN16 / the TN16 / TN18 source rule, hwy2_detour_case.json):
  - source rank: her direct reading and posted signs (1) > her route knowledge (2) = agency products (2) >
    navigation data (4). Agency products (DOT notices, fire perimeters, FIRMS detections, gauges) are RECORD and
    rank level with her own report for a place (owner, voice 2026-12-14 15:43: "the agencies of whatever is being
    reported, keep it ... similar to mine, my report, until at which time I can give direct feedback or evidence on
    that location"). Once she gives her direct reading for that place (OWNER_SEEN), it stands over the product; the
    product stays shown beside it (data_disagrees)
  - a lower-rank source never clears what a higher-rank source reports; the disagreement is shown, not resolved;
    level sources that disagree leave the status UNKNOWN for the owner to decide, except at rank 2 (owner, voice
    2026-12-14 15:46): when her route knowledge and agency reports weigh equal and one says closed / hazard, the
    closure stands, even if the agency update is newer, and the hazard is flagged RECHECK_BEFORE_COMMITTING
  - an OPEN from her reading, a sign, her route knowledge or an agency product (RECORD) clears a hazard for the
    turnaround plan; an OPEN from navigation data (NAV) does not
  - an absent notice is not an absent hazard: no hazard in the inputs is reported as exactly that, never "clear"
  - a navigation instruction a trailer cannot follow is rejected by geometry, not obeyed (nav_instructions)
  - no thresholds are invented: "near" exists only if near_miles is given; "stale" only if max_age_minutes is
    given; flood stage and road overtop stage come from the gauge record or her entry; rig length is her input
  - an empty slot stays UNKNOWN; the tool proposes, the owner confirms

usage:
  python3 road_hazard.py CASE.json [--firms CACHED_FIRMS.csv] [--brief]   --brief: short lines for a phone screen
Case JSON: see examples/hwy2_road_hazard.json and README.md.
"""
import csv
import json
import sys
from datetime import datetime

from route_geom import UNKNOWN, Route, polygon_vs_route

SOURCE_RANK = {"OWNER_SEEN": 1, "SIGN": 1, "ROUTE_KNOWLEDGE": 2, "RECORD": 2, "NAV": 4}
UNRANKED = 5
CLOSING = {"CLOSED", "REACHED", "BRIDGE_OUT", "WASHED_OUT", "FLOODED", "ON_ROAD"}
OPENING = {"OPEN", "CLEAR"}
DIRECT = {"OWNER_SEEN", "SIGN", "ROUTE_KNOWLEDGE", "RECORD"}


def rank_of(src):
    return SOURCE_RANK.get(str(src).upper(), UNRANKED)


def parse_time(s):
    if not s or str(s).upper() == UNKNOWN:
        return None
    try:
        t = datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except ValueError:
        return None
    return t if t.tzinfo else None


def age_minutes(as_of, at):
    a, b = parse_time(as_of), parse_time(at)
    if a is None or b is None:
        return UNKNOWN
    return round((a - b).total_seconds() / 60, 1)


def ahead(pos, mile, direction):
    """Signed distance in the direction of travel; UNKNOWN if either is unknown."""
    if pos == UNKNOWN or mile == UNKNOWN:
        return UNKNOWN
    return round((mile - pos) * direction, 3)


def read_firms_csv(path, source="RECORD"):
    """Cached NASA FIRMS active-fire CSV (latitude, longitude, acq_date, acq_time HHMM UTC; other columns kept)."""
    out = []
    with open(path, newline="") as fh:
        for i, r in enumerate(csv.DictReader(fh)):
            try:
                lat, lon = float(r["latitude"]), float(r["longitude"])
            except (KeyError, ValueError):
                continue
            at = UNKNOWN
            if r.get("acq_date") and r.get("acq_time"):
                hhmm = r["acq_time"].zfill(4)
                at = f"{r['acq_date']}T{hhmm[:2]}:{hhmm[2:]}+00:00"
            out.append({"id": f"firms-{i}", "kind": "fire_detection", "source": source, "lat": lat, "lon": lon,
                        "observed_at": at, "text": f"FIRMS {r.get('satellite', UNKNOWN)} confidence "
                                                    f"{r.get('confidence', UNKNOWN)}"})
    return out


def _gauge_state(h):
    st, fs, ov = h.get("stage_ft"), h.get("flood_stage_ft"), h.get("road_overtop_ft")
    out = {"stage_ft": st if st is not None else UNKNOWN,
           "flood_stage_ft": fs if fs is not None else UNKNOWN,
           "flood_stage_from": h.get("flood_stage_from", UNKNOWN),
           "road_overtop_ft": ov if ov is not None else UNKNOWN,
           "road_overtop_from": h.get("road_overtop_from", UNKNOWN)}
    out["vs_flood_stage"] = (UNKNOWN if st is None or fs is None
                             else "ABOVE_FLOOD_STAGE" if st >= fs else "BELOW_FLOOD_STAGE")
    out["road"] = (UNKNOWN if st is None or ov is None
                   else "AT_OR_ABOVE_ROAD_OVERTOP_STAGE" if st >= ov else "BELOW_ROAD_OVERTOP_STAGE")
    if ov is None:
        out["note"] = ("flood stage says the river is out of its banks somewhere; whether this road goes under "
                       "needs a road overtop stage from a record or her entry: UNKNOWN")
    return out


def assess(case, firms_rows=None):
    route = Route(case.get("route"))
    direction = int(case.get("direction", 1))
    if direction not in (1, -1):
        raise ValueError("direction must be 1 (miles increasing) or -1")
    as_of = case.get("as_of", UNKNOWN)
    pos, _, _ = route.locate(case.get("position") or {})
    rig_len = (case.get("rig") or {}).get("length_ft")
    speed = case.get("speed_mph")
    near_mi = case.get("near_miles")
    max_age = case.get("max_age_minutes")
    end = route.end_mile if direction == 1 else route.start_mile

    hazards = list(case.get("hazards") or []) + list(firms_rows or [])
    ids = [h.get("id") for h in hazards]
    dup = sorted({str(i) for i in ids if ids.count(i) > 1})
    if dup or any(i is None for i in ids):
        raise ValueError(f"every hazard needs a unique id (duplicates: {dup})")

    groups, detections = {}, []
    for h in hazards:
        mile, off, side = route.locate(h)
        row = {"id": h["id"], "kind": h.get("kind", UNKNOWN), "source": h.get("source", UNKNOWN),
               "source_rank": rank_of(h.get("source")), "status": str(h.get("status", UNKNOWN)).upper(),
               "mile": mile, "ahead_mi": ahead(pos, mile, direction), "offset_mi": off, "side": side,
               "observed_at": h.get("observed_at", UNKNOWN), "age_min": age_minutes(as_of, h.get("observed_at")),
               "text": h.get("text", "")}
        if row["source_rank"] == UNRANKED:
            row["note"] = "source class not in the rank table: kept, ranked last"
        if max_age is not None and row["age_min"] != UNKNOWN and row["age_min"] > max_age:
            row["stale"] = f"older than max_age_minutes {max_age}"
        if h.get("scheduled_end_text"):
            row["scheduled_end_text"] = h["scheduled_end_text"]
        if h.get("scheduled_end"):
            row["scheduled_end"] = h["scheduled_end"]
            se, now = parse_time(h["scheduled_end"]), parse_time(as_of)
            if se and now and now > se:
                row["scheduled_end_note"] = ("scheduled end has passed; whether it is still posted is UNKNOWN until "
                                             "a sign or her reading says (WIS 27 was still posted after its "
                                             "scheduled end, hwy2 case)")
        if row["kind"] == "fire_perimeter":
            if route.mode != "geometry" or pos == UNKNOWN:
                row["road_relation"] = UNKNOWN
                row["note"] = "a perimeter needs a geometry-mode route and a known position"
            else:
                rel = polygon_vs_route(route, h.get("polygon") or [], pos, end)
                row.update(rel)
                row["mile"] = rel["spans_road_at_mile"]
                row["ahead_mi"] = ahead(pos, row["mile"], direction)
                if rel["spans_road_at_mile"] != UNKNOWN:
                    row["road_relation"] = "PERIMETER_ON_ROAD"
                    row["status"] = "REACHED"
                elif near_mi is not None and rel["min_distance_mi"] != UNKNOWN:
                    row["road_relation"] = ("NEAR" if rel["min_distance_mi"] <= near_mi else "NOT_NEAR") + \
                                           f" (near_miles {near_mi})"
                else:
                    row["road_relation"] = f"perimeter {rel['min_distance_mi']} mi from the road ahead"
                row["lag_note"] = "a perimeter is a lagging product: spotting ahead of it is not in it"
        if row["kind"] == "gauge":
            row["gauge"] = _gauge_state(h)
            if row["gauge"]["road"] == "AT_OR_ABOVE_ROAD_OVERTOP_STAGE":
                row["status"] = "FLOODED"
        if row["kind"] == "fire_detection":
            detections.append(row)
            continue
        groups.setdefault(h.get("key") or h["id"], []).append(row)

    # which status stands, per hazard (same key = same hazard from several sources)
    reports = []
    for key, rows in groups.items():
        rows.sort(key=lambda r: (r["source_rank"], str(r["id"])))
        top = rows[0]
        known = [r for r in rows if r["mile"] != UNKNOWN]
        mile = known[0]["mile"] if known else UNKNOWN
        rep = {"key": key, "kind": top["kind"], "mile": mile, "ahead_mi": ahead(pos, mile, direction),
               "status": top["status"], "stands_on": f"{top['source']} ({top['id']})", "reports": rows}
        dis = [r for r in rows[1:] if r["status"] != top["status"]]
        same_rank = False
        if dis:
            rep["data_disagrees"] = [f"{r['source']} ({r['id']}): {r['status']}" for r in dis]
            same_rank = any(r["source_rank"] == top["source_rank"] for r in dis)
            level = [r for r in rows if r["source_rank"] == top["source_rank"]]
            closing = [r for r in level if r["status"] in CLOSING]
            if same_rank and top["source_rank"] == SOURCE_RANK["RECORD"] and closing:
                # owner, voice 2026-12-14 15:46: her memory of a closure overrides a newer agency "open"
                # ("agency says updated two days ago, I remember it was closed ... double check, triple check")
                hold = closing[0]
                rep["status"] = hold["status"]
                rep["stands_on"] = f"{hold['source']} ({hold['id']})"
                rep["data_disagrees"] = [f"{r['source']} ({r['id']}): {r['status']}" for r in rows
                                         if r is not hold and r["status"] != hold["status"]]
                rep["disagreement_rule"] = ("level sources (her route knowledge, agency reports) disagree: the "
                                            "closure stands, whichever is newer; recheck before committing")
                rep["recheck"] = "RECHECK_BEFORE_COMMITTING"
            elif same_rank:
                rep["disagreement_rule"] = "same-rank sources disagree: UNKNOWN which holds; the owner decides"
                rep["status"] = "UNKNOWN (same-rank sources disagree)"
            else:
                rep["disagreement_rule"] = "the higher-rank source stands; the lower-rank reading is shown, not used"
        rep["cleared"] = (not same_rank and top["status"] in OPENING and top["source"].upper() in DIRECT)
        if top["status"] in OPENING and not rep["cleared"] and not same_rank:
            rep["note"] = "OPEN per navigation data or an unranked source only: not cleared for the turnaround plan"
        reports.append(rep)

    ahead_reports = sorted([r for r in reports if r["ahead_mi"] != UNKNOWN and r["ahead_mi"] >= 0],
                           key=lambda r: r["ahead_mi"])
    off_route = [r for r in reports if r["ahead_mi"] == UNKNOWN]
    behind = [r for r in reports if r["ahead_mi"] != UNKNOWN and r["ahead_mi"] < 0]
    first = next((r for r in ahead_reports if not r["cleared"]), None)

    # fire detections by side of the road (the "has it jumped the road" question)
    det_ahead = sorted([d for d in detections if d["ahead_mi"] != UNKNOWN and d["ahead_mi"] >= 0],
                       key=lambda d: d["ahead_mi"])
    if near_mi is not None:     # without near_miles every detection counts, however far off the road
        det_ahead = [d for d in det_ahead if d["offset_mi"] != UNKNOWN and d["offset_mi"] <= near_mi]
    sides = sorted({d["side"] for d in det_ahead if d["side"] in ("LEFT", "RIGHT")})
    det_summary = {"ahead": len(det_ahead), "not_placed": sum(1 for d in detections if d["ahead_mi"] == UNKNOWN),
                   "sides_ahead": sides or UNKNOWN,
                   "nearest": det_ahead[0] if det_ahead else UNKNOWN,
                   "counted": (f"within {near_mi} mi of the road (near_miles)" if near_mi is not None
                               else "all detections ahead, at any distance off the road (no near_miles given)")}
    if sides == ["LEFT", "RIGHT"]:
        lefts = [d["ahead_mi"] for d in det_ahead if d["side"] == "LEFT"]
        rights = [d["ahead_mi"] for d in det_ahead if d["side"] == "RIGHT"]
        det_summary["both_sides"] = (f"detections on both sides of the road ahead: left {min(lefts)}-{max(lefts)} "
                                     f"mi, right {min(rights)}-{max(rights)} mi; whether the fire is continuous "
                                     f"across the road is not in point detections: UNKNOWN")

    # turnarounds that fit the rig
    turns = []
    for t in case.get("turnarounds") or []:
        mile, off, side = route.locate(t)
        src = str(t.get("source", UNKNOWN)).upper()
        fl, says = t.get("fits_length_ft"), str(t.get("fits", UNKNOWN)).lower()
        if says in ("yes", "no") and src in ("OWNER_SEEN", "ROUTE_KNOWLEDGE"):
            fit = "FITS" if says == "yes" else "NO_FIT"
            why = f"her entry ({src})"
        elif fl is not None and rig_len is not None:
            fit = "FITS" if fl >= rig_len else "NO_FIT"
            why = f"stated {fl} ft vs rig {rig_len} ft ({src})"
        else:
            fit, why = "FIT_UNKNOWN", "no length stated, or rig length not given; never offered as the answer"
        turns.append({"id": t.get("id", UNKNOWN), "name": t.get("name", UNKNOWN), "mile": mile,
                      "ahead_mi": ahead(pos, mile, direction), "fit": fit, "why": why, "source": src,
                      "text": t.get("text", "")})
    fits = [t for t in turns if t["fit"] == "FITS" and t["ahead_mi"] != UNKNOWN]
    hz = first["ahead_mi"] if first else None
    before = sorted([t for t in fits if t["ahead_mi"] >= 0 and (hz is None or t["ahead_mi"] < hz)],
                    key=lambda t: t["ahead_mi"])
    back = sorted([t for t in fits if t["ahead_mi"] < 0], key=lambda t: -t["ahead_mi"])
    plan = {"first_uncleared_hazard_ahead": (f"{first['key']} at {first['ahead_mi']} mi ({first['status']}, "
                                             f"on {first['stands_on']})") if first else UNKNOWN}
    if first is None:
        plan["note"] = "no uncleared hazard ahead in the inputs; an absent notice is not an absent hazard"
    if before:
        last = before[-1]
        plan["last_turnaround_before_hazard"] = last
        plan["committed_after"] = (f"past mile {last['mile']} no known turnaround that fits the rig before the hazard"
                                   if first else UNKNOWN)
    else:
        plan["last_turnaround_before_hazard"] = "NONE_KNOWN (no fitting turnaround ahead of her in the inputs)"
    plan["nearest_fitting_turnaround_behind"] = back[0] if back else "NONE_KNOWN"
    if speed:
        for k in ("last_turnaround_before_hazard", "nearest_fitting_turnaround_behind"):
            if isinstance(plan[k], dict):
                plan[k] = dict(plan[k], minutes_at_speed=round(abs(plan[k]["ahead_mi"]) / speed * 60, 1))
        if first:
            plan["minutes_to_hazard_at_speed"] = round(first["ahead_mi"] / speed * 60, 1)
        plan["speed_mph"] = f"{speed} (her input)"
    plan["fit_unknown_not_offered"] = [t["id"] for t in turns if t["fit"] == "FIT_UNKNOWN"]
    plan["no_fit_rejected"] = [t["id"] for t in turns if t["fit"] == "NO_FIT"]

    navs = []
    for n in case.get("nav_instructions") or []:
        g = str(n.get("trailer_geometry", UNKNOWN)).lower()
        navs.append({"id": n.get("id", UNKNOWN), "device": n.get("device", UNKNOWN),
                     "instruction": n.get("instruction", UNKNOWN),
                     "state": "REJECTED_BY_GEOMETRY" if g == "cannot" else
                              "FOLLOWABLE_PER_HER_READING" if g == "can" else "GEOMETRY_UNKNOWN",
                     "why": n.get("why", UNKNOWN)})

    out = {"tool": "road_hazard (TN16)", "as_of": as_of, "route": route.name, "route_mode": route.mode,
           "position_mile": pos, "direction": direction,
           "rig_length_ft": rig_len if rig_len is not None else UNKNOWN,
           "hazards_ahead": ahead_reports, "hazards_not_on_road_ahead": off_route, "hazards_behind": behind,
           "fire_detections": det_summary, "turnaround": plan, "nav_instructions": navs,
           "turnarounds_considered": turns,
           "rule": ("signs and her reading at the place > her route knowledge = agency reports > navigation; a lower "
                    "source never clears a higher one; when her route knowledge and agency reports disagree, a closure "
                    "stands, flagged recheck before committing; other level disagreements stay UNKNOWN; an absent notice "
                    "is not an absent hazard; the tool proposes, the owner decides")}
    if not reports and not detections:
        out["hazards_ahead"] = "NO_HAZARD_IN_INPUTS (not 'clear': an absent notice is not an absent hazard)"
    return out


def brief(out):
    """Short lines for a phone screen or a voice read: structure first, no prose."""
    L = [f"ROAD HAZARD AHEAD  {out['route']}  at mile {out['position_mile']}  as of {out['as_of']}"]
    hz = out["hazards_ahead"]
    if isinstance(hz, str):
        L.append(f"  {hz}")
    else:
        for r in hz:
            L.append(f"  {r['ahead_mi']:>7} mi  {r['key']}: {r['status']}  on {r['stands_on']}"
                     + ("  CLEARED" if r["cleared"] else "") + ("  RECHECK BEFORE COMMITTING" if r.get("recheck")
                                                                 else ""))
            for d in r.get("data_disagrees", []):
                L.append(f"             disagrees (not used): {d}")
        for r in out["hazards_not_on_road_ahead"]:
            L.append(f"  off line  {r['key']}: {r['status']}  on {r['stands_on']}"
                     + (f"  [{r['reports'][0].get('road_relation')}]" if r['reports'][0].get('road_relation') else ""))
    fd = out["fire_detections"]
    if fd["ahead"]:
        L.append(f"  fire detections ahead: {fd['ahead']}, sides {fd['sides_ahead']}  ({fd['counted']})")
        if fd.get("both_sides"):
            L.append(f"    {fd['both_sides']}")
    t = out["turnaround"]
    L.append(f"  first uncleared: {t['first_uncleared_hazard_ahead']}")
    for k, lab in (("last_turnaround_before_hazard", "last turnaround before it"),
                   ("nearest_fitting_turnaround_behind", "nearest fitting behind")):
        v = t[k]
        L.append(f"  {lab}: " + (f"{v['name']} at {v['ahead_mi']} mi ({v['why']})"
                                  + (f", {v['minutes_at_speed']} min" if "minutes_at_speed" in v else "")
                                  if isinstance(v, dict) else v))
    if "minutes_to_hazard_at_speed" in t:
        L.append(f"  to the hazard: {t['minutes_to_hazard_at_speed']} min at {t['speed_mph']}")
    if not out["turnarounds_considered"]:
        L.append("  no turnarounds in the inputs: her known ones go in as ROUTE_KNOWLEDGE entries")
    if t.get("committed_after") not in (None, UNKNOWN):
        L.append(f"  committed: {t['committed_after']}")
    for n in out["nav_instructions"]:
        L.append(f"  nav {n['device']}: {n['instruction']} -> {n['state']}")
    L.append("  rule: signs / her reading > route knowledge = agency reports (closure stands, recheck) > navigation; absent notice != absent hazard")
    return "\n".join(L)


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return 2
    with open(argv[1]) as fh:
        case = json.load(fh)
    firms = None
    if "--firms" in argv:
        firms = read_firms_csv(argv[argv.index("--firms") + 1])
    try:
        out = assess(case, firms)
    except ValueError as e:
        print(f"input error: {e}")
        return 2
    print(brief(out) if "--brief" in argv else json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
