#!/usr/bin/env python3
"""precheck.py - TN24 semantic pre-check (JinnZ2 dispatch/TOOL_NEEDS.md; GPT, owner relay 2026-12-07).
Python 3 stdlib only; no network; phone-buildable.
written by: Claude (claude-opus-5-5) · TN24 build · 2026-12-07 · co-authored, CC0

Compares a SOURCE (her words) with a READING (a summary, a reply, a file line written about them) and lists the
layers the reading added that the source does not carry:
  identity  ("she is the kind of", "personality", "type of person")
  emotion   (frustrated, angry, upset, anxious, distressed, resentful ...)
  motive    ("wants to", "trying to", "in order to prove", "because she feels")
  moral     (blame, fault, privileged, condescending, callous, irresponsible ...)
  health    (symptom, diagnosis, disorder, condition, medical attention ...)
A flagged word is UNSUPPORTED unless the source itself uses it. Also lists glossary terms present in the source with
their technical reading (projects/core/field_glossary.sh), and hedged labels ("maybe", "?", "I think") so a reader
keeps the label UNKNOWN (voice marker R7).
It is a word-level screen, not a reader: it misses a layer added without these words, and flags a word used in a
technical sense (both kinds of miss expected). A flag is a question for the reader, not a verdict.

usage:
  python3 precheck.py SOURCE.txt READING.txt
  python3 precheck.py --source "text" --reading "text"
It also checks the reverse: a hedged label repeated in the reading with no open marker near it (UNKNOWN, candidate,
maybe, ?) is LABEL_PROMOTED (R7).
exit: 0 nothing added or promoted; 1 UNSUPPORTED layers or a promoted label; 2 usage error
"""
import argparse
import re
import sys

LAYERS = {
    "identity": ["kind of person", "type of person", "personality", "she is a", "he is a", "they are a",
                 "her nature", "his nature", "by temperament"],
    "emotion": ["frustrated", "frustration", "angry", "anger", "upset", "anxious", "anxiety", "distressed",
                "distress", "resentful", "resentment", "bitter", "annoyed", "overwhelmed", "scared", "afraid",
                "defensive", "emotional", "venting", "complaining", "complaint"],
    "motive": ["wants to", "trying to", "in order to prove", "because she feels", "because he feels",
               "seeking validation", "agenda", "to get attention", "her motive", "his motive"],
    "moral": ["blame", "fault", "privileged", "condescending", "callous", "irresponsible", "lazy", "selfish",
              "ignorant", "arrogant", "judgmental", "accusation", "accusing", "disrespect"],
    "health": ["symptom", "diagnosis", "disorder", "medical attention", "see a doctor", "health condition",
               "health issue", "seek help", "mental health", "medication"],
}
HEDGES = re.compile(r"\b(maybe|perhaps|i think|i guess|probably|something|or so|around)\b|\?", re.I)
GLOSSARY = {
    "sheltered": "physical condition of the work site (heated, lit, dry, out of the wind, help nearby)",
    "exposed": "position inside the weather / outside shelter",
    "i can't": "a statement of physics: cannot happen right now",
    "negligent": "a seen gap left undocumented; a duty of position",
    "overlooked": "trusted: work runs so smoothly no one looks",
    "underpaid": "hours against pay, a stated fact",
    "fun, fun": "the constraint again; what next",
    "abandon": "a procedure (abandon in place)",
    "failure": "where and how something stops holding",
    "stress": "load", "fatigue": "wear from repeated load",
    "pain": "a sensor reading against a baseline",
    "totally": "holding across every dimension observed, within a boundary",
    "doubt": "a request for remeasurement",
    "no one is coming": "operational boundary: no outside help in the window",
}


def _has(text, phrase):
    return re.search(r"(?<![a-z])" + re.escape(phrase) + r"(?![a-z])", text) is not None


STOP = {"near", "with", "that", "this", "from", "into", "onto", "over", "just", "then", "there", "their", "what",
        "maybe", "perhaps", "think", "guess", "probably", "something", "around", "going", "about", "were", "have"}
KEEPS_OPEN = re.compile(r"unknown|candidate|unconfirmed|possibly|maybe|perhaps|\?|or |which", re.I)


def promoted_labels(source, reading, window=40, span=1):
    """The hedge attaches to the label next to it (voice marker R7): the word just before a hedge word
    ("near almeda MAYBE" -> almeda). A label the reading repeats with no open marker nearby is LABEL_PROMOTED
    (Indus WO-X32 follow-up: 'near almeda maybe' came back 'near Almeda'). The observation words around it are not
    labels and are not flagged."""
    out, seen = [], set()
    for m in HEDGES.finditer(source):
        before = re.findall(r"[A-Za-z][A-Za-z'-]{3,}", source[max(0, m.start() - 60): m.start()])
        labels = [w for w in before if w.lower() not in STOP][-span:]
        hedge_sent = source[max(0, m.start() - 60): m.end()].strip()
        for w in labels:
            lw = w.lower()
            if lw in seen:
                continue
            seen.add(lw)
            for r in re.finditer(r"(?<![a-z])" + re.escape(lw) + r"(?![a-z])", reading.lower()):
                near = reading[max(0, r.start() - window): r.end() + window]
                if not KEEPS_OPEN.search(near):
                    out.append({"label": w, "hedged_in_source": hedge_sent[-80:],
                                "in_reading": near.strip(), "state": "LABEL_PROMOTED"})
                    break
    return out


def precheck(source, reading):
    s, r = source.lower(), reading.lower()
    added = []
    for layer, words in LAYERS.items():
        for w in words:
            if _has(r, w):
                added.append({"layer": layer, "word": w,
                              "state": "IN_SOURCE" if _has(s, w) else "UNSUPPORTED"})
    terms = [{"term": t, "technical": d} for t, d in GLOSSARY.items() if _has(s, t)]
    hedged = []
    for sent in re.split(r"(?<=[.!?\n])\s+|,\s*", source):
        if HEDGES.search(sent):
            hedged.append(sent.strip()[:120])
    unsupported = [a for a in added if a["state"] == "UNSUPPORTED"]
    promoted = promoted_labels(source, reading)
    state = "ADDED_LAYERS" if unsupported else ("LABEL_PROMOTED" if promoted else "NOTHING_ADDED")
    return {"added": added, "unsupported": unsupported, "glossary_terms": terms, "hedged_spans": hedged,
            "promoted": promoted, "state": state,
            "scope": "word-level screen; a flag is a question, not a verdict"}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("files", nargs="*")
    ap.add_argument("--source")
    ap.add_argument("--reading")
    a = ap.parse_args(argv)
    if a.source is not None and a.reading is not None:
        src, rd = a.source, a.reading
    elif len(a.files) == 2:
        src, rd = (open(f, encoding="utf-8").read() for f in a.files)
    else:
        ap.error("give SOURCE READING files, or --source and --reading")
    r = precheck(src, rd)
    print(f"{r['state']}  ({r['scope']})")
    for x in r["added"]:
        print(f"  {x['state']:11} {x['layer']:8} '{x['word']}'")
    for t in r["glossary_terms"]:
        print(f"  term        '{t['term']}': read technically: {t['technical']}")
    for p_ in r["promoted"]:
        print(f"  PROMOTED    '{p_['label']}' hedged in the source, repeated as fact: '{p_['in_reading']}'")
    for h in r["hedged_spans"]:
        print(f"  hedged      '{h}': hedge on a label? keep the label UNKNOWN, give candidates (R7)")
    return 1 if (r["unsupported"] or r["promoted"]) else 0


if __name__ == "__main__":
    sys.exit(main())
