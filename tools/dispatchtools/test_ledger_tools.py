"""Known-answer tests for two_sided_ledger and tail_loss. stdlib unittest.
written by: Claude (Anthropic) · two-sided ledger and tail-loss tests · 2026-12-20 · co-authored, CC0
run: cd tools/dispatchtools && python3 -m unittest test_ledger_tools
"""
import contextlib
import copy
import io
import json
import os
import unittest

import tail_loss as tl
import two_sided_ledger as tsl

HERE = os.path.dirname(os.path.abspath(__file__))
LEDGER = os.path.join(HERE, "cases", "ledger", "mandate_cases.json")
TAIL = os.path.join(HERE, "cases", "tailloss", "pipelines.json")


def _load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _quiet(fn, *a):
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        return fn(*a)


def _clean():
    return {"case_id": "X", "kind": "efficiency", "claim": "c",
            "uncounted": {"displaced": [{"id": "D1", "to": "dump", "recoverable": True}], "free_infra": [],
                          "backups_removed": [], "standards": [], "insurance": [], "cost_counting": []}}


class Ledger(unittest.TestCase):
    def setUp(self):
        self.cases = {c["case_id"]: c for c in _load(LEDGER)["cases"]}

    def test_worked_cases_match_expect(self):
        for cid, c in self.cases.items():
            self.assertEqual(tsl.check(c)["verdict"], c["expect"], cid)

    def test_woodstove_guarantor_redundancy_two_standards(self):
        r = tsl.check(self.cases["WOODSTOVE-GRID"])
        b = r["uncounted"]["backups_removed"][0]
        for f in ("GUARANTOR_VOID", "LIABILITY_VOID", "REPLACEMENT_OWED_BY_REMOVER", "SINGLE_POINT_OF_FAILURE",
                  "LIFE_SAFETY_STANDARD_REQUIRED", "BELOW_LIFE_SAFETY_STANDARD"):
            self.assertIn(f, b["flags"])
        self.assertEqual(b["risk_lands_on"], "household")
        self.assertIn("TWO_STANDARDS:S1/B1", r["flags"])
        self.assertIn("ONE_SIDED_SCORING:home heat", r["flags"])
        self.assertIn("COUNTED_NOT_PAID:C1", r["flags"])
        self.assertIn("COST_COUNT_VOID:C2", r["flags"])
        self.assertIn("REMOVES_UNCOUNTED:F1", r["flags"])

    def test_dock_heat_is_lost_not_moved(self):
        d = {x["id"]: x["fate"] for x in tsl.check(self.cases["HEATED-DOCK"])["uncounted"]["displaced"]}
        self.assertEqual(d, {"D1": "LOST", "D2": "MOVED", "D3": "FATE_VOID"})

    def test_lodge_prevention_is_unseen_not_zero(self):
        r = tsl.check(self.cases["RURAL-LODGE"])
        self.assertEqual(r["uncounted"]["free_infra"][0]["status"], "UNSEEN_VALUE")
        self.assertIn("ZERO_ON_UNSEEN:F1", r["flags"])
        self.assertIn("WHERE_VOID:D1", r["flags"])

    def test_fifo_removes_free_infra_and_knowledge(self):
        r = tsl.check(self.cases["FIFO-CREWS"])
        self.assertIn("REMOVES_UNCOUNTED:F1", r["flags"])
        self.assertIn("WHERE_VOID:D4", r["flags"])
        self.assertIn("LOST:D1", r["flags"])
        self.assertEqual(r["uncounted"]["backups_removed"][0]["risk_lands_on"], "host town and site")

    def test_two_sided_when_every_slot_read_and_clean(self):
        self.assertEqual(tsl.check(_clean())["verdict"], "TWO_SIDED")

    def test_missing_slot_is_not_searched_never_empty(self):
        c = _clean()
        del c["uncounted"]["insurance"]
        r = tsl.check(c)
        self.assertEqual(r["verdict"], "INCOMPLETE")
        self.assertEqual(r["slots"]["insurance"], "NOT_SEARCHED")

    def test_second_law_open_when_gain_shows_no_destination(self):
        c = _clean()
        c["uncounted"]["displaced"] = []
        r = tsl.check(c)
        self.assertIn("SECOND_LAW_OPEN", r["flags"])
        self.assertEqual(r["verdict"], "ONE_SIDED")

    def test_backup_with_guarantor_and_remover_paying(self):
        c = _clean()
        c["uncounted"]["backups_removed"] = [{"id": "B", "life_safety": True, "guarantor": "utility",
                                              "liability": "utility", "replacement_paid_by": "state program",
                                              "paths_left": 2}]
        b = tsl.check(c)["uncounted"]["backups_removed"][0]
        self.assertEqual(b["flags"], [])
        self.assertEqual(b["risk_lands_on"], "utility")

    def test_life_safety_standard_void(self):
        c = _clean()
        c["uncounted"]["backups_removed"] = [{"id": "B", "life_safety": True, "guarantor": "g", "liability": "l",
                                              "replacement_paid_by": "remover", "paths_left": 1}]
        self.assertIn("STANDARD_VOID", tsl.check(c)["uncounted"]["backups_removed"][0]["flags"])

    def test_render_and_cli_exit(self):
        txt = tsl.render(tsl.check(self.cases["WOODSTOVE-GRID"]))
        self.assertIn("risk lands on: household", txt)
        self.assertNotIn("None", txt)
        self.assertEqual(_quiet(tsl.main, [LEDGER]), 1)
        self.assertEqual(_quiet(tsl.main, ["/nonexistent.json"]), 2)


class TailLoss(unittest.TestCase):
    def setUp(self):
        self.p = {p["pipeline_id"]: p for p in _load(TAIL)["pipelines"]}

    def test_worked_cases_match_expect(self):
        for pid, p in self.p.items():
            self.assertEqual(tl.check(p)["verdict"], p["expect"], pid)

    def test_c4_dialect_measured_at_blocklist_still_void_elsewhere(self):
        g = tl.check(self.p["C4-BLOCKLIST"])["groups"]["dialect"]
        self.assertEqual(g["status"], "AT_RISK_UNMEASURED")
        self.assertTrue(g["stacked"])
        self.assertEqual(g["unmeasured_at"], ["P1", "P3"])
        self.assertEqual(g["rates"][0]["stage"], "P2")

    def test_c4_model_text_and_collapse(self):
        r = tl.check(self.p["C4-BLOCKLIST"])
        for f in ("MODEL_TEXT_FED_BACK", "PROVENANCE_UNMARKED", "TAIL_COLLAPSE_RISK"):
            self.assertIn(f, r["feedback"])

    def test_quality_filter_rural_and_low_income_are_derived(self):
        g = tl.check(self.p["GPT3-QUALITY"])["groups"]
        for k in ("rural", "low_income"):
            self.assertEqual(g[k]["status"], "AT_RISK_UNMEASURED")
            self.assertEqual(g[k]["stages"][0]["tag"], "DERIVED")

    def test_measured_survival_multiplies_worst_subgroup(self):
        p = copy.deepcopy(self.p["C4-BLOCKLIST"])
        p["stages"] = [p["stages"][1]]
        p["stages"][0]["drops_measured"]["minority"] = 0.1
        g = tl.check(p)["groups"]
        self.assertEqual(g["dialect"]["survival_measured"], 0.58)
        self.assertEqual(g["dialect"]["status"], "DROP_MEASURED")

    def test_unmeasured_coverage_is_void_not_zero(self):
        g = tl.check(self.p["GPT3-QUALITY"])["groups"]["rural"]
        self.assertEqual(g["coverage"], "COVERAGE_VOID")

    def test_measured_clean_reads_with_limits(self):
        r = tl.check(self.p["MEASURED-CLEAN"])
        self.assertEqual(r["verdict"], "READ_WITH_LIMITS")
        self.assertEqual(r["feedback"], [])

    def test_feedback_void_is_incomplete(self):
        p = {"pipeline_id": "F", "stages": [{"id": "S", "kind": "dedup"}]}
        r = tl.check(p)
        self.assertEqual(r["verdict"], "INCOMPLETE")
        self.assertIn("FEEDBACK_VOID", r["feedback"])

    def test_other_stage_without_groups_is_incomplete(self):
        p = {"pipeline_id": "O", "web_source": False, "stages": [{"id": "S", "kind": "other"}]}
        self.assertEqual(tl.check(p)["verdict"], "INCOMPLETE")
        p["stages"][0]["groups"] = ["oral"]
        self.assertEqual(tl.check(p)["groups"]["oral"]["status"], "AT_RISK_UNMEASURED")

    def test_text_description_read_into_stages(self):
        r = tl.check({"pipeline_id": "T", "description": "Common Crawl, fastText English only, bad words list, "
                                                       "then a perplexity filter"})
        self.assertEqual([s["kind"] for s in r["stages"]], ["blocklist", "language_id", "perplexity_filter"])
        self.assertIn("STAGES_FROM_TEXT", r["flags"])
        self.assertIn("MODEL_TEXT_FED_BACK", r["feedback"])

    def test_cli_exit(self):
        self.assertEqual(_quiet(tl.main, [TAIL]), 1)
        self.assertEqual(_quiet(tl.main, []), 2)
        self.assertEqual(_quiet(tl.main, ["--text", "dedup only, no web"]), 3)


if __name__ == "__main__":
    unittest.main()
