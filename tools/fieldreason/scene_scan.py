#!/usr/bin/env python3
"""scene_scan.py - physics assessment of a scene: purpose -> loads -> observed state -> what is still to be assessed.
Python 3 stdlib only; no network; phone-buildable. An ASSESSMENT tool, not a judgment tool: no pass/fail.
written by: Claude (Anthropic family) · fieldreason scanner · 2026-12-19 · co-authored, CC0
source: owner, voice call 2026-12-19 15:21-15:24 UTC (speech recognition; words as received)

OWNER (OBSERVED)
  "any situation, any environment, can take a video, can scan it, and can break it down to the physics, the
   trajectory, so safety can be assessed from the trajectory of the physics ... that trajectory can then line up
   with different mandates or requirements ... baked in on the physics level."
  gate: "assesses the physical structures ... that make that gate do what its purpose is. The purpose of that gate
   is to block entrance or exit ... What are the forces on it ... Gravity, then you have the tensile strength of the
   metals, then ... the weathering ... the clasps that are holding those gates to the ... poles."
  "it's actually just an assessment tool ... The slope gradient shows that it is already mismatched from being up
   there for, let's say, 5 years. So there is an obvious soil differentiation along those gateposts ... that is
   going to be a factor. In the future. To what degree? And to how? We don't know. That is to be assessed ...
   It is not a judgment tool."
  "it could possibly bring up ideas of, hey, this could be a problem in the future for this mandate. So they're
   kind of like suggestions, but they're not judgments ... we can give the measurements."

PIPELINE (DERIVED)
  video / photo / field note / voice
     │  (EXTRACTOR: a vision model or a person fills the scene record; NOT in this file, stdlib has no vision)
     ▼
  scene record ──validate_scene()──▶ problems listed, nothing filled
     ▼
  per component:  purpose ──▶ loads to consider ──▶ observed (value, unit, channel, source)
                                    │
                                    ├──▶ COUPLED TO   (what this part carries or feeds)
                                    └──▶ TO BE ASSESSED (rate, degree: VOID with where to measure; never guessed)
  trends ──▶ anchored trajectory (trajectory.branch: energy base, precedent, probability, depends_on)
  requirements (optional) ──▶ mandate overlay: SUGGESTION "possible future conflict if trend holds", never a verdict

usage:
  python3 scene_scan.py              gate worked case
  python3 scene_scan.py scene.json   any scene record
"""
import json
import re
import sys
from typing import List, Optional

import numeric as nu
import shapes as sh
import trajectory as tr

VOID = "VOID"
CHANNELS = ("video", "photo", "field_note", "voice", "instrument", "vision_model")

# Loads to consider by component kind. PROPOSED starter set (Claude), each a question, not a finding.
LOADS = {
    "gate_leaf": ["gravity (self weight)", "cantilever moment on the hinge side", "wind on the leaf area",
                  "livestock or vehicle push", "fatigue from open/close cycling"],
    "post": ["moment from the gate leaf (hinge post)", "frost heave", "soil bearing and moisture change",
             "rot or corrosion at grade", "impact"],
    "hinge": ["shear from leaf weight", "wear at the pin", "corrosion (weathering)"],
    "clasp": ["tension and shear when the leaf is pushed", "corrosion (weathering)", "wear at the catch"],
    "soil": ["moisture cycle", "frost depth", "compaction or erosion along the post line"],
}

# Words that make an observation a CANDIDATE for a load, never more than that. PROPOSED starter set (Claude); matched at
# word starts, a trailing * lets the word run on. "vehicle push" used to leave "livestock or vehicle push" marked not
# observed (Vibe WO-REVIEW-FR5, PR 987); then "vehicle paint temperature" marked it observed (GPT WO-REVIEW981 note 6).
# Words cannot settle which load was looked at, so a load is observed only when the observation names it:
#   {"what": ..., "load": "<load text>"}   one text or a list; [] says it belongs to no load on the list
OBSERVED = "observed, degree VOID"
CANDIDATE = "candidate by words only: confirm by naming the load on the observation"
NOT_OBSERVED = "not observed"
LOAD_TERMS = {
    "gravity (self weight)": ["gravity", "weight", "mass"],
    "cantilever moment on the hinge side": ["cantilever*", "moment", "torque"],
    "wind on the leaf area": ["wind", "gust*"],
    "livestock or vehicle push": ["livestock", "cattle", "cow*", "bull*", "horse*", "animal*", "vehicle*", "truck*",
                                  "tractor*", "trailer*", "push*", "impact*", "ramm*", "struck", "leaning"],
    "fatigue from open/close cycling": ["fatigue*", "cycling", "cycle*", "open/close"],
    "moment from the gate leaf (hinge post)": ["moment", "torque"],
    "frost heave": ["frost", "heav*"],
    "soil bearing and moisture change": ["soil", "bearing", "moisture"],
    "rot or corrosion at grade": ["rot", "rotted", "rotten", "corro*", "rust*"],
    "impact": ["impact*", "struck", "hit"],
    "shear from leaf weight": ["shear*", "weight"],
    "wear at the pin": ["wear", "worn"],
    "corrosion (weathering)": ["corro*", "rust*", "weathering", "weathered"],
    "tension and shear when the leaf is pushed": ["tension", "shear*", "push*"],
    "wear at the catch": ["wear", "worn"],
    "moisture cycle": ["moisture"],
    "frost depth": ["frost"],
    "compaction or erosion along the post line": ["compact*", "erosion", "erod*"],
}


# A scene record is JSON from a person or a vision model, so a field can hold anything: a load given as a number raised
# TypeError, and one text where a list was expected was read letter by letter (Gemini WO-REVIEW981 note 7); a component
# or trend that is not a record raised too (Kimi note 8, K3).
_texts = sh.texts


def _observations(c: dict) -> tuple:
    """(observation records, what can't be read) of a component."""
    v = sh.as_list(c.get("observed"))
    return [o for o in v if isinstance(o, dict)], [o for o in v if not isinstance(o, dict)]


def _records(scene: dict, field: str) -> tuple:
    """(records, problems) for components or trends. A missing list is an empty one here: validate_scene says "no
    components", and a scene needs no trends."""
    v = scene.get(field) if isinstance(scene, dict) else None
    return ([], []) if v is None else sh.records(v, field)


def _id(c: dict) -> Optional[str]:
    return c["id"] if isinstance(c.get("id"), str) else None


def _loads_of(c: dict) -> List[str]:
    kind = c.get("kind")
    return _texts(c.get("loads"))[0] or list(LOADS.get(kind, []) if isinstance(kind, str) else [])


def _load_words(load: str, text: str) -> List[str]:
    """Words of text that make it a candidate for this load. A load with no entry above falls back to its first word."""
    out = []
    for t in LOAD_TERMS.get(load) or [load.split(" ")[0].lower() + "*"]:
        stem, tail = (t[:-1], r"\w*") if t.endswith("*") else (t, r"(?!\w)")
        out += [m.group(0) for m in re.finditer(r"(?<!\w)" + re.escape(stem) + tail, text.lower())]
    return sorted(set(out))


def _linked(o: dict) -> List[str]:
    """Loads an observation names outright (one text or a list). See _is_bound for "named none"."""
    return _texts(o.get("load"))[0]


def _is_bound(o: dict) -> bool:
    """True when the observation settles its loads: it names at least one, or says none with []. A load that is not
    text settles nothing: it is listed as a problem and the words are read as if no load were given."""
    named, unreadable = _texts(o.get("load"))
    return bool(named) or (o.get("load") is not None and not unreadable)


# OPERATOR READ: standing, required field on every scene record (owner's yes, voice 2026-12-19 16:03 UTC).
# Why (cab case, 2026-12-19): stills caught what sits still (slot curve, can rim at the knob) and missed everything
# that exists only in use (hand path, knob spring-back, the number of pulls). The operator is the only sensor for
# those for now. Owner: "let's do that for right now, because once the video is able to capture moving aspects,
# then these things can be captured in real life. But at least it's a starting point and more than we had
# yesterday." A video stage that captures motion can fill these slots later; until then they come from the operator.
OPERATOR_SLOTS = {
    "words": "the operator's own words, raw, OBSERVED (source = operator)",
    "motion_paths": "paths that exist only in use (hand, tool, part travel)",
    "duty_cycle": "how often the use repeats (count, per what); count may be VOID",
    "failure_signatures": "event -> load -> result when the use goes wrong",
    "consequences": "what follows downstream (cost, injury, spill, what changes in how the operator lives or works)",
}


def operator_read(scene: dict) -> dict:
    """Normalize the operator_read block. Empty or missing slots are VOID and listed as unobserved axes."""
    raw = scene.get("operator_read") if isinstance(scene, dict) else None
    raw = raw if isinstance(raw, dict) else {}
    out, unobserved = {}, []
    for slot in OPERATOR_SLOTS:
        v = raw.get(slot)
        if v in (None, "", [], {}):
            out[slot] = VOID
            unobserved.append(f"{slot}: motion/use unobserved")
        else:
            out[slot] = v
    dc = raw.get("duty_cycle")
    if isinstance(dc, dict) and dc.get("count") in (None, VOID):
        unobserved.append("duty_cycle: count VOID")
    out["tag"] = "OBSERVED" if raw.get("words") else VOID
    out["source"] = raw.get("source", "operator" if raw else VOID)
    return {"block": out, "incomplete_axes": unobserved}


class SceneExtractor:
    """Interface for the step that turns a video into a scene record. A vision model (or a person) implements
    extract(); its output must pass validate_scene() and every observation must carry channel='vision_model'
    and the model's name in source. Not implemented here on purpose."""

    def extract(self, media_path: str) -> dict:  # pragma: no cover - interface only
        raise NotImplementedError("no vision in stdlib: a vision model or a person fills the scene record")


def _id_counts(scene: dict) -> dict:
    out = {}
    for c in _records(scene, "components")[0]:
        if c.get("id") is None or _id(c) is not None:  # an id that is not text gets its own line in validate_scene
            out[_id(c)] = out.get(_id(c), 0) + 1
    return out


def validate_scene(scene: dict) -> List[str]:
    """List what is missing or malformed. Never fills a gap."""
    if not isinstance(scene, dict):
        return [f"the scene is not a record: {nu.show(scene)}", "no components"]
    components, problems = _records(scene, "components")
    trends, bad_trends = _records(scene, "trends")
    ids = {_id(c) for c in components} - {None}
    if not components:
        problems.append("no components")
    op = scene.get("operator_read")
    if op is not None and not isinstance(op, dict):
        problems.append(f"operator_read is not a record: {nu.show(op)}")
    for cid, n in _id_counts(scene).items():
        if cid is None:
            problems.append(f"{n} component(s) with no id")
        elif n > 1:
            problems.append(f"{cid}: id used by {n} components; attached_to and trends cannot tell them apart")
    for i, c in enumerate(components):
        cid = _id(c) or f"components[{i}]"
        if c.get("id") is not None and _id(c) is None:
            problems.append(f"components[{i}]: id is not text: {nu.show(c['id'])}; nothing can attach to it")
        for field in ("kind", "purpose"):
            if c.get(field) is not None and not isinstance(c[field], str):
                problems.append(f"{cid}: {field} is not text: {nu.show(c[field])}")
        if not c.get("purpose"):
            problems.append(f"{cid}: purpose missing (what the part is for sets which loads matter)")
        observed, unreadable = _observations(c)
        problems += [f"{cid}: observation is not a record: {nu.show(x)}" for x in unreadable]
        for field in ("loads", "attached_to"):
            problems += [f"{cid}: {field} takes text or a list of texts, got {nu.show(x)}" for x in _texts(c.get(field))[1]]
        for o in observed:
            if not isinstance(o.get("what"), str):
                problems.append(f"{cid}: observation's 'what' is not text: {nu.show(o.get('what'))}")
            for x in _texts(o.get("load"))[1]:
                problems.append(f"{cid}: observation '{o.get('what')}' has a load that is not text: {nu.show(x)}; "
                                f"name the load as text, or [] for none")
            if o.get("channel") not in CHANNELS:
                problems.append(f"{cid}: observation '{o.get('what')}' has no valid channel")
            if not o.get("source"):
                problems.append(f"{cid}: observation '{o.get('what')}' has no source")
            for ld in _linked(o):
                if ld not in _loads_of(c):
                    problems.append(f"{cid}: observation '{o.get('what')}' names load '{ld}', not a load of this part")
        for a in _texts(c.get("attached_to"))[0]:
            if a not in ids:
                problems.append(f"{cid}: attached_to '{a}' is not a component in the scene")
    problems += bad_trends
    for t in trends:
        if not isinstance(t.get("component"), str) or t["component"] not in ids:
            problems.append(f"trend '{t.get('variable')}': component '{t.get('component')}' not in the scene")
        if not isinstance(t.get("variable"), str):
            problems.append(f"trend on '{t.get('component')}': variable is not text: {nu.show(t.get('variable'))}")
        for field in ("rate", "current"):
            if t.get(field) is not None and t[field] != VOID and nu.problem(t[field]):
                problems.append(f"trend '{t.get('variable')}': {field} {nu.problem(t[field])}")
        if _bad_probability(t):
            problems.append(f"trend '{t.get('variable')}': probability is not a fraction 0..1: {nu.show(t['probability'])}")
    return problems


def _bad_probability(t: dict) -> bool:
    p = t.get("probability")
    return p is not None and bool(nu.problem(p) or not 0 <= p <= 1)


def _assess_component(c: dict, by_id: dict) -> dict:
    loads = _loads_of(c)
    records = _observations(c)[0]
    what = [VOID if o.get("what") is None else o["what"] for o in records]
    observed = [{"what": w, "value": o.get("value", VOID), "unit": o.get("unit", VOID),
                 "channel": o.get("channel", VOID), "source": o.get("source", VOID)} for w, o in zip(what, records)]
    coupled = [{"to": a, "kind": by_id[a].get("kind", VOID) if a in by_id else VOID,
                "carries": "load path: this part bears on or holds that part"} for a in _texts(c.get("attached_to"))[0]]
    to_assess, used = [], set()
    for ld in loads:
        named, candidates = [], []
        for i, o in enumerate(records):
            if _is_bound(o):  # words are read only when no load is named
                if ld in _linked(o):
                    named.append(what[i])
                    used.add(i)
            else:
                words = _load_words(ld, o["what"]) if isinstance(o.get("what"), str) else []
                if words:
                    candidates.append({"observation": what[i], "words": words})
                    used.add(i)
        status = OBSERVED if named else CANDIDATE if candidates else NOT_OBSERVED
        to_assess.append({"load": ld, "status": status, "observed_by": named, "candidates": candidates,
                          "rate": VOID, "degree": VOID,
                          "measure": "repeat the same measurement at two dates to get a rate"})
    unmatched = [w for i, w in enumerate(what) if i not in used]
    return {"id": c.get("id"), "kind": c.get("kind", VOID), "material": c.get("material", VOID),
            "purpose": c.get("purpose", VOID), "age_years": c.get("age_years", VOID),
            "OBSERVED": observed, "COUPLED_TO": coupled, "TO_BE_ASSESSED": to_assess,
            "OBSERVED_NOT_TIED_TO_A_LOAD": unmatched}


def mandate_overlay(trends: List[dict], requirements: List[dict]) -> List[dict]:
    """requirements: [{id, text, variable, limit, unit, current: value|None}]. For each trend on the same
    variable: with a rate and a current value, a projected crossing; without, a WATCH line. Suggestions only."""
    out = []
    for rq in sh.records(requirements, "requirements", "id")[0]:
        for t in sh.records(trends, "trends")[0]:
            if not isinstance(t.get("variable"), str) or t["variable"] != rq.get("variable"):
                continue
            raw = {"rate": t.get("rate"), "current": rq.get("current", t.get("current")), "limit": rq.get("limit")}
            # GPT WO-REVIEW981 break 5: VOID, text or non-finite values never reach the arithmetic
            rate, cur, lim = (nu.number(raw[k]) for k in ("rate", "current", "limit"))
            eta = (lim - cur) / rate if None not in (rate, cur, lim) and rate != 0 else None
            if eta is not None and nu.problem(eta):
                msg = f"{rq['id']}: the rate on {t['variable']} is too small to give a crossing time"
            elif eta is not None and eta > 0:
                eta = nu.shown(eta, 2)
                msg = (f"possible future conflict with {rq['id']} if the trend holds: reaches {lim} {rq.get('unit', '')}"
                       f" in about {eta} {t.get('rate_per', 'time units')}")
            elif rate == 0 and cur is not None:
                msg = f"{rq['id']}: no change measured on {t['variable']} between captures; no crossing projected"
            elif None not in (rate, cur, lim):
                msg = f"{rq['id']}: the measured trend on {t['variable']} runs away from the limit; no crossing projected"
            else:
                msg = (f"watch {rq['id']}: the trend on {t['variable']} is observed; rate, current value or limit VOID, "
                       f"so no crossing time; measure it twice to get one")
            out.append({"requirement": rq["id"], "text": rq.get("text", VOID), "component": t.get("component"),
                        "kind": "SUGGESTION", "line": msg,
                        "not": "not a judgment and not a pass/fail; the call stays with whoever owns the gate"})
    return out


def scan(scene: dict, requirements: Optional[List[dict]] = None) -> dict:
    counts = _id_counts(scene)  # an id used twice names no single part, so its kind stays VOID in COUPLED_TO
    components, all_trends = _records(scene, "components")[0], _records(scene, "trends")[0]
    by_id = {_id(c): c for c in components if _id(c) is not None and counts[_id(c)] == 1}
    comps = [_assess_component(c, by_id) for c in components]
    trends = []
    for t in all_trends:
        b = tr.branch(t.get("path", f"{t.get('component')}: {t.get('variable')} continues"),
                      t.get("energy_base"), t.get("precedent"), None if _bad_probability(t) else t.get("probability"),
                      t.get("probability_by"), t.get("depends_on"))
        trends.append({**b, "component": t.get("component"), "variable": t.get("variable"),
                       "rate": nu.given(t["rate"]) if t.get("rate") is not None else VOID})
    op = operator_read(scene)
    problems = validate_scene(scene) + (sh.records(requirements, "requirements", "id")[1] if requirements is not None else [])
    scene = scene if isinstance(scene, dict) else {}
    return {"scene": scene.get("scene", VOID), "source": scene.get("source", VOID),
            "environment": scene.get("environment", VOID), "problems": problems,
            "OPERATOR_READ": op["block"], "incomplete_axes": op["incomplete_axes"],
            "components": comps, "trajectories": trends,
            "mandate_suggestions": mandate_overlay(all_trends, [] if requirements is None else requirements),
            "kind": "ASSESSMENT", "note": "measurements and couplings only; no verdict, no pass/fail"}


def gate_scene() -> dict:
    """Worked case: a farm gate. Her stated observations are tagged OBSERVED (voice); the rest is ILLUSTRATIVE."""
    her = "owner, voice 2026-12-19 15:21-15:24 UTC"
    return {
        "scene": "farm gate, two posts, one swinging leaf",
        "source": {"channel": "voice", "extractor": "human (owner's spoken account); no video processed"},
        "environment": {"exposure": "outdoors, weathering (her word)", "climate": VOID, "soil": VOID},
        "components": [
            {"id": "leaf", "kind": "gate_leaf", "material": "metal (her word)",
             "purpose": "block entrance or exit (her words)", "age_years": 5,
             "attached_to": ["hinge"],
             "observed": [{"what": "gravity on the leaf (named as a force)", "load": "gravity (self weight)",
                          "channel": "voice", "source": her},
                          {"what": "tensile strength of the metals (named as a factor)", "channel": "voice",
                           "source": her}]},
            {"id": "hinge", "kind": "hinge", "purpose": "hold the leaf to the hinge post and let it swing",
             "attached_to": ["hinge_post"], "observed": []},
            {"id": "clasp", "kind": "clasp", "purpose": "hold the leaf closed to the latch post",
             "attached_to": ["latch_post"],
             "observed": [{"what": "corrosion (weathering) named for the clasps holding gates to the poles",
                           "load": "corrosion (weathering)",
                           "channel": "voice", "source": her}]},
            {"id": "hinge_post", "kind": "post", "purpose": "carry the leaf's weight and moment",
             "attached_to": ["soil"], "observed": [
                 {"what": "soil differentiation along the gateposts", "value": VOID, "channel": "voice", "source": her}]},
            {"id": "latch_post", "kind": "post", "purpose": "give the clasp a fixed point", "attached_to": ["soil"],
             "observed": [{"what": "soil differentiation along the gateposts", "value": VOID, "channel": "voice",
                           "source": her}]},
            {"id": "soil", "kind": "soil", "purpose": "bear and fix the posts", "observed": []},
        ],
        "trends": [
            {"component": "leaf", "variable": "slope mismatch (gate vs its set line)", "rate": None,
             "path": "slope mismatch grows as the posts settle unevenly",
             "energy_base": "gravity and the leaf's moment on the hinge post, over soil that differs along the posts",
             "precedent": None, "probability": None,
             "depends_on": ["soil differs along the posts (observed)", "moisture and frost cycles (VOID)"]},
        ],
    }


def gate_requirements() -> List[dict]:
    """ILLUSTRATIVE requirement, not a real mandate: the leaf must latch closed for containment."""
    return [{"id": "REQ-ILLUSTRATIVE-1", "text": "gate latches closed without force (illustrative)",
             "variable": "slope mismatch (gate vs its set line)", "limit": None, "unit": "degrees", "current": None}]


if __name__ == "__main__":
    if len(sys.argv) > 1:
        with open(sys.argv[1]) as fh:
            print(json.dumps(scan(json.load(fh)), indent=1, default=str))
    else:
        print(json.dumps(scan(gate_scene(), gate_requirements()), indent=1, default=str))
