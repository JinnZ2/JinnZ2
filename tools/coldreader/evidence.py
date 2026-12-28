#!/usr/bin/env python3
"""evidence.py -- an append-only evidence store and its provenance / dependency views
(milestone M1 of Kimi's cold-reader package, instruments 1 and 8). Co-authored, CC0.
Stdlib only, no network.

Status: PROPOSED prototype. Passes its fixtures within tested scope. Not established: that
the verdicts below are complete; that any held object is what its acquisition record says
(identity is never authenticated here, only counted); that two families agreeing makes a
claim true.

Layout under a store root:
  objects/<sha256>        held bytes, written once, never changed
  events.jsonl            one JSON event per line, appended, never rewritten

Events (field "type"):
  ACQUIRE   object, requested (identifier or URL), observed (URL actually served),
            runner, family, date, outcome (OK | BLOCKED | MISSING)
  DERIVE    inputs [objects], output, activity (what was done), runner, family
  RETURN    return_id, object, work_order, runner, family, addressee, relay
  ROUTE     claim, route_id, return_id, family, work_order, writer_family

Verdicts are layered and never merged (Kimi package 03: byte integrity, source identity,
attribution and support are separate questions):
  byte      BYTE_PASS | BYTE_FAIL | ORIGINAL_MISSING
  source    RETRIEVED_BY_n_FAMILIES | MIRROR_SOURCE | DERIVED_FROM_ACQUIRED |
            SELF_SUPPLIED | BLOCKED | UNKNOWN
  routes    ELIGIBLE_AND_COUNTED | INELIGIBLE_DUPLICATE | INELIGIBLE_WRITER |
            INELIGIBLE_FAMILY | INVALID_RETURN | UNRESOLVED_IDENTITY
"""
import hashlib
import json
from pathlib import Path
from urllib.parse import urlparse

FAMILY = {"ANTHROPIC", "OPENAI", "SARVAM", "MOONSHOT", "XAI", "GOOGLE", "DEEPSEEK",
          "ZHIPU", "MISTRAL", "META"}
TYPES = {"ACQUIRE", "DERIVE", "RETURN", "ROUTE", "RUN", "QUOTE"}  # RUN, QUOTE: chain.py


def sha256(data):
    return hashlib.sha256(data).hexdigest()


class Store:
    def __init__(self, root):
        self.root = Path(root)
        (self.root / "objects").mkdir(parents=True, exist_ok=True)
        self.log = self.root / "events.jsonl"
        self.log.touch(exist_ok=True)

    # ---- writing: objects once, events appended -------------------------------------
    def put(self, data):
        h = sha256(data)
        f = self.root / "objects" / h
        if not f.exists():
            tmp = f.with_suffix(".tmp")
            tmp.write_bytes(data)
            tmp.rename(f)
        return h

    def add(self, event):
        if event.get("type") not in TYPES:
            raise ValueError(f"event type {event.get('type')!r} not in {sorted(TYPES)}")
        with self.log.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(event, sort_keys=True) + "\n")

    def events(self, kind=None):
        out = []
        for line in self.log.read_text(encoding="utf-8").splitlines():
            if line.strip():
                e = json.loads(line)
                if kind is None or e["type"] == kind:
                    out.append(e)
        return out

    # ---- layer 1: bytes -------------------------------------------------------------
    def byte_verdict(self, h):
        f = self.root / "objects" / h
        if not f.exists():
            return "ORIGINAL_MISSING"
        return "BYTE_PASS" if sha256(f.read_bytes()) == h else "BYTE_FAIL"

    # ---- layer 2: where the bytes came from -------------------------------------------
    def source_verdict(self, h):
        acq = [e for e in self.events("ACQUIRE") if e.get("object") == h]
        if not acq:
            # pilot run 1: the PP 820 extract read SELF_SUPPLIED although it was derived
            # from an acquired PDF. A derived object reports where its ancestors came from.
            anc = [(i, a) for i, a, _ in self.lineage(h)]
            src = [(i[:12], a, self.source_verdict(i)[0]) for i, a in anc
                   if any(e.get("object") == i for e in self.events("ACQUIRE"))]
            if src:
                return "DERIVED_FROM_ACQUIRED", src
            return "SELF_SUPPLIED", []
        ok = [e for e in acq if e.get("outcome") == "OK"]
        if not ok:
            return ("BLOCKED" if any(e.get("outcome") == "BLOCKED" for e in acq)
                    else "UNKNOWN"), acq
        fams = sorted({e.get("family") for e in ok if e.get("family") in FAMILY})
        hosts = {(urlparse(e.get("requested", "")).netloc, urlparse(e.get("observed", "")).netloc)
                 for e in ok}
        notes = [f"{a} served by {b}" for a, b in hosts if a and b and a != b]
        if notes and all(a != b for a, b in hosts if a and b):
            return "MIRROR_SOURCE", notes
        return f"RETRIEVED_BY_{len(fams)}_FAMILIES", fams

    # ---- lineage: what an object came from -------------------------------------------
    def lineage(self, h, seen=None):
        """All ancestors through DERIVE events; an input never held is reported MISSING."""
        seen = set() if seen is None else seen
        out = []
        for e in self.events("DERIVE"):
            if e.get("output") == h:
                for i in e.get("inputs", []):
                    if i in seen:
                        continue
                    seen.add(i)
                    state = self.byte_verdict(i)
                    out.append((i, e.get("activity"), state))
                    out += self.lineage(i, seen)
        return out

    def same_lineage(self, a, b):
        """Two objects share an observation if either descends from the other or both from
        one ancestor; then two labels are one source, not two."""
        la = {a} | {x for x, _, _ in self.lineage(a)}
        lb = {b} | {x for x, _, _ in self.lineage(b)}
        return bool(la & lb)

    # ---- layer 3: routes (Kimi package 10, check order 1-7) ---------------------------
    def route_verdicts(self, writer_family):
        routes = self.events("ROUTE")
        returns = {e["return_id"]: e for e in self.events("RETURN")}
        out = {}
        # 1-2: register every route's return object before judging any route
        users = {}
        for r in routes:
            ret = returns.get(r.get("return_id"))
            if ret:
                users.setdefault(ret["object"], []).append(r["route_id"])
        # writer set: declared, never derived from a field that can be blanked
        writers = {writer_family} if writer_family in FAMILY else set()
        counted = {}
        for r in routes:
            rid, ret = r["route_id"], returns.get(r.get("return_id"))
            fam = r.get("family")
            if not ret or self.byte_verdict(ret["object"]) != "BYTE_PASS":
                out[rid] = ("INVALID_RETURN", "return not held or bytes changed")
            elif len(users[ret["object"]]) > 1:
                out[rid] = ("INELIGIBLE_DUPLICATE", f"return also backs {users[ret['object']]}")
            elif fam not in FAMILY:
                out[rid] = ("INELIGIBLE_FAMILY", f"{fam!r} not in vocabulary")
            elif not writers:
                out[rid] = ("UNRESOLVED_IDENTITY", "writer family not declared")
            elif fam in writers:
                out[rid] = ("INELIGIBLE_WRITER", f"{fam} wrote the record")
            elif ret.get("runner_family", ret.get("family")) != fam:
                out[rid] = ("UNRESOLVED_IDENTITY", f"route says {fam}, return says "
                                                   f"{ret.get('family')}")
            elif r.get("work_order") != ret.get("work_order"):
                out[rid] = ("UNRESOLVED_IDENTITY", "route and return name different orders")
            elif fam in counted:
                out[rid] = ("INELIGIBLE_DUPLICATE", f"family {fam} counted by {counted[fam]}")
            else:
                counted[fam] = rid
                out[rid] = ("ELIGIBLE_AND_COUNTED", "attribution self-reported, not "
                                                    "authenticated")
        return out
