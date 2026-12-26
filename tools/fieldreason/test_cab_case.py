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
        self.assertEqual(len(cc.REFERENCE), 9)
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


class HandClearance(unittest.TestCase):
    def test_rows_and_voids(self):
        h = cc.hand_clearance()
        self.assertEqual(len(h["rows"]), 6)
        self.assertTrue(all(r["margin_mm"] > 0 for r in h["rows"]))
        m95 = [r for r in h["rows"] if r["sex"] == "men" and r["percentile"] == "95th"][0]
        self.assertEqual(m95["overhang_toward_can_mm"], 28.0)
        self.assertEqual(cc.OWNER_HAND["hand_breadth"], "VOID")
        self.assertEqual(cc.HAND["hand_thickness"]["men"], "VOID")

    def test_sources_agree_on_breadth(self):
        for sex in ("men", "women"):
            for a, b in zip(cc.HAND["hand_breadth"][sex], cc.HAND["hand_breadth_faa"][sex]):
                self.assertLess(abs(a - b), 2.0)


class HandEnvelope(unittest.TestCase):
    def test_ball_model(self):
        h = cc.hand_envelope()
        self.assertEqual(len(h["rows"]), 6)
        for r in h["rows"]:
            self.assertTrue(r["grip_vs_round_can"].startswith("clears"))
            self.assertTrue(r["sideways_approach_at_knob_height"].startswith("contacts"))
            self.assertTrue(r["grip_vs_left_can"].startswith("ball reaches"))
        self.assertEqual(cc.POS["pull_stroke"], "VOID")


class FromAbove(unittest.TestCase):
    def test_contradiction_kept_open(self):
        f = cc.from_above_check()
        self.assertTrue(f["status"].startswith("REFUTED"))
        self.assertTrue(f["top_view_photo"]["status"].startswith("received"))
        self.assertEqual(cc.ARM["wrist_breadth_mm"]["source"], "VOID")
        self.assertEqual(cc.ARM["clothing_allowance_mm"]["value"], "VOID")
        self.assertIn("REFUTED", cc.hand_envelope()["reading"])
        op = cc.operating_path_check()
        self.assertTrue(all(r["covers_left_can_opening_in_plan"] for r in op["rows"]))
        self.assertTrue(all(r["height_above_can_tops_mm"] == "VOID" for r in op["rows"]))


class StandIn(unittest.TestCase):
    def test_stand_in_labelled(self):
        st = cc.stand_in()
        self.assertTrue(st["label"].startswith("STAND-IN"))
        self.assertEqual(st["hand_breadth_mm"], (71.9, "ANSUR II"))
        self.assertEqual(cc.OPERATOR_BODY["hand_dims"], "VOID")
        self.assertTrue(st["grip_vs_round_can"].startswith("clears"))
        self.assertTrue(st["sideways_approach"].startswith("contacts"))


class Climate(unittest.TestCase):
    def test_climate_field(self):
        c = cc.run()["climate"]
        self.assertIn("upper_midwest_winter", c["regions"])
        self.assertEqual(c["regions"]["hot_region_summer"]["normals"], "VOID")
        self.assertIn("not a truck cab", c["parked_cab_heat"]["scope"])
        self.assertIn("left out", c["left_out"])
        self.assertIn("no glass inside a truck", " ".join(cc.CONTAINER_WORDS).replace("can be no glass", "no glass"))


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


class VibeFR5Quotation(unittest.TestCase):
    """Regression for Vibe WO-REVIEW-FR5, PR 988: the 16:11 claim must carry the 16:11 words."""

    def test_from_above_quotes_the_16_11_entry(self):
        f = cc.from_above_check()
        self.assertEqual(f["operator_read_at"], "16:11:21 UTC")
        self.assertTrue(f["operator_read"].startswith("Yeah, you know what?"))
        self.assertIn("cannot go directly straight down to engage", f["operator_read"])

    def test_lookup_by_time_refuses_a_guess(self):
        self.assertEqual(len({r["at"] for r in cc.REFERENCE}), len(cc.REFERENCE))
        with self.assertRaises(KeyError):
            cc.reference_at("16:11 UTC")


if __name__ == "__main__":
    unittest.main()
