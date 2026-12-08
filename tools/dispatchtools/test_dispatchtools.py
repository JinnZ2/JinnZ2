"""Tests for return_check (TN11) and stale_scan (TN22). stdlib unittest.
written by: Claude (claude-opus-5-5) · TN11/TN22 tests · 2026-12-07 · co-authored, CC0"""
import hashlib
import os
import tempfile
import unittest
import zipfile

import return_check as rc
import stale_scan as ss

SIG = "written by: Kimi (kimi-k3) · WO-X99 · 2026-12-07\n"


def _zip(path, files, sums=True, corrupt=None):
    with zipfile.ZipFile(path, "w") as z:
        lines = []
        for n, body in files.items():
            z.writestr(n, body)
            lines.append(f"{hashlib.sha256(body.encode()).hexdigest()}  {n}")
        if sums:
            if corrupt:
                lines = [l.replace(l[:64], "0" * 64) if l.endswith(corrupt) else l for l in lines]
            z.writestr("SHA256SUMS", "\n".join(lines + [SIG.strip()]) + "\n")


class ReturnCheck(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.files = {"return.md": SIG + "heads: JinnZ2 main a2506eeaf01e MATCH\n", "A.txt": SIG + "rows\n"}

    def test_clean_zip_is_structure_ok(self):
        p = os.path.join(self.d, "ok.zip"); _zip(p, self.files)
        r = rc.check(p, "WO-X99", {"JinnZ2": "a2506eeaf01e322c"})
        self.assertEqual(r["state"], "STRUCTURE_OK", r["problems"])
        self.assertIn("a2506eeaf01e", r["heads_shas_seen"])
        self.assertTrue(any("not a hash line" in n for n in r["notes"]))  # the signature line

    def test_hash_mismatch_unsigned_other_order_missing_pin(self):
        f = dict(self.files); f["B.txt"] = "no signature here\n"; f["C.md"] = SIG.replace("WO-X99", "WO-X12")
        p = os.path.join(self.d, "bad.zip"); _zip(p, f, corrupt="A.txt")
        r = rc.check(p, "WO-X99", {"ME": "ffffffffffff"})
        kinds = {x.split()[0] for x in r["problems"]}
        self.assertEqual(kinds, {"HASH_MISMATCH", "UNSIGNED", "OTHER_ORDER_SIGNATURE", "PIN"})

    def test_no_sums_no_return(self):
        p = os.path.join(self.d, "bare.zip"); _zip(p, {"A.txt": SIG}, sums=False)
        r = rc.check(p, "WO-X99")
        self.assertIn("NO_SHA256SUMS", r["problems"]); self.assertIn("NO_RETURN_MD", r["problems"])

    def test_unsafe_path_refused(self):
        p = os.path.join(self.d, "evil.zip")
        with zipfile.ZipFile(p, "w") as z:
            z.writestr("../x.txt", SIG)
        self.assertTrue(any(x.startswith("UNSAFE_PATH") for x in rc.check(p, "WO-X99")["problems"]))


class StaleScan(unittest.TestCase):
    def test_current_and_marked(self):
        d = tempfile.mkdtemp()
        open(os.path.join(d, "a.md"), "w").write("the 70-82 mph in the record are gusts\n"
                                                 "'the 70-82 mph in the record are gusts' was WRONG\n")
        os.makedirs(os.path.join(d, "returns")); open(os.path.join(d, "returns", "r.md"), "w").write(
            "the 70-82 mph in the record are gusts\n")
        os.makedirs(os.path.join(d, "dispatch", "returns", "X")); open(os.path.join(d, "dispatch", "returns", "X",
            "RESULTS.md"), "w").write("70-82 mph in the record are gusts\n")
        open(os.path.join(d, "dispatch", "returns", "X", "return.md"), "w").write("70-82 mph in the record are gusts\n")
        open(os.path.join(d, "b.md"), "w").write("the stale line: 70-82 mph in the record are gusts\n")
        hits = sorted(ss.scan(d, ["70-82 mph in the record are gusts"]), key=lambda h: (h["file"], h["line"]))
        states = {(h["file"], h["line"]): h["state"] for h in hits}
        self.assertEqual(states[("a.md", 1)], "CURRENT")
        self.assertEqual(states[("a.md", 2)], "MARKED")
        self.assertEqual(states[("b.md", 1)], "MARKED")                       # "stale" is a marker
        self.assertEqual(states[(os.path.join("dispatch", "returns", "X", "RESULTS.md"), 1)], "CURRENT")
        self.assertEqual(states[(os.path.join("dispatch", "returns", "X", "return.md"), 1)], "RECORD")
        self.assertEqual(states[(os.path.join("returns", "r.md"), 1)], "CURRENT")  # not the records dir


if __name__ == "__main__":
    unittest.main()
