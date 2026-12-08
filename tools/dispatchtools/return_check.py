#!/usr/bin/env python3
"""return_check.py - TN11 heads pin checker and return verifier (JinnZ2 dispatch/TOOL_NEEDS.md).
Python 3 stdlib only; no network; phone-buildable.
written by: Claude (claude-opus-5-5) · TN11 build · 2026-12-07 · co-authored, CC0

What it does, mechanically, for one return zip (the steps done by hand for every return on 2026-12-07):
  - lists the members; refuses absolute paths and '..' (a zip is untrusted data)
  - SHA256SUMS: every listed member hashed and compared; lines that are not hash lines reported (often the signature);
    members not listed reported
  - signature: each text member carries "written by: <runner> (<model>) · <ORDER> ·"; missing or other-order lines
    reported
  - return.md: present; its heads line SHAs extracted; with --pin NAME=SHA each pin is looked for in return.md
  - order fingerprint: with --order FILE, the order's sha256 is printed (identical re-sent order -> same print)
It checks FORM, not truth: STRUCTURE_OK is not a finding about the content (GPT WO-X25 C).

usage:
  python3 return_check.py ZIP --order-id WO-X27 [--pin JinnZ2=a2506ee...] [--order ORDER.md]
exit: 0 structure ok; 1 one or more problems; 2 usage error
"""
import argparse
import hashlib
import re
import sys
import zipfile

HASH_LINE = re.compile(r"^([0-9a-f]{64})\s+\*?(.+)$")
SHA = re.compile(r"\b[0-9a-f]{7,40}\b")
TEXT_EXT = (".md", ".txt", ".csv", ".json", ".py", ".jsonl")


def _safe(name):
    return not (name.startswith("/") or ".." in name.split("/"))


def check(zip_path, order_id, pins=None, order_file=None):
    problems, notes = [], []
    with zipfile.ZipFile(zip_path) as z:
        names = [n for n in z.namelist() if not n.endswith("/")]
        for n in names:
            if not _safe(n):
                problems.append(f"UNSAFE_PATH {n}")
        names = [n for n in names if _safe(n)]
        by_base = {}
        for n in names:
            by_base.setdefault(n.split("/")[-1], []).append(n)
        sums = [n for n in names if n.split("/")[-1] == "SHA256SUMS"]
        if not sums:
            problems.append("NO_SHA256SUMS")
        listed = set()
        for s in sums:
            root = s[: -len("SHA256SUMS")]
            for i, line in enumerate(z.read(s).decode("utf-8", "replace").splitlines(), 1):
                if not line.strip():
                    continue
                m = HASH_LINE.match(line.strip())
                if not m:
                    notes.append(f"SHA256SUMS line {i} is not a hash line: {line.strip()[:80]}")
                    continue
                want, rel = m.group(1), m.group(2).strip()
                member = root + rel[2:] if rel.startswith("./") else root + rel
                listed.add(member)
                if member not in names:
                    problems.append(f"LISTED_NOT_PRESENT {rel}")
                    continue
                got = hashlib.sha256(z.read(member)).hexdigest()
                if got != want:
                    problems.append(f"HASH_MISMATCH {rel}")
        for n in names:
            if n not in listed and n.split("/")[-1] != "SHA256SUMS":
                notes.append(f"not listed in SHA256SUMS: {n}")
        sig = re.compile(r"written by:\s*(.+?)\s*\((.+?)\)\s*·\s*(WO-[A-Z0-9-]+)", re.I)
        runners = set()
        for n in names:
            if not n.lower().endswith(TEXT_EXT) or n.split("/")[-1] == "SHA256SUMS":
                continue
            head = z.read(n)[:4000].decode("utf-8", "replace")
            ms = sig.findall(head)
            if not ms:
                problems.append(f"UNSIGNED {n}")
                continue
            for runner, model, oid in ms:
                runners.add(f"{runner.strip()} ({model.strip()})")
                if oid.upper() != order_id.upper():
                    problems.append(f"OTHER_ORDER_SIGNATURE {n}: {oid}")
        rets = [n for n in names if n.split("/")[-1].lower().startswith("return") and n.lower().endswith(".md")]
        if not rets:
            problems.append("NO_RETURN_MD")
        heads = []
        for r in rets:
            text = z.read(r).decode("utf-8", "replace")
            for line in text.splitlines()[:40]:
                if "head" in line.lower() or "JinnZ2" in line or "Mathematic" in line:
                    heads += SHA.findall(line)
            for name, pin in (pins or {}).items():
                found = pin[:7] in text
                (notes if found else problems).append(
                    f"PIN {name}={pin[:12]} {'named in' if found else 'NOT named in'} {r}")
    fingerprint = None
    if order_file:
        fingerprint = hashlib.sha256(open(order_file, "rb").read()).hexdigest()
    return {"zip": zip_path, "order_id": order_id, "members": len(names), "runners": sorted(runners),
            "heads_shas_seen": sorted(set(heads)), "order_fingerprint": fingerprint,
            "problems": problems, "notes": notes,
            "state": "STRUCTURE_OK" if not problems else "PROBLEMS",
            "scope": "form only; says nothing about whether the content is true"}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("zip")
    ap.add_argument("--order-id", required=True)
    ap.add_argument("--pin", action="append", default=[], help="NAME=SHA")
    ap.add_argument("--order")
    a = ap.parse_args(argv)
    pins = {}
    for p in a.pin:
        if "=" not in p:
            ap.error("--pin takes NAME=SHA")
        k, v = p.split("=", 1)
        pins[k] = v
    r = check(a.zip, a.order_id, pins, a.order)
    print(f"{r['state']}  {r['zip']}  ({r['members']} members; {r['scope']})")
    print(f"  runners signed: {', '.join(r['runners']) or 'NONE'}")
    print(f"  head SHAs in return.md: {', '.join(r['heads_shas_seen']) or 'NONE'}")
    if r["order_fingerprint"]:
        print(f"  order fingerprint: {r['order_fingerprint']}")
    for p in r["problems"]:
        print(f"  PROBLEM {p}")
    for n in r["notes"]:
        print(f"  note    {n}")
    return 0 if not r["problems"] else 1


if __name__ == "__main__":
    sys.exit(main())
