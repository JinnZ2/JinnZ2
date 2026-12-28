"""Known-answer tests for ground_record (GTR shared record). stdlib unittest; run from this folder:
    python3 -m unittest test_ground_record -v
written by: Claude (claude-opus-5-5) · GTR tests · 2026-12-19 · co-authored, CC0
One test per change C1-C11 to Gemini's LBT 1.0.0 schema, plus round trips through JSON and COBOL."""
import copy
import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest

import fix_claim_audit as fca
import ground_record as g
import test_fix_claim_audit as tfa

HERE = os.path.dirname(os.path.abspath(__file__))
CASES = os.path.join(HERE, "cases")


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def gemini():
    raw = load(os.path.join(CASES, "gemini_lbt_20261218_as_received.json"))
    eff = load(os.path.join(CASES, "gemini_lbt_effects.json"))
    rec, notes = g.from_lbt_v1(raw, eff["label_side"], eff["effects"], eff["line_band"], eff["rule_record"],
                               eff["ai_pulls"])
    return raw, eff, rec, notes


def flags(rec):
    return set((rec["verdict"]["flags"] or "").split())


def label(measured=16.0, discarded=None, **rule):
    r = {"rule_id": "R", "set_by": "dispatcher office", "set_at": "2026-01-01", "dims_chosen_by": "dispatcher office",
         "discretion_at_cut": "deterministic", "quantity": "late", "unit": "minutes", "sides": "two_sided",
         "tol_lo": -15.0, "tol_hi": 15.0, "line_band": 1.0, "discarded": discarded or []}
    r.update(rule)
    return {"trace_id": "T", "schema_version": g.SCHEMA_VERSION, "kind": "label", "subject_text": "late",
            "origin": {"pointer_kind": "none"}, "rule": r,
            "partition": {"measured_lo": measured, "measured_hi": measured, "label_side": "outside"}, "hops": []}


class C1Pointer(unittest.TestCase):
    def test_placeholder_hash_rejected(self):
        _, _, rec, notes = gemini()
        self.assertEqual(rec["origin"]["pointer_sha256"], hashlib.sha256(b"test").hexdigest())
        out = g.check(rec, CASES)
        self.assertIn("PLACEHOLDER_HASH", flags(out))
        self.assertFalse(out["verdict"]["grounded"])
        self.assertTrue(any(n.startswith("C1") for n in notes))

    def test_all_same_digit_hash_rejected(self):
        rec = label()
        rec["origin"] = {"pointer_kind": "sha256", "pointer_value": "0" * 64, "pointer_sha256": "0" * 64}
        self.assertIn("PLACEHOLDER_HASH", flags(g.check(rec)))

    def test_real_file_with_matching_hash_is_grounded(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "raw.csv")
            with open(p, "w") as f:
                f.write("trip,arrival\n1,16\n")
            sha = g.sha_file(p)
            rec = label()
            rec["origin"] = {"pointer_kind": "path", "pointer_value": "raw.csv", "pointer_sha256": sha}
            out = g.check(rec, d)
            self.assertTrue(out["verdict"]["grounded"])
            rec["origin"]["pointer_sha256"] = "a" * 63 + "b"
            out = g.check(rec, d)
            self.assertFalse(out["verdict"]["grounded"])
            self.assertIn("POINTER_HASH_MISMATCH", flags(out))

    def test_bare_hash_or_missing_file_not_grounded(self):
        rec = label()
        rec["origin"] = {"pointer_kind": "sha256", "pointer_value": "ab" * 32, "pointer_sha256": "ab" * 32}
        self.assertIn("POINTER_UNRESOLVED", flags(g.check(rec)))
        rec["origin"] = {"pointer_kind": "path", "pointer_value": "nope.csv", "pointer_sha256": "ab" * 32}
        self.assertIn("POINTER_UNRESOLVED", flags(g.check(rec, HERE)))


class C2Tolerance(unittest.TestCase):
    def test_as_received_disagreement_is_named(self):
        _, _, rec, notes = gemini()
        self.assertTrue(any(n.startswith("C2") for n in notes))
        self.assertEqual((rec["rule"]["sides"], rec["rule"]["tol_lo"], rec["rule"]["tol_hi"]), ("two_sided", -15.0, 15.0))

    def test_early_arrival_defined_on_both_rules(self):
        self.assertEqual(g.check(label(-20.0))["partition"]["status"], "outside")
        self.assertEqual(g.check(label(-20.0, sides="upper_only", tol_lo=None))["partition"]["status"], "inside")

    def test_half_defined_tolerance_flagged(self):
        self.assertIn("TOLERANCE_UNDEFINED", flags(g.check(label(tol_hi=None))))
        self.assertIn("TOLERANCE_UNDEFINED", flags(g.check(label(sides="upper_only"))))   # lo left set


class C2C6Received(unittest.TestCase):
    """GPT WO-FIXCLAIM1 S5: C2 and C6 CHANGE. The received criterion, window and collapse stay beside the record,
    word for word, with the early-side policy left VOID (sidecar; no wire-format change)."""

    def test_received_fields_kept_word_for_word(self):
        raw = load(os.path.join(CASES, "gemini_lbt_20261218_as_received.json"))
        sc = g.lbt_received(raw, "outside")
        self.assertEqual(sc["criterion_received"], raw["cut_predicate"]["criterion"])
        self.assertEqual(sc["window_received"], raw["origin"]["tolerance_window"])
        self.assertEqual(sc["collapsed_received"], raw["partition"]["collapsed_to"])
        self.assertEqual(sc["early_policy"], "VOID")
        self.assertIn("caller", sc["side_authority"])
        self.assertIn("outside that band, where both agree", sc["readings_diverge"])
        self.assertEqual(sc, load(os.path.join(CASES, "gemini_lbt_20261218_received_sidecar.json")))

    def test_early_record_is_named_as_the_disagreement(self):
        raw = load(os.path.join(CASES, "gemini_lbt_20261218_as_received.json"))
        raw["partition"]["margin_value"] = "-16m"
        self.assertIn("early band, where they disagree", g.lbt_received(raw, "outside")["readings_diverge"])


class NumbersAndPaths(unittest.TestCase):
    """Grok WO-FIXCLAIM1 NOTE-2 B-NaN, same class in the shared record: numbers from a record file are finite or
    null and ordered; a path pointer stays under its base folder."""

    def _rec(self):
        return load(os.path.join(CASES, "gemini_lbt_20261218_fixed.json"))["record"]

    def test_huge_integers_and_bad_hop_steps_refused(self):
        """Vibe NOTE-3 F11: huge integers raised raw OverflowError; hop step True passed, NaN raised a raw
        ValueError, 100 and huge integers made a record of the wrong length. Each fails at c59a920f."""
        for path, v in ((("rule", "tol_lo"), 10 ** 400), (("partition", "measured_hi"), 10 ** 400)):
            rec = self._rec()
            rec[path[0]][path[1]] = v
            with self.assertRaises(g.RecordError):
                g.check(rec)
        for st in (True, float("nan"), 100, 10 ** 400, 0, "1"):
            rec = self._rec()
            rec["hops"][0]["step"] = st
            with self.assertRaises(g.RecordError, msg=repr(st)):
                g.check(rec)
            if st != 0:   # 0 fits the two-digit field; check() refuses it as a step
                with self.assertRaises(g.RecordError, msg=repr(st)):
                    g.encode(rec)
        with self.assertRaises(g.RecordError):
            g.enc_s(10 ** 400, "x")
        rec = g.check(self._rec())
        self.assertEqual(len(g.decode(g.encode(rec))["hops"]), len(rec["hops"]))   # well-formed: decodes whole

    def test_non_finite_numbers_refused(self):
        nan = float("nan")
        for path, v in ((("rule", "tol_lo"), nan), (("rule", "tol_hi"), float("inf")), (("rule", "line_band"), -1),
                        (("partition", "measured_lo"), nan), (("partition", "measured_hi"), "16"),
                        (("rule", "sides"), "sideways")):
            rec = self._rec()
            rec[path[0]][path[1]] = v
            with self.assertRaises(g.RecordError, msg=str(path)):
                g.check(rec, CASES)
        rec = self._rec()
        rec["partition"]["measured_lo"], rec["partition"]["measured_hi"] = 20, 10
        with self.assertRaises(g.RecordError):
            g.check(rec, CASES)
        rec = self._rec()
        rec["rule"]["discarded"][0]["effect_lo"], rec["rule"]["discarded"][0]["effect_hi"] = nan, 14
        with self.assertRaises(g.RecordError):
            g.check(rec, CASES)

    def test_codec_refuses_non_finite(self):
        rec = self._rec()
        rec["partition"]["measured_lo"] = float("nan")
        with self.assertRaises(g.RecordError):
            g.encode(rec)

    def test_path_pointer_cannot_leave_its_base(self):
        with tempfile.TemporaryDirectory() as d:
            inner = os.path.join(d, "base")
            os.mkdir(inner)
            outside = os.path.join(d, "secret.txt")
            with open(outside, "w") as f:
                f.write("x")
            for val in ("../secret.txt", outside):
                o = {"pointer_kind": "path", "pointer_value": val, "pointer_sha256": g.sha_file(outside)}
                grounded, flags = g.check_pointer(o, inner)
                self.assertFalse(grounded, val)
                self.assertIn("POINTER_OUTSIDE_BASE", flags, val)


class C3Discretion(unittest.TestCase):
    def test_unrecorded_rule_setter_flagged(self):
        out = g.check(gemini()[2], CASES)
        for k in ("SET_BY", "SET_AT", "DIMS_CHOSEN_BY"):
            self.assertIn("DISCRETION_UNRECORDED_" + k, flags(out))

    def test_recorded_rule_setter_clean(self):
        self.assertFalse([f for f in flags(g.check(label())) if f.startswith("DISCRETION")])


class C4Restored(unittest.TestCase):
    def test_weather_back_flips_gemini_label(self):
        out = g.check(gemini()[2], CASES)
        w = [r for r in out["restored"] if r["dimension"] == "weather_severity"][0]
        self.assertEqual((w["restored_lo"], w["restored_status"], w["survives"]), (2.0, "inside", "no"))
        self.assertEqual(out["verdict"]["verdict"], "flips")

    def test_label_that_survives(self):
        d = [{"name": "weather", "effect_lo": 14.0, "effect_hi": 14.0, "tag": "observed", "source": "f"}]
        out = g.check(label(40.0, d))
        self.assertEqual(out["restored"][0]["survives"], "yes")
        self.assertEqual(out["verdict"]["verdict"], "survives")

    def test_void_dimension_keeps_it_open(self):
        d = [{"name": "closure", "effect_lo": None, "effect_hi": None, "tag": "void", "source": "x"}]
        self.assertEqual(g.check(label(40.0, d))["verdict"]["verdict"], "unresolved")


class C5C6Partition(unittest.TestCase):
    def test_margin_is_computed_from_measured(self):
        _, _, rec, notes = gemini()
        out = g.check(rec, CASES)
        self.assertEqual((out["partition"]["measured_lo"], out["partition"]["margin_lo"]), (16.0, 1.0))
        self.assertEqual(out["partition"]["status"], "on_the_line")
        self.assertIn("ON_THE_LINE_COLLAPSED_TO_OUTSIDE", flags(out))
        self.assertTrue(any(n.startswith("C5") for n in notes) and any(n.startswith("C6") for n in notes))

    def test_label_contradicting_measure(self):
        self.assertIn("LABEL_CONTRADICTS_MEASURED", flags(g.check(label(5.0))))


class C7C8Hops(unittest.TestCase):
    def test_every_hop_kept_through_cobol(self):
        rec = g.check(gemini()[2], CASES)
        back = g.decode(g.encode(rec))
        self.assertEqual([h["action"] for h in back["hops"]], ["renamed", "inherited"])
        self.assertEqual(back["hops"][0]["from_label"], "late_arrival_16m")
        self.assertIn("RENAMED_UNCHECKED", flags(rec))
        self.assertTrue(rec["verdict"]["unchecked_inheritance"])

    def test_chain_break_flagged(self):
        rec = label()
        rec["hops"] = [{"step": 1, "agent_id": "a", "action": "created", "from_label": "x", "to_label": "y", "rechecked": True},
                       {"step": 2, "agent_id": "b", "action": "inherited", "from_label": "z", "to_label": "late", "rechecked": True}]
        self.assertIn("HOP_CHAIN_BROKEN", flags(g.check(rec)))

    def test_discarded_dims_are_a_table(self):
        rec = g.check(gemini()[2], CASES)
        self.assertEqual([d["name"] for d in g.decode(g.encode(rec))["rule"]["discarded"]],
                         ["weather_severity", "road_closure_status", "remote_cellular_deadzone"])


class C9C10Cobol(unittest.TestCase):
    def test_copybook_file_is_generated_not_hand_edited(self):
        with open(os.path.join(HERE, "GTR.cpy"), encoding="utf-8") as f:
            self.assertEqual(f.read(), g.copybook())

    def test_copybook_fits_72_columns_and_names_fit_30(self):
        for ln in g.copybook().splitlines():
            self.assertLessEqual(len(ln), 72, ln)
            m = re.match(r"\s+(?:\d\d|88)\s+([A-Z0-9-]+)", ln)
            if m and not m.group(1).startswith("PIC"):
                self.assertLessEqual(len(m.group(1)), 30, ln)

    def test_one_depending_on_table_and_it_is_last(self):
        cb = g.copybook()
        self.assertEqual(cb.count("DEPENDING ON"), 1)
        self.assertGreater(cb.index("DEPENDING ON PRP-HOP-COUNT"), cb.index("AIP-PULL OCCURS"))

    def test_value_lists_are_88_levels(self):
        cb = g.copybook()
        for v in ("RUL-SIDES-TWO-SIDED", "PRT-STATUS-ON-THE-LINE", "HOP-ACTION-REVERIFIED", "AIP-TAG-PROPOSED"):
            self.assertIn("88  " + v, cb)
        for f in ("RUL-TOL-LO", "RUL-BOUNDARY-ASSUMPTION", "PRT-COLLISION-NOTES", "RUL-SET-BY", "RST-SURVIVES"):
            self.assertIn(f, cb)

    def test_round_trip_gemini_record(self):
        rec = g.check(gemini()[2], CASES)
        self.assertEqual(g.normalize(rec), g.decode(g.encode(g.normalize(rec))))
        with open(os.path.join(CASES, "gemini_lbt_20261218_fixed.dat"), encoding="utf-8") as f:
            dat = f.read().rstrip("\n")
        self.assertEqual(dat, g.encode(rec))

    def test_codec_refuses_instead_of_truncating(self):
        rec = label()
        rec["subject_text"] = "x" * 81
        with self.assertRaises(g.RecordError):
            g.encode(rec)
        rec = label()
        rec["rule"]["sides"] = "sideways"
        with self.assertRaises(g.RecordError):
            g.encode(rec)
        rec = label(1e12)
        with self.assertRaises(g.RecordError):
            g.encode(rec)

    def test_void_numbers_survive_as_spaces(self):
        rec = g.check(gemini()[2], CASES)
        back = g.decode(g.encode(rec))
        self.assertIsNone([r for r in back["restored"] if r["dimension"] == "road_closure_status"][0]["restored_lo"])


class CobolCompiler(unittest.TestCase):
    @unittest.skipUnless(shutil.which("cobc"), "no COBOL compiler (cobc) on this machine")
    def test_cobol_reads_what_python_wrote(self):
        with tempfile.TemporaryDirectory() as d:
            shutil.copy(os.path.join(HERE, "GTR.cpy"), d)
            shutil.copy(os.path.join(HERE, "cobol", "read_gtr.cbl"), d)
            shutil.copy(os.path.join(CASES, "gemini_lbt_20261218_fixed.dat"), os.path.join(d, "in.dat"))
            c = subprocess.run(["cobc", "-x", "-o", "read_gtr", "read_gtr.cbl"], cwd=d, capture_output=True, text=True)
            self.assertEqual(c.returncode, 0, c.stderr)
            r = subprocess.run([os.path.join(d, "read_gtr")], cwd=d, capture_output=True, text=True)
            out = r.stdout
            self.assertIn("MEASURED=        16.00", out)
            self.assertIn("STATUS=ON THE LINE", out)
            self.assertRegex(out, r"RST1=weather_severity\s+NO")
            self.assertIn("VERDICT=FLIPS", out)
            self.assertRegex(out, r"HOP1=RENAMED\s+late_arrival_16m")


class C11Pulls(unittest.TestCase):
    def test_worked_pulls_present_and_proposed(self):
        rec = g.check(gemini()[2], CASES)
        self.assertEqual([p["pull_id"] for p in rec["ai_pulls"]], ["P1", "P2", "P3", "P4", "P5"])
        self.assertTrue(all(p["tag"] == "proposed" for p in rec["ai_pulls"]))
        self.assertEqual(rec["ai_pulls"][0]["pulled_by"], "moral_register")
        self.assertFalse([f for f in flags(rec) if f.startswith("PULL_")])

    def test_pull_rules(self):
        rec = label()
        rec["ai_pulls"] = [{"pull_id": "P1", "reading": "r", "pulled_by": "consensus", "drops": "", "check": "",
                            "tag": "observed", "source": ""}]
        fl = flags(g.check(rec))
        self.assertTrue({"PULL_NO_CHECK", "PULL_OBSERVED_NO_SOURCE", "PULL_DROPS_UNNAMED"} <= fl)


class SharedWithFixClaim(unittest.TestCase):
    def test_externalized_fix_flips_when_the_left_out_cost_is_put_back(self):
        case = tfa.base_case()
        case["constants"]["make"] = tfa.obs(150, "MJ yr^-1")
        case["lines"][1]["claimant_counts"] = False
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "case.json")
            with open(p, "w") as f:
                json.dump(case, f)
            out = fca.audit(case)
            rec = g.check(g.from_fix_claim(out, out["claims"][0], p, case, d), d)
            self.assertTrue(rec["verdict"]["grounded"])
            self.assertEqual(rec["partition"]["status"], "inside")          # claimant's own count: holds
            made = [r for r in rec["restored"] if r["dimension"] == "wrap_make"][0]
            self.assertEqual(made["survives"], "no")                        # put the factory back: it does not
            self.assertEqual(rec["verdict"]["verdict"], "flips")
            self.assertEqual(g.normalize(rec), g.decode(g.encode(rec)))

    def test_fix_that_holds_survives(self):
        case = tfa.base_case()
        for ln in case["lines"]:
            ln["claimant_counts"] = ln["id"] == "use_heat_kept"
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "case.json")
            with open(p, "w") as f:
                json.dump(case, f)
            out = fca.audit(case)
            rec = g.check(g.from_fix_claim(out, out["claims"][0], p, case, d), d)
            self.assertEqual(rec["verdict"]["verdict"], "survives")

    def test_zero_claim_carries_no_gain_flag(self):
        """WO-FIXCLAIM1 F3 in the shared record: a claim of 0 met by a net of 0 is not a fix that works."""
        case = tfa.base_case()
        case["constants"]["saved"] = tfa.obs(5, "MJ yr^-1")
        case["constants"]["claim"] = tfa.obs(0, "MJ yr^-1")
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "case.json")
            with open(p, "w") as f:
                json.dump(case, f)
            out = fca.audit(case)
            rec = g.check(g.from_fix_claim(out, out["claims"][0], p, case, d), d)
        self.assertIn("NO_GAIN_CLAIMED", rec["verdict"]["flags"].split())
        self.assertIn("NOT_A_GAIN_CLAIM", rec["partition"]["collision_notes"])

    def test_worked_fix_cases_round_trip(self):
        for fn in ("anti_idling_rule.json", "dpf_def_mandate.json"):
            path = os.path.join(CASES, fn)
            case = load(path)
            for sc in [None] + list(case.get("scenarios", {})):
                out = fca.audit(case, sc)
                for cr in out["claims"]:
                    rec = g.check(g.from_fix_claim(out, cr, path, case, HERE), HERE)
                    self.assertTrue(rec["verdict"]["grounded"], (fn, sc, cr["id"]))
                    self.assertEqual(g.normalize(rec), g.decode(g.encode(g.normalize(rec))), (fn, sc, cr["id"]))


if __name__ == "__main__":
    unittest.main()
