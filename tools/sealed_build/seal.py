# SPDX-License-Identifier: CC0-1.0
"""seal.py: seal a set of findings before others work, so the work can be compared after without convergence.

Co-authored (the owner + Claude). Stdlib only.

Owner, voice 2026-12-07: "write a file with the findings and code it, put it into a saved document or a saved
file that's sealed, and then we give that out to uh, the family to code something similar and we come back and
we consolidate ... because it's asking open questions."

    make DIR      print a manifest: every file under DIR with its sha256 and size, and one digest over all of them
    verify M DIR  check DIR against manifest M: MATCH, or each file that changed, appeared or went missing

The sealed files stay private; only the manifest is published. Opening the seal = publishing the files and running
verify: anyone can check that what is opened is what was sealed before the others' work came in.
"""
import hashlib
import json
import pathlib
import sys


def manifest(root):
    root = pathlib.Path(root)
    files = sorted(p for p in root.rglob("*") if p.is_file() and "__pycache__" not in p.parts)
    rows = [{"path": p.relative_to(root).as_posix(), "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
             "bytes": p.stat().st_size} for p in files]
    digest = hashlib.sha256("".join(f"{r['sha256']}  {r['path']}\n" for r in rows).encode()).hexdigest()
    return {"files": rows, "digest": digest, "rule": "digest = sha256 of '<sha256>  <path>\\n' per file, sorted by path"}


def verify(m, root):
    if "manifest" in m and "files" not in m:  # a published seal record wraps the manifest
        m = m["manifest"]
    now = {r["path"]: r["sha256"] for r in manifest(root)["files"]}
    was = {r["path"]: r["sha256"] for r in m["files"]}
    out = []
    for p in sorted(set(was) | set(now)):
        if p not in now:
            out.append(f"MISSING  {p}")
        elif p not in was:
            out.append(f"ADDED    {p}")
        elif now[p] != was[p]:
            out.append(f"CHANGED  {p}")
    return out


def main(argv):
    if len(argv) == 3 and argv[1] == "make":
        print(json.dumps(manifest(argv[2]), indent=1))
        return 0
    if len(argv) == 4 and argv[1] == "verify":
        diffs = verify(json.loads(pathlib.Path(argv[2]).read_text()), argv[3])
        print("MATCH" if not diffs else "\n".join(diffs))
        return 0 if not diffs else 1
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
