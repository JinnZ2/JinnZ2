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
GPT WO-X33 (adversarial run) tightened it: a source word under negation ("not angry") is not support; "fault"
counts as moral only as blame ("at fault", "her fault"), not the geological or electrical term; more hedge forms
("I'd say", "roughly", "if I recall", "about" before a number) and hedges attach on both sides inside their clause,
so "roughly 75" -> 75 and "Almeda village maybe" -> Almeda, village; the open-marker check reads the label's own
sentence, not a 40-character window; a label called "confirmed" there is promoted whatever else the line says.
Kimi WO-X35: a negated word in the READING adds no layer ("not frustrated"); an emotion or health word within five
words of a machine noun is technical ("venting the tank", "symptom ... bearing"), and a technical source occurrence
does not pay for an emotional reading occurrence; "or" keeps a label open only beside it and never as "or not";
"confirmed" promotes only in the label's own clause; a hedge kept beside the label in the reading keeps it open
("about 6 hours"); a generic noun after a comma ("Almeda, village maybe") points back to the name.
Still a word-level screen, not a reader: it misses a layer added without these words, and flags a word used in a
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
    "identity": ["kind of person", "type of person", "personality", "she is a person", "he is a person",
                 "she is someone", "he is someone", "they are someone",
                 "her nature", "his nature", "by temperament"],
    "emotion": ["frustrated", "frustration", "angry", "anger", "upset", "anxious", "anxiety", "distressed",
                "distress", "resentful", "resentment", "bitter", "annoyed", "overwhelmed", "scared", "afraid",
                "defensive", "emotional", "venting", "complaining"],
    "motive": ["wants to", "trying to", "in order to prove", "because she feels", "because he feels",
               "seeking validation", "agenda", "to get attention", "her motive", "his motive"],
    "moral": ["blame", "at fault", "her fault", "his fault", "their fault", "your fault", "my fault", "fault of",
              "privileged", "condescending", "callous", "irresponsible", "lazy", "selfish",
              "ignorant", "arrogant", "judgmental", "accusation", "accusing", "disrespect"],
    "health": ["symptom", "diagnosis", "disorder", "medical attention", "see a doctor", "health condition",
               "health issue", "seek help", "mental health", "medication"],
}
HEDGES = re.compile(r"\b(maybe|perhaps|i think|i guess|i'd say|i would say|probably|something|or so|around|roughly|"
                    r"approximately|about(?=\s+\d)|if i recall|if i remember(?: right)?|i believe|not sure|"
                    r"could be|kind of|sort of|-ish)\b|\?", re.I)
NEGATED = re.compile(r"\b(not|never|no|wasn't|isn't|weren't|aren't|didn't|without)\s+(\w+\s+){0,2}$", re.I)
GLOSSARY = {
    "sheltered": "physical condition of the work site (heated, lit, dry, out of the wind, help nearby)",
    "exposed": "position inside the weather / outside shelter",
    "i can't": "a statement of physics: cannot happen right now",
    "negligent": "a seen gap left undocumented; a duty of position",
    "overlooked": "trusted: work runs so smoothly no one looks",
    "underpaid": "hours against pay, a stated fact",
    "fun, fun": "the constraint again; what next",
    "abandon": "a procedure (abandon in place)",
    "abandoned": "a state: nobody else there, nothing coming to save the vehicle or person (no emotion)",
    "failure": "where and how something stops holding",
    "stress": "load", "fatigue": "wear from repeated load",
    "pain": "a sensor reading against a baseline",
    "totally": "holding across every dimension observed, within a boundary",
    "doubt": "a request for remeasurement",
    "no one is coming": "operational boundary: no outside help in the window",
}


# the word in its technical sense when the next word is one of these (Indus WO-X33 C3 / C4)
TECHNICAL_NEXT = {"defensive": {"driving", "driver", "position", "line", "posture", "perimeter", "stance"},
                  "bitter": {"cold", "wind", "winds", "end", "taste", "frost", "chill"},
                  "venting": {"gas", "air", "steam", "pressure", "off", "line", "tank", "vapor", "fumes"},
                  "anxious": set(), "emotional": set()}
# machine / field context: an emotion or health word within 5 words of one of these is read technically
# (Kimi WO-X35 C3: "venting the tank", "the symptom was a hot bearing"; C9: a technical source occurrence does
# not pay for an emotional reading occurrence)
MACHINE = {"tank", "pump", "bearing", "engine", "motor", "valve", "line", "brake", "brakes", "truck", "trailer",
           "tire", "tires", "hose", "gear", "axle", "fuel", "reefer", "compressor", "battery", "alternator",
           "radiator", "injector", "belt", "hub", "seal", "gasket", "boiler", "furnace", "pipe", "pipes"}


def _has(text, phrase, affirmed=False):
    """Phrase present; with affirmed=True only an occurrence not under negation counts (GPT WO-X33 C13).
    An occurrence in a listed technical sense ("defensive driving", "bitter cold") does not count."""
    for m in re.finditer(r"(?<![a-z])" + re.escape(phrase) + r"(?![a-z])", text):
        nxt = re.findall(r"[a-z]+", text[m.end(): m.end() + 30])[:2]   # one or two words on ("bitter north wind")
        if any(w in TECHNICAL_NEXT.get(phrase, ()) for w in nxt):
            continue
        if phrase in TECHNICAL_NEXT or phrase in ("symptom", "venting", "complaining"):
            near = re.findall(r"[a-z]+", text[max(0, m.start() - 40): m.end() + 40])
            if any(w in MACHINE for w in near):
                continue
        if not affirmed or not NEGATED.search(text[max(0, m.start() - 40): m.start()]):
            return True
    return False


STOP = {"near", "with", "that", "this", "from", "into", "onto", "over", "just", "then", "there", "their", "what",
        "maybe", "perhaps", "think", "guess", "probably", "something", "around", "going", "about", "were", "have",
        "north", "south", "east", "west", "northeast", "northwest", "southeast", "southwest", "past", "toward",
        "towards", "roughly", "approximately", "recall", "remember", "right", "believe", "would", "could", "kind",
        "sort", "sure", "the", "was", "it", "is", "say", "i'd", "of", "at", "in", "on", "by", "a", "an", "and"}
KEEPS_OPEN = re.compile(r"unknown|candidate|unconfirmed|possibly|possible|maybe|perhaps|\?|which|"
                        r"\bopen\b", re.I)
# "or" keeps a label open only beside it ("Almeda or Merrillan"), never "or not" (Kimi WO-X35 C6)
OR_NEAR = re.compile(r"\bor\b(?!\s+not\b)", re.I)
GENERIC = {"village", "town", "road", "rd", "exit", "area", "place", "lake", "river", "creek", "street", "mile",
           "miles", "hours", "hour", "minutes", "mph", "degrees", "feet", "ft", "county", "township", "junction"}
PROMOTES = re.compile(r"\bconfirmed\b|\bdefinitely\b|\bcertainly\b|\bexactly\b", re.I)
CLAUSE = re.compile(r"[,;.!?\n]")
TOKEN = re.compile(r"[A-Za-z0-9][A-Za-z0-9'-]*")


def _sentence(text, start, end):
    lo = max((m.end() for m in re.finditer(r"[.!?\n]\s", text[:start])), default=0)
    m = re.search(r"[.!?](\s|$)|\n", text[end:])
    return text[lo: end + (m.start() + 1 if m else len(text))]


def _clause(text, start, end):
    lo = max((m.end() for m in re.finditer(r"[;.!?\n]", text[:start])), default=0)
    m = re.search(r"[;.!?\n]", text[end:])
    return text[lo: end + (m.start() if m else len(text))]


def promoted_labels(source, reading, window=40, span=1):
    """The hedge attaches to the label next to it (voice marker R7): the word just before a hedge word
    ("near almeda MAYBE" -> almeda). A label the reading repeats with no open marker nearby is LABEL_PROMOTED
    (Indus WO-X32 follow-up: 'near almeda maybe' came back 'near Almeda'). The observation words around it are not
    labels and are not flagged."""
    out, seen = [], set()
    for m in HEDGES.finditer(source):
        # the hedge's clause on each side (GPT WO-X33: "Almeda, I'd say", "Roughly 75 mph")
        left = source[: m.start()]
        cut = max((c.end() for c in CLAUSE.finditer(left)), default=0)
        left_clause = left[cut:]
        if not left_clause.strip():                       # "Almeda, I'd say." -> the clause before the comma
            prev = left[:cut].rstrip(" ,;")
            cut2 = max((c.end() for c in CLAUSE.finditer(prev)), default=0)
            left_clause = prev[cut2:]
        right = source[m.end():]
        c = CLAUSE.search(right)
        right_clause = right[: c.start()] if c else right
        before = []                                       # adjacent words just before the hedge, up to 2; a
        for w in reversed(TOKEN.findall(left_clause)):    # stop word ends the run ("94 near almeda" -> almeda)
            if w.lower() in STOP or (len(w) < 2 and not w.isdigit()) or len(before) >= max(span, 2):
                break
            before.insert(0, w)
        if before and all(w.lower() in GENERIC for w in before):
            # "near Almeda, village maybe": a generic noun alone points back past the comma (Kimi WO-X35 C1)
            prev = left[:max((c.end() for c in CLAUSE.finditer(left)), default=0)].rstrip(" ,;")
            prev_toks = [w for w in TOKEN.findall(prev) if w.lower() not in STOP]
            if prev_toks:
                before.insert(0, prev_toks[-1])
        after = [w for w in TOKEN.findall(right_clause) if w.lower() not in STOP and (len(w) > 1 or w.isdigit())][:1]
        labels = [w for w in before + after if w.lower() not in GENERIC]
        hedge_sent = source[max(0, m.start() - 60): m.end() + 20].strip()
        for w in labels:
            lw = w.lower()
            if lw in seen:
                continue
            seen.add(lw)
            for r in re.finditer(r"(?<![a-z0-9])" + re.escape(lw) + r"(?![a-z0-9])", reading.lower()):
                near = _sentence(reading, r.start(), r.end())
                clause = _clause(reading, r.start(), r.end())          # "confirmed" counts only in the label's
                beside = reading[max(0, r.start() - 25): r.end() + 25]  # own clause (Kimi WO-X35 C2)
                hedged_here = HEDGES.search(reading[max(0, r.start() - 20): r.end()])   # "about 6 hours" kept
                kept_open = KEEPS_OPEN.search(near) or OR_NEAR.search(beside) or hedged_here
                if PROMOTES.search(clause) or not kept_open:
                    out.append({"label": w, "hedged_in_source": hedge_sent[-80:],
                                "in_reading": near.strip(), "state": "LABEL_PROMOTED"})
                    break
    return out


def precheck(source, reading):
    s, r = source.lower(), reading.lower()
    added = []
    for layer, words in LAYERS.items():
        for w in words:
            if _has(r, w, affirmed=True):          # "she was not frustrated" adds no layer (Kimi WO-X35 C5)
                added.append({"layer": layer, "word": w,
                              "state": "IN_SOURCE" if _has(s, w, affirmed=True) else "UNSUPPORTED"})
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
