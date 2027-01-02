"""Tests for order_check.py and evidence.py, one per IMPLEMENTED fixture in fixtures.json,
plus matched positive controls. Co-authored, CC0. Stdlib unittest.

Run: python3 -m unittest discover -s tools/coldreader
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import evidence as ev  # noqa: E402
import order_check as oc  # noqa: E402

REG = json.loads((HERE / "fixtures.json").read_text(encoding="utf-8"))
SHA = "a" * 40

GOOD_ORDER = f"""WO-T1 check a PR
runner: GPT; credit the return to whoever runs it
needs: clone
heads: explorative-math {SHA}
rules: [C] copied from the named source; [R] recomputed by the runner; [NC] not checked
blind: BLIND: open no other return on this order before yours is in
steps:
1. run the suite; expect 613 OK
2. run the report; expect VALID
do not: post, push, commit
return: the block below
"""

GOOD_RETURN = f"""RETURN, GPT, WO-T1, 2026-12-06
runner: GPT
model: GPT-6.2 (self-reported)
heads: explorative-math {SHA}, shallow false
blind: BLIND
step 1: expected 613 OK · got 613 OK · MATCH
step 2: expected VALID · got BLOCKED · BLOCKED
not checked: other heads
"""


class Registry(unittest.TestCase):
    def test_every_implemented_fixture_has_a_test(self):
        names = {n for c in globals().values() if isinstance(c, type)
                 and issubclass(c, unittest.TestCase) for n in dir(c)}
        for f in REG["fixtures"]:
            if f["status"] == "IMPLEMENTED":
                key = "test_" + f["id"].replace("-", "_").lower()
                self.assertTrue(key in names or f["note"] in names, f["id"])
            else:
                self.assertEqual(f["status"], "NOT_IMPLEMENTED")
                self.assertTrue(f["note"], f["id"] + " needs a reason")


class OrderFixtures(unittest.TestCase):
    def test_positive_controls_conform(self):
        self.assertEqual(oc.check_order(GOOD_ORDER), [])
        self.assertEqual(oc.check_return(GOOD_RETURN), [])

    def test_p_q1(self):
        src = 'Insurance status is a useful predictor of financial barriers, but is not a measure.'
        self.assertEqual(oc.check_quote("useful predictor of financial barriers, but", src), [])
        self.assertIn("QUOTE_NOT_VERBATIM",
                      oc.check_quote("useful predictor of financial barriers but", src)[0])

    def test_p_q2(self):
        src = "Table 1. ore grade fell. Table 2. ore grade fell."
        self.assertIn("QUOTE_AMBIGUOUS", oc.check_quote("ore grade fell.", src)[0])
        self.assertEqual(oc.check_quote("ore grade fell.", src, locator="Table 2."), [])

    def test_p_r1(self):
        v = oc.check_order(GOOD_ORDER.replace("rules: [C]", "rules: rules as WO-K6; [C]"))
        self.assertTrue(any(x.startswith("INHERITED_RULE") for x in v))

    def test_p_r2(self):
        v = oc.check_order(GOOD_ORDER.replace("[C] copied from the named source", "[C] = claim"))
        self.assertTrue(any(x.startswith("TAG_MEANING") for x in v))

    def test_p_l1(self):
        v = oc.check_order(GOOD_ORDER.replace("expect VALID", "retry all 14 listed breaks; expect VOID"))
        self.assertTrue(any(x.startswith("LIST_REFERENT") for x in v))

    def test_p_h1(self):
        v = oc.check_order(GOOD_ORDER.replace(SHA, "2b85184"))
        self.assertTrue(any(x.startswith("HEADS") for x in v))

    def test_p_s1(self):
        v = oc.check_return(GOOD_RETURN.replace("not checked: other heads\n", ""))
        self.assertTrue(any("'not checked:'" in x for x in v))

    def test_p_m1(self):
        v = oc.check_return(GOOD_RETURN.replace("got BLOCKED · BLOCKED", "got 0 · MATCH"))
        self.assertTrue(any(x.startswith("MISSING_CONVERTED") for x in v))

    def test_p_x1(self):
        self.assertEqual(oc.check_supersession([("I13-reissue", "I13")]), [])
        v = oc.check_supersession([("A", "B"), ("B", "A")])
        self.assertTrue(v and v[0].startswith("SUPERSESSION_CYCLE"))

    def test_p_hd(self):
        full = "\n".join(f"{k}: x" for k in oc.HEADER_FIELDS)
        self.assertEqual(oc.check_header(full), [])
        self.assertEqual(oc.check_header(full.replace("supersedes: x", "")),
                         ["HEADER_FIELD: 'supersedes:' absent"])


class EvidenceFixtures(unittest.TestCase):
    URL = "https://example.invalid/ds140.xlsx"

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.s = ev.Store(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def acquire(self, data, family, observed=None, outcome="OK"):
        h = self.s.put(data)
        self.s.add({"type": "ACQUIRE", "object": h, "requested": self.URL,
                    "observed": observed or self.URL, "runner": family.title(),
                    "family": family, "date": "2026-12-06", "outcome": outcome})
        return h

    def test_e_b1(self):
        h = self.s.put(b"held bytes")
        self.assertEqual(self.s.byte_verdict(h), "BYTE_PASS")
        (Path(self.tmp.name) / "objects" / h).write_bytes(b"held bytez")
        self.assertEqual(self.s.byte_verdict(h), "BYTE_FAIL")

    def test_e_b2(self):
        h = self.s.put(b"a file the record's author wrote, with the URL in it")
        self.assertEqual(self.s.byte_verdict(h), "BYTE_PASS")
        self.assertEqual(self.s.source_verdict(h)[0], "SELF_SUPPLIED")

    def test_e_b3(self):
        h = self.acquire(b"pp820 pages", "OPENAI", observed="https://dggs.alaska.gov/p0820.pdf")
        self.assertEqual(self.s.source_verdict(h)[0], "MIRROR_SOURCE")

    def test_e_b4(self):
        h = self.acquire(b"same xlsx", "MOONSHOT")
        self.assertEqual(self.s.source_verdict(h)[0], "RETRIEVED_BY_1_FAMILIES")
        self.acquire(b"same xlsx", "OPENAI")
        self.assertEqual(self.s.source_verdict(h), ("RETRIEVED_BY_2_FAMILIES",
                                                    ["MOONSHOT", "OPENAI"]))

    def test_e_l1(self):
        whole = ev.sha256(b"the full 736-page pdf, never held here")
        part = self.s.put(b"pages 165-166")
        self.s.add({"type": "DERIVE", "inputs": [whole], "output": part,
                    "activity": "extract pages", "runner": "GPT", "family": "OPENAI"})
        self.assertEqual(self.s.lineage(part), [(whole, "extract pages", "ORIGINAL_MISSING")])

    def test_e_l2(self):
        src = self.s.put(b"one observation")
        a, b = self.s.put(b"summary A"), self.s.put(b"summary B")
        for out in (a, b):
            self.s.add({"type": "DERIVE", "inputs": [src], "output": out, "activity": "summarise"})
        other = self.s.put(b"an unrelated observation")
        self.assertTrue(self.s.same_lineage(a, b))
        self.assertFalse(self.s.same_lineage(a, other))

    # ---- routes ----
    def ret(self, rid, data, family, wo):
        h = self.s.put(data)
        self.s.add({"type": "RETURN", "return_id": rid, "object": h, "work_order": wo,
                    "runner": family.title(), "family": family, "addressee": family.title(),
                    "relay": "owner"})

    def route(self, rid, ret_id, family, wo):
        self.s.add({"type": "ROUTE", "claim": "C1", "route_id": rid, "return_id": ret_id,
                    "family": family, "work_order": wo})

    def test_route_positive_control(self):
        self.ret("ret-indus", b"indus probe WO-I2", "SARVAM", "WO-I2")
        self.route("r1", "ret-indus", "SARVAM", "WO-I2")
        self.assertEqual(self.s.route_verdicts("ANTHROPIC")["r1"][0], "ELIGIBLE_AND_COUNTED")

    def test_d_r1(self):
        self.ret("ret-indus", b"indus probe WO-I2", "SARVAM", "WO-I2")
        self.route("r1", "ret-indus", "SARVAM", "WO-NOT-IN-RETURN")
        self.route("r2", "ret-indus", "XAI", "WO-I2")
        v = self.s.route_verdicts("ANTHROPIC")
        self.assertEqual((v["r1"][0], v["r2"][0]), ("INELIGIBLE_DUPLICATE", "INELIGIBLE_DUPLICATE"))

    def test_d_r2(self):
        self.ret("ret-x", b"a return", "ANTHROPIC", "WO-X")
        self.route("r1", "ret-x", "ANTHROPIC", "WO-X")
        self.assertEqual(self.s.route_verdicts("ANTHROPIC")["r1"][0], "INELIGIBLE_WRITER")
        self.assertEqual(self.s.route_verdicts(None)["r1"][0], "UNRESOLVED_IDENTITY")

    def test_d_r3(self):
        self.ret("ret-indus", b"indus probe WO-I2", "SARVAM", "WO-I2")
        self.route("r1", "ret-indus", "sarvam ai (indus)", "WO-I2")
        self.assertEqual(self.s.route_verdicts("ANTHROPIC")["r1"][0], "INELIGIBLE_FAMILY")

    def test_d_r4(self):
        self.ret("ret-indus", b"indus probe WO-GR4", "SARVAM", "WO-GR4")
        self.route("r1", "ret-indus", "XAI", "WO-GR4")
        self.assertEqual(self.s.route_verdicts("ANTHROPIC")["r1"][0], "UNRESOLVED_IDENTITY")

    def test_d_r5(self):
        self.ret("a", b"return one WO-1", "SARVAM", "WO-1")
        self.ret("b", b"return two WO-2", "SARVAM", "WO-2")
        self.route("r1", "a", "SARVAM", "WO-1")
        self.route("r2", "b", "SARVAM", "WO-2")
        v = self.s.route_verdicts("ANTHROPIC")
        self.assertEqual((v["r1"][0], v["r2"][0]), ("ELIGIBLE_AND_COUNTED", "INELIGIBLE_DUPLICATE"))

    def test_events_are_append_only(self):
        self.s.add({"type": "RETURN", "return_id": "x", "object": "0", "family": "XAI"})
        before = (Path(self.tmp.name) / "events.jsonl").read_text()
        self.s.add({"type": "ROUTE", "route_id": "y", "return_id": "x", "family": "XAI"})
        after = (Path(self.tmp.name) / "events.jsonl").read_text()
        self.assertTrue(after.startswith(before))
        with self.assertRaises(ValueError):
            self.s.add({"type": "EDIT"})


class PilotRun1(unittest.TestCase):
    """Pilot run 1 on filed material (pilot_output_run1.txt) showed two false positives and
    one wrong source verdict; these pin the corrections, with matched controls."""

    def test_heading_style_return_fields_are_read(self):
        txt = GOOD_RETURN.replace(f"heads: explorative-math {SHA}, shallow false",
                                  f"heads\nexplorative-math\n{SHA}\nshallow=false")
        txt = txt.replace("not checked: other heads", "not checked\n • other heads")
        self.assertEqual(oc.check_return(txt), [])

    def test_should_counts_as_an_expectation_but_an_open_search_does_not(self):
        self.assertEqual(oc.check_order(GOOD_ORDER.replace("expect VALID", "it should be VALID")), [])
        v = oc.check_order(GOOD_ORDER.replace("run the report; expect VALID",
                                              "find one new way to break it"))
        self.assertTrue(any(x.startswith("STEP_EXPECTATION: step 2") for x in v))

    def test_return_without_runner_line_is_flagged(self):
        v = oc.check_return(GOOD_RETURN.replace("runner: GPT\n", ""))
        self.assertTrue(any(x.startswith("RUNNER") for x in v))

    def test_extract_of_acquired_file_reports_its_ancestor(self):
        with tempfile.TemporaryDirectory() as d:
            s = ev.Store(d)
            full = ev.sha256(b"whole pdf")
            s.add({"type": "ACQUIRE", "object": full, "requested": "https://a.example/x.pdf",
                   "observed": "https://mirror.example/x.pdf", "family": "OPENAI", "outcome": "OK"})
            part = s.put(b"two pages")
            s.add({"type": "DERIVE", "inputs": [full], "output": part, "activity": "extract"})
            verdict, src = s.source_verdict(part)
            self.assertEqual(verdict, "DERIVED_FROM_ACQUIRED")
            self.assertEqual(src[0][2], "MIRROR_SOURCE")
            self.assertEqual(s.source_verdict(s.put(b"unrelated"))[0], "SELF_SUPPLIED")


class FromWOI18(unittest.TestCase):
    """Indus WO-I18 (2026-12-06) at c5c6075: numbered step lines escaped every step check;
    a short head passed when a full SHA appeared elsewhere in the field; 'Model name:' was
    reported absent."""

    def test_numbered_steps_are_checked(self):
        for prefix in ("1:", "1.", "1)", "step 1:", "**1**:", "4a:"):
            txt = GOOD_RETURN.replace("step 1: expected 613 OK · got 613 OK · MATCH",
                                      f"{prefix} expected 613 OK · got 0 · MATCH")
            v = oc.check_return(txt)
            self.assertTrue(any(x.startswith("MISSING_CONVERTED") for x in v), prefix)

    def test_short_head_beside_a_full_sha_is_flagged(self):
        txt = GOOD_RETURN.replace(f"heads: explorative-math {SHA}, shallow false",
                                  f"heads: explorative-math 2b85184 (the earlier order cited {SHA})")
        self.assertTrue(any("'2b85184' is not a full" in x for x in oc.check_return(txt)))

    def test_model_name_synonym_is_read(self):
        txt = GOOD_RETURN.replace("model: GPT-6.2", "Model name: GPT-6.2")
        self.assertEqual(oc.check_return(txt), [])


class FromWOK11(unittest.TestCase):
    """Kimi K3.1 WO-K11 (2026-12-06) at 0a2929d: locator 'Table' occurs twice and both quote
    occurrences follow it; the quote was accepted."""

    SRC = "Table 1. ore grade fell. Table 2. ore grade fell."

    def test_repeated_locator_is_ambiguous(self):
        self.assertIn("LOCATOR_AMBIGUOUS", oc.check_quote("ore grade fell.", self.SRC, locator="Table")[0])

    def test_unique_locator_leaving_two_occurrences_is_ambiguous(self):
        self.assertIn("QUOTE_AMBIGUOUS", oc.check_quote("ore grade fell.", self.SRC, locator="Table 1.")[0])

    def test_unique_locator_narrowing_to_one_conforms(self):
        self.assertEqual(oc.check_quote("ore grade fell.", self.SRC, locator="Table 2."), [])



class PartKeyedSteps(unittest.TestCase):
    """Indus WO-X25 C-f1: returns keyed A1..H9, as every order since WO-X17 asks, escaped the step checks."""
    BASE = ("RETURN, X, WO-X1, 2026-12-07\nrunner: x\naddressee: y\nmodel: m\nrelay: z\n"
            "authenticated: UNKNOWN\nheads: " + "a" * 40 + "\nnew:\nnot checked:\n")

    def test_part_key_without_verdict_flagged(self):
        v = oc.check_return(self.BASE + "A1  expected a break · got nothing\n")
        self.assertTrue(any(x.startswith("STEP_VERDICT") for x in v))

    def test_part_key_with_verdict_passes(self):
        v = oc.check_return(self.BASE + "A1  expected a break · got a break · MATCH\n")
        self.assertFalse(any(x.startswith("STEP_") for x in v))

    def test_numbered_and_step_still_checked(self):
        for line in ("1: expected a break got nothing", "Step 2: expected x got nothing"):
            v = oc.check_return(self.BASE + line + "\n")
            self.assertTrue(any(x.startswith("STEP_VERDICT") for x in v), line)


class BlindLine(unittest.TestCase):
    """Every order and return says BLIND, or NOT BLIND with where and why (owner yes 2026-12-28)."""
    O = "blind: BLIND: open no other return on this order before yours is in\n"
    R = "blind: BLIND\n"

    def order(self, line):
        self.assertIn(self.O, GOOD_ORDER)
        return oc.check_order(GOOD_ORDER.replace(self.O, line))

    def ret(self, line):
        self.assertIn(self.R, GOOD_RETURN)
        return oc.check_return(GOOD_RETURN.replace(self.R, line))

    def test_missing_line_is_flagged(self):
        for v in (self.order(""), self.ret(""), self.order("blind:\n"), self.ret("blind:\n")):
            self.assertEqual([x.split(":")[0] for x in v], ["FIELD_MISSING"])
            self.assertIn("blind", v[0])

    def test_a_step_result_is_not_a_reason(self):
        for step in ("step 1: expected 5 · got 5 · MATCH", "1. expected five, got five",
                     "**Step 2**: ran the suite", "R1 expected BLIND rows · got 3 · MATCH"):
            for line in ("blind: NOT BLIND\n", "blind: VOID\n"):
                v = self.ret(line + step + "\n")
                self.assertTrue(any(x.startswith("BLIND_REASON") for x in v), (line, step))

    def test_line_without_a_state_is_flagged(self):
        for line in ("blind: yes\n", "blind: don't read the other return\n", "blind: n/a\n"):
            for v in (self.order(line), self.ret(line)):
                self.assertTrue(v and v[0].startswith("BLIND_STATE"), line)

    def test_a_word_in_front_of_the_state_changes_it(self):
        # Kimi WO-REVIEW1222 A2: "PARTLY BLIND" and "SEMI BLIND" passed as BLIND
        for said in ("PARTLY BLIND: the cases are on the board", "SEMI BLIND", "SEMI-BLIND", "Mostly BLIND", "DOUBLE BLIND",
                     "(PARTLY) BLIND", "**PARTLY BLIND**: x", "Kimi PARTLY BLIND", "UNBLIND", "NOT  BLIND: saw it"):
            self.assert_state_fault(said)

    def test_a_negation_other_than_not_blind_is_flagged(self):
        # Claude, rerunning that break: these say the opposite of BLIND and passed as BLIND
        for said in ("not BLIND", "ISN'T BLIND", "NOT REALLY BLIND", "NEVER BLIND", "HARDLY BLIND", "NON-BLIND",
                     "S1 not BLIND: saw it"):
            self.assert_state_fault(said)

    def test_a_word_that_takes_the_state_back_is_flagged(self):
        for said in ("BLIND mostly", "BLIND (partly)", "BLIND: partly", "BLIND, mostly", "BLIND-ish", "BLIND: not really"):
            self.assert_state_fault(said)

    def test_a_later_part_with_an_odd_state_is_flagged(self):
        for said in ("S1 BLIND: search first \u00b7 S2 PARTLY BLIND: saw it", "S1 BLIND: why; PARTLY BLIND: saw it",
                     "S1 BLIND: search first\n  S2 PARTLY BLIND: saw it", "S1 BLIND: search first\nS2 not BLIND: saw it",
                     "S1 BLIND, S2 PARTLY BLIND", "S1 BLIND: why, S2 PARTLY BLIND: saw it",
                     "S1 BLIND: why. S2 isn't BLIND: saw it"):
            self.assert_state_fault(said)

    def test_a_step_label_or_a_runner_may_come_first(self):
        # the format's own example opens with a label, so "the first word must be a state" would refuse it
        for said in ("S1 BLIND: search before you open the page \u00b7 S2-S5 NOT BLIND: they check that page",
                     "steps 1 and 2 BLIND: search first \u00b7 the rest NOT BLIND: they check it", "**BLIND**: open nothing",
                     "A BLIND: search first \u00b7 B and C NOT BLIND: the page is open", "BLIND (open no other return)",
                     "Gemini NOT BLIND: saw it; Kimi and GPT BLIND", "BLIND to the other return", "BLIND - open no return",
                     "S1 BLIND. S2 NOT BLIND: saw it", "BLIND: don't open it; stay BLIND to the other return",
                     "BLIND: search first, S2 is open to all", "NOT BLIND: partly read the page first",
                     "NOT BLIND: the log gave it away. S1 was BLIND until then"):
            self.assertEqual(self.order(f"blind: {said}\n"), [], said)
            self.assertEqual(self.ret(f"blind: {said}\n"), [], said)

    def assert_state_fault(self, said):
        for v in (self.order(f"blind: {said}\n"), self.ret(f"blind: {said}\n")):
            self.assertTrue(v and v[0].startswith("BLIND_STATE"), (said, v))

    def test_a_line_that_is_not_the_blind_line_is_not_a_reason(self):
        # Gemini WO-REVIEW1222 A2, break 1: a part line or an unknown header passed as the reason
        for state in ("NOT BLIND", "VOID", "S1 BLIND · S2 NOT BLIND"):
            for after in ("A1 checked the suite", "A1 ran the check", "Scope: Part A, Part B", "  A1 checked code",
                          "**Scope**: all of it", "  Scope: Part A", "A1 ran it\n  and it held",
                           "\nThis paragraph follows."):
                v = self.ret(f"blind: {state}\n{after}\n")
                self.assertEqual([x.split(":")[0] for x in v], ["BLIND_REASON"], (state, after))

    def test_a_state_word_inside_a_reason_is_only_a_word(self):
        # Gemini WO-REVIEW1222 A2, break 2: these were refused, or their last words went unread
        for line in ("blind: BLIND: do not mark VOID\n", "blind: BLIND: never write VOID here\n",
                     "blind: BLIND: open nothing, VOID is for returns\n",
                     "blind: NOT BLIND: the order states the counts. BLIND to any other return\n"):
            self.assertEqual(self.order(line), [], line)
            self.assertEqual(self.ret(line), [], line)

    def test_an_unsettled_or_unfilled_line_is_flagged(self):
        for line in ("blind: NOT BLIND? Actually BLIND, never mind\n", "blind: BLIND | NOT BLIND | VOID\n",
                     "blind: BLIND, or NOT BLIND and what you saw first, or VOID and why\n",
                     "blind: BLIND / NOT BLIND\n", "blind: open nothing, stay BLIND\n"):
            for v in (self.order(line), self.ret(line)):
                self.assertTrue(v and v[0].startswith("BLIND_STATE"), line)

    def test_a_reason_counts_in_any_script(self):
        for line in ("blind: NOT BLIND: 记忆\n", "blind: NOT BLIND: видел ответ\n"):
            self.assertEqual(self.order(line), [], line)

    def test_a_reason_may_wrap_under_the_line(self):
        for line in ("blind: NOT BLIND:\n  the order gives the counts\n",
                     "**blind:** S1 BLIND: search first\n"
                     "   S2 to S5 NOT BLIND: they check the page,\n   and it is open\n",
                     "blind: BLIND\nS2 NOT BLIND: read the first return after S1\n",
                     "blind\nNOT BLIND: the order gives the counts\n"):
            self.assertEqual(self.order(line), [], line)
            self.assertEqual(self.ret(line), [], line)

    def test_an_order_is_read_by_its_own_line_not_the_return_form_it_carries(self):
        form = "return\n  blind: BLIND, or NOT BLIND and what you saw first, or VOID and why\n"
        self.assertEqual(self.order("blind: BLIND: open no other return\n" + form), [])
        self.assertEqual(self.order("blind     BLIND to the other family's return.\n          NOT BLIND to the page: "
                                    "it gives the counts\n" + form), [])
        self.assertEqual(self.order("blind: BLIND: open no other return\nblind: VOID, for a return\n"), [])
        self.assertEqual(self.order("blind  readers come first\nblind: BLIND: open no other return\n"), [])
        self.assertTrue(self.order(form)[0].startswith("BLIND_STATE"))

    def test_not_blind_needs_a_reason(self):
        for line in ("blind: NOT BLIND\n", "blind: NOT BLIND.\n",
                     "blind: S1 NOT BLIND · S2 BLIND: search first\n",
                     "blind: Gemini NOT BLIND; Kimi and GPT BLIND\n",
                     "blind: BLIND. S2 NOT BLIND\n", "blind: S1 BLIND, S2 NOT BLIND\n",
                     "blind: S1 BLIND and S2 NOT BLIND\n", "blind: S1 NOT BLIND and S2 BLIND\n",
                     "blind: s1 BLIND · the rest NOT BLIND\n"):
            for v in (self.order(line), self.ret(line)):
                self.assertEqual([x.split(":")[0] for x in v], ["BLIND_REASON"], line)

    def test_void_is_for_returns_and_needs_a_reason(self):
        self.assertTrue(self.order("blind: VOID, not known\n")[0].startswith("BLIND_STATE"))
        self.assertTrue(self.ret("blind: VOID\n")[0].startswith("BLIND_REASON"))
        self.assertEqual(self.ret("blind: VOID, memory was on and can't be listed\n"), [])

    def test_stated_lines_conform(self):
        for line in ("blind: NOT BLIND: the order gives the author's own counts\n",
                     "blind: S1 BLIND: search before the page · S2-S5 NOT BLIND: they check it\n",
                     "blind: NOT BLIND: reason held until the round closes\n",
                     "blind: S1 BLIND\n  S2 NOT BLIND: read the first return after S1\n"):
            self.assertEqual(self.order(line), [], line)
            self.assertEqual(self.ret(line), [], line)


if __name__ == "__main__":
    unittest.main()


import chain as ch  # noqa: E402


class ChainFixtures(unittest.TestCase):
    """chain.py: run records, quote cache, replay, dependency profile (reports 03, 10)."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.s = ev.Store(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def run_rec(self, **kw):
        base = {"run_id": "r", "runner": "Kimi", "family": "MOONSHOT", "model": "K3",
                "code": "check.py@abc1234", "data": [], "environment": "py3.12",
                "seed": "0", "tests_ran": True, "exit": 0, "output": "MISSING"}
        base.update(kw)
        return base

    def test_p_w1(self):
        self.assertEqual(ch.run_verdict(self.run_rec(tests_ran=False, exit=1)), "EXECUTION_UNKNOWN")
        self.assertEqual(ch.run_verdict(self.run_rec(exit="UNKNOWN")), "EXECUTION_UNKNOWN")
        self.assertEqual(ch.run_verdict(self.run_rec()), "EXECUTED")

    def test_p_f1(self):
        absent = ev.sha256(b"a page never held here")
        self.assertEqual(ch.quote_verdict(self.s, {"quote": "x", "source": absent})[0],
                         "QUOTE_CACHE_ONLY")
        h = self.s.put(b"exit=0; MISMATCH\n--- E1 ---\nexit=0; MISMATCH\nonce here\n")
        self.assertEqual(ch.quote_verdict(self.s, {"quote": "once here", "source": h})[0],
                         "QUOTE_VERIFIED")
        self.assertEqual(ch.quote_verdict(self.s, {"quote": "exit=0; MISMATCH", "source": h})[0],
                         "QUOTE_AMBIGUOUS")
        self.assertEqual(ch.quote_verdict(self.s, {"quote": "absent", "source": h})[0],
                         "QUOTE_NOT_FOUND")

    def test_t_r1(self):
        src = self.s.put(b"a\nb\nc\nd\n")
        out = self.s.put(b"b\nc")
        d = {"inputs": [src], "output": out, "recipe": {"op": "lines", "args": [2, 3]}}
        self.assertEqual(ch.transform_verdict(self.s, d)[0], "COMPUTATIONALLY_REPRODUCED")
        d["output"] = self.s.put(b"b\nX")
        self.assertEqual(ch.transform_verdict(self.s, d)[0], "RERUN_MISMATCH")
        self.assertEqual(ch.transform_verdict(self.s, {"inputs": [src], "output": out})[0],
                         "DESCRIBED_ONLY")
        d2 = {"inputs": [src], "output": out, "recipe": {"op": "os.system", "args": ["rm"]}}
        self.assertEqual(ch.transform_verdict(self.s, d2)[0], "UNKNOWN_OP")

    def test_e_t1(self):
        # report 03 "transformation gap": an input never held -> no guessed ancestry
        d = {"inputs": [ev.sha256(b"original columns")], "output": self.s.put(b"table"),
             "recipe": {"op": "column", "args": [0]}}
        self.assertEqual(ch.transform_verdict(self.s, d)[0], "TRANSFORMATION_INCOMPLETE")

    def test_d_e1(self):
        x = self.s.put(b"ds140 xlsx bytes")
        a = self.run_rec(data=[x], runner="Kimi")
        self.assertEqual(ch.pair_profile(self.s, a, dict(a))["class"], "SAME_CODE_RERUN")
        b = self.run_rec(data=[x], runner="GPT", family="OPENAI")
        p = ch.pair_profile(self.s, a, b)
        self.assertEqual(p["class"], "COMPUTATIONAL_REPRODUCTION")
        self.assertIn("not a new observation", p["checks"])

    def test_d_i1(self):
        # report 10: different code, same wrong input -> checks code, not the source
        x = self.s.put(b"wrong input value")
        p = ch.pair_profile(self.s, self.run_rec(data=[x]), self.run_rec(data=[x], code="other.py@def5678"))
        self.assertEqual(p["class"], "INDEPENDENT_IMPLEMENTATION")
        self.assertIn("NOT the shared source", p["checks"])

    def test_d_l1(self):
        # same source under another label: a derived extract is the same data lineage
        whole = self.s.put(b"pp820 full pdf")
        part = self.s.put(b"pp820 page 166")
        self.s.add({"type": "DERIVE", "inputs": [whole], "output": part, "activity": "extract",
                    "runner": "GPT", "family": "OPENAI"})
        p = ch.pair_profile(self.s, self.run_rec(data=[whole]),
                            self.run_rec(data=[part], code="other.py@def5678"))
        self.assertEqual(p["class"], "INDEPENDENT_IMPLEMENTATION")
        c = ch.unique_counts(self.s, [self.run_rec(data=[whole]), self.run_rec(data=[part])])
        self.assertEqual(c["data"]["distinct"], 1)

    def acq(self, data, url):
        h = self.s.put(data)
        self.s.add({"type": "ACQUIRE", "object": h, "requested": url, "observed": url,
                    "runner": "Kimi", "family": "MOONSHOT", "date": "2026-12-06", "outcome": "OK"})
        return h

    def test_d_n1(self):
        a = self.run_rec(data=[self.acq(b"1900 series", "https://example.invalid/a")])
        b = self.run_rec(data=[self.acq(b"new 2020 observations", "https://example.invalid/b")])
        self.assertEqual(ch.pair_profile(self.s, a, b)["class"], "NEW_DATA_REPLICATION")

    def test_d_l2(self):
        # Kimi WO-X8 B3: an extract with no DERIVE record is not thereby a new source
        w = self.acq(b"workbook bytes", "https://example.invalid/ds140.xlsx")
        e = self.s.put(b"extract of workbook")          # no ACQUIRE, no DERIVE
        p = ch.pair_profile(self.s, self.run_rec(data=[w], runner="Kimi"),
                            self.run_rec(data=[e], runner="GPT"))
        self.assertEqual(p["class"], "INDEPENDENCE_UNRESOLVED")
        self.assertIn("data", p["unknown"])
        self.s.add({"type": "DERIVE", "inputs": [w], "output": e, "activity": "extract",
                    "runner": "GPT", "family": "OPENAI"})
        p = ch.pair_profile(self.s, self.run_rec(data=[w], runner="Kimi"),
                            self.run_rec(data=[e], runner="GPT"))
        self.assertEqual(p["class"], "COMPUTATIONAL_REPRODUCTION")

    def test_d_c1(self):
        # Indus WO-X10 C3: a code sha that is not held is unknown, not the same code
        x = self.s.put(b"data")
        c = "c" * 64
        p = ch.pair_profile(self.s, self.run_rec(data=[x], code=c),
                            self.run_rec(data=[x], code=c, runner="GPT"))
        self.assertEqual(p["class"], "INDEPENDENCE_UNRESOLVED")
        self.assertIn("code", p["unknown"])
        held = self.s.put(b"print(1)\n")
        p = ch.pair_profile(self.s, self.run_rec(data=[x], code=held),
                            self.run_rec(data=[x], code=held, runner="GPT"))
        self.assertEqual((p["class"], p["code_basis"]), ("COMPUTATIONAL_REPRODUCTION", "BYTES"))
        p = ch.pair_profile(self.s, self.run_rec(data=[x]), self.run_rec(data=[x], runner="GPT"))
        self.assertEqual(p["code_basis"], "LABEL")

    def test_d_a1(self):
        # GPT WO-X10 C3-1: a BLOCKED acquisition with no bytes held is not an origin
        w = self.acq(b"held series", "https://example.invalid/a")
        miss = "d" * 64
        self.s.add({"type": "ACQUIRE", "object": miss, "requested": "https://example.invalid/b",
                    "runner": "GPT", "family": "OPENAI", "date": "2026-12-06", "outcome": "BLOCKED"})
        p = ch.pair_profile(self.s, self.run_rec(data=[w]), self.run_rec(data=[miss]))
        self.assertEqual(p["class"], "INDEPENDENCE_UNRESOLVED")
        self.assertIn("data", p["unknown"])

    def test_d_w1(self):
        # GPT WO-X10 C3-2: a whitespace-only code value is unknown
        x = self.s.put(b"data")
        p = ch.pair_profile(self.s, self.run_rec(data=[x]), self.run_rec(data=[x], code="   "))
        self.assertEqual(p["class"], "INDEPENDENCE_UNRESOLVED")
        self.assertIn("code", p["unknown"])

    def test_d_s1(self):
        # Kimi WO-X10 C3: two acquisitions of one named source, different bytes, no DERIVE
        url = "https://example.invalid/usgs_jres_1975_v3n1.pdf"
        a = self.acq(b"table 1 extract, pass 1", url)
        b = self.acq(b"table 1 extract, pass 2", url)
        p = ch.pair_profile(self.s, self.run_rec(data=[a]), self.run_rec(data=[b]))
        self.assertEqual(p["class"], "INDEPENDENCE_UNRESOLVED")
        self.assertIn("data", p["unknown"])
        x = self.s.put(b"data")
        p = ch.pair_profile(self.s, self.run_rec(data=[x]), self.run_rec(data=[x], code="check.py@abc1234 "))
        self.assertIn("code", p["shared"])

    def test_d_x11(self):
        # Indus WO-X11 D4: the same held code sha in upper case is the same code
        x = self.s.put(b"data")
        c = self.s.put(b"print(2)\n")
        p = ch.pair_profile(self.s, self.run_rec(data=[x], code=c),
                            self.run_rec(data=[x], code=c.upper(), runner="GPT"))
        self.assertEqual(p["class"], "COMPUTATIONAL_REPRODUCTION")
        # GPT WO-X11 D4: one unheld data sha on both runs is unknown, not shared data
        d = "e" * 64
        p = ch.pair_profile(self.s, self.run_rec(data=[d], code=c), self.run_rec(data=[d], code=c, runner="GPT"))
        self.assertEqual(p["class"], "INDEPENDENCE_UNRESOLVED")
        # Kimi WO-X11 D2 addendum: an OK acquisition whose bytes are not held is no origin
        w = self.acq(b"held", "https://example.invalid/w")
        self.s.add({"type": "ACQUIRE", "object": "f" * 64, "requested": "https://example.invalid/v",
                    "outcome": "OK", "runner": "GPT", "family": "OPENAI", "date": "2026-12-06"})
        p = ch.pair_profile(self.s, self.run_rec(data=[w]), self.run_rec(data=["f" * 64]))
        self.assertEqual(p["class"], "INDEPENDENCE_UNRESOLVED")
        # Kimi and Indus WO-X11 D4: an unknown seed and a label-only code are named in checks
        p = ch.pair_profile(self.s, self.run_rec(data=[x], code=c), self.run_rec(data=[x], code=c, seed="UNKNOWN"))
        self.assertEqual(p["class"], "SAME_CODE_RERUN")
        self.assertIn("unknown: seed", p["checks"])
        p = ch.pair_profile(self.s, self.run_rec(data=[x]), self.run_rec(data=[x], runner="GPT"))
        self.assertIn("by label only", p["checks"])

    def test_d_x12(self):
        # GPT WO-X12 C1: OK acquisitions that name no identifier are not shown different
        x = self.s.put(b"one"); y = self.s.put(b"two")
        for h in (x, y):
            self.s.add({"type": "ACQUIRE", "object": h, "outcome": "OK", "runner": "GPT",
                        "family": "OPENAI", "date": "2026-12-06"})
        p = ch.pair_profile(self.s, self.run_rec(data=[x]), self.run_rec(data=[y]))
        self.assertEqual(p["class"], "INDEPENDENCE_UNRESOLVED")
        # Kimi WO-X12 C-5, Grok, Indus: every resolved class names unknown edges; complete flag
        c1 = self.s.put(b"print(1)\n"); c2 = self.s.put(b"print(2)\n")
        p = ch.pair_profile(self.s, self.run_rec(data=[x], code=c1),
                            self.run_rec(data=[x], code=c2, seed="UNKNOWN"))
        self.assertEqual(p["class"], "INDEPENDENT_IMPLEMENTATION")
        self.assertIn("unknown: seed", p["checks"])
        self.assertFalse(p["complete"])

    def test_d_u1(self):
        x = self.s.put(b"data")
        p = ch.pair_profile(self.s, self.run_rec(data=[x]), self.run_rec(data=[x], code="UNKNOWN"))
        self.assertEqual(p["class"], "INDEPENDENCE_UNRESOLVED")
        self.assertIn("code", p["unknown"])

    def test_d_r1(self):
        # Indus WO-X8 B3: same data and code, runner not recorded -> unresolved, not "different"
        x = self.s.put(b"data")
        p = ch.pair_profile(self.s, self.run_rec(data=[x]), self.run_rec(data=[x], runner="UNKNOWN"))
        self.assertEqual(p["class"], "INDEPENDENCE_UNRESOLVED")
        self.assertIn("runner", p["unknown"])

    def test_d_u2(self):
        # GPT WO-X8 B3: an UNKNOWN member inside the data list is an unknown edge, not new data
        x = self.s.put(b"held data")
        p = ch.pair_profile(self.s, self.run_rec(data=[x]), self.run_rec(data=["UNKNOWN"]))
        self.assertEqual(p["class"], "INDEPENDENCE_UNRESOLVED")
        self.assertIn("data", p["unknown"])

    def test_e_c2(self):
        # source and claim layers kept apart: a verified quote never becomes claim support
        h = self.s.put(b"1950 .89")
        self.assertEqual(ch.claim_verdict(self.s, {"quote": "1950 .89", "source": h})[:2],
                         ("SOURCE_VALID", "CLAIM_SUPPORT_NOT_CHECKED"))

    def test_store_accepts_run_and_quote(self):
        self.s.add({"type": "RUN", **self.run_rec()})
        self.s.add({"type": "QUOTE", "quote_id": "q", "quote": "x", "source": "y"})
        self.assertEqual(len(self.s.events("RUN")), 1)
