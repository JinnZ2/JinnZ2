#!/usr/bin/env python3
"""order_check.py -- conformance checks for work orders, returns, quotes and supersession
(dispatch/WORK_ORDER_FORMAT.md; milestone M0 of Kimi's cold-reader package). Co-authored, CC0.
Stdlib only, no network.

Status: PROPOSED. Passes its own fixtures (fixtures.json, test_coldreader.py) within tested
scope. Not established: that a text which passes is readable cold; that is a reader task,
not a schema check. Like formula-audit's physical_base, this is a linter: it checks form and
the few contents it can see (a quote occurs in a held file; a SHA is 40 hex characters), never
whether a claim is true.

Usage:
  python3 tools/coldreader/order_check.py order  FILE
  python3 tools/coldreader/order_check.py return FILE
  python3 tools/coldreader/order_check.py quote  "exact text" FILE [--locator TEXT]
Exit: 0 conforms; 1 contract violation (each printed with its rule); 2 usage error.
"""
import re
import sys
from pathlib import Path

SHA40 = re.compile(r"\b[0-9a-f]{40}\b")
SHORT_SHA = re.compile(r"\b[0-9a-f]{7,39}\b")
INHERITED = re.compile(r"\b(rules?\s+as\s+(WO-\S+|before|above|usual)|as\s+before|per\s+prior|"
                       r"same\s+rules\s+as|as\s+in\s+WO-\S+)", re.I)
VAGUE_LIST = re.compile(r"\ball\s+(\d+\s+)?(listed|named|the)\s+(breaks|items|cases)\b", re.I)
# the blind line, read on its own (see _blind_text and _blind)
BLIND_KEY = re.compile(r"^([\s>*-]*)blind(?:\*\*)?(?:\s*:\s*(?:\*\*)?\s*(.*)|\s{2,}(.+)|\s*)$", re.I)
BLIND_WORD = re.compile(r"\b(NOT BLIND|BLIND|VOID)\b")
UNSETTLED = re.compile(r"\s*(?:[|/?]|,?\s*(?:or\s+)?(?:NOT BLIND|BLIND|VOID)\b)")
# what may stand before a state: a step or part label, or a runner's name. A closed list, because any other word there
# changes the state ("PARTLY BLIND", "NEVER BLIND"). A new runner's name is added here, or the line uses a step label
PART_NAME = re.compile(r"(?i:the|rest|and|to|all|both|others?|steps?|parts?|rows?|[a-z]{0,3}\d+[a-z]?)|[A-Z]|"
                       r"Aisha|Claude|DeepSeek|Gemini|GLM|GPT|Grok|Indus|Jais|Kimi|Luna|Manus|Perplexity|Qwen|Vibe")
# what may follow a state: its end, a mark that opens the reason, or a word that says to what or until when
AFTER_STATE = re.compile(r"\s*(?:$|[:.,;)]|\*\*|\()|\s+(?:[-\u2013\u2014]\s|"
                         r"(?:to|until|on|and|from|before|while|because)\b)")
# a state taken back by the words right after it. A short list, so it catches the plain cases only
HEDGE = re.compile(r"[\s:.,;(*\u2013\u2014-]*(?:partly|partially|mostly|mainly|largely|nearly|almost|semi|in part|"
                   r"to a point|for the most part|sort of|kind of|not (?:really|quite|fully|entirely|completely))\b", re.I)
# a state with a word in front that isn't a part name, where a new entry would start ("S2 PARTLY BLIND: why")
ODD_STATE = re.compile(r"[\s*>-]*(?:[^:.,]{1,60}\bBLIND\s*(?::|$)|(?:steps?\s+|parts?\s+)?[A-Za-z]{0,3}\d+[a-z]?\b"
                       r"[^:.,]{1,60}\bBLIND\b)")
NEXT_LINE = re.compile(r"\s*(?:\*\*)?(?:step\s*\d|\d+[a-z]?\s*[:.)]|(?-i:[A-Z]{1,3}\d+[a-z]?\b|"
                       r"[A-Z][\w -]{1,30}(?:\*\*)?:(?:\s|\*\*|$)))|.*\bexpected\b.*\bgot\b", re.I)
ODD_LINE = re.compile(r"[\s*>-]*(?:steps?\s+|parts?\s+)?[A-Za-z]{0,3}\d+[a-z]?\b[^:.,]{1,60}\bBLIND\s*(?::|$)")
TAGS = {"[C]": "copied", "[R]": "recomputed", "[NC]": "not checked"}
MISSING_STATES = {"MISSING", "BLOCKED", "UNKNOWN", "NOT_APPLICABLE", "NEED-MISSING", "VOID"}
VERDICTS = {"MATCH", "MISMATCH"} | MISSING_STATES
ORDER_FIELDS = ("runner", "needs", "heads", "rules", "blind", "steps", "do not", "return")
RETURN_FIELDS = ("model", "heads", "blind", "not checked")
# near-synonyms that answer the same field (Indus WO-I18: "Model name:" read as missing)
SYNONYMS = {"model name": "model", "models": "model", "head": "heads", "did not check": "not checked",
            "not checked yet": "not checked", "unchecked": "not checked"}
HEADER_FIELDS = ("runner", "commit", "date", "read depth", "not checked", "supersedes")


def _fields(text):
    """'key: value' blocks; a line that does not start a new key continues the last one."""
    out, key = {}, None
    known = ORDER_FIELDS + RETURN_FIELDS + HEADER_FIELDS + (
        "need", "if missing", "addressee", "relay", "authenticated", "new", "read depth")
    for line in text.splitlines():
        m = re.match(r"\s*(?:\*\*)?([A-Za-z][A-Za-z .\-]{1,20}?)(?:\*\*)?\s*:\s?(.*)$", line)
        if m and m.group(1).strip().lower() in SYNONYMS:
            m = re.match(r"\s*(?:\*\*)?([A-Za-z][A-Za-z .\-]{1,20}?)(?:\*\*)?\s*:\s?(.*)$",
                         SYNONYMS[m.group(1).strip().lower()] + ": " + m.group(2))
        # a bare heading line ("heads", "not checked") counts as the key (pilot run 1: Kimi's
        # WO-K10 return used headings, and the full SHAs sat under them)
        if not m and line.strip().lower() in known:
            m = re.match(r"\s*(.+?)\s*()$", line)
        if m and m.group(1).strip().lower() in known:
            key = m.group(1).strip().lower()
            out[key] = (out.get(key, "") + "\n" + m.group(2)).strip()
        elif key:
            out[key] = (out[key] + "\n" + line).strip()
    return out


def _heads(field, what):
    """Every commit named in heads is a full SHA (Indus WO-I18: a short head passed when a
    full SHA appeared elsewhere in the line)."""
    v = []
    if not SHA40.search(field):
        v.append(f"HEADS: no full 40-character SHA {what}")
    for tok in re.findall(r"\b[0-9a-f]{7,64}\b", field):
        if len(tok) != 40 and re.search(r"[a-f]", tok) and re.search(r"[0-9]", tok):
            v.append(f"HEADS: '{tok}' is not a full 40-character SHA")
    return v


def _part_names(text):
    return all(PART_NAME.fullmatch(w) for w in re.split(r"[\s.,/&+():*-]+", text) if w)


def _entry(text, at=0):
    """The state that opens an entry at this place, after at most a part name ('S2-S5 NOT BLIND'); else None."""
    m = BLIND_WORD.search(text, at, at + 80)
    if not m or not _part_names(text[at:m.start()]) or UNSETTLED.match(text, m.end()):
        return None
    if not AFTER_STATE.match(text, m.end()) or (m.group(1) == "BLIND" and HEDGE.match(text, m.end())):
        return None
    return m


def _blind_text(text, first=False):
    """The blind line and what is indented under it; None when there is no such line. _fields joins every line up to
    the next known key, so a result line or an unknown 'Scope:' line passed as the reason (planted-line test,
    2026-12-28; Gemini WO-REVIEW1222 A2). A line further out than 'blind:', or on its level, is only read when it
    is itself an entry ('S2 NOT BLIND: ...'). An order states its own line first; a later one is the return form it
    carries, so check_order reads only the first."""
    out, indent, bare = None, 0, False
    for line in text.splitlines():
        m = BLIND_KEY.match(line)
        if m and m.group(3) and not _entry(m.group(3)):  # 'blind     BLIND to ...' as aligned orders write it
            m = None
        if m and first and out is not None:
            break
        if m:
            said = m.group(2) or m.group(3) or ""
            out, indent, bare = (out or []) + [said], len(m.group(1)), not said and ":" not in line
        elif out is None or indent is None:
            continue
        elif _entry(line) or ODD_LINE.match(line) or (line.strip() and not NEXT_LINE.match(line)
                              and (bare or len(line) - len(line.lstrip()) > indent)):
            out.append(line)
            bare = False
        else:
            indent = None
    return None if out is None else "\n".join(out).strip()


def _blind(field, states):
    """An entry opens with its state in capitals, after at most a part name: 'S2-S5 NOT BLIND: why'. A new entry
    starts after '·', ';' or a new line, or after a comma, a full stop or 'and' when it names its part. A state named
    later, inside a reason, is only a word in the reason (Gemini WO-REVIEW1222 A2: 'BLIND: do not mark VOID' was
    refused). NOT BLIND and VOID say why, in any script."""
    entries, odd = [], False
    for piece in re.split(r"[·;\n]", field):
        end = None
        for stop, at in [(0, 0)] + [m.span() for m in re.finditer(r"[.,]\s+|\s+and\s+", piece)]:
            m = _entry(piece, at)
            if m and (at == 0 or (m.start() >= end and re.search(r"\w", piece[at:m.start()]))):
                if at:
                    entries[-1][1] = piece[end:stop]
                entries.append([m.group(1), piece[m.end():]])
                end = m.end()
            elif at == 0:
                break
            else:
                o = ODD_STATE.match(piece, at)
                odd |= bool(o) and not m and (not piece[end:stop].strip() or o.group(0).rstrip().endswith(":"))
        if end is None and entries:
            odd |= bool(ODD_STATE.match(piece))
            entries[-1][1] += " " + piece
        elif end is None and piece.strip():
            break
    v = []
    if odd or not entries or any(s not in states for s, _ in entries):
        v.append(f"BLIND_STATE: 'blind:' must open with {' or '.join(states)}, each part with its own")
    for state, why in entries:
        if state != "BLIND" and state in states and sum(c.isalpha() for c in why) < 2:
            v.append(f"BLIND_REASON: {state} gives no reason: what was shown or seen first"
                     + (", or why it can't be told" if state == "VOID" else ""))
    return v


def check_order(text):
    v = []
    if not re.search(r"\bWO-[A-Za-z0-9.]+", text):
        v.append("ORDER_ID: no WO-<id> in the order")
    f = _fields(text)
    f["blind"] = _blind_text(text, first=True)
    for k in ORDER_FIELDS:
        if not f.get(k):
            v.append(f"FIELD_MISSING: '{k}:' absent or empty")
    if f.get("heads") is not None:
        v += _heads(f["heads"], "to test")
    if f.get("blind"):
        v += _blind(f["blind"], ("BLIND", "NOT BLIND"))
    if INHERITED.search(text):
        v.append(f"INHERITED_RULE: '{INHERITED.search(text).group(0)}' points at rules the "
                 f"runner may not have; paste them")
    if VAGUE_LIST.search(text):
        v.append(f"LIST_REFERENT: '{VAGUE_LIST.search(text).group(0)}' names a list that is not "
                 f"pasted; point at a file in the repo or paste it")
    for tag, meaning in TAGS.items():
        if tag in text:
            d = re.search(re.escape(tag) + r"\s*(=|:|means)?\s*([A-Za-z ]+)", f.get("rules", ""))
            if not d:
                v.append(f"TAG_UNDEFINED: {tag} used but not defined in 'rules:'")
            elif meaning not in d.group(2).lower():
                v.append(f"TAG_MEANING: {tag} defined as '{d.group(2).strip()}', the format "
                         f"defines it as '{meaning}'")
    steps = f.get("steps", "")
    for n, line in re.findall(r"^\s*(\d+)[.)]\s*(.+)$", steps, re.M):
        if not re.search(r"\b(expect|should|must)\b|\bexpect", line, re.I):
            v.append(f"STEP_EXPECTATION: step {n} names no expected result (an open search "
                     f"step needs a stop rule, e.g. 'expect a break, or NONE_FOUND with "
                     f"what was tried')")
    return v


def check_return(text, addressee=None):
    v = []
    m = re.search(r"RETURN,\s*([^,\n]+),\s*(WO-[^,\s]+),\s*(\S+)", text)
    if not m:
        v.append("RETURN_LINE: no 'RETURN, <runner>, WO-<id>, <date>' line")
    f = _fields(text)
    f["blind"] = _blind_text(text)
    for k in RETURN_FIELDS:
        if not f.get(k):
            v.append(f"FIELD_MISSING: no '{k}:' found under the expected key or a listed "
                     f"synonym (the answer may be in prose; a reader must look)")
    if f.get("heads"):
        v += _heads(f["heads"], "checked out")
    if f.get("blind"):
        v += _blind(f["blind"], ("BLIND", "NOT BLIND", "VOID"))
    if "runner" not in f:
        v.append("RUNNER: no 'runner:' line; the RETURN line's name may be the addressee "
                 "copied (format: runner, addressee, relay, authenticated kept apart)")
    # "step 1:", "1:", "1.", "4a)" (Indus WO-I18: numbered lines escaped every step check)
    # "A1  expected ..." (Indus WO-X25 C-f1: the part keys every order since WO-X17 asks for escaped it)
    for line in re.findall(r"^\s*(?:\*\*)?(?:(?i:step)\s*)?(?:\d+[a-z]?(?:\*\*)?\s*[:.)]|"
                           r"[A-H]\d+[a-z]?(?:\*\*)?(?:\s*[:.)]|\s+(?=expected)))\s*.*$",
                           text, re.M):
        if "expected" in line.lower():
            got = re.search(r"got\s*(.*?)\s*(·|$)", line, re.I)
            if not got or not got.group(1).strip():
                v.append(f"STEP_GOT: '{line.strip()[:60]}' has no observed value")
            if not any(w in line for w in VERDICTS):
                v.append(f"STEP_VERDICT: '{line.strip()[:60]}' has no MATCH/MISMATCH/missing state")
            if re.search(r"got\s*(0|none|n/?a|-)\s*(·|$)", line, re.I):
                v.append(f"MISSING_CONVERTED: '{line.strip()[:60]}' reports 0/none/n/a; use "
                         f"MISSING, BLOCKED, UNKNOWN or NOT_APPLICABLE")
    return v


def check_header(text):
    f = _fields(text)
    return [f"HEADER_FIELD: '{k}:' absent" for k in HEADER_FIELDS if k not in f]


def check_quote(quote, source_text, locator=None):
    """A quote is verbatim (no normalisation of punctuation) and locates itself: it occurs
    exactly once, or a locator text that also occurs narrows it to one occurrence."""
    n = source_text.count(quote)
    if n == 0:
        return ["QUOTE_NOT_VERBATIM: the quoted text does not occur in the held source"]
    if n > 1:
        if not locator:
            return [f"QUOTE_AMBIGUOUS: occurs {n} times; add a locator"]
        # Kimi WO-K11: a locator that itself repeats, or that leaves the quote occurring more
        # than once after it, does not narrow the quote to one place
        nloc = source_text.count(locator)
        if nloc == 0:
            return ["LOCATOR_NOT_FOUND: the locator text does not occur in the source"]
        if nloc > 1:
            return [f"LOCATOR_AMBIGUOUS: the locator occurs {nloc} times"]
        i = source_text.find(locator)
        after = [m.start() for m in re.finditer(re.escape(quote), source_text) if m.start() >= i]
        if not after:
            return ["LOCATOR_NO_QUOTE: no occurrence of the quote after the locator"]
        if len(after) > 1:
            return [f"QUOTE_AMBIGUOUS: occurs {len(after)} times after the locator"]
    return []


def check_supersession(edges):
    """edges: list of (newer, older). A cycle is a violation."""
    g = {}
    for a, b in edges:
        g.setdefault(a, set()).add(b)
    v, state = [], {}

    def visit(n, path):
        if state.get(n) == 1:
            v.append("SUPERSESSION_CYCLE: " + " -> ".join(path + [n]))
            return
        if state.get(n) == 2:
            return
        state[n] = 1
        for m in sorted(g.get(n, ())):
            visit(m, path + [n])
        state[n] = 2
    for n in sorted(g):
        visit(n, [])
    return v


def main(argv):
    if len(argv) < 3 or argv[1] not in {"order", "return", "quote", "header"}:
        print(__doc__)
        return 2
    if argv[1] == "quote":
        if len(argv) < 4:
            return 2
        loc = argv[argv.index("--locator") + 1] if "--locator" in argv else None
        v = check_quote(argv[2], Path(argv[3]).read_text(encoding="utf-8", errors="replace"), loc)
    else:
        text = Path(argv[2]).read_text(encoding="utf-8")
        v = {"order": check_order, "return": check_return, "header": check_header}[argv[1]](text)
    for x in v:
        print("VIOLATION", x)
    print("CONFORMS" if not v else f"{len(v)} violation(s)")
    return 1 if v else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
