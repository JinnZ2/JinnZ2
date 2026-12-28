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


class GPTNote6Chronology(unittest.TestCase):
    """Regression for GPT WO-REVIEW981 note 6, #988: earlier and later come from the dates, not the argument order."""
    P = {"lean_deg": 1.0, "embedding": [1.0, 0.0]}

    def _note(self, date_a, date_b, part_in="a"):
        a, b = ({"parts": {"lost": self.P} if part_in == n else {}} for n in "ab")
        a.update({"date": date_a} if date_a else {})
        b.update({"date": date_b} if date_b else {})
        return vs.match_rates(a, b)[0]["note"]

    def test_order_of_the_call_does_not_set_the_order_in_time(self):
        jan, feb = "2026-01-01", "2026-02-01"
        self.assertIn("only in the earlier capture (a, 2026-01-01)", self._note(jan, feb))
        self.assertIn("only in the earlier capture (b, 2026-01-01)", self._note(feb, jan, "b"))
        self.assertIn("only in the later capture (a, 2026-02-01)", self._note(feb, jan))

    def test_unknown_order_is_said_not_guessed(self):
        for da, db in (("2026-01-01", "2026-01-01"), (None, "2026-01-01"), ("2026-01-01", None), (None, None), ("June", "2026-01-01")):
            n = self._note(da, db)
            self.assertIn("don't show which capture came first", n, (da, db))
            self.assertNotIn("earlier", n)
            self.assertNotIn("later", n)

    def test_unusable_input_gives_no_rate(self):
        def rate(a, b, da="2026-01-01", db="2026-07-01"):
            return vs.match_rates({"date": da, "parts": {"k": a}}, {"date": db, "parts": {"k": b}})[0]
        for bad in (float("nan"), float("inf"), True, "1", 10 ** 400):
            r = rate(self.P, {**self.P, "lean_deg": bad})
            self.assertEqual((r["rate_deg_per_year"], "to" in r), ("VOID", False), bad)
            r = rate(self.P, {**self.P, "embedding": [bad, 0.0]})
            self.assertEqual((r["similarity"], r["rate_deg_per_year"]), ("VOID", "VOID"), bad)
            self.assertIsNone(vs.axis_angle_deg([[0, 0], [bad, 1], [2, 3]]))


class VibeNote7Sequence(unittest.TestCase):
    """Regression for Vibe WO-REVIEW981 note 7, changes 1 and 4, with Vibe's inputs."""

    @staticmethod
    def _cap(day, lean, **more):
        p = {"lean_deg": lean, "embedding": [1.0, 0.0]}
        return {"date": day, "parts": {"k": p, **more}}

    def test_unusable_camera_roll_gives_no_lean_and_is_kept(self):
        post = {"S1": {"detections": [{"part": "p", "label": "post"}]},
                "S2": {"masks": [{"part": "p", "polygon": [[100, 600], [140, 600], [152, 100], [112, 100]]}]}}
        for bad in (10 ** 400, float("nan"), float("inf"), True, "1"):
            r = vs.run_capture({"camera_roll_deg": bad, "stages": post})
            self.assertEqual((r["parts"]["p"]["lean_deg"], r["camera_roll_deg"]), ("VOID", "VOID"), bad)
            self.assertIs(r["rejected"][0]["value"], bad)
            self.assertIsInstance(r["parts"]["p"]["image_axis_deg"], float)
        r = vs.run_capture({"camera_roll_deg": None, "stages": post})
        self.assertEqual((r["parts"]["p"]["lean_deg"], r["rejected"]), ("VOID", []))

    def test_rate_does_not_depend_on_the_order_of_the_call(self):
        a, b = self._cap("2026-06-19", 1.0), self._cap("2026-12-19", 2.0)
        self.assertEqual(vs.match_rates(a, b), vs.match_rates(b, a))
        r = vs.match_rates(b, a)[0]
        self.assertEqual((r["rate_deg_per_year"], r["from"], r["to"]), (1.996, 1.0, 2.0))
        lost = {"lean_deg": 0.0, "embedding": [0.0, 1.0]}
        notes = [r["note"] for r in vs.match_rates(b, self._cap("2026-06-19", 1.0, lost=lost)) if "note" in r]
        self.assertIn("only in the earlier capture (b, 2026-06-19)", notes[0])

    def test_computed_rate_past_the_ceiling_is_void(self):
        r = vs.match_rates(self._cap("2026-01-01", -1e300), self._cap("2027-01-01", 1e300))[0]
        self.assertEqual((r["rate_deg_per_year"], "to" in r), ("VOID", False))
        self.assertIn("too large", r["note"])

    def test_small_rate_is_not_no_change(self):
        r = vs.match_rates(self._cap("2026-01-01", 1.0), self._cap("2027-01-01", 1.0004))[0]
        self.assertAlmostEqual(r["rate_deg_per_year"], 0.0004, 6)


if __name__ == "__main__":
    unittest.main()
