"""Tests for motivation.py and coupling_checks.py. stdlib unittest.
written by: Claude (Anthropic family) · fieldreason tests · 2026-12-19 · co-authored, CC0
run: python3 -m unittest test_fieldreason.py"""
import json
import unittest
from datetime import date

import coupling_checks as cc
import motivation as mo


class Motivation(unittest.TestCase):
    def test_present_when_known_and_taken(self):
        p = mo.Process("p", "g", [mo.Step("a", "do a", known_by_actor=True, taken=True)])
        r = mo.trace(p, mo.Actor("x", "human", knows_process=True))
        self.assertEqual(r["state"], "PRESENT")
        self.assertIsNone(r["first_break"])

    def test_known_not_taken_breaks_at_n4_with_condition_not_character(self):
        p = mo.Process("p", "g", [mo.Step("a", "do a", known_by_actor=True, taken=False,
                                          held_by="permission_withheld")])
        r = mo.trace(p, mo.Actor("x", "human", knows_process=True))
        self.assertEqual(r["first_break"], "N4")
        self.assertEqual(r["nodes"][-1]["held_by"], "permission_withheld")

    def test_unknown_hold_is_void_not_guessed(self):
        p = mo.Process("p", "g", [mo.Step("a", "do a", known_by_actor=True, taken=False)])
        r = mo.trace(p, mo.Actor("x", "human", knows_process=True))
        self.assertEqual(r["nodes"][-1]["held_by"], "VOID")
        self.assertTrue(any(v.startswith("N4") for v in r["void"]))

    def test_all_void_inputs_give_void_state(self):
        p = mo.Process("p", "g", [mo.Step("a", "do a")])
        r = mo.trace(p, mo.Actor("x", "human"))
        self.assertEqual(r["state"], "VOID")
        self.assertGreaterEqual(len(r["void"]), 2)

    def test_side_link_unseen_breaks_n3(self):
        p = mo.Process("p", "g", [mo.Step("a", "main", known_by_actor=True, taken=True),
                                  mo.Step("s", "side", main_line=False, feeds_back_to="a", known_by_actor=False)])
        r = mo.trace(p, mo.Actor("x", "human", knows_process=True))
        self.assertEqual(r["first_break"], "N3")

    def test_segmentation_hides_other_boxes(self):
        p = mo.Process("p", "g", [mo.Step("a", "main", box="A", known_by_actor=True, taken=True),
                                  mo.Step("s", "side", main_line=False, feeds_back_to="a", box="B",
                                          known_by_actor=True)])
        actor = mo.Actor("x", "human", knows_process=True, box="A")
        r = mo.trace(mo.apply_segmentation(p, actor), actor)
        self.assertEqual(r["first_break"], "N3")
        self.assertTrue(r["side_links"][0]["crosses_box"])
        self.assertEqual(mo.trace(p, mo.Actor("x", "human", knows_process=True))["state"], "PRESENT")

    def test_same_structure_for_any_organism(self):
        for kind in ("plant", "animal", "human"):
            p = mo.Process("p", "g", [mo.Step("a", "do a", known_by_actor=True, taken=True)])
            self.assertEqual(mo.trace(p, mo.Actor("x", kind, knows_process=True))["state"], "PRESENT")

    def test_dangling_feedback_is_void(self):
        p = mo.Process("p", "g", [mo.Step("s", "side", main_line=False, feeds_back_to="nope", known_by_actor=True)])
        r = mo.trace(p, mo.Actor("x", "human", knows_process=True))
        self.assertTrue(any("nope" in v for v in r["void"]))

    def test_worked_cases_match_talk(self):
        got = {c["id"]: (c["result"]["state"], c["result"]["first_break"]) for c in mo.worked_cases()}
        self.assertEqual(got["W1"], ("PRESENT", None))
        self.assertEqual(got["W2"], ("BROKEN", "N1"))
        self.assertEqual(got["W3"], ("BROKEN", "N4"))
        self.assertEqual(got["W4"], ("PRESENT", None))
        self.assertEqual(got["W5"], ("BROKEN", "N3"))
        json.dumps(mo.worked_cases())


class ReadingAudit(unittest.TestCase):
    def test_flags_judgment_and_coach(self):
        f = mo.reading_audit("He is lazy. She needs a life coach.")
        flagged = {x["term"] for x in f if not x["negated"]}
        self.assertIn("lazy", flagged)
        self.assertIn("life coach", flagged)

    def test_her_own_negation_is_not_flagged(self):
        f = mo.reading_audit("Motivation isn't a pep talk. It is not laziness.")
        self.assertTrue(f)
        self.assertTrue(all(x["negated"] for x in f))

    def test_no_substring_hits(self):
        self.assertEqual(mo.reading_audit("The engine was inspired-free; drivers drive."), [])

    def test_no_plus_term_is_a_judgment_not_a_negation(self):
        f = mo.reading_audit("He has no work ethic.")
        self.assertTrue(f and not f[0]["negated"])
        self.assertTrue(mo.reading_audit("She is not lazy.")[0]["negated"])

    def test_clean_text(self):
        self.assertEqual(mo.reading_audit("Know the next step and take it."), [])


class Checks(unittest.TestCase):
    def test_goal_envelope(self):
        self.assertEqual(cc.goal_envelope("g", [{"entity": "e", "variable": "v", "inside": False}])["verdict"],
                         "GOAL_BREAKS_COUPLED_ENTITY")
        self.assertEqual(cc.goal_envelope("g", [{"entity": "e", "variable": "v", "inside": True}])["verdict"],
                         "GOAL_HOLDS")
        self.assertEqual(cc.goal_envelope("g", [])["verdict"], "VOID")
        self.assertEqual(cc.goal_envelope("g", [{"entity": "e", "variable": "v", "inside": None}])["verdict"], "VOID")

    def test_root_cause_inverted_and_ok(self):
        chain = [{"link": "person", "fix_level": "blame"}, {"link": "clutter", "fix_level": "elimination"}]
        self.assertTrue(cc.root_cause(chain, 0)["verdict"].startswith("HIERARCHY_INVERTED"))
        self.assertEqual(cc.root_cause(chain, 1)["verdict"], "OK")
        self.assertEqual(cc.root_cause([{"link": "x", "fix_level": None}], 0)["verdict"], "VOID")
        unk = [{"link": "person", "fix_level": None}, {"link": "clutter", "fix_level": "elimination"}]
        self.assertEqual(cc.root_cause(unk, 0)["verdict"], "VOID")

    def test_quiet_sensor(self):
        self.assertTrue(cc.quiet_sensor(5, 0, False)["verdict"].startswith("SENSOR_OFFLINE"))
        self.assertTrue(cc.quiet_sensor(5, 0, None)["verdict"].startswith("AMBIGUOUS"))
        self.assertEqual(cc.quiet_sensor(None, 0, True)["verdict"], "VOID")
        self.assertEqual(cc.quiet_sensor(1, 2, None)["verdict"], "VOID")  # an off sensor would answer OFFLINE
        self.assertEqual(cc.quiet_sensor(1, 2, True)["verdict"], "NO_DROP")

    def test_prevention_ledger(self):
        r = cc.prevention_ledger([{"action": "a", "prevents": "f", "counted_in_record": False},
                                  {"action": "b", "prevents": "g", "counted_in_record": None}])
        self.assertEqual(r["uncounted"], ["a"])
        self.assertEqual(r["void"], ["b"])

    def test_decision_channel(self):
        self.assertTrue(cc.decision_channel([{"source": "d", "layer": "filtered"}], True)["verdict"]
                        .startswith("FILTERED_ONLY"))
        self.assertTrue(cc.decision_channel([{"source": "d", "layer": "raw"}], False)["verdict"]
                        .startswith("OPEN_LOOP"))
        self.assertEqual(cc.decision_channel([{"source": "d", "layer": "raw"}], True)["verdict"], "CLOSED_LOOP")

    def test_redundancy(self):
        r = cc.redundancy_layer([{"name": "s", "units": 3}, {"name": "r", "units": 1}])
        self.assertEqual(r["verdict"], "REDUNDANCY_AT_WRONG_LAYER")
        self.assertEqual(r["bottleneck_layer"], "r")
        self.assertEqual(cc.redundancy_layer([{"name": "s", "units": None}])["verdict"], "VOID")

    def test_activation(self):
        self.assertTrue(cc.activation(3, 0, 3, False)["verdict"].startswith("ACTIVATION"))
        self.assertEqual(cc.activation(3, 2, 2, None)["verdict"], "NO_THRESHOLD_SIGNATURE")
        self.assertEqual(cc.activation(None, 0, 1, None)["verdict"], "VOID")

    def test_capacity(self):
        r = cc.capacity(800, 100, True)
        self.assertEqual(r["fraction"], 0.125)
        self.assertTrue(any(f.startswith("BASELINE_LOCK_IN") for f in r["flags"]))
        self.assertEqual(cc.capacity(800, 700, None)["flags"], ["IN_RANGE"])
        self.assertTrue(cc.capacity(800, 900, None)["flags"][0].startswith("OVERLOAD"))
        self.assertEqual(cc.capacity(None, 1, None)["verdict"], "VOID")

    def test_label_revision(self):
        t = date(2026, 12, 19)
        self.assertTrue(any(f.startswith("STALE") for f in
                            cc.label_revision("l", date(2015, 1, 1), date(2020, 1, 1), 365, t)["flags"]))
        self.assertTrue(any(f.startswith("NO_REVISION") for f in cc.label_revision("l", None, None, None, t)["flags"]))
        self.assertEqual(cc.label_revision("l", date(2026, 6, 1), date(2026, 1, 1), 365, t)["flags"], ["CURRENT"])
        self.assertTrue(any(f.startswith("OUT_OF_INTERVAL") for f in
                            cc.label_revision("l", date(2020, 1, 1), date(2019, 1, 1), 365, t)["flags"]))

    def test_selection_basis(self):
        self.assertTrue(cc.selection_basis([{"name": "d", "kind": "proxy_label"}])["verdict"]
                        .startswith("PROCUREMENT"))
        self.assertEqual(cc.selection_basis([{"name": "w", "kind": "measured_capability"}])["verdict"],
                         "CAPABILITY_LED")
        self.assertEqual(cc.selection_basis([{"name": "w", "kind": None}])["verdict"], "VOID")

    def test_encoder_and_split(self):
        self.assertEqual(cc.encoder_loss(["a", "b"], ["a"])["dropped"], ["b"])
        self.assertEqual(cc.split_clusters([{"claim": "x", "cluster": "1"}, {"claim": "y", "cluster": "2"}],
                                           True)["verdict"], "LINKED")
        self.assertEqual(cc.split_clusters([{"claim": "x", "cluster": "1"}], None)["verdict"], "VOID")

    def test_record_shape(self):
        rec = cc.items()
        self.assertEqual([i["id"] for i in rec], list(range(1, 13)))
        for i in rec:
            for k in ("name", "her_words", "ai_pull", "rule", "covered_by", "cited_facts"):
                self.assertIn(k, i)
            self.assertTrue(i["her_words"])
        json.dumps(rec, default=str)

    def test_exported_json_is_current(self):
        with open("cases/items_2026-12-19.json") as fh:
            on_disk = json.load(fh)
        self.assertEqual(on_disk, json.loads(json.dumps(cc.items(), default=str)))



class GPTReview981Breaks(unittest.TestCase):
    """Regression for GPT WO-REVIEW981 breaks 1-2, with GPT's own inputs."""

    def test_break1_capacity_invalid_denominator_is_void(self):
        import coupling_checks as cc
        for rated, used in ((-100, 20), (0, 20), (100, -5), (float("nan"), 20), ("100", 20)):
            r = cc.capacity(rated, used, False)
            self.assertEqual(r["verdict"], cc.VOID, (rated, used))
            self.assertTrue(r["invalid"])
        self.assertIn("UNDERLOAD: unused capacity is waste, not efficiency", cc.capacity(100, 20, False)["flags"])

    def test_break2_not_only_is_not_negation(self):
        import motivation as mo
        f = [x for x in mo.reading_audit("Not only lazy but careless.") if x["term"] == "lazy"][0]
        self.assertFalse(f["negated"])
        self.assertIsNotNone(f["rewrite"])
        g = [x for x in mo.reading_audit("Motivation isn't a pep talk.") if x["term"] == "pep talk"][0]
        self.assertTrue(g["negated"])


class VibeFR5EmptyInputs(unittest.TestCase):
    """Regression for Vibe WO-REVIEW-FR5, PR 981: nothing listed is VOID, never a positive finding or an exception."""

    def test_no_facts_or_one_fact_is_not_linked(self):
        for link in (True, False, None):
            for facts in ([], [{"claim": "x", "cluster": "1"}]):
                self.assertEqual(cc.split_clusters(facts, link)["verdict"], "VOID", (facts, link))
        same = [{"claim": "x", "cluster": "1"}, {"claim": "y", "cluster": "1"}]
        self.assertEqual(cc.split_clusters(same, True)["verdict"], "LINKED")

    def test_no_channels_is_not_lossless(self):
        self.assertEqual(cc.encoder_loss([], [])["verdict"], "VOID")
        self.assertEqual(cc.encoder_loss(["sound"], None)["verdict"], "VOID")
        self.assertTrue(cc.encoder_loss(["sound"], [])["verdict"].startswith("LOSSY"))
        self.assertEqual(cc.encoder_loss(["sound"], ["sound"])["verdict"], "LOSSLESS_FOR_LISTED")

    def test_root_cause_needs_a_link_that_exists(self):
        chain = [{"link": "a", "fix_level": "blame"}, {"link": "b", "fix_level": "elimination"}]
        self.assertEqual(cc.root_cause([], 0)["verdict"], "VOID")
        for at in (2, -1, None, "0", True):  # -1 used to answer for the far end of the chain
            r = cc.root_cause(chain, at)
            self.assertEqual((r["verdict"], r["chain_backward"]), ("VOID", ["a", "b"]), at)
            self.assertIn("names no link", r["why"])


class GeminiBase981(unittest.TestCase):
    """Gemini's WO-REVIEW981 return on PR 981 at b253cfcc: breaks 3 and 6 were still open at 7d3c0a9f."""

    def test_dead_sensor_at_zero_is_offline_not_no_drop(self):
        for before, now in ((0, 0), (0, 0.0), (5, 0), (5, 5), (1, 2), (5, 3)):
            v = cc.quiet_sensor(before, now, False)["verdict"]
            self.assertTrue(v.startswith("SENSOR_OFFLINE"), (before, now, v))

    def test_silence_with_sensor_state_unknown_is_ambiguous(self):
        self.assertTrue(cc.quiet_sensor(0, 0, None)["verdict"].startswith("AMBIGUOUS"))

    def test_sensor_known_on_or_reports_arriving_still_compare(self):
        self.assertEqual(cc.quiet_sensor(0, 0, True)["verdict"], "NO_DROP")
        self.assertEqual(cc.quiet_sensor(5, 5, None)["verdict"], "VOID")  # was NO_DROP until 2026-12-30: rule of GPT note 9
        self.assertTrue(cc.quiet_sensor(5, 3, None)["verdict"].startswith("AMBIGUOUS"))

    def _segment(self, known, taken, held=None):
        p = mo.Process("p", "g", [mo.Step("a", "do a", box="B", known_by_actor=known, taken=taken, held_by=held)])
        s = mo.apply_segmentation(p, mo.Actor("x", "human", knows_process=True, box="A")).steps[0]
        return s.known_by_actor, s.taken, s.held_by

    def test_a_taken_step_in_another_box_is_not_held(self):
        for known in (True, False, None):
            self.assertEqual(self._segment(known, True), (False, True, None))

    def test_a_step_not_taken_in_another_box_is_still_held_by_the_box(self):
        self.assertEqual(self._segment(True, None), (False, None, None))  # nobody can say: Kimi note 8, K5 e
        self.assertEqual(self._segment(True, False), (False, False, "step_not_visible"))
        self.assertEqual(self._segment(True, False, "resource_missing"), (False, False, "resource_missing"))


if __name__ == "__main__":
    unittest.main()
