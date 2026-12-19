"""Tests for scene_scan.py (and its combinator hook). stdlib unittest.
written by: Claude (Anthropic family) · fieldreason scanner tests · 2026-12-19 · co-authored, CC0
run: python3 -m unittest test_scene_scan.py"""
import json
import unittest

import combine as cb
import scene_scan as ss


class Scan(unittest.TestCase):
    def test_gate_worked_case(self):
        r = ss.scan(ss.gate_scene(), ss.gate_requirements())
        self.assertEqual(r["problems"], [])
        self.assertEqual(r["kind"], "ASSESSMENT")
        ids = [c["id"] for c in r["components"]]
        self.assertEqual(ids, ["leaf", "hinge", "clasp", "hinge_post", "latch_post", "soil"])
        for c in r["components"]:
            for k in ("OBSERVED", "COUPLED_TO", "TO_BE_ASSESSED"):
                self.assertIn(k, c)
            for a in c["TO_BE_ASSESSED"]:
                self.assertEqual((a["rate"], a["degree"]), ("VOID", "VOID"))
        self.assertEqual(r["trajectories"][0]["anchor"]["status"], "PARTIAL")
        json.dumps(r, default=str)

    def test_no_verdict_words(self):
        text = json.dumps(ss.scan(ss.gate_scene(), ss.gate_requirements()), default=str).lower()
        for w in ('"pass"', '"fail"', "unsafe", "violation", "non-compliant", "noncompliant"):
            self.assertNotIn(w, text)

    def test_validate_lists_not_fills(self):
        bad = {"components": [{"id": "a", "observed": [{"what": "x"}], "attached_to": ["zz"]}],
               "trends": [{"component": "nope", "variable": "v"}]}
        p = ss.validate_scene(bad)
        self.assertTrue(any("purpose missing" in x for x in p))
        self.assertTrue(any("no valid channel" in x for x in p))
        self.assertTrue(any("no source" in x for x in p))
        self.assertTrue(any("'zz'" in x for x in p))
        self.assertTrue(any("'nope'" in x for x in p))
        self.assertEqual(ss.validate_scene({}), ["no components"])

    def test_overlay_projects_only_with_rate_and_current(self):
        trends = [{"component": "leaf", "variable": "sag", "rate": 0.5, "rate_per": "years"}]
        out = ss.mandate_overlay(trends, [{"id": "R", "variable": "sag", "limit": 3, "current": 1, "unit": "cm"}])
        self.assertIn("about 4.0 years", out[0]["line"])
        self.assertEqual(out[0]["kind"], "SUGGESTION")
        out = ss.mandate_overlay([{"component": "leaf", "variable": "sag", "rate": None}],
                                 [{"id": "R", "variable": "sag", "limit": 3, "current": 1}])
        self.assertTrue(out[0]["line"].startswith("watch R"))
        self.assertEqual(ss.mandate_overlay(trends, [{"id": "R", "variable": "other", "limit": 1}]), [])

    def test_extractor_is_interface_only(self):
        with self.assertRaises(NotImplementedError):
            ss.SceneExtractor().extract("video.mp4")

    def test_combinator_runs_scanner(self):
        r = cb.run({"scene_scan": {"scene": ss.gate_scene(), "requirements": ss.gate_requirements()}})
        self.assertEqual(r["ran"], ["scene_scan"])
        self.assertEqual(r["errors"], {})



class GPTReview981Break5(unittest.TestCase):
    def test_void_rate_gives_watch_line_not_typeerror(self):
        import scene_scan as ss
        out = ss.mandate_overlay([{"variable": "lean", "rate": "VOID"}],
                                 [{"id": "x", "variable": "lean", "current": 1, "limit": 2}])
        self.assertEqual(len(out), 1)
        self.assertTrue(out[0]["line"].startswith("watch x"))
        for bad in ("2", float("nan"), True, None):
            ss.mandate_overlay([{"variable": "lean", "rate": 0.5}],
                               [{"id": "x", "variable": "lean", "current": bad, "limit": 2}])


if __name__ == "__main__":
    unittest.main()
