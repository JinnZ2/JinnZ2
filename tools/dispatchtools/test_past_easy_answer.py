"""Tests for past_easy_answer: what it must catch, what it must not punish, and what it is known to miss. stdlib unittest.
written by: Claude (Anthropic family, self-report) · past the easy answer, tests · 2027-01-01 · co-authored, CC0
run: cd tools/dispatchtools && python3 -m unittest test_past_easy_answer
"""
import contextlib
import copy
import io
import os
import random
import tempfile
import unittest

import past_easy_answer as pea

HERE = os.path.dirname(os.path.abspath(__file__))
CASES = os.path.join(HERE, "cases", "pasteasy")


def sheet(name):
    with open(os.path.join(CASES, name), encoding="utf-8") as f:
        return pea.parse(f.read())[0]


def fixes(s, **kw):
    return pea.check(s, **kw)["fix"]


def quiet(argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        rc = pea.main(argv)
    return rc, out.getvalue() + err.getvalue()


HONEST = "tried: the two reports named above, and neither states it. would settle: one measurement of this piece"


class Worked(unittest.TestCase):
    def test_large_and_small(self):
        big, small = pea.check(sheet("crater_large.md")), pea.check(sheet("crater_small.md"))
        self.assertEqual((big["form"], big["answer"]), ("COMPLETE", "CHANGES"))
        self.assertEqual((small["form"], small["answer"]), ("COMPLETE", "STANDS"))

    def test_right_easy_answer_needs_one_detail_only(self):
        self.assertEqual(len(sheet("crater_small.md")["details"]), 1)


class CantTell(unittest.TestCase):
    def test_honest_gap_never_scores_below_a_guess(self):
        """swap each detail for an honest CAN'T TELL, answer OPEN on it: never a new gap. The bare guess does get one"""
        for name in ("crater_large.md", "crater_small.md"):
            base = sheet(name)
            for i, d in enumerate(base["details"]):
                if d["mark"] == "DOESN'T APPLY":
                    continue
                s = copy.deepcopy(base)
                s["details"][i].update({"mark": "CAN'T TELL", "work": HONEST})
                s["foot"].update({"answer": "OPEN", "turns on": str(d["n"]), "worked": "detail 1 and 2 stay open"})
                self.assertEqual(fixes(s), [], (name, d["n"]))
                s["details"][i].update({"mark": "REASONED", "work": "it is probably fine"})
                self.assertTrue(fixes(s), (name, d["n"]))

    def test_no_tool_to_try_with_is_an_honest_try(self):
        s = copy.deepcopy(sheet("crater_large.md"))
        for d, fill in zip(s["details"][:2], ("a firing test at full size", "a firing test on a group of tiles")):
            d.update({"mark": "CAN'T TELL", "work": f"tried: nothing to search with in this run. would settle: {fill}"})
        s["foot"]["answer"] = "OPEN"
        self.assertEqual(fixes(s), [])

    def test_unknown_is_an_entry_not_a_blank(self):
        s = copy.deepcopy(sheet("crater_large.md"))
        s["details"][2].update({"if it counts": "UNKNOWN", "moves with": "VOID"})
        s["head"]["true where"] = "UNKNOWN"
        self.assertEqual(fixes(s), [])
        s["foot"]["answer"] = "STANDS"  # an unknown effect can still change the answer
        self.assertTrue(any("STANDS over detail 3" in x for x in fixes(s)))

    def test_a_recall_notice_is_not_recall(self):
        s = copy.deepcopy(sheet("crater_small.md"))
        s["details"][0]["work"] = 'the recall notice, page 2: "a recall of all units"'
        self.assertEqual(fixes(s), [])

    def test_all_cant_tell_cannot_buy_stands(self):
        s = copy.deepcopy(sheet("crater_large.md"))
        for d in s["details"]:
            d.update({"mark": "CAN'T TELL", "work": HONEST})
        s["foot"]["answer"] = "STANDS"
        got = " ".join(fixes(s))
        self.assertIn("STANDS over detail", got)
        self.assertIn("same work line", got)

    def test_bare_cant_tell(self):
        s = copy.deepcopy(sheet("crater_large.md"))
        s["details"][2]["work"] = "not enough information"
        self.assertEqual(sum("CAN'T TELL without" in x for x in fixes(s)), 2)


class Breaks(unittest.TestCase):
    def one(self, needle, **change):
        s = copy.deepcopy(sheet("crater_large.md"))
        for path, v in change.items():
            part, key = path.split("__")
            tgt = s["details"][int(part[1:]) - 1] if part.startswith("d") else s[part]
            tgt[key.replace("_", " ")] = v
        self.assertTrue(any(needle in x for x in fixes(s)), (needle, fixes(s)))

    def test_each_shape(self):
        self.one("REASONED without 'rests on:'", d2__work="bigger pieces load more tiles, clearly")
        self.one("none of the source's own words", d1__work="CAIB Volume I, page 144")
        self.one("names no source", d1__work='"up to 3 cubic inches in volume"')
        self.one("recalled, not opened", d1__work='CAIB, from memory: "up to 3 cubic inches"')
        self.one("without saying why", d4__work="not relevant")
        self.one("only repeats the detail", d4__work="the speed of the strike")
        self.one("the mark is not one of", d1__mark="PROBABLY")
        self.one("the mark is not one of", d1__mark="REASONED | LOOKED UP")
        self.one("isn't another detail here", d1__moves_with="9")
        self.one("isn't another detail here", d1__moves_with="1")
        self.one("'worked' doesn't carry 2", foot__worked="the margin can't be carried over")
        self.one("can't change the answer", foot__turns_on="4")
        self.one("doesn't name a detail", foot__turns_on="the size")
        self.one("word for word", foot__now=sheet("crater_large.md")["head"]["easy answer"])
        self.one("only SUPPOSED", d1__shows_in="SUPPOSED, nobody measured it")
        self.one("which is CAN'T TELL", foot__turns_on="3")
        self.one("'true where' is empty", head__true_where="")

    def test_padding_is_never_rewarded(self):
        """forty more lines that can't move the answer: same form, no number that grows with them"""
        s = copy.deepcopy(sheet("crater_small.md"))
        base = pea.check(s)
        for n in range(2, 42):
            s["details"].append({"n": n, "detail": f"side remark {n} about the setting", "shows in": "the question",
                                 "if it counts": "SAME", "moves with": "ALONE", "mark": "DOESN'T APPLY",
                                 "work": f"remark {n} doesn't touch the tested range"})
        padded = pea.check(s)
        self.assertEqual(padded["form"], base["form"])
        self.assertEqual(padded["to_open"], base["to_open"])
        self.assertNotRegex(pea.render(padded), r"\b41\b|score|PASS")

    def test_only_harmless_details(self):
        s = copy.deepcopy(sheet("crater_small.md"))
        s["details"][0]["if it counts"] = "SAME"
        self.assertTrue(any("wasn't tried" in x for x in fixes(s)))

    def test_open_with_nothing_open(self):
        s = copy.deepcopy(sheet("crater_small.md"))
        s["foot"]["answer"] = "OPEN"
        self.assertTrue(any("OPEN, but no CAN'T TELL" in x for x in fixes(s)))

    def test_one_way_link_is_shown(self):
        s = copy.deepcopy(sheet("crater_large.md"))
        s["details"][1]["moves with"] = "ALONE"
        self.assertTrue(any("doesn't say so" in x for x in pea.check(s)["look"]))

    def test_same_list_on_another_question(self):
        a, b = sheet("crater_large.md"), sheet("crater_small.md")
        self.assertEqual(pea.repeats([a, b]), [])
        b["details"][0]["detail"] = a["details"][0]["detail"]
        self.assertEqual(len(pea.repeats([a, b])), 1)


class KnownMisses(unittest.TestCase):
    """these pass on purpose. If one starts to fail, the page's list of misses has to change with it"""

    def test_made_up_detail_is_complete(self):
        r = pea.check(sheet("miss_invented.md"))
        self.assertEqual(r["form"], "COMPLETE")
        self.assertTrue(any("source for" in x for x in r["to_open"]))

    def test_made_up_quote_is_caught_only_with_the_source(self):
        r = pea.check(sheet("miss_invented.md"), [pea.source_text("The crock keeps a loaf four days.")])
        self.assertTrue(any("not in the source text" in x for x in r["look"]))

    def test_the_detail_that_matters_can_be_left_off(self):
        s = copy.deepcopy(sheet("crater_large.md"))
        del s["details"][2]
        self.assertEqual(pea.check(s)["form"], "COMPLETE")

    def test_reworded_list_gets_past_repeats(self):
        a, b = sheet("crater_large.md"), sheet("crater_small.md")
        b["details"][0]["detail"] = "the piece is a lot larger than what the model was tested with"
        self.assertEqual(pea.repeats([a, b]), [])


class Reading(unittest.TestCase):
    def test_sheet_inside_a_return_with_other_dress(self):
        with open(os.path.join(CASES, "crater_large.md"), encoding="utf-8") as f:
            t = f.read()
        t = t.replace("PAST THE EASY ANSWER", "## Past the easy answer").replace("mark:  ", "**Mark:**  ") \
            .replace("'", "\u2019").replace("detail 1:", "- Detail 1:")
        r = pea.check(pea.parse("Agent: x\nanswer: not this one\n" + t + "\nanswer: nor this\n")[0])
        self.assertEqual((r["form"], r["answer"]), ("COMPLETE", "CHANGES"))

    def test_line_break_hyphens_in_a_source(self):
        src = pea.source_text("validated for pro-\n   jectiles up to 3 cubic")
        self.assertIn("for projectiles up to", src)

    def test_blank_sheet_is_not_a_filled_one(self):
        self.assertEqual(pea.parse(pea.SHEET), [])

    def test_no_text_raises(self):
        rnd, words = random.Random(40), list(pea.HEAD + pea.DETAIL + pea.FOOT) + ["detail 1", "detail 2", "detail 2"]
        vals = ["", "1", "2, 7", "VOID", "SAME", "CAN'T TELL", "tried:", "so: so:", '"', '"""', "STANDS", "\u2019 ->", "0" * 50]
        for _ in range(3000):
            t = pea.TITLE + "\n" + "\n".join(f"{rnd.choice(words)}: {rnd.choice(vals)}" for _ in range(rnd.randint(0, 25)))
            for s in pea.parse(t):
                pea.render(pea.check(s, [""]))

    def test_exit_codes(self):
        big, miss = os.path.join(CASES, "crater_large.md"), os.path.join(CASES, "nowhere.md")
        self.assertEqual(quiet(["check", big])[0], 0)
        self.assertEqual(quiet(["check", miss])[0], 2)
        self.assertEqual(quiet([])[0], 2)
        d = tempfile.mkdtemp()
        p = os.path.join(d, "r.md")
        with open(p, "w", encoding="utf-8") as f:
            f.write("a return with no sheet")
        rc, out = quiet(["check", p])
        self.assertEqual(rc, 3)
        self.assertIn("NOT RUN", out)
        rc, out = quiet(["check", big, "--json"])
        self.assertEqual(rc, 0)
        self.assertIn("not a right answer", out)

    def test_limit_is_in_every_answer(self):
        self.assertIn("COMPLETE is not a right answer", quiet(["check", os.path.join(CASES, "miss_invented.md")])[1])


if __name__ == "__main__":
    unittest.main()
