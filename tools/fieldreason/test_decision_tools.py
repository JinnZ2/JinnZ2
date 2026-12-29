"""Tests for trajectory.py, structural_move.py, promise_load.py and combine.py. stdlib unittest.
written by: Claude (Anthropic family) · fieldreason decision tools tests · 2026-12-19 · co-authored, CC0
run: python3 -m unittest test_decision_tools.py"""
import json
import unittest

import combine as cb
import promise_load as pl
import structural_move as sm
import trajectory as tr


class Trajectory(unittest.TestCase):
    def test_emergent_path(self):
        r = tr.assess("g", "x", True, [{"action": "a", "acts_on": "condition"}],
                      [{"condition": "c", "makes_metric_emerge": True}],
                      [{"variable": "v", "entity": "e", "direction": "neutral", "delay": "immediate"}])
        self.assertEqual(r["verdict"], "EMERGENT_PATH")
        self.assertIn("read x as the gauge", r["restated"])

    def test_gauge_as_goal_and_delay(self):
        r = tr.assess("g", "x", True, [{"action": "a", "acts_on": "metric"}], [],
                      [{"variable": "v", "entity": "e", "direction": "toward_failure", "delay": "delayed"}])
        self.assertEqual(r["verdict"], "TRAJECTORY_RISK")
        for f in ("TARGET_ONLY", "BENDS_TOWARD_FAILURE", "HIDDEN_BY_DELAY", "GAUGE_AS_GOAL"):
            self.assertTrue(any(x.startswith(f) for x in r["flags"]), f)
        self.assertEqual(r["restated"], "VOID")

    def test_no_emergent_path_without_known_couplings(self):
        base = dict(goal="g", metric="x", metric_is_gauge=True, pushes=[],
                    conditions=[{"condition": "c", "makes_metric_emerge": True}])
        self.assertEqual(tr.assess(**base, couplings=[])["verdict"], "VOID")
        self.assertEqual(tr.assess(**base, couplings=[{"variable": "v", "entity": "e", "direction": None,
                                                       "delay": "immediate"}])["verdict"], "VOID")

    def test_unknowns_are_void(self):
        r = tr.assess("g", "x", None, [], [{"condition": "c", "makes_metric_emerge": None}], [])
        self.assertTrue(r["void"])
        self.assertEqual(r["verdict"], "VOID")

    def test_seeable(self):
        self.assertTrue(tr.seeable("e", [{"signal": "s", "observable_before": True}])["verdict"]
                        .startswith("GRAY_RHINO"))
        self.assertTrue(tr.seeable("e", [{"signal": "s", "observable_before": False}])["verdict"]
                        .startswith("BLACK_SWAN"))
        self.assertEqual(tr.seeable("e", [])["verdict"], "VOID")
        self.assertEqual(tr.seeable("e", [{"signal": "s", "observable_before": None}])["verdict"], "VOID")

    def test_pf(self):
        self.assertEqual(tr.pf_interval(30, 1)["verdict"], "CATCHES_AT_P")
        self.assertEqual(tr.pf_interval(30, 90)["verdict"], "FINDS_OUT_AT_F")
        self.assertEqual(tr.pf_interval(None, 1)["verdict"], "VOID")

    def test_worked(self):
        json.dumps(tr.worked_cases())

    def test_anchor_states(self):
        self.assertEqual(tr.anchor("load", "1913")["status"], "ANCHORED")
        p = tr.anchor("load", None)
        self.assertEqual((p["status"], p["missing"]), ("PARTIAL", ["precedent"]))
        u = tr.anchor(None, None)
        self.assertEqual(u["status"], "UNANCHORED")
        self.assertTrue(u["kept"])

    def test_unanchored_kept_not_dropped_and_verdict_unchanged(self):
        kw = dict(goal="g", metric="x", metric_is_gauge=True, pushes=[{"action": "a", "acts_on": "metric"}],
                  conditions=[], couplings=[{"variable": "v", "entity": "e", "direction": "toward_failure",
                                             "delay": "delayed"}])
        a = tr.assess(**kw)
        b = tr.assess(**kw, energy_base="load", precedent="case")
        self.assertEqual(a["verdict"], b["verdict"])
        self.assertEqual(a["anchor"]["status"], "UNANCHORED")
        self.assertEqual(b["anchor"]["status"], "ANCHORED")
        r = tr.assess(**kw, branches=[{"path": "p1", "probability": 0.05, "probability_by": "owner",
                                       "depends_on": ["a", "b", "c"]},
                                      {"path": "p2", "energy_base": "e", "precedent": "q"}])
        self.assertEqual(len(r["branches"]), 2)
        self.assertEqual(r["unanchored_branches"], ["p1"])
        self.assertEqual(r["branches"][0]["probability"], 0.05)
        self.assertEqual(r["branches"][1]["probability"], "VOID")

    def test_probability_range(self):
        with self.assertRaises(ValueError):
            tr.branch("p", probability=5)


class Structural(unittest.TestCase):
    def test_program_first_and_rank(self):
        r = sm.rank_moves([{"move": "budget", "level": 12, "cost": "high"},
                           {"move": "move pallet", "level": 10, "cost": "low", "removes_hazard_at_source": True}])
        self.assertEqual(r["ranked"][0]["move"], "move pallet")
        self.assertTrue(any(f.startswith("PROGRAM_FIRST") for f in r["flags"]))
        self.assertTrue(any(f.startswith("SOURCE_REMOVAL") for f in r["flags"]))

    def test_no_flag_when_structure_first(self):
        r = sm.rank_moves([{"move": "move pallet", "level": 10, "cost": "low"},
                           {"move": "budget", "level": 12, "cost": "high"}])
        self.assertFalse(any(f.startswith("PROGRAM_FIRST") for f in r["flags"]))

    def test_void_and_time(self):
        self.assertEqual(sm.rank_moves([{"move": "m", "level": None, "cost": "low"}])["void"], ["m"])
        self.assertTrue(sm.time_constant(5, 4)["verdict"].startswith("WINDOW_CLOSING"))
        self.assertTrue(sm.time_constant(2, 5)["verdict"].startswith("SLACK"))
        self.assertEqual(sm.time_constant(None, 5)["verdict"], "VOID")


class Promise(unittest.TestCase):
    def test_unbacked(self):
        r = pl.promise_gap([{"promise": "p", "backed_by_structure": False, "delivered_fraction": 0.25,
                             "outlet": "blame"}])
        self.assertTrue(r["verdict"].startswith("UNBACKED"))
        self.assertEqual(r["gap_units"], 0.75)

    def test_unknown_delivery_not_counted_as_zero(self):
        r = pl.promise_gap([{"promise": "a", "backed_by_structure": False, "delivered_fraction": None, "outlet": "x"},
                            {"promise": "b", "backed_by_structure": False, "delivered_fraction": 0.5, "outlet": "x"}])
        self.assertEqual(r["gap_units"], 0.5)
        self.assertEqual(r["gap_units_is"], "floor")
        self.assertEqual(r["gap_unknown"], ["a"])

    def test_backed_and_void(self):
        self.assertEqual(pl.promise_gap([{"promise": "p", "backed_by_structure": True, "delivered_fraction": 1,
                                          "outlet": None}])["verdict"], "BACKED")
        self.assertEqual(pl.promise_gap([{"promise": "p", "backed_by_structure": None,
                                          "delivered_fraction": None, "outlet": None}])["verdict"], "VOID")

    def test_gradient_needs_no_motive(self):
        self.assertEqual(pl.gradient("f", "a", "b", None)["motive"], "NOT_REQUIRED")


class Combine(unittest.TestCase):
    def test_demo_links(self):
        r = cb.run(cb.demo_record())
        self.assertEqual(r["errors"], {})
        self.assertTrue(any(l.startswith("PATCH_ON_PATCH") for l in r["cross_links"]))
        self.assertTrue(any(l.startswith("PULL_MISSING") for l in r["cross_links"]))
        self.assertIn("capacity", r["not_run"])

    def test_single_tool_and_only(self):
        rec = cb.demo_record()
        r = cb.run(rec, only={"rank_moves"})
        self.assertEqual(r["ran"], ["rank_moves"])
        self.assertEqual(r["cross_links"], [])

    def test_981_tools_run_through_combinator(self):
        r = cb.run({"capacity": {"rated": 800, "used": 100, "baseline_measured_on_underloaded": True},
                    "redundancy_layer": {"layers": [{"name": "s", "units": 3}, {"name": "r", "units": 1}]}})
        self.assertEqual(r["results"]["redundancy_layer"]["verdict"], "REDUNDANCY_AT_WRONG_LAYER")

    def test_bad_input_reported_not_guessed(self):
        r = cb.run({"capacity": {"wrong": 1}})
        self.assertTrue(r["errors"]["capacity"].startswith("VOID"))

    def test_gap_widening(self):
        r = cb.run({"promise_gap": {"promises": [{"promise": "p", "backed_by_structure": False,
                                                  "delivered_fraction": 0, "outlet": None}]},
                    "rank_moves": {"candidates": [{"move": "budget", "level": 12, "cost": "high"}]}})
        self.assertTrue(any(l.startswith("GAP_WIDENING") for l in r["cross_links"]))



class PromiseGapUnknownBacking(unittest.TestCase):
    def test_unknown_backing_makes_floor(self):
        import promise_load as pl
        r = pl.promise_gap([{"promise": "a", "backed_by_structure": None, "delivered_fraction": 0.2, "outlet": "x"}])
        self.assertEqual(r["gap_units_is"], "floor")
        self.assertEqual(r["gap_unknown"], ["a"])
        r = pl.promise_gap([{"promise": "b", "backed_by_structure": None, "delivered_fraction": 1.0, "outlet": None}])
        self.assertEqual(r["gap_units_is"], "complete")



class GPTReview981Breaks983(unittest.TestCase):
    """Regression for GPT WO-REVIEW981 breaks 3-4, with GPT's own inputs."""

    def test_break3_unknown_backing_gap_is_floor(self):
        import promise_load as pl
        r = pl.promise_gap([{"promise": "x", "backed_by_structure": None, "delivered_fraction": 0}])
        self.assertEqual(r["gap_units_is"], "floor")
        self.assertEqual(r["gap_unknown"], ["x"])

    def test_break4_unknown_gauge_and_target_is_not_emergent(self):
        import trajectory as tr
        r = tr.assess("g", "m", None, [{"action": "x", "acts_on": None}],
                      [{"condition": "c", "makes_metric_emerge": True}],
                      [{"variable": "v", "entity": "e", "direction": "neutral", "delay": None}])
        self.assertNotEqual(r["verdict"], "EMERGENT_PATH")
        self.assertIn("gauge status unknown", r["restated"])
        self.assertTrue(any("push 'x'" in v for v in r["void"]))
        k = tr.assess("g", "m", True, [{"action": "x", "acts_on": "condition"}],
                      [{"condition": "c", "makes_metric_emerge": True}],
                      [{"variable": "v", "entity": "e", "direction": "neutral", "delay": "immediate"}])
        self.assertEqual(k["verdict"], "EMERGENT_PATH")
        self.assertEqual(r["anchor"], k["anchor"])


class GeminiReview981Note4PromiseGap(unittest.TestCase):
    """Regression for Gemini WO-REVIEW981 note 4: an out-of-range delivered_fraction is VOID, never arithmetic."""

    @staticmethod
    def _p(name, backed, delivered):
        return {"promise": name, "backed_by_structure": backed, "delivered_fraction": delivered, "outlet": "x"}

    def test_gemini_input_is_void_not_negative_gap(self):
        r = pl.promise_gap([self._p("a", False, 1.5)])
        self.assertEqual((r["gap_units"], r["gap_units_is"], r["gap_unknown"]), (0.0, "floor", ["a"]))
        self.assertTrue(any("outside 0..1: 1.5" in v for v in r["void"]))
        self.assertTrue(r["verdict"].startswith("UNBACKED"))  # the backing is known; only the size is not

    def test_out_of_range_does_not_cancel_a_real_gap(self):
        r = pl.promise_gap([self._p("a", False, 1.5), self._p("b", False, 0.5)])
        self.assertEqual((r["gap_units"], r["gap_units_is"], r["gap_unknown"]), (0.5, "floor", ["a"]))

    def test_every_unusable_fraction(self):
        for bad in (1.0000001, 50, -0.01, -1, float("nan"), float("inf"), float("-inf"), True, False, "0.5", "VOID", [1]):
            r = pl.promise_gap([self._p("a", False, bad), self._p("b", False, 0.25)])
            self.assertEqual((r["gap_units"], r["gap_units_is"]), (0.75, "floor"), bad)
            self.assertTrue(any("delivered_fraction" in v for v in r["void"]), bad)
            self.assertEqual(pl.promise_gap([self._p("a", True, bad)])["verdict"], "VOID", bad)
            self.assertEqual(pl.promise_gap([self._p("a", None, bad)])["gap_unknown"], ["a"], bad)

    def test_range_ends_still_count(self):
        for d, gap in ((0, 1.0), (0.0, 1.0), (1, 0.0), (1.0, 0.0)):
            r = pl.promise_gap([self._p("a", False, d)])
            self.assertEqual((r["gap_units"], r["gap_units_is"], r["void"]), (gap, "complete", []), d)

    def test_unreadable_backing_is_unknown_not_backed(self):
        for b in ("VOID", "yes", "", 1, 0):
            r = pl.promise_gap([self._p("a", b, 0.2)])
            self.assertEqual((r["verdict"], r["gap_units_is"], r["gap_unknown"]), ("VOID", "floor", ["a"]), b)


class VibeFR5Decision(unittest.TestCase):
    """Regression for Vibe WO-REVIEW-FR5, PR 983, with Vibe's candidates."""

    def test_small_first_follows_leverage_not_proposal_order(self):
        a = {"move": "numbers program", "level": 12, "cost": "high"}
        b = {"move": "physical layout", "level": 10, "cost": "low"}
        c = {"move": "information flow", "level": 6, "cost": "low"}
        for order in ([a, b, c], [a, c, b]):
            r = sm.rank_moves(order)
            self.assertEqual(r["small_structural_first"], ["information flow", "physical layout"])
            self.assertTrue([f for f in r["flags"] if f.startswith("PROGRAM_FIRST")][0].endswith("information flow"))

    def test_no_promises_is_not_backed(self):
        r = pl.promise_gap([])
        self.assertEqual((r["verdict"], r["gap_units"], r["gap_units_is"]), ("VOID", "VOID", "VOID"))
        self.assertEqual(cb.run({"promise_gap": {"promises": []}})["errors"], {})


class GPTNote5Numbers(unittest.TestCase):
    """Regression for GPT WO-REVIEW981 note 5, with GPT's inputs, and the same hole in the sibling tools."""

    @staticmethod
    def _p(name, d, backed=False):
        return {"promise": name, "backed_by_structure": backed, "delivered_fraction": d, "outlet": "x"}

    def test_integer_past_float_range_is_void(self):
        for big in (10 ** 400, -10 ** 400, 10 ** 5000):  # repr of the last one raises on its own
            r = pl.promise_gap([self._p("a", big)])
            self.assertEqual((r["gap_units"], r["gap_units_is"], r["gap_unknown"]), (0.0, "floor", ["a"]))
            self.assertEqual(r["rejected"][0]["field"], "delivered_fraction")
            json.dumps(r)

    def test_floor_never_shows_more_than_is_known(self):
        r = pl.promise_gap([self._p("a", []), self._p("b", {}), self._p("c", 0.5004)])
        self.assertEqual((r["gap_units"], r["gap_units_is"], r["gap_unknown"]), (0.4996, "floor", ["a", "b"]))
        for n in range(0, 10001, 7):  # every step of 0.0007 across 0..1, against exact integer arithmetic
            g = pl.promise_gap([self._p("a", None), self._p("c", n / 10000)])["gap_units"]
            self.assertEqual(g, (10000 - n) / 10000, n)

    def test_decimal_fractions_are_read_as_written(self):
        self.assertEqual(pl.promise_gap([self._p("a", None), self._p("c", 0.1)])["gap_units"], 0.9)
        r = pl.promise_gap([self._p(str(k), 0.9) for k in range(10)])
        self.assertEqual((r["gap_units"], r["gap_units_is"]), (1.0, "complete"))

    def test_raw_value_is_kept_for_reconciling(self):
        self.assertEqual(pl.promise_gap([self._p("a", 1.5), self._p("b", 0.5, "yes")])["rejected"],
                         [{"promise": "a", "field": "delivered_fraction", "value": 1.5},
                          {"promise": "b", "field": "backed_by_structure", "value": "yes"}])

    def test_sibling_tools_give_void_not_an_exception(self):
        import coupling_checks as cc
        for bad in (10 ** 400, float("nan"), float("inf"), -1, True, "5"):
            for r in (sm.time_constant(bad, 5), sm.time_constant(5, bad), tr.pf_interval(bad, 1), tr.pf_interval(10, bad),
                      cc.capacity(100, bad, None), cc.capacity(bad, 1, None), cc.quiet_sensor(bad, 1, True),
                      cc.activation(bad, 0, 1, None),
                      cc.redundancy_layer([{"name": "a", "units": bad}, {"name": "b", "units": 1}])):
                self.assertEqual((r["verdict"], bool(r["invalid"])), ("VOID", True), bad)


class VibeNote7Numbers(unittest.TestCase):
    """Regression for Vibe WO-REVIEW981 note 7, changes 1 and 2, with Vibe's inputs, and the same hole beside them."""

    @staticmethod
    def _gap(*delivered):
        return pl.promise_gap([{"promise": str(i), "backed_by_structure": False, "delivered_fraction": d, "outlet": "x"}
                               for i, d in enumerate(delivered)])

    def test_rejected_value_is_whole_and_keeps_its_type(self):
        for bad in (1.5, "a" * 51, 10 ** 400, [1, 2], True):
            r = self._gap(bad)
            self.assertEqual((type(r["rejected"][0]["value"]), r["rejected"][0]["value"]), (type(bad), bad))
            self.assertIn(repr(bad), r["void"][0])
        big = self._gap(10 ** 5000)  # past Python's print limit: text, but every digit is there
        self.assertEqual(int(big["rejected"][0]["value"], 16), 10 ** 5000)

    def test_a_gap_that_is_there_never_reads_zero(self):
        for d, gap in ((0.9995, 0.0005), (0.9985, 0.0015), (0.99999, 0.00001), (1, 0.0)):
            r = self._gap(d)
            self.assertEqual((r["gap_units"], r["gap_units_is"]), (gap, "complete"), d)
        self.assertEqual((self._gap(0.9991, None)["gap_units"], self._gap(1, None)["gap_units"]), (0.0009, 0.0))

    def test_other_small_results_do_not_read_zero(self):
        import coupling_checks as cc
        import scene_scan as ss
        self.assertEqual(sm.time_constant(1, 1.001)["verdict"], "SLACK 0.001 years")
        self.assertEqual(cc.capacity(1000, 0.4, None)["fraction"], 0.0004)
        self.assertEqual((cc.capacity(1000, 0, None)["fraction"], cc.capacity(800, 100, None)["fraction"]), (0.0, 0.125))
        line = ss.mandate_overlay([{"variable": "v", "rate": 1000, "current": 0}], [{"id": "R", "variable": "v", "limit": 1}])
        self.assertIn("in about 0.001 ", line[0]["line"])

    def test_interval_is_a_usable_number_or_void(self):
        import coupling_checks as cc
        from datetime import date
        day = lambda i: cc.label_revision("x", date(2026, 1, 1), date(2025, 1, 1), i, date(2026, 1, 2))["flags"]
        for bad in (True, float("nan"), 10 ** 400, "30", -5, [30]):
            self.assertTrue(day(bad)[0].startswith("VOID: interval_days"), bad)
        self.assertEqual((day(30), day(0)), (["CURRENT"], ["OUT_OF_INTERVAL: past its recheck interval"]))

    def test_a_level_is_a_number_on_the_ladder(self):
        for bad in ({"level": True}, {"level": []}, {"level": 10 ** 400}, {"level": 0}, {"cost": []}, {"cost": True}):
            r = sm.rank_moves([{"move": "m", "level": 5, "cost": "low", **bad}])
            self.assertEqual((r["ranked"], r["void"]), ([], ["m"]), bad)

    def test_probability_and_dates_through_the_combinator(self):
        for bad in (True, "0.5", float("nan"), 10 ** 400, 1.5):
            with self.assertRaises(ValueError):
                tr.branch("p", probability=bad)
        r = cb.run({"label_revision": {"label": "x", "label_revised": "soon"}})
        self.assertEqual(r["results"]["label_revision"]["flags"], ["VOID: label_revised is not a date: 'soon'"])


if __name__ == "__main__":
    unittest.main()
