# SPDX-License-Identifier: CC0-1.0
"""ots.py: third-party time anchor for a seal record. OpenTimestamps format, stdlib only.

Co-authored (the owner + Claude). PROPOSED; see "Status" in README.md.

A seal record (dispatch/seals/<date>_<WO>.json) proves what was sealed. Its date rests on the
sealer's own word and on a repo the sealer controls. An OpenTimestamps proof moves the date to an
outside record: public calendar servers aggregate the hash and commit it to a Bitcoin block.

What leaves this machine: per calendar, one 32-byte value sha256(sha256(FILE) || 16 random bytes).
The file, and even its own sha256, never leave. The random bytes stay in the .ots file.

    stamp FILE...      write FILE.ots for each FILE (submits to the calendars below)
    upgrade FILE.ots   ask each pending calendar for the finished path; rewrite FILE.ots if any came back
    info FILE.ots      the file digest the proof covers, and every attestation in it
    check FILE         FILE.ots exists and covers sha256(FILE): MATCH or MISMATCH (no network)

Proof states, as reported by info:
    PENDING <uri>         submitted; the calendar has not yet committed it to a block (hours)
    BITCOIN <height>      committed; anyone can check it against that block's merkle root
Checking a BITCOIN line against the chain is not done here (no block source in stdlib).
The official client does it: `ots verify FILE.ots` (pip package opentimestamps-client).
"""
import hashlib
import os
import sys
import urllib.error
import urllib.request

CALENDARS = (
    "https://a.pool.opentimestamps.org",
    "https://b.pool.opentimestamps.org",
    "https://a.pool.eternitywall.com",
)
MAGIC = b"\x00OpenTimestamps\x00\x00Proof\x00\xbf\x89\xe2\xe8\x84\xe8\x92\x94"
VERSION = 1
SHA256, SHA1, RIPEMD160, KECCAK256 = 0x08, 0x02, 0x03, 0x67
APPEND, PREPEND, REVERSE, HEXLIFY = 0xF0, 0xF1, 0xF2, 0xF3
ATTESTATION, FORK = 0x00, 0xFF
PENDING_TAG = bytes.fromhex("83dfe30d2ef90c8e")
BITCOIN_TAG = bytes.fromhex("0588960d73d71901")
HEADERS = {"Accept": "application/vnd.opentimestamps.v1", "User-Agent": "ots.py-stdlib"}


# ---------------------------------------------------------------- encoding
def put_varuint(n):
    out = bytearray()
    while True:
        b = n & 0x7F
        n >>= 7
        out.append(b | (0x80 if n else 0))
        if not n:
            return bytes(out)


class Reader:
    def __init__(self, data):
        self.data, self.i = data, 0

    def take(self, n):
        if self.i + n > len(self.data):
            raise ValueError("truncated proof")
        out = self.data[self.i:self.i + n]
        self.i += n
        return out

    def varuint(self):
        n, shift = 0, 0
        while True:
            b = self.take(1)[0]
            n |= (b & 0x7F) << shift
            if not b & 0x80:
                return n
            shift += 7

    def varbytes(self, limit=8192):
        n = self.varuint()
        if n > limit:
            raise ValueError("field too long")
        return self.take(n)


# A timestamp node is a list of items. Item: ("att", tag, payload) or ("op", tag, arg, child_node).
def read_node(r):
    items = []
    tag = r.take(1)[0]
    while tag == FORK:
        items.append(read_item(r, r.take(1)[0]))
        tag = r.take(1)[0]
    items.append(read_item(r, tag))
    return items


def read_item(r, tag):
    if tag == ATTESTATION:
        return ("att", r.take(8), r.varbytes())
    if tag in (APPEND, PREPEND):
        return ("op", tag, r.varbytes(4096), read_node(r))
    if tag in (SHA256, SHA1, RIPEMD160, KECCAK256, REVERSE, HEXLIFY):
        return ("op", tag, b"", read_node(r))
    raise ValueError(f"unknown tag 0x{tag:02x}")


def write_node(items):
    parts = []
    for k, it in enumerate(items):
        if k < len(items) - 1:
            parts.append(bytes([FORK]))
        if it[0] == "att":
            parts.append(bytes([ATTESTATION]) + it[1] + put_varuint(len(it[2])) + it[2])
        else:
            _, tag, arg, child = it
            parts.append(bytes([tag]) + (put_varuint(len(arg)) + arg if tag in (APPEND, PREPEND) else b""))
            parts.append(write_node(child))
    return b"".join(parts)


def apply_op(tag, arg, msg):
    if tag == APPEND:
        return msg + arg
    if tag == PREPEND:
        return arg + msg
    if tag == SHA256:
        return hashlib.sha256(msg).digest()
    if tag == SHA1:
        return hashlib.sha1(msg).digest()
    if tag == RIPEMD160:
        return hashlib.new("ripemd160", msg).digest()
    if tag == REVERSE:
        return msg[::-1]
    if tag == HEXLIFY:
        return msg.hex().encode()
    raise ValueError(f"op 0x{tag:02x} not evaluated here")  # keccak256 needs a non-stdlib hash


def read_file(data):
    r = Reader(data)
    if r.take(len(MAGIC)) != MAGIC:
        raise ValueError("not an OpenTimestamps proof")
    if r.varuint() != VERSION:
        raise ValueError("unknown proof version")
    if r.take(1)[0] != SHA256:
        raise ValueError("file hash is not sha256")
    digest = r.take(32)
    node = read_node(r)
    if r.i != len(data):
        raise ValueError("trailing bytes after proof")
    return digest, node


def write_file(digest, node):
    return MAGIC + put_varuint(VERSION) + bytes([SHA256]) + digest + write_node(node)


def attestations(node, msg):
    """Yield (kind, detail, msg_at_attestation) for every attestation, evaluating ops on the way."""
    for it in node:
        if it[0] == "att":
            _, tag, payload = it
            if tag == PENDING_TAG:
                yield "PENDING", Reader(payload).varbytes().decode("utf-8", "replace"), msg
            elif tag == BITCOIN_TAG:
                yield "BITCOIN", str(Reader(payload).varuint()), msg
            else:
                yield "UNKNOWN", tag.hex(), msg
        else:
            _, tag, arg, child = it
            yield from attestations(child, apply_op(tag, arg, msg))


# ---------------------------------------------------------------- network
def post(url, body, timeout):
    req = urllib.request.Request(url, data=body, headers=HEADERS, method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read(65536)


def get(url, timeout):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read(65536)


def stamp_digest(digest, calendars=CALENDARS, timeout=20, send=post, nonce=os.urandom):
    """Build a proof node for digest. Returns (node, failures). One branch per calendar that answered."""
    branches, failures = [], []
    for cal in calendars:
        n = nonce(16)
        sent = hashlib.sha256(digest + n).digest()
        try:
            answer = send(cal.rstrip("/") + "/digest", sent, timeout)
            child = read_node(Reader(answer))
        except (urllib.error.URLError, OSError, ValueError) as e:
            failures.append(f"{cal}: {e}")
            continue
        branches.append(("op", APPEND, n, [("op", SHA256, b"", child)]))
    branches.sort(key=lambda it: it[2])
    return branches, failures


def upgrade_node(node, msg, timeout=20, fetch=get):
    """Replace each PENDING attestation whose calendar returns a path. Returns (node, upgraded_count)."""
    out, count = [], 0
    for it in node:
        if it[0] == "att" and it[1] == PENDING_TAG:
            uri = Reader(it[2]).varbytes().decode("utf-8", "replace")
            if not uri.startswith("https://"):
                out.append(it)
                continue
            try:
                more = read_node(Reader(fetch(uri.rstrip("/") + "/timestamp/" + msg.hex(), timeout)))
            except (urllib.error.URLError, OSError, ValueError):
                out.append(it)
                continue
            out.extend(more)
            count += 1
        elif it[0] == "op":
            _, tag, arg, child = it
            child, c = upgrade_node(child, apply_op(tag, arg, msg), timeout, fetch)
            out.append(("op", tag, arg, child))
            count += c
        else:
            out.append(it)
    return out, count


# ---------------------------------------------------------------- commands
def sha256_file(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).digest()


def cmd_stamp(paths):
    bad = 0
    for p in paths:
        digest = sha256_file(p)
        node, failures = stamp_digest(digest)
        for f in failures:
            print(f"  calendar failed  {f}")
        if not node:
            print(f"NOT STAMPED  {p}  (no calendar answered)")
            bad += 1
            continue
        with open(p + ".ots", "wb") as f:
            f.write(write_file(digest, node))
        print(f"STAMPED  {p}  sha256 {digest.hex()}  calendars {len(node)}/{len(CALENDARS)}")
    return 1 if bad else 0


def cmd_upgrade(path):
    digest, node = read_file(open(path, "rb").read())
    node, n = upgrade_node(node, digest)
    if n:
        with open(path, "wb") as f:
            f.write(write_file(digest, node))
    print(f"UPGRADED {n}  {path}")
    return 0


def cmd_info(path):
    digest, node = read_file(open(path, "rb").read())
    print(f"file sha256  {digest.hex()}")
    for kind, detail, _ in attestations(node, digest):
        print(f"{kind:8} {detail}")
    return 0


def cmd_check(path):
    if not os.path.exists(path + ".ots"):
        print(f"NO PROOF  {path}.ots")
        return 1
    digest, _ = read_file(open(path + ".ots", "rb").read())
    ok = digest == sha256_file(path)
    print(("MATCH  " if ok else "MISMATCH  ") + path)
    return 0 if ok else 1


def main(argv):
    if len(argv) >= 3 and argv[1] == "stamp":
        return cmd_stamp(argv[2:])
    if len(argv) == 3 and argv[1] in ("upgrade", "info", "check"):
        return {"upgrade": cmd_upgrade, "info": cmd_info, "check": cmd_check}[argv[1]](argv[2])
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
