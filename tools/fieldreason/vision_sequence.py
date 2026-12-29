#!/usr/bin/env python3
"""vision_sequence.py - ordered stages that turn specialist vision-model outputs into the scanner's scene record.
Python 3 stdlib only; no network; no model weights; phone-buildable. The models run elsewhere; this file only
reads their JSON, checks the order, and writes scene-record fields with provenance. Assessment, not judgment.
written by: Claude (Anthropic family) · fieldreason vision sequence · 2026-12-19 · co-authored, CC0
source: owner, voice 2026-12-19 15:44 UTC: "let's set up that sequence. So that ... whatever specialized models are
able to input the information in from any given scene, in the sequences needed that would have an output that would
be readable by you."

SEQUENCE (DERIVED; model names are examples of a kind, not requirements)
  capture (image + camera roll from the phone's gravity sensor + optional scale reference)
     │
  S1 DETECT    (YOLO-type)            -> parts with labels, boxes, scores      cannot: shape, depth, material, age
     │ needs S1
  S2 SEGMENT   (SAM-type)             -> outline polygon per part              cannot: names, depth
     │ needs S2
  S3 DEPTH     (Depth-Anything-type)  -> relative depth per part               cannot: metres without a scale reference
     │ needs S2
  S4 FEATURES  (DINOv2-type)          -> embedding per part, to match the same part across two captures
     │                                                                          cannot: names, measurements
  S5 LABEL     (general VLM, optional)-> kind and material WORDS only           cannot: measurements; DERIVED, low weight
     ▼
  scene record (scene_scan.py) + stage log: ran / VOID / dependency broken
  DERIVED geometry: image-frame axis angle of each post or leaf outline (principal axis of the polygon);
                    lean = image angle - camera roll (no roll -> lean VOID, image angle kept)
  rate: same part matched across two dated captures (S4 similarity >= MATCH_MIN) -> lean change per year;
        otherwise VOID. A missing stage is a VOID slot, never a guess.

usage:  python3 vision_sequence.py     gate worked example with hand-made ILLUSTRATIVE model outputs
"""
import json
import math
from datetime import date
from typing import Dict, List, Optional

import numeric as nu
import scene_scan as ss
import shapes as sh

VOID = "VOID"
MATCH_MIN = 0.80  # PROPOSED cosine-similarity floor for "same part" across captures; not calibrated

STAGES = [
    {"id": "S1", "name": "detect", "kind": "object detector (YOLO-type)", "needs": [],
     "gives": "label, box [x0,y0,x1,y1] px, score", "cannot": "shape, depth, material, age"},
    {"id": "S2", "name": "segment", "kind": "segmenter (SAM-type)", "needs": ["S1"],
     "gives": "polygon [[x,y],...] px per detected part, score", "cannot": "names, depth"},
    {"id": "S3", "name": "depth", "kind": "monocular depth (Depth-Anything-type)", "needs": ["S2"],
     "gives": "relative depth per part (unitless unless a scale reference is given)", "cannot": "metres without scale"},
    {"id": "S4", "name": "features", "kind": "visual features (DINOv2-type)", "needs": ["S2"],
     "gives": "embedding per part", "cannot": "names, measurements"},
    {"id": "S5", "name": "label", "kind": "general vision-language model (optional)", "needs": ["S1"],
     "gives": "kind and material words per part", "cannot": "measurements"},
]
KIND_MAP = {"gate": "gate_leaf", "gate_leaf": "gate_leaf", "post": "post", "hinge": "hinge", "latch": "clasp",
            "clasp": "clasp"}


def axis_angle_deg(polygon: List[List[float]]) -> Optional[float]:
    """Principal-axis angle of a polygon's points from image vertical, degrees (+ = top leans right).
    Image y grows downward. None for fewer than 3 points or a degenerate shape."""
    if (not isinstance(polygon, (list, tuple)) or len(polygon) < 3
            or any(not isinstance(p, (list, tuple)) or len(p) < 2 for p in polygon)
            or any(nu.problem(v) or abs(v) > 1e9 for p in polygon for v in p[:2])):
        return None  # a coordinate that is no number, or no pixel position, gives no axis
    n = len(polygon)
    mx = sum(p[0] for p in polygon) / n
    my = sum(p[1] for p in polygon) / n
    sxx = sum((p[0] - mx) ** 2 for p in polygon) / n
    syy = sum((p[1] - my) ** 2 for p in polygon) / n
    sxy = sum((p[0] - mx) * (p[1] - my) for p in polygon) / n
    if sxx == 0 and syy == 0:
        return None
    theta = 0.5 * math.atan2(2 * sxy, sxx - syy)  # major axis angle from +x
    dx, dy = math.cos(theta), math.sin(theta)
    if dy > 0:  # point the axis upward (toward smaller y)
        dx, dy = -dx, -dy
    return round(math.degrees(math.atan2(dx, -dy)), 3)


def cosine(a: List[float], b: List[float]) -> Optional[float]:
    if (not isinstance(a, (list, tuple)) or not isinstance(b, (list, tuple)) or not a or len(a) != len(b)) or any(nu.problem(x) or abs(x) > 1e100 for x in (*a, *b)):
        return None
    na, nb = math.sqrt(sum(x * x for x in a)), math.sqrt(sum(x * x for x in b))
    if na * nb == 0:
        return None
    return sum(x * y for x, y in zip(a, b)) / (na * nb)


def _day(capture: dict) -> Optional[date]:
    try:
        return date.fromisoformat(capture.get("date"))
    except (TypeError, ValueError):
        return None


def _named(stage: dict, sid: str, key: str, problems: list) -> List[dict]:
    """The stage's entries that name their part. One that doesn't can't be tied to anything: it is said, not used
    (Kimi WO-REVIEW981 note 8, K3)."""
    v = stage.get(key)
    if v is None:
        return []
    problems += sh.records(v, f"{sid}.{key}", "part")[1]
    return [r for r in sh.as_list(v) if isinstance(r, dict) and sh.is_text(r.get("part"))]


def _model(o: dict) -> str:
    return f"{o.get('model', VOID)} {o.get('version', '')}".strip()


def run_capture(capture: dict) -> dict:
    """capture: {date, camera_roll_deg|None, scale_ref|None, stages: {S1: {...}, S2: ..., ...}}.
    Returns per-part measurements with provenance and a stage log."""
    problems = [] if isinstance(capture, dict) else [f"the capture is not a record: {nu.show(capture)}"]
    capture = capture if isinstance(capture, dict) else {}
    st = capture.get("stages")
    if st is not None and not isinstance(st, dict):
        problems.append(f"stages is not a record: {nu.show(st)}")
    st = st if isinstance(st, dict) else {}
    log, ran = [], set()
    for s in STAGES:
        if s["id"] not in st:
            log.append({"stage": s["id"], "name": s["name"], "status": "VOID: not run"})
            continue
        if not isinstance(st[s["id"]], dict):
            problems.append(f"{s['id']}: output is not a record: {nu.show(st[s['id']])}")
            log.append({"stage": s["id"], "name": s["name"], "status": "VOID: output is not a record"})
            continue
        missing = [d for d in s["needs"] if d not in ran]  # GPT WO-REVIEW981: transitive; a stage that broke or never ran does not satisfy its dependents
        if missing:
            log.append({"stage": s["id"], "name": s["name"], "status": f"DEPENDENCY_BROKEN: needs {missing}; ignored"})
            continue
        ran.add(s["id"])
        log.append({"stage": s["id"], "name": s["name"], "status": "ran", "model": _model(st[s["id"]])})
    parts: Dict[str, dict] = {}
    if "S1" in ran:
        for d in _named(st["S1"], "S1", "detections", problems):
            parts[d["part"]] = {"part": d["part"], "label": d.get("label", VOID),
                                "kind": KIND_MAP.get(d["label"], VOID) if isinstance(d.get("label"), str) else VOID,
                                "box": d.get("box", VOID), "detect_score": d.get("score", VOID),
                                "detect_model": _model(st["S1"])}
    raw_roll, rejected = capture.get("camera_roll_deg"), []
    roll = nu.number(raw_roll)
    if raw_roll is not None and roll is None:  # 10**400 raised, NaN and true gave a lean (Vibe WO-REVIEW981 note 7)
        rejected.append({"field": "camera_roll_deg", "value": nu.given(raw_roll), "why": nu.problem(raw_roll)})
    if "S2" in ran:
        for m in _named(st["S2"], "S2", "masks", problems):
            p = parts.get(m["part"])
            if p is None:
                continue
            ang = axis_angle_deg(m.get("polygon"))
            p["image_axis_deg"] = VOID if ang is None else ang
            if p.get("kind") == "post":  # lean from vertical means something for an upright part only
                p["lean_deg"] = VOID if (ang is None or roll is None) else round(ang - roll, 3)
            p["segment_model"] = _model(st["S2"])
            p["segment_score"] = m.get("score", VOID)
    if "S3" in ran:
        scaled = capture.get("scale_ref") is not None
        for d in _named(st["S3"], "S3", "depth", problems):
            if d["part"] in parts:
                parts[d["part"]]["depth"] = {"value": d.get("median"), "unit": "m" if scaled else "relative",
                                             "model": _model(st["S3"])}
    if "S4" in ran:
        for f in _named(st["S4"], "S4", "embeddings", problems):
            if f["part"] in parts:
                parts[f["part"]]["embedding"] = f.get("vector")
    if "S5" in ran:
        for lb in _named(st["S5"], "S5", "labels", problems):
            if lb["part"] in parts:
                parts[lb["part"]]["vlm_words"] = {"kind": lb.get("kind", VOID), "material": lb.get("material", VOID),
                                                  "model": _model(st["S5"]), "weight": "low (words, not measurement)"}
    return sh.noted({"date": capture.get("date", VOID), "camera_roll_deg": VOID if roll is None else roll,
                     "rejected": rejected, "stage_log": log, "parts": parts}, problems)


def _parts_of(capture, name: str) -> tuple:
    """(parts by id, why they can't be read or None) of a run_capture result."""
    if not isinstance(capture, dict):
        return {}, f"capture {name} is not a record"
    if not isinstance(capture.get("parts"), dict):
        return {}, f"capture {name} has no readable parts"
    return capture["parts"], None


def match_rates(a: dict, b: dict) -> List[dict]:
    """Same part across two captures (S4 similarity) -> lean change per year. Unmatched or unknown -> VOID, with the
    reason in note. Every part of either capture gets a row: a part that is gone from one capture is itself something
    to look at, not something to drop (Vibe WO-REVIEW-FR5, PR 988). a and b are places in the call, not times: which
    capture is earlier is said only when both dates show it (GPT WO-REVIEW981 note 6), and the rate always runs from the
    earlier date to the later one, whichever was given first (Vibe WO-REVIEW981 note 7)."""
    (parts_a, why_a), (parts_b, why_b) = _parts_of(a, "a"), _parts_of(b, "b")
    unread = "; ".join(w for w in (why_a, why_b) if w)
    if unread:  # not "only in the other capture": nobody knows what is in the one that can't be read
        return [{"part": pid, "similarity": VOID, "rate_deg_per_year": VOID, "note": f"{unread}: nothing compared"}
                for pid in [*parts_a, *parts_b] or [VOID]]
    out = []
    da, db, na, nb = _day(a), _day(b), "a", "b"
    if da and db and db < da:
        a, b, da, db, na, nb = b, a, db, da, nb, na
    days = (db - da).days if da and db else None

    def only_in(name: str, day: Optional[date]) -> str:
        if not days:
            return f"only in capture {name} (date {day or VOID}): no match, no rate; the dates don't show which capture came first"
        when = "earlier" if name == na else "later"
        return f"only in the {when} capture ({name}, {day}): no match, no rate"

    for pid in list(b["parts"]) + [p for p in a["parts"] if p not in b["parts"]]:
        pa, pb = a["parts"].get(pid), b["parts"].get(pid)
        odd = [n for n, side, p in ((na, a, pa), (nb, b, pb)) if pid in side["parts"] and not isinstance(p, dict)]
        if odd:
            out.append({"part": pid, "similarity": VOID, "rate_deg_per_year": VOID,
                        "note": f"the part's entry in capture {' and '.join(odd)} is not a record: nothing compared"})
            continue
        sim = cosine(pa.get("embedding"), pb.get("embedding")) if pa and pb else None
        lean_a, lean_b = (nu.number((p or {}).get("lean_deg")) for p in (pa, pb))
        row = {"part": pid, "similarity": VOID if sim is None else round(sim, 3), "rate_deg_per_year": VOID}
        if pa is None or pb is None:
            row["note"] = only_in(nb, db) if pa is None else only_in(na, da)
        elif sim is None:
            row["note"] = "no usable S4 features for both captures: match unknown"
        elif sim < MATCH_MIN:
            row["note"] = "below match floor: may not be the same part"
        elif days is None:
            row["note"] = "a capture date is missing or unreadable: no rate"
        elif days == 0:
            row["note"] = "same date on both captures: no rate"
        elif lean_a is None or lean_b is None:
            row["note"] = "lean not measured in both captures: no rate"
        else:
            rate = (lean_b - lean_a) / (days / 365.25)
            if nu.problem(rate):  # the result has the same ceiling as the inputs
                row["note"] = f"rate {nu.problem(rate)}: no rate"
            else:
                row["rate_deg_per_year"] = nu.shown(rate)
                row["from"], row["to"] = lean_a, lean_b
        out.append(row)
    return out


def to_scene(latest: dict, rates: List[dict], scene_name: str, purposes: Dict[str, str],
             attached: Dict[str, List[str]]) -> dict:
    """Write the scanner's scene record. purposes/attached come from a person or the scene's design: a camera
    does not see what a part is FOR."""
    comps = []
    for pid, p in latest["parts"].items():
        obs = []
        for key, what, unit in (("image_axis_deg", "outline axis from image vertical", "deg"),
                                ("lean_deg", "lean from true vertical (image axis minus camera roll)", "deg")):
            if key in p:
                obs.append({"what": what, "value": p[key], "unit": unit, "channel": "vision_model",
                            "source": f"{p.get('segment_model', VOID)}; DERIVED from outline", "date": latest["date"]})
        if "depth" in p:
            obs.append({"what": "median depth", "value": p["depth"]["value"], "unit": p["depth"]["unit"],
                        "channel": "vision_model", "source": p["depth"]["model"], "date": latest["date"]})
        comps.append({"id": pid, "kind": p.get("kind", VOID), "purpose": purposes.get(pid),
                      "material": p.get("vlm_words", {}).get("material", VOID),
                      "attached_to": attached.get(pid, []), "observed": obs})
    trends = []
    for r in rates:
        if r["rate_deg_per_year"] != VOID:
            trends.append({"component": r["part"], "variable": "lean from true vertical", "rate": r["rate_deg_per_year"],
                           "rate_per": "years", "current": r["to"],
                           "path": f"{r['part']} lean keeps changing at the measured rate",
                           "energy_base": "leaf moment and gravity on the post through the soil", "precedent": None,
                           "depends_on": ["same part matched across captures", "camera roll measured both times"]})
    return {"scene": scene_name, "source": {"channel": "vision_model", "captures": latest["date"]},
            "components": comps, "trends": trends}


def gate_example(bridge: bool = False) -> dict:
    """Worked example. Every model output below is HAND-MADE and ILLUSTRATIVE: no model was run.
    bridge=True adds the optional Geometric-to-Binary bridge output (bridge_out.py) beside the plain scene record."""
    def cap(d, roll, post_top_x):
        return {"date": d, "camera_roll_deg": roll, "scale_ref": None, "stages": {
            "S1": {"model": "yolo-type", "version": "example", "detections": [
                {"part": "hinge_post", "label": "post", "box": [100, 100, 140, 600], "score": 0.93},
                {"part": "leaf", "label": "gate", "box": [140, 200, 700, 520], "score": 0.9}]},
            "S2": {"model": "sam-type", "version": "example", "masks": [
                {"part": "hinge_post", "polygon": [[100, 600], [140, 600], [post_top_x + 40, 100], [post_top_x, 100]],
                 "score": 0.88},
                {"part": "leaf", "polygon": [[140, 200], [700, 230], [700, 520], [140, 500]], "score": 0.85}]},
            "S3": {"model": "depth-anything-type", "version": "example", "depth": [
                {"part": "hinge_post", "median": 0.42}, {"part": "leaf", "median": 0.47}]},
            "S4": {"model": "dinov2-type", "version": "example", "embeddings": [
                {"part": "hinge_post", "vector": [0.9, 0.1, 0.2]}, {"part": "leaf", "vector": [0.1, 0.8, 0.3]}]},
            "S5": {"model": "vlm", "version": "example", "labels": [
                {"part": "leaf", "kind": "gate", "material": "metal"}]}}}
    a = run_capture(cap("2026-06-19", 0.0, 112))
    b = run_capture(cap("2026-12-19", 0.0, 118))
    rates = match_rates(a, b)
    scene = to_scene(b, rates, "farm gate (ILLUSTRATIVE model outputs)",
                     {"hinge_post": "carry the leaf's weight and moment", "leaf": "block entrance or exit"},
                     {"leaf": ["hinge_post"]})
    req = [{"id": "REQ-ILLUSTRATIVE-2", "text": "post within 5 deg of vertical (illustrative)",
            "variable": "lean from true vertical", "limit": 5.0, "unit": "deg"}]
    out = {"captures": [a, b], "rates": rates, "scene": scene, "scan": ss.scan(scene, req)}
    if bridge:  # optional stage; the plain scene record above stays the record
        import bridge_out
        out["bridge"] = bridge_out.encode_scene(scene)
    return out


if __name__ == "__main__":
    import sys
    print(json.dumps(gate_example(bridge="--bridge" in sys.argv), indent=1, default=str))
