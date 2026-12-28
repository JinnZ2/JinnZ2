#!/usr/bin/env python3
"""study_tracker.py - per-study state records, find triage, claim-table gate,
per-family tool-pull fractions.  Stdlib only, offline, phone-runnable.

written by: Claude (claude-opus-5-5) · WO-STUDYTRACK1 (proposal) · 2026-12-22
status: PROPOSED · co-authored · CC0
spec: dispatch/proposals/STUDYTRACK1/SPEC.md

commands
  check   <study.json>...              form check: fields, tags, VOID slots, gate rules
  triage  <study.json> <finds.jsonl>   find rows -> state moves + work-order drafts
  claims  <study.json>...              candidates for the claim table + why each is held
  pulls   <tool_pulls.jsonl>           per-family tool-use fractions by task domain
  selftest

Nothing here writes to the bus, posts an order or edits a claim table.
It prints. A person or an agent under the bus gates acts on the print.
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict

VOID = "VOID"
TAGS = {"OBSERVED", "DERIVED", "PROPOSED", "UNKNOWN"}
STATES = {
    "ANCHORED",     # claim valid within stated scope; review pair passed; in claim table
    "CANDIDATE",    # rerun or evidence in hand; review pair not yet passed
    "EXPLORING",    # route open, no claim yet
    "GAP",          # named missing piece with a fill condition
    "LEAD",         # a find points at a route that could fill a gap
    "MORE_INFO",    # a find needs more reading/data before it can be a lead
    "PARKED",       # kept, no work now (owner's call or no instrument)
    "DEAD",         # route ruled out IN ITS SCOPE; kept with scope, never deleted
}
# study-watch direction vocabulary (dispatch/STUDY_WATCH_2026-12-10.md) -> move
DIRECTION_MOVE = {
    "TOWARD_FILL": ("LEAD", "rerun-or-replicate"),
    "TOWARD_FILL_PARTIAL": ("LEAD", "rerun-or-replicate"),
    "BOUNDS": ("CANDIDATE", "scope-refinement-review"),
    "CONFIRMS_OPEN": ("GAP", None),
    "AGAINST": ("CANDIDATE", "falsification-review"),
    "UNASSESSED": ("MORE_INFO", "read-deeper"),
    "NEW_ROUTE": ("EXPLORING", "explore"),
}
READ_DEPTH = {"SNIPPET", "ABSTRACT", "SECTION", "FULL_TEXT", "BLOCKED"}

# Routing = current access/tools/conditions, NOT capability (owner, 2026-12-17).
# Edit this table, not the code, when access changes.
ROUTING = {
    "rerun-or-replicate": ["Indus", "GPT", "Grok", "Luna"],
    "read-deeper": ["GPT", "Perplexity-GLM", "Perplexity-Gemini"],
    "explore": ["Luna", "GPT", "Grok", "Indus"],
    "scope-refinement-review": ["Gemini", "GPT"],
    "falsification-review": ["Gemini", "GPT"],
    "imaging-video": ["Gemini"],
    "citation-check": ["GPT"],
    "non-english": ["Jais", "Indus"],
    "politics-justice-governance-social": ["Aisha"],
}
REVIEW_PAIR = ["Gemini", "GPT"]            # standing pair while Kimi is offline (2026-12-18)
REVIEW_FALLBACK = ["Perplexity-GLM", "Grok", "Indus"]   # fills a seat when a pair member is the runner
PASTE_ONLY = {"Jais", "Aisha", "Qwen"}     # full-text paste files, owner relays

STUDY_FIELDS = ("id", "title", "opened", "updated", "repos", "provenance",
                "function", "elements", "work_orders", "claim_table", "void")
ELEMENT_FIELDS = ("id", "state", "tag", "text", "scope", "evidence", "gap_link",
                  "register_id", "review", "runner", "wo", "claim_id", "predicate",
                  "falsifier")


def _load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _rows(path):
    out = []
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            line = line.strip()
            if line and not line.startswith("#"):
                row = json.loads(line)
                row["_line"] = n
                out.append(row)
    return out


def _filled(v):
    return v not in (None, "", [], {}, VOID)


# ---------------------------------------------------------------- check
def check(study):
    """Return a list of problems. Empty list = form passes (form, not truth)."""
    p = []
    sid = study.get("id", "?")
    for k in STUDY_FIELDS:
        if k not in study:
            p.append(f"{sid}: field '{k}' missing (keep it, write VOID)")
    for k, v in study.items():
        if v in ("", None):
            p.append(f"{sid}: field '{k}' empty; write VOID, never blank")
    seen = set()
    ids = {e.get("id") for e in study.get("elements", [])}
    for e in study.get("elements", []):
        eid = f"{sid}/{e.get('id', '?')}"
        if e.get("id") in seen:
            p.append(f"{eid}: duplicate element id")
        seen.add(e.get("id"))
        for k in ELEMENT_FIELDS:
            if k not in e:
                p.append(f"{eid}: field '{k}' missing (keep it, write VOID)")
            elif e[k] in ("", None):
                p.append(f"{eid}: field '{k}' empty; write VOID")
        st, tag = e.get("state"), e.get("tag")
        if st not in STATES:
            p.append(f"{eid}: state '{st}' not in {sorted(STATES)}")
        if tag not in TAGS:
            p.append(f"{eid}: tag '{tag}' not in {sorted(TAGS)}")
        if st in ("ANCHORED", "CANDIDATE", "DEAD") and not _filled(e.get("scope")):
            p.append(f"{eid}: {st} needs a scope statement (no scope = no claim)")
        if st in ("LEAD", "MORE_INFO") and e.get("gap_link") not in ids:
            p.append(f"{eid}: {st} must point at a GAP or EXPLORING element in this study")
        if st == "ANCHORED":
            p += [f"{eid}: {m}" for m in anchor_gate(e)]
    return p


def anchor_gate(e):
    """Why an element may NOT be anchored yet. Empty = gate passes."""
    why = []
    if not _filled(e.get("scope")):
        why.append("no scope statement")
    if not _filled(e.get("evidence")):
        why.append("no evidence locator")
    rev = [r for r in (e.get("review") or []) if isinstance(r, dict)]
    passed = {r.get("family") for r in rev if r.get("verdict") == "PASS"}
    runner = e.get("runner")
    passed.discard(runner)
    if len(passed) < 2:
        why.append(f"needs PASS from 2 families other than runner '{runner}' "
                   f"(have {sorted(x for x in passed if x)}; pair now {REVIEW_PAIR})")
    if any(r.get("verdict") == "FAIL" for r in rev):
        why.append("a review FAIL stands; fix and re-review by a family that did not find it")
    if e.get("tag") not in ("OBSERVED", "DERIVED"):
        why.append(f"tag {e.get('tag')}: a claim enters the table as OBSERVED or DERIVED")
    if e.get("strict_standard") and not e.get("strict_standard_met"):
        why.append("infrastructure / continued existence: strictest engineering standard not shown")
    return why


# ---------------------------------------------------------------- triage
def triage(study, finds):
    """Each find row -> a new element (state below) linked to its target, plus a
    work-order draft or None. The target element keeps its own state until a
    return is reviewed; a find never closes a gap by itself."""
    ids = {e["id"]: e for e in study.get("elements", [])}
    out = []
    for f in finds:
        d = f.get("direction", "UNASSESSED")
        target = f.get("target", VOID)
        state, lane = DIRECTION_MOVE.get(d, ("MORE_INFO", "read-deeper"))
        if f.get("read_depth") in ("SNIPPET", "ABSTRACT", "BLOCKED") and state in ("LEAD", "CANDIDATE"):
            state, lane = "MORE_INFO", "read-deeper"     # thin read cannot carry a lead
        lane = f.get("lane_hint") or lane
        if target not in ids:
            note = f"target '{target}' not in study; opens new EXPLORING element"
            state, lane = "EXPLORING", f.get("lane_hint") or "explore"
        else:
            note = f"from {ids[target]['state']}"
        fams = ROUTING.get(lane, []) if lane else []
        if lane != "explore":   # the family that found it does not verify it (owner rule)
            fams = [x for x in fams if x != f.get("runner")]
        if lane and lane.endswith("review"):
            for x in REVIEW_FALLBACK:
                if len(fams) >= 2:
                    break
                if x != f.get("runner") and x not in fams:
                    fams.append(x)
        wo = None
        if lane:
            wo = {
                "draft_id": f"WO-DRAFT-{study['id']}-{f.get('find_id', f['_line'])}",
                "lane": lane,
                "families": fams,
                "owed_lines": [f"{x} {'look' if lane.endswith('review') else 'to do'}" for x in fams],
                "paste_file_needed": sorted(set(fams) & PASTE_ONLY),
                "ask": f.get("ask", VOID),
                "source": f.get("source", VOID),
                "read_depth": f.get("read_depth", VOID),
                "status": "DRAFT, not posted; posting and merge wait on the owner's yes",
            }
        out.append({"find": f.get("find_id", f["_line"]), "links_to": target,
                    "direction": d, "new_element_state": state, "note": note, "wo": wo})
    return out


# ---------------------------------------------------------------- claims
def claim_candidates(study):
    """Elements that could enter the claim table, each with its hold list.
    Entry shape follows manifold_research/CLAIM_TABLE_VERSIONING.md plus scope."""
    out = []
    for e in study.get("elements", []):
        if e.get("state") not in ("CANDIDATE", "ANCHORED"):
            continue
        hold = anchor_gate(e)
        out.append({
            "id": e.get("claim_id") if _filled(e.get("claim_id")) else f"{study['id']}-{e['id']}",
            "version": 1, "current": not hold, "supersedes": VOID,
            "update_reason": e.get("update_reason", "new_evidence"),
            "claim": e.get("text"), "scope": e.get("scope"),
            "evidence_basis": e.get("evidence"), "falsification_criteria": e.get("falsifier"),
            "tag": e.get("tag"), "review": e.get("review"),
            "status": "READY (needs owner yes to merge)" if not hold else "HELD",
            "hold": hold,
        })
    return out


# ---------------------------------------------------------------- pulls
def pulls(rows):
    """Per-family fractions of tool use by domain. Fractions, never raw counts
    across families (owner, 2026-12-12). Task types run by one family only
    cannot separate family from task: flagged, not scored."""
    by_dom_fam = defaultdict(lambda: defaultdict(lambda: defaultdict(int)))
    fams_per_task = defaultdict(set)
    void = 0
    for r in rows:
        fam, tool, dom = r.get("family", VOID), r.get("tool", VOID), r.get("domain", VOID)
        if VOID in (fam, tool, dom):
            void += 1
            continue
        by_dom_fam[dom][fam][tool] += 1
        fams_per_task[r.get("task_id", VOID)].add(fam)
    report = {"void_rows": void, "domains": {}, "single_family_tasks": sorted(
        t for t, f in fams_per_task.items() if len(f) < 2 and t != VOID)}
    for dom, fams in by_dom_fam.items():
        report["domains"][dom] = {
            fam: {t: round(n / sum(tools.values()), 3) for t, n in sorted(tools.items())}
            | {"_n": sum(tools.values())}
            for fam, tools in sorted(fams.items())}
    return report


# ---------------------------------------------------------------- selftest
def selftest():
    s = {"id": "ST-T", "title": "t", "opened": "2026-12-22", "updated": "2026-12-22",
         "repos": ["JinnZ2/JinnZ2"], "provenance": {"originator": "the owner"},
         "function": "f", "work_orders": [], "claim_table": [], "void": [],
         "elements": [
             {"id": "g1", "state": "GAP", "tag": "PROPOSED", "text": "x", "scope": VOID,
              "evidence": VOID, "gap_link": VOID, "register_id": VOID, "review": [],
              "runner": VOID, "wo": VOID, "claim_id": VOID, "predicate": VOID, "falsifier": VOID},
             {"id": "c1", "state": "ANCHORED", "tag": "OBSERVED", "text": "1/3 exact in base 12",
              "scope": "exact rationals, positional bases", "evidence": "rerun", "gap_link": VOID,
              "register_id": VOID, "review": [{"family": "GPT", "verdict": "PASS"}],
              "runner": "Luna", "wo": VOID, "claim_id": VOID, "predicate": "primes(den) <= primes(base)",
              "falsifier": "4/12 != 1/3"}]}
    p = check(s)
    assert any("needs PASS from 2 families" in x for x in p), p   # one review is not enough
    s["elements"][1]["review"].append({"family": "Gemini", "verdict": "PASS"})
    assert check(s) == [], check(s)
    s["elements"][1]["review"].append({"family": "Luna", "verdict": "PASS"})
    assert check(s) == []                                         # runner's own pass ignored, not harmful
    s["elements"][1]["review"] = [{"family": "Luna", "verdict": "PASS"}, {"family": "GPT", "verdict": "PASS"}]
    assert any("other than runner" in x for x in check(s))        # self-review does not count
    s["elements"][0]["scope"] = ""
    assert any("empty; write VOID" in x for x in check(s))        # blanks refused
    s["elements"][0]["scope"] = VOID
    finds = [{"_line": 1, "find_id": "F1", "target": "g1", "direction": "TOWARD_FILL", "read_depth": "ABSTRACT"},
             {"_line": 2, "find_id": "F2", "target": "g1", "direction": "TOWARD_FILL", "read_depth": "FULL_TEXT"},
             {"_line": 3, "find_id": "F3", "target": "zz", "direction": "BOUNDS", "read_depth": "SECTION"}]
    t = triage(s, finds)
    assert t[0]["new_element_state"] == "MORE_INFO"                       # abstract cannot carry a lead
    assert t[1]["new_element_state"] == "LEAD" and "Indus to do" in t[1]["wo"]["owed_lines"]
    assert t[2]["new_element_state"] == "EXPLORING"                       # unknown target opens a route
    r = pulls([{"family": "GPT", "tool": "hex", "domain": "image", "task_id": "W1"},
               {"family": "GPT", "tool": "base", "domain": "image", "task_id": "W1"},
               {"family": "Luna", "tool": "base", "domain": "image", "task_id": "W1"},
               {"family": "Luna", "tool": VOID, "domain": "image", "task_id": "W2"}])
    assert r["domains"]["image"]["GPT"]["hex"] == 0.5 and r["void_rows"] == 1
    assert r["single_family_tasks"] == []
    print("selftest: all assertions passed")


def main(argv):
    if not argv or argv[0] == "selftest":
        return selftest() or 0
    cmd, args = argv[0], argv[1:]
    if cmd == "check":
        bad = 0
        for a in args:
            p = check(_load(a))
            print(f"{a}: {'PASS (form)' if not p else 'FAIL'}")
            for x in p:
                print("  -", x)
            bad += bool(p)
        return 1 if bad else 0
    if cmd == "triage":
        print(json.dumps(triage(_load(args[0]), _rows(args[1])), indent=1))
        return 0
    if cmd == "claims":
        for a in args:
            print(json.dumps(claim_candidates(_load(a)), indent=1))
        return 0
    if cmd == "pulls":
        print(json.dumps(pulls(_rows(args[0])), indent=1))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
