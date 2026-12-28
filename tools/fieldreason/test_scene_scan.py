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


class VibeFR5Scanner(unittest.TestCase):
    """Regression for Vibe WO-REVIEW-FR5, PR 987."""

    @staticmethod
    def _part(kind, *observed, **more):
        c = {"id": "a", "kind": kind, "purpose": "p",
             "observed": [{"channel": "instrument", "source": "s", "value": 1, "unit": "u", **o} for o in observed]}
        return ss.scan({"components": [{**c, **more}]})

    @staticmethod
    def _load(scan, load):
        return [x for x in scan["components"][0]["TO_BE_ASSESSED"] if x["load"] == load][0]

    def test_other_wording_of_a_load_counts(self):
        r = self._load(self._part("gate_leaf", {"what": "vehicle push"}), "livestock or vehicle push")
        self.assertEqual((r["status"], r["candidates"]),
                         (ss.CANDIDATE, [{"observation": "vehicle push", "words": ["push", "vehicle"]}]))
        r = self._load(self._part("post", {"what": "moisture change"}), "soil bearing and moisture change")
        self.assertEqual((r["status"], r["candidates"][0]["words"]), (ss.CANDIDATE, ["moisture"]))  # bearing not claimed

    def test_every_starter_load_matches_its_own_text(self):
        for kind, loads in ss.LOADS.items():
            for ld in loads:
                self.assertIn(ld, ss.LOAD_TERMS)
                self.assertTrue(ss._load_words(ld, ld), (kind, ld))

    def test_words_match_whole_words(self):
        r = self._part("gate_leaf", {"what": "window glass"})
        self.assertEqual(self._load(r, "wind on the leaf area")["status"], "not observed")
        self.assertEqual(r["components"][0]["OBSERVED_NOT_TIED_TO_A_LOAD"], ["window glass"])

    def test_named_load_wins_over_words(self):
        r = self._part("gate_leaf", {"what": "bull leaning, push gauge", "load": "gravity (self weight)"})
        self.assertEqual(r["problems"], [])
        self.assertEqual(self._load(r, "gravity (self weight)")["observed_by"], ["bull leaning, push gauge"])
        self.assertEqual(self._load(r, "livestock or vehicle push")["status"], "not observed")

    def test_named_load_must_belong_to_the_part(self):
        r = self._part("gate_leaf", {"what": "x", "load": "frost heave"})
        self.assertTrue(any("names load 'frost heave'" in p for p in r["problems"]))
        self.assertEqual(r["components"][0]["OBSERVED_NOT_TIED_TO_A_LOAD"], ["x"])

    def test_duplicate_and_missing_ids_reported(self):
        s = {"components": [{"id": "p", "kind": "post", "purpose": "1"}, {"id": "p", "kind": "soil", "purpose": "2"},
                            {"id": "leaf", "purpose": "3", "attached_to": ["p"]}, {"purpose": "4"}]}
        r = ss.scan(s)
        self.assertTrue(any(x.startswith("p: id used by 2 components") for x in r["problems"]))
        self.assertIn("1 component(s) with no id", r["problems"])
        self.assertEqual(r["components"][2]["COUPLED_TO"][0]["kind"], "VOID")  # which p is unknown


class GPTNote6Loads(unittest.TestCase):
    """Regression for GPT WO-REVIEW981 note 6, #987: words make a candidate, only a named load makes an observation."""
    PUSH = "livestock or vehicle push"

    def _row(self, what, **more):
        s = VibeFR5Scanner._part("gate_leaf", {"what": what, **more})
        return VibeFR5Scanner._load(s, self.PUSH), s["components"][0]["OBSERVED_NOT_TIED_TO_A_LOAD"]

    def test_shared_word_is_a_candidate_not_an_observation(self):
        for what in ("vehicle paint temperature", "truck impact force", "vehicle push"):
            r, loose = self._row(what)
            self.assertEqual((r["status"], r["observed_by"], loose), (ss.CANDIDATE, [], []), what)
            self.assertEqual(r["candidates"][0]["observation"], what)

    def test_naming_the_load_settles_it_either_way(self):
        r, loose = self._row("truck impact force", load=self.PUSH)
        self.assertEqual((r["status"], r["candidates"], loose), (ss.OBSERVED, [], []))
        r, loose = self._row("vehicle paint temperature", load=[])
        self.assertEqual((r["status"], r["candidates"], loose), (ss.NOT_OBSERVED, [], ["vehicle paint temperature"]))

    def test_no_word_match_alone_reaches_observed(self):
        for kind, loads in ss.LOADS.items():
            for ld in loads:
                rows = VibeFR5Scanner._part(kind, {"what": ld})["components"][0]["TO_BE_ASSESSED"]
                self.assertTrue(all(r["status"] != ss.OBSERVED for r in rows), (kind, ld))

    def test_overlay_survives_sizes_a_float_cannot_hold(self):
        for rate, limit in ((1e-9, 10 ** 400), (5e-324, 2)):
            out = ss.mandate_overlay([{"variable": "v", "rate": rate}],
                                     [{"id": "R", "variable": "v", "current": 1, "limit": limit}])
            self.assertNotIn("inf", out[0]["line"])
            self.assertNotIn("reaches", out[0]["line"])


class GeminiNote7Shapes(unittest.TestCase):
    """Regression for Gemini WO-REVIEW981 note 7, change 3: a load that is not text raised TypeError in the scan and in
    validate_scene. The same fields next to it (what, loads, attached_to, observed) took any shape too."""
    WORDS = "truck impact"

    def _scan(self, **more):
        return VibeFR5Scanner._part("gate_leaf", {"what": self.WORDS, **more})

    def _push(self, r):
        return VibeFR5Scanner._load(r, "livestock or vehicle push")["status"]

    def test_load_that_is_not_text_is_named_and_settles_nothing(self):
        for bad in (3, 0, 1.5, float("nan"), True, False, {}, {"gravity (self weight)": 1}, [3], [None], [["frost"]]):
            r = self._scan(load=bad)
            self.assertEqual(self._push(r), ss.CANDIDATE, bad)
            self.assertTrue(any("has a load that is not text" in p for p in r["problems"]), bad)
            self.assertTrue(all(x["status"] != ss.OBSERVED for x in r["components"][0]["TO_BE_ASSESSED"]), bad)

    def test_text_beside_an_unreadable_load_still_counts(self):
        r = self._scan(load=["gravity (self weight)", 3])
        self.assertEqual(VibeFR5Scanner._load(r, "gravity (self weight)")["status"], ss.OBSERVED)
        self.assertEqual(len(r["problems"]), 1)

    def test_none_and_empty_list_read_as_before(self):
        self.assertEqual(self._push(self._scan(load=None)), ss.CANDIDATE)
        r = self._scan(load=[])
        self.assertEqual((self._push(r), r["problems"]), (ss.NOT_OBSERVED, []))

    def test_what_that_is_not_text_is_kept_and_named(self):
        for bad in (3, None, True):
            r = VibeFR5Scanner._part("gate_leaf", {"what": bad})
            kept = "VOID" if bad is None else bad
            self.assertEqual(r["components"][0]["OBSERVED_NOT_TIED_TO_A_LOAD"], [kept])
            self.assertTrue(any("'what' is not text" in p for p in r["problems"]), bad)

    def test_one_text_is_one_entry_not_its_letters(self):
        r = self._scan()["components"][0]
        self.assertTrue(len(r["TO_BE_ASSESSED"]) > 1)
        s = {"components": [{"id": "leaf", "kind": "gate_leaf", "purpose": "p", "loads": "impact", "attached_to": "post"},
                            {"id": "post", "kind": "post", "purpose": "p"}]}
        r = ss.scan(s)
        self.assertEqual(r["problems"], [])
        self.assertEqual([x["load"] for x in r["components"][0]["TO_BE_ASSESSED"]], ["impact"])
        self.assertEqual([x["to"] for x in r["components"][0]["COUPLED_TO"]], ["post"])

    def test_other_component_fields_never_raise(self):
        for field in ("loads", "attached_to", "observed"):
            for bad in (3, True, {"a": 1}, [3], "x"):
                r = ss.scan({"components": [{"id": "a", "kind": "post", "purpose": "p", field: bad}]})
                named = field == "loads" and bad == "x" or field == "observed" and bad == {"a": 1}
                self.assertTrue(r["problems"] or named, (field, bad))
        ss.scan({"components": [{"id": "a", "kind": ["post"], "purpose": "p", "observed": None, "attached_to": None}]})


if __name__ == "__main__":
    unittest.main()
