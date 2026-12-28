"""Known-answer tests for oral_record, conditions_physics, stacked_work and record_gap. stdlib unittest.
written by: Claude (claude-opus-5-5) · oral-record tools tests · 2026-12-19 · co-authored, CC0
run: cd tools/dispatchtools && python3 -m unittest test_oral_tools
"""
import contextlib
import io
import json
import os
import unittest

import conditions_physics as cp
import oral_record as orc
import record_gap as rg
import stacked_work as sw

HERE = os.path.dirname(os.path.abspath(__file__))
CASES = os.path.join(HERE, "cases", "oral")


def _case(name):
    with open(os.path.join(CASES, name), encoding="utf-8") as f:
        return json.load(f)


def _quiet(fn, *a):
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        return fn(*a)


class OralRecord(unittest.TestCase):
    def setUp(self):
        self.accs = _case("coyote_1833.json")["accounts"]

    def test_worked_cases_match_expect(self):
        for a in self.accs:
            self.assertEqual(orc.decode(a)["verdict"], a["expect"], a["account_id"])

    def test_1833_readings_and_drivers(self):
        r = orc.decode(self.accs[0])
        st = {x["id"]: x["status"] for x in r["readings"]}
        self.assertEqual(st, {"R1": "AVOIDANCE_BROKEN", "R2": "SHIFT", "R3": "AVOIDANCE_BROKEN", "R4": "SHIFT"})
        classes = [d["class"] for d in r["drivers"]]
        for c in ("GUILD_ENTRY", "PREY_RESPONSE", "CASCADE", "TIME_ANCHOR"):
            self.assertIn(c, classes)
        self.assertNotIn("DISPLACEMENT", classes)  # only the coyote shifted range

    def test_warning_and_leading_readings(self):
        w = orc.decode(self.accs[0])["warnings"][0]
        self.assertEqual(w["status"], "WARNING")
        self.assertEqual(w["leading_readings"], ["R1", "R2"])

    def test_retelling_drops_readings(self):
        rt = orc.decode(self.accs[0])["retellings"][0]
        self.assertEqual(rt["dropped"], ["R1", "R3", "R4"])
        self.assertFalse(rt["consequence_kept"])

    def test_no_baseline_is_void_never_myth(self):
        r = orc.decode(self.accs[1])
        self.assertEqual(r["verdict"], "VOID_NO_BASELINE")
        self.assertIn("LABEL_ON_UNREAD:myth", r["flags"])
        self.assertIn("VOID, not 'myth'", orc.render(r))

    def test_partial_when_one_agent_lacks_baseline(self):
        acc = dict(self.accs[0])
        acc["baselines"] = {k: v for k, v in acc["baselines"].items() if k != "deer"}
        r = orc.decode(acc)
        self.assertEqual(r["verdict"], "PARTIAL")
        self.assertEqual(r["warnings"][0]["status"], "WARNING_UNREAD")

    def test_no_deviation_and_displacement(self):
        base = {"tag": "T", "source": "s", "range": ["a"]}
        acc = {"baselines": {"x": base, "y": base},
               "readings": [{"id": "1", "agent": "x", "axis": "range", "value": "a"}]}
        self.assertEqual(orc.decode(acc)["verdict"], "NO_DEVIATION")
        acc["readings"] = [{"id": "1", "agent": "x", "axis": "range", "value": "b"},
                           {"id": "2", "agent": "y", "axis": "range", "value": "c"}]
        self.assertIn("DISPLACEMENT", [d["class"] for d in orc.decode(acc)["drivers"]])

    def test_cli_exit(self):
        self.assertEqual(_quiet(orc.main, [os.path.join(CASES, "coyote_1833.json")]), 3)


class ConditionsPhysics(unittest.TestCase):
    def setUp(self):
        self.rec = _case("winter_nomads.json")["claims"][0]

    def test_winter_nomads(self):
        r = cp.check(self.rec)
        self.assertEqual(r["verdict"], self.rec["expect"])
        self.assertIn("CONFIDENT_FAILS", r["flags"])
        self.assertEqual(r["alternatives_that_close"], ["H2"])
        h1 = r["hypotheses"][0]
        self.assertEqual(h1["conditions"][0]["status"], "SHIFTED")
        self.assertEqual({c["id"]: c["status"] for c in h1["checks"]}, {"P1": "FAILS", "P3": "VOID"})

    def _simple(self, **kw):
        h = {"id": "H", "is_claim": True, "inputs": {"a": 5, "b": 3},
             "checks": [{"id": "P", "have": "a", "need": "b"}]}
        h.update(kw)
        return {"claim": "x", "hypotheses": [h]}

    def test_closes_and_void_input_is_incomplete(self):
        self.assertEqual(cp.check(self._simple())["verdict"], "CLOSES")
        r = cp.check(self._simple(inputs={"a": "VOID", "b": 3}))
        self.assertEqual(r["verdict"], "INCOMPLETE")

    def test_input_from_now_is_baseline_shifted(self):
        r = cp.check(self._simple(inputs={"a": {"value": 5, "era": "now"}, "b": 3}))
        self.assertEqual(r["verdict"], "BASELINE_SHIFTED")
        self.assertIn("BASELINE_FROM_NOW:H.a", r["flags"])

    def test_story_only(self):
        r = cp.check(self._simple(checks=[]))
        self.assertEqual(r["verdict"], "STORY_ONLY")
        self.assertIn("CONFIDENT_FAILS", r["flags"])

    def test_osteological_paradox(self):
        rec = dict(self._simple(), claim="high mortality rate among children",
                   sources=[{"kind": "skeletal_sample"}])
        self.assertIn("OSTEOLOGICAL_PARADOX", cp.check(rec)["flags"])

    def test_calc_refuses_code(self):
        with self.assertRaises(ValueError):
            cp.calc("__import__('os')", {})
        self.assertEqual(cp.calc("min(a, 2) * 3", {"a": 4}), 6)


class StackedWork(unittest.TestCase):
    def setUp(self):
        self.cases = _case("stacked_water_nuts.json")["cases"]

    def test_worked_cases_match_expect(self):
        for c in self.cases:
            self.assertEqual(sw.account(c)["verdict"], c["expect"], c["case_id"])

    def test_water_nuts_numbers(self):
        r = sw.account(self.cases[0])
        self.assertEqual(r["wall_hours"], 4.0)
        self.assertEqual(r["function_hours"], 21.0)
        self.assertEqual(r["stacking_ratio"], 5.25)
        self.assertEqual(r["unstacked"]["hours"], 10.0)
        self.assertEqual(r["single_ledger"]["invisible"],
                         ["carrying_tradition", "childcare", "mentoring", "social_ties", "teaching_children"])
        self.assertIn("DISPLACED_NOT_ZERO:water", r["flags"])
        self.assertIn("SINGLE_LEDGER_UNDERCOUNT", r["flags"])

    def test_money_and_incomplete(self):
        r = sw.account(self.cases[1])
        self.assertIn("MONEY_NODE:blocks.0.wage", r["flags"])
        self.assertEqual(r["unstacked"]["void"], ["childcare"])

    def test_uncovered_function(self):
        r = sw.account({"functions": {"a": "", "b": ""}, "blocks": [{"hours": 1, "functions": ["a"]}],
                        "unstacked": {"hours_per_function": {"a": 1, "b": 1}}})
        self.assertEqual(r["uncovered"], ["b"])


class RecordGap(unittest.TestCase):
    def setUp(self):
        self.gaps = _case("record_gaps.json")["gaps"]
        self.res = {r["gap_id"]: r for r in rg.check_all(self.gaps)}

    def test_worked_cases_match_expect(self):
        for g in self.gaps:
            self.assertEqual(self.res[g["gap_id"]]["verdict"], g["expect"], g["gap_id"])

    def test_ban_cause_and_absence_link(self):
        r = self.res["GAP-BAN"]
        self.assertEqual(r["causes"], ["BAN"])
        self.assertEqual({e["id"]: e["status"] for e in r["events"]}, {"E1": "AFTER_REMOVAL", "E2": "NOT_MATCHED"})
        self.assertEqual(r["absence"], "UNMEASURED_GAPS")
        self.assertIn("oral_traditions", r["absence_gaps"])
        self.assertTrue(any(f.startswith("LACK_WORDING") for f in r["flags"]))

    def test_circular_blank(self):
        self.assertIn("CIRCULAR_BLANK:GAP-BAN", self.res["GAP-CITE"]["flags"])

    def test_records_before_removal(self):
        g = {"gap_id": "X", "claim": "x", "group": "g", "topic": "t", "records": {"window": [1800, 1850]},
             "removal_events": [{"id": "E", "class": "BAN", "years": [1883, 1978], "groups": "all",
                                 "topics": "all", "tag": "T", "source": "s"}]}
        r = rg.check_gap(g)
        self.assertEqual(r["events"][0]["status"], "BEFORE")
        self.assertEqual(r["verdict"], "READ_WITH_LIMITS")

    def test_unknown_reach_is_incomplete(self):
        g = {"gap_id": "Y", "claim": "x", "group": "g", "topic": "t", "records": {"window": [1900, 1950]},
             "removal_events": [{"id": "E", "class": "EPIDEMIC", "years": [1900, 1910], "tag": "T", "source": "s"}]}
        r = rg.check_gap(g)
        self.assertEqual(r["events"][0]["status"], "VOID")
        self.assertEqual(r["verdict"], "INCOMPLETE")

    def test_cli_exit(self):
        self.assertEqual(_quiet(rg.main, [os.path.join(CASES, "record_gaps.json")]), 1)


if __name__ == "__main__":
    unittest.main()
