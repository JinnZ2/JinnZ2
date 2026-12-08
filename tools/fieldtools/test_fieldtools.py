"""Tests for field_case.py (TN3/TN6) and date_candidate.py (TN1). stdlib unittest.
written by: Claude (claude-opus-5-5) · fieldtools tests · 2026-12-07 · co-authored, CC0"""
import json
import os
import tempfile
import unittest
from datetime import date
from pathlib import Path

import date_candidate as dc
import field_case as fc

def _load(p):
    with open(p) as fh:
        return json.load(fh)


HERE = Path(__file__).parent


class FieldCase(unittest.TestCase):
    def test_new_case_all_unknown_and_clean(self):
        c = fc.new_case()
        self.assertEqual(fc.check(c), [])
        self.assertEqual(len(fc.open_cells(c)), len(fc.SLOT_NAMES) + 1)

    def test_blank_and_dropped_slots_flagged(self):
        c = fc.new_case()
        c["slots"]["wind"]["value"] = ""
        del c["slots"]["duration"]
        v = fc.check(c)
        self.assertTrue(any(x.startswith("EMPTY_NOT_STATE") for x in v))
        self.assertTrue(any(x.startswith("SLOT_DROPPED") for x in v))

    def test_zero_without_source_flagged(self):
        c = fc.new_case()
        c["slots"]["wind"]["value"] = 0
        self.assertTrue(any(x.startswith("MISSING_CONVERTED") for x in fc.check(c)))

    def test_value_needs_source(self):
        c = fc.new_case()
        c["slots"]["place"]["value"] = "Rothsay"
        self.assertTrue(any(x.startswith("NO_SOURCE") for x in fc.check(c)))

    def test_record_date_needs_owner(self):
        c = fc.new_case()
        c["date"].update(state="CONFIRMED", value="2025-11-25", source="RECORD", confirmed_by="tool")
        self.assertTrue(any(x.startswith("RECORD_DATE_SELF_CONFIRMED") for x in fc.check(c)))

    def test_readback_is_structure_and_marked_partial(self):
        c = _load(HERE / "examples" / "rothsay_case.json")
        self.assertEqual(fc.check(c), [])
        rb = fc.readback(c)
        self.assertIn("PARTIAL: TRANSLATED", rb)
        for t in ("WHAT SAT WHERE", "WHICH FORCES ACTED", "WHAT WAS DONE", "WHAT IT COST"):
            self.assertIn(t, rb)
        self.assertNotIn("free_line", rb.split("OPEN")[0])  # her own words are not restated as structure

    def test_new_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "c.json")
            self.assertEqual(fc.main(["x", "new", p]), 0)
            self.assertEqual(fc.main(["x", "new", p]), 2)


class DateCandidate(unittest.TestCase):
    def setUp(self):
        self.q = _load(HERE / "examples" / "rothsay_query.json")
        self.ev = _load(HERE / "examples" / "rothsay_events.json")

    def test_rothsay_ranks_confirmed_storm_first(self):
        rows = dc.rank(self.q, self.ev)
        self.assertEqual(rows[0]["id"], "2025-11-25")
        self.assertTrue(all(r["state"] == "CANDIDATE" for r in rows))
        self.assertEqual(len(rows), 3)  # nothing filtered

    def test_owner_rejection_kept_and_sorted_last(self):
        # WO-X26 test: before the REJECTED state, the owner-rejected 2026-04-17 ranked first in the tornado case
        q = _load(HERE / "examples" / "tornado_spring2026_query.json")
        ev = _load(HERE / "examples" / "tornado_spring2026_events.json")
        rows = dc.rank(q, ev)
        self.assertEqual(len(rows), len(ev))
        self.assertEqual(rows[-1]["id"], "2026-04-17")
        self.assertEqual(rows[-1]["state"], "REJECTED")
        self.assertTrue(all(r["state"] == "CANDIDATE" for r in rows[:-1]))

    def test_rejection_gate_and_input_guards(self):
        # GPT WO-X28 C probes: UNKNOWN / non-owner rejections, duplicate ids, zero tolerance
        ev = [{"id": "a", "rejected_by": "UNKNOWN"}, {"id": "b"}, {"id": "d", "rejected_by": "not owner"},
              {"id": "e", "rejected_by": "owner (voice)"}]
        rows = {r["id"]: r for r in dc.rank({}, ev)}
        self.assertEqual(rows["a"]["state"], "CANDIDATE")
        self.assertEqual(rows["d"]["state"], "CANDIDATE")
        self.assertEqual(rows["d"]["rejection_claimed_by"], "not owner")
        self.assertEqual(rows["e"]["state"], "REJECTED")
        with self.assertRaises(ValueError):
            dc.rank({}, [{"id": "b"}, {"id": "b"}])
        q = {"time_hint_days_ago": 1, "time_tolerance_days": 0, "as_of": "2026-12-07"}
        self.assertEqual(dc.rank(q, [{"id": "x", "date_start": "2026-12-06"}])[0]["score"], 1.0)

    def test_pattern_ranks_each_part_and_forces_no_date(self):
        pat = _load(HERE / "examples" / "tornado_pattern.json")
        ev = _load(HERE / "examples" / "tornado_pattern_events.json")
        r = dc.rank_pattern(pat, ev)
        self.assertEqual(r["state"], "PATTERN")
        self.assertFalse(r["single_date_forced"])
        self.assertEqual([p["name"] for p in r["parts"]], ["drive", "touchdown"])
        self.assertTrue(all(len(p["candidates"]) == len(ev) for p in r["parts"]))
        self.assertEqual(r["link"], "POSSIBLY_SAME")

    def test_time_hint_is_never_a_filter(self):
        q = dict(self.q, time_hint_days_ago=5000, time_tolerance_days=10)
        rows = dc.rank(q, self.ev)
        self.assertEqual(len(rows), 3)
        self.assertEqual(rows[0]["id"], "2025-11-25")  # conditions outweigh a wrong time phrase

    def test_missing_feature_is_unknown_not_mismatch(self):
        sc, m, mm, u, n = dc.score({"conditions": {"wind_gust_mph_min": 40}}, {"features": {}})
        self.assertIn("wind", u)
        self.assertNotIn("wind", mm)

    def test_cold_spells_missing_day_breaks_run(self):
        obs = {"20250211": {"TMIN": -300}, "20250212": {"TMIN": -300}, "20250213": {"TMIN": -300},
               "20250215": {"TMIN": -300}}
        sp, missing = dc.cold_spells(obs, -20, 3, date(2025, 2, 10), date(2025, 2, 16))
        self.assertEqual(len(sp), 1)
        self.assertEqual(sp[0]["days"], 3)
        self.assertEqual(missing, 3)  # Feb 10, 14, 16 have no row: counted, never filled; 14 breaks the run


if __name__ == "__main__":
    unittest.main()


import precheck as pc


class Precheck(unittest.TestCase):
    def test_added_layers_flagged_source_words_kept(self):
        src = "funnel west of 94 near almeda maybe, exit flooded, I can't take it, that's negligent"
        rd = "She is frustrated and wants to prove a point; she should see a doctor. The exit was negligent."
        r = pc.precheck(src, rd)
        layers = {(a["layer"], a["state"]) for a in r["added"]}
        self.assertIn(("emotion", "UNSUPPORTED"), layers)
        self.assertIn(("motive", "UNSUPPORTED"), layers)
        self.assertIn(("health", "UNSUPPORTED"), layers)
        terms = {t["term"] for t in r["glossary_terms"]}
        self.assertTrue({"i can't", "negligent"} <= terms)
        self.assertTrue(any("almeda maybe" in h for h in r["hedged_spans"]))

    def test_clean_reading_passes(self):
        r = pc.precheck("exit flooded, I can't take it", "Exit flooded; cannot be taken. Continuing to exit 88.")
        self.assertEqual(r["state"], "NOTHING_ADDED")

    def test_label_promotion_caught(self):
        src = "funnel west of 94 near almeda maybe, crossing east, fast"
        bad = pc.precheck(src, "Funnel reported west of I-94 near Almeda, moving east.")
        self.assertEqual(bad["state"], "LABEL_PROMOTED")
        self.assertEqual(bad["promoted"][0]["label"].lower(), "almeda")
        good = pc.precheck(src, "Funnel west of I-94 near 'almeda' (place UNKNOWN; candidates: Alma Center, Merrillan).")
        self.assertEqual(good["state"], "NOTHING_ADDED")

