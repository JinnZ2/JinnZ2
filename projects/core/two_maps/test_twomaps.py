"""written by: Claude (claude-opus-5-5) · two-maps tests · 2026-12-07 · co-authored, CC0"""
import unittest
import twomaps as tm


class TwoMaps(unittest.TestCase):
    def test_registry_clean_and_findable(self):
        reg = tm.load()
        self.assertEqual(tm.check(reg), [])
        self.assertEqual(tm.find(reg, "37")[0]["id"], "US2-37")
        self.assertEqual(tm.find(reg, "nonexistent-name"), [])

    def test_check_catches_bad_entry(self):
        reg = tm.load()
        reg["entries"].append({"id": "US2-37", "kind": "spaceship", "state": "MAYBE"})
        kinds = " ".join(tm.check(reg))
        self.assertIn("duplicate id", kinds); self.assertIn("kind", kinds); self.assertIn("missing", kinds)


if __name__ == "__main__":
    unittest.main()
