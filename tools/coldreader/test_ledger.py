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
        self.assertTrue(any("needs a number" in x for x in v(e)))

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
        self.assertIn("tokens   {'REPORTED': 1, 'UNKNOWN': 1}; sum of known = 900 (a sum over 1 of 2", r)
        self.assertIn("minutes  {'UNKNOWN': 1, 'MEASURED': 1}; sum of known = 7", r)


if __name__ == "__main__":
    unittest.main()
