#!/usr/bin/env python3
"""tail_loss.py - which tails does a training-data filter drop, and does model text feed back in?
Python 3 stdlib only; no network; runs on a phone.
written by: Claude (Anthropic) · training-filter tail-loss check · 2026-12-20 · co-authored, CC0

Owner, voice call 2026-12-20 (as relayed by the main channel): "this stuff just needs to be AI just needs to be aware of
it. Because the corpus density is so heavy." A model reads the world through what its data pipeline kept. Each filter
defines "good" against a reference, and text far from that reference is dropped: the tails. This check reads a pipeline
(stages, or a plain description) and reports, per tail group, which stages put it at risk, what was measured, and what
nobody measured (VOID). Then whether model-written text comes back in (feedback).

Tail groups (PROPOSED starter set; a record can add its own with extra_groups):
  rural, dialect, oral (transcribed speech), low_income, minority, off_median (rare topics and registers), non_english

Stage kinds -> groups at risk. Each link carries its tag:
  quality_classifier  low_income, rural, dialect, off_median
      basis OBSERVED (Gururangan et al. 2022, EMNLP, pp. 2562-2580: GPT-3's quality filter rated US high school
      newspapers from larger schools in wealthier, educated, urban ZIP codes as higher quality; the rating did not
      track factuality or literary acclaim). The groups here are DERIVED: each is the inverse of what scored higher;
      the abstract names neither rural nor low-income directly.
  blocklist           dialect, minority
      OBSERVED (Dodge et al. 2021, EMNLP, pp. 1286-1305, C4: blocklist filtering removed African American English
      and Hispanic-aligned English documents at 42% and 32% against 6.2% and 7.2% for White-aligned and other
      English; mentions of sexual orientations most likely filtered out).
  toxicity_classifier dialect, minority                       DERIVED (same mechanism as a blocklist, learned)
  language_id         non_english, dialect, oral              DERIVED (a threshold on "is this English" drops mixed,
                                                              code-switched and spelled-as-spoken text)
  perplexity_filter   off_median, dialect, oral, rural        DERIVED (low perplexity under a reference model keeps
                                                              text close to what that model already saw)
  line_heuristics     oral, dialect                           DERIVED (rules on terminal punctuation, sentence count,
                                                              line length drop transcripts and spoken registers)
  source_selection    rural, low_income, off_median, oral     DERIVED (popular domains, link karma, curated lists keep
                                                              who already publishes and is linked to)
  dedup               none known                              PROPOSED (listed so a dedup stage is not read as unread)
  synthetic_mix       off_median, plus feedback               OBSERVED for the mechanism (Shumailov et al. 2024, Nature
                                                              631:755-759: training on recursively generated data
                                                              makes the tails of the original distribution disappear)
  other               VOID (the runner names the groups, or they stay VOID)

Per group:  DROP_MEASURED (a stage gave a measured drop rate; rates listed, survival multiplied across stages;
            a rate given per subgroup {label: rate} is multiplied on the worst-hit subgroup)
            AT_RISK_UNMEASURED (a stage maps to it and nobody measured the drop: VOID)
            STACKED (two or more stages map to it; listed)
            COVERAGE_VOID / COVERAGE_MEASURED (share of the group in the output, if a coverage audit was run)
            NOT_MAPPED (no stage known to touch it; still read with limits)
Model text:  MODEL_TEXT_FED_BACK (synthetic data mixed in, or web text with no model-text filter: Dodge et al. found
            machine-generated text already in C4's 2019 crawl, OBSERVED for C4, DERIVED for other web crawls)
            PROVENANCE_UNMARKED (model text not marked, so it cannot be weighed later)
            FEEDBACK_VOID (nobody said)
            TAIL_COLLAPSE_RISK (feedback present and a tail group at risk: the two compound)
Verdict:    TAILS_DROPPED (a group DROP_MEASURED or AT_RISK_UNMEASURED, or feedback present)
            READ_WITH_LIMITS (every mapped group measured and kept, no feedback)
            INCOMPLETE (a stage of kind VOID, or no stages)
A plain description is read by keywords into stage kinds; those stages are DERIVED and should be confirmed.
Coverage of a population is never assumed: unmeasured is VOID, not zero and not fine.

usage:  python3 tail_loss.py PIPELINE.json [--json]     one pipeline, or {"pipelines": [...]}
        python3 tail_loss.py --text "description of the filter"   keyword read, stages DERIVED
exit:   1 TAILS_DROPPED / 0 READ_WITH_LIMITS / 3 INCOMPLETE / 2 usage
"""
import argparse
import json
import re
import sys

GROUPS = {
    "rural": "people and places outside cities; thin reception, few local outlets",
    "dialect": "English as spoken in a region or community, written as it is said",
    "oral": "knowledge passed by speaking; transcripts, spoken registers",
    "low_income": "writers without the schools, outlets and time that produce 'polished' text",
    "minority": "text from and about minority groups",
    "off_median": "rare topics, registers and conditions far from the median document",
    "non_english": "text in other languages or mixed with them",
}

G22 = "Gururangan et al. 2022, Whose Language Counts as High Quality?, EMNLP 2022, pp. 2562-2580"
D21 = "Dodge et al. 2021, Documenting Large Webtext Corpora (C4), EMNLP 2021, pp. 1286-1305"
S24 = "Shumailov et al. 2024, AI models collapse when trained on recursively generated data, Nature 631:755-759"

# kind -> list of (group, tag, basis)
KINDS = {
    "quality_classifier": [("low_income", "DERIVED", G22 + ": wealthier, educated, urban schools' papers scored higher; "
                                                     "this group is the inverse"),
                           ("rural", "DERIVED", G22 + ": urban scored higher; rural is the inverse"),
                           ("dialect", "DERIVED", "a classifier trained on edited reference text keeps edited text"),
                           ("off_median", "DERIVED", "a classifier trained on a reference set keeps what resembles it")],
    "blocklist": [("dialect", "OBSERVED", D21), ("minority", "OBSERVED", D21)],
    "toxicity_classifier": [("dialect", "DERIVED", "a learned blocklist"), ("minority", "DERIVED", "a learned blocklist")],
    "language_id": [("non_english", "DERIVED", "threshold on one language"), ("dialect", "DERIVED", "spelling as spoken"),
                    ("oral", "DERIVED", "code-switched speech")],
    "perplexity_filter": [("off_median", "DERIVED", "low perplexity = close to the reference model"),
                          ("dialect", "DERIVED", "same"), ("oral", "DERIVED", "same"), ("rural", "DERIVED", "same")],
    "line_heuristics": [("oral", "DERIVED", "punctuation and sentence rules drop transcripts"),
                        ("dialect", "DERIVED", "same")],
    "source_selection": [("rural", "DERIVED", "who publishes and is linked to"), ("low_income", "DERIVED", "same"),
                         ("off_median", "DERIVED", "same"), ("oral", "DERIVED", "only what was written and posted")],
    "dedup": [],
    "synthetic_mix": [("off_median", "OBSERVED", S24)],
    "other": None,
}

KEYWORDS = [
    (r"quality (?:classifier|filter|score)|wikipedia as (?:positive|reference)|high[- ]quality reference", "quality_classifier"),
    (r"block ?list|bad words|banned words|naughty", "blocklist"),
    (r"toxic|hate speech classifier|safety classifier", "toxicity_classifier"),
    (r"lang(?:uage)?[- ]?id|fasttext|language identification|english only", "language_id"),
    (r"perplexity", "perplexity_filter"),
    (r"terminal punctuation|sentences? per|min(?:imum)? (?:words|length)|line length", "line_heuristics"),
    (r"karma|upvote|domain (?:list|allowlist)|curated sources|popular (?:sites|domains)", "source_selection"),
    (r"dedup|near-duplicate|minhash", "dedup"),
    (r"synthetic|model[- ]generated|distill|self-instruct|generated by (?:an? )?(?:llm|model)", "synthetic_mix"),
]
WEB = re.compile(r"common ?crawl|web crawl|scraped|web text|crawl", re.I)


def stages_from_text(text):
    out = []
    for pat, kind in KEYWORDS:
        if re.search(pat, text, re.I):
            out.append({"id": f"T{len(out) + 1}", "kind": kind, "tag": "DERIVED", "from_text": True})
    return out


def check(rec):
    flags = []
    groups = dict(GROUPS)
    groups.update(rec.get("extra_groups") or {})
    stages = list(rec.get("stages") or [])
    if not stages and rec.get("description"):
        stages = stages_from_text(rec["description"])
        flags.append("STAGES_FROM_TEXT")
    per = {g: {"stages": [], "rates": [], "unmeasured": []} for g in groups}
    void_kind = False
    for st in stages:
        kind = st.get("kind", "other")
        links = KINDS.get(kind)
        if kind not in KINDS:
            flags.append(f"KIND_UNLISTED:{kind}")
        if links is None:
            links = [(g, st.get("tag", "PROPOSED"), "named by the runner") for g in st.get("groups") or []]
            if not st.get("groups"):
                void_kind = True
                flags.append(f"STAGE_GROUPS_VOID:{st.get('id', '?')}")
        measured = st.get("drops_measured") or {}
        for g, tag, basis in links:
            if g not in per:
                continue
            per[g]["stages"].append({"stage": st.get("id", "?"), "kind": kind, "tag": tag, "basis": basis})
            m = measured.get(g)
            if m is None:
                per[g]["unmeasured"].append(st.get("id", "?"))
            else:
                per[g]["rates"].append({"stage": st.get("id", "?"), "rate": m})
    cov = rec.get("coverage") or {}
    rows = {}
    for g, d in per.items():
        if not d["stages"]:
            status = "NOT_MAPPED"
        elif d["unmeasured"]:
            status = "AT_RISK_UNMEASURED"
        else:
            status = "DROP_MEASURED"
        survival = None
        if d["rates"] and not d["unmeasured"]:
            survival = 1.0
            for r in d["rates"]:
                rate = r["rate"]
                if isinstance(rate, dict):
                    rate = max(rate.values())
                survival *= (1 - float(rate))
            survival = round(survival, 4)
        c = cov.get(g)
        rows[g] = {"status": status, "stacked": len({s["stage"] for s in d["stages"]}) > 1,
                   "stages": d["stages"], "rates": d["rates"], "unmeasured_at": d["unmeasured"],
                   "survival_measured": "VOID" if survival is None else survival,
                   "coverage": "COVERAGE_VOID" if c is None else {"COVERAGE_MEASURED": c}}
        if status == "AT_RISK_UNMEASURED":
            flags.append(f"AT_RISK_UNMEASURED:{g}")
        if rows[g]["stacked"] and status != "NOT_MAPPED":
            flags.append(f"STACKED:{g}")

    mt = rec.get("model_text") or {}
    fed = None
    kinds = {s.get("kind") for s in stages}
    web = bool(rec.get("web_source")) or bool(WEB.search(rec.get("description", "") or ""))
    if "synthetic_mix" in kinds or mt.get("synthetic_share"):
        fed = True
    elif web and mt.get("model_text_filter") is not True:
        fed = True
    elif mt.get("model_text_filter") is True or rec.get("web_source") is False:
        fed = False
    feedback = []
    if fed is True:
        feedback.append("MODEL_TEXT_FED_BACK")
        if mt.get("provenance_marked") is not True:
            feedback.append("PROVENANCE_UNMARKED")
        if any(r["status"] in ("AT_RISK_UNMEASURED", "DROP_MEASURED") for r in rows.values()):
            feedback.append("TAIL_COLLAPSE_RISK")
    elif fed is None:
        feedback.append("FEEDBACK_VOID")
    flags.extend(feedback)

    dropped = any(r["status"] == "AT_RISK_UNMEASURED" or
                  (r["status"] == "DROP_MEASURED" and r["survival_measured"] != 1.0) for r in rows.values())
    if not stages or void_kind:
        verdict = "INCOMPLETE"
    elif dropped or fed is True:
        verdict = "TAILS_DROPPED"
    elif fed is None:
        verdict = "INCOMPLETE"
    else:
        verdict = "READ_WITH_LIMITS"
    return {"pipeline_id": rec.get("pipeline_id", "VOID"), "verdict": verdict,
            "stages": [{"id": s.get("id", "?"), "kind": s.get("kind", "other"), "tag": s.get("tag", "VOID")}
                       for s in stages],
            "groups": rows, "feedback": feedback, "flags": flags,
            "sources": [G22, D21, S24]}


EXIT = {"TAILS_DROPPED": 1, "READ_WITH_LIMITS": 0, "INCOMPLETE": 3}


def render(r):
    out = [f"TAIL LOSS {r['pipeline_id']}: {r['verdict']}",
           "  stages: " + (", ".join(f"{s['id']} {s['kind']} [{s['tag']}]" for s in r["stages"]) or "none")]
    for g, row in r["groups"].items():
        if row["status"] == "NOT_MAPPED" and row["coverage"] == "COVERAGE_VOID":
            out.append(f"  {g:12s} NOT_MAPPED (no known stage touches it; coverage VOID)")
            continue
        by = ", ".join(f"{s['stage']}:{s['kind']}[{s['tag']}]" for s in row["stages"])
        line = f"  {g:12s} {row['status']}" + (" STACKED" if row["stacked"] else "") + f" via {by}"
        if row["rates"]:
            line += f"; measured {', '.join(str(x['rate']) for x in row['rates'])}"
        if row["unmeasured_at"]:
            line += f"; VOID at {', '.join(row['unmeasured_at'])}"
        cv = row["coverage"]
        line += "; coverage " + (cv if isinstance(cv, str) else f"measured {cv['COVERAGE_MEASURED']}")
        out.append(line)
    out.append(f"  model text: {', '.join(r['feedback']) or 'none fed back'}")
    if r["verdict"] == "TAILS_DROPPED":
        out.append("  read as: the output under-carries these groups. Their absence in the model is the filter's work,")
        out.append("  not evidence about the groups.")
    if r["flags"]:
        out.append(f"  flags: {', '.join(r['flags'])}")
    return "\n".join(out)


def load(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    return data["pipelines"] if isinstance(data, dict) and "pipelines" in data else (
        data if isinstance(data, list) else [data])


def main(argv=None):
    ap = argparse.ArgumentParser(description="training-filter tail-loss check")
    ap.add_argument("pipeline", nargs="?")
    ap.add_argument("--text")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    if not a.pipeline and not a.text:
        ap.print_usage(sys.stderr)
        return 2
    try:
        recs = [{"pipeline_id": "TEXT", "description": a.text}] if a.text else load(a.pipeline)
    except (OSError, ValueError) as e:
        print(f"cannot read {a.pipeline}: {e}", file=sys.stderr)
        return 2
    res = [check(r) for r in recs]
    print(json.dumps(res, indent=2) if a.json else "\n\n".join(render(r) for r in res))
    codes = {EXIT[r["verdict"]] for r in res}
    return 1 if 1 in codes else (3 if 3 in codes else 0)


if __name__ == "__main__":
    sys.exit(main())
