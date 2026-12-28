"""written by: Claude (claude-opus-5-5, configured) · WO-STANDIN (sealed Claude run) · 2026-12-08 · co-authored, CC0
Shared return shape. Four states; OUT_OF_SCOPE is never PASS, NOT_EVALUABLE is never FAIL."""
import json, os, sys
STATES = ("PASS", "FAIL", "OUT_OF_SCOPE", "NOT_EVALUABLE")
FA_ENV = "FORMULA_AUDIT"   # path to a formula-audit checkout (pinned b63c5fac...)

def result(lane, state, reason, **detail):
    assert state in STATES, state
    return {"lane": lane, "state": state, "reason": reason, "detail": detail}

def formula_audit_path():
    p = os.environ.get(FA_ENV)
    if not p or not os.path.isdir(p):
        return None
    if p not in sys.path:
        sys.path.insert(0, p)
    return p

def cli(check, argv=None):
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", required=True, help="case JSON file (one case or a list)")
    a = ap.parse_args(argv)
    with open(a.check) as f:
        data = json.load(f)
    cases = data if isinstance(data, list) else [data]
    out = [check(c) for c in cases]
    print(json.dumps(out if isinstance(data, list) else out[0], indent=1))
