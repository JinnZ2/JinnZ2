#!/usr/bin/env python3
"""absence_check.py - who could not have written this? (owner request, voice call 2026-12-19).
Python 3 stdlib only; no network; runs on a phone.
written by: Claude (claude-opus-5-5) · absence check · 2026-12-19 · co-authored, CC0

Before an AI leans on a claim, it asks which people the claim's sources could never have heard from: the channel
each source came through (a journal, an online survey, a sensor network, an archive) filters out whole groups of
writers. A group every source filters out is UNMEASURED. That is a gap in the instrument, not evidence that the
thing is absent in that group. The check reports, per group:

  MEASURED     a source says it reached the group (includes: [...])
  REACHABLE    at least one source's channel does not filter the group out (it could have been heard; the source
               does not say it was)
  UNMEASURED   every source's channel filters the group out: nobody in it could have written into this record
  VOID         a source's channel is unknown, so the group cannot be placed

and, per claim:

  CLEAR                    no group inside the claim's scope is UNMEASURED or VOID
  UNMEASURED_GAPS          groups inside the scope are UNMEASURED (named, with the channel requirement that cut them)
  NEGATIVE_ON_UNMEASURED   the claim's own words say "no evidence / rare / never reported / anecdotal" while groups
                           inside its scope are UNMEASURED: absence of a reading was read as a reading of absence
  INCOMPLETE               a source's channel is unknown (CHANNEL_VOID), a channel names a requirement this check
                           does not know (REQUIREMENT_UNKNOWN) and that leaves a group in scope unplaced (VOID),
                           or the scope names a group it does not know
                           (SCOPE_GROUP_UNKNOWN); never reported as CLEAR. A gap finding still outranks it.

Scope: the claim names the groups it covers (scope_groups) or says "general" (every group). A claim with no scope
is SCOPE_VOID: every unmeasured group is listed as "unmeasured if in scope".

The groups and the channel filters below are a starter set, PROPOSED (basis: the four groups named on the call,
rural workers, oral traditions, tail-case operators, people without time to publish; the rest DERIVED by Claude
from the channel a source kind needs). A record can add groups (extra_groups) and filters (extra_requirements)
without editing this file. A source that carries only some writers (a spec sheet carries the maker's test, no
user's account) says so with carries_only: [groups]; every other group is cut by "carries_only", and an includes
entry for a group the source's carries_only cuts is a contradiction (INCLUDES_CONTRADICTS_CARRIES_ONLY), not a
measurement. It reads channels, not truth: REACHABLE does not mean anyone in the group was heard.

Fixes 2026-12-21 (Claude, from the WO-REASONCHECK1 Gemini review, PR 1008, breaks B1-B4): unknown requirements and
unknown scope groups no longer fail open (B1, B2); includes cannot override carries_only (B3); more absence wording
(B4).
Fixes 2026-12-30 (Claude, from GPT's review of PR 1019, break 1): plain absence wording is read too ("none failed",
"the count was zero", "never seen"); "not rare", "not zero" and a measured 0.4 are not absence wording. It is still a
word list: a claim can deny something in words it does not hold, so UNMEASURED_GAPS without the stronger verdict does
not show that the claim is free of absence wording.

usage:
  python3 absence_check.py CLAIM.json [--json]        one claim record, or {"claims": [...]}
  python3 absence_check.py --groups                    print the groups and the channel filters
exit: 0 CLEAR / 1 UNMEASURED_GAPS or NEGATIVE_ON_UNMEASURED / 3 INCOMPLETE / 2 usage
"""
import argparse
import json
import re
import sys

# writer groups: id -> description. PROPOSED starter set.
GROUPS = {
    "rural_workers": "rural and field workers: poor reception, no desk, far from the people who write things down",
    "oral_traditions": "knowledge held and passed on by speaking and doing, not in writing",
    "tail_case_operators": "operators at the edge of the distribution: extreme cold, long hours, rare conditions",
    "no_time_to_publish": "people whose work leaves no paid time to write it up or submit it",
    "non_english": "knowledge held in a language other than English",
    "uncredentialed": "practitioners without the degree, title or affiliation the channel asks for",
    "mobile_workers": "no fixed address or fixed schedule: drivers, seasonal and travelling crews",
    "offline": "no steady internet connection",
    "informal_exchange": "work and trade outside formal registration (barter, shared labour, unpaid repair)",
    "unsensed_places": "places with no instrument on them (the cold pocket, not the airport station)",
    "unfunded_questions": "questions no funder pays to ask, so nobody is paid to write the answer",
}

# channel requirement -> groups it filters out, and why. PROPOSED.
REQUIREMENTS = {
    "publication_time": (["no_time_to_publish", "rural_workers", "tail_case_operators"],
                         "writing up and submitting takes paid time"),
    "institution": (["uncredentialed"], "the channel takes submissions through an institution"),
    "credential": (["uncredentialed"], "the channel asks for a degree, licence or title"),
    "written_text": (["oral_traditions"], "only what was written down enters"),
    "english": (["non_english"], "only English-language text is read or indexed"),
    "archive_survival": (["oral_traditions", "informal_exchange"], "only records that were kept and filed survive"),
    "funding": (["unfunded_questions"], "a study exists only where someone paid for it"),
    "internet": (["offline", "rural_workers"], "answering or posting needs a working connection"),
    "fixed_schedule": (["mobile_workers", "tail_case_operators"], "answering needs a set time at a set place"),
    "fixed_address": (["mobile_workers"], "the sample is drawn from addresses"),
    "formal_registration": (["informal_exchange"], "only registered work, sales or workers are counted"),
    "reachable_by_reporter": (["rural_workers"], "a reporter has to be near enough to hear it"),
    "instrument_placement": (["unsensed_places"], "a reading exists only where an instrument was set"),
}

# source kind -> default channel requirements, used only when a source gives no "channel". PROPOSED, DERIVED.
KIND_DEFAULTS = {
    "peer_reviewed_paper": ["publication_time", "institution", "written_text", "english", "archive_survival",
                            "funding"],
    "preprint": ["publication_time", "written_text", "english", "internet"],
    "online_survey": ["internet", "written_text", "fixed_schedule"],
    "phone_survey": ["fixed_schedule", "fixed_address"],
    "government_statistic": ["formal_registration", "fixed_address", "archive_survival"],
    "news_report": ["reachable_by_reporter", "written_text"],
    "forum_post": ["internet", "written_text"],
    "social_media": ["internet", "written_text"],
    "sensor_record": ["instrument_placement"],
    "vendor_spec": ["institution", "written_text"],
    "court_record": ["formal_registration", "archive_survival", "written_text"],
    "oral_account": [],
    "field_observation": [],
}

# source kind -> the only writer groups it can carry ("carries_only"); every other group is cut. A vendor's spec
# sheet carries the maker's own test, no user's account. PROPOSED.
KIND_CARRIES_ONLY = {
    "vendor_spec": [],
}

# events and harms a claim can say there were none of. PROPOSED starter list.
_EVENTS = (r"(?:failures?|faults?|breaks?|breakdowns?|deaths?|fatalit(?:y|ies)|injur(?:y|ies)|accidents?|incidents?|"
           r"crashes|crash|errors?|losses|loss|problems?|complaints?|harms?|effects?|signs?|instances?|events?)")
# "not rare" and "isn't uncommon" say the opposite, so a word right after a "not" is not read as absence.
ABSENCE_WORDS = re.compile(
    r"(?<!\bnot )(?<!n't )(?<!\bnon-)(?<!\d[.,])(?<!\w)"
    r"(none(?! (?:other than|the less|too)\b)|(?:no one|nobody) (?:was|were|is|has|had|got|died|reported|saw)|"
    r"(?:is|was|were|are|remain(?:s|ed)?|stay(?:s|ed)?|at|of) (?:at )?(?:zero|0)(?![\w%-]|[.,]\d| ?(?:degrees?|°|[CFK]\b))|"
    r"(?:no|zero|0) (?:[a-z]+ )?" + _EVENTS + r"|"
    r"never (?:yet )?(?:been )?(?:seen|observed|found|detected|recorded|documented|measured|failed|fails|happened|"
    r"happens|occurred|occurs)|no evidence|(?:little|limited|scant|sparse|insufficient|weak) evidence|not supported|"
    r"no (?:studies|data|reports?) (?:show|find|support)|no record of|"
    r"(?:no|zero|few) (?:known )?(?:reports?|cases?|studies|records?|accounts?)|not documented|undocumented|"
    r"never reported|not reported|does not occur|rarely|rare|"
    r"seldom|uncommon|unproven|anecdotal|has not been observed|not observed|not found|not detected|"
    r"virtually absent|largely absent|absent|non-?existent)\b", re.I)


def _tables(rec):
    groups = dict(GROUPS)
    groups.update(rec.get("extra_groups") or {})
    reqs = {k: (list(v[0]), v[1]) for k, v in REQUIREMENTS.items()}
    for k, v in (rec.get("extra_requirements") or {}).items():
        reqs[k] = (list(v.get("excludes", [])), v.get("why", "VOID"))
    return groups, reqs


def source_channel(src):
    """-> (requirements, how) ; how = STATED / DEFAULT(kind) / VOID"""
    if isinstance(src.get("channel"), list):
        return list(src["channel"]), "STATED"
    kind = src.get("kind")
    if kind in KIND_DEFAULTS:
        return list(KIND_DEFAULTS[kind]), f"DEFAULT({kind})"
    return None, "VOID"


def check_claim(rec):
    groups, reqs = _tables(rec)
    flags = []
    sources = rec.get("sources") or []
    if not sources:
        flags.append("NO_SOURCES")
    per_source = []
    unknown_reqs = set()
    for s in sources:
        sid = s.get("id", "?")
        chan, how = source_channel(s)
        cut = {}
        unknown_here = []
        if chan is None:
            flags.append(f"CHANNEL_VOID:{sid}")
        else:
            for r in chan:
                if r not in reqs:
                    unknown_reqs.add(r)
                    unknown_here.append(r)
                    continue
                for g in reqs[r][0]:
                    cut.setdefault(g, []).append(r)
        only = s.get("carries_only", KIND_CARRIES_ONLY.get(s.get("kind")))
        if isinstance(only, list) and chan is not None:
            for g in groups:
                if g not in only:
                    cut.setdefault(g, []).append("carries_only")
        includes = []
        for g in s.get("includes") or []:
            if g not in groups:
                flags.append(f"INCLUDES_GROUP_UNKNOWN:{sid}:{g}")
            elif "carries_only" in cut.get(g, []):
                # B3: the source's own kind (or its stated carries_only) says it cannot carry this group
                flags.append(f"INCLUDES_CONTRADICTS_CARRIES_ONLY:{sid}:{g}")
            else:
                includes.append(g)
        per_source.append({"id": sid, "kind": s.get("kind", "VOID"), "channel": chan,
                           "channel_how": how, "cuts": cut, "includes": includes,
                           "unknown_requirements": unknown_here})
    for r in sorted(unknown_reqs):
        flags.append(f"REQUIREMENT_UNKNOWN:{r}")

    any_void = any(p["channel"] is None for p in per_source)
    status = {}
    for g in groups:
        measured_by = [p["id"] for p in per_source if g in p["includes"]]
        if measured_by:
            status[g] = {"status": "MEASURED", "by": measured_by}
            continue
        # B1: a source with an unknown requirement cannot vouch that a group was left open
        open_by = [p["id"] for p in per_source if p["channel"] is not None and not p["unknown_requirements"]
                   and g not in p["cuts"]]
        partial = [p["id"] for p in per_source if p["unknown_requirements"] and g not in p["cuts"]]
        if open_by:
            status[g] = {"status": "REACHABLE", "by": open_by}
        elif any_void or not per_source or partial:
            status[g] = {"status": "VOID", "by": [], "unknown_by": partial}
        else:
            why = sorted({r for p in per_source for r in p["cuts"].get(g, [])})
            status[g] = {"status": "UNMEASURED", "cut_by": why}

    scope_unknown = False
    scope = rec.get("scope_groups")
    if scope == "general" or rec.get("scope") == "general":
        in_scope = list(groups)
    elif isinstance(scope, list):
        in_scope = [g for g in scope]
        for g in in_scope:
            if g not in groups:
                flags.append(f"SCOPE_GROUP_UNKNOWN:{g}")
                scope_unknown = True  # B2: a typo must not drop the group from the check silently
    else:
        in_scope = None
        flags.append("SCOPE_VOID")

    unmeasured = [g for g, v in status.items() if v["status"] == "UNMEASURED"]
    gaps = [g for g in unmeasured if in_scope is None or g in in_scope]
    words = sorted({m.group(0).lower() for m in ABSENCE_WORDS.finditer(rec.get("claim", ""))})

    if any_void or not sources:
        verdict = "INCOMPLETE"
    elif gaps and words:
        verdict = "NEGATIVE_ON_UNMEASURED"
    elif gaps:
        verdict = "UNMEASURED_GAPS"
    elif scope_unknown or any(v["status"] == "VOID" for g, v in status.items()
                                              if in_scope is None or g in in_scope):
        verdict = "INCOMPLETE"
    else:
        verdict = "CLEAR"

    rewrite = None
    if gaps and words:
        rewrite = ("unmeasured in: " + ", ".join(gaps) +
                   " (the sources' channels could not carry their accounts); the absence wording ("
                   + ", ".join(words) + ") holds at most for the groups the sources reached")
    return {"claim_id": rec.get("claim_id", "VOID"), "claim": rec.get("claim", "VOID"), "verdict": verdict,
            "scope": in_scope if in_scope is not None else "VOID", "gaps_in_scope": gaps,
            "unmeasured_if_in_scope": unmeasured if in_scope is None else [],
            "absence_words": words, "rewrite": rewrite, "groups": status, "sources": per_source,
            "flags": flags}


EXIT = {"CLEAR": 0, "UNMEASURED_GAPS": 1, "NEGATIVE_ON_UNMEASURED": 1, "INCOMPLETE": 3}


def exit_code(results):
    """a finding (1) outranks an incomplete read (3): findings are never hidden behind a gap"""
    codes = {EXIT[r["verdict"]] for r in results}
    if not results:
        return 2
    return 1 if 1 in codes else (3 if 3 in codes else 0)


def render(res):
    out = [f"ABSENCE CHECK {res['claim_id']}: {res['verdict']}", f"  claim: {res['claim']}"]
    for p in res["sources"]:
        chan = ", ".join(p["channel"]) if p["channel"] is not None else "VOID"
        out.append(f"  source {p['id']} ({p['kind']}) channel [{p['channel_how']}]: {chan}")
    groups = res["groups"]
    for g, v in groups.items():
        if v["status"] == "UNMEASURED":
            where = "IN SCOPE" if g in res["gaps_in_scope"] else (
                "if in scope" if g in res["unmeasured_if_in_scope"] else "out of scope")
            out.append(f"  UNMEASURED  {g} ({where}) - cut by: {', '.join(v['cut_by'])}")
    for g, v in groups.items():
        if v["status"] == "MEASURED":
            out.append(f"  MEASURED    {g} - by {', '.join(v['by'])}")
    void = [g for g, v in groups.items() if v["status"] == "VOID"]
    if void:
        out.append(f"  VOID        {', '.join(void)} (a source channel or one of its requirements is unknown)")
    if res["absence_words"]:
        out.append(f"  absence wording: {', '.join(res['absence_words'])}")
    if res["rewrite"]:
        out.append(f"  read instead: {res['rewrite']}")
    if res["flags"]:
        out.append(f"  flags: {', '.join(res['flags'])}")
    out.append("  REACHABLE means the channel did not filter the group out, not that anyone in it was heard.")
    return "\n".join(out)


def load_claims(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    return data["claims"] if isinstance(data, dict) and "claims" in data else (
        data if isinstance(data, list) else [data])


def main(argv=None):
    ap = argparse.ArgumentParser(description="who could not have written this claim's sources")
    ap.add_argument("claim", nargs="?")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--groups", action="store_true")
    a = ap.parse_args(argv)
    if a.groups:
        for g, d in GROUPS.items():
            print(f"{g:20s} {d}")
        print()
        for r, (gs, why) in REQUIREMENTS.items():
            print(f"{r:22s} cuts {', '.join(gs)}  ({why})")
        return 0
    if not a.claim:
        ap.print_usage(sys.stderr)
        return 2
    try:
        claims = load_claims(a.claim)
    except (OSError, ValueError) as e:
        print(f"cannot read {a.claim}: {e}", file=sys.stderr)
        return 2
    results = [check_claim(c) for c in claims]
    if a.json:
        print(json.dumps(results, indent=2))
    else:
        print("\n\n".join(render(r) for r in results))
    return exit_code(results)


if __name__ == "__main__":
    sys.exit(main())
