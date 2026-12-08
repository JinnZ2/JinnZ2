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


class GptWoX33(unittest.TestCase):
    """Regression cases from GPT's WO-X33 adversarial run."""
    def test_precheck_negation_fault_hedges(self):
        self.assertEqual(pc.precheck("She was not angry.", "She was angry.")["state"], "ADDED_LAYERS")
        self.assertEqual(pc.precheck("A fracture crosses the bedrock.", "A fault crosses the bedrock.")["state"],
                         "NOTHING_ADDED")
        for src, rd in [("Almeda, I'd say.", "The place is Almeda."), ("Roughly 75 mph.", "The speed was 75 mph."),
                        ("Almeda, if I recall.", "The place is Almeda."), ("Almeda village maybe.", "It was Almeda."),
                        ("Almeda maybe.", "Almeda is confirmed. Temperature unknown.")]:
            self.assertEqual(pc.precheck(src, rd)["state"], "LABEL_PROMOTED", src)
        far = "Almeda is one entry in this list of possible roads, villages, towns and areas; the location is unconfirmed."
        self.assertEqual(pc.precheck("Almeda maybe.", far)["state"], "NOTHING_ADDED")

    def test_date_lead_needs_support(self):
        ev = [{"id": "a", "place_tags": ["CAFÉ"]}, {"id": "b", "text": "No pipes froze."},
              {"id": "c", "text": "pipes froze", "read_depth": "NOT_FETCHED"}]
        rows = dc.rank({"place_tags": ["Café"]}, ev)
        self.assertIn("place", rows[0]["matched"])
        rows = dc.rank({"consequence_terms": ["pipes froze"]}, ev)
        self.assertFalse(any(m.startswith("consequence:") for r in rows for m in r["matched"]))
        self.assertEqual(dc.lead({}, rows), ("UNKNOWN", "EMPTY_QUERY"))
        p = dc.rank_pattern({"parts": [{"name": "x", "query": {}}, {"name": "y", "query": {}}]}, ev)
        self.assertEqual(p["same_event_across_parts"], "UNKNOWN")
        with self.assertRaises(ValueError):
            dc.rank_pattern({"parts": [{"name": "x"}, {"name": "x"}]}, ev)
        with self.assertRaises(ValueError):
            dc.rank({}, [{"place_tags": []}])
        r = dc.rank({"place_tags": ["o"]}, [{"id": "r", "place_tags": ["o"], "rejected_by": "ownership committee"}])
        self.assertEqual(r[0]["state"], "CANDIDATE")
        w = dc.rank({"conditions": {"wind_gust_mph_min": 50}}, [{"id": "r", "features": {"wind_gust_mph": "UNKNOWN"}}])
        self.assertIn("wind", w[0]["unknown"])

    def test_field_case_shape_owner_marks_freeline(self):
        c = fc.new_case()
        c["slots"]["place"] = ["x"]
        c["date"].update(state="CONFIRMED", source="DERIVED", confirmed_by="GPT")
        c["readback"]["marks"] = {"layout": "MATCH"}
        del c["slots"]["refuge"]["recorded_at"]
        kinds = {v.split(":")[0] for v in fc.check(c)}
        self.assertTrue({"CELL_NOT_OBJECT", "DATE_CONFIRMED_BY_OTHER", "MARK_UNATTRIBUTED", "CELL_KEY_MISSING"} <= kinds)
        c2 = fc.new_case(); c2["free_line"]["value"] = "FREE_SENTINEL"; c2["free_line"]["source"] = "OWNER_VOICE"
        self.assertIn("FREE_SENTINEL", fc.readback(c2))


class IndusWoX33(unittest.TestCase):
    """Regression cases from Sarvam Indus's WO-X33 run."""
    def test_technical_senses_and_roles(self):
        for src, rd in [("the bearing is noisy", "The machine logged a complaint about the bearing."),
                        ("slow down, ice on the ramp", "Defensive driving means slowing before the ramp."),
                        ("it is minus 20 with wind", "Bitter cold on the ramp."),
                        ("loaded, ice on the ramp", "She is a truck driver on I-94.")]:
            self.assertEqual(pc.precheck(src, rd)["state"], "NOTHING_ADDED", rd)
        self.assertEqual(pc.precheck("funnel near almeda maybe, 75 or 70 something",
                                     "Funnel near Almeda. Do not stop on the shoulder or under it.")["state"],
                         "LABEL_PROMOTED")

    def test_bad_date_kept_and_self_match(self):
        q = {"place_tags": ["i-94"], "consequence_terms": ["pipes froze"], "time_hint_days_ago": 365,
             "as_of": "2026-12-07"}
        rows = dc.rank(q, [{"id": "bad", "date_start": "2025-13-01", "place_tags": ["i-94"]},
                           {"id": "ok", "date_start": "2025-12-01", "place_tags": ["i-94"]}])
        self.assertEqual(len(rows), 2)
        self.assertIn("date", next(r for r in rows if r["id"] == "bad")["unknown"])
        self_rows = dc.rank(q, [{"id": "SELF", "place_tags": ["i-94"], "text": "pipes froze on i-94"}])
        self.assertEqual(dc.lead(q, self_rows), ("SELF", "LEADS_SELF_MATCH_SUSPECT"))   # Kimi WO-X35 D1

    def test_readback_refuses_dropped_slot(self):
        import subprocess, sys
        c = fc.new_case(); del c["slots"]["wind"]
        p = Path(tempfile.mkdtemp()) / "c.json"; p.write_text(json.dumps(c))
        r = subprocess.run([sys.executable, str(Path(__file__).with_name("field_case.py")), "readback", str(p)],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 1); self.assertNotIn("Traceback", r.stderr)


class KimiWoX35(unittest.TestCase):
    """Regression cases from Kimi's WO-X35 run."""
    def test_precheck(self):
        st = lambda a, b: pc.precheck(a, b)["state"]
        self.assertEqual(st("the funnel crossed near Almeda, village maybe, moving fast.", "Funnel near Almeda, crossing east."), "LABEL_PROMOTED")
        self.assertEqual(st("funnel west of 94 near almeda maybe, crossing east",
                            "The crossing place is unconfirmed — Almeda or Merrillan; the closure time was confirmed by the log."), "NOTHING_ADDED")
        self.assertEqual(st("pulled the tank trailer to the shop, drained the fuel.", "She was venting the tank before pulling the pump; the symptom was a hot bearing."), "NOTHING_ADDED")
        self.assertEqual(st("wind steady from the north, -41 at the roadside.", "bitter north wind at -41."), "NOTHING_ADDED")
        self.assertEqual(st("she chained up and waited out the squall.", "she was not frustrated, just cold."), "NOTHING_ADDED")
        self.assertEqual(st("funnel west of 94 near almeda maybe, crossing east", "Almeda or not, she logged Almeda as the crossing site."), "LABEL_PROMOTED")
        self.assertEqual(st("the drive was about 6 hours, gravel most of it.", "She said the drive was about 6 hours."), "NOTHING_ADDED")
        self.assertEqual(st("i was venting the tank before pulling the pump.", "she was venting about the carrier again."), "ADDED_LAYERS")

    def test_date_candidate(self):
        ev = [{"id": "E1", "place_tags": ["i-94"], "features": {"road": ["closed to trucks"]}, "rejected_by": "the owner"},
              {"id": "E2", "place_tags": ["i-94"], "features": {"road": ["Closed"]}, "rejected_by": "owner said no"}]
        rows = dc.rank({"place_tags": ["i-94"], "conditions": {"road": ["closed"]}}, ev)
        self.assertEqual({r["state"] for r in rows}, {"REJECTED"})
        self.assertTrue(all("road" in r["matched"] for r in rows))
        d = dc.rank({"consequence_terms": ["pipes froze"]}, [{"id": "x", "text": "the county said pipes froze, but the county was wrong"}])
        self.assertFalse(d[0]["matched"])
        t = dc.rank({"place_tags": ["a"]}, [{"id": "b2", "place_tags": ["a"]}, {"id": "a1", "place_tags": ["a"]}])
        self.assertEqual([r["id"] for r in t], ["a1", "b2"])
        self.assertTrue(all(r.get("tied_at_top") for r in t))
        q = {"place_tags": ["r"], "conditions": {"min_temp_f_max": -20, "days_min": 3, "sequence": ["snow"]}}
        rows = dc.rank(q, [{"id": "full", "place_tags": ["r"], "features": {"min_temp_f": -31, "days": 3, "sequence": ["snow"]}},
                           {"id": "sparse", "place_tags": ["r"], "features": {"min_temp_f": -30}}])
        self.assertEqual(dc.lead(q, rows), ("UNKNOWN", "UNKNOWNS_COULD_OVERTURN"))

    def test_field_case_owner_forms_and_refusal(self):
        c = fc.new_case(); c["date"].update(state="CONFIRMED", confirmed_by="the owner (voice 21:44)", source="RECORD")
        self.assertNotIn("DATE_CONFIRMED_BY_OTHER", " ".join(fc.check(c)))
        c["date"]["confirmed_by"] = "owner(voice)"
        self.assertNotIn("DATE_CONFIRMED_BY_OTHER", " ".join(fc.check(c)))
        import subprocess, sys
        bad = fc.new_case(); del bad["date"]["owner_account"]
        p = Path(tempfile.mkdtemp()) / "c.json"; p.write_text(json.dumps(bad))
        r = subprocess.run([sys.executable, str(Path(__file__).with_name("field_case.py")), "readback", str(p)],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 1); self.assertNotIn("Traceback", r.stderr)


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

