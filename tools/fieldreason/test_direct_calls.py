"""test_direct_calls.py - every yes/no slot, filled with something that is not true or false, in a direct Python call.
written by: Claude (Anthropic family) · fieldreason direct calls · 2026-12-30 · co-authored, CC0

Grok (WO-REVIEW981 note 9) called motivation.trace itself, not combine, and knows_process="no" printed PRESENT: the reader
stood at the JSON door and nowhere else. RULE: a value that can't be read gives the answer that unknown (None) gives, and
the value is said. The slots are found by looking at the code, so a new yes/no slot with no case here fails the first test."""
import dataclasses
import glob
import importlib
import inspect
import os
import random
import re
import unittest

import coupling_checks as cc
import motivation as mo
import numeric as nu
import promise_load as pl
import stop_check as sc
import structural_move as sm
import trajectory as tr

HERE = os.path.dirname(os.path.abspath(__file__))
ODD = ["no", "false", "yes", "", "None", 0, 1, 0.0, 1.0, [], [False], {}]
NOT_INPUTS = {("vision_sequence", "gate_example", "bridge")}  # a switch for the printout, not a fact about the world


def one(actor=None, segmented=None, fn="trace", **step):
    p = mo.Process("p", "g", [mo.Step("s", "a", box="x"), mo.Step("t", "b", box="y", main_line=False, feeds_back_to="s",
                                                                 known_by_actor=True)])
    p.steps[0] = dataclasses.replace(p.steps[0], **{"known_by_actor": True, "taken": True, **step})
    a = mo.Actor("w", "human", **{"knows_process": True, **(actor or {})})
    return mo.trace(p, a) if fn == "trace" else mo.trace_segmented(p, a, segmented)


# (module, function or class, slot): the slot's value in, the answer out. Two calls where one answer would hide the slot.
CASES = {
    ("motivation", "Actor", "knows_process"): [lambda v: one({"knows_process": v})],
    ("motivation", "Step", "main_line"): [lambda v: one(main_line=v), lambda v: one(main_line=v, taken=False)],
    ("motivation", "Step", "known_by_actor"): [lambda v: one(known_by_actor=v), lambda v: one(known_by_actor=v, taken=False)],
    ("motivation", "Step", "taken"): [lambda v: one(taken=v), lambda v: one(taken=v, known_by_actor=False)],
    ("motivation", "trace_segmented", "segmented"): [lambda v: one({"box": "x"}, v, "segmented")],
    ("coupling_checks", "quiet_sensor", "sensor_still_reporting"): [lambda v: cc.quiet_sensor(5, 0, v), lambda v: cc.quiet_sensor(0, 5, v)],
    ("coupling_checks", "decision_channel", "floor_check_after"): [lambda v: cc.decision_channel([{"source": "f", "layer": "raw"}], v)],
    ("coupling_checks", "activation", "start_counted"): [lambda v: cc.activation(3, 0, 3, v)],
    ("coupling_checks", "capacity", "baseline_measured_on_underloaded"): [lambda v: cc.capacity(10, 2, v)],
    ("coupling_checks", "split_clusters", "link_written"): [
        lambda v: cc.split_clusters([{"claim": "a", "cluster": "x"}, {"claim": "b", "cluster": "y"}], v)],
    ("coupling_checks", "record", "inside"): [lambda v: cc.goal_envelope("g", [{"entity": "e", "inside": v}])],
    ("coupling_checks", "record", "counted_in_record"): [lambda v: cc.prevention_ledger([{"action": "a", "counted_in_record": v}])],
    ("trajectory", "assess", "metric_is_gauge"): [
        lambda v: tr.assess("g", "m", v, [{"action": "a", "acts_on": "metric"}], [], [])],
    ("trajectory", "record", "makes_metric_emerge"): [
        lambda v: tr.assess("g", "m", True, [], [{"condition": "c", "makes_metric_emerge": v}], [])],
    ("trajectory", "record", "observable_before"): [lambda v: tr.seeable("e", [{"signal": "s", "observable_before": v}])],
    ("promise_load", "record", "backed_by_structure"): [
        lambda v: pl.promise_gap([{"promise": "p", "backed_by_structure": v, "delivered_fraction": 1, "outlet": "o"}])],
    ("structural_move", "record", "removes_hazard_at_source"): [
        lambda v: sm.rank_moves([{"move": "m", "level": 5, "cost": "low", "removes_hazard_at_source": v}]),
        lambda v: sm.rank_moves([{"move": "m", "removes_hazard_at_source": v}])],
}


def bare(r):
    """The answer without the lists that say what could not be read."""
    return {k: v for k, v in r.items() if k not in ("problems", "void", "rejected")}


def found():
    out = set()
    for path in glob.glob(os.path.join(HERE, "*.py")):
        name = os.path.basename(path)[:-3]
        if name.startswith("test_") or name == "shapes":
            continue
        m = importlib.import_module(name)
        for n, o in vars(m).items():
            if getattr(o, "__module__", None) != name or n.startswith("_"):
                continue
            if dataclasses.is_dataclass(o):
                out |= {(name, n, f.name) for f in dataclasses.fields(o) if "bool" in str(f.type)}
            elif inspect.isfunction(o):
                out |= {(name, n, k) for k, p in inspect.signature(o).parameters.items() if "bool" in str(p.annotation)}
        with open(path, encoding="utf-8") as fh:
            out |= {(name, "record", k) for k in re.findall(r'yes_no\(\w+\.get\("(\w+)"\)', fh.read())}
    return out - NOT_INPUTS


class DirectCalls(unittest.TestCase):
    def test_every_yes_no_slot_in_the_code_has_a_case(self):
        self.assertEqual(found() - set(CASES), set())
        self.assertGreaterEqual(len(found()), 16)

    def test_what_cannot_be_read_answers_as_unknown_and_is_said(self):
        for slot, calls in CASES.items():
            for call in calls:
                for v in ODD:
                    r = call(v)
                    self.assertEqual(bare(r), bare(call(None)), (slot, v))
                    said = [x for x in r.get("problems", []) + r.get("void", []) if isinstance(x, str)]
                    self.assertTrue(any(x.endswith(f": {nu.show(v)}") and slot[2] in x for x in said), (slot, v))

    def test_each_case_can_tell_yes_from_no(self):
        """A case whose answer never moves would pass the test above whatever the code did."""
        for slot, calls in CASES.items():
            self.assertTrue(any(str(c(True)) != str(c(False)) for c in calls), slot)

    def test_groks_own_calls(self):
        for v, state in ((True, "PRESENT"), (False, "BROKEN"), (None, "VOID"), ("no", "VOID"), (0, "VOID"), (1, "VOID")):
            r = mo.trace(mo.Process("p", "g", [mo.Step("a", "do", known_by_actor=True, taken=True)]),
                         mo.Actor("w", "human", knows_process=v))
            self.assertEqual(r["state"], state, v)

    def test_any_route_into_motivation_reads_the_same(self):
        """Random records with one to three slots spoiled: trace, apply_segmentation then trace, and trace_segmented all
        answer as they do with None there, and the caller's own objects are left alone."""
        rnd = random.Random(981)
        for _ in range(1500):
            def slot():
                return rnd.choice([True, False, None])
            steps = [mo.Step(f"s{i}", "a", main_line=slot(), known_by_actor=slot(), taken=slot(), box=rnd.choice(["x", "y", None]),
                             feeds_back_to=rnd.choice(["s0", None])) for i in range(rnd.randint(1, 3))]
            actor = mo.Actor("w", "k", knows_process=slot(), box=rnd.choice(["x", None]))
            odd, void, oa, va = list(steps), list(steps), actor, actor
            for _n in range(rnd.randint(1, 3)):
                i, k, v = rnd.randrange(len(steps)), rnd.choice(["main_line", "known_by_actor", "taken", "actor"]), rnd.choice(ODD)
                if k == "actor":
                    oa, va = dataclasses.replace(oa, knows_process=v), dataclasses.replace(va, knows_process=None)
                else:
                    odd[i], void[i] = dataclasses.replace(odd[i], **{k: v}), dataclasses.replace(void[i], **{k: None})
            po, pv = mo.Process("p", "g", odd), mo.Process("p", "g", void)
            before = str((po, oa))
            for f in (mo.trace, lambda p, a: mo.trace(mo.apply_segmentation(p, a), a), lambda p, a: mo.trace_segmented(p, a, "no")):
                r = f(po, oa)
                self.assertEqual(bare(r), bare(f(pv, va)), (po, oa))
                self.assertTrue(r["problems"])
            self.assertEqual(str((po, oa)), before)

    def test_words_that_are_not_text(self):
        side = mo.Step("t", "b", main_line=False, known_by_actor=True, feeds_back_to="s", box=7)
        p, a = mo.Process("p", "g", [mo.Step("s", "a", known_by_actor=True, taken=True, box="x"), side]), mo.Actor("w", "k", True, "x")
        self.assertEqual(mo.trace(p, a)["side_links"][0]["crosses_box"], "VOID")
        for r in (mo.trace(mo.apply_segmentation(p, a), a), mo.trace_segmented(p, a, True)):
            self.assertEqual((r["state"], r["problems"]), ("VOID", ["step 't': box is not text: 7"]))
        side.box, side.feeds_back_to = "x", ["s"]
        r = mo.trace(p, a)
        self.assertEqual((r["state"], r["problems"]), ("VOID", ["step 't': feeds_back_to is not text: ['s']"]))

    def test_a_step_already_taken_does_not_rest_on_who_knew_it(self):
        for v in (True, False, None):
            self.assertEqual(one(known_by_actor=v)["state"], "PRESENT")
        self.assertIn("did the actor know it as a step", " ".join(one(known_by_actor=None)["void"]))

    def test_protocol_asks_which_sense(self):
        r = sc.check("network protocol dropped packets")
        self.assertEqual((r["classes"], r["two_meanings"][0]["word"]), (["VOID"], "protocol"))
        for claim in ("it's against protocol", "protocol says no", "that's a policy"):
            self.assertEqual(sc.classify(claim), ["procedure_admin"], claim)


if __name__ == "__main__":
    unittest.main()
