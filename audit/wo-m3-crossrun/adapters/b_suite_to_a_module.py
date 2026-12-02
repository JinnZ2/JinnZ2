#!/usr/bin/env python3
"""WO-M3x thin adapter: Set B runner  ->  Set A module.

Exposes Set B's call surface ``assess_assignments(...)`` and ``check(...)`` and
forwards to Set A's ``audit_assignments(...)`` and ``check(...)``. Every
translation is listed in MAPPING_b_suite_to_a_module.md. Neither module file
nor either expectations file is modified: the Set A module is loaded from a
caller-pinned path, its SHA-256 is verified, it is registered in sys.modules
(Set A uses @dataclass, which needs that registration; Set B's runner does not
register the module it loads, which is why the raw cross-run refused), and one
module-object attribute (declaration compilation) is wrapped at the input
boundary only. No assessment logic or output value is synthesized here except
the B-shape semantic reference digest listed as M-O5 in the mapping file.

Python >= 3.8, stdlib only. Environment:
  WO_M3X_TARGET_MODULE  absolute path of Set A tools/agent_preflight.py (required)
  WO_M3X_RAW_DIR        optional directory; untranslated Set A results are written
                        there (outside every fixture repository) for provenance.
"""
import copy
import hashlib
import importlib.util
import json
import os
import sys

ADAPTER_ID = "WO-M3x/b_suite_to_a_module/1"
PINNED_TARGET_SHA256 = "00328438ac4794278e63e26030103c265133b87e47a81e0d5afee0e465773800"

# Pinned Set B runner grammar (tools/agent_preflight_g1_fixtures.py RECORD_PATTERN).
B_RECORD_PATTERN = (
    r'^BEGIN (?P<id>[A-Za-z]+-[0-9]+)\nstatement<<<\n'
    r'(?P<statement>.*?)\n>>>statement\n'
    r'status: (?P<status>[^\n]*)\ndated_note: (?P<dated_note>[^\n]*)\nEND\n')
A_RECORD_START = r'^BEGIN ([A-Za-z]+-[0-9]+)$'
A_ASSIGNMENT = r'^BEGIN ([A-Za-z]+-[0-9]+)$'
A_SEMANTIC = '^statement<<<\\n([\\s\\S]*?)\\n>>>statement$'
A_METADATA = r'^((?:status|dated_note): .*)$'

# Set B fixed per-operation rules (B module: REASSIGN and RELOCATE_AND_REASSIGN
# always require authorization; others not), CREATE/DELETE from the declaration.
B_FIXED_AUTH = {"REASSIGN": "REQUIRED", "RELOCATE_AND_REASSIGN": "REQUIRED",
                "RELOCATE": "NOT_REQUIRED", "NO_CHANGE": "NOT_REQUIRED",
                "METADATA_CHANGE": "NOT_REQUIRED", "REFERENCE_ONLY": "NOT_REQUIRED"}


def _load_target():
    path = os.environ.get("WO_M3X_TARGET_MODULE")
    if not path:
        raise RuntimeError("WO_M3X_TARGET_MODULE must name the pinned Set A module")
    data = open(path, "rb").read()
    got = hashlib.sha256(data).hexdigest()
    if got != PINNED_TARGET_SHA256:
        raise RuntimeError("Set A module SHA-256 %s != pinned %s" % (got, PINNED_TARGET_SHA256))
    spec = importlib.util.spec_from_file_location("wo_m3x_set_a_module", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module, path, got


A, TARGET_PATH, TARGET_SHA256 = _load_target()
_CTX = {"translations": []}


# ---------------------------------------------------------------- input: declaration
def _glob(pattern):
    """B fnmatch scope ('dir/' = prefix, '*' crosses '/') -> A POSIX glob."""
    if any(ch in pattern for ch in "?[]"):
        raise ValueError("WO-M3x adapter: glob metacharacter outside pinned set; refusing")
    if pattern.endswith("/"):
        return pattern + "**"
    return pattern.replace("**", "\0").replace("*", "**").replace("\0", "**")


def _translate_namespace(ns, declaration):
    notes = []
    out = {"namespace": ns["namespace"], "version": ns.get("version"),
           "paths": [_glob(p) for p in ns.get("paths", [])],
           "exclude": [_glob(p) for p in ns.get("exclusions", [])],
           "identifier_pattern": ns["identifier_pattern"]}
    out["normalizations"] = []
    notes.append({"field": "normalization", "source": ns.get("normalization"), "target": [],
                  "reason": "Set A accepts only [] (literal identity); NFC+trim not expressible"})
    retention = ns.get("historical_retention") or {}
    out["history"] = {"scope": "ALL_AVAILABLE", "required": True}
    notes.append({"field": "historical_retention.scope", "source": retention.get("scope"),
                  "target": out["history"], "reason": "Set A accepts only ALL_AVAILABLE/required true"})
    reuse = retention.get("identifier_reuse")
    out["reuse_permission"] = {"forbidden": "PROHIBITED"}.get(reuse, "VOID")
    if ns.get("permitted_cardinality") == 1:
        out["cardinality"] = {"min": 0, "max": 1}
        notes.append({"field": "permitted_cardinality", "source": 1, "target": out["cardinality"],
                      "reason": "B integer 1 read as at most one active assignment; min 0 because B "
                                "permits DELETE"})
    auth = dict(B_FIXED_AUTH)
    for op in ("CREATE", "DELETE"):
        value = (ns.get("authorization_requirements") or {}).get(op)
        if value is True:
            auth[op] = "REQUIRED"
        elif value is False:
            auth[op] = "NOT_REQUIRED"
    if ns.get("kind") == "LABEL" or "assignment" not in ns:
        auth = {}
    out["authorization"] = auth
    references = ns.get("references")
    if isinstance(references, dict) and references.get("pattern"):
        out["reference_pattern"] = references["pattern"]
        notes.append({"field": "references.paths/exclusions", "source": [references.get("paths"),
                      references.get("exclusions")], "target": "UNMAPPED",
                      "reason": "Set A scans every non-declaration file for reference_pattern; no "
                                "reference scope field exists"})
    rule = ns.get("assignment")
    if isinstance(rule, dict):
        if (rule.get("pattern") != B_RECORD_PATTERN or rule.get("identifier_group") != "id" or
                rule.get("structural_rule") != {"identifier_prefix": "record:"} or
                rule.get("metadata_groups") != ["status", "dated_note"] or
                rule.get("statement_group", "statement") != "statement"):
            raise ValueError("WO-M3x adapter: Set B record grammar outside the pinned decomposition; refusing")
        out["record_start_pattern"] = A_RECORD_START
        out["assignment_pattern"] = A_ASSIGNMENT
        out["id_group"] = 1
        out["metadata_pattern"] = A_METADATA
        if "statement_group" in rule:
            out["semantic_pattern"] = A_SEMANTIC
            out["semantic_group"] = 1
            out["semantic_rule_version"] = "%s/%s" % (declaration.get("version"), ns.get("version"))
    for field in ("claims", "kind"):
        if field in ns:
            notes.append({"field": field, "source": ns[field], "target": "UNMAPPED",
                          "reason": "no Set A declaration field" if field == "claims" else
                                    "Set A has no namespace kind; a LABEL namespace becomes a namespace "
                                    "without assignment_pattern" if ns[field] == "LABEL" else
                                    "IDENTIFIER is Set A's only namespace behavior"})
    return out, notes


def _is_set_b_declaration(value):
    return isinstance(value, dict) and value.get("schema_version") == 1 and isinstance(value.get("namespaces"), list)


_orig_compile = A._compile_declaration


def _compile_declaration(raw):
    try:
        value = json.loads(raw.decode("utf-8"))
    except Exception:
        return _orig_compile(raw)
    if not _is_set_b_declaration(value):
        return _orig_compile(raw)
    namespaces, notes = [], []
    label_policy = os.environ.get("WO_M3X_LABEL_NAMESPACE", "keep")
    if label_policy not in ("keep", "omit"):
        raise ValueError("WO_M3X_LABEL_NAMESPACE must be keep or omit")
    for ns in value["namespaces"]:
        if ns.get("kind") == "LABEL" and label_policy == "omit":
            notes.append({"namespace": ns["namespace"], "notes": [{"field": "namespace", "source": "kind LABEL",
                          "target": "OMITTED", "reason": "variant WO_M3X_LABEL_NAMESPACE=omit"}]})
            continue
        translated, n = _translate_namespace(ns, value)
        namespaces.append(translated)
        notes.append({"namespace": ns["namespace"], "notes": n})
    top = [{"field": f, "source": value[f], "target": "UNMAPPED",
            "reason": "Set A authorization comes only from an external authorization_provider callback"
                      if f in ("approvals", "authorities") else "no Set A declaration field"}
           for f in ("repository", "approvals", "authorities", "required_commits") if f in value]
    translated = {"schema_version": "1", "version": value["version"], "provenance": value["provenance"],
                  "namespaces": namespaces}
    _CTX["translations"].append({"source_version": value["version"], "top_level": top, "notes": notes})
    return _orig_compile(json.dumps(translated).encode("utf-8"))


A._compile_declaration = _compile_declaration


# ---------------------------------------------------------------- output: key/shape renames only
def _location(value, prefix=True):
    if not isinstance(value, list):
        return value
    out = []
    for item in value:
        item = dict(item)
        if "blob" in item:
            item["blob_sha"] = item.pop("blob")
        if "lines" in item:
            item["line_range"] = item.pop("lines")
        if prefix and isinstance(item.get("structural_locator"), str) and item["structural_locator"] != "VOID":
            # M-O4: Set B structural_rule {identifier_prefix: 'record:'} has no Set A field;
            # Set A emits the record_start capture (the identifier) as the locator.
            item["structural_locator"] = "record:" + item["structural_locator"]
        out.append(item)
    return out


def _anchors(value):
    """M-O9: every Set A evidence anchor {repository, revision, path, blob, lines, ...} anywhere in
    the result gets Set B's key names (blob -> blob_sha, lines -> line_range). Keys only."""
    if isinstance(value, list):
        return [_anchors(v) for v in value]
    if not isinstance(value, dict):
        return value
    out = {k: _anchors(v) for k, v in value.items()}
    if "revision" in out and "path" in out and ("blob" in out or "lines" in out):
        if "blob" in out:
            out["blob_sha"] = out.pop("blob")
        if "lines" in out:
            out["line_range"] = out.pop("lines")
    return out


def _episodes(history):
    """M-O10: Set A history episodes {origin_commit, bindings[{location, semantic_reference}]} ->
    Set B episode keys {origin, assignment_locations, semantic_references}. Values are Set A's own."""
    for identity in history:
        if not isinstance(identity, dict):
            continue
        for episode in identity.get("episodes", []) if isinstance(identity.get("episodes"), list) else []:
            if not isinstance(episode, dict):
                continue
            if "origin_commit" in episode:
                episode["origin"] = episode["origin_commit"]
            bindings = episode.get("bindings")
            if isinstance(bindings, list):
                # Set A episode bindings cover every revision in the episode; Set B's episode
                # locations are the original binding. Keep the Set A bindings observed at the
                # Set A origin_commit revision.
                origin = episode.get("origin_commit")
                bindings = [b for b in bindings if isinstance(b, dict) and isinstance(b.get("location"), dict)
                            and b["location"].get("revision") == origin]
                episode["assignment_locations"] = _location([b.get("location") for b in bindings
                                                             if isinstance(b, dict) and isinstance(b.get("location"), dict)])
                episode["semantic_references"] = _semantic(bindings, [])
    return history


def _semantic(bindings, strings):
    """M-O5: A raw strings + A binding semantic_reference -> B-shaped objects."""
    if not isinstance(bindings, list) or not isinstance(strings, list):
        return strings
    out = []
    for binding in bindings:
        ref = binding.get("semantic_reference") if isinstance(binding, dict) else None
        if not isinstance(ref, dict) or not isinstance(ref.get("raw"), str):
            return strings
        item = {"raw": ref["raw"], "canonical": ref.get("canonical"), "extraction_rule": ref.get("rule"),
                "declaration_version": ref.get("rule_version")}
        if isinstance(ref.get("canonical"), str):
            item["sha256"] = hashlib.sha256(ref["canonical"].encode("utf-8")).hexdigest()
        out.append(item)
    return out


def _map_output(raw):
    out = copy.deepcopy(raw)
    if "base_commit" in out:
        out["base_tip"] = out.pop("base_commit")
    if "head_commit" in out:
        out["head"] = out.pop("head_commit")
    if isinstance(out.get("declaration_migrations"), list):
        out["declaration_migration"] = {"changes": out.pop("declaration_migrations")}
    if isinstance(out.get("history"), list):
        out["history"] = {"identifiers": _episodes(out["history"])}
    if isinstance(out.get("assignment_declaration_reference"), dict):
        anchor = _location([out["assignment_declaration_reference"]], prefix=False)[0]
        out["declarations"] = [{"assignment_declaration_reference": anchor,
                                "declaration_digest": out.get("declaration_digest"),
                                "version": out.get("declaration_version")}]
    for record in out.get("records", []):
        for key in ("previous_assignment_location", "new_assignment_location"):
            if key in record:
                record[key] = _location(record[key])
        if "previous_semantic_reference" in record:
            record["previous_semantic_reference"] = _semantic(record.get("previous_bindings"),
                                                              record["previous_semantic_reference"])
        if "new_semantic_reference" in record:
            record["new_semantic_reference"] = _semantic(record.get("new_bindings"),
                                                         record["new_semantic_reference"])
    return _anchors(out)


def _dump(kind, call, raw):
    raw_dir = os.environ.get("WO_M3X_RAW_DIR")
    if not raw_dir:
        return
    os.makedirs(raw_dir, exist_ok=True)
    name = kind + "-" + hashlib.sha256(json.dumps(call, sort_keys=True).encode()).hexdigest()[:16]
    with open(os.path.join(raw_dir, name + ".json"), "w", encoding="utf-8") as handle:
        json.dump({"call": call, "declaration_translations": _CTX["translations"], "set_a_raw_result": raw},
                  handle, indent=1, sort_keys=True, ensure_ascii=False, default=str)


def assess_assignments(repo, base, head="HEAD", declaration_path="ASSIGNMENT_DECLARATIONS.json",
                       repository=None, rename_threshold="50%"):
    _CTX["translations"] = []
    threshold = rename_threshold
    if isinstance(rename_threshold, str) and rename_threshold.endswith("%") and rename_threshold[:-1].isdigit():
        threshold = int(rename_threshold[:-1])
    raw = A.audit_assignments(repo, base, head=head, declaration_path=declaration_path,
                              repository=repository, authorization_provider=None,
                              evidence_overrides=None, rename_threshold=threshold)
    _dump("assess", {"repo": repo, "base": base, "head": head, "declaration_path": declaration_path,
                     "repository": repository, "rename_threshold": threshold}, raw)
    out = _map_output(raw)
    out["wo_m3x_adapter"] = {"adapter": ADAPTER_ID, "target_module_sha256": TARGET_SHA256,
                             "declaration_translations": _CTX["translations"],
                             "label_namespace_policy": os.environ.get("WO_M3X_LABEL_NAMESPACE", "keep"),
                             "unmapped_inputs": [{"input": "authorization_provider", "status": "NONE_SUPPLIED",
                                                  "reason": "Set B runner supplies in-Git approvals only"}]}
    return out


def check(repo, base="main", remote="origin", id_regex=None, fetch=True, branch=None, id_assign_regex=None,
          assignment_declarations="ASSIGNMENT_DECLARATIONS.json", assignment_json=None, **kwargs):
    _CTX["translations"] = []
    holds, notes = A.check(repo, base=base, remote=remote, id_regex=id_regex, fetch=fetch, branch=branch,
                           id_assign_regex=id_assign_regex, assignment_declaration=assignment_declarations,
                           assignment_report=assignment_json, **kwargs)
    _dump("check", {"repo": repo, "base": base, "branch": branch,
                    "assignment_declaration": assignment_declarations}, {"holds": holds, "notes": notes})
    return holds, notes
