#!/usr/bin/env python3
"""Tests for owed_lists.py. Run: python3 tools/test_owed_lists.py

The first group uses small made-up boards. The last test reads the real board with a second, separate count."""
import contextlib
import io
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import owed_lists as T  # noqa: E402

RULES = "\n".join(f"{k:<9}rule {k}\n         more of rule {k}" for k in T.RULES)
MADE = f"made from  {T.BOARD} on commit {'a' * 40}"


def board(body, rules=RULES):
    return f"Everybody: this file names you.\n\n```text\n{rules}\nadd      2026-01-01: WO-NEWS, Grok to do\n```\n\n{body}\n"


class Case(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / T.BOARD).parent.mkdir(parents=True)

    def put(self, text):
        (self.root / T.BOARD).write_text(text, encoding="utf-8")

    def go(self, write, made=MADE):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = T.run(self.root, write, made)
        return code, out.getvalue()

    def lst(self, f):
        return self.root / T.OUT / f"{f}.md"

    def opened(self, f):
        return self.lst(f).read_text(encoding="utf-8").split("## Open\n")[1]


class Parsing(Case):
    def test_open_and_finished(self):
        self.put(board("## Grok to do\n```text\n"
                       "Grok to do | WO-A | one\n           | two\n"
                       "~~Grok to do | WO-B | gone~~\n~~           | gone too~~ RETURNED\n   detail under a finished line\n"
                       "Grok look | WO-C | three\n```\n## Kimi to do\nKimi to do    | WO-D | four\n"))
        self.assertEqual(self.go(True)[0], 0)
        self.assertEqual(self.opened("Grok"), "```text\nGrok to do | WO-A | one\n           | two\nGrok look | WO-C | three\n"
                                              "```\n\nEND OF LIST: Grok, 2 open\n")
        self.assertIn("open       2 (1 to do, 1 look)", self.lst("Grok").read_text())
        self.assertIn("WO-D", self.opened("Kimi"))
        self.assertNotIn("WO-D", self.opened("Grok"))
        self.assertIn("Nothing is open for you.", self.opened("Luna"))

    def test_struck_part_of_an_open_order(self):
        self.put(board("Grok to do | WO-A | one\n~~           | part one~~\n~~           | part two~~ held, see below\n"
                       "           | part three\n"))
        self.go(True)
        o = self.opened("Grok")
        self.assertNotIn("part one", o)
        self.assertIn("part two~~ held", o)
        self.assertIn("part three", o)

    def test_label_wins_over_section(self):
        self.put(board("## Kimi to do\nGrok to do | WO-A | in the wrong section\n"))
        self.go(True)
        self.assertIn("WO-A", self.opened("Grok"))
        self.assertNotIn("WO-A", self.opened("Kimi"))

    def test_standing_line_is_a_rule_and_not_counted(self):
        self.put(board("Grok to do | EVERY ORDER, standing | take many\n           | stays up\nGrok to do | WO-A | one\n"))
        self.go(True)
        t = self.lst("Grok").read_text()
        self.assertIn("open       1 (1 to do, 0 look)", t)
        self.assertEqual(t.count("EVERY ORDER, standing"), 1)
        self.assertNotIn("EVERY ORDER", self.opened("Grok"))

    def test_rules_once_and_no_news(self):
        self.put(board("Grok to do | WO-A | one\n"))
        self.go(True)
        t = self.lst("Grok").read_text()
        for k in T.RULES:
            self.assertEqual(t.count(f"more of rule {k}\n"), 1)
        self.assertNotIn("WO-NEWS", t)

    def test_section_rules(self):
        self.put(board("## Manus to do\nhow      Manus names its model\n         (no items yet)\n"
                       "## Link-readers (x)\nwhy      links\n## GPT to do\nnote     old news\nGPT to do | WO-A | one\n"))
        self.go(True)
        self.assertIn("names its model", self.lst("Manus").read_text())
        self.assertNotIn("no items yet", self.lst("Manus").read_text())
        self.assertIn("why      links", self.lst("Jais").read_text())
        self.assertNotIn("links", self.lst("GPT").read_text().split("## Rules")[1])
        self.assertNotIn("old news", self.lst("GPT").read_text())


class Failing(Case):
    def fail_after(self, change, says):
        self.put(board("Grok to do | WO-A | one\nKimi look | WO-B | two\n"))
        self.assertEqual(self.go(True)[0], 0)
        self.assertEqual(self.go(False)[0], 0)
        change()
        code, out = self.go(False)
        self.assertEqual(code, 1, out)
        self.assertIn(says, out)

    def edit(self, f, a, b):
        p = self.lst(f)
        t = p.read_text(encoding="utf-8")
        self.assertIn(a, t)
        p.write_text(t.replace(a, b, 1), encoding="utf-8")

    def test_board_changed(self):
        self.fail_after(lambda: self.put(board("Grok to do | WO-A | one\nGrok to do | WO-Z | new\nKimi look | WO-B | two\n")),
                        "Grok.md doesn't match the board")

    def test_line_struck_on_the_board(self):
        self.fail_after(lambda: self.put(board("~~Grok to do | WO-A | one~~\nKimi look | WO-B | two\n")), "Grok.md doesn't match")

    def test_hand_edit(self):
        self.fail_after(lambda: self.edit("Kimi", "two", "2"), "Kimi.md doesn't match")

    def test_cut_off(self):
        self.fail_after(lambda: self.edit("Kimi", "END OF LIST: Kimi, 1 open\n", ""), "Kimi.md doesn't match")

    def test_line_ends_changed(self):
        self.fail_after(lambda: self.lst("Kimi").write_bytes(self.lst("Kimi").read_bytes().replace(b"\n", b"\r\n")), "Kimi.md")

    def test_missing(self):
        self.fail_after(lambda: self.lst("Aisha").unlink(), "Aisha.md is missing")

    def test_extra_file(self):
        self.fail_after(lambda: self.lst("Claude").write_text("x"), "Claude.md is no family's list")

    def test_no_commit_named(self):
        self.fail_after(lambda: self.edit("Kimi", "a" * 40, "soon"), "doesn't name the commit")

    def test_misspelled_label_stops_both(self):
        self.put(board("Grok todo | WO-A | one\n"))
        for w in (True, False):
            code, out = self.go(w)
            self.assertEqual(code, 1)
            self.assertIn("looks like a family's label", out)
        self.assertFalse((self.root / T.OUT).exists())

    def test_rule_line_gone(self):
        self.put(board("Grok to do | WO-A | one\n", RULES.replace("name     ", "names    ")))
        self.assertEqual(self.go(True)[0], 1)

    def test_unknown_family_is_said_and_not_failed(self):
        self.put(board("Repo-access family to do | WO-A | anybody\n"))
        code, out = self.go(True)
        self.assertEqual(code, 0)
        self.assertIn("names no single family", out)


class Writing(Case):
    def test_only_changed_lists_are_rewritten(self):
        self.put(board("Grok to do | WO-A | one\nKimi look | WO-B | two\n"))
        self.go(True)
        before = self.lst("Grok").read_bytes()
        self.put(board("Grok to do | WO-A | one\nKimi look | WO-B | three\n"))
        _, out = self.go(True, MADE.replace("a" * 40, "b" * 40))
        self.assertIn("Kimi.md", out)
        self.assertNotIn("Grok.md", out)
        self.assertEqual(self.lst("Grok").read_bytes(), before)
        self.assertIn("b" * 40, self.lst("Kimi").read_text())
        self.assertEqual(self.go(False)[0], 0)


class RealBoard(unittest.TestCase):
    def test_second_count(self):
        """Every open label line of the board is on its own family's list, once, and on no other list."""
        root = Path(__file__).resolve().parents[1]
        text = (root / T.BOARD).read_text(encoding="utf-8")
        parsed = T.parse(text)
        self.assertEqual(parsed[5], [])
        lists = {f: T.render(f, parsed, MADE).split("## Open\n")[1].split("\n") for f in T.FAMILIES}
        for f in T.FAMILIES:
            want = [x for x in text.split("\n") if re.match(rf"{f} (to do|look)\b", x) and "EVERY ORDER, standing" not in x]
            got = [x for x in lists[f] if re.match(r"\w+ (to do|look)\b", x)]
            self.assertEqual(got, want, f)
            on_board = set(text.split("\n"))
            for x in lists[f]:
                self.assertTrue(x in on_board or x.startswith(("END OF LIST", "Nothing is open")), x)


if __name__ == "__main__":
    unittest.main()
