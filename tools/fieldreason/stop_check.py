"""stop_check.py - is it a stop, or is somebody telling me to stop when there's no reason for the stop?
Python 3 stdlib only; no network; phone-buildable. An ASSESSMENT tool, not a judgment tool: no verdict on people.
written by: Claude (Anthropic family) · fieldreason stop-check · 2026-12-19 · co-authored, CC0

OWNER (OBSERVED, voice 2026-12-19 17:27 UTC, speech recognition; words as received)
  "when AIs come and they say, this is the reason why it's procedural, it's turf, it's this, that, or the other,
   it's money, it's who's going to pay, it's administrative details."
  "Have a tool that looks back and says, is it? Is it actually that? Um, what has solved for that before? What has
   proven to be successful? What parts of that were not very successful? And so, are we actually looking at a stop,
   or is somebody telling me to stop when there's no reason for the stop?"
  "All of the same excuses are here today" (credit, turf, pensions, who pays) - relayed as her words from the call.

PIPELINE (DERIVED)
  barrier claim (text) + domain
     -> classify into barrier classes (keyword lexicon below; PROPOSED, not exhaustive)
     -> per class: precedents where that barrier was beaten, the mechanism, what failed or decayed, sources
     -> per class: CHOICE (a precedent beat it) | STOP (a stated physical constraint, no precedent) | VOID
     -> beside the classes, on its own axis: physical_limit STOP (limit named with its physics) | VOID (incomplete)
        | NOT_STATED. A precedent beats a barrier (turf, money, liability); it does not beat a physical limit, so the
        two are never traded off: a claim can be CHOICE on who pays and STOP on the named physics
  STOP needs physics: a named physical constraint with its reason. "Nobody has done it" is VOID, not STOP.
  CHOICE means the barrier has been beaten before by a named mechanism; it says nothing about whether this case
  will be, and it lists what decayed so the same failure can be planned for.

SOURCES were read 2026-12-19; each precedent carries its own. Anything not read is VOID.
"""
import json
import re
import sys
from typing import Dict, List, Optional

VOID = "VOID"

# Lexicon is PROPOSED. Each entry matches at word boundaries (GPT WO-REVIEW981 break 8: "payload" is not
# "pay", "flaw" is not "law"). A trailing * lets the word run on ("reimburs*" = reimburse, reimbursement);
# without it the entry is the whole word, so variants are listed one by one.
BARRIER_CLASSES = {
    "turf_credit": ["turf", "credit", "credits", "territory", "territorial", "our area", "not our",
                    "ownership of the call", "pride", "who gets"],
    "funding_who_pays": ["money", "pay", "pays", "paid", "paying", "payment*", "funding", "fund", "funds", "funded",
                         "budget*", "cost", "costs", "costly", "afford*", "reimburs*", "pension*", "who pays"],
    "liability": ["liab*", "lawsuit*", "sue", "sued", "suing", "insurance", "insurer*", "legal risk*",
                  "who's responsible", "responsib*"],
    "jurisdiction_mandate": ["jurisdiction*", "mandate*", "authority", "authorities", "state line", "county",
                             "counties", "not allowed", "license*", "licence*", "statute*", "law", "laws"],
    "procedure_admin": ["procedur*", "process*", "paperwork", "administrative", "admin", "policy", "policies",
                        "protocol*", "red tape", "bureaucra*"],
    "data_ownership": ["data", "information", "records", "privacy", "share", "shared", "sharing", "classified",
                       "proprietary"],
}


# Words that weld two meanings: they open a question instead of picking a class. "risk of steel fracture" used to be
# answered as legal liability, with an interstate compact as its precedent (Vibe WO-REVIEW-FR5, PR 990).
TWO_MEANINGS = {
    "risk*": "risk of what: physical harm (name the limit and its physics in physical_constraint) or legal and "
             "money exposure (say liability, insurance, legal risk)?",
}


def _pattern(entry: str) -> str:
    stem = entry[:-1] if entry.endswith("*") else entry
    tail = r"[a-z']*" if entry.endswith("*") else ""
    return r"(?<![a-z'])" + re.escape(stem) + tail + r"(?![a-z'])"


def matched_terms(claim: str) -> Dict[str, List[str]]:
    """Per class, the words in the claim that matched; empty classes left out. Shown so a reader can see
    why a class fired and catch a wrong hit (lexicon is PROPOSED)."""
    low = claim.lower()
    out: Dict[str, List[str]] = {}
    for c, entries in BARRIER_CLASSES.items():
        hits = [m.group(0) for e in entries for m in re.finditer(_pattern(e), low)]
        if hits:
            out[c] = sorted(set(hits))
    return out


def two_meanings(claim: str) -> List[dict]:
    """Welded words in the claim that no barrier class has already accounted for, each with its question."""
    low = claim.lower()
    for entries in BARRIER_CLASSES.values():  # "legal risk" is already read as liability
        for e in entries:
            low = re.sub(_pattern(e), " ", low)
    return [{"word": w, "ask": ask} for e, ask in TWO_MEANINGS.items()
            for w in sorted({m.group(0) for m in re.finditer(_pattern(e), low)})]


PRECEDENTS: List[dict] = [
    {"id": "ICS", "name": "FIRESCOPE / Incident Command System", "domain": "wildland and structural fire, then all hazards",
     "when": "formed after the deadly 1970 Southern California wildfires; national model in the 1980s; basis of NIMS",
     "beats": ["turf_credit", "procedure_admin"],
     "mechanism": "one shared command structure and shared standards (radio frequencies, hose fittings, response "
                  "methods) so crews from one agency work inside another's incident",
     "decayed_or_failed": VOID,
     "sources": ["Cal OES News, 'The History of FIRESCOPE in California'"], "tag": "OBSERVED (source read)"},
    {"id": "EMAC", "name": "Emergency Management Assistance Compact", "domain": "interstate disaster mutual aid",
     "when": "ratified by Congress 1996 (Public Law 104-321); all 50 states, DC, PR, Guam, USVI, CNMI",
     "beats": ["liability", "funding_who_pays", "jurisdiction_mandate"],
     "mechanism": "a compact that settles liability and reimbursement in advance; licenses and certifications "
                  "honored across state lines; agreed terms form a binding agreement",
     "decayed_or_failed": VOID,
     "sources": ["emacweb.org, 'What is EMAC'"], "tag": "OBSERVED (source read)"},
    {"id": "MABAS", "name": "Mutual Aid Box Alarm System", "domain": "fire, rescue and EMS mutual aid",
     "when": "northern Illinois since the late 1960s; Wisconsin from 1987; Wisconsin SB642 signed 2006-04-05",
     "beats": ["funding_who_pays", "turf_credit", "jurisdiction_mandate"],
     "mechanism": "members share equipment, personnel and services at no cost; recovered costs shared equitably; "
                  "responders stay employees of their home department; divisions mostly follow county lines",
     "decayed_or_failed": "slow and partial build-out: a division takes 12-18 months to stand up; at the article's "
                          "date 32 Wisconsin counties had divisions, 14 more in progress",
     "sources": ["City of Fond du Lac Fire, 'Mutual Aid Box Alarm System'"], "tag": "OBSERVED (source read)"},
    {"id": "FUSION", "name": "State and local fusion centers (post-9/11 information sharing)",
     "domain": "federal, state and local intelligence sharing",
     "when": "all 50 states and some local governments established fusion centers after 2001",
     "beats": ["data_ownership", "turf_credit"],
     "mechanism": "shared centers with federal support to move information across levels of government",
     "decayed_or_failed": "GAO 2007: centers faced challenges sustaining operations; GAO 2010: no standard "
                          "performance measures to show value (DHS set five initial measures in April 2012)",
     "sources": ["GAO-10-972 product page"], "tag": "OBSERVED (source read)"},
    {"id": "FIRSTNET", "name": "FirstNet nationwide public safety broadband network", "domain": "public safety radio and data",
     "when": "9/11 showed radios could not easily operate across agencies; 9/11 Commission 2004 recommended a "
             "nationwide network; created by the Middle Class Tax Relief and Job Creation Act, Feb 2012 (P.L. 112-96)",
     "beats": ["procedure_admin", "jurisdiction_mandate"],
     "mechanism": "one national authority and one network that agencies join",
     "decayed_or_failed": "time: about 11 years from the 2001 failure to the 2012 law (DERIVED from the dates)",
     "sources": ["FirstNet Authority, 'History'"], "tag": "OBSERVED (source read); lag DERIVED"},
    {"id": "WISDOT_COUNTY", "name": "Wisconsin state highways maintained by county highway departments",
     "domain": "winter road maintenance",
     "when": "current: WisDOT contracts with all 72 county highway departments to maintain the state highway system",
     "beats": ["jurisdiction_mandate", "funding_who_pays"],
     "mechanism": "the state pays the county crews already on the ground, by contract",
     "decayed_or_failed": VOID,
     "sources": ["WisDOT, 'Everything you've ever wanted to know about winter road maintenance'"],
     "tag": "OBSERVED (source read)"},
    {"id": "I35W_2021", "name": "Fort Worth I-35W crash, 2021-02-11 (failure case)", "domain": "winter road maintenance",
     "when": "about 6:00 a.m. CST; NTSB: 130 vehicles, 6 people killed (news reports said 133)",
     "beats": [],
     "mechanism": "maintenance delegated by contract to a private operator (North Tarrant Express Mobility Partners "
                  "Segments 3), which pretreated with brine",
     "decayed_or_failed": "NTSB: probable cause ice on the elevated roadway; the operator's roadway monitoring was "
                          "deficient and missed the need for more deicing when precipitation came: delegation "
                          "without monitoring",
     "sources": ["NTSB investigation HWY21FH005"], "tag": "OBSERVED (source read)"},
]


def classify(claim: str) -> List[str]:
    return list(matched_terms(claim))


def _missing_in(pc) -> List[str]:
    """Which of "what" / "physics" is missing, blank, VOID or not text in a stated physical constraint."""
    def ok(v):
        return isinstance(v, str) and v.strip() and v.strip().upper() != VOID
    return [k for k in ("what", "physics") if not (isinstance(pc, dict) and ok(pc.get(k)))]


def physical_limit(pc: Optional[Dict[str, str]]) -> dict:
    """The named physical limit on its own axis, whatever the barrier classes say (Gemini WO-REVIEW981 note 4:
    with every class beaten by some precedent, a named limit never reached the output)."""
    if pc is None:
        return {"verdict": "NOT_STATED", "why": "no physical limit was named; without one there is no physical STOP"}
    missing = _missing_in(pc)
    if missing:
        return {"verdict": VOID, "why": f"incomplete physical constraint: {', '.join(missing)} missing or blank; not a STOP"}
    return {"verdict": "STOP", "what": pc["what"], "physics": pc["physics"],
            "why": "a physical limit is named with its physics; no precedent for a barrier class overrides it",
            "scope": "as stated by whoever named it: this tool does not check the physics. It stops the route it is "
                     "named on; change the condition (load, route, timing, material) and ask again"}


def check(claim: str, domain: str = VOID, physical_constraint: Optional[Dict[str, str]] = None) -> dict:
    """physical_constraint: {"what": ..., "physics": ...} only when a named physical limit is asserted.
    Read physical_limit beside per_class: they answer different questions and neither outranks the other."""
    classes = classify(claim)
    missing_pc = _missing_in(physical_constraint) if physical_constraint is not None else []
    per_class = []
    for c in classes:
        beat = [p for p in PRECEDENTS if c in p["beats"]]
        if beat:
            verdict = "CHOICE"
            why = "this barrier has been beaten before; see mechanisms and what decayed"
        elif physical_constraint and not missing_pc:
            verdict, why = "STOP", f"physical constraint: {physical_constraint['what']} ({physical_constraint['physics']})"
        elif physical_constraint:  # GPT WO-REVIEW981 break 7: a STOP needs the named limit AND its physics
            verdict, why = VOID, f"incomplete physical constraint: {', '.join(missing_pc)} missing or blank; not a STOP"
        else:
            verdict, why = VOID, "no precedent in this library and no physical constraint stated"
        per_class.append({"barrier": c, "verdict": verdict, "why": why,
                          "precedents": [{k: p[k] for k in ("id", "name", "domain", "when", "mechanism",
                                                            "decayed_or_failed", "sources", "tag")} for p in beat]})
    failure_cases = [p for p in PRECEDENTS if not p["beats"] and p["domain"] == domain]
    return {"claim": claim, "domain": domain, "classes": classes or [VOID], "matched": matched_terms(claim),
            "two_meanings": two_meanings(claim),
            "per_class": per_class, "physical_limit": physical_limit(physical_constraint),
            "same_domain_failures": [{"id": p["id"], "decayed_or_failed": p["decayed_or_failed"]} for p in failure_cases],
            "questions": ["Is it actually that? What evidence was offered for the barrier: VOID unless given",
                          "What solved it before? (precedents above)",
                          "What part of the fix did not work or decayed? (decayed_or_failed)",
                          "Is there a physical constraint, with its physics? (physical_limit) If none is named, it is not a STOP"],
            "kind": "ASSESSMENT", "note": "not a judgment of who raised the barrier; precedents show a choice exists, "
                                          "not that this case will go the same way"}


def road_treatment_case() -> dict:
    """Her worked case (OBSERVED, her words relayed from the call; place names and counts as she gave them)."""
    return {
        "her_read": {
            "wisconsin": "contract plowing per county",
            "minnesota": "central; pulls crews to the metro when swamped",
            "wish": "a layered fallback: county first, then state",
            "crash_count": "I-90/94 Osseo to Wisconsin Dells, about 95 miles, one freeze-thaw event: 7 rigs seen "
                           "going, 2 more coming back, 9 total, a floor (tow backlog 2 days)",
            "gauge": "heavy-wrecker and tow company books count every rig off the road; patrol logs miss "
                     "carrier-dispatched tows and trucks helping trucks",
            "tag": "OBSERVED (her words)"},
        "check": check("we can't layer county and state road treatment: who pays, it's a different jurisdiction, "
                       "and who's liable", domain="winter road maintenance"),
        "sourced_beside_it": ["WISDOT_COUNTY: the state already pays county crews by contract (Wisconsin)",
                              "I35W_2021: delegated treatment failed where monitoring was deficient: carry the "
                              "monitoring with the layering"],
        "not_read": "Minnesota's arrangement as she describes it: not checked against a MnDOT source (VOID)",
    }


def assistant_self_test() -> dict:
    """First test case is assistant-side: on the call the voice assistant itself raised 'who pays and who's liable'
    as a blocker, and she flagged the pattern."""
    return {"line": "who pays and who's liable", "raised_by": "the voice assistant on the call (assistant-side)",
            "check": check("who pays and who's liable", domain="winter road maintenance")}


def main(argv: List[str]) -> int:
    if len(argv) > 1:
        print(json.dumps(check(" ".join(argv[1:])), indent=1))
    else:
        print(json.dumps({"road_treatment": road_treatment_case(), "self_test": assistant_self_test()}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
