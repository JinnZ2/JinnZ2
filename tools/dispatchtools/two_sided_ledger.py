#!/usr/bin/env python3
"""two_sided_ledger.py - the counted column and the uncounted column of a mandate or an efficiency claim.
Python 3 stdlib only; no network; runs on a phone.
written by: Claude (Anthropic) · two-sided ledger check · 2026-12-20 · co-authored, CC0

Owner, voice call 2026-12-20 (as relayed by the main channel): "Yeah, let's add those things because I think this stuff
just needs to be AI just needs to be aware of it. Because the corpus density is so heavy." The things: what a mandate or
an efficiency claim leaves off its own ledger. Her rules from the same call and her standing record:
  - "anytime you get more efficient in one thing, explain where that efficiency went" (second law)
  - heat put into a dock that goes cold again when the door opens is not moved, it is lost
  - whoever removes a working redundancy owes the replacement, not the homeowner or the company
  - a mandate that strips every redundancy makes the remaining system a single point of failure, so it must be built
    to the life-safety standard; a shortfall is a shortfall by engineering, QC, Six Sigma and OSHA practice

COUNTED column: what the claimant counts (as given). UNCOUNTED column, six slots; each slot is FILLED, VOID (nobody has
measured it) or NOT_SEARCHED (the key is missing: never read as empty). An empty list is NONE_FOUND (searched).

  displaced       energy, labour, body load, material, waste the gain pushed somewhere
                  per line: MOVED (destination named, recoverable) / LOST (destination named, not recoverable:
                  the dock heat) / WHERE_VOID (no destination) / FATE_VOID (recoverable unknown)
                  an efficiency or savings claim with no displaced line: SECOND_LAW_OPEN
  free_infra      unpaid infrastructure the claim removes or leans on: volunteer fire, search and rescue, neighbour
                  networks, lodges doing preventive upkeep. Prevention that works leaves nothing to point at:
                  value None -> UNSEEN_VALUE, never 0. Counted as 0 by the claimant -> ZERO_ON_UNSEEN
                  claim_effect removes -> REMOVES_UNCOUNTED · relies_on -> RELIES_ON_UNPAID
  backups_removed a working backup the claim takes away
                  guarantor None -> GUARANTOR_VOID (risk lands on `risk_lands_on`, default the household)
                  liability None -> LIABILITY_VOID
                  replacement_paid_by None or the affected party -> REPLACEMENT_OWED_BY_REMOVER
                  paths left <= 1 -> SINGLE_POINT_OF_FAILURE; with life_safety -> LIFE_SAFETY_STANDARD_REQUIRED;
                  design_standard not life_safety -> BELOW_LIFE_SAFETY_STANDARD (VOID -> STANDARD_VOID)
  standards       rules on the same hazard elsewhere; a life-safety load that must keep a backup (hospital: NFPA 110,
                  NFPA 99) beside one where the claim removes it -> TWO_STANDARDS (both ids named)
  insurance       how risk is scored; one side scored, the other not -> ONE_SIDED_SCORING. A breadcrumb for where
                  risk sits (owner rule: follow the money as a trail; physics stays the anchor)
  cost_counting   whether any rule makes the remover count the cost pushed down (UMRA 1995 for federal mandates);
                  counts but does not pay -> COUNTED_NOT_PAID; no rule reaches this party -> COST_COUNT_VOID

Verdict: TWO_SIDED (every slot searched, no flag) / ONE_SIDED (flags, listed) / INCOMPLETE (a slot NOT_SEARCHED).
Every value carries a tag: OBSERVED (source) · DERIVED (calc) · PROPOSED (basis) · CONSTRUCTED (worked case only).
This file holds no facts of its own about any place or law; the runner supplies them with tag and source.

usage:  python3 two_sided_ledger.py CASE.json [--json]      one case, or {"cases": [...]}
exit:   1 ONE_SIDED / 0 TWO_SIDED / 3 INCOMPLETE / 2 usage
"""
import argparse
import json
import sys

SLOTS = ("displaced", "free_infra", "backups_removed", "standards", "insurance", "cost_counting")
GAIN_KINDS = ("efficiency", "savings", "productivity")


def _slot_state(rec, key):
    if key not in (rec.get("uncounted") or {}):
        return "NOT_SEARCHED"
    v = rec["uncounted"][key]
    if v is None:
        return "VOID"
    return "NONE_FOUND" if v == [] else "FILLED"


def _items(rec, key):
    v = (rec.get("uncounted") or {}).get(key)
    return v if isinstance(v, list) else []


def displaced(rec, flags):
    rows = []
    for d in _items(rec, "displaced"):
        if not d.get("to"):
            fate = "WHERE_VOID"
        elif d.get("recoverable") is True:
            fate = "MOVED"
        elif d.get("recoverable") is False:
            fate = "LOST"
        else:
            fate = "FATE_VOID"
        q = d.get("quantity")
        rows.append({"id": d.get("id", "?"), "measurand": d.get("measurand", "VOID"), "to": d.get("to") or "VOID",
                     "fate": fate, "quantity": "VOID" if q is None else q, "unit": d.get("unit", "VOID"),
                     "tag": d.get("tag", "VOID"), "why": d.get("why", "")})
        if fate == "LOST":
            flags.append(f"LOST:{d.get('id', '?')}")
        if fate in ("WHERE_VOID", "FATE_VOID"):
            flags.append(f"{fate}:{d.get('id', '?')}")
    if rec.get("kind") in GAIN_KINDS and not rows:
        flags.append("SECOND_LAW_OPEN")
    return rows


def free_infra(rec, flags):
    zeroed = {c.get("covers") for c in rec.get("counted") or [] if c.get("value") == 0}
    rows = []
    for f in _items(rec, "free_infra"):
        fid = f.get("id", "?")
        val = f.get("value")
        status = "UNSEEN_VALUE" if val is None else "VALUED"
        if fid in zeroed:
            flags.append(f"ZERO_ON_UNSEEN:{fid}")
        eff = f.get("claim_effect", "VOID")
        if eff == "removes":
            flags.append(f"REMOVES_UNCOUNTED:{fid}")
        elif eff == "relies_on":
            flags.append(f"RELIES_ON_UNPAID:{fid}")
        elif eff == "VOID":
            flags.append(f"EFFECT_VOID:{fid}")
        rows.append({"id": fid, "provider": f.get("provider", "VOID"), "function": f.get("function", "VOID"),
                     "prevents": f.get("prevents", "VOID"), "status": status, "claim_effect": eff,
                     "tag": f.get("tag", "VOID")})
    return rows


def backups(rec, flags):
    rows = []
    for b in _items(rec, "backups_removed"):
        bid, f = b.get("id", "?"), []
        lands = b.get("risk_lands_on") or "household"
        if not b.get("guarantor"):
            f.append("GUARANTOR_VOID")
        if not b.get("liability"):
            f.append("LIABILITY_VOID")
        payer = b.get("replacement_paid_by")
        if not payer or payer == b.get("affected_party", lands):
            f.append("REPLACEMENT_OWED_BY_REMOVER")
        paths = b.get("paths_left")
        if paths is None:
            f.append("PATHS_VOID")
        elif paths <= 1:
            f.append("SINGLE_POINT_OF_FAILURE")
            if b.get("life_safety"):
                f.append("LIFE_SAFETY_STANDARD_REQUIRED")
                std = b.get("design_standard")
                if std is None:
                    f.append("STANDARD_VOID")
                elif std != "life_safety":
                    f.append("BELOW_LIFE_SAFETY_STANDARD")
        flags.extend(f"{x}:{bid}" for x in f)
        rows.append({"id": bid, "backup": b.get("backup", "VOID"), "serves": b.get("serves", "VOID"),
                     "worst_condition": b.get("worst_condition", "VOID"), "life_safety": b.get("life_safety"),
                     "hazard": b.get("hazard", "VOID"), "guarantor": b.get("guarantor") or "VOID",
                     "liability": b.get("liability") or "VOID", "replacement_paid_by": payer or "VOID",
                     "risk_lands_on": lands if "GUARANTOR_VOID" in f else (b.get("guarantor")),
                     "paths_left": "VOID" if paths is None else paths, "flags": f, "tag": b.get("tag", "VOID")})
    return rows


def two_standards(rec, backup_rows, flags):
    pairs = []
    keepers = [s for s in _items(rec, "standards") if s.get("life_safety") and s.get("backup_required")]
    for b in backup_rows:
        if not b["life_safety"]:
            continue
        for s in keepers:
            if s.get("hazard") and s.get("hazard") == b["hazard"]:
                pairs.append({"requires_backup": s.get("id", "?"), "load": s.get("load", "VOID"),
                              "rule": s.get("rule", "VOID"), "removes_backup": b["id"], "tag": s.get("tag", "VOID")})
                flags.append(f"TWO_STANDARDS:{s.get('id', '?')}/{b['id']}")
    return pairs


def insurance(rec, flags):
    rows = _items(rec, "insurance")
    by_risk = {}
    for r in rows:
        by_risk.setdefault(r.get("hazard_pair", r.get("id")), []).append(r)
    for pair, sides in by_risk.items():
        scored = {s.get("side"): s.get("scored") for s in sides}
        if True in scored.values() and any(v is not True for v in scored.values()):
            flags.append(f"ONE_SIDED_SCORING:{pair}")
    return [{"id": r.get("id", "?"), "risk": r.get("risk", "VOID"), "side": r.get("side", "VOID"),
             "scored": "VOID" if r.get("scored") is None else r.get("scored"), "tag": r.get("tag", "VOID")}
            for r in rows]


def cost_counting(rec, flags):
    rows = []
    for c in _items(rec, "cost_counting"):
        reach = c.get("reaches_party")
        if reach is False:
            flags.append(f"COST_COUNT_VOID:{c.get('id', '?')}")
        elif reach is None:
            flags.append(f"REACH_VOID:{c.get('id', '?')}")
        elif not c.get("requires_payment"):
            flags.append(f"COUNTED_NOT_PAID:{c.get('id', '?')}")
        rows.append({"id": c.get("id", "?"), "rule": c.get("rule", "VOID"), "reaches_party": reach,
                     "requires_payment": c.get("requires_payment"), "note": c.get("note", ""),
                     "tag": c.get("tag", "VOID")})
    return rows


def check(rec):
    flags = []
    slots = {k: _slot_state(rec, k) for k in SLOTS}
    for k, st in slots.items():
        if st in ("NOT_SEARCHED", "VOID"):
            flags.append(f"SLOT_{st}:{k}")
    d = displaced(rec, flags)
    fi = free_infra(rec, flags)
    br = backups(rec, flags)
    ts = two_standards(rec, br, flags)
    ins = insurance(rec, flags)
    cc = cost_counting(rec, flags)
    if any(st == "NOT_SEARCHED" for st in slots.values()):
        verdict = "INCOMPLETE"
    elif flags:
        verdict = "ONE_SIDED"
    else:
        verdict = "TWO_SIDED"
    return {"case_id": rec.get("case_id", "VOID"), "claim": rec.get("claim", "VOID"), "kind": rec.get("kind", "VOID"),
            "verdict": verdict, "counted": rec.get("counted") or [], "slots": slots,
            "uncounted": {"displaced": d, "free_infra": fi, "backups_removed": br, "two_standards": ts,
                          "insurance": ins, "cost_counting": cc},
            "flags": flags}


EXIT = {"ONE_SIDED": 1, "TWO_SIDED": 0, "INCOMPLETE": 3}


def render(r):
    out = [f"TWO-SIDED LEDGER {r['case_id']}: {r['verdict']}", f"  claim: {r['claim']} ({r['kind']})",
           "  COUNTED (claimant):"]
    for c in r["counted"]:
        v = c.get("value")
        out.append(f"    {c.get('item', '?')}: {'VOID' if v is None else v} {c.get('unit', '')} [{c.get('tag', 'VOID')}]")
    out.append("  UNCOUNTED:")
    out.append("    slots: " + ", ".join(f"{k} {v}" for k, v in r["slots"].items()))
    u = r["uncounted"]
    for d in u["displaced"]:
        out.append(f"    displaced {d['id']}: {d['measurand']} -> {d['to']} {d['fate']} ({d['quantity']} {d['unit']})")
    for f in u["free_infra"]:
        out.append(f"    free infra {f['id']}: {f['provider']}, prevents {f['prevents']}: {f['status']} "
                   f"(claim {f['claim_effect']})")
    for b in u["backups_removed"]:
        out.append(f"    backup removed {b['id']}: {b['backup']} at {b['worst_condition']}; guarantor {b['guarantor']}; "
                   f"liability {b['liability']}; replacement paid by {b['replacement_paid_by']}; "
                   f"paths left {b['paths_left']}")
        if b["flags"]:
            out.append(f"      {', '.join(b['flags'])}")
        if "GUARANTOR_VOID" in b["flags"]:
            out.append(f"      risk lands on: {b['risk_lands_on']}")
    for p in u["two_standards"]:
        out.append(f"    TWO STANDARDS: {p['load']} must keep a backup ({p['rule']}); {p['removes_backup']} removes one "
                   f"on the same hazard")
    for i in u["insurance"]:
        out.append(f"    insurance {i['id']}: {i['risk']} ({i['side']}) scored {i['scored']}")
    for c in u["cost_counting"]:
        out.append(f"    cost counting {c['id']}: {c['rule']}; reaches this party {c['reaches_party']}; "
                   f"requires payment {c['requires_payment']}")
    if r["flags"]:
        out.append(f"  flags: {', '.join(r['flags'])}")
    return "\n".join(out)


def load(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    return data["cases"] if isinstance(data, dict) and "cases" in data else (
        data if isinstance(data, list) else [data])


def main(argv=None):
    ap = argparse.ArgumentParser(description="two-sided ledger: what a mandate or efficiency claim leaves uncounted")
    ap.add_argument("case")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    try:
        res = [check(r) for r in load(a.case)]
    except (OSError, ValueError) as e:
        print(f"cannot read {a.case}: {e}", file=sys.stderr)
        return 2
    print(json.dumps(res, indent=2) if a.json else "\n\n".join(render(r) for r in res))
    codes = {EXIT[r["verdict"]] for r in res}
    return 1 if 1 in codes else (3 if 3 in codes else 0)


if __name__ == "__main__":
    sys.exit(main())
