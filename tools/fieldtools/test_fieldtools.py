"""Tests for field_case.py (TN3/TN6), date_candidate.py (TN1), precheck.py (TN24), road_hazard.py (TN16) and pulloffs.py
(TN18). stdlib unittest.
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



# --- TN16 road hazard ahead / TN18 truck-fit pulloffs (2026-12-14) ------------------------------------------------
import copy
import io
import contextlib

import pulloffs as po
import road_hazard as rh
from route_geom import Route

# geometry fixture: a straight road along latitude 46.5, west to east (made up for the tests, not field data)
GEO_ROUTE = {"name": "test road", "points": [{"lat": 46.5, "lon": -91.0}, {"lat": 46.5, "lon": -90.0}]}


def _hz(**kw):
    base = {"schema": "jinnz2/road_hazard/1", "as_of": "2026-12-14T08:00-06:00",
            "route": {"name": "mile road", "points": [{"mile": 0}, {"mile": 50}]}, "position": {"mile": 0},
            "direction": 1, "rig": {"length_ft": 80}, "hazards": [], "turnarounds": []}
    base.update(kw)
    return base


class RoadHazard(unittest.TestCase):
    def test_sign_outranks_navigation_and_disagreement_is_shown(self):
        out = rh.assess(_hz(hazards=[
            {"id": "s", "key": "b", "kind": "bridge_out", "source": "SIGN", "mile": 9, "status": "BRIDGE_OUT"},
            {"id": "n", "key": "b", "kind": "bridge_out", "source": "NAV", "mile": 9, "status": "OPEN"}]))
        r = out["hazards_ahead"][0]
        self.assertEqual(r["status"], "BRIDGE_OUT")
        self.assertTrue(r["stands_on"].startswith("SIGN"))
        self.assertEqual(r["data_disagrees"], ["NAV (n): OPEN"])
        self.assertFalse(r["cleared"])

    def test_absent_notice_is_not_clear(self):
        out = rh.assess(_hz())
        self.assertTrue(out["hazards_ahead"].startswith("NO_HAZARD_IN_INPUTS"))
        self.assertNotIn("CLEAR", out["hazards_ahead"].split("(")[0])
        self.assertEqual(out["turnaround"]["first_uncleared_hazard_ahead"], "UNKNOWN")

    def test_agency_open_clears_but_navigation_open_does_not(self):
        # owner, voice 2026-12-14 15:43: agency reports rank level with her report until she reports at that place
        rec = rh.assess(_hz(hazards=[{"id": "r", "kind": "closure", "source": "RECORD", "mile": 5, "status": "OPEN"}]))
        self.assertTrue(rec["hazards_ahead"][0]["cleared"])
        self.assertEqual(rec["turnaround"]["first_uncleared_hazard_ahead"], "UNKNOWN")
        nav = rh.assess(_hz(hazards=[{"id": "n", "kind": "closure", "source": "NAV", "mile": 5, "status": "OPEN"}]))
        self.assertFalse(nav["hazards_ahead"][0]["cleared"])
        self.assertTrue(nav["turnaround"]["first_uncleared_hazard_ahead"].startswith("n at 5.0"))
        seen = rh.assess(_hz(hazards=[{"id": "o", "kind": "closure", "source": "OWNER_SEEN", "mile": 5,
                                       "status": "OPEN"}]))
        self.assertTrue(seen["hazards_ahead"][0]["cleared"])

    def test_agency_level_with_her_route_knowledge(self):
        out = rh.assess(_hz(hazards=[
            {"id": "k", "key": "x", "kind": "closure", "source": "ROUTE_KNOWLEDGE", "mile": 7, "status": "CLOSED"},
            {"id": "r", "key": "x", "kind": "closure", "source": "RECORD", "mile": 7, "status": "OPEN"}]))
        r = out["hazards_ahead"][0]
        self.assertEqual(r["status"], "CLOSED")
        self.assertEqual(r["recheck"], "RECHECK_BEFORE_COMMITTING")
        self.assertFalse(r["cleared"])
        self.assertNotIn("note", r)

    def test_her_memory_of_closure_holds_over_newer_agency_open(self):
        # owner, voice 2026-12-14 15:46: agency updated two days ago says open, she remembers it closed
        out = rh.assess(_hz(as_of="2026-12-14T08:00-06:00", hazards=[
            {"id": "mine", "key": "br", "kind": "bridge_out", "source": "ROUTE_KNOWLEDGE", "mile": 11,
             "status": "BRIDGE_OUT", "observed_at": "2026-12-01T10:00-06:00"},
            {"id": "dot", "key": "br", "kind": "bridge_out", "source": "RECORD", "mile": 11, "status": "OPEN",
             "observed_at": "2026-12-12T08:00-06:00"}]))
        r = out["hazards_ahead"][0]
        self.assertEqual(r["status"], "BRIDGE_OUT")
        self.assertTrue(r["stands_on"].startswith("ROUTE_KNOWLEDGE (mine)"))
        self.assertEqual(r["data_disagrees"], ["RECORD (dot): OPEN"])
        self.assertEqual(r["recheck"], "RECHECK_BEFORE_COMMITTING")
        self.assertFalse(r["cleared"])
        self.assertTrue(out["turnaround"]["first_uncleared_hazard_ahead"].startswith("br at 11.0"))
        self.assertIn("RECHECK BEFORE COMMITTING", rh.brief(out))

    def test_agency_closure_holds_over_her_route_knowledge_open(self):
        out = rh.assess(_hz(hazards=[
            {"id": "k", "key": "x", "kind": "closure", "source": "ROUTE_KNOWLEDGE", "mile": 7, "status": "OPEN"},
            {"id": "r", "key": "x", "kind": "closure", "source": "RECORD", "mile": 7, "status": "CLOSED"}]))
        r = out["hazards_ahead"][0]
        self.assertEqual(r["status"], "CLOSED")
        self.assertEqual(r["recheck"], "RECHECK_BEFORE_COMMITTING")
        self.assertFalse(r["cleared"])

    def test_her_reading_at_the_place_stands_over_agency_and_agency_stays_shown(self):
        out = rh.assess(_hz(hazards=[
            {"id": "r", "key": "x", "kind": "closure", "source": "RECORD", "mile": 7, "status": "OPEN"},
            {"id": "o", "key": "x", "kind": "closure", "source": "OWNER_SEEN", "mile": 7, "status": "FLOODED"}]))
        r = out["hazards_ahead"][0]
        self.assertEqual(r["status"], "FLOODED")
        self.assertTrue(r["stands_on"].startswith("OWNER_SEEN"))
        self.assertEqual(r["data_disagrees"], ["RECORD (r): OPEN"])
        self.assertFalse(r["cleared"])

    def test_same_rank_disagreement_stays_unknown(self):
        out = rh.assess(_hz(hazards=[
            {"id": "a", "key": "x", "kind": "closure", "source": "SIGN", "mile": 4, "status": "CLOSED"},
            {"id": "b", "key": "x", "kind": "closure", "source": "OWNER_SEEN", "mile": 4, "status": "OPEN"}]))
        r = out["hazards_ahead"][0]
        self.assertTrue(r["status"].startswith("UNKNOWN"))
        self.assertFalse(r["cleared"])

    def test_last_fitting_turnaround_before_hazard(self):
        out = rh.assess(_hz(speed_mph=60, hazards=[
            {"id": "w", "kind": "washout", "source": "SIGN", "mile": 20, "status": "WASHED_OUT"}], turnarounds=[
            {"id": "t1", "name": "gravel pit", "mile": 6, "fits_length_ft": 120, "source": "RECORD"},
            {"id": "t2", "name": "field drive", "mile": 15, "fits": "yes", "source": "ROUTE_KNOWLEDGE"},
            {"id": "t3", "name": "short lot", "mile": 18, "fits_length_ft": 60, "source": "RECORD"},
            {"id": "t4", "name": "unmeasured", "mile": 19, "source": "NAV"},
            {"id": "t5", "name": "past it", "mile": 25, "fits": "yes", "source": "ROUTE_KNOWLEDGE"}]))
        t = out["turnaround"]
        self.assertEqual(t["last_turnaround_before_hazard"]["id"], "t2")
        self.assertEqual(t["last_turnaround_before_hazard"]["minutes_at_speed"], 15.0)
        self.assertIn("mile 15.0", t["committed_after"])
        self.assertEqual(t["no_fit_rejected"], ["t3"])
        self.assertEqual(t["fit_unknown_not_offered"], ["t4"])
        self.assertEqual(t["minutes_to_hazard_at_speed"], 20.0)

    def test_turnaround_behind_and_none_ahead(self):
        out = rh.assess(_hz(position={"mile": 10}, hazards=[
            {"id": "f", "kind": "flood", "source": "OWNER_SEEN", "mile": 11, "status": "FLOODED"}], turnarounds=[
            {"id": "b1", "name": "crossover", "mile": 8, "fits": "yes", "source": "ROUTE_KNOWLEDGE"},
            {"id": "b2", "name": "older", "mile": 3, "fits": "yes", "source": "ROUTE_KNOWLEDGE"}]))
        t = out["turnaround"]
        self.assertTrue(t["last_turnaround_before_hazard"].startswith("NONE_KNOWN"))
        self.assertEqual(t["nearest_fitting_turnaround_behind"]["id"], "b1")
        self.assertEqual(t["nearest_fitting_turnaround_behind"]["ahead_mi"], -2.0)

    def test_heading_reverses_ahead(self):
        out = rh.assess(_hz(position={"mile": 30}, direction=-1, hazards=[
            {"id": "a", "kind": "closure", "source": "SIGN", "mile": 20, "status": "CLOSED"},
            {"id": "b", "kind": "closure", "source": "SIGN", "mile": 40, "status": "CLOSED"}]))
        self.assertEqual([r["key"] for r in out["hazards_ahead"]], ["a"])
        self.assertEqual([r["key"] for r in out["hazards_behind"]], ["b"])

    def test_perimeter_on_road_and_distance_without_threshold(self):
        on = rh.assess(_hz(route=GEO_ROUTE, position={"lat": 46.5, "lon": -91.0}, hazards=[
            {"id": "p", "kind": "fire_perimeter", "source": "RECORD",
             "polygon": [[46.45, -90.55], [46.55, -90.55], [46.55, -90.45], [46.45, -90.45]]}]))
        r = on["hazards_ahead"][0]["reports"][0]
        self.assertEqual(r["road_relation"], "PERIMETER_ON_ROAD")
        self.assertAlmostEqual(r["spans_road_at_mile"], 0.45 * 69.172 * __import__("math").cos(
            __import__("math").radians(46.5)), places=2)
        far_case = _hz(route=GEO_ROUTE, position={"lat": 46.5, "lon": -91.0}, hazards=[
            {"id": "p", "kind": "fire_perimeter", "source": "RECORD",
             "polygon": [[46.6, -90.55], [46.7, -90.55], [46.7, -90.45], [46.6, -90.45]]}])
        far = rh.assess(far_case)
        fr = far["hazards_not_on_road_ahead"][0]["reports"][0]
        self.assertTrue(fr["road_relation"].startswith("perimeter 6.9"))     # 0.1 deg lat = 6.9 mi; no NEAR word
        far_case["near_miles"] = 10
        self.assertTrue(rh.assess(far_case)["hazards_not_on_road_ahead"][0]["reports"][0]["road_relation"]
                        .startswith("NEAR"))

    def test_detections_by_side_of_road(self):
        firms = [{"id": "d1", "kind": "fire_detection", "source": "RECORD", "lat": 46.52, "lon": -90.6},
                 {"id": "d2", "kind": "fire_detection", "source": "RECORD", "lat": 46.48, "lon": -90.58},
                 {"id": "d3", "kind": "fire_detection", "source": "RECORD", "lat": 46.9, "lon": -90.3}]
        out = rh.assess(_hz(route=GEO_ROUTE, position={"lat": 46.5, "lon": -91.0}), firms)
        fd = out["fire_detections"]
        self.assertEqual(fd["sides_ahead"], ["LEFT", "RIGHT"])      # heading east: north is LEFT
        self.assertIn("UNKNOWN", fd["both_sides"])                   # points do not prove a continuous front
        near = rh.assess(_hz(route=GEO_ROUTE, position={"lat": 46.5, "lon": -91.0}, near_miles=2), firms)
        self.assertEqual(near["fire_detections"]["ahead"], 2)        # d3 is ~28 mi off the road

    def test_gauge_uses_its_own_stages(self):
        out = rh.assess(_hz(hazards=[
            {"id": "g1", "kind": "gauge", "source": "RECORD", "mile": 12, "stage_ft": 14.2, "flood_stage_ft": 13,
             "flood_stage_from": "gauge record"},
            {"id": "g2", "kind": "gauge", "source": "RECORD", "mile": 30, "stage_ft": 9.0, "flood_stage_ft": 8,
             "road_overtop_ft": 8.5, "road_overtop_from": "her entry"}]))
        g1, g2 = [r["reports"][0] for r in out["hazards_ahead"]]
        self.assertEqual(g1["gauge"]["vs_flood_stage"], "ABOVE_FLOOD_STAGE")
        self.assertEqual(g1["gauge"]["road"], "UNKNOWN")
        self.assertEqual(g2["gauge"]["road"], "AT_OR_ABOVE_ROAD_OVERTOP_STAGE")
        self.assertEqual(g2["status"], "FLOODED")

    def test_age_stale_and_scheduled_end(self):
        h = {"id": "c", "kind": "closure", "source": "RECORD", "mile": 3, "status": "CLOSED",
             "observed_at": "2026-12-14T06:00-06:00", "scheduled_end": "2026-11-30T23:59-06:00"}
        out = rh.assess(_hz(hazards=[h]))
        r = out["hazards_ahead"][0]["reports"][0]
        self.assertEqual(r["age_min"], 120.0)
        self.assertNotIn("stale", r)                                  # no max_age_minutes, no stale verdict
        self.assertIn("scheduled_end_note", r)
        r2 = rh.assess(_hz(hazards=[h], max_age_minutes=60))["hazards_ahead"][0]["reports"][0]
        self.assertIn("stale", r2)

    def test_firms_cache_csv(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "f.csv")
            with open(p, "w") as fh:
                fh.write("latitude,longitude,acq_date,acq_time,satellite,confidence\n"
                         "46.52,-90.6,2026-06-01,1805,N,h\nbad,row,,,,\n")
            rows = rh.read_firms_csv(p)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["observed_at"], "2026-06-01T18:05+00:00")

    def test_input_guards(self):
        with self.assertRaises(ValueError):
            rh.assess(_hz(hazards=[{"id": "a", "mile": 1}, {"id": "a", "mile": 2}]))
        with self.assertRaises(ValueError):
            Route({"points": [{"mile": 0}, {"lat": 1, "lon": 2}]})
        with self.assertRaises(ValueError):
            rh.assess(_hz(direction=0))

    def test_hwy2_worked_example(self):
        out = rh.assess(_load(HERE / "examples" / "hwy2_road_hazard.json"))
        first = out["hazards_ahead"][0]
        self.assertEqual((first["key"], first["status"], first["ahead_mi"]), ("bridge-9mi", "BRIDGE_OUT", 9.0))
        self.assertEqual(len(first["data_disagrees"]), 2)              # both navigation units, not used
        self.assertTrue(out["turnaround"]["last_turnaround_before_hazard"].startswith("NONE_KNOWN"))
        self.assertEqual(out["turnaround"]["minutes_to_hazard_at_speed"], 8.3)
        self.assertEqual({n["id"]: n["state"] for n in out["nav_instructions"]},
                         {"tablet-left": "REJECTED_BY_GEOMETRY", "phone-right-53": "GEOMETRY_UNKNOWN"})
        self.assertEqual(sorted(r["key"] for r in out["hazards_not_on_road_ahead"]),
                         ["bridge-2mi-second-road", "wis27-sandy-run-creek"])
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(rh.main(["x", str(HERE / "examples" / "hwy2_road_hazard.json"), "--brief"]), 0)
        self.assertEqual(buf.getvalue().strip(),
                         (HERE / "examples" / "hwy2_road_hazard_brief.txt").read_text().strip())


class Pulloffs(unittest.TestCase):
    def setUp(self):
        self.case = _load(HERE / "examples" / "pulloffs_fixture.json")

    def test_tier_order_and_large_stops_last(self):
        out = po.plan(self.case)
        self.assertEqual([(r["tier"], r["key"]) for r in out["ranked"]],
                         [(1, "ws-b"), (2, "ts-small-c"), (3, "ts-large-e")])
        self.assertFalse(out["fallback"]["use_fallback"])
        self.assertEqual(out["fallback"]["held_in_reserve"], ["fb-j"])

    def test_never_car_sized_and_fit_rejections(self):
        out = po.plan(self.case)
        use = {r["key"]: (r["use"], r["fit"]) for r in out["not_offered"]}
        self.assertEqual(use["cstore-f"], ("REJECTED", "REJECTED_CAR_SIZED"))
        self.assertEqual(use["ts-short-g"], ("REJECTED", "NO_FIT"))
        self.assertEqual(use["ts-backin-h"], ("REJECTED", "NO_FIT_ENTRY"))
        self.assertNotIn("cstore-f", [r["key"] for r in out["ranked"]])

    def test_sign_full_outranks_record_and_fill_window_and_reach(self):
        out = po.plan(self.case)
        use = {r["key"]: r for r in out["not_offered"]}
        self.assertEqual(use["rest-A"]["use"], "FULL")
        self.assertEqual(use["rest-A"]["name"], "Rest area A")           # name kept from the record entry
        self.assertEqual(use["ts-large-d"]["use"], "LIKELY_FULL")       # its own 18:00-06:00 window
        self.assertEqual(use["ts-far-i"]["use"], "OUT_OF_REACH")        # 140 mi at 65 > 90 min left

    def test_fallback_only_when_tiers_full_or_out_of_reach(self):
        c = copy.deepcopy(self.case)
        c["places"] = [p for p in c["places"] if p["id"] in ("ra-dir", "ra-sign", "ts-far-i", "cstore-f", "fb-j")]
        out = po.plan(c)
        self.assertTrue(out["fallback"]["use_fallback"])
        self.assertEqual([r["key"] for r in out["fallback"]["places"]], ["fb-j"])
        self.assertTrue(out["ranked"].startswith("NONE"))

    def test_fallback_needs_her_authority(self):
        c = copy.deepcopy(self.case)
        c["places"] = [{"id": "x", "name": "claimed spot", "kind": "parking_lot", "fallback": True, "mile": 20,
                        "source": "RECORD"}]
        out = po.plan(c)
        self.assertFalse(out["fallback"]["use_fallback"])
        self.assertEqual(out["not_offered"][0]["tier"], "UNKNOWN")

    def test_her_entry_stands_over_a_record(self):
        c = copy.deepcopy(self.case)
        c["places"] = [
            {"id": "dir", "key": "k", "name": "stop K", "kind": "truck_stop", "size": "small", "max_length_ft": 90,
             "mile": 20, "source": "RECORD"},
            {"id": "hers", "key": "k", "kind": "truck_stop", "size": "small", "max_length_ft": 75,
             "source": "ROUTE_KNOWLEDGE"}]
        out = po.plan(c)
        row = out["not_offered"][0]
        self.assertEqual(row["fit"], "NO_FIT")
        self.assertTrue(any("max_length_ft" in d for d in row["entries_disagree"]))

    def test_rig_length_required_and_unknowns_kept(self):
        c = copy.deepcopy(self.case)
        del c["rig"]["length_ft"]
        with self.assertRaises(ValueError):
            po.plan(c)
        c = copy.deepcopy(self.case)
        del c["speed_mph"]
        out = po.plan(c)
        self.assertTrue(all(r["reach"] == "UNKNOWN" for r in out["ranked"]))

    def test_brief_matches_example(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(po.main(["x", str(HERE / "examples" / "pulloffs_fixture.json"), "--brief"]), 0)
        self.assertEqual(buf.getvalue().strip(),
                         (HERE / "examples" / "pulloffs_fixture_brief.txt").read_text().strip())


if __name__ == "__main__":
    unittest.main()
