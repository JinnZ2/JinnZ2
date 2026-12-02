#!/usr/bin/env python3
"""WO-M3x step 2: collect per-fixture expected / observed / pass for one combination.

Usage:
  collect_results.py a-suite RUN_DIR A_EXPECTATIONS COMBO OUT_PREFIX
  collect_results.py b-suite RESULTS_JSON COMBO OUT_PREFIX

Writes OUT_PREFIX.json (complete per-fixture record) and OUT_PREFIX.txt (plain
text, one block per fixture). Reads harness output only; recomputes nothing
except counting failures by kind:
  CHANNEL_NOT_EMITTED  the suite reports the target emitted no value for the
                       channel (A harness: actual {"$harness_missing_observation":
                       true}; B runner: observed '<UNSUPPORTED_CHANNEL>')
  VALUE_OR_EVIDENCE    any other failed assertion
"""
import json
import os
import sys

B_MISSING = "<UNSUPPORTED_CHANNEL>"


def short(value, limit=400):
    text = json.dumps(value, ensure_ascii=False, sort_keys=True)
    return text if len(text) <= limit else text[:limit] + "...(truncated; full value in runs/)"


def a_headline(raw, labels):
    if not isinstance(raw, dict):
        return raw
    out = {k: raw.get(k, "NOT_EMITTED") for k in ("configuration_status", "assessment_status", "gate_disposition")}
    out["records"] = [{"namespace": r.get("namespace"), "identifier": r.get("identifier"),
                       "transition": labels.get(r.get("transition_commit"), r.get("transition_commit")),
                       "operation": r.get("operation"), "authorization_status": r.get("authorization_status"),
                       "gate_disposition": r.get("gate_disposition"), "assessment_status": r.get("assessment_status"),
                       "counts": [r.get("counts_before"), r.get("counts_after"), r.get("signed_difference")]}
                      for r in raw.get("records", []) if isinstance(r, dict)]
    return out


def a_suite(run_dir, expectations_path, combo, prefix):
    frozen = json.load(open(expectations_path, encoding="utf-8"))
    expected = {f["id"]: f["expected"] for f in frozen["fixtures"]}
    summary = json.load(open(os.path.join(run_dir, "assertion-results.json"), encoding="utf-8"))
    rows = []
    for group in summary["fixture_results"] + summary["relation_results"]:
        gid = group["group"]
        failed = [a for a in group.get("assertions", []) if a.get("status") != "PASS"]
        missing = [a for a in failed if isinstance(a.get("actual"), dict) and a["actual"].get("$harness_missing_observation")]
        labels, observed = {}, "NOT_COLLECTED"
        manifest = os.path.join(run_dir, "fixtures", gid, "manifest.json")
        if os.path.exists(manifest):
            for label, commit in json.load(open(manifest, encoding="utf-8")).get("commits", {}).items():
                if isinstance(commit, dict) and commit.get("full_sha"):
                    labels[commit["full_sha"]] = label
        obs = os.path.join(run_dir, "observations", gid + "-first", "raw-observation.json")
        if os.path.exists(obs):
            observed = a_headline(json.load(open(obs, encoding="utf-8")), labels)
        rows.append({"id": gid, "kind": "relation" if gid.startswith("G1-M") else "fixture",
                     "expected": expected.get(gid, "SEE_FROZEN_RELATION_DEFINITION"),
                     "observed_headline": observed,
                     "pass": group.get("status") == "PASS", "status": group.get("status"),
                     "assertions": group.get("assertion_count"), "passed": group.get("passed"),
                     "failed": group.get("failed"), "failed_channel_not_emitted": len(missing),
                     "failed_value_or_evidence": len(failed) - len(missing),
                     "unasserted": group.get("unasserted_fields", []),
                     "failed_assertions": [{"id": a.get("id"), "constraint": a.get("constraint"),
                                            "expected": a.get("expected"), "observed": short(a.get("actual")),
                                            "kind": "CHANNEL_NOT_EMITTED" if a in missing else "VALUE_OR_EVIDENCE"}
                                           for a in failed]})
    write(rows, combo, prefix, summary.get("verdict"))


def b_suite(results_path, combo, prefix):
    report = json.load(open(results_path, encoding="utf-8"))
    rows = []
    for result in report.get("results", []):
        failures = result.get("failures", [])
        missing = [f for f in failures if B_MISSING in f]
        rows.append({"id": result["id"], "kind": "fixture", "expected": result.get("expected"),
                     "observed": result.get("observed"), "pass": result.get("pass") is True,
                     "status": "PASS" if result.get("pass") is True else "FAIL",
                     "failed": len(failures), "failed_channel_not_emitted": len(missing),
                     "failed_value_or_evidence": len(failures) - len(missing), "failures": failures})
    write(rows, combo, prefix, report.get("verdict"), report.get("blocker"))


def write(rows, combo, prefix, verdict, blocker=None):
    fixtures = [r for r in rows if r["kind"] == "fixture"]
    relations = [r for r in rows if r["kind"] == "relation"]
    head = {"combination": combo, "suite_verdict": verdict, "blocker": blocker,
            "fixtures_pass": sum(r["pass"] for r in fixtures), "fixtures_total": len(fixtures),
            "relations_pass": sum(r["pass"] for r in relations), "relations_total": len(relations)}
    with open(prefix + ".json", "w", encoding="utf-8") as handle:
        json.dump({"summary": head, "rows": rows}, handle, indent=1, ensure_ascii=False, sort_keys=True)
    lines = ["WO-M3x results, combination %s" % combo,
             "suite verdict: %s; fixtures pass %d/%d; relations pass %d/%d" % (
                 verdict, head["fixtures_pass"], head["fixtures_total"], head["relations_pass"], head["relations_total"])]
    if blocker:
        lines.append("blocker: %s" % blocker)
    lines.append("Per fixture: id, pass, failed checks (channel not emitted / value or evidence). "
                 "Expected and observed values are in the .json file next to this one.")
    lines.append("")
    for r in rows:
        lines.append("%s  pass=%s  status=%s  failed=%s (not_emitted=%s, value_or_evidence=%s)" % (
            r["id"], r["pass"], r["status"], r["failed"], r["failed_channel_not_emitted"], r["failed_value_or_evidence"]))
    with open(prefix + ".txt", "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    if sys.argv[1] == "a-suite":
        a_suite(*sys.argv[2:6])
    elif sys.argv[1] == "b-suite":
        b_suite(*sys.argv[2:5])
    else:
        raise SystemExit(__doc__)
