# SPDX-License-Identifier: CC0-1.0
"""Offline tests for ots.py: no calendar is called; a fake calendar answers in the OpenTimestamps wire format."""
import hashlib, os, tempfile, unittest
import ots


def fake_calendar_answer(uri, extra=b"\x11" * 8):
    """What a calendar returns for a submitted digest: a path to its tip, then a pending attestation."""
    payload = ots.put_varuint(len(uri)) + uri
    return (bytes([ots.APPEND]) + ots.put_varuint(len(extra)) + extra + bytes([ots.SHA256])
            + bytes([ots.ATTESTATION]) + ots.PENDING_TAG + ots.put_varuint(len(payload)) + payload)


class Ots(unittest.TestCase):
    def setUp(self):
        self.digest = hashlib.sha256(b"seal record bytes").digest()
        self.sent = []

    def send(self, url, body, timeout):
        self.sent.append((url, body))
        if "down" in url:
            raise OSError("refused")
        return fake_calendar_answer(url.rsplit("/digest", 1)[0].encode())

    def test_stamp_roundtrip_and_only_blinded_digest_leaves(self):
        cals = ("https://c1.example", "https://down.example", "https://c2.example")
        node, failures = ots.stamp_digest(self.digest, cals, send=self.send)
        self.assertEqual(len(node), 2)
        self.assertEqual(len(failures), 1)
        for url, body in self.sent:
            self.assertEqual(len(body), 32)
            self.assertNotEqual(body, self.digest)  # the file's own sha256 never leaves
        data = ots.write_file(self.digest, node)
        digest, back = ots.read_file(data)
        self.assertEqual(digest, self.digest)
        self.assertEqual(ots.write_file(digest, back), data)
        found = sorted(d for k, d, _ in ots.attestations(back, digest) if k == "PENDING")
        self.assertEqual(found, ["https://c1.example", "https://c2.example"])

    def test_pending_msg_is_what_the_calendar_was_sent_then_its_path(self):
        node, _ = ots.stamp_digest(self.digest, ("https://c1.example",), send=self.send)
        (_, _, msg), = list(ots.attestations(node, self.digest))
        sent = self.sent[0][1]
        self.assertEqual(msg, hashlib.sha256(sent + b"\x11" * 8).digest())

    def test_upgrade_replaces_pending(self):
        node, _ = ots.stamp_digest(self.digest, ("https://c1.example",), send=self.send)
        btc = bytes([ots.ATTESTATION]) + ots.BITCOIN_TAG + ots.put_varuint(4) + ots.put_varuint(900000).ljust(4, b"\x00")
        asked = []

        def fetch(url, timeout):
            asked.append(url)
            return bytes([ots.PREPEND]) + ots.put_varuint(2) + b"\xaa\xbb" + bytes([ots.SHA256]) + btc

        up, n = ots.upgrade_node(node, self.digest, fetch=fetch)
        self.assertEqual(n, 1)
        self.assertTrue(asked[0].startswith("https://c1.example/timestamp/"))
        kinds = [k for k, _, _ in ots.attestations(up, self.digest)]
        self.assertEqual(kinds, ["BITCOIN"])

    def test_check_detects_changed_file(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "seal.json")
            open(p, "wb").write(b"seal record bytes")
            node, _ = ots.stamp_digest(self.digest, ("https://c1.example",), send=self.send)
            open(p + ".ots", "wb").write(ots.write_file(self.digest, node))
            self.assertEqual(ots.cmd_check(p), 0)
            open(p, "wb").write(b"seal record bytes, edited later")
            self.assertEqual(ots.cmd_check(p), 1)

    def test_rejects_garbage_and_truncation(self):
        node, _ = ots.stamp_digest(self.digest, ("https://c1.example",), send=self.send)
        data = ots.write_file(self.digest, node)
        for bad in (b"not a proof", data[:-3], data + b"\x00"):
            with self.assertRaises(ValueError):
                ots.read_file(bad)


if __name__ == "__main__":
    unittest.main()
