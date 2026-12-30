"""Tests for record_trace (TN29). stdlib unittest; run from this folder: python3 -m unittest test_tracetools
written by: Claude (claude-opus-5-5) · TN29 tests · 2026-12-14 · co-authored, CC0"""
import argparse
import copy
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest

import record_trace as rt

HERE = os.path.dirname(os.path.abspath(__file__))
FIXTURE = os.path.join(HERE, "examples", "cloquet_match_mill_case.json")
DIESEL = os.path.join(HERE, "examples", "midwest_diesel_2026_case.json")
WORKED = os.path.join(HERE, "..", "..", "projects", "field-notes", "cloquet-match-mill-worked-case.md")
TAG = r"(OBSERVED|DOCUMENTED|DERIVED|GAP|VOID)"

# the worked case's tags, node by node (projects/field-notes/cloquet-match-mill-worked-case.md, v0.1)
EXPECTED = {
    "0": ["DOCUMENTED"] * 5 + ["OBSERVED"],
    "1": ["OBSERVED", "DOCUMENTED", "GAP"],
    "2": ["OBSERVED", "OBSERVED", "DOCUMENTED", "GAP"],
    "3": ["DOCUMENTED", "GAP"],
    "4": ["OBSERVED", "DOCUMENTED", "DOCUMENTED"],
    "5": ["DOCUMENTED", "DOCUMENTED", "GAP"],
    "6": ["OBSERVED", "DOCUMENTED", "DERIVED", "GAP"],
    "7": ["OBSERVED", "GAP"],
    "8": ["OBSERVED", "DOCUMENTED", "GAP"],
}


def load():
    with open(FIXTURE, encoding="utf-8") as f:
        return json.load(f)


def worked_case_tags(path):
    """Tag sequence per node, read from the worked case's own code blocks."""
    with open(path, encoding="utf-8") as f:
        text = f.read()
    node0 = text.split("## Node 0", 1)[1].split("## The chain", 1)[0]
    tags = {"0": re.findall(r"^0[a-z]\s+" + TAG, node0, re.M)}
    chain = text.split("## The chain", 1)[1].split("## What the case shows", 1)[0]
    cur = None
    for line in chain.splitlines():
        m = re.match(r"^(\d+)\s+" + TAG + r"\s", line)
        if m:
            cur = m.group(1)
            tags[cur] = [m.group(2)]
            continue
        m = re.match(r"^\s+" + TAG + r"\s", line)
        if m and cur:
            tags[cur].append(m.group(1))
    return tags


class Cloquet(unittest.TestCase):
    def setUp(self):
        self.case = load()
        self.t = rt.trace(self.case)

    def test_fixture_checks_clean(self):
        self.assertEqual(rt.check(self.case), [])

    def test_1912_claim_corrected(self):
        dc = self.t["default_claim"]
        self.assertEqual(dc["verdict"], "CLAIM_EXCEEDS_STATUTE")
        self.assertEqual(dc["tag"], "DERIVED")
        self.assertEqual(dc["statute_entry"], "0a")
        said = {p["key"]: p["act_says"] for p in dc["per_item"]}
        self.assertEqual(said, {"wp-match-manufacture": "TAXED", "wp-substance": "NOT_PROHIBITED",
                                "wp-industrial-use": "NOT_PROHIBITED"})
        self.assertEqual(dc["records_against_claim"], ["0b", "0d"])
        st = [e for _, e in rt.entries(self.case) if e["id"] == "0a"][0]
        self.assertEqual(st["source_kind"], "primary_text")
        banned = {i["key"] for i in st["reading"]["banned"]}
        self.assertEqual(banned, {"wp-match-import", "wp-match-export"})

    def test_chain_tags_match_expected(self):
        got = {n["node"]: n["tags"] for n in self.t["nodes"]}
        self.assertEqual(got, EXPECTED)
        self.assertEqual(len([k for k in got if k != "0"]), 8)

    @unittest.skipUnless(os.path.exists(WORKED), "worked case not in this checkout")
    def test_chain_tags_match_the_worked_case_file(self):
        self.assertEqual(worked_case_tags(WORKED), EXPECTED)

    def test_no_node_disproved_and_open_slots_counted(self):
        for n in self.t["nodes"]:
            self.assertFalse(n["status"].startswith("CONTRADICTED"), n)
        self.assertEqual(self.t["open_slots"], 7)  # the 7 GAPs; none counted against the account
        self.assertEqual(self.t["account_status"], "CONSISTENT")

    def test_every_layer_present(self):
        self.assertEqual([L["layer"] for L in self.t["layers"]], list(rt.LAYER_IDS))
        self.assertTrue(all(L["slots"] for L in self.t["layers"]))

    def test_logistics(self):
        lg = self.t["logistics"]
        self.assertEqual(lg["nearest"]["place"], "Columbia, TN")
        self.assertTrue(1250 < lg["nearest"]["great_circle_km"] < 1400)
        erco = [r for r in lg["producers"] if r["name"] == "ERCO"][0]
        self.assertEqual(erco["great_circle_km"], "VOID")
        self.assertTrue(lg["road_distance"].startswith("VOID"))

    def test_observers_are_roles_not_names(self):
        allowed = ("comp-room / QC / maintenance workforce", "plant workforce",
                   "the owner or the plant workforce (the worked case does not split them)")
        for _, e in rt.entries(self.case):
            if e["tag"] == "OBSERVED":
                self.assertIn(e["observer"], allowed)


class Rules(unittest.TestCase):
    def setUp(self):
        self.case = load()

    def _entry(self, eid):
        return [e for _, e in rt.entries(self.case) if e["id"] == eid][0]

    def _kinds(self):
        return {p.split()[0] for p in rt.check(self.case)}

    def test_absence_never_disproves(self):
        self._entry("1.3")["relation"] = "contradicts"
        self.assertIn("ABSENCE_AS_DISPROOF", self._kinds())
        st, _ = rt.status_of([self._entry("1.3")])
        self.assertEqual(st, "NOT_CONTRADICTED")

    def test_documented_contradiction_shown_not_hidden(self):
        self._entry("1.2")["relation"] = "contradicts"
        st, _ = rt.status_of(self.case["nodes"][1]["entries"])
        self.assertTrue(st.startswith("CONTRADICTED_BY_RECORD"))

    def test_provenance_required(self):
        del self._entry("0b")["source"]
        del self._entry("1.1")["channel"]
        self._entry("6.3")["from"] = []
        del self._entry("2.4")["fill_by"]
        del self._entry("3.2")["searched"]
        self.assertTrue({"NO_SOURCE", "NO_CHANNEL", "NO_BASIS", "NO_FILLER", "NO_SEARCH"} <= self._kinds())

    def test_statute_read_from_text_and_split(self):
        st = self._entry("0a")
        st["source_kind"] = "summary"
        st["reading"] = {}
        self.assertTrue({"STATUTE_SUMMARY", "STATUTE_UNSPLIT"} <= self._kinds())

    def test_claim_matching_statute(self):
        self.case["default_claim"]["asserts_ended"] = ["wp-match-import"]
        self.assertEqual(rt.correct_default(self.case)["verdict"], "CLAIM_MATCHES_STATUTE")
        self.case["default_claim"]["asserts_ended"] = ["something-else"]
        dc = rt.correct_default(self.case)
        self.assertEqual(dc["per_item"][0]["act_says"], "NOT_IN_ACT")

    def test_dropped_layer_flagged_but_trace_keeps_it_void(self):
        for n in self.case["nodes"]:
            n["entries"] = [e for e in n["entries"] if e["layer"] != "ownership"]
        self.assertIn("DROPPED_LAYER", self._kinds())
        t = rt.trace(self.case)
        own = [L for L in t["layers"] if L["layer"] == "ownership"][0]
        self.assertEqual([s["tag"] for s in own["slots"]], ["VOID"])
        self.assertTrue(own["slots"][0]["fill_by"])



class DerivationAndClaimKeys(unittest.TestCase):
    """Breaks reported in the WO-RECTRACE1 Luna return (B4, B5, B7), each a minimal mutation of the Cloquet fixture."""
    def setUp(self):
        self.case = load()

    def _entry(self, eid):
        return [e for _, e in rt.entries(self.case) if e["id"] == eid][0]

    def _kinds(self):
        return {p.split()[0] for p in rt.check(self.case)}

    def _node1_status(self):
        return [n for n in rt.trace(self.case)["nodes"] if n["node"] == "1"][0]["status"]

    def test_b4_self_derivation_flagged_and_no_status_flip(self):
        e = self._entry("1.1")
        e.update(tag="DERIVED", relation="contradicts", **{"from": ["1.1"]})
        self.assertIn("DERIVED_CYCLE", self._kinds())
        self.assertFalse(self._node1_status().startswith("CONTRADICTED"))
        self.assertFalse(rt.trace(self.case)["account_status"].startswith("CONTRADICTED"))

    def test_b4_cycle_through_two_entries(self):
        self._entry("1.1").update(tag="DERIVED", relation="contradicts", **{"from": ["6.3"]})
        self._entry("6.3")["from"] = ["1.1"]
        kinds = [p for p in rt.check(self.case) if p.startswith("DERIVED_CYCLE")]
        self.assertEqual(len(kinds), 2)
        self.assertFalse(self._node1_status().startswith("CONTRADICTED"))

    def test_b5_derived_from_gap_flagged_and_no_status_flip(self):
        self._entry("1.1").update(tag="DERIVED", relation="contradicts", **{"from": ["1.3"]})
        self.assertIn("DERIVED_FROM_ABSENCE", self._kinds())
        self.assertFalse(self._node1_status().startswith("CONTRADICTED"))

    def test_b5_absence_through_a_derived_chain(self):
        self._entry("6.3")["from"] = ["6.4"]          # 6.4 is the node's GAP
        self._entry("1.1").update(tag="DERIVED", relation="contradicts", **{"from": ["6.3"]})
        bad = {p.split()[1].rstrip(":") for p in rt.check(self.case) if p.startswith("DERIVED_FROM_ABSENCE")}
        self.assertEqual(bad, {"6.3", "1.1"})
        self.assertFalse(self._node1_status().startswith("CONTRADICTED"))

    def test_grounded_derivation_still_counts(self):
        self._entry("6.3")["relation"] = "contradicts"
        self.assertEqual(rt.check(self.case), [])
        n6 = [n for n in rt.trace(self.case)["nodes"] if n["node"] == "6"][0]
        self.assertTrue(n6["status"].startswith("CONTRADICTED_BY_RECORD"))

    def test_b7_misspelled_claim_key_flagged_with_hint(self):
        self.case["default_claim"]["asserts_ended"] = ["wp-match-manufactur"]
        probs = [p for p in rt.check(self.case) if p.startswith("DEFAULT_CLAIM_KEY_UNREAD")]
        self.assertEqual(len(probs), 1)
        self.assertIn("near wp-match-manufacture", probs[0])

    def test_b7_unread_key_without_near_match_still_flagged(self):
        self.case["default_claim"]["asserts_ended"] = ["something-else"]
        probs = [p for p in rt.check(self.case) if p.startswith("DEFAULT_CLAIM_KEY_UNREAD")]
        self.assertEqual(len(probs), 1)
        self.assertNotIn("near", probs[0])

def load_diesel():
    with open(DIESEL, encoding="utf-8") as f:
        return json.load(f)


class Diesel(unittest.TestCase):
    """Second worked case: Midwest diesel 2026, with the stored-stock-is-a-flow correction."""

    def setUp(self):
        self.case = load_diesel()
        self.t = rt.trace(self.case)
        self.by = {e["id"]: e for _, e in rt.entries(self.case)}

    def test_checks_clean_and_every_layer_present(self):
        self.assertEqual(rt.check(self.case), [])
        self.assertEqual([L["layer"] for L in self.t["layers"]], list(rt.LAYER_IDS))

    def test_derived_figures_follow_from_their_sources(self):
        v = self.by["L1.1"]["values"]
        self.assertEqual(v["2026-09-11"] - v["2026-09-18"], 1590)
        self.assertEqual(v["2026-09-18"] - v["2026-09-25"], 1263)
        self.assertAlmostEqual((v["2026-09-11"] - v["2026-09-25"]) / v["2026-09-11"] * 100, 9.9, places=1)
        self.assertIn("1,590", self.by["L1.2"]["text"])
        self.assertIn("1,263", self.by["L1.2"]["text"])
        self.assertAlmostEqual(264 / 4283 * 100, 6.2, places=1)
        self.assertAlmostEqual(23 / 264 * 100, 8.7, places=1)

    def test_measurand_pinned_to_barrels_not_price(self):
        m = self.t["measurand"]
        self.assertIn("barrels", m["quantity"])
        self.assertIn("retail or rack price", m["not"])

    def test_stock_is_a_flow(self):
        sf = self.t["stock_flow"]
        un = [r for r in sf["rows"] if r["label"] == "untreated"][0]
        self.assertEqual(un["draw_tank_volumes_per_year"][0], 1.0)   # at least one full tank-volume a year
        self.assertGreater(un["draw_tank_volumes_per_year"][1], 5)
        self.assertEqual(un["draw_tag"], "DERIVED")
        self.assertTrue(str(un["draw_per_year"]).startswith("VOID"))  # volume not known: stated per tank-volume
        tr = [r for r in sf["rows"] if r["label"] == "treated"][0]
        self.assertEqual(tr["draw_tag"], "VOID")
        self.assertEqual(tr["tag"], "GAP")

    def test_reader_errors_kept_with_field_reading_as_source(self):
        rd = [c for c in self.t["corrections"] if c["kind"] == "reader_default"]
        self.assertEqual(len(rd), 2)
        for c in rd:
            b = self.by[c["basis"]]
            self.assertEqual(b["tag"], "OBSERVED")
            self.assertEqual(b["channel"], "field")
            self.assertTrue(b["observer"].startswith("owner"))
        self.assertIn("one-time fill", rd[1]["reader_claim"])

    def test_nothing_counted_against_the_account(self):
        self.assertEqual(self.t["account_status"], "CORROBORATED")
        for n in self.t["nodes"]:
            self.assertFalse(n["status"].startswith("CONTRADICTED"), n)


class FlowRules(unittest.TestCase):
    def setUp(self):
        self.case = load_diesel()

    def _kinds(self):
        return {p.split()[0].rstrip(":") for p in rt.check(self.case)}

    def test_known_volume_gives_barrels_per_year(self):
        self.case["stock_flow"]["volume"]["value"] = 1000
        un = rt.stock_flow(self.case)["rows"][0]
        self.assertEqual(un["draw_per_year"], [1000, 5880])

    def test_bad_turnover_and_unpinned_measurand(self):
        self.case["stock_flow"]["turnover"][0]["min_years"] = 2.0   # min > max
        self.case["measurand"]["quantity"] = ""
        self.assertTrue({"STOCK_BAD_TURNOVER", "MEASURAND_UNPINNED"} <= self._kinds())

    def test_reader_default_needs_evidence_not_a_gap(self):
        self.case["corrections"][0]["basis"] = "L6.3"   # a GAP
        self.assertIn("CORRECTION_NO_BASIS", self._kinds())
        self.case["corrections"][0]["basis"] = "nope"
        self.assertIn("CORRECTION_NO_BASIS", self._kinds())

    def test_cloquet_unchanged_by_new_blocks(self):
        t = rt.trace(load())
        self.assertIsNone(t["stock_flow"])
        self.assertEqual(t["corrections"], [])


class Sensors(unittest.TestCase):
    """Field sensors: who stands closest to the physical event (owner, voice 2026-12-14)."""

    def test_diesel_sensors_listed_in_closeness_order(self):
        case = load_diesel()
        case["field_sensors"].reverse()
        fs = rt.trace(case)["field_sensors"]
        self.assertEqual([f["id"] for f in fs], ["fs1", "fs2"])
        self.assertIn("rack", fs[0]["who"])
        self.assertIn("quality-control", fs[1]["who"])
        for m in ("off-spec batches", "rising water or microbial counts", "cloud point and cold-flow failures",
                  "blend changes"):
            self.assertIn(m, fs[1]["sees"])
        self.assertTrue(all(f["tag"] == "GAP" for f in fs))
        del case["field_sensors"][0]["closeness"]
        self.assertIn("SENSOR_NO_ORDER:", {p.split()[0] for p in rt.check(case)})

    def test_qc_sensor_reads_drift_against_its_own_past(self):
        case = load_diesel()
        fs2 = [f for f in case["field_sensors"] if f["id"] == "fs2"][0]
        rows, verdict = rt.sensor_drift(fs2)
        self.assertEqual([r["kind"] for r in rows], ["tolerance", "rate"])
        self.assertTrue(all(r["tag"] == "GAP" and r["change"] == "VOID" for r in rows))
        self.assertTrue(verdict.startswith("VOID"))
        fs2["reads"][0]["baseline"]["value"], fs2["reads"][0]["now"]["value"] = 1.0, 1.5   # band widened
        fs2["reads"][1]["baseline"]["value"], fs2["reads"][1]["now"]["value"] = 0.02, 0.07  # off-spec share rose
        self.assertTrue(rt.sensor_drift(fs2)[1].startswith("DRIFT_HIDDEN_BY_TOLERANCE"))
        fs2["reads"][1]["now"]["value"] = 0.02
        self.assertTrue(rt.sensor_drift(fs2)[1].startswith("NO_HIDDEN_DRIFT"))
        fs2["reads"][1]["tag"] = "OBSERVED"
        fs2["reads"][1]["now"]["value"] = "VOID"
        self.assertIn("SENSOR_READ_INCOMPLETE", {p.split()[0] for p in rt.check(case)})

    def test_both_cases_name_a_sensor_tagged_gap(self):
        for case, who in ((load_diesel(), "rack"), (load(), "comp-room")):
            fs = rt.trace(case)["field_sensors"]
            self.assertIn(who, fs[0]["who"])
            self.assertEqual(fs[0]["tag"], "GAP")
            self.assertTrue(fs[0]["fill_by"])

    def test_diesel_premarkers_and_point_of_use(self):
        case = load_diesel()
        sees = case["field_sensors"][0]["sees"]
        for m in ("a limit of one load per order", "a grade down to a single tank", "which products are out"):
            self.assertIn(m, sees)
        by = {e["id"]: e for _, e in rt.entries(case)}
        self.assertEqual(by["L6.4"]["tag"], "GAP")
        self.assertEqual(by["L6.6"]["tag"], "OBSERVED")
        parts = [p["part"] for p in rt.stock_flow(case)["parts"]]
        self.assertEqual(parts, ["one-time fill", "turnover draw", "refills after events"])

    def test_sensor_rules(self):
        case = load_diesel()
        fs = case["field_sensors"][0]
        fs["sees"] = []
        del fs["fill_by"]
        kinds = {p.split()[0] for p in rt.check(case)}
        self.assertTrue({"SENSOR_INCOMPLETE", "SENSOR_NO_FILLER"} <= kinds)
        fs["tag"] = "OBSERVED"
        fs["reading"] = "L6.3"   # a GAP, not a reading
        self.assertIn("SENSOR_NO_READING", {p.split()[0] for p in rt.check(case)})
        fs["reading"] = "L1.6"
        fs["sees"] = ["x"]
        self.assertNotIn("SENSOR_NO_READING", {p.split()[0] for p in rt.check(case)})


class OpenItemsD3toD12(unittest.TestCase):
    """The ten breaks left open by GPT's WO-RECTRACE1 return (D3 to D12 in dispatch/BUS_LOG.md, 2026-12-14).
    Each starts from the clean scaffold: one field account and a VOID slot per layer."""
    def setUp(self):
        a = argparse.Namespace(id="CASE-t", observed="synthetic field report", channel="field", observer="test role",
                               conditions="VOID", facility="VOID", industry="VOID", place="VOID", time="VOID")
        self.case = rt.new_case(a)
        self.assertEqual(rt.check(self.case), [])

    def add(self, eid, tag, relation, **kw):
        e = {"id": eid, "layer": "regulatory", "tag": tag, "text": "t", "relation": relation, **kw}
        if tag == "DOCUMENTED":
            e.setdefault("source", "synthetic record")
        if tag == "OBSERVED":
            e.setdefault("channel", "field")
            e.setdefault("observer", "second role")
        self.case["nodes"][0]["entries"].append(e)
        return e

    def statute(self, reading, **kw):
        st = [e for _, e in rt.entries(self.case) if e["id"] == "statute.1"][0]
        st.update({"tag": "DOCUMENTED", "text": "act", "source": "act text", "source_kind": "primary_text",
                   "reading": {b: [{"key": k, "what": "w", "from": "s1"} for k in ks] for b, ks in reading.items()}, **kw})

    def claim(self, entry="statute.1", keys=("x",)):
        self.case["default_claim"] = {"text": "x ended", "statute_entry": entry, "asserts_ended": list(keys)}

    def kinds(self):
        return {p.split()[0] for p in rt.check(self.case)}

    def status(self):
        return rt.trace(self.case)["account_status"]

    def verdict(self):
        return rt.correct_default(self.case)["verdict"]

    # D3
    def test_d3_account_does_not_corroborate_itself_through_derived(self):
        for rel in ("supports", "consistent"):
            self.setUp()
            self.add("d", "DERIVED", rel, **{"from": ["obs.1"]})
            self.assertEqual(rt.check(self.case), [])
            self.assertEqual(self.status(), "NOT_CONTRADICTED", rel)

    def test_d3_holds_through_a_chain_and_a_second_account(self):
        self.add("o2", "OBSERVED", "context")
        self.add("d1", "DERIVED", "context", **{"from": ["obs.1", "o2"]})
        self.add("d2", "DERIVED", "supports", **{"from": ["d1"]})
        self.assertEqual(self.status(), "NOT_CONTRADICTED")

    def test_d3_derived_with_a_record_under_it_still_counts(self):
        self.add("r", "DOCUMENTED", "context")
        self.add("d", "DERIVED", "supports", **{"from": ["obs.1", "r"]})
        self.assertEqual(self.status(), "CORROBORATED")

    # D4
    def test_d4_whitespace_is_blank(self):
        self.add("r", "DOCUMENTED", "supports", source=" \t ")
        self.assertIn("NO_SOURCE", self.kinds())
        self.add("o2", "OBSERVED", "context", observer="  ")
        self.assertIn("NO_OBSERVER", self.kinds())

    # D5
    def test_d5_entry_without_id(self):
        for bad in ("del", None, "", "  "):
            self.setUp()
            e = self.case["nodes"][0]["entries"][0]
            if bad == "del":
                del e["id"]
            else:
                e["id"] = bad
            self.assertIn("NO_ID", self.kinds(), repr(bad))
            rt.render(rt.trace(self.case))

    def test_d5_two_entries_without_id_are_not_called_duplicates(self):
        for e in self.case["nodes"][1]["entries"][:2]:
            del e["id"]
        self.assertEqual(len([p for p in rt.check(self.case) if p.startswith("NO_ID")]), 2)
        self.assertNotIn("DUPLICATE_ID", self.kinds())

    # D6
    def test_d6_a_contrary_account_is_not_a_record(self):
        self.add("o2", "OBSERVED", "contradicts")
        self.assertTrue(self.status().startswith("ACCOUNTS_DIFFER"), self.status())
        self.add("d", "DERIVED", "contradicts", **{"from": ["o2"]})
        self.assertTrue(self.status().startswith("ACCOUNTS_DIFFER"), self.status())

    def test_d6_records_on_both_sides_are_mixed(self):
        self.add("r1", "DOCUMENTED", "supports")
        self.add("r2", "DOCUMENTED", "contradicts")
        s = self.status()
        self.assertTrue(s.startswith("MIXED"), s)
        self.assertIn("r1", s)
        self.assertIn("r2", s)

    def test_d6_a_supporting_record_and_a_contrary_account_are_mixed(self):
        self.add("r1", "DOCUMENTED", "supports")
        self.add("o2", "OBSERVED", "contradicts")
        self.assertTrue(self.status().startswith("MIXED"), self.status())

    def test_d6_a_lone_contrary_record_is_still_shown(self):
        self.add("r2", "DOCUMENTED", "contradicts")
        self.assertTrue(self.status().startswith("CONTRADICTED_BY_RECORD"))

    # D7
    def test_d7_key_banned_and_allowed_gives_no_verdict_either_order(self):
        for other in ("not_prohibited", "taxed", "registered"):
            self.setUp()
            self.statute({"banned": ["x"], other: ["X "]})
            self.claim()
            self.assertIn("STATUTE_KEY_CONFLICT", self.kinds(), other)
            self.assertEqual(self.verdict(), "NOT_EVALUABLE", other)
            self.assertEqual(rt.correct_default(self.case)["per_item"][0]["act_says"], "CONFLICT")

    def test_d7_conflict_does_not_hide_a_clear_exceeding_item(self):
        self.statute({"banned": ["x"], "not_prohibited": ["x", "y"]})
        self.claim(keys=("x", "y"))
        self.assertEqual(self.verdict(), "CLAIM_EXCEEDS_STATUTE")

    def test_d7_taxed_and_registered_is_not_a_conflict(self):
        self.statute({"taxed": ["x"], "registered": ["x"]})
        self.claim()
        self.assertEqual(rt.check(self.case), [])
        self.assertEqual(rt.correct_default(self.case)["per_item"][0]["act_says"], "TAXED+REGISTERED")
        self.assertEqual(self.verdict(), "CLAIM_EXCEEDS_STATUTE")

    # D8
    def test_d8_no_verdict_without_a_statute_that_was_read(self):
        self.claim(entry="regulatory.1")                       # another layer, VOID
        self.assertEqual(self.verdict(), "NOT_EVALUABLE")
        self.assertIn("DEFAULT_CLAIM_NO_STATUTE", self.kinds())
        self.claim(entry="statute.1")                          # the statute slot, still VOID
        self.assertEqual(self.verdict(), "NOT_EVALUABLE")
        self.claim(entry="nowhere")
        self.assertEqual(self.verdict(), "NOT_EVALUABLE")
        self.statute({"banned": ["x"]}, source_kind="summary")  # a summary is not the act
        self.claim()
        self.assertEqual(self.verdict(), "NOT_EVALUABLE")
        self.statute({"banned": ["x"]})
        self.assertEqual(self.verdict(), "CLAIM_MATCHES_STATUTE")

    # D9
    def test_d9_impossible_coordinates_flagged_and_never_crash(self):
        good = {"name": "p", "lat": 0, "lon": 0, "source": "s"}
        for lat, lon in ((float("nan"), 0), (0, float("inf")), (100, 200), (-90.1, 0), (0, 180.5), ("abc", 0)):
            for where in ("site", "producer"):
                bad = {"name": "b", "lat": lat, "lon": lon, "source": "s"}
                self.case["logistics_check"] = {"site": bad if where == "site" else good,
                                                "producers": [good if where == "site" else bad]}
                self.assertIn("LOGISTICS_BAD_COORDS", self.kinds(), (lat, lon, where))
                t = rt.trace(self.case)
                self.assertEqual(t["logistics"]["producers"][0]["great_circle_km"], "VOID")
                rt.render(t)

    def test_d9_edges_of_the_globe_are_fine(self):
        self.case["logistics_check"] = {"site": {"name": "s", "lat": 90, "lon": 180},
                                        "producers": [{"name": "p", "lat": -90, "lon": -180, "source": "s"}]}
        self.assertEqual(rt.check(self.case), [])
        self.assertEqual(rt.logistics(self.case)["producers"][0]["great_circle_km"], 20015)

    # D10
    def test_d10_unknown_location_is_a_slot_not_a_problem(self):
        for v in ("VOID", "UNKNOWN", "unknown"):
            self.case["logistics_check"] = {"site": {"name": "s", "lat": v, "lon": v},
                                            "producers": [{"name": "p", "lat": 0, "lon": 0, "source": "s"}]}
            self.assertEqual(rt.check(self.case), [], v)
            t = rt.trace(self.case)
            self.assertEqual(t["logistics"]["site_coords"], "VOID")
            self.assertIn("site coordinates VOID", rt.render(t))

    def test_d10_half_known_or_missing_is_still_a_problem(self):
        self.case["logistics_check"] = {"site": {"name": "s", "lat": "VOID", "lon": 3}, "producers": []}
        self.assertIn("LOGISTICS_BAD_COORDS", self.kinds())
        self.case["logistics_check"] = {"site": {"name": "s"}, "producers": []}
        self.assertIn("LOGISTICS", self.kinds())

    # D11
    def test_d11_an_authorization_is_a_reading_of_its_own(self):
        self.statute({"authorizes": ["protective-action"]})
        self.assertEqual(rt.check(self.case), [])
        self.claim(keys=("protective-action",))
        dc = rt.correct_default(self.case)
        self.assertEqual(dc["per_item"][0]["act_says"], "AUTHORIZED")
        self.assertEqual(dc["verdict"], "CLAIM_EXCEEDS_STATUTE")

    # D12
    def test_d12_problems_are_announced_before_the_status(self):
        self.add("r", "DOCUMENTED", "supports", source="")
        t = rt.trace(self.case)
        self.assertFalse(t["check_ok"])
        lines = rt.render(t).splitlines()
        warn = [i for i, l in enumerate(lines) if l.startswith("CHECK FAILED")]
        self.assertTrue(warn)
        self.assertLess(warn[0], [i for i, l in enumerate(lines) if l.startswith("status")][0])
        self.assertTrue(any("NO_SOURCE" in l for l in lines))

    def test_d12_a_clean_case_prints_as_before(self):
        for path in (FIXTURE, DIESEL):
            with open(path, encoding="utf-8") as f, \
                 open(path.replace("_case.json", "_trace.txt"), encoding="utf-8") as g:
                self.assertEqual(rt.render(rt.trace(json.load(f))).rstrip("\n"), g.read().rstrip("\n"))


class Cli(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run([sys.executable, os.path.join(HERE, "record_trace.py"), *args],
                              capture_output=True, text=True)

    def test_new_scaffold_is_all_void_and_checks_clean(self):
        d = tempfile.mkdtemp()
        out = os.path.join(d, "c.json")
        r = self.run_cli("new", "--observed", "x was used after the record says it ended", "--channel", "operator",
                         "--observer", "line operator", "--facility", "VOID", "--out", out)
        self.assertEqual(r.returncode, 0, r.stderr)
        with open(out, encoding="utf-8") as f:
            case = json.load(f)
        self.assertEqual(rt.check(case), [])
        t = rt.trace(case)
        self.assertEqual(t["account_status"], "NOT_CONTRADICTED")
        self.assertEqual(t["open_slots"], len(rt.LAYER_IDS))
        self.assertEqual(self.run_cli("new", "--observed", "y", "--channel", "field", "--observer", "z",
                                      "--out", out).returncode, 2)  # refuses to overwrite

    def test_trace_and_check_exit_codes(self):
        self.assertEqual(self.run_cli("check", FIXTURE).returncode, 0)
        r = self.run_cli("trace", FIXTURE)
        self.assertEqual(r.returncode, 0)
        self.assertIn("CLAIM_EXCEEDS_STATUTE", r.stdout)
        case = copy.deepcopy(load())
        case["nodes"][1]["entries"][2]["relation"] = "contradicts"
        p = os.path.join(tempfile.mkdtemp(), "bad.json")
        with open(p, "w", encoding="utf-8") as f:
            json.dump(case, f)
        self.assertEqual(self.run_cli("check", p).returncode, 1)


if __name__ == "__main__":
    unittest.main()
