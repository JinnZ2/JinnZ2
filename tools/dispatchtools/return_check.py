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
It checks FORM, not truth: STRUCTURE_OK is not a finding about the content (GPT WO-X25 C). A signature line is
syntax, not authentication.
GPT WO-X33 (adversarial run, 66 probes) tightened it: an unlisted member, a malformed hash line, a duplicate member
name, a backslash or drive-letter path, a signature without a date, two different signers, a pin matched only on its
first 7 characters or on another repo's line, and a return file not named exactly return.md are now PROBLEMS;
the whole member is searched for its signature, not the first 4000 bytes.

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
TEXT_EXT = (".md", ".txt", ".csv", ".json", ".py", ".jsonl", ".sh", ".tsv", ".yml", ".yaml", ".toml", ".cfg", ".ini",
            ".html", ".js", ".mjs", ".xml", ".log")   # Indus WO-X33 A3: an unsigned .sh passed silently


DRIVE = re.compile(r"^[A-Za-z]:")
SIG_LINE = re.compile(r"^[#>*\s]*(?:\"_?signature\"\s*:\s*\")?written by:\s*(.+?)\s*\((.+?)\)\s*·\s*(WO-[A-Z0-9-]+)\s*·\s*(\d{4}-\d{2}-\d{2})",
                      re.I | re.M)


def _safe(name):
    return not (name.startswith("/") or "\\" in name or DRIVE.match(name) or ".." in name.split("/"))


def check(zip_path, order_id, pins=None, order_file=None):
    problems, notes = [], []
    with zipfile.ZipFile(zip_path) as z:
        names = [n for n in z.namelist() if not n.endswith("/")]
        for n in sorted({n for n in names if names.count(n) > 1}):
            problems.append(f"DUPLICATE_MEMBER {n}: two entries under one name, the bytes are ambiguous")
        names = list(dict.fromkeys(names))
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
                    if line.lstrip().startswith("#") or "written by:" in line.lower():
                        notes.append(f"SHA256SUMS line {i} is not a hash line: {line.strip()[:80]}")
                    else:
                        problems.append(f"BAD_HASH_LINE SHA256SUMS line {i}: {line.strip()[:80]}")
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
                problems.append(f"NOT_LISTED {n}: not covered by SHA256SUMS")
        runners = set()
        carried = re.compile(r"^[#>*\s]*written by:\s*(.+?)\s*\((.+?)\)\s*·\s*([^·\n]+?)\s*·\s*\d{4}-\d{2}-\d{2}", re.M)
        for n in names:
            if n.split("/")[-1] == "SHA256SUMS":
                continue
            if not n.lower().endswith(TEXT_EXT):
                notes.append(f"NOT_SIGNATURE_CHECKED {n}: not a text type this tool reads (hash checked only)")
                continue
            raw = z.read(n)
            body = raw.decode("utf-16") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("utf-8", "replace")
            ms = SIG_LINE.findall(body)
            if not ms and n.lower().endswith(".json") and body.strip() in ("[]", "{}"):
                notes.append(f"UNSIGNABLE {n}: an empty JSON value cannot carry a signature (Indus WO-X33 F6)")
                continue
            if not ms and carried.search(body):
                c = carried.search(body)
                notes.append(f"CARRIED {n}: signed '{c.group(3)}' by {c.group(1)}, not this order: a carried file"
                             " (Indus WO-X33 A13); say so in return.md")
                continue
            if not ms:
                problems.append(f"UNSIGNED {n} (no line 'written by: <runner> (<model>) · <ORDER> · <YYYY-MM-DD>')")
                continue
            for runner, model, oid, _day in ms:
                runners.add(f"{runner.strip()} ({model.strip()})")
                if oid.upper() != order_id.upper():
                    problems.append(f"OTHER_ORDER_SIGNATURE {n}: {oid}")
        if len({r.split(" (")[0].lower() for r in runners}) > 1:
            problems.append(f"MIXED_SIGNERS {sorted(runners)}: one return, more than one runner; say why in return.md")
        rets = [n for n in names if n.split("/")[-1] == "return.md"]
        if not rets:
            problems.append("NO_RETURN_MD")
        heads = []
        for r in rets:
            text = z.read(r).decode("utf-8", "replace")
            for line in text.splitlines()[:40]:
                if "head" in line.lower() or "JinnZ2" in line or "Mathematic" in line:
                    heads += SHA.findall(line)
            for name, pin in (pins or {}).items():
                pin = pin.lower()
                found = False
                for line in text.splitlines():
                    if name.lower() not in line.lower():
                        continue            # the pin must sit on its own repo's line (GPT WO-X33 A11)
                    for tok in SHA.findall(line.lower()):
                        if pin.startswith(tok) or tok.startswith(pin):   # one is a prefix of the other, >= 7 chars
                            found = True
                (notes if found else problems).append(
                    f"PIN {name}={pin[:12]} {'named in' if found else 'NOT named on a ' + name + ' line in'} {r}")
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
