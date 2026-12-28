#!/usr/bin/env python3
"""numcheck2.py - stdlib, read-only. Second reach of the number-provenance pass.

PROSE  (.md): percentages, N-fold multipliers and 0-1 scores stated in a
        paragraph with no citation marker in that paragraph.
CODE   (.py): UPPER_CASE module/class constants holding a float, with no
        provenance comment on the same or the preceding line.

Candidates only; a reader assigns the class. Usage:
  python3 -I numcheck2.py REPO_DIR [--json OUT]
"""
import ast, json, os, re, sys, collections

SKIP = {".git", "node_modules", "__pycache__", "superseded", "legacy", "venv", ".venv"}
CITE = re.compile(r"(https?://|doi\.org|\bdoi:|\[\d+\]|\[\^?\w+\]|\(\s*[A-Z][A-Za-z\-]+(?: et al\.?)?,? (?:19|20)\d\d\s*\)|"
                  r"\bsource[sd]?\b|\bref(?:erence)?s?\b|\bcited\b|\bper [A-Z]|\bassum(?:e|ed|ption)\b|"
                  r"\bPROPOSED\b|\bPLACEHOLDER\b|\bILLUSTRATIVE\b|\bTARGET\b|\bestimate[sd]?\b|"
                  r"\bmeasured\b|\bOBSERVED\b|\bDERIVED\b|\bsynthetic\b|\bexample\b)", re.I)
NUM = re.compile(r"(?<![\w.])(\d{1,3}(?:\.\d+)?)\s?%|(?<![\w.])(\d+(?:\.\d+)?)\s?[x×](?![\w])|"
                 r"\b(?:efficien\w*|accuracy|confidence|probability|score)\b[^.\n]{0,25}?\b(0\.\d{2,})\b", re.I)
PROV_COMMENT = re.compile(r"#.*(https?://|doi|source|ref|cite|assum|placeholder|tuned|fit|measured|"
                          r"empiric|illustrat|arbitrary|chosen|default|see |from |per |PROPOSED|DERIVED|OBSERVED)", re.I)


UNIT = (60.0, 24.0, 3600.0, 1000.0, 365.0, 365.25, 100.0, 1e3, 1e6, 1e9, 1e-3, 1e-6, 1e-9, 86400.0, 1024.0, 3.6, 2.54, 0.0254, 1.60934, 0.453592, 3.785)
KNOWN = (3.14159265, 2.71828183, 1.61803399, 0.61803399, 6.28318531, 1.41421356, 1.73205081, 0.5, 9.80665, 9.81, 299792458.0, 6.674e-11, 1.380649e-23, 6.62607015e-34, 8.314462618, 6.02214076e23, 5.670374419e-08)
REPORT = re.compile(r"(^|/)(audit|audits|results?|reviews?|runs?|ledger|findings|reports?)(/|$)|(^|/)[^/]*(REVIEW|RESULTS?|FINDINGS|AUDIT|CLAIM_TABLE|LEDGER)[^/]*\.md$", re.I)


def walk(repo, ext):
    for root, dirs, files in os.walk(repo):
        dirs[:] = [d for d in dirs if d not in SKIP and not d.startswith(".")]
        for fn in files:
            if fn.endswith(ext):
                yield os.path.join(root, fn)


def prose(repo):
    out = []
    for fp in walk(repo, ".md"):
        rel = os.path.relpath(fp, repo)
        try:
            text = open(fp, encoding="utf-8", errors="replace").read()
        except Exception:
            continue
        text = re.sub(r"```.*?```", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
        line = 1
        for para in re.split(r"(\n\s*\n)", text):
            if not para.strip() or para.strip() == "":
                line += para.count("\n"); continue
            if not CITE.search(para):
                for m in NUM.finditer(para):
                    ln = line + para[:m.start()].count("\n")
                    out.append(dict(kind="PROSE", file=rel, line=ln, match=m.group(0).strip()[:60],
                                    hint="REPORTED_RESULT" if REPORT.search(rel) else "CLAIM_OR_DESIGN"))
            line += para.count("\n")
    return out


def code(repo):
    out = []
    for fp in walk(repo, ".py"):
        rel = os.path.relpath(fp, repo)
        try:
            src = open(fp, encoding="utf-8", errors="replace").read()
            tree = ast.parse(src)
        except Exception:
            continue
        lines = src.splitlines()
        bodies = [tree.body] + [n.body for n in ast.walk(tree) if isinstance(n, ast.ClassDef)]
        for body in bodies:
            for node in body:
                if not isinstance(node, (ast.Assign, ast.AnnAssign)):
                    continue
                targets = node.targets if isinstance(node, ast.Assign) else [node.target]
                names = [t.id for t in targets if isinstance(t, ast.Name)]
                if not names or not all(n.isupper() and len(n) > 1 for n in names):
                    continue
                v = node.value
                if isinstance(v, ast.UnaryOp) and isinstance(v.op, ast.USub):
                    v = v.operand
                if not (isinstance(v, ast.Constant) and isinstance(v.value, float)):
                    continue
                i = node.lineno - 1
                ctx = lines[i] + "\n" + (lines[i - 1] if i > 0 else "")
                if PROV_COMMENT.search(ctx):
                    continue
                if any(abs(v.value - k) <= 1e-3 * max(1, abs(k)) for k in KNOWN + UNIT):
                    continue
                out.append(dict(kind="CODE", file=rel, line=node.lineno, match=f"{names[0]} = {v.value}"))
    return out


if __name__ == "__main__":
    repo = sys.argv[1]
    rows = prose(repo) + code(repo)
    c = collections.Counter(r["kind"] for r in rows)
    print("candidates:", dict(c), "| files:", len({r["file"] for r in rows}))
    if "--json" in sys.argv:
        json.dump(rows, open(sys.argv[sys.argv.index("--json") + 1], "w"), indent=1)
