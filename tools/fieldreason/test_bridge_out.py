"""Tests for bridge_out.py (optional Geometric-to-Binary bridge output). stdlib unittest.
written by: Claude (Anthropic family) · fieldreason bridge output tests · 2026-12-19 · co-authored, CC0
run: python3 -m unittest test_bridge_out.py
Set BRIDGE_REPO=/path/to/Geometric-to-Binary-Computational-Bridge to also check the copied helpers against that repo."""
import os
import sys
import unittest

import bridge_out as bo
import vision_sequence as vs


def scene(parts, trends=()):
    return {"components": parts, "trends": list(trends)}


def comp(cid, kind, lean=None, attached=()):
    obs = [] if lean is None else [{"what": "lean from true vertical (x)", "value": lean, "unit": "deg"}]
    return {"id": cid, "kind": kind, "observed": obs, "attached_to": list(attached)}


class GateCase(unittest.TestCase):
    def setUp(self):
        self.out = bo.encode_scene(vs.gate_example()["scene"])

    def test_round_trip_and_bands(self):
        self.assertTrue(self.out["round_trip_same_bits"])
        self.assertTrue(self.out["every_value_inside_its_band"])
        self.assertEqual(len(self.out["bits"]), bo.HEADER_BITS + 2 * bo.PART_RECORD_BITS + bo.LINK_RECORD_BITS)

    def test_what_comes_back(self):
        d = self.out["decoded"]
        post, leaf = d["parts"]
        self.assertEqual((post["kind"], leaf["kind"]), ("post", "gate_leaf"))
        self.assertEqual((post["lean"]["magnitude_low"], post["lean"]["magnitude_high"]), (2.0, 3.0))
        self.assertEqual((post["lean_rate"]["magnitude_low"], post["lean_rate"]["magnitude_high"]), (1.0, 2.0))
        for f in ("hinge_offset", "sag_ratio"):
            self.assertEqual(post[f], bo.VOID)
        self.assertEqual(leaf["lean"], bo.VOID)      # leaf has no lean in the scene record: carried as VOID
        self.assertEqual(d["links"], [{"part": 1, "attached_to": 0}])
        self.assertEqual(self.out["part_order"], ["hinge_post", "leaf"])

    def test_optional_beside_plain_record(self):
        g = vs.gate_example()
        self.assertNotIn("bridge", g)
        gb = vs.gate_example(bridge=True)
        self.assertIn("bridge", gb)
        self.assertEqual(gb["scene"], g["scene"])


class Layout(unittest.TestCase):
    def test_sign_unknown_kind_and_void(self):
        s = scene([comp("a", "fence", lean=-4.0), comp("b", "post")])
        out = bo.encode_scene(s)
        a, b = out["decoded"]["parts"]
        self.assertEqual(a["kind"], bo.VOID)
        self.assertEqual(a["lean"]["sign"], -1)
        self.assertEqual(b["lean"], bo.VOID)
        self.assertTrue(out["round_trip_same_bits"] and out["every_value_inside_its_band"])

    def test_gray_adjacent_bands_one_bit(self):
        for i in range(7):
            x, y = bo.gray_code(i), bo.gray_code(i + 1)
            self.assertEqual(bin(x ^ y).count("1"), 1)
            self.assertEqual(bo.gray_decode(x), i)

    def test_bad_input_refused(self):
        bits = bo.encode_scene(scene([comp("a", "post", 1.0)]))["bits"]
        with self.assertRaises(ValueError):
            bo.decode(bits[:-1])
        with self.assertRaises(ValueError):
            bo.decode(bits.replace("0", "2", 1))
        many = scene([comp(f"p{i}", "post") for i in range(16)])
        with self.assertRaises(ValueError):
            bo.SceneBridgeEncoder().from_geometry(many).to_binary()

    @unittest.skipUnless(os.environ.get("BRIDGE_REPO"), "BRIDGE_REPO not set")
    def test_copied_helpers_match_bridge_repo(self):
        sys.path.insert(0, os.environ["BRIDGE_REPO"])
        from bridges import common
        bands = [0.0, 0.5, 1.0, 2.0, 3.0, 5.0, 10.0, 20.0]
        for v in [0, 0.3, 0.5, 1.7, 2.0, 4.9, 12, 99]:
            self.assertEqual(bo.gray_bits(v, bands), common.gray_bits(v, bands))
        for n in range(16):
            self.assertEqual(bo.gray_code(n), common.gray_code(n))
            self.assertEqual(bo.bits_from_int(n, 4), common.bits_from_int(n, 4))


if __name__ == "__main__":
    unittest.main()
