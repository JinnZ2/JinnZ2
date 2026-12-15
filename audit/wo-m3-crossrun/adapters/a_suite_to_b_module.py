#!/usr/bin/env python3
"""WO-M3x thin adapter: Set A harness  ->  Set B module.

Exposes Set A's call surface ``audit_assignments(...)`` and forwards to Set B's
``assess_assignments(...)``. Every translation is listed in
MAPPING_a_suite_to_b_module.md. Neither module file nor either expectations
file is modified: the Set B module is loaded from a caller-pinned path, its
SHA-256 is verified, and two module-object attributes are wrapped at the input
boundary only (declaration JSON parsing and blob acquisition). No assessment
logic, verifier logic, or output value is synthesized here.

Python >= 3.8, stdlib only. Environment:
  WO_M3X_TARGET_MODULE  absolute path of Set B tools/agent_preflight.py (required)
  WO_M3X_RAW_DIR        optional directory; untranslated Set B results are written
                        there (outside every fixture repository) for provenance.
"""
import copy
import hashlib
import importlib.util
import json
import os
import sys

ADAPTER_ID = "WO-M3x/a_suite_to_b_module/1"
PINNED_TARGET_SHA256 = "adc10d1c8d5ac30fd4b05963bb114f6f63e8e3bd49ef126ab0c81db85c88b74e"

# Set A content-catalog record shape (expectations.json content_catalog):
#   record: <key>\nid: <ID>\nref: <literal>\nmeta: <value>\n
# Set A's wire grammar declares these four lines as separate regexes but does not
# fix their order; the order below is taken from the A content catalog. The
# adapter refuses any A declaration whose patterns are not exactly these
# strings (or the two frozen variants) rather than guessing a composition.
A_RECORD_START = "^record: (.+)$"
A_SEMANTIC = "^ref: (.+)$"
A_METADATA = "^meta: (.*)$"
A_ASSIGNMENT_ALLOWED = {
    "^id: (X-[0-9]{3})$": r"id: (?P<id>X-[0-9]{3})",
    "^disabled-id: (X-[0-9]{3})$": r"disabled-id: (?P<id>X-[0-9]{3})",
}


def _load_target():
    path = os.environ.get("WO_M3X_TARGET_MODULE")
    if not path:
        raise RuntimeError("WO_M3X_TARGET_MODULE must name the pinned Set B module")
    data = open(path, "rb").read()
    got = hashlib.sha256(data).hexdigest()
    if got != PINNED_TARGET_SHA256:
        raise RuntimeError("Set B module SHA-256 %s != pinned %s" % (got, PINNED_TARGET_SHA256))
    spec = importlib.util.spec_from_file_location("wo_m3x_set_b_module", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module, path, got


B, TARGET_PATH, TARGET_SHA256 = _load_target()
_CTX = {"repository": None, "unavailable": set(), "translations": []}


# ---------------------------------------------------------------- input: declaration
def _is_set_a_declaration(value):
    return (isinstance(value, dict) and value.get("schema_version") == "1" and
            isinstance(value.get("namespaces"), list) and
            all(isinstance(ns, dict) and "record_start_pattern" in ns for ns in value["namespaces"]))


def _translate_namespace(ns):
    """One Set A wire namespace -> one Set B IDENTIFIER namespace (see MAPPING M-D*)."""
    notes = []
    out = {"namespace": ns["namespace"], "version": ns.get("version", "VOID"), "kind": "IDENTIFIER",
           "paths": list(ns.get("paths", [])), "exclusions": list(ns.get("exclude", [])),
           "identifier_pattern": ns["identifier_pattern"]}
    # M-D6 fixed-value fields: Set B accepts exactly one value.
    out["normalization"] = ["NFC", "trim"]
    notes.append({"field": "normalizations", "source": ns.get("normalizations"), "target": out["normalization"],
                  "reason": "Set B accepts only [NFC, trim]; Set A literal identity not expressible"})
    out["permitted_cardinality"] = 1
    notes.append({"field": "cardinality", "source": ns.get("cardinality"), "target": 1,
                  "reason": "Set B accepts only permitted_cardinality 1"})
    out["historical_retention"] = {"scope": "all", "identifier_reuse": "forbidden"}
    notes.append({"field": "reuse_permission/history", "source": [ns.get("reuse_permission"), ns.get("history")],
                  "target": out["historical_retention"],
                  "reason": "Set B accepts only scope all + identifier_reuse forbidden"})
    auth = ns.get("authorization") if isinstance(ns.get("authorization"), dict) else {}
    req = {}
    for op in ("CREATE", "DELETE"):
        if auth.get(op) in ("REQUIRED",):
            req[op] = True
        elif auth.get(op) in ("NOT_REQUIRED", "PERMITTED_WITHOUT_AUTHORIZATION"):
            req[op] = False
    out["authorization_requirements"] = req
    notes.append({"field": "authorization", "source": auth, "target": req,
                  "reason": "Set B has booleans for CREATE/DELETE only; REASSIGN and RELOCATE_AND_REASSIGN "
                            "are fixed REQUIRED and RELOCATE/NO_CHANGE/METADATA_CHANGE/REFERENCE_ONLY fixed "
                            "NOT_REQUIRED inside Set B"})
    if ns.get("reference_pattern"):
        out["references"] = {"paths": ["*"], "exclusions": [".fixture/"],
                             "pattern": "(" + ns["reference_pattern"] + ")", "identifier_group": 1}
    # M-D3 assignment composition
    if "assignment_pattern" in ns:
        if (ns.get("record_start_pattern") != A_RECORD_START or ns.get("metadata_pattern") != A_METADATA or
                ns["assignment_pattern"] not in A_ASSIGNMENT_ALLOWED or ns.get("id_group") != 1 or
                ns.get("semantic_pattern", A_SEMANTIC) != A_SEMANTIC):
            raise ValueError("WO-M3x adapter: Set A pattern set outside the pinned composition; refusing")
        semantic = r"ref: (?P<statement>.+)" if "semantic_pattern" in ns else r"ref: .+"
        pattern = (r"^record: (?P<locator>.+)\n" + A_ASSIGNMENT_ALLOWED[ns["assignment_pattern"]] +
                   r"\n" + semantic + r"\nmeta: (?P<meta>.*)$")
        rule = {"adapter": "regex", "pattern": pattern, "flags": ["MULTILINE"], "identifier_group": "id",
                "structural_rule": {"group": "locator"}, "metadata_groups": ["meta"]}
        if "semantic_pattern" in ns:
            rule["statement_group"] = "statement"
        out["assignment"] = rule
    return out, notes


def _translate_declaration(value):
    namespaces, notes = [], []
    for ns in value["namespaces"]:
        translated, n = _translate_namespace(ns)
        namespaces.append(translated)
        notes.append({"namespace": ns["namespace"], "notes": n})
    provenance = value.get("provenance")
    if not isinstance(provenance, dict):
        provenance = {"source": provenance}
    out = {"schema_version": 1, "version": value["version"], "repository": _CTX["repository"],
           "provenance": provenance, "namespaces": namespaces}
    _CTX["translations"].append({"source_version": value["version"], "notes": notes})
    return out


_orig_json_text = B._json_text


def _json_text(raw):
    value = _orig_json_text(raw)
    return _translate_declaration(value) if _is_set_a_declaration(value) else value


B._json_text = _json_text

# ---------------------------------------------------------------- input: removal-only fault map
_orig_blob = B._AssignmentAssessor.blob


def _blob(self, commit, path):
    if (commit, path) in _CTX["unavailable"]:
        raise B._AcquisitionError("WO-M3x removal-only override: blob unavailable at %s:%s" % (commit, path))
    return _orig_blob(self, commit, path)


B._AssignmentAssessor.blob = _blob


# ---------------------------------------------------------------- output: key/shape renames only
def _location(value):
    if not isinstance(value, list):
        return value
    out = []
    for item in value:
        item = dict(item)
        if "blob_sha" in item:
            item["blob"] = item.pop("blob_sha")
        if "line_range" in item:
            item["lines"] = item.pop("line_range")
        out.append(item)
    return out


def _anchors(value):
    """M-O7: every Set B evidence anchor {repository, revision, path, blob_sha, line_range, ...}
    anywhere in the result gets Set A's key names (blob_sha -> blob, line_range -> lines). Keys only."""
    if isinstance(value, list):
        return [_anchors(v) for v in value]
    if not isinstance(value, dict):
        return value
    out = {k: _anchors(v) for k, v in value.items()}
    if "revision" in out and "path" in out and ("blob_sha" in out or "line_range" in out):
        if "blob_sha" in out:
            out["blob"] = out.pop("blob_sha")
        if "line_range" in out:
            out["lines"] = out.pop("line_range")
    return out


def _semantic(value):
    if isinstance(value, list):
        return [x["raw"] if isinstance(x, dict) and "raw" in x else x for x in value]
    return value


def _map_output(raw):
    out = copy.deepcopy(raw)
    if "base_tip" in out:
        out["base_commit"] = out.pop("base_tip")
    if "head" in out:
        out["head_commit"] = out.pop("head")
    migration = out.pop("declaration_migration", None)
    if isinstance(migration, dict) and isinstance(migration.get("changes"), list):
        out["declaration_migrations"] = migration["changes"]
    for record in out.get("records", []):
        for key in ("previous_assignment_location", "new_assignment_location"):
            if key in record:
                record[key] = _location(record[key])
        for key in ("previous_semantic_reference", "new_semantic_reference"):
            if key in record:
                record[key] = _semantic(record[key])
    return _anchors(out)


def audit_assignments(repo, base, head="HEAD", declaration_path=None, repository=None,
                      authorization_provider=None, evidence_overrides=None, rename_threshold=None):
    overrides = evidence_overrides or {}
    unmapped = []
    if authorization_provider is not None:
        unmapped.append({"input": "authorization_provider", "status": "NOT_FORWARDED",
                         "reason": "Set B has no external verifier parameter; its authority comes only from "
                                   "BASE-pinned in-Git authorities/approvals"})
    if overrides.get("history_incomplete"):
        unmapped.append({"input": "evidence_overrides.history_incomplete", "status": "NOT_FORWARDED",
                         "value": overrides.get("history_incomplete"), "reason": overrides.get("reason"),
                         "why": "Set B has no call-level history-removal input"})
    _CTX["repository"] = repository
    _CTX["unavailable"] = set(tuple(x) for x in overrides.get("unavailable_blobs", []))
    _CTX["translations"] = []
    if isinstance(rename_threshold, int) and not isinstance(rename_threshold, bool):
        threshold = "%d%%" % rename_threshold
    else:
        threshold = rename_threshold
    raw = B.assess_assignments(repo, base, head=head, declaration_path=declaration_path,
                               repository=repository, rename_threshold=threshold)
    raw_dir = os.environ.get("WO_M3X_RAW_DIR")
    if raw_dir:
        os.makedirs(raw_dir, exist_ok=True)
        name = hashlib.sha256(json.dumps([repo, base, head, threshold, sorted(_CTX["unavailable"]),
                                          bool(authorization_provider)], sort_keys=True).encode()).hexdigest()[:16]
        with open(os.path.join(raw_dir, name + ".json"), "w", encoding="utf-8") as handle:
            json.dump({"call": {"repo": repo, "base": base, "head": head, "repository": repository,
                                "rename_threshold": threshold, "unavailable_blobs": sorted(_CTX["unavailable"])},
                       "unmapped_inputs": unmapped, "declaration_translations": _CTX["translations"],
                       "set_b_raw_result": raw}, handle, indent=1, sort_keys=True, ensure_ascii=False)
    out = _map_output(raw)
    out["wo_m3x_adapter"] = {"adapter": ADAPTER_ID, "target_module_sha256": TARGET_SHA256,
                             "unmapped_inputs": unmapped, "declaration_translations": _CTX["translations"]}
    return out
