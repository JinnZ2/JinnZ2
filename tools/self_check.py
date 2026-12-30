#!/usr/bin/env python3
"""self_check.py -- the repository checks itself: every tool's own test, every manifest re-hashed,
the ledger validated. Co-authored, CC0. Stdlib only, no network.

Owner, by voice 2026-12-06 09:12: "this repo is like a living environment, and it needs self
checks and self audits inside itself, for homeostasis and maintenance, on its own self, as well
as with anything interrelating with it."

Status: PROPOSED. Not established: that a clean run means the content is right. It means each
check that exists still passes, and every held byte still matches its recorded hash. Checks of
things that interrelate with this repository (sibling repos, returns relayed in) are listed
under NOT_COVERED until they exist.

  python3 tools/self_check.py          # exit 0 all pass, 1 any fail
"""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PY = [sys.executable, "-B"]

TESTS = [
    ("coldreader suite", PY + ["-m", "unittest", "discover", "-s", "tools/coldreader"]),
    ("ledger valid", PY + ["tools/coldreader/ledger.py", "check", "tools/coldreader/ledger_2026-12-05_06.jsonl"]),
    ("provenance scorer selftest", PY + ["dispatch/work/provenance_survival/score.py", "--selftest"]),
    ("residual_table selftest", PY + ["tools/multi_encoding_precheck/residual_table.py", "--selftest"]),
    ("precheck selftest", PY + ["tools/multi_encoding_precheck/precheck.py", "--selftest"]),
    ("nolang (E9) selftest", PY + ["tools/multi_encoding_precheck/nolang.py", "--selftest"]),
    ("open lists suite", PY + ["tools/test_owed_lists.py"]),
    ("open lists match the board", PY + ["tools/owed_lists.py", "--check"]),
]

NOT_COVERED = [
    "sibling repositories (formula-audit, explorative-math, study-aperture): each has its own suite; not run from here",
    "SHA256SUMS_source_* files: receipts of uploads under their upload names; the filed copies are renamed, so they are not re-hashed here",
    "claim support: whether a held quote supports a claim stays a reader's job",
]


def run_tests():
    out = []
    for name, cmd in TESTS:
        p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        tail = (p.stdout + p.stderr).strip().splitlines()[-1:] or [""]
        out.append((name, "PASS" if p.returncode == 0 else "FAIL", tail[0][:120]))
    return out


def manifests():
    out = []
    for m in sorted(ROOT.rglob("SHA256SUMS*")):
        if ".git" in m.parts or m.name.startswith("SHA256SUMS_source"):
            continue
        ok = bad = missing = 0
        problems = []
        for line in m.read_text(encoding="utf-8", errors="replace").splitlines():
            parts = line.strip().split(None, 1)
            if len(parts) != 2 or len(parts[0]) != 64:
                continue
            h, name = parts[0].lower(), parts[1].lstrip("*").strip()
            f = m.parent / name
            if not f.is_file():
                missing += 1
                problems.append(f"MISSING {name}")
            elif hashlib.sha256(f.read_bytes()).hexdigest() == h:
                ok += 1
            else:
                bad += 1
                problems.append(f"CHANGED {name}")
        state = "PASS" if not bad and not missing else "FAIL"
        out.append((str(m.relative_to(ROOT)), state, f"{ok} match, {bad} changed, {missing} missing", problems))
    return out


def main():
    fail = False
    print("self_check (counting rule: one line per check; nothing summed)")
    for name, state, tail in run_tests():
        fail |= state == "FAIL"
        print(f"  {state}  {name}: {tail}")
    print("manifests (folder SHA256SUMS re-hashed against held files):")
    for path, state, summary, problems in manifests():
        fail |= state == "FAIL"
        print(f"  {state}  {path}: {summary}")
        for p in problems[:5]:
            print(f"        {p}")
    print("NOT_COVERED:")
    for n in NOT_COVERED:
        print(f"  - {n}")
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
