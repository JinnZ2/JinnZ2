"""Tests for vision_sequence.py (and the scene_scan overlay lines it relies on). stdlib unittest.
written by: Claude (Anthropic family) · fieldreason vision sequence tests · 2026-12-19 · co-authored, CC0
run: python3 -m unittest test_vision_sequence.py"""
import json
import unittest

import scene_scan as ss
import vision_sequence as vs


def cap(d, roll=0.0, stages=None):
    base = {"S1": {"model": "det", "detections": [{"part": "p", "label": "post", "box": [0, 0, 1, 1], "score": 0.9}]},
            "S2": {"model": "seg", "masks": [{"part": "p", "polygon": [[0, 100], [10, 100], [20, 0], [10, 0]]}]},
            "S4": {"model": "feat", "embeddings": [{"part": "p", "vector": [1, 0, 0]}]}}
    return {"date": d, "camera_roll_deg": roll, "stages": stages if stages is not None else base}


class Geometry(unittest.TestCase):
    def test_vertical_and_leaning(self):
        self.assertEqual(vs.axis_angle_deg([[0, 100], [10, 100], [10, 0], [0, 0]]), 0.0)
        right = vs.axis_angle_deg([[0, 100], [10, 100], [20, 0], [10, 0]])
        self.assertGreater(right, 0)
        left = vs.axis_angle_deg([[20, 100], [30, 100], [10, 0], [0, 0]])
        self.assertLess(left, 0)
        self.assertIsNone(vs.axis_angle_deg([[0, 0], [1, 1]]))

    def test_cosine(self):
        self.assertEqual(vs.cosine([1, 0], [1, 0]), 1.0)
        self.assertIsNone(vs.cosine([1], [1, 2]))


class Sequence(unittest.TestCase):
    def test_lean_needs_roll(self):
        r = vs.run_capture(cap("2026-01-01", roll=None))
        self.assertEqual(r["parts"]["p"]["lean_deg"], "VOID")
        self.assertNotEqual(r["parts"]["p"]["image_axis_deg"], "VOID")

    def test_missing_and_broken_stages(self):
        st = {"S2": {"model": "seg", "masks": []}}
        log = {x["stage"]: x["status"] for x in vs.run_capture(cap("2026-01-01", stages=st))["stage_log"]}
        self.assertTrue(log["S1"].startswith("VOID"))
        self.assertTrue(log["S2"].startswith("DEPENDENCY_BROKEN"))
        self.assertTrue(log["S3"].startswith("VOID"))

    def test_rate_only_when_matched(self):
        a, b = vs.run_capture(cap("2026-01-01")), vs.run_capture(cap("2027-01-01"))
        self.assertEqual(vs.match_rates(a, b)[0]["rate_deg_per_year"], 0.0)
        far = cap("2027-01-01")
        far["stages"]["S4"]["embeddings"][0]["vector"] = [0, 1, 0]
        r = vs.match_rates(a, vs.run_capture(far))[0]
        self.assertEqual(r["rate_deg_per_year"], "VOID")
        self.assertIn("below match floor", r["note"])

    def test_gate_example_end_to_end(self):
        g = vs.gate_example()
        post = [r for r in g["rates"] if r["part"] == "hinge_post"][0]
        self.assertGreater(post["rate_deg_per_year"], 0)
        self.assertEqual([r for r in g["rates"] if r["part"] == "leaf"][0]["rate_deg_per_year"], "VOID")
        self.assertEqual(g["scan"]["problems"], [])
        lines = [m["line"] for m in g["scan"]["mandate_suggestions"]]
        self.assertTrue(lines and lines[0].startswith("possible future conflict"))
        self.assertTrue(all(m["kind"] == "SUGGESTION" for m in g["scan"]["mandate_suggestions"]))
        json.dumps(g, default=str)

    def test_overlay_zero_rate_and_receding(self):
        t = [{"component": "p", "variable": "v", "rate": 0, "rate_per": "years"}]
        self.assertIn("no change", ss.mandate_overlay(t, [{"id": "R", "variable": "v", "limit": 5, "current": 1}])[0]["line"])
        t = [{"component": "p", "variable": "v", "rate": -1, "rate_per": "years"}]
        self.assertIn("away from", ss.mandate_overlay(t, [{"id": "R", "variable": "v", "limit": 5, "current": 1}])[0]["line"])




class TransitiveDependency(unittest.TestCase):
    """GPT WO-REVIEW981 break 6, GPT's exact input: S1 missing, S2-S4 present."""

    def test_missing_root_breaks_every_dependent(self):
        import vision_sequence as vs
        log = {l["stage"]: l["status"] for l in vs.run_capture({"stages": {"S2": {}, "S3": {}, "S4": {}}})["stage_log"]}
        self.assertTrue(log["S1"].startswith("VOID"))
        for st in ("S2", "S3", "S4"):
            self.assertTrue(log[st].startswith("DEPENDENCY_BROKEN"), (st, log[st]))


class VibeFR5MatchRates(unittest.TestCase):
    """Regression for Vibe WO-REVIEW-FR5, PR 988: a part in only one capture gets a VOID row, not silence."""

    def test_part_in_one_capture_only(self):
        p = {"lean_deg": 1.0, "embedding": [1.0, 0.0]}
        a = {"date": "2026-01-01", "parts": {"old_part": p, "both": p}}
        b = {"date": "2026-07-01", "parts": {"both": p, "new_part": p}}
        rows = {r["part"]: r for r in vs.match_rates(a, b)}
        self.assertEqual(set(rows), {"old_part", "both", "new_part"})
        self.assertEqual(rows["both"]["rate_deg_per_year"], 0.0)
        for part, side in (("old_part", "earlier"), ("new_part", "later")):
            self.assertEqual((rows[part]["rate_deg_per_year"], rows[part]["similarity"]), ("VOID", "VOID"))
            self.assertIn(f"only in the {side} capture", rows[part]["note"])
        self.assertEqual([r["part"] for r in vs.match_rates(a, {"date": "2026-07-01", "parts": {}})], ["old_part", "both"])

    def test_every_void_rate_says_why(self):
        p, q = {"lean_deg": 1.0, "embedding": [1.0, 0.0]}, {"lean_deg": "VOID", "embedding": [1.0, 0.0]}
        for x, y, d in ((p, {"lean_deg": 1.0}, "2026-07-01"), (p, q, "2026-07-01"), (p, p, "2026-01-01"), (p, p, None)):
            r = vs.match_rates({"date": "2026-01-01", "parts": {"k": x}}, {"date": d, "parts": {"k": y}})[0]
            self.assertEqual(r["rate_deg_per_year"], "VOID")
            self.assertTrue(r["note"])


if __name__ == "__main__":
    unittest.main()
