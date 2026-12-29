"""test_shapes.py - every tool, fed every shape a JSON record can hold, in every field (stdlib unittest).
written by: Claude (Anthropic family) · fieldreason shape check · 2026-12-29 · co-authored, CC0

Two rules, checked by sweep and not by example (Kimi WO-REVIEW981 note 8, K3 and K5 c):
  1 nothing raises: the tool answers, and says what it could not read
  2 a value that can't be read never turns an answer into a clean one, and never leaves one clean without being named
"""
import copy
import json
import re
import unittest
from datetime import date

import bridge_out as bo
import combine as cb
import coupling_checks as cc
import motivation as mo
import promise_load as pl
import scene_scan as ss
import shapes as sh
import stop_check as sc
import trajectory as tr
import vision_sequence as vs

ODD = [None, "text", "", 7, -1.5, True, False, [], {}, [None], ["text"], [7], [[]], [{}], {"a": 1}, float("nan"), 10 ** 400]


def paths(o, at=()):
    """Every place in a nested record."""
    if at:
        yield at
    for k, v in (o.items() if isinstance(o, dict) else enumerate(o) if isinstance(o, list) else ()):
        yield from paths(v, at + (k,))


def value_at(o, at):
    for k in at:
        o = o[k]
    return o


def changed(o, at, *value):
    """A copy of o with the value at this place replaced, or removed when no value is given."""
    o = copy.deepcopy(o)
    q = o
    for k in at[:-1]:
        q = q[k]
    if value:
        q[at[-1]] = value[0]
    else:
        del q[at[-1]]
    return o


def scene():
    s = ss.gate_scene()
    s["trends"][0].update(rate=1, current=2, probability=0.5, probability_by="x", precedent="p")
    s["operator_read"] = {"words": "w", "duty_cycle": {"count": 1}}
    return s


def capture(day, top):
    return {"date": day, "camera_roll_deg": 1.0, "scale_ref": None, "stages": {
        "S1": {"model": "m", "detections": [{"part": "p", "label": "post", "box": [0, 0, 1, 1], "score": 0.9}]},
        "S2": {"model": "m", "masks": [{"part": "p", "polygon": [[0, 0], [top, 10], [2, 0]], "score": 0.9}]},
        "S3": {"model": "m", "depth": [{"part": "p", "median": 1.0}]},
        "S4": {"model": "m", "embeddings": [{"part": "p", "vector": [1.0, 0.5]}]},
        "S5": {"model": "m", "labels": [{"part": "p", "kind": "post", "material": "wood"}]}}}


# One valid record per tool. Those with a clean word get that word as their answer here, so the sweep can only lose it.
CLEAN = {
    "goal_envelope": ("GOAL_HOLDS", {"goal": "g", "couplings": [{"entity": "e", "inside": True}, {"entity": "f", "inside": True}]}),
    "root_cause": ("OK", {"chain": [{"link": "a", "fix_level": "elimination"}, {"link": "b", "fix_level": "ppe"}],
                          "correction_at": 0}),
    "redundancy_layer": ("BALANCED", {"layers": [{"name": "a", "units": 3}, {"name": "b", "units": 3}]}),
    "decision_channel": ("CLOSED_LOOP", {"inputs": [{"source": "a", "layer": "raw"}], "floor_check_after": True}),
    "selection_basis": ("CAPABILITY_LED", {"criteria": [{"name": "a", "kind": "measured_capability"}]}),
    "encoder_loss": ("LOSSLESS_FOR_LISTED", {"signal_channels": ["a"], "format_channels": ["a", "b"]}),
    "split_clusters": ("LINKED", {"facts": [{"claim": "a", "cluster": "x"}, {"claim": "b", "cluster": "y"}],
                                  "link_written": True}),
    "promise_gap": ("BACKED", {"promises": [{"promise": "a", "backed_by_structure": True, "delivered_fraction": 1}]}),
    "trajectory": ("EMERGENT_PATH", {
        "goal": "g", "metric": "m", "metric_is_gauge": True, "pushes": [{"action": "a", "acts_on": "condition"}],
        "conditions": [{"condition": "c", "makes_metric_emerge": True}],
        "couplings": [{"variable": "v", "entity": "e", "direction": "neutral", "delay": "immediate"}]}),
    "quiet_sensor": ("DROP_WITH_SENSOR_ON", {"reports_before": 2, "reports_now": 1, "sensor_still_reporting": True}),
    "label_revision": ("CURRENT", {"label": "l", "label_revised": "2026-01-01", "contents_changed": "2025-01-01",
                                   "interval_days": 9999, "today": "2026-12-29"}),
    "seeable": ("BLACK_SWAN_CANDIDATE", {"event": "e", "signals_before": [{"signal": "s", "observable_before": False}]}),
    "motivation": ("PRESENT", {"process": {"name": "n", "goes_toward": "g", "steps": [
        {"id": "a", "action": "x", "known_by_actor": True, "taken": True}]},
        "actor": {"who": "w", "kind": "k", "knows_process": True}}),
}
# fields that only describe: they are echoed, and no answer rests on them
DESCRIBE = {"goal", "metric", "source", "claim", "action", "label", "event", "name", "entity"}
MORE = {
    "scene_scan": {"scene": scene(), "requirements": [{"id": "R", "text": "t", "limit": 9, "unit": "deg", "current": 1,
                                                        "variable": "slope mismatch (gate vs its set line)"}]},
    "rank_moves": cb.demo_record()["rank_moves"], "gradient": {"flow": "f", "from_place": "a", "to_place": "b", "difference": "d"},
    "time_constant": {"transfer_years": 1, "window_years": 2}, "pf_interval": {"p_to_f_days": 3, "inspection_interval_days": 1},
    "prevention_ledger": {"work": [{"action": "a", "prevents": "p", "cost_if_missed": "c", "counted_in_record": False}]},
    "activation": {"knowers": 1, "acting_before": 0, "acting_after_start": 1, "start_counted": False},
    "capacity": {"rated": 8, "used": 1, "baseline_measured_on_underloaded": True},
}


def word(r):
    v = r.get("verdict") or r.get("state") or r["flags"][0]
    return v.split(":")[0].split(" ")[0]


class EveryShape(unittest.TestCase):
    def _sweep(self, name, fn, kwargs):
        for at in paths(kwargs):
            tries = [changed(kwargs, at, v) for v in ODD] + ([changed(kwargs, at)] if len(at) > 1 else [])
            for i, kw in enumerate(tries):
                try:
                    json.dumps(fn(**kw), default=str)
                except Exception as e:
                    self.fail(f"{name}: {at} <- {ODD[i] if i < len(ODD) else 'removed'!r}: {type(e).__name__}: {e}")

    def test_no_tool_raises(self):
        records = {**{k: v for k, (_, v) in CLEAN.items()}, **MORE}
        self.assertEqual(set(records), set(cb.TOOLS))  # a new tool has to join the sweep
        for name, kw in records.items():
            self._sweep(name, cb.TOOLS[name], kw)

    def test_the_tools_beside_the_combinator_do_not_raise(self):
        a, b = capture("2026-01-01", 1), capture("2027-01-01", 3)
        self._sweep("run_capture", vs.run_capture, {"capture": a})
        self._sweep("match_rates", vs.match_rates, {"a": vs.run_capture(a), "b": vs.run_capture(b)})
        self._sweep("validate_scene", ss.validate_scene, {"scene": scene()})
        self._sweep("scene_values", bo.scene_values, {"scene": scene()})
        self._sweep("stop_check", sc.check, {"claim": "the county says who pays", "domain": "d", "physical_constraint": {
            "what": "w", "physics": "p", "applies_to": ["jurisdiction_mandate"]}})

    def test_an_unreadable_value_never_leaves_a_clean_answer_unsaid(self):
        for name, (clean, kwargs) in CLEAN.items():
            fn = cb.TOOLS[name]
            self.assertEqual(word(fn(**kwargs)), clean, name)
            for at in paths(kwargs):
                for v in ODD:
                    if at[-1] in DESCRIBE or v in (None, True, False) or (isinstance(v, str) and v == "text"):
                        continue  # described, unknown (its own rule in each tool), or readable
                    r = fn(**changed(kwargs, at, v))
                    if word(r) == clean:
                        said = r.get("problems") or r.get("void") or r.get("invalid")
                        ok = said or (v == 7 and at[-1] in ("reports_before", "delivered_fraction")) or (
                            name in ("trajectory", "motivation") and v == [])
                        ok = ok or (name == "encoder_loss" and v == "" and at[0] == "format_channels")
                        self.assertTrue(ok, (name, at, v, r))

    def test_a_yes_no_slot_filled_with_no_is_not_a_yes(self):
        """The one to read first. "no" in a yes/no slot used to print the clean answer with nothing said, which is worse
        than a crash. Every such slot of every tool that has a clean answer, found by walking the record: the value is
        named, and the clean answer may stand only where a real true and a real false both give it (nothing rests on it)."""
        slots = rests = 0
        for name, (clean, kwargs) in CLEAN.items():
            fn = cb.TOOLS[name]
            for at in paths(kwargs):
                if not isinstance(value_at(kwargs, at), bool):
                    continue
                slots += 1
                either = all(word(fn(**changed(kwargs, at, v))) == clean for v in (True, False))
                rests += not either
                for v in ("no", "No", "false", 0, 1):
                    r = fn(**changed(kwargs, at, v))
                    said = " | ".join(map(str, r.get("problems", []) + r.get("void", [])))
                    self.assertRegex(said, rf"not (true, false or null|True or False): {re.escape(repr(v))}(?= |$)", (name, at, v))
                    if not either:
                        self.assertNotEqual(word(r), clean, (name, at, v))
        self.assertEqual((slots, rests), (12, 10))  # a slot dropped from the records has to be noticed

    def test_no_in_a_slot_that_only_adds_a_flag_is_named(self):
        for name, kwargs in MORE.items():
            for at in paths(kwargs):
                if isinstance(value_at(kwargs, at), bool):
                    self.assertIn("not true, false or null: 'no'", json.dumps(cb.TOOLS[name](**changed(kwargs, at, "no"))), (name, at))

    def test_the_input_is_not_changed(self):
        for name, (_, kwargs) in CLEAN.items():
            before = copy.deepcopy(kwargs)
            cb.TOOLS[name](**kwargs)
            self.assertEqual(kwargs, before, name)


class KimiNote8(unittest.TestCase):
    """Kimi's own inputs (WO-REVIEW981 note 8), each with the answer it gets now."""

    def test_promises(self):
        for bad, said in (([{"backed_by_structure": False}], "'promise' is not text"), ([None], "is not a record"), ("text", "is not a record")):
            r = pl.promise_gap(bad)
            self.assertIn(said, r["void"][0])
            self.assertEqual((r["gap_units"], r["gap_units_is"], len(r["gap_unknown"])), (0.0, "floor", 1), bad)
        r = pl.promise_gap([None, {"promise": "a", "backed_by_structure": False, "delivered_fraction": 0.25, "outlet": "exit"}])
        self.assertEqual((r["unbacked"], r["gap_units"], r["gap_units_is"]), (["a"], 0.75, "floor"))  # one bad entry hides no other

    def test_a_capture_without_parts_is_not_an_empty_one(self):
        whole = vs.run_capture(capture("2026-01-01", 1))
        for bad in ({"date": "2025-01-01"}, None, {"date": "2025-01-01", "parts": ["p"]}):
            for r in (vs.match_rates(bad, whole), vs.match_rates(whole, bad)):
                self.assertEqual([(x["part"], x["rate_deg_per_year"]) for x in r], [("p", "VOID")])
                self.assertIn("nothing compared", r[0]["note"])
                self.assertNotIn("only in", r[0]["note"])

    def test_components_and_trends_that_are_not_records(self):
        r = ss.scan({"components": ["text", {"id": "a", "kind": "post", "purpose": "p"}], "trends": ["text"]})
        self.assertIn("components[0] is not a record: 'text'", r["problems"])
        self.assertIn("trends[0] is not a record: 'text'", r["problems"])
        self.assertEqual(r["components"][1]["id"], "a")

    def test_the_combinator_reports_any_error_and_goes_on(self):
        keep = cb.TOOLS["capacity"]
        try:
            cb.TOOLS["capacity"] = lambda **k: {}["missing"]
            r = cb.run({"capacity": {}, "pf_interval": {"p_to_f_days": 3, "inspection_interval_days": 1}, "seeable": 3})
        finally:
            cb.TOOLS["capacity"] = keep
        self.assertEqual((r["ran"], sorted(r["errors"])), (["pf_interval"], ["capacity", "seeable"]))
        self.assertIn("record", cb.run([1])["errors"])

    def test_dates_after_today(self):
        day = lambda rev, chg: cc.label_revision("l", rev, chg, 9999, date(2026, 12, 28))["flags"]
        self.assertEqual(day(date(2030, 1, 1), date(2020, 1, 1)), ["VOID: label_revised is after today (2030-01-01 > 2026-12-28)"])
        self.assertEqual(day(date(2026, 1, 1), date(2030, 1, 1)), ["VOID: contents_changed is after today (2030-01-01 > 2026-12-28)"])
        self.assertEqual(day(date(2026, 12, 28), date(2026, 12, 28)), ["CURRENT"])

    def test_a_void_trajectory_says_why(self):
        r = tr.assess("g", "m", False, [{"action": "a", "acts_on": "metric"}], [{"condition": "c", "makes_metric_emerge": True}],
                      [{"variable": "v", "entity": "e", "direction": "neutral", "delay": "immediate"}], "base", "precedent")
        self.assertEqual((r["verdict"], len(r["void"])), ("VOID", 1))
        self.assertIn("not a gauge", r["void"][0])

    def test_component_id_that_is_not_text(self):
        r = ss.scan({"components": [{"id": 7, "kind": "post", "purpose": "p"},
                                    {"id": "leaf", "kind": "gate_leaf", "purpose": "p", "attached_to": "7"}]})
        self.assertTrue(any("id is not text: 7" in p for p in r["problems"]))
        self.assertTrue(any("attached_to '7' is not a component" in p for p in r["problems"]))

    def test_one_bad_probability_does_not_end_the_scan(self):
        s = scene()
        s["trends"].append({**s["trends"][0], "probability": 1.5})
        r = ss.scan(s)
        self.assertEqual([t["probability"] for t in r["trajectories"]], [0.5, "VOID"])
        self.assertTrue(any("probability is not a fraction" in p for p in r["problems"]))

    def test_no_steps_listed_is_not_motivation_present(self):
        r = mo.trace(mo.Process("n", "g", []), mo.Actor("w", "human", knows_process=True))
        self.assertEqual((r["state"], r["first_break"]), ("VOID", None))


class Reader(unittest.TestCase):
    def test_entries_keep_their_place(self):
        r, p = sh.records([{"a": "x"}, 3, {"a": 5, "b": 1}], "f", "a")
        self.assertEqual(r, [{"a": "x"}, {"a": "f[1] (not a record)"}, {"a": "f[2] (no a)", "b": 1}])
        self.assertEqual(len(p), 2)
        self.assertEqual(sh.records({"a": "x"}, "f", "a"), ([{"a": "x"}], []))  # one record is one entry


if __name__ == "__main__":
    unittest.main()
