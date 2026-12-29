# SPDX-License-Identifier: CC0-1.0
"""ots_digest.py: stamp known sha256 digests with OpenTimestamps, and check returned proofs. Stdlib only.

Co-authored (the owner + Claude). For WO-OTSSTAMP1 (dispatch/orders/WO-OTSSTAMP1.md).
Core (encoding, stamp_digest, upgrade_node) copied unchanged from tools/sealed_build/ots.py at 9de87d5
(JinnZ2 PR 823, draft); only the commands below are new. Same proof format as the official client.

The runner never needs the sealed files: the 7 file digests are built in (EXPECTED). What leaves the runner's
machine, per calendar: one 32-byte value sha256(DIGEST || 16 random bytes). The random bytes stay in the proof.

    stamp [LABEL...]           stamp every EXPECTED digest (holdout first) or the named labels; writes
                               proofs/<LABEL>.ots and prints the RETURN lines (PROOF <label> + base64)
    verify RETURN.md [--out D] read PROOF blocks from a return file; check each against EXPECTED offline;
                               with --out, write D/<label>.ots for every proof that passed
    info FILE.ots              the digest the proof covers and every attestation in it
    upgrade FILE.ots           ask each pending calendar for the finished path (hours after stamping)
    upgrade-return RETURN.md   (WO-OTSUPGRADE1) upgrade every PROOF block in a return; prints new PROOF blocks
                               and a STATE line per label (BITCOIN <height> or still PENDING)
    same-stamp OLD.md NEW.md   NEW's proofs are upgrades of OLD's: same digest, same blinding nonces, verify PASS
    bitcoin-check RETURN.md    each BITCOIN attestation's merkle root vs the block at that height
                               (blockstream.info esplora API); MATCH / MISMATCH / UNREACHABLE
    selftest                   offline tests, no network

What verify can show offline: the proof parses, covers the expected digest, every path is blinded
(append >=16 bytes, then sha256) before anything else, and every attestation is a PENDING https calendar
or a BITCOIN height. What it cannot show: that a calendar really holds the commitment. That is shown only
by `upgrade` reaching BITCOIN and the official client's `ots verify` against the block. Until then a
returned proof is a claim of the runner.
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




# ---------------------------------------------------------------- the digests (sha256 of each file)
# Recomputed 2026-12-16 from JinnZ2 main 583075a (dispatch/seals/) and Simulators main 61037d5.
EXPECTED = {
    "holdout_commitment.json": "a742d2e8cc0b291b2b1919aa1f8230e3ee34fc60fa68bffe2b20575cff34cf2b",
    "2026-12-07_WO-X15.json": "58f2d8f9c7578d0bd7203a07d07afece141ac32157bc2af4320ffb4950c63f76",
    "2026-12-08_WO-COOP.json": "c22e3be8fdf9ed5e3b7c3ae99cfee65a904524d4d1d6474043ba5c8ca6f774b1",
    "2026-12-08_WO-CORR.json": "4cec7755225a11a1a15c9f0c3b60664c1a552c25e153d88512ef54c1665e6fee",
    "2026-12-08_WO-SHAPE.json": "a863f30e4630bcb98081826da738bfad809361e3182742e6dfcfca0fc57a4ae5",
    "2026-12-08_WO-STANDIN.json": "4987c477f1181a3a9f691574d32b7928b24e6e7612e9e470a992e26e509c0efb",
    "2026-12-13_WO-FORM1.json": "c82e9ff470a6b1a7b8e095b821f235123c0dfbc7a9a5e1928458fb15f50aebbb",
}
WHERE = {
    "holdout_commitment.json": "Simulators forest-model-ledger/holdout/holdout_commitment.json",
}  # every other label: JinnZ2 dispatch/seals/<label>


# ---------------------------------------------------------------- commands
import base64
import io
import contextlib


def cmd_stamp(labels, outdir="proofs", stamp=stamp_digest):
    labels = labels or list(EXPECTED)
    os.makedirs(outdir, exist_ok=True)
    bad = 0
    for label in labels:
        if label not in EXPECTED:
            print(f"UNKNOWN-LABEL {label}")
            bad += 1
            continue
        digest = bytes.fromhex(EXPECTED[label])
        node, failures = stamp(digest)
        for f in failures:
            print(f"CALENDAR-FAILED {label}: {f}")
        if not node:
            print(f"NOT-STAMPED {label}: no calendar answered")
            bad += 1
            continue
        data = write_file(digest, node)
        with open(os.path.join(outdir, label + ".ots"), "wb") as fh:
            fh.write(data)
        print(f"PROOF {label}")
        print(base64.b64encode(data).decode())
    return 1 if bad else 0


def blinded(node):
    """Every top-level path starts: append >= 16 bytes, then one sha256 (what left was the blinded value)."""
    if not node:
        return False
    for it in node:
        if it[0] != "op" or it[1] != APPEND or len(it[2]) < 16:
            return False
        child = it[3]
        if len(child) != 1 or child[0][0] != "op" or child[0][1] != SHA256:
            return False
    return True


def parse_return(text):
    """PROOF <label> lines, each followed by one base64 line (blank lines and code fences skipped)."""
    out, lines = [], [ln.strip() for ln in text.splitlines()]
    lines = [ln for ln in lines if ln and not ln.startswith("```")]
    for k, ln in enumerate(lines):
        if ln.startswith("PROOF ") and k + 1 < len(lines):
            out.append((ln[6:].strip(), lines[k + 1]))
    return out


def check_proof(label, b64):
    """Returns (ok, notes, pending_uris)."""
    if label not in EXPECTED:
        return False, ["label not in EXPECTED"], []
    try:
        digest, node = read_file(base64.b64decode(b64, validate=True))
    except (ValueError, base64.binascii.Error) as e:
        return False, [f"does not parse: {e}"], []
    notes, uris, ok = [], [], True
    if digest.hex() != EXPECTED[label]:
        ok = False
        notes.append(f"covers {digest.hex()}, expected {EXPECTED[label]}")
    if not blinded(node):
        ok = False
        notes.append("not blinded: a path does not start append(>=16 bytes) then sha256")
    try:
        atts = list(attestations(node, digest))
    except ValueError as e:
        return False, notes + [f"op not evaluable: {e}"], []
    if not atts:
        ok = False
        notes.append("no attestation")
    for kind, detail, _ in atts:
        if kind == "PENDING":
            if not detail.startswith("https://"):
                ok = False
                notes.append(f"pending calendar not https: {detail}")
            uris.append(detail)
        elif kind == "BITCOIN":
            notes.append(f"BITCOIN height {detail}")
        else:
            ok = False
            notes.append(f"unknown attestation {detail}")
    return ok, notes, uris


def cmd_verify(path, outdir=None):
    proofs = parse_return(open(path, encoding="utf-8", errors="replace").read())
    if not proofs:
        print("NO PROOF blocks found")
        return 1
    hosts, bad, seen = set(), 0, set()
    for label, b64 in proofs:
        ok, notes, uris = check_proof(label, b64)
        if label in seen:
            ok, notes = False, notes + ["duplicate label"]
        seen.add(label)
        print(("PASS  " if ok else "FAIL  ") + label + "".join("\n      " + n for n in notes))
        for u in uris:
            print(f"      PENDING {u}")
            hosts.add(u.split("/")[2])
        if ok and outdir:
            os.makedirs(outdir, exist_ok=True)
            with open(os.path.join(outdir, label + ".ots"), "wb") as fh:
                fh.write(base64.b64decode(b64))
        bad += 0 if ok else 1
    for label in EXPECTED:
        if label not in seen:
            print(f"MISSING {label}")
    print("upgrade hosts (allow these for the upgrade step): " + (", ".join(sorted(hosts)) or "none"))
    return 1 if bad else 0


def cmd_info(path):
    digest, node = read_file(open(path, "rb").read())
    print(f"file sha256  {digest.hex()}")
    for kind, detail, _ in attestations(node, digest):
        print(f"{kind:8} {detail}")
    return 0


def cmd_upgrade(path):
    digest, node = read_file(open(path, "rb").read())
    node, n = upgrade_node(node, digest)
    if n:
        with open(path, "wb") as fh:
            fh.write(write_file(digest, node))
    print(f"UPGRADED {n}  {path}")
    return 0


def proofs_of(path):
    """label -> (digest, node) for every PROOF block in a return file, in file order."""
    out = {}
    for label, b64 in parse_return(open(path, encoding="utf-8", errors="replace").read()):
        out[label] = read_file(base64.b64decode(b64, validate=True))
    return out


def state_line(label, digest, node):
    atts = list(attestations(node, digest))
    btc = sorted({d for k, d, _ in atts if k == "BITCOIN"}, key=int)
    pend = sum(1 for k, _, _ in atts if k == "PENDING")
    if btc:
        return f"STATE {label}: BITCOIN {' '.join(btc)} (pending left: {pend})"
    return f"STATE {label}: NOT-YET, still PENDING ({pend})"


def cmd_upgrade_return(path, fetch=get):
    for label, (digest, node) in proofs_of(path).items():
        if label not in EXPECTED:
            print(f"UNKNOWN-LABEL {label}")
            continue
        node, n = upgrade_node(node, digest, fetch=fetch)
        print(f"PROOF {label}")
        print(base64.b64encode(write_file(digest, node)).decode())
        print(state_line(label, digest, node) + f" (paths upgraded this run: {n})")
    return 0


def nonces(node):
    return sorted(it[2] for it in node if it[0] == "op" and it[1] == APPEND)


def cmd_same_stamp(old, new):
    a, bad = proofs_of(old), 0
    for label, b64 in parse_return(open(new, encoding="utf-8", errors="replace").read()):
        ok, notes, _ = check_proof(label, b64)
        digest, node = read_file(base64.b64decode(b64))
        if label not in a:
            ok, notes = False, notes + ["label not in the old return"]
        elif a[label][0] != digest or nonces(a[label][1]) != nonces(node):
            ok, notes = False, notes + ["not an upgrade of the filed stamp (digest or nonces differ)"]
        print(("PASS  " if ok else "FAIL  ") + label + "".join("\n      " + n for n in notes if not n.startswith("BITCOIN")))
        print("      " + state_line(label, digest, node))
        bad += 0 if ok else 1
    return 1 if bad else 0


ESPLORA = "https://blockstream.info/api"


def fetch_text(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": "ots_digest.py-stdlib"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read(65536).decode()


def cmd_bitcoin_check(path, fetch=fetch_text):
    import json
    bad = 0
    for label, (digest, node) in proofs_of(path).items():
        for kind, height, msg in attestations(node, digest):
            if kind != "BITCOIN":
                continue
            try:
                bhash = fetch(f"{ESPLORA}/block-height/{height}").strip()
                root = json.loads(fetch(f"{ESPLORA}/block/{bhash}"))["merkle_root"]
            except (urllib.error.URLError, OSError, ValueError, KeyError) as e:
                print(f"UNREACHABLE {label} height {height}: {e}")
                bad += 1
                continue
            ok = root == msg[::-1].hex()
            print(f"{'MATCH' if ok else 'MISMATCH'}  {label} height {height} block {bhash}")
            bad += 0 if ok else 1
    return 1 if bad else 0


# ---------------------------------------------------------------- selftest (offline)
def selftest():
    import tempfile

    def answer(uri, extra=b"\x11" * 8):
        payload = put_varuint(len(uri)) + uri
        return (bytes([APPEND]) + put_varuint(len(extra)) + extra + bytes([SHA256])
                + bytes([ATTESTATION]) + PENDING_TAG + put_varuint(len(payload)) + payload)

    sent = []

    def send(url, body, timeout):
        sent.append(body)
        if "down" in url:
            raise OSError("refused")
        return answer(url.rsplit("/digest", 1)[0].encode())

    cals = ("https://c1.example", "https://down.example", "https://c2.example")

    def fake_stamp(digest):
        return stamp_digest(digest, cals, send=send)

    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "proofs")
        import io, contextlib
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = cmd_stamp([], out, stamp=fake_stamp)
        text = buf.getvalue()
        assert rc == 0, text
        assert text.index("PROOF holdout_commitment.json") < text.index("PROOF 2026-12-07_WO-X15.json")
        assert all(len(b) == 32 and b.hex() not in EXPECTED.values() for b in sent), "unblinded value left"
        ret = os.path.join(tmp, "GPT.md")
        with open(ret, "w") as fh:
            fh.write("Agent: x\n```text\n" + text + "```\n")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = cmd_verify(ret, os.path.join(tmp, "ok"))
        v = buf.getvalue()
        assert rc == 0 and v.count("PASS  ") == 7 and "MISSING" not in v, v
        assert "upgrade hosts (allow these for the upgrade step): c1.example, c2.example" in v, v
        # a proof for the wrong digest fails
        wrong = base64.b64encode(write_file(hashlib.sha256(b"other").digest(), fake_stamp(b"\x00" * 32)[0])).decode()
        assert not check_proof("2026-12-08_WO-COOP.json", wrong)[0]
        # an unblinded proof fails
        d = bytes.fromhex(EXPECTED["2026-12-08_WO-CORR.json"])
        raw = base64.b64encode(write_file(d, read_node(Reader(answer(b"https://c1.example"))))).decode()
        ok, notes, _ = check_proof("2026-12-08_WO-CORR.json", raw)
        assert not ok and any("not blinded" in n for n in notes), notes
        # garbage fails
        assert not check_proof("2026-12-08_WO-CORR.json", "AAAA")[0]
        # upgrade: calendar returns a path to a Bitcoin attestation
        h = put_varuint(900000)
        btc_att = bytes([ATTESTATION]) + BITCOIN_TAG + put_varuint(len(h)) + h

        def cal(url, timeout):
            return bytes([PREPEND]) + put_varuint(2) + b"\xaa\xbb" + bytes([SHA256]) + btc_att

        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            cmd_upgrade_return(ret, fetch=cal)
        up = buf.getvalue()
        assert up.count("STATE ") == 7 and "BITCOIN 900000" in up, up
        new = os.path.join(tmp, "GPT-upgrade.md")
        with open(new, "w") as fh:
            fh.write("```text\n" + up + "```\n")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = cmd_same_stamp(ret, new)
        assert rc == 0 and buf.getvalue().count("PASS  ") == 7, buf.getvalue()
        # a fresh stamp passed off as an upgrade fails same-stamp
        fresh = os.path.join(tmp, "fresh.md")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            cmd_stamp(["holdout_commitment.json"], os.path.join(tmp, "p2"), stamp=fake_stamp)
        with open(fresh, "w") as fh:
            fh.write(buf.getvalue())
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            assert cmd_same_stamp(ret, fresh) == 1
        # bitcoin-check: block whose merkle root is the attested message
        digest, node = proofs_of(new)["holdout_commitment.json"]
        node = node[:1]  # one calendar branch: one attested message
        msg = [m for k, _, m in attestations(node, digest) if k == "BITCOIN"][0]
        import json as _j

        def chain(url, timeout=20):
            return "00aa" if "block-height" in url else _j.dumps({"merkle_root": msg[::-1].hex()})

        one = os.path.join(tmp, "one.md")
        with open(one, "w") as fh:
            fh.write("PROOF holdout_commitment.json\n" + base64.b64encode(write_file(digest, node)).decode() + "\n")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            assert cmd_bitcoin_check(one, fetch=chain) == 0
        assert buf.getvalue().count("MATCH  ") == 1, buf.getvalue()
        with contextlib.redirect_stdout(io.StringIO()):
            assert cmd_bitcoin_check(one, fetch=lambda u, timeout=20: "00aa" if "height" in u else '{"merkle_root":"00"}') == 1
    print("selftest PASS")
    return 0


def main(argv):
    if len(argv) >= 2 and argv[1] == "stamp":
        return cmd_stamp(argv[2:])
    if len(argv) in (3, 5) and argv[1] == "verify":
        out = argv[4] if len(argv) == 5 and argv[3] == "--out" else None
        return cmd_verify(argv[2], out)
    if len(argv) == 3 and argv[1] in ("info", "upgrade"):
        return {"info": cmd_info, "upgrade": cmd_upgrade}[argv[1]](argv[2])
    if len(argv) == 3 and argv[1] == "upgrade-return":
        return cmd_upgrade_return(argv[2])
    if len(argv) == 4 and argv[1] == "same-stamp":
        return cmd_same_stamp(argv[2], argv[3])
    if len(argv) == 3 and argv[1] == "bitcoin-check":
        return cmd_bitcoin_check(argv[2])
    if len(argv) == 2 and argv[1] == "selftest":
        return selftest()
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
