"""Tests for method_draw.py. python3 -B -m unittest discover -s tools/method_draw"""
import collections
import contextlib
import hashlib
import io
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import method_draw as md  # noqa: E402

ABC = ["A", "B", "C"]


class Draw(unittest.TestCase):
    def test_known_answer_worked_by_hand(self):
        # printf 'demo|1|family|Grok' | sha256sum, and so on: digests taken with sha256sum, not with this tool
        h = {"family|Grok": "b3fd15e7", "family|Kimi": "a18aa4f0", "family|Indus": "b352856e",
             "method|A": "a259ba52", "method|B": "6c648f64", "method|C": "b67abcf4"}
        for text, want in h.items():
            self.assertEqual(hashlib.sha256(f"demo|1|{text}".encode()).hexdigest()[:8], want)
        self.assertEqual(md.draw("demo", ABC, {"Grok": set(), "Kimi": set(), "Indus": set()}), HAND)

    def test_known_answer_on_the_second_try(self):
        # Indus can't run A, which try 1 deals it. Try 2 by sha256sum: Grok 1f9f,
        # Indus 62a7, Kimi f84c; methods A 8ab3, B beb1, C d73b
        got = md.draw("demo", ABC, {"Grok": set(), "Kimi": set(), "Indus": {"A"}})
        self.assertEqual(got, (2, {"Grok": "A", "Indus": "B", "Kimi": "C"}, []))

    def test_typing_order_does_not_change_the_draw(self):
        a = md.draw("s", ABC, {"x": set(), "y": {"A"}, "z": set()})
        b = md.draw("s", ["C", "A", "B"], {"z": set(), "y": {"A"}, "x": set()})
        self.assertEqual(a[:2], b[:2])

    def test_nobody_gets_a_method_it_cannot_run_and_every_method_is_taken(self):
        for i in range(500):
            fams = {"x": {"A"}, "y": {"A", "B"}, "z": set()}
            k, got, left = md.draw(f"s{i}", ABC, fams)
            self.assertEqual((got, left), ({"x": "B", "y": "C", "z": "A"}, []))

    def test_methods_are_shared_evenly(self):
        for i in range(200):
            got = md.draw(f"s{i}", ABC, {f: set() for f in "tuvwxyz"})[1]
            self.assertEqual(sorted(collections.Counter(got.values()).values()), [2, 2, 3])

    def test_chance_is_even_with_and_without_limits(self):
        # 6 ways to deal 3 methods to 3 families; 4 left when x can't run A
        for fams, ways in (({"x": set(), "y": set(), "z": set()}, 6), ({"x": {"A"}, "y": set(), "z": set()}, 4)):
            n = 6000
            c = collections.Counter(tuple(sorted(md.draw(f"n{i}", ABC, fams)[1].items())) for i in range(n))
            self.assertEqual(len(c), ways)
            for v in c.values():
                self.assertLess(abs(v - n / ways), 5 * (n / ways) ** 0.5)

    def test_more_methods_than_families_names_what_was_not_run(self):
        k, got, left = md.draw("s", ["A", "B", "C", "D"], {"x": set(), "y": set()})
        self.assertEqual(len(left), 2)
        self.assertEqual(set(left) | set(got.values()), set("ABCD"))

    def test_method_nobody_can_run_is_named_not_dealt(self):
        for i in range(50):
            k, got, left = md.draw(f"s{i}", ABC, {"x": {"C"}, "y": {"C"}})
            self.assertEqual((set(got.values()), left), ({"A", "B"}, ["C"]))
        # as many families as methods: without taking C off the deck first, no try could ever fit
        self.assertEqual(md.draw("s", ABC, {f: {"C"} for f in "xyz"})[2], ["C"])

    def test_bad_lists_are_refused(self):
        for seed, m, f in ((" ", ABC, {"x": set()}), ("s", ["A", "A"], {"x": set()}), ("s", ABC, {}),
                           ("s", ABC, {"x": {"Q"}}), ("s", ABC, {"x": {"A", "B", "C"}}), ("s", ["A|B"], {"x": set()}),
                           ("s", ABC, {"x": {"B", "C"}, "y": {"B", "C"}, "z": set()})):
            with self.assertRaises(ValueError, msg=(seed, m, f)):
                md.draw(seed, m, f)

    def test_command_line(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            self.assertEqual(md.main(["--seed", "s", "--method", "A", "--method", "B", "--family", "x:-A", "--family", "y"]), 0)
            self.assertEqual(md.main(["--seed", "s", "--method", "A", "--family", "x", "--family", "x"]), 2)
        self.assertIn("DRAWN     x -> B\nDRAWN     y -> A\n", out.getvalue())
        self.assertIn("listed twice", err.getvalue())


# families in digest order: Kimi a18a, Indus b352, Grok b3fd; methods: B 6c64, A a259, C b67a
HAND = (1, {"Kimi": "B", "Indus": "A", "Grok": "C"}, [])

if __name__ == "__main__":
    unittest.main()
