"""Tests for ledger.py. Co-authored, CC0. Run: python3 -m unittest discover -s tools/coldreader"""
import copy
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ledger as lg  # noqa: E402

U = {u: {"value": None, "status": "UNKNOWN"} for u in lg.UNITS}
GOOD = {"id": "L1", "date": "2026-12-06", "order": "WO-T", "kind": "REDO",
        "cause": "FORM_ONLY_CHECK", "found_by": "Indus", "bore_cost": "owner (relay)",
        "what": "a bypass", "where": "breaks.json B01", "costs": copy.deepcopy(U)}


def v(e):
    return lg.check([(1, e)])


class Ledger(unittest.TestCase):
    def test_positive_control(self):
        self.assertEqual(v(GOOD), [])

    def test_seeded_ledger_is_valid(self):
        self.assertEqual(lg.check(lg.load(HERE / "ledger_2026-12-05_06.jsonl")), [])

    def test_dropped_cost_is_a_violation(self):
        e = copy.deepcopy(GOOD); del e["costs"]["tokens"]
        self.assertTrue(any("absent" in x for x in v(e)))

    def test_zero_without_measurement(self):
        e = copy.deepcopy(GOOD); e["costs"]["minutes"] = {"value": 0, "status": "REPORTED"}
        self.assertTrue(any("0 is a reading" in x for x in v(e)))

    def test_unknown_with_value_and_known_without(self):
        e = copy.deepcopy(GOOD); e["costs"]["calls"] = {"value": 4, "status": "UNKNOWN"}
        self.assertTrue(any("has a value but status UNKNOWN" in x for x in v(e)))
        e["costs"]["calls"] = {"value": None, "status": "REPORTED"}
        self.assertTrue(any("needs a number or [low, high]" in x for x in v(e)))

    def test_no_conversion_units(self):
        e = copy.deepcopy(GOOD); e["costs"]["joules"] = {"value": 5, "status": "MODELED"}
        self.assertTrue(any("no conversions" in x for x in v(e)))

    def test_closed_kind_and_cause(self):
        e = copy.deepcopy(GOOD); e["kind"] = "OOPS"; e["cause"] = "bad luck"
        out = v(e)
        self.assertTrue(any("kind" in x for x in out) and any("cause" in x for x in out))

    def test_report_never_adds_across_units(self):
        e = copy.deepcopy(GOOD); e["costs"]["tokens"] = {"value": 900, "status": "REPORTED"}
        f = copy.deepcopy(GOOD); f["id"] = "L2"; f["costs"]["minutes"] = {"value": 7, "status": "MEASURED"}
        r = lg.report([(1, e), (2, f)])
        self.assertIn("tokens   {'REPORTED': 1, 'UNKNOWN': 1}; sum of known points = 900 (over 1 of 2", r)
        self.assertIn("minutes  {'UNKNOWN': 1, 'MEASURED': 1}; sum of known points = 7", r)


class FromWOX3(unittest.TestCase):
    """Indus and GPT, WO-X3 (2026-12-06) at 9153f67."""

    def test_negative_cost_is_a_violation(self):  # GPT
        e = copy.deepcopy(GOOD); e["costs"]["calls"] = {"value": -1, "status": "REPORTED"}
        self.assertTrue(any("negative" in x for x in v(e)))

    def test_bearers_carry_their_own_costs(self):  # Indus: one value, four bearers
        e = copy.deepcopy(GOOD)
        e["bearers"] = [{"who": "owner", "role": "relay", "costs": copy.deepcopy(U)},
                        {"who": "Indus", "role": "find", "costs": copy.deepcopy(U)}]
        e["bearers"][1]["costs"]["minutes"] = {"value": 1.3, "status": "MEASURED"}
        self.assertEqual(v(e), [])
        e["bearers"][0].pop("role")
        self.assertTrue(any("needs who and role" in x for x in v(e)))
        self.assertIn("owner: 1 event(s)", lg.report([(1, dict(GOOD, bearers=[
            {"who": "owner", "role": "relay", "costs": copy.deepcopy(U)}]))]))

    def test_schema_2_separates_model_turns_from_calls(self):  # Indus
        e = copy.deepcopy(GOOD); e["schema"] = 2
        self.assertTrue(any("'model_turns' absent" in x for x in v(e)))
        e["costs"]["model_turns"] = {"value": 40, "status": "REPORTED"}
        self.assertEqual(v(e), [])

    def test_correction_must_name_an_earlier_line(self):
        e = copy.deepcopy(GOOD); f = copy.deepcopy(GOOD)
        f["id"] = "L2"; f["corrects"] = "L1"
        self.assertEqual(lg.check([(1, e), (2, f)]), [])
        f["corrects"] = "L9"
        self.assertTrue(any("not an earlier id" in x for x in lg.check([(1, e), (2, f)])))


class FromKimiWOX3(unittest.TestCase):
    """Kimi K3 WO-X3 (2026-12-06) at 9153f67."""

    def test_fuel_cost_has_a_physical_slot(self):
        e = copy.deepcopy(GOOD)
        e["physical"] = [{"quantity": "diesel", "unit": "L", "value": 4.0, "status": "MEASURED"}]
        self.assertEqual(v(e), [])
        self.assertIn("diesel [L]", lg.report([(1, e)]))
        e["physical"][0]["value"] = -4
        self.assertTrue(any("negative" in x for x in v(e)))

    def test_bounded_but_unclocked_cost_is_an_interval(self):
        e = copy.deepcopy(GOOD); e["costs"]["minutes"] = {"value": [45, 75], "status": "REPORTED"}
        self.assertEqual(v(e), [])
        self.assertIn("1 interval(s) summing to [45, 75]", lg.report([(1, e)]))
        e["costs"]["minutes"]["value"] = [75, 45]
        self.assertTrue(any("needs a number or [low, high]" in x for x in v(e)))

    def test_schema_2_cross_repo_where_needs_a_ref(self):
        e = copy.deepcopy(GOOD); e["schema"] = 2
        e["costs"]["model_turns"] = {"value": None, "status": "UNKNOWN"}
        e["where"] = "formula-audit physical_base/breaks.json B01"
        self.assertTrue(any("without a commit" in x for x in v(e)))
        e["where"] = "formula-audit physical_base/breaks.json B01 @ 486ec43"
        self.assertEqual(v(e), [])


if __name__ == "__main__":
    unittest.main()
