"""test_readings.py - an answer may stand while a slot is unknown only when every way of filling it gives that answer.
written by: Claude (Anthropic family) · fieldreason readings check · 2026-12-29 · co-authored, CC0

The rule is GPT's (WO-REVIEW981 note 9): when the possible readings disagree, VOID. It is checked against brute force: random
records are made whole, one to three slots are blanked (null, or a value that can't be read), and the answer is compared with
the answers to every filling of those slots."""
import copy
import itertools
import random
import unittest

import combine as cb

R = random.Random(981)
B = [True, False]
LV = ["elimination", "substitution", "engineering", "administrative", "ppe", "blame"]


def ch(*a):
    return R.choice(a)


def S(dom):
    return ("SLOT", dom)


def motivation():
    steps = []
    for i in range(R.randint(1, 3)):
        s = {"id": f"s{i}", "action": "a", "main_line": S(B), "known_by_actor": S(B), "taken": S(B), "box": ch("a", "b", None)}
        if R.random() < .6:
            s["feeds_back_to"] = "s0"
        steps.append(s)
    return {"process": {"name": "p", "goes_toward": "g", "steps": steps},
            "actor": {"who": "w", "kind": "k", "box": ch("a", None), "knows_process": S(B)}, "segmented": S(B)}


def chain():
    n = R.randint(1, 3)
    return {"chain": [{"link": f"l{i}", "fix_level": S(LV)} for i in range(n)], "correction_at": R.randrange(n)}


def many(lo, hi, make):
    return [make(i) for i in range(R.randint(lo, hi))]


RECORDS = {
    "motivation": motivation, "root_cause": chain,
    "goal_envelope": lambda: {"goal": "g", "couplings": many(1, 3, lambda i: {"entity": f"e{i}", "inside": S(B)})},
    "quiet_sensor": lambda: {"reports_before": ch(0, 1, 2), "reports_now": ch(0, 1, 2), "sensor_still_reporting": S(B)},
    "decision_channel": lambda: {"inputs": many(1, 2, lambda i: {"source": "s", "layer": S(["raw", "filtered"])}),
                                 "floor_check_after": S(B)},
    "activation": lambda: {"knowers": ch(0, 1), "acting_before": ch(0, 1), "acting_after_start": ch(0, 1, 2), "start_counted": S(B)},
    "selection_basis": lambda: {"criteria": many(1, 3, lambda i: {"name": "n", "kind": S(["measured_capability", "proxy_label", "fit"])})},
    "split_clusters": lambda: {"facts": many(2, 3, lambda i: {"claim": "c", "cluster": S(["x", "y"])}), "link_written": S(B)},
    "promise_gap": lambda: {"promises": many(1, 2, lambda i: {"promise": f"p{i}", "backed_by_structure": S(B),
                                                              "delivered_fraction": S([0, 1]), "outlet": "x"})},
    "trajectory": lambda: {
        "goal": "g", "metric": "m", "metric_is_gauge": S(B),
        "pushes": many(0, 2, lambda i: {"action": "a", "acts_on": S(["metric", "condition"])}),
        "conditions": many(1, 2, lambda i: {"condition": f"c{i}", "makes_metric_emerge": S(B)}),
        "couplings": many(1, 2, lambda i: {"variable": "v", "entity": "e", "delay": S(["immediate", "delayed"]),
                                           "direction": S(["toward_failure", "neutral", "toward_health"])})},
    "seeable": lambda: {"event": "e", "signals_before": many(1, 3, lambda i: {"signal": f"s{i}", "observable_before": S(B)})},
}


def slots(o, at=()):
    if isinstance(o, tuple):
        yield at, o[1]
        return
    for k, v in (o.items() if isinstance(o, dict) else enumerate(o) if isinstance(o, list) else ()):
        yield from slots(v, at + (k,))


def put(o, at, v):
    for k in at[:-1]:
        o = o[k]
    o[at[-1]] = v


def word(r):
    return (r.get("verdict") or r.get("state")).split(":")[0].split(" ")[0]


# NO_DROP is about the two counts alone, and says so when the sensor is unknown
COUNTS_ONLY = {("quiet_sensor", "NO_DROP")}


class PossibleReadings(unittest.TestCase):
    def test_no_answer_stands_while_the_readings_disagree(self):
        for name, make in RECORDS.items():
            for _ in range(600):
                t = make()
                sl = list(slots(t))
                whole = copy.deepcopy(t)
                for at, dom in sl:
                    put(whole, at, R.choice(dom))
                blank = R.sample(sl, min(len(sl), R.randint(1, 3)))
                odd = None if name == "split_clusters" else ch(None, "off")  # any text is a cluster name
                rec = copy.deepcopy(whole)
                for at, _dom in blank:
                    put(rec, at, odd)
                r = cb.TOOLS[name](**rec)
                if word(r) in ("VOID", "AMBIGUOUS_SILENCE"):
                    continue
                if (name, word(r)) in COUNTS_ONLY:
                    self.assertIn("VOID", r["why"])
                    continue
                for vals in itertools.product(*[dom for _at, dom in blank]):
                    c = copy.deepcopy(whole)
                    for (at, _dom), v in zip(blank, vals):
                        put(c, at, v)
                    self.assertEqual(word(cb.TOOLS[name](**c)), word(r), (name, rec, c))

    def test_motivation_is_void_only_when_they_disagree(self):
        """The other way round, for the tool whose rule is written out in full: a settled answer is not held back."""
        for _ in range(1500):
            t = motivation()
            sl = list(slots(t))
            whole = copy.deepcopy(t)
            for at, dom in sl:
                put(whole, at, R.choice(dom))
            blank = R.sample(sl, min(len(sl), R.randint(1, 3)))
            rec, got = copy.deepcopy(whole), set()
            for at, _dom in blank:
                put(rec, at, None)
            for vals in itertools.product(*[dom for _at, dom in blank]):
                c = copy.deepcopy(whole)
                for (at, _dom), v in zip(blank, vals):
                    put(c, at, v)
                got.add(cb.TOOLS["motivation"](**c)["state"])
            self.assertEqual(cb.TOOLS["motivation"](**rec)["state"], got.pop() if len(got) == 1 else "VOID", rec)

    def test_a_value_that_cannot_be_read_is_named_whatever_else_is_missing(self):
        for name, kw in (("quiet_sensor", {"reports_before": None, "reports_now": 0, "sensor_still_reporting": "off"}),
                         ("quiet_sensor", {"reports_before": "x", "reports_now": 0, "sensor_still_reporting": "off"}),
                         ("activation", {"knowers": None, "acting_before": 0, "acting_after_start": 1, "start_counted": "off"}),
                         ("activation", {"knowers": "x", "acting_before": 0, "acting_after_start": 1, "start_counted": "off"}),
                         ("capacity", {"rated": None, "used": 1, "baseline_measured_on_underloaded": "off"}),
                         ("capacity", {"rated": 0, "used": 1, "baseline_measured_on_underloaded": "off"})):
            self.assertTrue(any("not true, false or null: 'off'" in p for p in cb.TOOLS[name](**kw)["problems"]), (name, kw))


class GptNote9(unittest.TestCase):
    """GPT's own inputs, each with the answer it gets now."""

    def _run(self, segmented=False, **step):
        r = cb.run({"motivation": {
            "process": {"name": "p", "goes_toward": "g", "steps": [{"id": "x", "action": "a", "box": "b", **step}]},
            "actor": {"who": "w", "kind": "k", "box": "a", "knows_process": True}, "segmented": segmented}})
        return r["results"]["motivation"]

    def test_an_unknown_line_is_not_the_main_line(self):
        for v, state in ((True, "PRESENT"), (False, "BROKEN"), ("off", "VOID"), (None, "VOID")):
            r = self._run(known_by_actor=False, taken=True, main_line=v)
            self.assertEqual(r["state"], state, v)
        self.assertIn("is it on the main line, or a side step?", " ".join(r["void"]))
        self.assertEqual(self._run(known_by_actor=False, taken=True)["state"], "PRESENT")  # left out = main line, as documented

    def test_unknown_segmentation_is_not_no_segmentation(self):
        for v, state in ((True, "BROKEN"), (False, "VOID"), ("off", "VOID"), (None, "VOID")):
            self.assertEqual(self._run(v, known_by_actor=True, main_line=False, taken=True)["state"], state, v)

    def test_not_known_to_be_taken_is_not_the_same_as_not_taken(self):
        for v, state in ((True, "PRESENT"), (False, "BROKEN"), (None, "VOID")):
            self.assertEqual(self._run(known_by_actor=False, taken=v)["state"], state, v)

    def test_a_link_to_nowhere_is_not_seen(self):
        for link in ("missing", "x", None):
            r = self._run(main_line=False, known_by_actor=True, feeds_back_to=link)
            self.assertEqual(r["state"], "VOID", link)
            main = {"id": "m", "action": "m", "known_by_actor": True, "taken": True}
            side = {"id": "x", "action": "a", "main_line": False, "known_by_actor": True, "feeds_back_to": link}
            for steps, state in (([main, side], "VOID"), ([main, {**side, "feeds_back_to": "m"}], "PRESENT")):
                r = cb.TOOLS["motivation"]({"name": "p", "goes_toward": "g", "steps": steps}, {"who": "w", "kind": "k", "knows_process": True})
                self.assertEqual(r["state"], state, link)

    def test_a_box_that_cannot_be_read_may_be_any_box(self):
        main = {"id": "m", "action": "m", "known_by_actor": True, "taken": True, "box": "a"}
        side = {"id": "x", "action": "a", "main_line": False, "known_by_actor": True, "feeds_back_to": "m"}
        for box, state in (("a", "PRESENT"), ("b", "BROKEN"), (7, "VOID")):
            r = cb.TOOLS["motivation"]({"name": "p", "goes_toward": "g", "steps": [main, {**side, "box": box}]},
                                       {"who": "w", "kind": "k", "box": "a", "knows_process": True}, True)
            self.assertEqual(r["state"], state, box)

    def test_an_unknown_fix_level_may_be_the_better_fix(self):
        for level, applied, verdict in ((None, "ppe", "VOID"), (None, "elimination", "OK"), ("ppe", "ppe", "OK")):
            r = cb.TOOLS["root_cause"]([{"link": "a", "fix_level": applied}, {"link": "b", "fix_level": level}], 0)
            self.assertEqual(r["verdict"], verdict, (level, applied))


if __name__ == "__main__":
    unittest.main()
