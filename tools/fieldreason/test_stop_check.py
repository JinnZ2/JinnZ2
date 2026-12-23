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
        r = sc.check("whose data is it", physical_constraint={"what": "bridge load", "physics": "steel yield"})
        self.assertEqual(r["per_class"][0]["verdict"], "CHOICE")  # a precedent outranks an unrelated physics claim

    def test_void_without_precedent_or_physics(self):
        saved = sc.PRECEDENTS[:]
        try:
            sc.PRECEDENTS[:] = [p for p in saved if "procedure_admin" not in p["beats"]]
            r = sc.check("it's just procedure")
            self.assertEqual(r["per_class"][0]["verdict"], "VOID")
            r = sc.check("it's procedure", physical_constraint={"what": "plow width", "physics": "lane geometry",
                                                                 "applies_to": "procedure_admin"})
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
        limit = {"what": "beam", "physics": "steel yield"}
        ok = self.sc.check("procedure", physical_constraint={**limit, "applies_to": ["procedure_admin"]})
        self.assertEqual(ok["per_class"][0]["verdict"], "STOP")
        for other in ({}, {"applies_to": "liability"}, {"applies_to": 7}):  # named, but not tied to this barrier
            v = self.sc.check("procedure", physical_constraint={**limit, **other})
            self.assertEqual((v["per_class"][0]["verdict"], v["physical_limit"]["verdict"]), (self.sc.VOID, "STOP"), other)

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
                         ("data_ownership", "it's a data privacy issue")):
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


class VibeFR5Risk(unittest.TestCase):
    """Regression for Vibe WO-REVIEW-FR5, PR 990, with the shipped library."""

    def test_physical_risk_is_not_answered_as_liability(self):
        r = sc.check("risk of steel fracture", physical_constraint={"what": "beam", "physics": "steel yield"})
        self.assertEqual((r["classes"], r["per_class"]), (["VOID"], []))
        self.assertEqual(r["physical_limit"]["verdict"], "STOP")
        self.assertEqual([w["word"] for w in r["two_meanings"]], ["risk"])

    def test_legal_risk_still_is(self):
        for claim in ("the legal risk is too high", "who's liable", "our insurance won't cover it"):
            r = sc.check(claim)
            self.assertEqual((r["classes"], r["two_meanings"]), (["liability"], []), claim)
        r = sc.check("legal risk, and risk of fracture")  # one word, both senses in one claim
        self.assertEqual((r["classes"], len(r["two_meanings"])), (["liability"], 1))

    def test_bare_risk_asks_which(self):
        for w in ("risk", "risks", "risky"):
            r = sc.check(f"it's too {w}")
            self.assertEqual((r["classes"], r["two_meanings"][0]["word"]), (["VOID"], w))
            self.assertIn("physical harm", r["two_meanings"][0]["ask"])

    def test_unclassified_physical_claim_gets_a_physical_answer(self):
        claim = "the beam cannot carry the load"
        r = sc.check(claim, physical_constraint={"what": "beam", "physics": "steel yield"})
        self.assertEqual((r["classes"], r["physical_limit"]["verdict"]), (["VOID"], "STOP"))
        self.assertEqual(sc.check(claim)["physical_limit"]["verdict"], "NOT_STATED")


class GPTNote6TwoMeanings(unittest.TestCase):
    """Regression for GPT WO-REVIEW981 note 6, X5: a word with a physical sense asks, it doesn't pick a barrier."""

    def test_physical_uses_name_no_class(self):
        for claim, word, cls in (("law of gravity", "law", "jurisdiction_mandate"),
                                 ("heat transfer process", "process", "procedure_admin"),
                                 ("energy cost", "cost", "funding_who_pays"),
                                 ("the heat budget", "budget", "funding_who_pays"),
                                 ("load sharing", "sharing", "data_ownership"),
                                 ("the data show the beam yields", "data", "data_ownership"),
                                 ("the beam is responsible for carrying load", "responsible", "liability")):
            r = sc.check(claim, physical_constraint={"what": "beam", "physics": "steel yield"})
            self.assertEqual((r["classes"], r["per_class"]), (["VOID"], []), claim)
            self.assertEqual([(w["word"], w["class_if_barrier"]) for w in r["two_meanings"]], [(word, cls)], claim)
            self.assertEqual(r["physical_limit"]["verdict"], "STOP")

    def test_barrier_phrases_still_name_the_class(self):
        for claim, cls in (("it's against the law", "jurisdiction_mandate"), ("state law says no", "jurisdiction_mandate"),
                           ("the approval process takes a year", "procedure_admin"), ("the budget won't cover it", "funding_who_pays"),
                           ("they won't share the crash data", "data_ownership"), ("who's responsible if it fails", "liability"),
                           ("it's procedural", "procedure_admin"), ("who's going to pay", "funding_who_pays"),
                           ("it's turf", "turf_credit"), ("it's administrative details", "procedure_admin")):
            r = sc.check(claim)
            self.assertEqual((r["classes"], r["two_meanings"]), ([cls], []), claim)

    def test_both_senses_in_one_claim_are_kept_apart(self):
        r = sc.check("state law, and the law of gravity")
        self.assertEqual((r["classes"], [w["word"] for w in r["two_meanings"]]), (["jurisdiction_mandate"], ["law"]))

    def test_no_welded_word_sits_alone_in_a_class(self):
        alone = {e for entries in sc.BARRIER_CLASSES.values() for e in entries}
        for words, cls, ask in sc.TWO_MEANINGS:
            self.assertIn(cls, sc.BARRIER_CLASSES)
            for w in words:
                self.assertNotIn(w, alone)
                self.assertEqual(sc.classify(w), [], w)

    def test_limit_says_its_physics_is_unchecked(self):
        r = sc.physical_limit({"what": "beam", "physics": "steel yield", "route": "span 2", "applies_to": "liability"})
        self.assertEqual((r["physics_checked"], r["route"], r["applies_to"]), ("NOT_CHECKED", "span 2", ["liability"]))


if __name__ == "__main__":
    unittest.main()
