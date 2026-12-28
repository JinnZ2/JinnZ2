#!/usr/bin/env python3
"""ground_record.py - one record format for "claim against ground" and "label against ground" (GTR, PROPOSED v0.1).
Python 3 stdlib only; no network; runs on a phone.
written by: Claude (claude-opus-5-5) · fix-claim audit, shared record · 2026-12-19 · co-authored, CC0

Schema origin, credited: Gemini (Google, Gemini family; Perplexity automation route), "label boundary trace" LBT
schema 1.0.0, JSON and COBOL copybook, pasted by the owner 2026-12-19 01:04 and 01:05 UTC. Owner's word on adopting
it: "Yes, but it needs to be fixed." The changes below are Claude's; each is marked CHANGED (C1-C10) and tested.

  C1  raw pointer must resolve: a path is opened and its sha256 compared; a bare hash, a url or nothing = not grounded;
      a known placeholder hash (sha256 of "test", "", "placeholder" ...) or an all-same-digit hash is rejected.
      As received, the pointer was sha256("test").
  C2  tolerance and criterion are one structure: sides (two_sided | upper_only | lower_only) + tol_lo + tol_hi + unit.
      As received, "±15_minutes" (two sides) disagreed with "> 15m" (one side; early arrivals undefined).
  C3  discretion is located, not hidden: set_by, set_at, dims_chosen_by; DISCRETION_UNRECORDED when blank.
      "deterministic" is kept only as discretion_at_cut (the cut itself, once the rule exists).
  C4  restored re-score: each discarded dimension with a known effect is put back and the cut re-run; plus all known
      together; the label survives, flips or stays unresolved. As received, the 14 min weather collision was noted and
      never re-scored.
  C5  margin is computed against the tolerance; the measured value has its own field. As received, margin_value "+16m"
      was the measured value (margin over 15 m is +1 m).
  C6  label_side (which side of the cut the label asserts) replaces collapsed_to, which read "inside" for a
      non_compliant label (inside of what was not stated).
  C7  propagation keeps every hop (agent, action, from, to, rechecked); the COBOL copy keeps only the last hop as
      received. Hop chain is checked for breaks and unchecked renames.
  C8  discarded dimensions are a table with effect, tag and source, not one string.
  C9  COBOL: value lists as 88-levels; tolerance, boundary assumption and collision notes added; hops as
      OCCURS ... DEPENDING ON at the end of the record (standard COBOL allows one variable table, last); the other
      tables are fixed OCCURS with a count field. VOID numerics are SPACES.
  C11 AI_PULLS section (owner's addition 2026-12-19): readings a model is likely to slide into near this label, what
      pulls toward each, what each drops, and the check that pulls it back; PROPOSED until a run shows it (OBSERVED).
  C10 one definition (FIELDS below) writes the JSON shape, the copybook and the fixed-width codec, so they cannot drift.

Use:
  python3 ground_record.py copybook > GTR.cpy
  python3 ground_record.py check record.json [--base DIR]
  python3 ground_record.py lbt cases/gemini_lbt_20261218_as_received.json --effects cases/gemini_lbt_effects.json
  python3 ground_record.py fixclaim cases/anti_idling_rule.json [--scenario NAME]
"""
import argparse
import copy
import hashlib
import json
import math
import os
import re
import sys

SCHEMA_VERSION = "GTR-0.1"
CREDIT = "schema: Gemini LBT 1.0.0 (Perplexity automation); C1-C11 by Claude"

PLACEHOLDER_WORDS = ("test", "", "placeholder", "TODO", "todo", "example", "hello", "foo", "abc", "123", "null",
                     "none", "sample", "dummy", "hash", "x", "a", "0")
PLACEHOLDER_HASHES = {hashlib.sha256(w.encode()).hexdigest() for w in PLACEHOLDER_WORDS}

STATUS = ["inside", "outside", "on_the_line", "unresolved"]
# AI_PULLS (owner, 2026-12-19 01:10 UTC: "include some common strong pulls AIs have in close proximite to the label").
# Pull types are taken from the repo's own records of how readers misfile this ecosystem's material:
#   nearest_bucket  dispatch/orders/WO-REVIEWPLACE2_items/J1_calibration-patterns.md (reader files the signal in the
#                   nearest populated bucket), dispatch/orders/WO-TAIL1.md ("category demotion")
#   moral_register  same file, E5 / Pass 1: a verb frozen into a noun and stuck on a being reads as a verdict;
#                   fix: unfreeze the noun into the action with its condition and scope (NOTICE_FOR_AI_READER_PROTOCOL.md)
#   the rest (corpus_frequency, welded_term, care_register, consensus, authority, qc_register) name registers the
#   bus has logged in returns; each pull stays PROPOSED until a family's run shows a model taking it (OBSERVED)
PULL_TYPES = ["corpus_frequency", "moral_register", "welded_term", "nearest_bucket", "care_register", "consensus",
              "authority", "qc_register"]
TAGS = ["observed", "derived", "proposed", "void"]

# --------------------------------------------------------------------------- the one definition
# ("x", json, cobol, width, enum) text · ("s", json, cobol) signed S9(9)V9(2), SIGN LEADING SEPARATE, SPACES = VOID
# ("n", json, cobol, digits) count · ("yn", json, cobol) Y/N · ("g", json, cobol, children)
# ("o", json, cobol, max, count_cobol, children, depending) table (depending=True only for the last one)
FIELDS = [
    ("x", "trace_id", "GTR-TRACE-ID", 32, None),
    ("x", "schema_version", "GTR-SCHEMA-VER", 8, None),
    ("x", "kind", "GTR-KIND", 10, ["label", "fix_claim"]),
    ("x", "subject_text", "GTR-SUBJECT", 80, None),
    ("x", "credit", "GTR-CREDIT", 80, None),
    ("g", "origin", "GTR-ORIGIN", [
        ("x", "observer_id", "ORG-OBSERVER-ID", 24, None),
        ("x", "observer_type", "ORG-OBSERVER-TYPE", 8, ["human", "model", "rule"]),
        ("x", "frame_context", "ORG-FRAME-CTX", 40, None),
        ("x", "timestamp_utc", "ORG-TIMESTAMP-UTC", 20, None),
        ("x", "pointer_kind", "ORG-PTR-KIND", 8, ["path", "sha256", "url", "none"]),
        ("x", "pointer_value", "ORG-PTR-VALUE", 96, None),
        ("x", "pointer_sha256", "ORG-PTR-SHA256", 64, None),
    ]),
    ("g", "rule", "GTR-RULE", [
        ("x", "rule_id", "RUL-ID", 24, None),
        ("x", "set_by", "RUL-SET-BY", 40, None),
        ("x", "set_at", "RUL-SET-AT", 20, None),
        ("x", "dims_chosen_by", "RUL-DIMS-CHOSEN-BY", 40, None),
        ("x", "discretion_at_cut", "RUL-DISCRETION-AT-CUT", 14, ["deterministic", "judgment"]),
        ("x", "quantity", "RUL-QUANTITY", 40, None),
        ("x", "unit", "RUL-UNIT", 12, None),
        ("x", "sides", "RUL-SIDES", 10, ["two_sided", "upper_only", "lower_only"]),
        ("s", "tol_lo", "RUL-TOL-LO"),
        ("s", "tol_hi", "RUL-TOL-HI"),
        ("s", "line_band", "RUL-LINE-BAND"),
        ("x", "boundary_assumption", "RUL-BOUNDARY-ASSUMPTION", 48, None),
        ("o", "discarded", "RUL-DISC", 16, "RUL-DISC-COUNT", [
            ("x", "name", "DSC-NAME", 32, None),
            ("s", "effect_lo", "DSC-EFFECT-LO"),
            ("s", "effect_hi", "DSC-EFFECT-HI"),
            ("x", "tag", "DSC-TAG", 8, TAGS),
            ("x", "source", "DSC-SOURCE", 64, None),
        ], False),
    ]),
    ("g", "partition", "GTR-PARTITION", [
        ("s", "measured_lo", "PRT-MEASURED-LO"),
        ("s", "measured_hi", "PRT-MEASURED-HI"),
        ("x", "status", "PRT-STATUS", 12, STATUS),
        ("x", "label_side", "PRT-LABEL-SIDE", 8, ["inside", "outside"]),
        ("s", "margin_lo", "PRT-MARGIN-LO"),
        ("s", "margin_hi", "PRT-MARGIN-HI"),
        ("x", "collision_notes", "PRT-COLLISION-NOTES", 80, None),
    ]),
    ("o", "restored", "GTR-RESTORED", 17, "GTR-RESTORED-COUNT", [
        ("x", "dimension", "RST-DIMENSION", 32, None),
        ("s", "restored_lo", "RST-LO"),
        ("s", "restored_hi", "RST-HI"),
        ("x", "restored_status", "RST-STATUS", 12, STATUS + ["void"]),
        ("x", "survives", "RST-SURVIVES", 10, ["yes", "no", "unresolved"]),
    ], False),
    ("g", "verdict", "GTR-VERDICT", [
        ("yn", "grounded", "VRD-GROUNDED"),
        ("yn", "unchecked_inheritance", "VRD-UNCHECKED-INHERIT"),
        ("x", "verdict", "VRD-VERDICT", 10, ["survives", "flips", "unresolved"]),
        ("x", "flags", "VRD-FLAGS", 240, None),
    ]),
    ("o", "ai_pulls", "AIP-PULL", 8, "AIP-PULL-COUNT", [
        ("x", "pull_id", "AIP-ID", 8, None),
        ("x", "reading", "AIP-READING", 80, None),
        ("x", "pulled_by", "AIP-PULLED-BY", 16, PULL_TYPES),
        ("x", "drops", "AIP-DROPS", 96, None),
        ("x", "check", "AIP-CHECK", 120, None),
        ("x", "tag", "AIP-TAG", 8, ["observed", "proposed"]),
        ("x", "source", "AIP-SOURCE", 80, None),
    ], False),
    ("n", "hop_count", "PRP-HOP-COUNT", 2),
    ("o", "hops", "PRP-HOP", 12, "PRP-HOP-COUNT", [
        ("n", "step", "HOP-STEP", 2),
        ("x", "agent_id", "HOP-AGENT-ID", 24, None),
        ("x", "action", "HOP-ACTION", 10, ["created", "renamed", "inherited", "reverified"]),
        ("x", "from_label", "HOP-FROM-LABEL", 32, None),
        ("x", "to_label", "HOP-TO-LABEL", 32, None),
        ("yn", "rechecked", "HOP-RECHECKED"),
    ], True),
]
NUM_W = 12  # sign + 9 + 2 digits


class RecordError(Exception):
    pass


def sha_file(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def cobol_val(v):
    return v.upper().replace("_", "-")


def json_val(v):
    return v.lower().replace("-", "_")


# --------------------------------------------------------------------------- copybook
def copybook():
    """COBOL copybook from FIELDS; every line fits columns 1-72 (sequence area 1-6, indicator 7, code 8-72)."""
    out = ["      * GTR ground-trace record (%s)." % SCHEMA_VERSION,
           "      * Generated by ground_record.py from FIELDS; do not edit",
           "      * by hand. Schema: Gemini LBT 1.0.0 (Perplexity",
           "      * automation); changes C1-C11 by Claude.",
           "      * Numerics: S9(9)V9(2) SIGN LEADING SEPARATE.",
           "      * SPACES in a numeric field = VOID (not measured).",
           "       01  GROUND-TRACE-RECORD."]

    def line(text, cont):
        if len(text) <= 72:
            out.append(text)
        else:
            out.extend(cont)

    def emit(fields, level, indent):
        pad = " " * indent
        for f in fields:
            kind = f[0]
            if kind == "x":
                _, _, cob, w, enum = f
                out.append("%s%02d  %-26s PIC X(%02d)." % (pad, level, cob, w))
                for v in enum or []:
                    name = ("%s-%s" % (cob, cobol_val(v)))
                    if len(name) > 30:
                        name = "%s-%s" % (cob.split("-")[0], cobol_val(v))
                    t = "%s    88  %s VALUE '%s'." % (pad, name, cobol_val(v))
                    line(t, ["%s    88  %s" % (pad, name), "%s        VALUE '%s'." % (pad, cobol_val(v))])
            elif kind == "s":
                out.append("%s%02d  %-26s PIC S9(09)V9(02)" % (pad, level, f[2]))
                out.append("%s        SIGN LEADING SEPARATE." % pad)
            elif kind == "n":
                out.append("%s%02d  %-26s PIC 9(%02d)." % (pad, level, f[2], f[3]))
            elif kind == "yn":
                out.append("%s%02d  %-26s PIC X(01)." % (pad, level, f[2]))
                out.append("%s    88  %s VALUE 'Y'." % (pad, (f[2] + "-YES")[:30]))
                out.append("%s    88  %s VALUE 'N'." % (pad, (f[2] + "-NO")[:30]))
            elif kind == "g":
                out.append("%s%02d  %s." % (pad, level, f[2]))
                emit(f[3], level + 5, indent + 4)
            elif kind == "o":
                _, _, cob, mx, cnt, kids, dep = f
                if not dep:
                    out.append("%s%02d  %-26s PIC 9(02)." % (pad, level, cnt))
                    out.append("%s%02d  %s OCCURS %d TIMES." % (pad, level, cob, mx))
                else:
                    out.append("%s%02d  %s OCCURS 0 TO %d TIMES" % (pad, level, cob, mx))
                    out.append("%s        DEPENDING ON %s." % (pad, cnt))
                emit(kids, level + 5, indent + 4)
    emit(FIELDS, 5, 11)
    return "\n".join(out) + "\n"


# --------------------------------------------------------------------------- fixed-width codec
def enc_x(v, w, enum, where):
    s = "" if v is None else str(v)
    if enum:
        if s and s not in enum:
            raise RecordError("BAD_ENUM %s=%r (allowed %s)" % (where, s, enum))
        s = cobol_val(s)
    if len(s) > w:
        raise RecordError("TOO_LONG %s: %d > %d" % (where, len(s), w))
    if not s.isascii():
        raise RecordError("NOT_ASCII %s" % where)
    return s.ljust(w)


def _finite(v, where):
    """a finite int or float; Vibe NOTE-3 F11: an integer too large for a float raised a raw OverflowError."""
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        raise RecordError("BAD_NUMBER %s=%r (a finite number or null)" % (where, v))
    try:
        f = float(v)
    except OverflowError:
        raise RecordError("BAD_NUMBER %s is an integer too large for a float" % where)
    if not math.isfinite(f):
        raise RecordError("BAD_NUMBER %s=%r (a finite number or null)" % (where, v))
    return f


def enc_s(v, where):
    if v is None:
        return " " * NUM_W
    _finite(v, where)
    n = int(round(abs(float(v)) * 100))
    if n >= 10 ** 11:
        raise RecordError("NUMBER_OVERFLOW %s=%r" % (where, v))
    return ("-" if float(v) < 0 else "+") + str(n).zfill(11)


def encode(rec):
    parts = []

    def go(fields, obj, path):
        for f in fields:
            kind, name = f[0], f[1]
            where = path + name
            if kind == "x":
                parts.append(enc_x(obj.get(name), f[3], f[4], where))
            elif kind == "s":
                parts.append(enc_s(obj.get(name), where))
            elif kind == "n":
                v = obj.get(name, 0) or 0
                # Vibe NOTE-3 F11: True, NaN, 100 and huge integers went in and made a record of the wrong length
                if isinstance(v, bool) or not isinstance(v, int) or not 0 <= v < 10 ** f[3]:
                    raise RecordError("BAD_COUNT %s=%r (a whole number from 0 to %d)" % (where, v, 10 ** f[3] - 1))
                parts.append(str(v).zfill(f[3]))
            elif kind == "yn":
                v = obj.get(name)
                parts.append(" " if v is None else ("Y" if v else "N"))
            elif kind == "g":
                go(f[3], obj.get(name) or {}, where + ".")
            elif kind == "o":
                _, _, cob, mx, cnt, kids, dep = f
                rows = obj.get(name) or []
                if len(rows) > mx:
                    raise RecordError("TOO_MANY_ROWS %s: %d > %d" % (where, len(rows), mx))
                if not dep:
                    parts.append(str(len(rows)).zfill(2))
                for r in rows:
                    go(kids, r, where + "[].")
                if not dep:
                    blank = "".join(" " * width(k) for k in kids)
                    parts.extend([blank] * (mx - len(rows)))
    rec = dict(rec)
    rec["hop_count"] = len(rec.get("hops") or [])
    go(FIELDS, rec, "")
    return "".join(parts)


def width(f):
    kind = f[0]
    if kind == "x":
        return f[3]
    if kind == "s":
        return NUM_W
    if kind == "n":
        return f[3]
    if kind == "yn":
        return 1
    if kind == "g":
        return sum(width(k) for k in f[3])
    if kind == "o":
        row = sum(width(k) for k in f[5])
        return (0 if f[6] else 2 + row * f[3])
    raise RecordError(kind)


def decode(s):
    pos = [0]

    def take(n):
        if pos[0] + n > len(s):
            raise RecordError("SHORT_RECORD at %d" % pos[0])
        t = s[pos[0]:pos[0] + n]
        pos[0] += n
        return t

    def go(fields, counts):
        obj = {}
        for f in fields:
            kind, name = f[0], f[1]
            if kind == "x":
                t = take(f[3]).rstrip()
                obj[name] = (json_val(t) if f[4] and t else t) if t else None
            elif kind == "s":
                t = take(NUM_W)
                obj[name] = None if not t.strip() else (-1 if t[0] == "-" else 1) * int(t[1:]) / 100.0
            elif kind == "n":
                obj[name] = int(take(f[3]))
                counts[f[2]] = obj[name]
            elif kind == "yn":
                t = take(1)
                obj[name] = None if t == " " else t == "Y"
            elif kind == "g":
                obj[name] = go(f[3], counts)
            elif kind == "o":
                _, _, cob, mx, cnt, kids, dep = f
                if not dep:
                    n = int(take(2))
                    rows = [go(kids, counts) for _ in range(n)]
                    take(sum(width(k) for k in kids) * (mx - n))
                else:
                    rows = [go(kids, counts) for _ in range(counts[cnt])]
                obj[name] = rows
        return obj
    rec = go(FIELDS, {})
    if pos[0] != len(s):
        raise RecordError("TRAILING_DATA %d chars" % (len(s) - pos[0]))
    return rec


def normalize(rec):
    """the JSON form as the codec sees it: every field present, numbers to 2 decimals, blanks None."""
    return decode(encode(rec))


# --------------------------------------------------------------------------- checks and re-score
def _distance(v, r):
    lo, hi, sides = r.get("tol_lo"), r.get("tol_hi"), r.get("sides")
    if sides == "two_sided":
        return max(lo - v, v - hi)
    if sides == "upper_only":
        return v - hi
    return lo - v


def _status_point(d, band):
    if band > 0 and abs(d) <= band:
        return "on_the_line"
    return "outside" if d > 0 else "inside"


def classify(lo, hi, rule):
    """status of the interval [lo, hi] against the tolerance; margins are signed distances (+ = outside)."""
    band = rule.get("line_band") or 0.0
    pts = [lo, hi]
    if rule.get("sides") == "two_sided":
        mid = (rule["tol_lo"] + rule["tol_hi"]) / 2.0
        if lo < mid < hi:
            pts.append(mid)
    ds = [_distance(p, rule) for p in pts]
    sts = {_status_point(d, band) for d in ds}
    st = sts.pop() if len(sts) == 1 else "unresolved"
    return st, min(ds), max(ds)


def check_pointer(o, base):
    flags = []
    kind, val, sha = o.get("pointer_kind"), (o.get("pointer_value") or ""), (o.get("pointer_sha256") or "")
    for h in (sha, val.split(":", 1)[1] if val.startswith("sha256:") else (val if kind == "sha256" else "")):
        if not h:
            continue
        h = h.lower()
        if not re.fullmatch(r"[0-9a-f]{64}", h):
            flags.append("POINTER_MALFORMED")
        elif h in PLACEHOLDER_HASHES or len(set(h)) == 1:
            flags.append("PLACEHOLDER_HASH")
    grounded = False
    if kind in (None, "none") or not val:
        flags.append("POINTER_MISSING")
    elif kind == "path":
        root = os.path.realpath(base or ".")
        p = os.path.realpath(os.path.join(root, val))
        if os.path.isabs(val) or os.path.commonpath([root, p]) != root:
            flags.append("POINTER_OUTSIDE_BASE")   # a record may only point at a file under its own base folder
        elif not os.path.isfile(p):
            flags.append("POINTER_UNRESOLVED")
        else:
            got = sha_file(p)
            if not sha:
                flags.append("POINTER_NO_HASH")
            elif got != sha.lower():
                flags.append("POINTER_HASH_MISMATCH")
            elif "PLACEHOLDER_HASH" not in flags:
                grounded = True
    else:
        flags.append("POINTER_UNRESOLVED")  # a bare hash or a url cannot be opened offline
    return grounded, sorted(set(flags))


def _num_or_none(v, where):
    if v is None:
        return None
    return _finite(v, where)


def _validate_numbers(rec):
    """every number a record carries in from outside is finite or null, and its pair is ordered (Grok NOTE-2 B-NaN:
    a NaN compares False with everything, so it passed every lo > hi check)."""
    r, p = rec.get("rule", {}) or {}, rec.get("partition", {}) or {}
    if r.get("sides") not in (None, "two_sided", "upper_only", "lower_only"):
        raise RecordError("BAD_ENUM rule.sides=%r" % r.get("sides"))
    tl, th = _num_or_none(r.get("tol_lo"), "rule.tol_lo"), _num_or_none(r.get("tol_hi"), "rule.tol_hi")
    band = _num_or_none(r.get("line_band"), "rule.line_band")
    if band is not None and band < 0:
        raise RecordError("BAD_NUMBER rule.line_band=%r (a band is not negative)" % band)
    ml, mh = _num_or_none(p.get("measured_lo"), "partition.measured_lo"), _num_or_none(p.get("measured_hi"), "partition.measured_hi")
    for a, b, where in ((tl, th, "rule.tol"), (ml, mh, "partition.measured")):
        if a is not None and b is not None and a > b:
            raise RecordError("BAD_INTERVAL %s [%g, %g] lo > hi" % (where, a, b))
    for i, d in enumerate(r.get("discarded") or []):
        el, eh = _num_or_none(d.get("effect_lo"), "discarded[%d].effect_lo" % i), _num_or_none(d.get("effect_hi"), "discarded[%d].effect_hi" % i)
        if (el is None) != (eh is None):
            raise RecordError("BAD_INTERVAL discarded[%d] has one end only" % i)
        if el is not None and el > eh:
            raise RecordError("BAD_INTERVAL discarded[%d] [%g, %g] lo > hi" % (i, el, eh))
    hops = rec.get("hops") or []
    if len(hops) > 12:
        raise RecordError("TOO_MANY_ROWS hops: %d > 12" % len(hops))
    for i, h in enumerate(hops):
        st = h.get("step")
        # Vibe NOTE-3 F11: step True passed as 1, NaN raised a raw ValueError, 100 or a huge integer made a malformed
        # record. A hop step is a whole number from 1 to 99 (two digits, HOP-STEP PIC 9(2))
        if isinstance(st, bool) or not isinstance(st, int) or not 1 <= st <= 99:
            raise RecordError("BAD_COUNT hops[%d].step=%r (a whole number from 1 to 99)" % (i, st))


def check(rec, base=None):
    """fill the computed fields (status, margins, restored, verdict) and the flags. Returns a new record."""
    rec = copy.deepcopy(rec)
    _validate_numbers(rec)
    flags = []
    grounded, pf = check_pointer(rec.get("origin", {}), base)
    flags += pf
    r = rec.get("rule", {})
    for k in ("set_by", "set_at", "dims_chosen_by"):
        if not r.get(k):
            flags.append("DISCRETION_UNRECORDED_" + k.upper())
    sides = r.get("sides")
    if sides == "two_sided" and (r.get("tol_lo") is None or r.get("tol_hi") is None or r["tol_lo"] >= r["tol_hi"]):
        flags.append("TOLERANCE_UNDEFINED")
    if sides == "upper_only" and (r.get("tol_hi") is None or r.get("tol_lo") is not None):
        flags.append("TOLERANCE_UNDEFINED")
    if sides == "lower_only" and (r.get("tol_lo") is None or r.get("tol_hi") is not None):
        flags.append("TOLERANCE_UNDEFINED")
    if sides is None:
        flags.append("TOLERANCE_UNDEFINED")
    if rec.get("kind") == "fix_claim" and r.get("tol_lo") is not None and r["tol_lo"] <= 0:
        flags.append("NO_GAIN_CLAIMED")  # WO-FIXCLAIM1 F3: the audit prints NOT_A_GAIN_CLAIM for this claim
    p = rec.setdefault("partition", {})
    restored = []
    verdict = "unresolved"
    if "TOLERANCE_UNDEFINED" not in flags and (p.get("measured_lo") is None or p.get("measured_hi") is None):
        flags.append("MEASURED_OPEN")
        for d in r.get("discarded", []):
            restored.append({"dimension": d["name"], "restored_lo": None, "restored_hi": None,
                             "restored_status": "void", "survives": "unresolved"})
    if "TOLERANCE_UNDEFINED" not in flags and p.get("measured_lo") is not None and p.get("measured_hi") is not None:
        st, m_lo, m_hi = classify(p["measured_lo"], p["measured_hi"], r)
        if p.get("status") and p["status"] != st:
            flags.append("STATUS_MISMATCH")
        p["status"], p["margin_lo"], p["margin_hi"] = st, round(m_lo, 2), round(m_hi, 2)
        side = p.get("label_side")
        if not side:
            flags.append("LABEL_SIDE_MISSING")
        elif st == "on_the_line":
            flags.append("ON_THE_LINE_COLLAPSED_TO_" + side.upper())
        elif st in ("inside", "outside") and st != side:
            flags.append("LABEL_CONTRADICTS_MEASURED")

        def survive(status):
            if status in ("void", "unresolved", "on_the_line"):
                return "unresolved"
            return "yes" if status == side else "no"

        all_lo = all_hi = 0.0
        any_known = False
        for d in r.get("discarded", []):
            if d.get("effect_lo") is None or d.get("tag") == "void":
                restored.append({"dimension": d["name"], "restored_lo": None, "restored_hi": None,
                                 "restored_status": "void", "survives": "unresolved"})
                continue
            lo_, hi_ = p["measured_lo"] - d["effect_hi"], p["measured_hi"] - d["effect_lo"]
            s2, _, _ = classify(lo_, hi_, r)
            restored.append({"dimension": d["name"], "restored_lo": round(lo_, 2), "restored_hi": round(hi_, 2),
                             "restored_status": s2, "survives": survive(s2)})
            all_lo += d["effect_lo"]
            all_hi += d["effect_hi"]
            any_known = True
        if any_known and len(r.get("discarded", [])) > 1:
            lo_, hi_ = p["measured_lo"] - all_hi, p["measured_hi"] - all_lo
            s2, _, _ = classify(lo_, hi_, r)
            restored.append({"dimension": "ALL_KNOWN", "restored_lo": round(lo_, 2), "restored_hi": round(hi_, 2),
                             "restored_status": s2, "survives": survive(s2)})
        if not r.get("discarded"):
            verdict = {"yes": "survives", "no": "flips"}.get(survive(st), "unresolved")
        elif any(x["survives"] == "no" for x in restored):
            verdict = "flips"
        elif all(x["survives"] == "yes" for x in restored) and survive(st) == "yes":
            verdict = "survives"
    else:
        p["status"] = p.get("status") or "unresolved"
    rec["restored"] = restored
    hops = rec.get("hops") or []
    if rec.get("hop_count") not in (None, len(hops)):
        flags.append("HOP_COUNT_MISMATCH")
    rec["hop_count"] = len(hops)
    for i, h in enumerate(hops):
        if h.get("step") != i + 1:
            flags.append("HOP_STEP_ORDER")
        if i and h.get("from_label") != hops[i - 1].get("to_label"):
            flags.append("HOP_CHAIN_BROKEN")
        if h.get("action") == "renamed" and not h.get("rechecked"):
            flags.append("RENAMED_UNCHECKED")
    if hops and rec.get("kind") == "label" and hops[-1].get("to_label") != rec.get("subject_text"):
        flags.append("LABEL_NOT_TRACED")
    for pl in rec.get("ai_pulls") or []:
        if not pl.get("check"):
            flags.append("PULL_NO_CHECK")
        if pl.get("tag") == "observed" and not pl.get("source"):
            flags.append("PULL_OBSERVED_NO_SOURCE")
        if not pl.get("drops"):
            flags.append("PULL_DROPS_UNNAMED")
    v = rec.setdefault("verdict", {})
    v["grounded"] = grounded
    v["unchecked_inheritance"] = any(not h.get("rechecked") for h in hops) if hops else False
    v["verdict"] = verdict
    flags = sorted(set(flags))
    v["flags"] = " ".join(flags)
    if len(v["flags"]) > 240:
        v["flags"] = v["flags"][:236] + " ..."
    return rec


# --------------------------------------------------------------------------- adapters
def lbt_received(raw, label_side):
    """Sidecar beside a converted LBT record (no wire-format change): the received criterion, window and collapse,
    word for word, and the two choices the conversion made that the record cannot show (GPT WO-FIXCLAIM1 S5, C2 and
    C6 CHANGE). The GTR record keeps one reading; this keeps the other open."""
    o, cut, part = raw["origin"], raw["cut_predicate"], raw["partition"]
    tol_txt, crit = o.get("tolerance_window", ""), cut.get("criterion", "")
    m_tol = re.match(r"\s*\u00b1\s*(\d+(?:\.\d+)?)", tol_txt)
    m_crit = re.search(r">\s*(\d+(?:\.\d+)?)", crit)
    diverge = None
    if m_tol and m_crit and "<" not in crit:
        t = float(m_tol.group(1))
        mv = re.match(r"\s*([+-]?\d+(?:\.\d+)?)", str(part.get("margin_value", "")))
        where = "measured value not readable"
        if mv:
            x = float(mv.group(1))
            where = ("this record (%s) is in the early band, where they disagree" % mv.group(1) if x < -t
                     else "this record (%s) is outside that band, where both agree" % mv.group(1))
        diverge = ("deviation below -%s (early): the criterion '%s' reads compliant, the window '%s' reads outside; "
                   "%s (DERIVED)" % (m_tol.group(1), crit, tol_txt, where))
    return {
        "trace_id": raw.get("trace_id"),
        "criterion_received": crit,
        "window_received": tol_txt,
        "collapsed_received": part.get("collapsed_to"),
        "label_text_received": raw.get("label_text"),
        "early_policy": "VOID" if diverge else "not needed",
        "readings_diverge": diverge,
        "label_side_used": label_side,
        "side_authority": "caller (the received collapsed_to did not say inside of what)",
        "credit": "fields named by GPT, WO-FIXCLAIM1 S5 C2/C6 (PROPOSED migration diff, sidecar form)",
    }


def from_lbt_v1(raw, label_side, effects=None, line_band=None, rule_record=None, ai_pulls=None):
    """Gemini LBT 1.0.0 JSON -> GTR, with as-received problems listed (C1-C8). Nothing is invented: what the
    record does not hold stays blank and is flagged by check()."""
    notes = []
    o, cut, part, prop = raw["origin"], raw["cut_predicate"], raw["partition"], raw["propagation"]
    ptr = o.get("raw_input_pointer", "")
    h = ptr.split(":", 1)[1] if ptr.startswith("sha256:") else ""
    if h in PLACEHOLDER_HASHES:
        notes.append("C1 raw_input_pointer is a placeholder hash (sha256 of a common word); kept as received, rejected by check")
    tol_txt, crit = o.get("tolerance_window", ""), cut.get("criterion", "")
    m_tol = re.match(r"\s*±\s*(\d+(?:\.\d+)?)", tol_txt)
    m_crit = re.search(r">\s*(\d+(?:\.\d+)?)", crit)
    sides, lo, hi = None, None, None
    if m_tol:
        sides, lo, hi = "two_sided", -float(m_tol.group(1)), float(m_tol.group(1))
        if m_crit and "<" not in crit:
            notes.append("C2 tolerance '%s' names two sides, criterion '%s' one; encoded as two_sided from the "
                         "tolerance window (the late side decides this record either way)" % (tol_txt, crit))
    elif m_crit:
        sides, hi = "upper_only", float(m_crit.group(1))
    notes.append("C3 discretion_level '%s' kept as discretion_at_cut; set_by, set_at, dims_chosen_by not in the "
                 "record (blank, flagged)" % cut.get("discretion_level"))
    mv = re.match(r"\s*([+-]?\d+(?:\.\d+)?)", str(part.get("margin_value", "")))
    measured = float(mv.group(1)) if mv else None
    if measured is not None:
        notes.append("C5 margin_value '%s' is the measured value; the margin is computed against the tolerance"
                     % part.get("margin_value"))
    notes.append("C6 collapsed_to '%s' for label '%s' did not say inside of what; label_side '%s' given by the "
                 "converter's caller" % (part.get("collapsed_to"), raw.get("label_text"), label_side))
    effects = effects or {}
    disc = []
    for dname in cut.get("discarded_dimensions", []):
        e = effects.get(dname)
        if e:
            disc.append({"name": dname, "effect_lo": e["lo"], "effect_hi": e["hi"], "tag": e["tag"], "source": e["source"]})
        else:
            disc.append({"name": dname, "effect_lo": None, "effect_hi": None, "tag": "void",
                         "source": "not in the record as received"})
    notes.append("C4 restored re-score added (computed by check)")
    hops = [{"step": t["step"], "agent_id": t["agent_id"], "action": t["action"], "from_label": t["from_label"],
             "to_label": t["to_label"], "rechecked": bool(t["rechecked_raw_pointer"])} for t in prop.get("transform_log", [])]
    rr = rule_record or {}
    rec = {
        "trace_id": raw["trace_id"], "schema_version": SCHEMA_VERSION, "kind": "label",
        "subject_text": raw["label_text"], "credit": CREDIT,
        "origin": {"observer_id": o.get("observer_id"), "observer_type": o.get("observer_type"),
                   "frame_context": o.get("frame_context"), "timestamp_utc": o.get("timestamp_utc"),
                   "pointer_kind": "sha256" if h else "none", "pointer_value": ptr or None,
                   "pointer_sha256": h or None},
        "rule": {"rule_id": cut.get("rule_id"), "set_by": rr.get("set_by"), "set_at": rr.get("set_at"),
                 "dims_chosen_by": rr.get("dims_chosen_by"),
                 "discretion_at_cut": cut.get("discretion_level") if cut.get("discretion_level") in ("deterministic", "judgment") else None,
                 "quantity": re.split(r"\s*[<>]", crit)[0].strip() or None, "unit": part.get("margin_unit"),
                 "sides": sides, "tol_lo": lo, "tol_hi": hi, "line_band": line_band,
                 "boundary_assumption": cut.get("boundary_assumption"), "discarded": disc},
        "partition": {"measured_lo": measured, "measured_hi": measured, "status": part.get("status"),
                      "label_side": label_side, "collision_notes": part.get("collision_notes")},
        "ai_pulls": ai_pulls or [],
        "hops": hops,
    }
    if prop.get("hop_count") != len(hops):
        notes.append("C7 hop_count %s but %d hops in transform_log" % (prop.get("hop_count"), len(hops)))
    return rec, notes


def from_fix_claim(out, claim_result, case_path, case, base):
    """a fix_claim_audit claim -> GTR. measured = the claimant's own count; discarded = the lines the claimant's count
    leaves out; restored = the cut re-run with each put back (ALL_KNOWN = the whole known boundary)."""
    c = claim_result
    led = c["ledger"]
    disc = []
    for row in led["rows"]:
        if row["claimant_counts"]:
            continue
        q = row["q"]
        if q.void:
            disc.append({"name": row["id"][:32], "effect_lo": None, "effect_hi": None, "tag": "void",
                         "source": ("VOID: " + ", ".join(row["void_vars"]))[:64]})
        else:
            sign = 1 if row["effect"] == "adds" else -1   # restoring a cost lowers the net; restoring a gain raises it
            lo, hi = sorted((sign * q.lo, sign * q.hi))
            disc.append({"name": row["id"][:32], "effect_lo": lo, "effect_hi": hi,
                         "tag": row["rests_on"].lower(), "source": ("line " + row["id"])[:64]})
    rel = os.path.relpath(case_path, base)
    sha = sha_file(case_path)
    cn = c.get("claimant_net")
    open_down = any(r["claimant_counts"] and r["q"].void and r["effect"] == "adds" for r in led["rows"])
    open_up = any(r["claimant_counts"] and r["q"].void and r["effect"] == "removes" for r in led["rows"])
    spec = next((x for x in case.get("claims", []) if x.get("id") == c["id"]), {})
    set_by = spec.get("set_by") or case.get("claim_set_by")
    set_at = spec.get("set_at") or case.get("claim_set_at")
    rec = {
        "trace_id": ("%s/%s/%s" % (out["case"], c["id"], out["scenario"]))[:32], "schema_version": SCHEMA_VERSION,
        "kind": "fix_claim", "subject_text": c["text"][:80], "credit": CREDIT,
        "origin": {"observer_id": (out["case"] or "")[:24], "observer_type": "rule",
                   "frame_context": (out.get("functional_unit") or "")[:40], "timestamp_utc": None,
                   "pointer_kind": "path", "pointer_value": rel, "pointer_sha256": sha},
        "rule": {"rule_id": c["id"][:24], "set_by": (set_by or "")[:40] or None,
                 "set_at": (set_at or "")[:20] or None,
                 "dims_chosen_by": "claimant's count (claimant_counts false)",
                 "discretion_at_cut": "deterministic", "quantity": c["measurand"][:40], "unit": c["unit"][:12],
                 "sides": "lower_only", "tol_lo": None if c["claim"].void else c["claim"].lo, "tol_hi": None,
                 "line_band": 0.0, "boundary_assumption": "claimant's count of lines", "discarded": disc},
        "partition": {"measured_lo": None if (cn is None or cn.void or open_down) else cn.lo,
                      "measured_hi": None if (cn is None or cn.void or open_up) else cn.hi,
                      "label_side": "inside", "collision_notes": ("whole-boundary ledger: " + c["ledger_verdict"])[:80]},
        "hops": [],
    }
    return rec


# --------------------------------------------------------------------------- cli
def main(argv):
    ap = argparse.ArgumentParser(description="GTR shared record: claim or label against ground")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("copybook")
    c = sub.add_parser("check"); c.add_argument("record"); c.add_argument("--base")
    l = sub.add_parser("lbt"); l.add_argument("raw"); l.add_argument("--effects"); l.add_argument("--base")
    f = sub.add_parser("fixclaim"); f.add_argument("case"); f.add_argument("--scenario")
    a = ap.parse_args(argv)
    if a.cmd == "copybook":
        sys.stdout.write(copybook())
    elif a.cmd == "check":
        rec = json.load(open(a.record, encoding="utf-8"))
        print(json.dumps(check(rec, a.base or os.path.dirname(os.path.abspath(a.record))), indent=1))
    elif a.cmd == "lbt":
        raw = json.load(open(a.raw, encoding="utf-8"))
        eff = json.load(open(a.effects, encoding="utf-8")) if a.effects else {}
        rec, notes = from_lbt_v1(raw, eff.get("label_side", "outside"), eff.get("effects"), eff.get("line_band"),
                                 eff.get("rule_record"), eff.get("ai_pulls"))
        rec = check(rec, a.base)
        print(json.dumps({"as_received_problems": notes, "record": rec, "cobol": encode(rec),
                          "received": lbt_received(raw, eff.get("label_side", "outside"))}, indent=1))
    elif a.cmd == "fixclaim":
        import fix_claim_audit as fca
        case = json.load(open(a.case, encoding="utf-8"))
        out = fca.audit(case, a.scenario)
        base = os.path.dirname(os.path.abspath(__file__))
        recs = [check(from_fix_claim(out, cr, os.path.abspath(a.case), case, base), base) for cr in out["claims"]]
        print(json.dumps(recs, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
