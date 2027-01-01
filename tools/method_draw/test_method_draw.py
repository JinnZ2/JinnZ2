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


def deal(seed, methods, families):
    """The draw with a made-up seed: these tests check the dealing, not the seed rule."""
    return md.draw(seed, methods, families, practice=True)


class Draw(unittest.TestCase):
    def test_known_answer_worked_by_hand(self):
        # printf 'demo|1|family|Grok' | sha256sum, and so on: digests taken with sha256sum, not with this tool
        h = {"family|Grok": "b3fd15e7", "family|Kimi": "a18aa4f0", "family|Indus": "b352856e",
             "method|A": "a259ba52", "method|B": "6c648f64", "method|C": "b67abcf4"}
        for text, want in h.items():
            self.assertEqual(hashlib.sha256(f"demo|1|{text}".encode()).hexdigest()[:8], want)
        self.assertEqual(deal("demo", ABC, {"Grok": set(), "Kimi": set(), "Indus": set()}), HAND)

    def test_known_answer_on_the_second_try(self):
        # Indus can't run A, which try 1 deals it. Try 2 by sha256sum: Grok 1f9f,
        # Indus 62a7, Kimi f84c; methods A 8ab3, B beb1, C d73b
        got = deal("demo", ABC, {"Grok": set(), "Kimi": set(), "Indus": {"A"}})
        self.assertEqual(got, (2, {"Grok": "A", "Indus": "B", "Kimi": "C"}, []))

    def test_typing_order_does_not_change_the_draw(self):
        a = deal("s", ABC, {"x": set(), "y": {"A"}, "z": set()})
        b = deal("s", ["C", "A", "B"], {"z": set(), "y": {"A"}, "x": set()})
        self.assertEqual(a[:2], b[:2])

    def test_nobody_gets_a_method_it_cannot_run_and_every_method_is_taken(self):
        for i in range(500):
            fams = {"x": {"A"}, "y": {"A", "B"}, "z": set()}
            k, got, left = deal(f"s{i}", ABC, fams)
            self.assertEqual((got, left), ({"x": "B", "y": "C", "z": "A"}, []))

    def test_methods_are_shared_evenly(self):
        for i in range(200):
            got = deal(f"s{i}", ABC, {f: set() for f in "tuvwxyz"})[1]
            self.assertEqual(sorted(collections.Counter(got.values()).values()), [2, 2, 3])

    def test_chance_is_even_with_and_without_limits(self):
        # 6 ways to deal 3 methods to 3 families; 4 left when x can't run A
        for fams, ways in (({"x": set(), "y": set(), "z": set()}, 6), ({"x": {"A"}, "y": set(), "z": set()}, 4)):
            n = 6000
            c = collections.Counter(tuple(sorted(deal(f"n{i}", ABC, fams)[1].items())) for i in range(n))
            self.assertEqual(len(c), ways)
            for v in c.values():
                self.assertLess(abs(v - n / ways), 5 * (n / ways) ** 0.5)

    def test_more_methods_than_families_names_what_was_not_run(self):
        k, got, left = deal("s", ["A", "B", "C", "D"], {"x": set(), "y": set()})
        self.assertEqual(len(left), 2)
        self.assertEqual(set(left) | set(got.values()), set("ABCD"))

    def test_method_nobody_can_run_is_named_not_dealt(self):
        for i in range(50):
            k, got, left = deal(f"s{i}", ABC, {"x": {"C"}, "y": {"C"}})
            self.assertEqual((set(got.values()), left), ({"A", "B"}, ["C"]))
        # as many families as methods: without taking C off the deck first, no try could ever fit
        self.assertEqual(deal("s", ABC, {f: {"C"} for f in "xyz"})[2], ["C"])

    def test_bad_lists_are_refused(self):
        for seed, m, f in ((" ", ABC, {"x": set()}), ("s", ["A", "A"], {"x": set()}), ("s", ABC, {}),
                           ("s", ABC, {"x": {"Q"}}), ("s", ABC, {"x": {"A", "B", "C"}}), ("s", ["A|B"], {"x": set()}),
                           ("s", ABC, {"x": {"B", "C"}, "y": {"B", "C"}, "z": set()})):
            with self.assertRaises(ValueError, msg=(seed, m, f)):
                deal(seed, m, f)

    def test_spaces_do_not_change_a_name_anywhere(self):
        # Gemini WO-REVIEW1222 C1, break 1: only the method list was trimmed
        want = deal("s", ["A x", "B"], {"x": {"A x"}, "y": set()})
        for m, f, c in ((" A x ", "x", "A x"), ("A x", " x ", " A  x "), ("A  x", "x", "A\tx")):
            self.assertEqual(deal("s", [m, "B"], {f: {c}, "y": set()}), want)
        for m, f in ((["A", " A"], ["x"]), (["A", "a"], ["x"]), (["A", "B"], ["x", "x "]),
                     (["A", "B"], ["Grok", "grok"]),
                     (["Caf\u00e9", "Cafe\u0301"], ["x"])):
            with self.assertRaises(ValueError, msg=(m, f)):
                deal("s", m, {n: set() for n in f})

    def test_seed_with_stray_spaces_is_refused(self):
        for seed in ("", " ", " s", "s ", "s\n", "a  b"):
            with self.assertRaises(ValueError, msg=repr(seed)):
                deal(seed, ABC, {"x": set()})

    def test_names_the_command_line_cannot_carry_are_refused(self):
        # Gemini WO-REVIEW1222 C1, break 3: draw() took "A,B", the command line split it
        for bad in ("A,B", "A|B", "A:-B", ""):
            for m, f in (([bad, "C"], {"x": set()}), (ABC, {bad: set()})):
                with self.assertRaises(ValueError, msg=(m, f)):
                    deal("s", m, f)

    def test_draw_called_from_python_wants_a_commit_as_the_seed(self):
        # found by Claude after the reviews: only the command line refused a made-up seed
        fams, sha = {"x": set(), "y": {"A"}}, "0123456789" * 4
        for seed in ("1", "s", "0123456789", "ABCDEF0123" * 4, sha + "|round 1", sha + "\n"):
            with self.assertRaises(ValueError, msg=repr(seed)):
                md.draw(seed, ABC, fams)
        for seed in (sha, sha + "|round 2"):
            self.assertEqual(md.draw(seed, ABC, fams), deal(seed, ABC, fams))

    def cli(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = md.main(list(args))
        return code, out.getvalue(), err.getvalue()

    def test_command_line(self):
        ab = ("--method", "A", "--method", "B", "--family", "x:- A ", "--family", " y")
        code, out, _ = self.cli("--seed", "0123456789" * 4, *ab)
        self.assertEqual(code, 0)
        self.assertIn("DRAWN     x -> B\nDRAWN     y -> A\n", out)
        self.assertNotIn("PRACTICE", out)
        code, _, err = self.cli("--seed", "0123456789" * 4, "--method", "A", "--family", "x", "--family", "x ")
        self.assertEqual(code, 2)
        self.assertIn("listed twice", err)

    def test_command_line_wants_a_commit_as_the_seed(self):
        # Gemini WO-REVIEW1222 C1, break 2: --seed 1 was accepted
        one = ("--method", "A", "--family", "x")
        for seed in ("1", "s", "0123456789", "ABCDEF0123" * 4, "0123456789" * 4 + " ", "0123456789" * 4 + "|round 1"):
            self.assertEqual(self.cli("--seed", seed, *one)[0], 2, seed)
        self.assertEqual(self.cli("--seed", "0123456789" * 4 + "|round 2", *one)[0], 0)
        code, out, _ = self.cli("--practice", "--seed", "1", *one)
        self.assertEqual(code, 0)
        self.assertTrue(out.startswith("PRACTICE"))


# families in digest order: Kimi a18a, Indus b352, Grok b3fd; methods: B 6c64, A a259, C b67a
HAND = (1, {"Kimi": "B", "Indus": "A", "Grok": "C"}, [])

if __name__ == "__main__":
    unittest.main()
