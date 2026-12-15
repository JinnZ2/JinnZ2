#!/usr/bin/env python3
"""WO-M3x step 3: compare the two frozen expectation sets on shared WO-G1 IDs.

Reads both frozen files read-only and projects each onto channels both sides
state for G1-F01..G1-F35: operation, gate disposition, authorization status,
coverage, counts, original assignment commit. A channel one side does not state
is reported as NOT_STATED, never as a difference. Output: JSON to stdout.
Usage: expectation_diff.py A_EXPECTATIONS B_EXPECTATIONS
"""
import json
import sys


def a_side(fx):
    e = fx["expected"]
    cov = e.get("coverage")
    out = {
        "operation": e.get("operation", "NOT_STATED"),
        "gate_disposition": (e.get("gate") or {}).get("disposition", "NOT_STATED"),
        "authorization_status": (e.get("authorization") or {}).get("status", "NOT_STATED"),
        "coverage": "COMPLETE" if cov == "COMPLETE_DEFAULT" else cov if cov is not None else "NOT_STATED",
        "counts": e.get("counts", "NOT_STATED"),
        "assessment_status": (e.get("gate") or {}).get("assessment", "NOT_STATED"),
    }
    origin = (e.get("history") or {}).get("origin", "NOT_STATED")
    if isinstance(origin, dict) and isinstance(origin.get("$ref"), str) and origin["$ref"].startswith("input."):
        origin = origin["$ref"].split(".")[1]
    out["original_assignment_commit"] = origin
    return out


def b_side(case):
    e = case["expected"]
    op = e.get("operation", e.get("operations", "NOT_STATED"))
    return {
        "operation": op,
        "gate_disposition": e.get("gate_disposition", "NOT_STATED"),
        "authorization_status": e.get("authorization_status", "NOT_STATED"),
        "coverage": e.get("coverage_status", "NOT_STATED"),
        "counts": e.get("counts", "NOT_STATED"),
        "assessment_status": e.get("assessment_status", "NOT_STATED"),
        "original_assignment_commit": e.get("original_assignment_commit", "NOT_STATED"),
    }


def classify(key, va, vb):
    """REPRESENTATION: same content, different encoding (mechanical rules below).
    DECLINED_BY_A / DECLINED_BY_B: one side explicitly leaves the value unspecified.
    VALUE: the two frozen values differ."""
    def void(v):
        return v == "VOID" or (isinstance(v, dict) and set(v) == {"$void"})
    def unspecified(v):
        return isinstance(v, dict) and "$unspecified" in v
    if unspecified(va):
        return "DECLINED_BY_A"
    if unspecified(vb):
        return "DECLINED_BY_B"
    if void(va) and void(vb):
        return "REPRESENTATION"
    if key == "coverage" and isinstance(va, dict) and isinstance(vb, str):
        # Set A states authorization completeness separately from assignment/history
        # coverage (A common_expectations.coverage_application), so it is excluded here.
        values = set(v for k, v in va.items() if k != "authorization" and v in ("COMPLETE", "PARTIAL", "UNAVAILABLE", "NOT_CONFIGURED"))
        if vb == "PARTIAL" and values - {"COMPLETE"} and values - {"NOT_CONFIGURED"} == values:
            return "REPRESENTATION"
        if vb == "NOT_CONFIGURED" and "NOT_CONFIGURED" in values:
            return "REPRESENTATION"
    return "VALUE"


def main(a_path, b_path):
    A = json.load(open(a_path, encoding="utf-8"))
    B = json.load(open(b_path, encoding="utf-8"))
    a = {f["id"]: f for f in A["fixtures"]}
    b = {c["id"]: c for g in ("known_answer_cases", "null_and_metamorphic_cases", "additional_policy_cases")
         for c in B[g]}
    shared = sorted(set(a) & set(b))
    rows = []
    for fid in shared:
        pa, pb = a_side(a[fid]), b_side(b[fid])
        diffs = []
        for key in pa:
            va, vb = pa[key], pb[key]
            if "NOT_STATED" in (va, vb):
                continue
            if key == "counts" and isinstance(va, dict) and isinstance(vb, dict):
                sub = {k: [va.get(k, "NOT_STATED"), vb.get(k, "NOT_STATED")] for k in sorted(set(va) | set(vb))
                       if va.get(k, "NOT_STATED") != vb.get(k, "NOT_STATED")
                       and "NOT_STATED" not in (va.get(k, "NOT_STATED"), vb.get(k, "NOT_STATED"))}
                if sub:
                    kinds = sorted(set(classify(k, x, y) for k, (x, y) in sub.items()))
                    diffs.append({"channel": "counts", "a": va, "b": vb, "differing_keys": sub,
                                  "class": kinds[0] if len(kinds) == 1 else "VALUE"})
            elif va != vb:
                diffs.append({"channel": key, "a": va, "b": vb, "class": classify(key, va, vb)})
        rows.append({"id": fid, "a_design_outcome": a[fid].get("design_outcome"),
                     "b_source_refs": b[fid].get("source_refs"), "b_scenario": b[fid].get("scenario"),
                     "a_projection": pa, "b_projection": pb, "differences": diffs})
    json.dump({"shared_ids": shared, "only_a": sorted(set(a) - set(b)), "only_b": sorted(set(b) - set(a)),
               "fixtures": rows}, sys.stdout, indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
