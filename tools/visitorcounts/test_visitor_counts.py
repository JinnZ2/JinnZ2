"""python3 -m unittest tools/visitorcounts/test_visitor_counts.py  (no network)"""
import datetime
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import visitor_counts as vc  # noqa: E402

NOW = datetime.datetime(2026, 1, 15, 12, tzinfo=datetime.timezone.utc)


def fake(path):
    name = path.split("/")[2]
    if name == "gone" or (name == "shut" and "traffic" in path):
        raise vc.NotRead("HTTP 403")
    if "traffic" not in path:
        return {"private": name == "secret"}
    n = 4 if name == "busy" else 0
    if path.endswith(("views", "clones")):
        key = path.rsplit("/", 1)[1]
        days = [{"timestamp": f"2026-01-{d:02d}T00:00:00Z", "count": 0, "uniques": 0} for d in range(1, 15)]
        days[0]["count"] = days[13]["count"] = n // 2
        return {"count": n, "uniques": n // 2, key: days}
    if path.endswith("paths"):
        return [{"path": "/JinnZ2/busy/issues?q=author%3Asomeone", "count": n, "uniques": 1}] if n else []
    return [{"referrer": "https://example.org/u/someone", "count": 3, "uniques": 1}] if n else []


class T(unittest.TestCase):
    def setUp(self):
        self.raw = vc.fetch(["busy", "quiet", "secret", "shut", "gone"], fake, NOW)
        self.page = vc.page([self.raw])

    def test_private_is_left_out_and_not_named(self):
        self.assertNotIn("secret", str(self.raw))
        self.assertNotIn("secret", self.page)
        self.assertEqual(self.raw["left_out_not_public"], 1)

    def test_unread_is_void_not_zero(self):
        self.assertEqual(self.raw["repos"]["shut"]["status"], "VOID")
        self.assertIn("- shut: views: HTTP 403", self.page)
        self.assertIn("## Read, with no views in the window (1)\n\nquiet\n", self.page)

    def test_unconfirmed_name_is_not_on_the_page(self):
        self.assertNotIn("gone", self.page)
        self.assertIn("1 more could not be opened", self.page)

    def test_no_person_in_paths_or_referrers(self):
        self.assertNotIn("someone", str(self.raw) + self.page)

    def test_totals_and_last_seven_days(self):
        self.assertIn("views      4 page views", self.page)
        self.assertIn("visitors   2 unique", self.page)
        self.assertIn("| 2 | 100% | 4 | 100% | 2 | 4 | example.org 3 |", self.page)
        self.assertIn("The other `1`: source VOID", self.page)
        self.assertIn("window     2026-01-01 to 2026-01-14, 14 days", self.page)

    def test_nothing_read_holds(self):
        with self.assertRaises(SystemExit):
            vc.page([vc.fetch(["gone"], fake, NOW)])


if __name__ == "__main__":
    unittest.main()
