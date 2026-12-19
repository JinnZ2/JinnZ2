"""Tests for cab_case.py (first real-picture case). stdlib unittest.
written by: Claude (Anthropic family) · fieldreason cab case tests · 2026-12-19 · co-authored, CC0"""
import unittest

import cab_case as cc


class CabCase(unittest.TestCase):
    def setUp(self):
        self.r = cc.run()

    def test_scene_valid_and_scanned(self):
        self.assertEqual(self.r["scan"]["problems"], [])
        self.assertEqual(self.r["scan"]["kind"], "ASSESSMENT")
        stages = self.r["scene"]["source"]["stage_log"]
        self.assertTrue(all(stages[s].startswith("VOID") for s in ("S1", "S2", "S3", "S4")))

    def test_every_s5_field_tagged(self):
        for c in self.r["scene"]["components"]:
            for o in c["observed"]:
                self.assertIn(o["channel"], ("vision_model", "voice"))
                if o["channel"] == "vision_model":
                    self.assertTrue(o["source"].startswith("S5 general VLM read"))
                    self.assertIn("confidence", o)

    def test_reference_raw_and_compared(self):
        self.assertEqual(len(cc.REFERENCE), 6)
        self.assertTrue(self.r["outcome"]["her_words"].endswith("So that is my diet."))
        self.assertTrue(cc.REFERENCE[0]["text"].startswith("Well, as you can see, the curvature"))
        self.assertTrue(all(p["tag"] == "OBSERVED" for p in cc.REFERENCE))
        self.assertEqual(len(self.r["comparison"]), 5)
        self.assertEqual([b["branch"] for b in self.r["failure_branches"]], ["A", "B", "fit"])
        self.assertEqual(self.r["drink_positions"]["positions"], ["holder_left_slanted", "holder_middle_round"])
        self.assertEqual(self.r["downstream_effect"]["tag"], "OBSERVED")

    def test_hand_path_coupling_and_bridge(self):
        hp = [c for c in self.r["scan"]["components"] if c["id"] == "hand_path"][0]
        self.assertEqual({x["to"] for x in hp["COUPLED_TO"]}, {"parking_brake_knob", "can_middle"})
        b = self.r["bridge"]
        self.assertTrue(b["round_trip_same_bits"] and b["every_value_inside_its_band"])


class OperatorRead(unittest.TestCase):
    def test_cab_case_fills_operator_read(self):
        r = cc.run()["scan"]
        op = r["OPERATOR_READ"]
        self.assertEqual(op["tag"], "OBSERVED")
        self.assertEqual(op["words"], [p["text"] for p in cc.REFERENCE])
        self.assertEqual(r["incomplete_axes"], ["duty_cycle: count VOID"])

    def test_case_without_operator_read_marked_incomplete(self):
        import scene_scan as ss
        r = ss.scan(ss.gate_scene())
        self.assertEqual(r["OPERATOR_READ"]["words"], "VOID")
        self.assertEqual(len(r["incomplete_axes"]), len(ss.OPERATOR_SLOTS))
        self.assertTrue(all("motion/use unobserved" in a for a in r["incomplete_axes"]))
        self.assertEqual(r["problems"], [])  # incomplete on use axes, not a malformed record


if __name__ == "__main__":
    unittest.main()
