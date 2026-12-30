#!/usr/bin/env python3
"""record_trace.py - TN29 record-deviation trace (JinnZ2 dispatch/TOOL_NEEDS.md TN29; owner, voice 2026-12-14).
Python 3 stdlib only; no network; runs on a phone.
written by: Claude (claude-opus-5-5) · TN29 build · 2026-12-14 · co-authored, CC0

The need (owner, voice 2026-12-14, from the Cloquet match mill worked case,
projects/field-notes/cloquet-match-mill-worked-case.md): "maybe we should make a tool for working with industries or
aspects that have ... deviations from what is in the data". A field account from a worker, operator or field
observer departs from what the documented record says (or what a reader assumes the record says). Readers tend to
discount the account as anecdote, often with a one-line date or summary. This tool turns the observed deviation
into a trace that runs through a fixed set of record layers, so every layer is either filled with provenance or
left open with who could fill it.

Tags (one per entry, the worked case's set):
  OBSERVED    field account; needs channel (worker | operator | field) and observer (a role, never a name)
  DOCUMENTED  public record; needs source (and, in the statute layer, source_kind primary_text)
  DERIVED     follows from named entries; needs from: [entry ids]
  GAP         searched, no record found; needs searched: [...] and fill_by: [who or what could fill it]
  VOID        not yet looked at; kept, never dropped; fill_by and where_to_look come from the layer if empty

Layers (fixed order; every one is printed, an empty one as a VOID slot):
  statute              the act's own words; read for what it BANNED vs TAXED vs REGISTERED vs left alone
  regulatory           hazmat / DOT registrations, OSHA, EPA TRI, state inventories, agency studies
  trade                trade-relief petitions, import manifests (incl. names stripped for confidentiality), exports
  ownership            ownership, sale and trademark chain
  labor                WARN notices, NLRB, union records, workforce accounts of terms
  press_community      local press, community effect
  practice_knowledge   holders of oral or practice knowledge; process chemistry; what was never written down
  logistics            supply distance and transport rules (in-house manufacture can be forced by transport)

Rules the tool enforces (check):
  - a missing record never counts as disproof: GAP or VOID with relation "contradicts" is ABSENCE_AS_DISPROOF;
    the deviation status counts only DOCUMENTED / OBSERVED / DERIVED entries that say "contradicts"
  - a DERIVED entry with no DOCUMENTED entry under it restates an account: it never corroborates one (D3)
  - records on one side and a record or another account on the other give MIXED; another account alone gives
    ACCOUNTS_DIFFER. Neither is closed by precedence (D6)
  - a statute entry is read for banned vs taxed vs registered vs authorizes vs not_prohibited (STATUTE_UNSPLIT
    otherwise) and from the act's text (STATUTE_SUMMARY if source_kind is summary). A key that is banned and also in
    another bucket is STATUTE_KEY_CONFLICT (D7, D11)
  - every entry carries its provenance (NO_ID, NO_SOURCE, NO_CHANNEL, NO_OBSERVER, NO_BASIS, NO_FILLER, NO_SEARCH)
  - a DERIVED entry must rest on a record or an account: DERIVED_CYCLE if it rests on itself, DERIVED_FROM_ABSENCE
    if it rests on a GAP or VOID slot; either way it is not counted toward any status (WO-RECTRACE1 B4, B5)
  - every key a default claim asserts ended must be read in the statute (DEFAULT_CLAIM_KEY_UNREAD otherwise, with a
    near-match hint), so a typo cannot silently become NOT_IN_ACT and strengthen the verdict (WO-RECTRACE1 B7)
  - unfilled slots are VOID, never dropped (DROPPED_LAYER when a case holds no entry at all for a layer)
  - no thresholds are set by the tool; distances are reported, not judged. Coordinates off the globe or not numbers
    are LOGISTICS_BAD_COORDS; VOID for both is an open slot, not a problem (D9, D10)
  - a trace whose check fails says so above the status (D12)
  D3 to D12 are the breaks GPT left open in WO-RECTRACE1 (dispatch/BUS_LOG.md, 2026-12-14)

Default-claim correction (the 1912 pattern): a case may hold the record-side claim used to dismiss the account
(e.g. "white phosphorus ended in 1912") with the items it asserts ended, as keys into the statute reading. Each key
is classified BANNED | TAXED | REGISTERED | AUTHORIZED | NOT_PROHIBITED | NOT_IN_ACT, or CONFLICT when it is banned
and also in another bucket. If any asserted item is clearly not BANNED, the verdict is CLAIM_EXCEEDS_STATUTE (DERIVED
from the statute entry); all BANNED -> CLAIM_MATCHES_STATUTE; a CONFLICT that decides it, or no statute entry read from
the act's own text -> NOT_EVALUABLE (D7, D8).

Optional blocks (added 2026-12-14 with the second worked case, the Midwest diesel trace):
  measurand    pin the quantity the deviation is about before reading any number: quantity (what is counted),
               not (what is NOT the measure, e.g. price, futures, crude), basis (entry ids). MEASURAND_UNPINNED
               if the quantity is blank.
  corrections  reader errors and figure checks, kept in the record instead of erased: reader_claim, correction,
               by, kind (reader_default | figure), basis (entry id), rule (what a later reader should do).
               A reader_default correction must rest on an OBSERVED or DOCUMENTED entry (CORRECTION_NO_BASIS).
  stock_flow   stored stock that perishes is a hidden flow, not a one-time fill: it has to be cycled.
               draw per year = stored volume / turnover time. With the volume VOID the draw is still stated, in
               stored volumes (tank-volumes) per year. turnover rows: label, min_years, max_years, tag, basis.
               parts (optional): the pieces of the draw, e.g. one-time fill, turnover draw, refills after events.
  field_sensors who stands closest to the physical event and sees it before any report or price does (owner,
               voice 2026-12-14: "mark that as a possible sensor to use. Try to find the people that are delivering
               directly to it and see what is really happening on the ground"). Each: who (a role, never a name),
               stands_at, sees (the pre-markers), tag GAP (named, no direct reading yet; needs fill_by) or OBSERVED
               (needs reading: an OBSERVED entry id). SENSOR_INCOMPLETE / SENSOR_BAD_TAG / SENSOR_NO_FILLER /
               SENSOR_NO_READING. A list: a trace can name several positions, each with closeness (1 = closest
               to the physical event) and event (what it stands closest to); printed in closeness order.
               SENSOR_NO_ORDER when two or more sensors lack a closeness rank.
               reads (optional): what the sensor measures as drift against its own past, not one-off events:
               measure, kind (rate | tolerance | other), baseline {value, when}, now {value, when}, tag (GAP until
               read, then OBSERVED with both values). When a tolerance read has widened and a rate read has risen,
               the trace reports DRIFT_HIDDEN_BY_TOLERANCE (DERIVED): the official pass rate hides the drift.
               SENSOR_READ_INCOMPLETE when a read lacks a measure, or is OBSERVED without both values.

usage:
  python3 record_trace.py new --observed TEXT --channel worker|operator|field --observer ROLE --conditions TEXT
                              --facility F --industry I --place P --time T [--out CASE.json]
  python3 record_trace.py check CASE.json             exit 0 OK / 1 PROBLEMS
  python3 record_trace.py trace CASE.json [--json]    the trace scaffold, layer by layer, then the chain
exit: 0 OK · 1 problems found · 2 usage error
"""
import argparse
import difflib
import json
import math
import os
import re
import sys

SCHEMA = "jinnz2/record_trace/1"
TAGS = ("OBSERVED", "DOCUMENTED", "DERIVED", "GAP", "VOID")
CHANNELS = ("worker", "operator", "field")
RELATIONS = ("supports", "consistent", "contradicts", "context")
BUCKETS = ("banned", "taxed", "registered", "authorizes", "not_prohibited")
ACT_SAYS = {b: b.upper() for b in BUCKETS}
ACT_SAYS["authorizes"] = "AUTHORIZED"

LAYERS = (
    ("statute", "governing statute text (the act's own words, not a summary)",
     ["Statutes at Large", "US Code / CFR text", "state session laws"],
     ["law library", "Congress.gov / govinfo statute volumes"]),
    ("regulatory", "regulatory filings",
     ["DOT/PHMSA hazmat registrations and packaging approvals (M-numbers)", "OSHA inspections and citations",
      "EPA TRI filings", "state Tier II / emergency inventories", "fire pre-plans", "agency field studies"],
     ["state emergency response commission", "local fire department", "agency FOIA office"]),
    ("trade", "trade, import and export records",
     ["DOL trade-adjustment petitions (TA-W) and case files", "bills of lading / import manifests (names may be "
      "stripped for confidentiality)", "export records for machinery", "the brand's current country of origin"],
     ["DOL/ETA FOIA request", "paid trade data", "importing country's customs data"]),
    ("ownership", "ownership and trademark chain",
     ["sale and acquisition notices", "trademark assignment records", "corporate filings"],
     ["trademark office records", "state corporate registry"]),
    ("labor", "labor and union records",
     ["WARN notices", "NLRB cases", "union local records", "local papers on terms and closings"],
     ["the workforce", "union local", "state workforce agency"]),
    ("press_community", "local press and community effect",
     ["local and public-radio press", "city and county tax base, population, business closures"],
     ["city and county records", "local historical society"]),
    ("practice_knowledge", "holders of oral or practice knowledge",
     ["workforce accounts (comp room, QC, maintenance, operators)", "process chemistry references", "patents",
      "safety data sheets by year"],
     ["the workforce (OBSERVED channel)", "retired operators", "trade associations"]),
    ("logistics", "supply distance and transport rules",
     ["producer locations for each input", "hazmat transport rules for each input (mode, packaging)",
      "carrier and purchasing records"],
     ["plant purchasing records", "producer customer lists", "carrier records"]),
)
LAYER_IDS = tuple(l[0] for l in LAYERS)


def _norm(s):
    return re.sub(r"[\s\-_]+", " ", str(s)).strip().lower()


def _blank(v):
    if isinstance(v, str):
        return v.strip().upper() in ("", "VOID", "UNKNOWN")
    return v is None or (isinstance(v, (list, dict)) and not v)


def entries(case):
    """Every entry in the case, in order, with its node id."""
    for node in case.get("nodes", []):
        for e in node.get("entries", []):
            yield node.get("node"), e


# ---------------------------------------------------------------- derivation grounding

def derivation_faults(case):
    """{DERIVED entry id: fault} for every DERIVED entry that does not rest on a record or an account.
    CYCLE: it rests on itself, directly or through other DERIVED entries.
    ABSENCE: it rests on a GAP or VOID slot, directly or through other DERIVED entries (absence laundered).
    MISSING: a basis id is not in the case. Grounded entries (all bases DOCUMENTED / OBSERVED, or DERIVED from
    those) are not listed. A faulted entry never counts toward a status."""
    by_id = {e.get("id"): e for _, e in entries(case)}
    memo = {}

    def walk(eid, path):
        if eid in memo:
            return memo[eid]
        e = by_id.get(eid)
        if e is None:
            return "MISSING"
        tag = e.get("tag")
        if tag in ("GAP", "VOID"):
            return "ABSENCE"
        if tag != "DERIVED":
            return None
        if eid in path:
            return "CYCLE"
        frm = e.get("from") or []
        faults = [walk(f, path | {eid}) for f in frm]
        out = next((k for k in ("CYCLE", "ABSENCE", "MISSING") if k in faults), None)
        memo[eid] = out
        return out

    found = {}
    for eid, e in by_id.items():
        if e.get("tag") == "DERIVED" and e.get("from"):
            memo.clear()
            f = walk(eid, frozenset())
            if f:
                found[eid] = f
    return found


def account_only(case):
    """Ids of DERIVED entries with no DOCUMENTED entry anywhere under them. They restate a field account, so they
    count the way an account does: never as a record (WO-RECTRACE1 D3)."""
    by_id = {e.get("id"): e for _, e in entries(case)}

    def has_record(eid, path):
        e = by_id.get(eid) or {}
        if e.get("tag") != "DERIVED" or eid in path:
            return e.get("tag") == "DOCUMENTED"
        return any(has_record(f, path | {eid}) for f in e.get("from") or [])

    return {eid for eid, e in by_id.items() if e.get("tag") == "DERIVED" and not has_record(eid, frozenset())}


# ---------------------------------------------------------------- statute reading

def act_says(st):
    """{normalized key: (label, first item)} from a statute entry's reading. A key that is banned and also in another
    bucket is CONFLICT: the tool holds no scope or date to tell the two apart (D7). Other double readings, such as
    taxed and registered, are both true at once and are printed together."""
    held = {}
    for b in BUCKETS:
        for it in ((st or {}).get("reading") or {}).get(b) or []:
            held.setdefault(_norm(it.get("key")), []).append((b, it))
    out = {}
    for k, rows in held.items():
        bs = list(dict.fromkeys(b for b, _ in rows))
        label = "CONFLICT" if "banned" in bs and len(bs) > 1 else "+".join(ACT_SAYS[b] for b in bs)
        out[k] = (label, rows[0][1])
    return out


def statute_read(st):
    """True when the entry is the act itself, read: a DOCUMENTED statute entry, primary text, with a reading (D8)."""
    return bool(st) and st.get("layer") == "statute" and st.get("tag") == "DOCUMENTED" and \
        st.get("source_kind") == "primary_text" and bool(act_says(st))


# ---------------------------------------------------------------- check

def check(case):
    """List of problems (strings). Empty list = OK."""
    probs = []
    if case.get("schema") != SCHEMA:
        probs.append(f"SCHEMA expected {SCHEMA}")
    dev = case.get("deviation", {})
    if _blank(dev.get("observed")):
        probs.append("DEVIATION no observed text")
    if dev.get("channel") not in CHANNELS:
        probs.append(f"DEVIATION channel must be one of {CHANNELS}")
    for k in ("facility", "industry", "place", "time"):
        if k not in case.get("scope", {}):
            probs.append(f"SCOPE missing {k} (write VOID if unknown, never drop it)")
    ids = {e.get("id") for _, e in entries(case)}
    seen, layers_held = set(), set()
    for n, (node, e) in enumerate(entries(case), 1):
        eid = e.get("id")
        if _blank(eid):
            eid = f"(entry {n}, node {node})"
            probs.append(f"NO_ID {eid}: nothing can rest on an entry that has no id")
        elif eid in seen:
            probs.append(f"DUPLICATE_ID {eid}")
        seen.add(eid)
        tag, layer = e.get("tag"), e.get("layer")
        if tag not in TAGS:
            probs.append(f"BAD_TAG {eid} {tag}")
            continue
        if layer not in LAYER_IDS:
            probs.append(f"UNKNOWN_LAYER {eid} {layer}")
        else:
            layers_held.add(layer)
        if _blank(e.get("text")) and tag != "VOID":
            probs.append(f"NO_TEXT {eid}")
        rel = e.get("relation", "context")
        if rel not in RELATIONS:
            probs.append(f"BAD_RELATION {eid} {rel}")
        if tag in ("GAP", "VOID") and rel in ("contradicts", "supports"):
            probs.append(f"ABSENCE_AS_DISPROOF {eid}: a {tag} slot cannot {rel} the account; absence is open"
                         if rel == "contradicts" else
                         f"ABSENCE_AS_SUPPORT {eid}: a {tag} slot cannot support the account either")
        if tag == "DOCUMENTED" and _blank(e.get("source")):
            probs.append(f"NO_SOURCE {eid}")
        if tag == "OBSERVED":
            if e.get("channel") not in CHANNELS:
                probs.append(f"NO_CHANNEL {eid}")
            if _blank(e.get("observer")):
                probs.append(f"NO_OBSERVER {eid} (a role, never a name)")
        if tag == "DERIVED":
            frm = e.get("from") or []
            if not frm:
                probs.append(f"NO_BASIS {eid}")
            for f in frm:
                if f not in ids:
                    probs.append(f"BASIS_NOT_FOUND {eid} -> {f}")
        if tag == "GAP":
            if _blank(e.get("fill_by")):
                probs.append(f"NO_FILLER {eid}")
            if _blank(e.get("searched")):
                probs.append(f"NO_SEARCH {eid} (GAP = searched, none found; unsearched is VOID)")
        if layer == "statute" and tag == "DOCUMENTED":
            if e.get("source_kind") != "primary_text":
                probs.append(f"STATUTE_SUMMARY {eid}: read the act's own text (source_kind primary_text)")
            reading = e.get("reading") or {}
            if not any(reading.get(b) for b in BUCKETS):
                probs.append(f"STATUTE_UNSPLIT {eid}: say what it banned, taxed, registered, authorizes, left alone")
            for k, (label, _it) in act_says(e).items():
                if label == "CONFLICT":
                    probs.append(f"STATUTE_KEY_CONFLICT {eid} {k}: banned and also in another bucket; split the key by "
                                 "scope or date")
    for lid in LAYER_IDS:
        if lid not in layers_held:
            probs.append(f"DROPPED_LAYER {lid}: hold at least a VOID slot")
    dc = case.get("default_claim")
    if dc:
        st = {e.get("id"): e for _, e in entries(case)}.get(dc.get("statute_entry"))
        if not st:
            probs.append("DEFAULT_CLAIM statute_entry not found")
        elif not statute_read(st):
            probs.append(f"DEFAULT_CLAIM_NO_STATUTE {dc.get('statute_entry')}: the claim needs a DOCUMENTED statute "
                         "entry read from the act's own text; no verdict until then")
        if not dc.get("asserts_ended"):
            probs.append("DEFAULT_CLAIM asserts_ended empty")
        read_keys = {_norm(it.get("key")): it.get("key") for b in BUCKETS
                     for it in ((st or {}).get("reading") or {}).get(b, [])}
        for key in dc.get("asserts_ended", []):
            if _norm(key) not in read_keys:
                near = difflib.get_close_matches(_norm(key), list(read_keys), n=1, cutoff=0.8)
                hint = f" (near {read_keys[near[0]]}: a typo?)" if near else ""
                probs.append(f"DEFAULT_CLAIM_KEY_UNREAD {key}: not in the statute reading{hint}; it would count as "
                             "NOT_IN_ACT and strengthen the verdict. List it in a bucket (not_prohibited, from "
                             "'not covered', if the act does not speak to it)")
    for eid, fault in derivation_faults(case).items():
        if fault == "CYCLE":
            probs.append(f"DERIVED_CYCLE {eid}: derived from itself (directly or through other DERIVED entries); "
                         "not counted toward any status")
        elif fault == "ABSENCE":
            probs.append(f"DERIVED_FROM_ABSENCE {eid}: rests on a GAP or VOID slot; absence laundered through "
                         "DERIVED, not counted toward any status")
    probs += _check_extras(case, ids, {e.get("id"): e for _, e in entries(case)})
    lg = case.get("logistics_check")
    if lg:
        state = _coord_state(lg.get("site"))
        if state == "MISSING":
            probs.append("LOGISTICS site has no lat/lon (write VOID for both if unknown)")
        elif state == "BAD":
            probs.append("LOGISTICS_BAD_COORDS site: lat -90 to 90 and lon -180 to 180, or VOID for both")
        for p in lg.get("producers", []):
            if _coord_state(p) == "BAD":
                probs.append(f"LOGISTICS_BAD_COORDS producer {p.get('name', '?')}: lat -90 to 90 and lon -180 to 180, "
                             "or VOID for both")
            if _blank(p.get("source")):
                probs.append(f"LOGISTICS producer {p.get('name', '?')} has no source")
    return probs


def _num(v):
    try:
        x = float(v)
    except (TypeError, ValueError):
        return None
    return x if math.isfinite(x) else None


def _check_extras(case, ids, by_id):
    """measurand, corrections, stock_flow (all optional)."""
    probs = []
    m = case.get("measurand")
    if m is not None:
        if _blank(m.get("quantity")):
            probs.append("MEASURAND_UNPINNED: say what is counted before reading any number")
        for b in m.get("basis", []):
            if b not in ids:
                probs.append(f"MEASURAND basis not found -> {b}")
    for c in case.get("corrections", []):
        cid = c.get("id", "?")
        for k in ("reader_claim", "correction", "by"):
            if _blank(c.get(k)):
                probs.append(f"CORRECTION {cid} missing {k}")
        kind = c.get("kind", "reader_default")
        if kind not in ("reader_default", "figure"):
            probs.append(f"CORRECTION {cid} kind must be reader_default or figure")
        b = by_id.get(c.get("basis"))
        if not b:
            probs.append(f"CORRECTION_NO_BASIS {cid}: basis entry not found")
        elif kind == "reader_default" and b.get("tag") not in ("OBSERVED", "DOCUMENTED"):
            probs.append(f"CORRECTION_NO_BASIS {cid}: a reader default is corrected by an OBSERVED or DOCUMENTED "
                         f"entry, not {b.get('tag')}")
    sf = case.get("stock_flow")
    if sf is not None:
        rows = sf.get("turnover", [])
        if not rows:
            probs.append("STOCK_NO_TURNOVER: a stored stock needs at least one turnover row (VOID if unknown)")
        for r in rows:
            lo, hi = _num(r.get("min_years")), _num(r.get("max_years"))
            lab = r.get("label", "?")
            if (lo is None) != (hi is None) or (lo is not None and (lo <= 0 or lo > hi)):
                probs.append(f"STOCK_BAD_TURNOVER {lab}: min_years and max_years both > 0, min <= max, or both VOID")
            if lo is not None and r.get("tag") not in ("DOCUMENTED", "OBSERVED", "DERIVED"):
                probs.append(f"STOCK_UNTAGGED {lab}: a numeric turnover needs an evidence tag")
            if r.get("basis") and r.get("basis") not in ids:
                probs.append(f"STOCK basis not found -> {r.get('basis')}")
            if lo is not None and not r.get("basis"):
                probs.append(f"STOCK_NO_BASIS {lab}")
        for b in sf.get("basis", []):
            if b not in ids:
                probs.append(f"STOCK basis not found -> {b}")
    sensors = case.get("field_sensors", [])
    if len(sensors) > 1 and any(_num(fs.get("closeness")) is None for fs in sensors):
        probs.append("SENSOR_NO_ORDER: with several sensors, give each a closeness rank (1 = closest to the event)")
    for fs in sensors:
        sid = fs.get("id", "?")
        if any(_blank(fs.get(k)) for k in ("who", "stands_at", "sees")):
            probs.append(f"SENSOR_INCOMPLETE {sid}: who, stands_at and sees (the pre-markers) are all needed")
        tag = fs.get("tag")
        if tag not in ("GAP", "OBSERVED"):
            probs.append(f"SENSOR_BAD_TAG {sid}: GAP until a reading comes in, then OBSERVED")
        if tag == "GAP" and _blank(fs.get("fill_by")):
            probs.append(f"SENSOR_NO_FILLER {sid}: say how to reach them")
        if tag == "OBSERVED":
            r = by_id.get(fs.get("reading"))
            if not r or r.get("tag") != "OBSERVED":
                probs.append(f"SENSOR_NO_READING {sid}: an OBSERVED sensor points to its OBSERVED entry")
        if fs.get("basis") and fs.get("basis") not in ids:
            probs.append(f"SENSOR basis not found -> {fs.get('basis')}")
        for rd in fs.get("reads", []):
            if _blank(rd.get("measure")):
                probs.append(f"SENSOR_READ_INCOMPLETE {sid}: a read needs a measure")
            if rd.get("tag") not in ("GAP", "OBSERVED"):
                probs.append(f"SENSOR_BAD_TAG {sid} read {rd.get('measure', '?')}: GAP until read, then OBSERVED")
            if rd.get("tag") == "OBSERVED" and (_blank((rd.get("baseline") or {}).get("value")) or
                                                _blank((rd.get("now") or {}).get("value"))):
                probs.append(f"SENSOR_READ_INCOMPLETE {sid}: an OBSERVED read needs a baseline value and a now value")
    return probs


def sensor_drift(fs):
    """Each read's change against its own baseline, and whether widened tolerance hides a rising rate."""
    rows, widened, rose = [], False, False
    for rd in fs.get("reads", []):
        b, n = _num((rd.get("baseline") or {}).get("value")), _num((rd.get("now") or {}).get("value"))
        ch = round(n - b, 4) if (b is not None and n is not None) else "VOID"
        if ch != "VOID" and ch > 0:
            widened |= rd.get("kind") == "tolerance"
            rose |= rd.get("kind") == "rate"
        rows.append({"measure": rd.get("measure"), "kind": rd.get("kind", "other"), "tag": rd.get("tag", "VOID"),
                     "baseline": rd.get("baseline", {"value": "VOID"}), "now": rd.get("now", {"value": "VOID"}),
                     "change": ch})
    kinds = {r["kind"] for r in rows}
    if {"rate", "tolerance"} <= kinds:
        if any(r["change"] == "VOID" for r in rows if r["kind"] in ("rate", "tolerance")):
            verdict = "VOID (a rate or tolerance read has no values yet)"
        elif widened and rose:
            verdict = "DRIFT_HIDDEN_BY_TOLERANCE (DERIVED): the off-spec rate rose while the accepted band widened"
        else:
            verdict = "NO_HIDDEN_DRIFT (DERIVED)"
    else:
        verdict = None
    return rows, verdict


def stock_flow(case):
    """Perishable stored stock as a flow: draw per year = volume / turnover. VOID volume -> tank-volumes per year."""
    sf = case.get("stock_flow")
    if not sf:
        return None
    vol = sf.get("volume") or {}
    v = _num(vol.get("value"))
    rows = []
    for r in sf.get("turnover", []):
        lo, hi = _num(r.get("min_years")), _num(r.get("max_years"))
        row = {"label": r.get("label"), "tag": r.get("tag", "VOID"), "basis": r.get("basis", "VOID"),
               "turnover_years": [lo, hi] if lo is not None else "VOID"}
        if lo is not None and lo > 0 and hi >= lo:
            per = [round(1 / hi, 2), round(1 / lo, 2)]
            row["draw_tank_volumes_per_year"] = per
            row["draw_per_year"] = ([round(v * per[0]), round(v * per[1])] if v is not None else
                                    "VOID (volume VOID: the draw stands in tank-volumes per year)")
            row["draw_tag"] = "DERIVED"
        else:
            row["draw_tank_volumes_per_year"] = "VOID"
            row["draw_per_year"] = "VOID"
            row["draw_tag"] = "VOID"
        rows.append(row)
    return {"item": sf.get("item", "VOID"),
            "volume": vol.get("value", "VOID") if v is None else v, "unit": vol.get("unit", "VOID"),
            "volume_tag": vol.get("tag", "VOID"), "volume_fill_by": vol.get("fill_by", []),
            "rows": rows, "parts": sf.get("parts", []), "basis": sf.get("basis", []),
            "rule": "stored stock that perishes is a hidden flow: it is cycled, so it draws every year, not once"}


# ---------------------------------------------------------------- default-claim correction

def correct_default(case):
    dc = case.get("default_claim")
    if not dc:
        return None
    st = {e.get("id"): e for _, e in entries(case)}.get(dc.get("statute_entry"), {})
    said = act_says(st)
    per = []
    for key in dc.get("asserts_ended", []):
        label, item = said.get(_norm(key), ("NOT_IN_ACT", {}))
        per.append({"key": key, "act_says": label, "what": item.get("what", "the act does not speak to it"),
                    "from": item.get("from", "VOID")})
    if not statute_read(st):
        verdict = "NOT_EVALUABLE"
    elif any(p["act_says"] not in ("BANNED", "CONFLICT") for p in per):
        verdict = "CLAIM_EXCEEDS_STATUTE"
    elif any(p["act_says"] == "CONFLICT" for p in per):
        verdict = "NOT_EVALUABLE"
    else:
        verdict = "CLAIM_MATCHES_STATUTE"
    against = [e.get("id") for _, e in entries(case)
               if e.get("against_default") and e.get("tag") in ("DOCUMENTED", "OBSERVED")]
    return {
        "claim": dc.get("text"),
        "statute_entry": dc.get("statute_entry"),
        "statute_source": st.get("source", "VOID"),
        "verdict": verdict,
        "tag": "DERIVED",
        "per_item": per,
        "records_against_claim": against,
        "reader_rule": dc.get("reader_rule", "VOID"),
    }


# ---------------------------------------------------------------- status

def status_of(ents, faulted=(), accounts=()):
    """Account status from the entries that carry evidence. GAP / VOID never count either way, and neither does a
    DERIVED entry listed in faulted (see derivation_faults: cycle, absence or missing basis).
    A record is a DOCUMENTED entry, or a DERIVED one with a record under it. OBSERVED entries, and the DERIVED ones
    listed in accounts (see account_only), are accounts: they can differ from this one, never corroborate it."""
    ev = [e for e in ents if e.get("tag") in ("DOCUMENTED", "OBSERVED") or
          (e.get("tag") == "DERIVED" and e.get("id") not in faulted)]
    rec = [e for e in ev if e.get("tag") == "DOCUMENTED" or
           (e.get("tag") == "DERIVED" and e.get("id") not in accounts)]
    open_n = sum(1 for e in ents if e.get("tag") in ("GAP", "VOID"))

    def ids(es, relation):
        return [str(e.get("id")) for e in es if e.get("relation") == relation]

    sup, con = ids(rec, "supports"), ids(ev, "contradicts")
    if sup and con:
        st = (f"MIXED (open: supports {', '.join(sup)}; contradicts {', '.join(con)}; match scope, time and quantity "
              "before reading either as the answer)")
    elif ids(rec, "contradicts"):
        st = "CONTRADICTED_BY_RECORD (read both; the record does not override the instrument by rank alone)"
    elif con:
        st = f"ACCOUNTS_DIFFER (open: {', '.join(con)} is another account, not a record)"
    elif sup:
        st = "CORROBORATED"
    elif ids(rec, "consistent"):
        st = "CONSISTENT"
    else:
        st = "NOT_CONTRADICTED"
    return st, open_n


# ---------------------------------------------------------------- logistics

def _coord_state(p):
    """KNOWN (both on the globe) | VOID (both written as unknown) | MISSING (neither given) | BAD (anything else)."""
    lat, lon = (p or {}).get("lat"), (p or {}).get("lon")
    if lat is None and lon is None:
        return "MISSING"
    if _blank(lat) and _blank(lon):
        return "VOID"
    a, b = _num(lat), _num(lon)
    return "KNOWN" if a is not None and b is not None and abs(a) <= 90 and abs(b) <= 180 else "BAD"


def _coords(p):
    return (float(p["lat"]), float(p["lon"])) if _coord_state(p) == "KNOWN" else None


def great_circle_km(a, b):
    (la1, lo1), (la2, lo2) = a, b
    p1, p2 = math.radians(la1), math.radians(la2)
    dp, dl = p2 - p1, math.radians(lo2 - lo1)
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * 6371.0088 * math.asin(math.sqrt(h))


def logistics(case):
    lg = case.get("logistics_check")
    if not lg:
        return None
    site = _coords(lg.get("site"))
    rows = []
    for p in lg.get("producers", []):
        c = _coords(p)
        km = round(great_circle_km(site, c)) if (site and c) else None
        rows.append({"name": p.get("name"), "place": p.get("place", "VOID"), "years": p.get("years", "VOID"),
                     "source": p.get("source", "VOID"),
                     "great_circle_km": km if km is not None else "VOID",
                     "great_circle_mi": round(km / 1.609344) if km is not None else "VOID"})
    known = [r for r in rows if r["great_circle_km"] != "VOID"]
    nearest = min(known, key=lambda r: r["great_circle_km"]) if known else None
    return {
        "input": lg.get("input", "VOID"),
        "site": (lg.get("site") or {}).get("name", "VOID"),
        "site_coords": list(site) if site else "VOID",
        "coords_note": lg.get("coords_note", "VOID"),
        "producers": rows,
        "nearest": nearest,
        "road_distance": "VOID (great-circle only; road distance is longer and is not computed)",
        "transport_rules": lg.get("transport_rules", []),
        "forcing_claim": lg.get("forcing_claim", "VOID"),
        "note": "DERIVED distances from DOCUMENTED producer sites; the tool sets no threshold and does not assert "
                "cause: whether transport forced in-house manufacture stays with the tagged entries",
    }


# ---------------------------------------------------------------- trace

def trace(case):
    ents = [e for _, e in entries(case)]
    by_layer = {lid: [e for e in ents if e.get("layer") == lid] for lid in LAYER_IDS}
    layers = []
    for lid, title, look, fill in LAYERS:
        held = by_layer[lid]
        slots = held or [{"id": f"{lid}.void", "tag": "VOID", "layer": lid, "text": "VOID",
                          "where_to_look": look, "fill_by": fill}]
        for s in slots:
            if s.get("tag") == "VOID":
                s.setdefault("where_to_look", look)
                if _blank(s.get("fill_by")):
                    s["fill_by"] = fill
        layers.append({"layer": lid, "title": title, "slots": slots,
                       "counts": {t: sum(1 for s in slots if s.get("tag") == t) for t in TAGS}})
    faulted, accounts = derivation_faults(case), account_only(case)
    problems = check(case)
    nodes = []
    for node in case.get("nodes", []):
        es = node.get("entries", [])
        st, open_n = status_of(es, faulted, accounts)
        nodes.append({"node": node.get("node"), "title": node.get("title", ""),
                      "tags": [e.get("tag") for e in es], "status": st, "open_slots": open_n})
    st, open_n = status_of(ents, faulted, accounts)
    return {"schema": SCHEMA, "id": case.get("id"), "deviation": case.get("deviation"), "scope": case.get("scope"),
            "check_ok": not problems, "account_status": st, "open_slots": open_n,
            "absence_rule": "GAP and VOID are open questions, never disproof and never support",
            "measurand": case.get("measurand"), "corrections": case.get("corrections", []),
            "stock_flow": stock_flow(case),
            "field_sensors": sorted(case.get("field_sensors", []),
                                    key=lambda fs: (_num(fs.get("closeness")) is None, _num(fs.get("closeness")) or 0)),
            "default_claim": correct_default(case), "logistics": logistics(case),
            "layers": layers, "nodes": nodes, "problems": problems}


def _src(s):
    if isinstance(s, list):
        return "; ".join(str(x) for x in s)
    return str(s)


def render(t):
    out = []
    w = out.append
    d, sc = t["deviation"] or {}, t["scope"] or {}
    w(f"RECORD-DEVIATION TRACE  {t['id']}   ({t['schema']})")
    if t["problems"]:
        w(f"CHECK FAILED  {len(t['problems'])} problem(s), listed at the end: the status and verdicts below are not "
          "settled until they are fixed")
    w(f"observed   {d.get('observed')}")
    w(f"channel    {d.get('channel')} · observer {d.get('observer', 'VOID')} · conditions {d.get('conditions', 'VOID')}")
    w(f"scope      facility {sc.get('facility')} | industry {sc.get('industry')} | place {sc.get('place')} | "
      f"time {sc.get('time')}")
    w(f"status     {t['account_status']} · open slots {t['open_slots']} · {t['absence_rule']}")
    m = t.get("measurand")
    if m:
        w(f"measurand  {m.get('quantity')}")
        w(f"           not: {', '.join(m.get('not', [])) or 'VOID'}   (basis {', '.join(m.get('basis', [])) or 'VOID'})")
    dc = t["default_claim"]
    if dc:
        w("")
        w(f"DEFAULT CLAIM  \"{dc['claim']}\"  -> {dc['verdict']} ({dc['tag']} from {dc['statute_entry']}: "
          f"{_src(dc['statute_source'])})")
        for p in dc["per_item"]:
            w(f"  {p['key']:<28} act says {p['act_says']:<15} {p['what']} (from {p['from']})")
        if dc["records_against_claim"]:
            w(f"  records against the claim: {', '.join(dc['records_against_claim'])}")
        w(f"  reader rule: {dc['reader_rule']}")
    lg = t["logistics"]
    if lg:
        w("")
        w(f"LOGISTICS  input {lg['input']} -> site {lg['site']}  ({lg['coords_note']})")
        if lg["site_coords"] == "VOID":
            w("  site coordinates VOID: an open slot, so no distance is computed")
        for r in lg["producers"]:
            w(f"  {str(r['name']):<34} {str(r['place']):<22} {str(r['great_circle_km']):>6} km "
              f"{str(r['great_circle_mi']):>6} mi   {r['years']}")
        if lg["nearest"]:
            n = lg["nearest"]
            w(f"  nearest documented producer: {n['name']}, {n['great_circle_km']} km great-circle (DERIVED)")
        w(f"  road distance: {lg['road_distance']}")
        for r in lg["transport_rules"]:
            w(f"  rule [{r.get('tag', 'VOID')}] {r.get('text')} ({_src(r.get('source', 'VOID'))})")
        w(f"  forcing claim: {lg['forcing_claim']}")
        w(f"  {lg['note']}")
    sf = t.get("stock_flow")
    if sf:
        w("")
        w(f"STOCK AS FLOW  {sf['item']}")
        w(f"  stored volume {sf['volume']} {sf['unit']} [{sf['volume_tag']}]"
          + (f" · fill by: {_src(sf['volume_fill_by'])}" if sf['volume_fill_by'] else ""))
        for r in sf["rows"]:
            w(f"  {str(r['label']):<10} turnover {str(r['turnover_years']):<14} [{r['tag']} {r['basis']}]  "
              f"draw {r['draw_tank_volumes_per_year']} tank-volumes/yr [{r['draw_tag']}] · {r['draw_per_year']}")
        for pt in sf.get("parts", []):
            w(f"  part [{pt.get('tag', 'VOID')}] {pt.get('part')}: {pt.get('text')}")
        w(f"  rule: {sf['rule']}")
    if t.get("field_sensors"):
        w("")
        w("FIELD SENSORS  (closest to the physical event; they see it before a report or a price does)")
        for fs in t["field_sensors"]:
            w(f"  {fs.get('closeness', '?')}. {fs.get('id', '?'):<5} {fs.get('tag'):<9} {fs.get('who')}  at {fs.get('stands_at')}")
            if fs.get("event"):
                w(f"        closest to: {fs.get('event')}")
            w(f"        sees: {_src(fs.get('sees'))}")
            if fs.get("tag") == "GAP":
                w(f"        no direct reading yet · fill by: {_src(fs.get('fill_by'))}")
            else:
                w(f"        reading: {fs.get('reading')}")
            rows, verdict = sensor_drift(fs)
            for r in rows:
                b, n = r["baseline"] or {}, r["now"] or {}
                w(f"        reads [{r['tag']}] {r['measure']} ({r['kind']}): baseline {b.get('value', 'VOID')} "
                  f"({b.get('when', 'VOID')}) -> now {n.get('value', 'VOID')} ({n.get('when', 'VOID')}) · "
                  f"change {r['change']}")
            if verdict:
                w(f"        drift: {verdict}")
            if fs.get("note"):
                w(f"        note: {fs.get('note')}")
    if t.get("corrections"):
        w("")
        w("CORRECTIONS  (kept, not erased)")
        for c in t["corrections"]:
            w(f"  {c.get('id', '?'):<5} {c.get('kind', 'reader_default'):<15} by {c.get('by')}")
            w(f"        was:  {c.get('reader_claim')}")
            w(f"        now:  {c.get('correction')}  (basis {c.get('basis')})")
            if c.get("rule"):
                w(f"        rule: {c.get('rule')}")
    w("")
    w("LAYERS")
    for L in t["layers"]:
        c = " ".join(f"{k}={v}" for k, v in L["counts"].items() if v)
        w(f"- {L['layer']}  ({L['title']})  {c}")
        for s in L["slots"]:
            tag = s.get("tag")
            line = f"    {str(s.get('id', '?')):<8} {tag:<10} {s.get('text')}"
            w(line)
            if tag == "DOCUMENTED":
                w(f"{'':19}source: {_src(s.get('source'))}")
            elif tag == "OBSERVED":
                w(f"{'':19}channel: {s.get('channel')} · observer: {s.get('observer')}")
            elif tag == "DERIVED":
                w(f"{'':19}from: {', '.join(s.get('from', []))}")
            elif tag == "GAP":
                w(f"{'':19}searched: {_src(s.get('searched'))} · fill by: {_src(s.get('fill_by'))}")
            elif tag == "VOID":
                w(f"{'':19}look in: {_src(s.get('where_to_look'))} · fill by: {_src(s.get('fill_by'))}")
    w("")
    w("CHAIN")
    for n in t["nodes"]:
        w(f"  {str(n['node']):<3} {' '.join(n['tags']):<44} {n['status']}  {n['title']}")
    w("")
    w("CHECK  " + ("OK" if not t["problems"] else f"{len(t['problems'])} problem(s)"))
    for p in t["problems"]:
        w(f"  {p}")
    return "\n".join(out)


# ---------------------------------------------------------------- new

def new_case(a):
    nodes = [{"node": "obs", "title": "the observed deviation", "entries": [
        {"id": "obs.1", "layer": "practice_knowledge", "tag": "OBSERVED", "text": a.observed, "channel": a.channel,
         "observer": a.observer, "conditions": a.conditions, "relation": "context"}]}]
    nodes.append({"node": "layers", "title": "every layer, not yet looked at", "entries": [
        {"id": f"{lid}.1", "layer": lid, "tag": "VOID", "text": "VOID", "where_to_look": look, "fill_by": fill}
        for lid, _t, look, fill in LAYERS]})
    return {"schema": SCHEMA, "id": a.id or "CASE-VOID",
            "deviation": {"observed": a.observed, "channel": a.channel, "observer": a.observer,
                          "conditions": a.conditions},
            "scope": {"facility": a.facility, "industry": a.industry, "place": a.place, "time": a.time},
            "nodes": nodes}


def main(argv):
    ap = argparse.ArgumentParser(description="TN29 record-deviation trace")
    sub = ap.add_subparsers(dest="cmd")
    n = sub.add_parser("new")
    n.add_argument("--id")
    n.add_argument("--observed", required=True)
    n.add_argument("--channel", required=True, choices=CHANNELS)
    n.add_argument("--observer", required=True, help="a role, never a name")
    n.add_argument("--conditions", default="VOID")
    for k in ("facility", "industry", "place", "time"):
        n.add_argument(f"--{k}", default="VOID")
    n.add_argument("--out")
    c = sub.add_parser("check")
    c.add_argument("case")
    t = sub.add_parser("trace")
    t.add_argument("case")
    t.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    if a.cmd == "new":
        case = new_case(a)
        if a.out:
            if os.path.exists(a.out):
                print(f"refused: {a.out} exists", file=sys.stderr)
                return 2
            with open(a.out, "w", encoding="utf-8") as f:
                json.dump(case, f, indent=1, ensure_ascii=False)
                f.write("\n")
        else:
            print(json.dumps(case, indent=1, ensure_ascii=False))
        return 0
    if a.cmd in ("check", "trace"):
        with open(a.case, encoding="utf-8") as f:
            case = json.load(f)
        if a.cmd == "check":
            probs = check(case)
            print("OK" if not probs else "\n".join(probs))
            return 1 if probs else 0
        tr = trace(case)
        print(json.dumps(tr, indent=1, ensure_ascii=False) if a.json else render(tr))
        return 1 if tr["problems"] else 0
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
