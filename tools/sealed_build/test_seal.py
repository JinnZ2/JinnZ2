# SPDX-License-Identifier: CC0-1.0
import json, pathlib, tempfile, unittest
import seal


class Seal(unittest.TestCase):
    def test_roundtrip_and_tamper(self):
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d)
            (p / "a.md").write_text("finding")
            (p / "sub").mkdir()
            (p / "sub" / "b.py").write_text("print(1)")
            m = seal.manifest(d)
            self.assertEqual(seal.verify(m, d), [])
            (p / "a.md").write_text("finding, edited after the returns")
            (p / "c.txt").write_text("new")
            (p / "sub" / "b.py").unlink()
            self.assertEqual(seal.verify(m, d), ["CHANGED  a.md", "ADDED    c.txt", "MISSING  sub/b.py"])

    def test_digest_order_independent_of_creation(self):
        with tempfile.TemporaryDirectory() as d1, tempfile.TemporaryDirectory() as d2:
            for d, order in ((d1, "ab"), (d2, "ba")):
                for n in order:
                    (pathlib.Path(d) / n).write_text(n)
            self.assertEqual(seal.manifest(d1)["digest"], seal.manifest(d2)["digest"])


if __name__ == "__main__":
    unittest.main()
