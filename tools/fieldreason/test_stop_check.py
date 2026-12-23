"""Tests for stop_check.py. stdlib unittest.
written by: Claude (Anthropic family) · fieldreason stop-check tests · 2026-12-19 · co-authored, CC0"""
import unittest

import stop_check as sc


class StopCheck(unittest.TestCase):
    def test_self_test_is_choice(self):
        r = sc.assistant_self_test()["check"]
        self.assertEqual(set(r["classes"]), {"funding_who_pays", "liability"})
        self.assertTrue(all(c["verdict"] == "CHOICE" for c in r["per_class"]))

    def test_stop_needs_physics(self):
        r = sc.check("nobody has done it", physical_constraint={"what": "x"})
        self.assertEqual(r["classes"], ["VOID"])
        r = sc.check("a data issue", physical_constraint={"what": "bridge load", "physics": "steel yield"})
        self.assertEqual(r["per_class"][0]["verdict"], "CHOICE")  # a precedent outranks an unrelated physics claim

    def test_void_without_precedent_or_physics(self):
        saved = sc.PRECEDENTS[:]
        try:
            sc.PRECEDENTS[:] = [p for p in saved if "procedure_admin" not in p["beats"]]
            r = sc.check("it's just procedure")
            self.assertEqual(r["per_class"][0]["verdict"], "VOID")
            r = sc.check("it's procedure", physical_constraint={"what": "plow width", "physics": "lane geometry"})
            self.assertEqual(r["per_class"][0]["verdict"], "STOP")
        finally:
            sc.PRECEDENTS[:] = saved

    def test_road_case_and_failure_case(self):
        r = sc.road_treatment_case()
        self.assertEqual(r["her_read"]["tag"], "OBSERVED (her words)")
        self.assertIn("I35W_2021", [f["id"] for f in r["check"]["same_domain_failures"]])
        classes = set(r["check"]["classes"])
        self.assertTrue({"funding_who_pays", "jurisdiction_mandate", "liability"} <= classes)

    def test_every_precedent_sourced(self):
        for p in sc.PRECEDENTS:
            self.assertTrue(p["sources"])
            self.assertIn("decayed_or_failed", p)



class GPTReview981Breaks990(unittest.TestCase):
    """Regression for GPT WO-REVIEW981 breaks 7-8, with GPT's own inputs."""

    def setUp(self):
        import stop_check as sc
        self.sc = sc
        self.saved = list(sc.PRECEDENTS)
        sc.PRECEDENTS.clear()  # as GPT ran it: no precedent, so the physical branch decides

    def tearDown(self):
        self.sc.PRECEDENTS[:] = self.saved

    def test_break7_blank_or_missing_what_is_not_stop(self):
        for pc in ({"what": "", "physics": "steel yield"}, {"physics": "steel yield"},
                   {"what": "beam", "physics": "  "}, {"what": "VOID", "physics": "steel yield"}):
            v = self.sc.check("procedure", physical_constraint=pc)["per_class"][0]
            self.assertEqual(v["verdict"], self.sc.VOID, pc)
        ok = self.sc.check("procedure", physical_constraint={"what": "beam", "physics": "steel yield"})
        self.assertEqual(ok["per_class"][0]["verdict"], "STOP")

    def test_break8_word_boundaries(self):
        self.assertEqual(self.sc.classify("the payload is too heavy"), [])
        self.assertEqual(self.sc.classify("flaw in the steel"), [])
        self.assertIn("funding_who_pays", self.sc.classify("who pays for it"))
        self.assertIn("jurisdiction_mandate", self.sc.classify("state law says no"))
        self.assertIn("liability", self.sc.classify("we'd be liable"))


class GeminiReview981Note4PhysicalLimit(unittest.TestCase):
    """Regression for Gemini WO-REVIEW981 note 4: with the shipped PRECEDENTS a named physical limit must show."""
    PC = {"what": "bridge load", "physics": "steel yield"}

    def test_limit_shows_beside_every_barrier_class(self):
        for c, claim in (("turf_credit", "it's turf"), ("funding_who_pays", "who pays"), ("liability", "liability"),
                         ("jurisdiction_mandate", "jurisdiction"), ("procedure_admin", "procedure"),
                         ("data_ownership", "it's a data issue")):
            r = sc.check(claim, physical_constraint=self.PC)
            self.assertEqual([(x["barrier"], x["verdict"]) for x in r["per_class"]], [(c, "CHOICE")])
            self.assertEqual((r["physical_limit"]["verdict"], r["physical_limit"]["what"]), ("STOP", "bridge load"))

    def test_limit_shows_when_no_class_matches(self):
        r = sc.check("the deck can't carry it", physical_constraint=self.PC)
        self.assertEqual((r["classes"], r["per_class"]), (["VOID"], []))
        self.assertEqual(r["physical_limit"]["verdict"], "STOP")

    def test_incomplete_limit_is_void_and_never_raises(self):
        for pc in ({}, {"what": "x"}, {"physics": "gravity"}, {"what": " ", "physics": "gravity"},
                   {"what": "x", "physics": "void"}, {"what": 123, "physics": "gravity"}, "gravity", ["x"]):
            for claim in ("who pays", "the deck can't carry it"):
                self.assertEqual(sc.check(claim, physical_constraint=pc)["physical_limit"]["verdict"], "VOID", pc)

    def test_no_limit_named_is_not_a_stop(self):
        r = sc.check("who pays and nobody has done it")
        self.assertEqual(r["physical_limit"]["verdict"], "NOT_STATED")
        self.assertEqual(sc.assistant_self_test()["check"]["physical_limit"]["verdict"], "NOT_STATED")


if __name__ == "__main__":
    unittest.main()
