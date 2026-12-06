#!/usr/bin/env python3
"""chain.py -- run records, quote cache, transformation replay and dependency profiles over the
evidence store (Kimi cold-reader package: instrument 1, report 03; instrument 8, report 10).
Co-authored, CC0. Stdlib only, no network. Never executes a command from a record: replay uses
a fixed registry of byte operations only.

Status: PROPOSED. Passes its fixtures within tested scope. Not established: that a replayed
transformation is the right transformation (only that it is the declared one); that two runs
whose recorded dependencies differ fail independently (Knight and Leveson: independent
implementations still failed together); claim support, which stays a reader's job.

Events added to evidence.Store (same append-only log):
  RUN    run_id, runner, family, model, code, data [object shas], environment, seed,
         tests_ran (true | false | UNKNOWN), exit (int | UNKNOWN), output (object sha | MISSING)
  QUOTE  quote_id, quote, source (object sha), revision
  DERIVE may carry "recipe": {"op": <registry op>, "args": [...]} for replay

Verdicts (each its own layer; never summed):
  run        EXECUTED | EXECUTION_UNKNOWN (tests never ran or exit not recorded)
  quote      QUOTE_VERIFIED | QUOTE_NOT_FOUND | QUOTE_AMBIGUOUS | QUOTE_CACHE_ONLY
  transform  COMPUTATIONALLY_REPRODUCED | RERUN_MISMATCH | DESCRIBED_ONLY |
             TRANSFORMATION_INCOMPLETE | UNKNOWN_OP
  pair       SAME_CODE_RERUN | COMPUTATIONAL_REPRODUCTION | INDEPENDENT_IMPLEMENTATION |
             NEW_DATA_REPLICATION | DIFFERENT_DATA_AND_CODE | INDEPENDENCE_UNRESOLVED
  claim      always CLAIM_SUPPORT_NOT_CHECKED: whether a held quote entails a claim is a
             reader's judgement (fixture E-C1 stays NOT_IMPLEMENTED on purpose)
"""
import csv
import hashlib
import io

import evidence as ev

U = "UNKNOWN"
DIMS = ("data", "code", "model", "environment", "seed", "runner")


# ---- run records ------------------------------------------------------------------------
def run_verdict(run):
    """P-W1: a wrapper that failed before the tests ran is EXECUTION_UNKNOWN, never a pass or
    a fail of the tests."""
    if run.get("tests_ran") is not True or not isinstance(run.get("exit"), int):
        return "EXECUTION_UNKNOWN"
    return "EXECUTED"


# ---- quote cache ------------------------------------------------------------------------
def quote_verdict(store, q):
    """P-F1: a quote whose source bytes are not held is QUOTE_CACHE_ONLY; held, it must occur
    exactly once (repeated-quote case, Kimi WO-K12 step 8)."""
    src = q.get("source")
    if not src or store.byte_verdict(src) != "BYTE_PASS":
        return "QUOTE_CACHE_ONLY", "source bytes not held; full context not checked"
    data = (store.root / "objects" / src).read_bytes()
    needle = q.get("quote", "").encode("utf-8")
    if not needle:
        return "QUOTE_NOT_FOUND", "empty quote"
    n, i = 0, data.find(needle)
    while i != -1:
        n += 1
        i = data.find(needle, i + 1)
    if n == 0:
        return "QUOTE_NOT_FOUND", "not in held bytes"
    if n > 1:
        return "QUOTE_AMBIGUOUS", f"{n} occurrences"
    return "QUOTE_VERIFIED", "one occurrence in held bytes"


# ---- transformation replay --------------------------------------------------------------
def _op_lines(inputs, a, b):
    lines = inputs[0].split(b"\n")
    return b"\n".join(lines[a - 1:b])


def _op_column(inputs, col, delim=","):
    rows = csv.reader(io.StringIO(inputs[0].decode("utf-8")), delimiter=delim)
    return "\n".join(r[col] if col < len(r) else "" for r in rows).encode("utf-8")


OPS = {
    "lines": _op_lines,                      # args: [first, last], 1-based inclusive
    "column": _op_column,                    # args: [index] or [index, delimiter]
    "concat": lambda inputs: b"".join(inputs),
    "strip_cr": lambda inputs: inputs[0].replace(b"\r\n", b"\n"),
}


def transform_verdict(store, derive):
    out = derive.get("output")
    held = [i for i in derive.get("inputs", []) if store.byte_verdict(i) == "BYTE_PASS"]
    if len(held) != len(derive.get("inputs", [])):
        return "TRANSFORMATION_INCOMPLETE", "an input is not held; no guessed ancestry"
    recipe = derive.get("recipe")
    if not recipe:
        return "DESCRIBED_ONLY", "no replayable recipe; the activity is a description"
    op = OPS.get(recipe.get("op"))
    if op is None:
        return "UNKNOWN_OP", f"{recipe.get('op')!r} not in {sorted(OPS)}"
    data = [(store.root / "objects" / i).read_bytes() for i in derive["inputs"]]
    got = hashlib.sha256(op(data, *recipe.get("args", []))).hexdigest()
    if got == out:
        return "COMPUTATIONALLY_REPRODUCED", "replay matches; not an independent observation"
    return "RERUN_MISMATCH", f"replay gives {got[:12]}, record says {str(out)[:12]}"


# ---- dependency profile (report 10) -----------------------------------------------------
def _unknown(v):
    # GPT WO-X10 C3-2: a whitespace-only value is empty after stripping, so unknown
    return v in (None, "", U) or (isinstance(v, str) and v.strip().upper() in ("", U))


HEX = set("0123456789abcdef")


def _is_sha(v):
    return isinstance(v, str) and len(v) == 64 and set(v.lower()) <= HEX


def _norm(v):
    """Indus WO-X11 D4: an object sha in upper case was read as a second object."""
    if _is_sha(v):
        return v.lower()
    return v.strip() if isinstance(v, str) else v


def _same(store, dim, a, b):
    va, vb = a.get(dim, U), b.get(dim, U)
    if _unknown(va) or _unknown(vb):
        return None
    if dim == "data":
        # GPT WO-X8 B3: ["UNKNOWN"] inside the list was read as a new source
        if not va or not vb or any(_unknown(x) for x in list(va) + list(vb)):
            return None
        va, vb = [_norm(x) for x in va], [_norm(x) for x in vb]
        # GPT WO-X11 D4: one unheld data sha on both runs read as shared held data
        # (COMPUTATIONAL_REPRODUCTION); data that is not held cannot be shown the same
        if any(store.byte_verdict(x) != "BYTE_PASS" for x in va + vb):
            return None
        if all(any(store.same_lineage(x, y) for y in vb) for x in va) and \
                all(any(store.same_lineage(y, x) for x in va) for y in vb):
            return True
        # Kimi WO-X8 B3: no DERIVE record linking two objects is not evidence they are
        # different sources. "Different" needs every object to carry an origin (an ACQUIRE, or
        # a DERIVE from an acquired ancestor); otherwise the lineage edge is unknown.
        if all(_has_origin(store, x) for x in list(va) + list(vb)):
            # Kimi WO-X10 C3: two acquisitions that name one source (same requested or observed
            # identifier) with different bytes are re-extractions or versions; which is unknown
            if any(_named_sources(store, x) & _named_sources(store, y) for x in va for y in vb):
                return None
            # GPT WO-X12 C1: an acquisition that names no identifier cannot show it is a
            # different source from another
            if any(not _named_sources(store, x) for x in list(va) + list(vb)):
                return None
            return False
        return None
    if dim == "code":
        # Indus WO-X10 C3: a code value that is an object sha must be held to count as known;
        # a sha that resolves to nothing was read as the same code. Labels such as
        # path@commit are compared as labels (pair_profile reports code_basis).
        for v in (va, vb):
            if _is_sha(v) and store.byte_verdict(v.lower()) != "BYTE_PASS":
                return None
    # Kimi WO-X10 C3 probe: a trailing space made one label two; Indus WO-X11: case of a sha
    return _norm(va) == _norm(vb)


def _named_sources(store, h):
    """Identifiers the OK acquisitions of h (or of its acquired ancestors) name."""
    objs = {h} | {i for i, _, _ in store.lineage(h)}
    return {str(e.get(k)).strip() for e in store.events("ACQUIRE")
            if e.get("object") in objs and e.get("outcome") == "OK"
            for k in ("requested", "observed") if e.get(k)}


def _acquired_ok(store, h):
    return any(e.get("object") == h and e.get("outcome") == "OK" for e in store.events("ACQUIRE"))


def _has_origin(store, h):
    # GPT WO-X10 C3-1: a BLOCKED or MISSING acquisition is not an origin, and an object whose
    # bytes are not held cannot be shown to be a different source
    if store.byte_verdict(h) != "BYTE_PASS":
        return False
    if _acquired_ok(store, h):
        return True
    return any(_acquired_ok(store, i) for i, _, _ in store.lineage(h))


def pair_profile(store, a, b):
    """What two runs share and what differs; the class says which errors the second run can
    check. A dimension not recorded on either run is an unknown edge, never independent.
    code_basis: BYTES (both code values are held object shas) | LABEL (compared as written, e.g.
    path@commit; a label is not checked against bytes) | UNKNOWN."""
    same = {d: _same(store, d, a, b) for d in DIMS}
    unknown = [d for d, v in same.items() if v is None]
    if unknown and any(d in unknown for d in ("data", "code")):
        cls = "INDEPENDENCE_UNRESOLVED"
    elif same["data"] and same["code"]:
        # Indus WO-X8 B3: an unrecorded runner was read as a different runner
        if same["runner"] is None:
            cls = "INDEPENDENCE_UNRESOLVED"
        else:
            cls = "SAME_CODE_RERUN" if same["runner"] else "COMPUTATIONAL_REPRODUCTION"
    elif same["data"]:
        cls = "INDEPENDENT_IMPLEMENTATION"
    elif same["code"]:
        cls = "NEW_DATA_REPLICATION"
    else:
        cls = "DIFFERENT_DATA_AND_CODE"
    checks = {
        "SAME_CODE_RERUN": "accidental state differences only",
        "COMPUTATIONAL_REPRODUCTION": "consistency under the same inputs and code; not a new observation",
        "INDEPENDENT_IMPLEMENTATION": "implementation errors; NOT the shared source's correctness",
        "NEW_DATA_REPLICATION": "the result on new data; the shared method's errors remain",
        "DIFFERENT_DATA_AND_CODE": "both data and code varied; shared assumptions may remain",
        "INDEPENDENCE_UNRESOLVED": "nothing can be claimed until the unknown edges are recorded",
    }[cls]
    code_basis = ("UNKNOWN" if "code" in unknown else
                  "BYTES" if _is_sha(a.get("code")) and _is_sha(b.get("code")) else "LABEL")
    return {"class": cls, "code_basis": code_basis, "shared": [d for d, v in same.items() if v],
            "differs": [d for d, v in same.items() if v is False],
            "unknown": unknown, "checks": checks + _caveats(cls, unknown, a, b),
            # Grok, Indus WO-X12: a reader of `class` alone got the stronger sentence; `complete`
            # is False whenever any edge is unknown, whatever the class
            "complete": not unknown}


def _caveats(cls, unknown, a, b):
    """Kimi and Indus WO-X11 D4: an edge disclosed in `unknown` or code_basis was silent in the
    class text. Say it in the checks line too."""
    out = ""
    # Kimi WO-X12 C-5: the caveat covered two classes only; it now covers every resolved class
    if cls != "INDEPENDENCE_UNRESOLVED":
        other = [d for d in ("seed", "environment", "model", "runner") if d in unknown]
        if other:
            out += (f"; unknown: {', '.join(other)} (a run can differ for these reasons; this class "
                    "does not rule them out)")
        if cls in ("SAME_CODE_RERUN", "COMPUTATIONAL_REPRODUCTION") and \
                not (_is_sha(a.get("code")) and _is_sha(b.get("code"))):
            out += "; code compared by label only, not by bytes"
    return out


def unique_counts(store, runs):
    """Counts per dimension, never summed into an independence score."""
    out = {}
    for d in DIMS:
        vals = [r.get(d, U) for r in runs]
        known = [v for v in vals if v not in (None, "", U)]
        if d == "data":
            groups = []
            for v in known:
                for g in groups:
                    if _same(store, "data", {"data": v}, {"data": g[0]}):
                        g.append(v)
                        break
                else:
                    groups.append([v])
            n = len(groups)
        else:
            n = len({str(v) for v in known})
        out[d] = {"distinct": n, "unknown": len(vals) - len(known)}
    return out


def claim_verdict(store, quote_event):
    """Source layer and claim layer kept apart: a verified quote is SOURCE_VALID, and support
    of the claim stays CLAIM_SUPPORT_NOT_CHECKED."""
    qv, why = quote_verdict(store, quote_event)
    src = "SOURCE_VALID" if qv == "QUOTE_VERIFIED" else qv
    return src, "CLAIM_SUPPORT_NOT_CHECKED", why
