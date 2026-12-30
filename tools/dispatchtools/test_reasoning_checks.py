"""Known-answer tests for absence_check, baseline_drift, tool_sweep, reasoning_checks and the toolbox. stdlib unittest.
written by: Claude (claude-opus-5-5) · reasoning checks tests · 2026-12-19 · co-authored, CC0
run: cd tools/dispatchtools && python3 -m unittest test_reasoning_checks
2026-12-21: ReviewBreaks1008 adds one test per break B1-B9 from the Gemini review (PR 1008), Claude.
2026-12-30: ReviewBreaksGPT adds tests for the two breaks in GPT's review of PR 1019 (WO-REASONCHECK1 NOTE-1), Claude.
"""
import contextlib
import io
import json
import os
import tempfile
import unittest

import absence_check as ac
import baseline_drift as bd
import build_toolbox as bt
import reasoning_checks as rc
import tool_sweep as ts

HERE = os.path.dirname(os.path.abspath(__file__))
CASES = os.path.join(HERE, "cases", "reasoning")
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))


def _case(name):
    with open(os.path.join(CASES, name), encoding="utf-8") as f:
        return json.load(f)


def _quiet(fn, *a):
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        return fn(*a)


class Absence(unittest.TestCase):
    def test_worked_cases_match_expect(self):
        for c in _case("absence_specimen.json")["claims"]:
            self.assertEqual(ac.check_claim(c)["verdict"], c["expect"], c["claim_id"])

    def test_a1_names_gaps_and_cuts(self):
        r = ac.check_claim(_case("absence_specimen.json")["claims"][0])
        self.assertEqual(sorted(r["gaps_in_scope"]), ["mobile_workers", "rural_workers", "tail_case_operators"])
        self.assertIn("internet", r["groups"]["rural_workers"]["cut_by"])
        self.assertIn("carries_only", r["groups"]["rural_workers"]["cut_by"])
        self.assertEqual(r["absence_words"], ["no evidence", "rare"])
        self.assertIn("unmeasured in:", r["rewrite"])

    def test_unknown_channel_is_incomplete_never_clear(self):
        r = ac.check_claim({"claim": "x", "scope_groups": "general", "sources": [{"id": "S1", "kind": "rumour"}]})
        self.assertEqual(r["verdict"], "INCOMPLETE")
        self.assertIn("CHANNEL_VOID:S1", r["flags"])
        self.assertEqual(r["groups"]["oral_traditions"]["status"], "VOID")

    def test_no_sources_is_incomplete(self):
        self.assertEqual(ac.check_claim({"claim": "x", "scope_groups": "general"})["verdict"], "INCOMPLETE")

    def test_includes_overrides_cut(self):
        r = ac.check_claim({"claim": "x", "scope_groups": ["oral_traditions"],
                            "sources": [{"id": "S1", "kind": "peer_reviewed_paper", "includes": ["oral_traditions"]}]})
        self.assertEqual(r["groups"]["oral_traditions"]["status"], "MEASURED")
        self.assertEqual(r["verdict"], "CLEAR")

    def test_scope_void_lists_every_gap(self):
        r = ac.check_claim({"claim": "x", "sources": [{"id": "S1", "kind": "online_survey"}]})
        self.assertIn("SCOPE_VOID", r["flags"])
        self.assertEqual(r["verdict"], "UNMEASURED_GAPS")
        self.assertIn("offline", r["unmeasured_if_in_scope"])

    def test_gap_outside_scope_is_clear(self):
        r = ac.check_claim({"claim": "rare", "scope_groups": ["uncredentialed"],
                            "sources": [{"id": "S1", "kind": "online_survey"}]})
        self.assertEqual(r["verdict"], "CLEAR")

    def test_stated_channel_and_extensions(self):
        r = ac.check_claim({"claim": "x", "scope_groups": ["night_shift"],
                            "extra_groups": {"night_shift": "people at work when the survey line is open"},
                            "extra_requirements": {"daytime_call": {"excludes": ["night_shift"], "why": "calls by day"}},
                            "sources": [{"id": "S1", "channel": ["daytime_call", "made_up_req"]}]})
        self.assertEqual(r["verdict"], "UNMEASURED_GAPS")
        self.assertEqual(r["groups"]["night_shift"]["cut_by"], ["daytime_call"])
        self.assertIn("REQUIREMENT_UNKNOWN:made_up_req", r["flags"])

    def test_one_open_channel_makes_reachable(self):
        r = ac.check_claim({"claim": "x", "scope_groups": ["oral_traditions"],
                            "sources": [{"id": "S1", "kind": "peer_reviewed_paper"},
                                        {"id": "S2", "kind": "oral_account"}]})
        self.assertEqual(r["groups"]["oral_traditions"], {"status": "REACHABLE", "by": ["S2"]})

    def test_exit_code_finding_outranks_incomplete(self):
        self.assertEqual(ac.exit_code([{"verdict": "INCOMPLETE"}, {"verdict": "UNMEASURED_GAPS"}]), 1)
        self.assertEqual(ac.exit_code([{"verdict": "INCOMPLETE"}, {"verdict": "CLEAR"}]), 3)
        self.assertEqual(_quiet(ac.main, [os.path.join(CASES, "absence_specimen.json")]), 1)


class Drift(unittest.TestCase):
    def setUp(self):
        self.case = _case("drift_2020_road.json")

    def test_2020_road_case(self):
        obs = self.case["observation"]
        for c in self.case["claims"]:
            self.assertEqual(bd.check(c, obs)["verdict"], c["expect"], c["claim_id"])
        d2 = bd.check(self.case["claims"][1], obs)
        self.assertIn("NEW_VARIABLE:pedestrians_on_freeway_or_overpass", d2["flags"])
        self.assertIn("CONDITIONS_MISSING", d2["flags"])

    def test_range_open_ends(self):
        c = {"claim": "x", "as_of": "2025-01", "conditions": [{"var": "t", "range": [None, 20]}]}
        self.assertEqual(bd.check(c, {"readings": [{"var": "t", "value": -30, "tag": "OBSERVED",
                                                     "source": "dash"}]})["verdict"], "HOLDS")
        self.assertEqual(bd.check(c, {"readings": [{"var": "t", "value": 25, "tag": "OBSERVED",
                                                     "source": "dash"}]})["verdict"], "DRIFTED")

    def test_unread_is_partial_and_stale(self):
        c = {"claim": "x", "as_of": "2024-01-01", "recheck_days": 30,
             "conditions": [{"var": "a", "state": "on"}, {"var": "b", "state": "on"}]}
        r = bd.check(c, {"as_of": "2024-06-01", "readings": [{"var": "a", "value": "ON", "tag": "OBSERVED",
                                                               "source": "s"}]})
        self.assertEqual(r["verdict"], "PARTIAL")
        self.assertIn("STALE_UNREAD", r["flags"])
        self.assertEqual([x["status"] for x in r["conditions"]], ["HOLDS", "UNREAD"])

    def test_unanchored(self):
        r = bd.check({"claim": "x"}, {"readings": []})
        self.assertEqual(r["verdict"], "UNANCHORED")
        self.assertIn("AS_OF_VOID", r["flags"])

    def test_place_shift_and_untagged_reading(self):
        c = {"claim": "x", "where": "airport station", "conditions": [{"var": "t", "range": [0, 10]}]}
        r = bd.check(c, {"where": "cold pocket", "readings": [{"var": "t", "value": 5}]})
        self.assertIn("PLACE_SHIFT", r["flags"])
        self.assertIn("READING_UNTAGGED:t", r["flags"])
        self.assertIn("READING_NO_SOURCE:t", r["flags"])

    def test_allowed_state_list_and_non_number(self):
        c = {"claim": "x", "conditions": [{"var": "road", "state": ["dry", "wet"]}, {"var": "t", "range": [0, 1]}]}
        r = bd.check(c, {"readings": [{"var": "road", "value": "Wet", "tag": "OBSERVED", "source": "s"},
                                      {"var": "t", "value": "cold", "tag": "OBSERVED", "source": "s"}]})
        self.assertEqual([x["status"] for x in r["conditions"]], ["HOLDS", "SHIFTED"])

    def test_scan_ledger_cli(self):
        d = tempfile.mkdtemp()
        led = os.path.join(d, "claims.jsonl")
        with open(led, "w") as f:
            f.write("# ledger\n")
            for c in self.case["claims"]:
                f.write(json.dumps(c) + "\n")
        obs = os.path.join(d, "obs.json")
        with open(obs, "w") as f:
            json.dump(self.case["observation"], f)
        self.assertEqual(_quiet(bd.main, ["scan", led, obs]), 1)
        self.assertEqual(_quiet(bd.main, ["check", os.path.join(CASES, "drift_2020_road.json"),
                                          os.path.join(CASES, "drift_2020_road.json")]), 1)


class Sweep(unittest.TestCase):
    def setUp(self):
        self.box = ts.load_toolbox()
        self.task = _case("sweep_specimen.json")

    def test_specimen_flags_and_controls(self):
        sw = ts.sweep(self.task, self.box)
        self.assertEqual(sorted(sw["flags"]), ["FIT_CONTRADICTS_CARD:precheck", "REASON_VOID:absence_check",
                                               "REASON_VOID:source_swap"])
        self.assertEqual(sw["controls"][0]["tool"], "precheck")
        self.assertEqual(sw["controls"][0]["kind"], "NEAR")
        self.assertEqual(sw["controls"][1]["kind"], "FAR")
        self.assertEqual(sw["controls"][1]["result"], "VOID")
        self.assertNotIn("tool_sweep", [s["tool"] for s in sw["skipped"]])
        fca = [s for s in sw["skipped"] if s["tool"] == "fix_claim_audit"][0]
        self.assertFalse(fca["weight_shaped"])
        self.assertNotIn("fix_claim_audit", [c["tool"] for c in sw["controls"]])

    def test_deterministic(self):
        a = ts.sweep(self.task, self.box)["controls"]
        b = ts.sweep(self.task, self.box)["controls"]
        self.assertEqual(a, b)

    def test_named_condition_task_lacks_is_a_reason(self):
        sw = ts.sweep(self.task, self.box)
        dc = [s for s in sw["skipped"] if s["tool"] == "date_candidate"][0]
        self.assertFalse(dc["weight_shaped"])
        self.assertEqual(dc["notes"], [])

    def test_far_control_rotates(self):
        first = ts.sweep(self.task, self.box)
        far1 = first["controls"][1]["tool"]
        second = ts.sweep(self.task, self.box, [first])
        self.assertNotEqual(second["controls"][1]["tool"], far1)

    def test_unknowns_flagged(self):
        sw = ts.sweep({"task_id": "T", "conditions": ["not_a_tag"], "picked": ["nope"],
                       "skipped_reasons": {"ghost": {"reason": "COST"}, "echo_check": {"reason": "BOGUS"}}}, self.box)
        for f in ("CONDITION_UNKNOWN:not_a_tag", "PICKED_NOT_IN_TOOLBOX:nope", "REASON_FOR_UNKNOWN_TOOL:ghost",
                  "REASON_CODE_UNKNOWN:echo_check=BOGUS"):
            self.assertIn(f, sw["flags"])

    def test_fit_unnamed_is_weight_shaped(self):
        sw = ts.sweep({"task_id": "T", "conditions": ["chain_with_gap"], "picked": [],
                       "skipped_reasons": {"missing_wand": {"reason": "DOES_NOT_FIT"}}}, self.box)
        mw = [s for s in sw["skipped"] if s["tool"] == "missing_wand"][0]
        self.assertIn("FIT_UNNAMED", mw["notes"])
        self.assertTrue(mw["weight_shaped"])

    def test_report_flags_suspect_skip(self):
        events = []
        for i in range(3):
            task = {"task_id": f"T{i}", "conditions": ["chain_with_gap"], "picked": ["open_items"],
                    "skipped_reasons": {"missing_wand": {"reason": "UNUSUAL"}}}
            sw = ts.sweep(task, self.box, events, 1)
            events.append(sw)
            self.assertEqual(sw["controls"][0]["tool"], "missing_wand")
        events.append(ts.outcome_event("T0", "missing_wand", "CHANGED_RESULT", "found the gap", "test"))
        events.append(ts.outcome_event("T1", "missing_wand", "NO_CHANGE", by="test"))
        events.append(ts.outcome_event("T1", "missing_wand", "ADDED_INFO", by="test"))  # latest wins
        rep = ts.report(events, self.box)
        m = rep["tools"]["missing_wand"]
        self.assertEqual((m["skipped"], m["weight_skips"], m["controls"], m["mattered"], m["open"]), (3, 3, 3, 2, 1))
        self.assertEqual(m["mattered_under"], {"chain_with_gap": 2})
        for f in ("WEIGHT_SHAPED_SKIPS:missing_wand", "SKIPPED_BUT_MATTERED:missing_wand",
                  "SKIP_REASON_SUSPECT:missing_wand"):
            self.assertIn(f, rep["flags"])
        self.assertIn("echo_check", rep["never_controlled"])

    def test_outcome_result_checked(self):
        with self.assertRaises(ValueError):
            ts.outcome_event("T", "x", "MAYBE")

    def test_cli_log_roundtrip(self):
        d = tempfile.mkdtemp()
        log = os.path.join(d, "sweep.jsonl")
        self.assertEqual(_quiet(ts.main, ["sweep", os.path.join(CASES, "sweep_specimen.json"), "--log", log]), 1)
        self.assertEqual(_quiet(ts.main, ["outcome", log, "--task", "SPEC-SWEEP-1", "--tool", "precheck",
                                          "--result", "ADDED_INFO"]), 0)
        self.assertEqual(_quiet(ts.main, ["report", log]), 0)
        rep = ts.report(ts.load_log(log))
        self.assertEqual(rep["tools"]["precheck"]["mattered"], 1)


class ReviewBreaks1008(unittest.TestCase):
    """B1-B9 from the WO-REASONCHECK1 Gemini review (PR 1008), each with the reviewer's own input.
    Claude, 2026-12-21."""

    def setUp(self):
        self.box = ts.load_toolbox()

    def _skip(self, sw, tool):
        return [s for s in sw["skipped"] if s["tool"] == tool][0]

    def test_b1_unknown_requirement_never_clear(self):
        r = ac.check_claim({"claim": "There is no evidence of failure.", "scope_groups": ["rural_workers"],
                            "sources": [{"id": "S1", "channel": ["paywall_only"]}]})
        self.assertEqual(r["verdict"], "INCOMPLETE")
        self.assertEqual(r["groups"]["rural_workers"]["status"], "VOID")
        self.assertIn("REQUIREMENT_UNKNOWN:paywall_only", r["flags"])
        self.assertEqual(ac.exit_code([r]), 3)
        # an open channel elsewhere still places the group; the unknown requirement stays flagged
        r2 = ac.check_claim({"claim": "x", "scope_groups": ["rural_workers"],
                             "sources": [{"id": "S1", "kind": "oral_account"},
                                         {"id": "S2", "channel": ["paywall_only"]}]})
        self.assertEqual(r2["verdict"], "CLEAR")
        self.assertIn("REQUIREMENT_UNKNOWN:paywall_only", r2["flags"])

    def test_b2_unknown_scope_group_never_clear(self):
        r = ac.check_claim({"claim": "x", "scope_groups": ["nonexistent_group"],
                            "sources": [{"id": "S1", "kind": "oral_account"}]})
        self.assertEqual(r["verdict"], "INCOMPLETE")
        self.assertIn("SCOPE_GROUP_UNKNOWN:nonexistent_group", r["flags"])

    def test_b3_includes_cannot_override_carries_only(self):
        r = ac.check_claim({"claim": "x", "scope_groups": ["rural_workers"],
                            "sources": [{"id": "S1", "kind": "vendor_spec", "includes": ["rural_workers"]}]})
        self.assertEqual(r["groups"]["rural_workers"]["status"], "UNMEASURED")
        self.assertEqual(r["verdict"], "UNMEASURED_GAPS")
        self.assertIn("INCLUDES_CONTRADICTS_CARRIES_ONLY:S1:rural_workers", r["flags"])
        r2 = ac.check_claim({"claim": "x", "scope_groups": "general",
                             "sources": [{"id": "S1", "kind": "oral_account", "includes": ["typo_group"]}]})
        self.assertIn("INCLUDES_GROUP_UNKNOWN:S1:typo_group", r2["flags"])

    def test_b4_more_absence_wording(self):
        r = ac.check_claim({"claim": "Little evidence and zero reports exist; the issue is virtually absent.",
                            "scope_groups": "general", "sources": [{"id": "S1", "kind": "peer_reviewed_paper"}]})
        self.assertEqual(r["verdict"], "NEGATIVE_ON_UNMEASURED")
        self.assertEqual(r["absence_words"], ["little evidence", "virtually absent", "zero reports"])

    def test_b5_place_shift_is_not_holds(self):
        c = {"claim": "x", "as_of": "2024", "where": "Iowa flat highway",
             "conditions": [{"var": "temp_F", "range": [0, 90]}]}
        rd = [{"var": "temp_F", "value": 40, "tag": "OBSERVED", "source": "dash"}]
        r = bd.check(c, {"where": "Colorado steep pass", "readings": rd})
        self.assertEqual(r["verdict"], "DRIFTED")
        self.assertIn("PLACE_SHIFT", r["flags"])
        r2 = bd.check(c, {"readings": rd})
        self.assertEqual(r2["verdict"], "PARTIAL")
        self.assertIn("PLACE_UNREAD", r2["flags"])
        self.assertEqual(bd.check(c, {"where": "iowa flat highway ", "readings": rd})["verdict"], "HOLDS")

    def test_b6_duplicate_readings_all_compared(self):
        c = {"claim": "x", "as_of": "2024", "conditions": [{"var": "temp_F", "range": [32, 100]}]}
        r = bd.check(c, {"readings": [{"var": "temp_F", "value": 40, "source": "morning", "tag": "OBSERVED"},
                                      {"var": "temp_F", "value": -10, "source": "night", "tag": "OBSERVED"}]})
        self.assertEqual(r["verdict"], "DRIFTED")
        self.assertEqual(r["conditions"][0]["source"], "night")
        self.assertIn("READING_DUPLICATE:temp_F", r["flags"])

    def test_b7_bool_nan_and_missing_value(self):
        c = {"claim": "x", "as_of": "2024", "conditions": [{"var": "w", "range": [0, 15]}]}
        for v in (True, False, float("nan"), "nan"):
            r = bd.check(c, {"readings": [{"var": "w", "value": v, "tag": "OBSERVED", "source": "s"}]})
            self.assertEqual(r["conditions"][0]["status"], "SHIFTED", repr(v))
        c2 = {"claim": "x", "as_of": "2024", "conditions": [{"var": "ice", "state": "none"}]}
        r = bd.check(c2, {"readings": [{"var": "ice", "value": None, "tag": "OBSERVED", "source": "s"}]})
        self.assertEqual(r["verdict"], "PARTIAL")
        self.assertIn("READING_NO_VALUE:ice", r["flags"])

    def test_b8_bogus_fit_condition_is_weight_and_fails(self):
        sw = ts.sweep({"task_id": "B8", "conditions": ["claim_from_literature", "population_claim"], "picked": [],
                       "skipped_reasons": {"absence_check": {"reason": "DOES_NOT_FIT",
                                                             "condition": "bogus_nonexistent_cond"}}}, self.box)
        s = self._skip(sw, "absence_check")
        self.assertTrue(s["weight_shaped"])
        self.assertIn("FIT_CONDITION_UNKNOWN", s["notes"])
        self.assertNotIn("CARD_FITS_TASK", s["notes"])
        self.assertIn("FIT_CONDITION_UNKNOWN:absence_check", sw["flags"])
        # a real condition that is neither this task's nor on the tool's card is no reason either
        sw2 = ts.sweep({"task_id": "B8b", "conditions": ["claim_from_literature"], "picked": [],
                        "skipped_reasons": {"absence_check": {"reason": "DOES_NOT_FIT", "condition": "date_unknown"}}},
                       self.box)
        self.assertIn("FIT_CONDITION_IRRELEVANT:absence_check", sw2["flags"])
        d = tempfile.mkdtemp()
        task = os.path.join(d, "t.json")
        with open(task, "w") as f:
            json.dump({"task_id": "B8", "conditions": ["claim_from_literature"], "picked": [],
                       "skipped_reasons": {"absence_check": {"reason": "DOES_NOT_FIT", "condition": "nope"}}}, f)
        self.assertEqual(_quiet(ts.main, ["sweep", task]), 1)

    def test_b9_not_available_built_stays_a_control(self):
        sw = ts.sweep({"task_id": "B9", "conditions": ["old_record"], "picked": [],
                       "skipped_reasons": {"baseline_drift": {"reason": "NOT_AVAILABLE",
                                                              "detail": "just claiming unavailable"}}}, self.box)
        s = self._skip(sw, "baseline_drift")
        self.assertIn("UNAVAILABLE_BUT_BUILT", s["notes"])
        self.assertIn("UNAVAILABLE_BUT_BUILT:baseline_drift", sw["flags"])
        self.assertEqual(sw["controls"][0]["tool"], "baseline_drift")
        sw2 = ts.sweep({"task_id": "B9b", "conditions": ["old_record"], "picked": [],
                        "skipped_reasons": {"baseline_drift": {"reason": "NOT_AVAILABLE"}}}, self.box)
        self.assertTrue(self._skip(sw2, "baseline_drift")["weight_shaped"])
        # a draft-PR tool can still be honestly not available
        sw3 = ts.sweep(_case("sweep_specimen.json"), self.box)
        self.assertNotIn("fix_claim_audit", [c["tool"] for c in sw3["controls"]])

    def test_combined_step_counts_new_fail_flags(self):
        out = rc.run({"run_id": "R", "task": {"task_id": "T", "conditions": ["claim_from_literature"], "picked": [],
                                              "skipped_reasons": {"absence_check": {"reason": "DOES_NOT_FIT",
                                                                                    "condition": "nope"}}}})
        self.assertEqual(out["status"], "FINDINGS")


class ReviewBreaksGPT(unittest.TestCase):
    """GPT's REVIEW_FAIL on PR 1019 at 8bea083e: break 1 (plain absence wording missed), break 2 (infinity HOLDS)"""

    def _verdict(self, claim):
        return ac.check_claim({"claim": claim, "scope_groups": ["offline"],
                               "sources": [{"id": "s", "kind": "online_survey"}]})["verdict"]

    def test_g1_plain_absence_wording(self):
        for claim in ("None failed", "The failure count was zero", "Failures were never seen",
                      "No evidence of failure", "None of the units failed", "Zero failures were recorded",
                      "There were no injuries", "The count is 0", "It has never happened", "0 deaths",
                      "Deaths remained at zero", "No one was hurt"):
            self.assertEqual(self._verdict(claim), "NEGATIVE_ON_UNMEASURED", claim)

    def test_g1_controls_that_are_not_absence(self):
        for claim in ("The failure count was not zero", "The count wasn't zero", "Failures were seen in 12 units",
                      "The rate was 0.4 per year", "It was zero degrees at the dock", "10 failures were recorded",
                      "5.0 failures a year", "Failures are not rare", "Breakage is not uncommon",
                      "Nonetheless two failed", "The non-zero count held", "It was held at 0 C", "Non-zero cases were seen",
                      "None other than the maker said so"):
            self.assertEqual(self._verdict(claim), "UNMEASURED_GAPS", claim)

    def _drift(self, value, rng=(0, None)):
        return bd.check({"claim_id": "c", "as_of": "2025", "conditions": [{"var": "T", "range": list(rng)}]},
                        {"as_of": "2026", "readings": [{"var": "T", "value": value, "tag": "OBSERVED", "source": "x"}]})

    def test_g2_infinite_reading_never_holds(self):
        for v in ("1e999", "inf", "-inf", "Infinity", float("inf"), json.loads("1e999"), 10 ** 400):
            for rng in ((0, None), (None, 0), (None, None)):
                res = self._drift(v, rng)
                self.assertEqual(res["verdict"], "DRIFTED", (str(v)[:12], rng))
                self.assertIn("READING_INVALID:T", res["flags"])

    def test_g2_invalid_is_told_apart_from_out_of_range(self):
        out = self._drift(-5)
        self.assertEqual(out["verdict"], "DRIFTED")
        self.assertNotIn("READING_INVALID:T", out["flags"])
        self.assertIn("outside", out["conditions"][0]["note"])
        for v in (0, "0", 1e308, "12.5"):
            self.assertEqual(self._drift(v)["verdict"], "HOLDS", v)

    def test_g2_unreadable_bound_never_holds(self):
        for rng in ((float("nan"), None), (0, float("nan")), ("low", None), (0, float("inf"))):
            res = self._drift(5, rng)
            self.assertEqual(res["verdict"], "PARTIAL", rng)
            self.assertIn("RANGE_INVALID:T", res["flags"])


class Toolbox(unittest.TestCase):
    def test_json_matches_builder(self):
        self.assertEqual(ts.load_toolbox(), json.loads(json.dumps(bt.build())))

    def test_fits_in_vocabulary_and_ids_unique(self):
        box = ts.load_toolbox()
        ids = [t["id"] for t in box["tools"]]
        self.assertEqual(len(ids), len(set(ids)))
        for t in box["tools"]:
            for f in t["fits"]:
                self.assertIn(f, box["conditions"])

    def test_built_tools_exist_on_disk(self):
        for t in ts.load_toolbox()["tools"]:
            if t["status"] in ("BUILT", "SELF"):
                self.assertTrue(os.path.exists(os.path.join(REPO, t["where"])), t["where"])


class Combined(unittest.TestCase):
    def _rec(self):
        ab = _case("absence_specimen.json")["claims"][0]
        dr = _case("drift_2020_road.json")
        claim = dict(ab, as_of="2019", conditions=dr["claims"][0]["conditions"])
        return {"run_id": "R1", "order": "WO-TEST", "claims": [claim], "observation": dr["observation"],
                "task": _case("sweep_specimen.json")}

    def test_all_three_run(self):
        res = rc.run(self._rec())
        self.assertEqual(res["status"], "FINDINGS")
        self.assertEqual(res["absence"][0]["verdict"], "NEGATIVE_ON_UNMEASURED")
        self.assertEqual(res["drift"][0]["verdict"], "DRIFTED")
        self.assertEqual(len(res["sweep"]["controls"]), 2)
        self.assertIn("REASONING CHECKS R1", rc.render(res))

    def test_missing_part_is_void_not_passed(self):
        rec = {"run_id": "R2", "claims": [_case("absence_specimen.json")["claims"][1]]}
        res = rc.run(rec)
        self.assertEqual(res["void_parts"], ["observation", "task"])
        self.assertEqual(res["status"], "INCOMPLETE")

    def test_clear(self):
        claim = dict(_case("absence_specimen.json")["claims"][1], as_of="2025",
                     conditions=[{"var": "t", "range": [-40, 10]}])
        task = {"task_id": "R3", "conditions": ["route_or_road"], "picked": ["road_hazard", "pulloffs"]}
        res = rc.run({"run_id": "R3", "claims": [claim], "task": task,
                      "observation": {"readings": [{"var": "t", "value": -20, "tag": "OBSERVED", "source": "s"}]}})
        self.assertEqual(res["status"], "CLEAR")

    def test_run_example_file(self):
        with open(os.path.join(CASES, "run_example.json"), encoding="utf-8") as f:
            res = rc.run(json.load(f))
        self.assertEqual(res["status"], "FINDINGS")
        self.assertEqual(res["drift"][0]["verdict"], "DRIFTED")
        self.assertIn("PLACE_SHIFT", res["drift"][0]["flags"])

    def test_cli_and_log(self):
        d = tempfile.mkdtemp()
        p = os.path.join(d, "run.json")
        with open(p, "w") as f:
            json.dump(self._rec(), f)
        log = os.path.join(d, "l.jsonl")
        self.assertEqual(_quiet(rc.main, [p, "--log", log]), 1)
        self.assertEqual(len(ts.load_log(log)), 1)


if __name__ == "__main__":
    unittest.main()
