"""Known-answer tests for fix_claim_audit. stdlib unittest; run from this folder:
    python3 -m unittest test_fix_claim_audit -v
written by: Claude (claude-opus-5-5) · fix-claim audit tests · 2026-12-19 · co-authored, CC0

The fixtures below are synthetic test cases (numbers chosen so the right answer is known by hand), not claims about
the world. The worked cases in cases/ are checked for structure and pinned verdicts at the end."""
import copy
import json
import os
import subprocess
import sys
import unittest

import fix_claim_audit as fca

HERE = os.path.dirname(os.path.abspath(__file__))
STAGES = fca.REQUIRED_STAGES


def obs(v, unit, lo=None, hi=None):
    d = {"unit": unit, "tag": "OBSERVED", "source": "test fixture"}
    if lo is None:
        d["value"] = v
    else:
        d["lo"], d["hi"] = lo, hi
    return d


def base_case():
    """A fix that does what it claims: wrap a water heater. Claim 100 MJ/yr saved; the wrap costs 5 MJ/yr
    (manufacture + transport, amortized); every stage has a line. Chain fully demonstrated over its claimed range."""
    lines = [
        {"id": "use_heat_kept", "measurand": "E", "stage": "use", "flow": "energy", "effect": "removes",
         "calc": "saved", "tag": "OBSERVED", "source": "fixture", "at": "the house"},
        {"id": "wrap_make", "measurand": "E", "stage": "manufacture", "flow": "energy", "effect": "adds",
         "calc": "make", "tag": "OBSERVED", "source": "fixture", "at": "factory"},
        {"id": "wrap_haul", "measurand": "E", "stage": "transport", "flow": "energy", "effect": "adds",
         "calc": "haul", "tag": "OBSERVED", "source": "fixture", "legs": ["semi"], "at": "highway"},
    ]
    for s in STAGES:
        if s not in ("use", "manufacture", "transport"):
            lines.append({"id": "zero_" + s, "measurand": "E", "stage": s, "flow": "energy", "effect": "adds",
                          "calc": "zero", "tag": "OBSERVED", "source": "fixture: stage checked, nothing moves"})
    return {
        "id": "T-WRAP", "fix": "insulating wrap on a water heater", "functional_unit": "one heater, one year",
        "measurands": {"E": {"unit": "MJ yr^-1", "kind": "energy", "fu": "heater-year"}},
        "constants": {"saved": obs(100, "MJ yr^-1"), "make": obs(3, "MJ yr^-1"), "haul": obs(2, "MJ yr^-1"),
                      "zero": obs(0, "MJ yr^-1"), "claim": obs(90, "MJ yr^-1")},
        "claims": [{"id": "C1", "measurand": "E", "calc": "claim", "text": "saves 90 MJ a year", "terminal": "T"}],
        "lines": lines,
        "nodes": {
            "T": {"says": "wrap keeps heat in", "requires": ["A"], "tag": "OBSERVED", "source": "fixture",
                  "scope": {"room_F": {"claimed": [40, 90], "demonstrated": [30, 100]}}},
            "A": {"says": "wrap material insulates", "requires": [], "tag": "OBSERVED", "source": "fixture",
                  "demonstrated": "yes"},
        },
    }


def run(case, scenario=None):
    return fca.audit(case, scenario)


def claim(out, i=0):
    return out["claims"][i]


def codes(out):
    return {c for c, _, _ in out["flags"]}


class KnownAnswers(unittest.TestCase):
    def test_fix_that_does_what_it_claims_holds(self):
        out = run(base_case())
        c = claim(out)
        self.assertEqual(c["possible"], ["HOLDS"])
        self.assertEqual(c["ledger_verdict"], "HOLDS")
        self.assertEqual(c["chain"]["verdict"], "HOLDS")
        self.assertEqual(c["overall"], "HOLDS")
        self.assertAlmostEqual(c["ledger"]["net"].lo, 95.0)
        self.assertEqual(out["flags"], [])

    def test_costs_larger_than_gain_reverses(self):
        case = base_case()
        case["constants"]["make"] = obs(150, "MJ yr^-1")
        c = claim(run(case))
        self.assertEqual(c["ledger_verdict"], "REVERSES")
        self.assertEqual(c["overall"], "REVERSES")

    def test_real_gain_smaller_than_claim_falls_short(self):
        case = base_case()
        case["constants"]["make"] = obs(40, "MJ yr^-1")      # net 58 < claim 90
        c = claim(run(case))
        self.assertEqual(c["ledger_verdict"], "FALLS_SHORT")
        self.assertEqual(c["overall"], "FALLS_SHORT")

    def test_void_cost_keeps_outcomes_open_and_names_flip(self):
        case = base_case()
        case["constants"]["embodied"] = {"unit": "MJ yr^-1", "tag": "VOID", "where_to_look": "maker's LCA"}
        case["lines"].append({"id": "glue", "measurand": "E", "stage": "extraction", "flow": "energy",
                              "effect": "adds", "calc": "embodied", "tag": "DERIVED"})
        out = run(case)
        c = claim(out)
        self.assertEqual(c["possible"], ["REVERSES", "FALLS_SHORT", "HOLDS"])
        self.assertEqual(c["ledger_verdict"], "UNRESOLVED")
        self.assertIn("embodied", out["void_vars"])
        flips = {f["goal"]: f for f in c["flips"]}
        self.assertAlmostEqual(flips["to REVERSES"]["var_flip"]["value"], 95.0)
        self.assertAlmostEqual(flips["below the claim"]["var_flip"]["value"], 5.0)

    def test_missing_record_never_decides_alone(self):
        """VOID costs cannot rescue a gain that is already negative, and cannot by themselves make one negative."""
        case = base_case()
        case["constants"]["make"] = obs(150, "MJ yr^-1")
        case["constants"]["embodied"] = {"unit": "MJ yr^-1", "tag": "VOID", "where_to_look": "x"}
        case["lines"].append({"id": "glue", "measurand": "E", "stage": "extraction", "flow": "energy",
                              "effect": "adds", "calc": "embodied", "tag": "DERIVED"})
        self.assertEqual(claim(run(case))["ledger_verdict"], "REVERSES")
        case2 = base_case()
        case2["constants"]["kept"] = {"unit": "MJ yr^-1", "tag": "VOID", "where_to_look": "x"}
        case2["lines"].append({"id": "more_kept", "measurand": "E", "stage": "use", "flow": "energy",
                               "effect": "removes", "calc": "kept", "tag": "DERIVED"})
        self.assertEqual(claim(run(case2))["ledger_verdict"], "HOLDS")

    def test_void_gain_can_lift_a_negative_net(self):
        case = base_case()
        case["constants"]["make"] = obs(150, "MJ yr^-1")
        case["constants"]["kept"] = {"unit": "MJ yr^-1", "tag": "VOID", "where_to_look": "x"}
        case["lines"].append({"id": "more_kept", "measurand": "E", "stage": "use", "flow": "energy",
                              "effect": "removes", "calc": "kept", "tag": "DERIVED"})
        self.assertEqual(claim(run(case))["possible"], ["REVERSES", "FALLS_SHORT", "HOLDS"])

    def test_externalized_cost_flagged(self):
        case = base_case()
        case["constants"]["make"] = obs(150, "MJ yr^-1")
        case["lines"][1]["claimant_counts"] = False
        case["lines"][1]["at"] = "factory overseas"
        out = run(case)
        c = claim(out)
        self.assertEqual(c["claimant_verdict"], "HOLDS")
        self.assertEqual(c["ledger_verdict"], "REVERSES")
        self.assertIn("EXTERNALIZED", codes(out))

    def test_interval_crossing_claim_is_unresolved(self):
        case = base_case()
        case["constants"]["make"] = obs(None, "MJ yr^-1", lo=0, hi=30)   # net [68, 98] around claim 90
        c = claim(run(case))
        self.assertEqual(c["possible"], ["FALLS_SHORT", "HOLDS"])
        self.assertEqual(c["ledger_verdict"], "UNRESOLVED")


class ChainGates(unittest.TestCase):
    def i35w(self):
        """The inverse knowledge tree's catch: honest ancestors, one terminal node spending hard."""
        case = base_case()
        case["nodes"] = {
            "span": {"says": "spans river at minimum steel", "requires": ["a", "b", "c", "d"], "tag": "PROPOSED",
                     "basis": "fixture", "scope": {"load": {"claimed": [0, 100], "demonstrated": [0, 63]}}},
            "a": {"says": "a", "requires": [], "tag": "OBSERVED", "source": "f", "demonstrated": "yes"},
            "b": {"says": "b", "requires": [], "tag": "OBSERVED", "source": "f", "demonstrated": "yes"},
            "c": {"says": "c", "requires": [], "tag": "OBSERVED", "source": "f", "demonstrated": "yes"},
            "d": {"says": "d", "requires": [], "tag": "OBSERVED", "source": "f", "demonstrated": "yes"},
        }
        case["claims"][0]["terminal"] = "span"
        return case

    def test_terminal_gap_cannot_hide_behind_honest_ancestors(self):
        case = self.i35w()
        out = run(case)
        ch = claim(out)["chain"]
        self.assertAlmostEqual(ch["terminal_gap"], 0.37)
        self.assertLess(ch["spend"], 0.15 * len(ch["nodes"]))   # the chain average alone would pass
        self.assertEqual(ch["verdict"], "BORROWS")
        self.assertEqual(claim(out)["overall"], "HOLDS_INSIDE_DEMONSTRATED_SCOPE_ONLY")

    def test_without_terminal_gate_it_would_pass(self):
        case = self.i35w()
        case["terminal_tol"] = 1.0
        self.assertEqual(claim(run(case))["chain"]["verdict"], "HOLDS")

    def test_missing_node_ungrounded(self):
        case = base_case()
        case["nodes"]["A"]["requires"] = ["self_healing_alloy"]
        c = claim(run(case))
        self.assertEqual(c["chain"]["verdict"], "UNGROUNDED")
        self.assertEqual(c["chain"]["missing"], ["self_healing_alloy"])
        self.assertEqual(c["overall"], "UNGROUNDED")

    def test_scope_gap_is_computed_not_hand_set(self):
        case = base_case()
        case["nodes"]["T"]["scope"] = {"ambient_F": {"claimed": [-30, 110], "demonstrated": [40, 80]}}
        ch = claim(run(case))["chain"]
        self.assertAlmostEqual(ch["per_node"]["T"]["gap"], round(1 - 40 / 140, 4))
        self.assertEqual(ch["verdict"], "BORROWS")

    def test_void_demonstration_is_unmeasured_not_zero(self):
        case = base_case()
        case["nodes"]["A"]["demonstrated"] = "void"
        ch = claim(run(case))["chain"]
        self.assertEqual(ch["verdict"], "UNMEASURED")
        self.assertIn("A", ch["unknown"])

    def test_contradiction_needs_a_source(self):
        case = base_case()
        case["nodes"]["A"]["contradicted"] = {"tag": "OBSERVED", "source": "field reading"}
        self.assertEqual(claim(run(case))["chain"]["verdict"], "CONTRADICTED")
        case["nodes"]["A"]["contradicted"] = {"tag": "PROPOSED"}
        out = run(case)
        self.assertNotEqual(claim(out)["chain"]["verdict"], "CONTRADICTED")
        self.assertIn("CONTRADICTION_NO_BASIS", codes(out))

    def test_ledger_negative_outranks_chain(self):
        case = base_case()
        case["constants"]["make"] = obs(150, "MJ yr^-1")
        case["nodes"]["A"]["requires"] = ["ghost"]
        self.assertEqual(claim(run(case))["overall"], "REVERSES")


class Rules(unittest.TestCase):
    def test_dropped_boundary_stage(self):
        case = base_case()
        case["lines"] = [ln for ln in case["lines"] if ln["stage"] != "replacement"]
        self.assertIn(("DROPPED_BOUNDARY", "replacement", "no line at all, not even VOID"), run(case)["flags"])

    def test_boundary_cannot_be_narrowed(self):
        case = base_case()
        case["boundary"] = [s for s in STAGES if s != "body"]
        self.assertIn("BOUNDARY_NARROWED", codes(run(case)))

    def test_transport_legs_must_be_named(self):
        case = base_case()
        del case["lines"][2]["legs"]
        self.assertIn("TRANSPORT_LEGS_UNNAMED", codes(run(case)))

    def test_unit_mismatch(self):
        case = base_case()
        case["constants"]["haul"] = obs(2, "MJ")
        self.assertIn("UNIT_MISMATCH", codes(run(case)))

    def test_money_is_not_a_denominator(self):
        case = base_case()
        case["measurands"]["M"] = {"unit": "USD yr^-1", "kind": "other", "fu": "heater-year"}
        self.assertIn("MONEY_DENOMINATOR", codes(run(case)))

    # -- WO-FIXCLAIM1 Gemini return (2026-12-23), S1 items 3, 4, 1; each test fails on PR 979 at 0bdf43d
    def test_money_in_compound_or_other_currency_units_is_caught(self):
        """S1 item 3: has_money matched whole lowercase tokens only, so 'USD/gal', '$/h', '$MJ',
        'dollars_per_hr', 'GBP' and 'JPY' passed with no flag and a full case ran to HOLDS."""
        for u in ("USD/gal", "$/h", "$MJ", "dollars_per_hr", "GBP", "JPY", "\u20ac kg^-1"):
            self.assertTrue(fca.has_money(fca.parse_unit(u)), u)
            case = base_case()
            case["measurands"]["M"] = {"unit": u, "kind": "other", "fu": "heater-year"}
            self.assertIn("MONEY_DENOMINATOR", codes(run(case)), u)
            case = base_case()
            case["constants"]["claim"] = obs(90, u)          # a constant the case uses (constants are read lazily)
            self.assertIn("MONEY_UNIT", codes(run(case)), u)

    def test_mass_and_volume_words_are_not_money(self):
        """'pound' is a mass in a unit and 'cup' a volume; neither may trip the money gate."""
        for u in ("MJ yr^-1", "lb", "pound", "cup", "g bhp^-1 hr^-1", "percent", "kg gal^-1"):
            self.assertFalse(fca.has_money(fca.parse_unit(u)), u)

    def test_reversed_claimed_range_is_refused(self):
        """S1 item 4: claimed [100, -30] took the point branch and gave gap 0.0 (overall HOLDS);
        the same range written [-30, 100] gives gap 1 - 40/130 = 0.3385."""
        case = base_case()
        case["nodes"]["T"]["scope"] = {"ambient_F": {"claimed": [100, -30], "demonstrated": [14, 120]}}
        with self.assertRaises(fca.AuditError) as e:
            run(case)
        self.assertIn("BAD_INTERVAL", str(e.exception))
        case["nodes"]["T"]["scope"] = {"ambient_F": {"claimed": [-30, 100], "demonstrated": [14, 120]}}
        c = claim(run(case))
        self.assertAlmostEqual(c["chain"]["per_node"]["T"]["gap"], round(1 - 86 / 130, 4))

    def test_reversed_demonstrated_range_is_refused(self):
        """S1 item 4: demonstrated [65, 35] gave gap 1.0 silently."""
        case = base_case()
        case["nodes"]["T"]["scope"] = {"room_F": {"claimed": [40, 90], "demonstrated": [100, 30]}}
        with self.assertRaises(fca.AuditError) as e:
            run(case)
        self.assertIn("BAD_INTERVAL", str(e.exception))

    def test_reversed_claimed_range_refused_even_when_demonstrated_is_void(self):
        case = base_case()
        case["nodes"]["T"]["scope"] = {"room_F": {"claimed": [90, 40], "demonstrated": "void"}}
        with self.assertRaises(fca.AuditError):
            run(case)

    def test_zero_claim_is_not_a_gain_claim(self):
        """S1 item 1: claim 0 with net 0 printed HOLDS. A claim of no gain is not a fix that works."""
        case = base_case()
        case["constants"]["saved"] = obs(5, "MJ yr^-1")     # removes 5, adds 3 + 2: net 0
        case["constants"]["claim"] = obs(0, "MJ yr^-1")
        out = run(case)
        c = claim(out)
        self.assertEqual(fca.fq(c["ledger"]["net"]), fca.fq(fca.Q(0.0, 0.0, {"MJ": 1, "yr": -1})))
        self.assertEqual(c["possible"], ["NOT_A_GAIN_CLAIM"])
        self.assertEqual(c["overall"], "NOT_A_GAIN_CLAIM")
        self.assertIn("CLAIM_NOT_POSITIVE", codes(out))
        self.assertNotIn("HOLDS", c["possible"])

    def test_negative_claim_is_not_a_gain_claim(self):
        """Coordinator's check on the same code: claim -2 with net -1.06 gave REVERSES + HOLDS (UNRESOLVED)."""
        case = base_case()
        case["constants"]["saved"] = obs(3.94, "MJ yr^-1")  # net 3.94 - 5 = -1.06
        case["constants"]["claim"] = obs(-2, "MJ yr^-1")
        c = claim(run(case))
        self.assertEqual(c["ledger_verdict"], "NOT_A_GAIN_CLAIM")
        self.assertEqual(c["overall"], "NOT_A_GAIN_CLAIM")

    def test_claim_interval_reaching_zero_is_not_a_gain_claim(self):
        """the verdict uses the claim's low end; a claim of [0, 5] guarantees no gain."""
        case = base_case()
        case["constants"]["claim"] = obs(None, "MJ yr^-1", 0, 5)
        self.assertEqual(claim(run(case))["overall"], "NOT_A_GAIN_CLAIM")

    def test_smallest_positive_claim_still_scores(self):
        """the gate is lo <= 0 only: a claim of 0.01 met by net 95 still HOLDS."""
        case = base_case()
        case["constants"]["claim"] = obs(0.01, "MJ yr^-1")
        self.assertEqual(claim(run(case))["overall"], "HOLDS")

    def test_gemini_curtain_case_holds_as_hand_traced(self):
        """WO-FIXCLAIM1 S3: Gemini's own fix (insulated bunk curtain), hand-traced NOT_RUN as net 1.54 vs claim 1.2,
        HOLDS / HOLDS / HOLDS. A second family's fix that holds, run here as received."""
        with open(os.path.join(HERE, "cases", "gemini_curtain_case_as_received.json"), encoding="utf-8") as f:
            out = run(json.load(f))
        c = claim(out)
        self.assertEqual(fca.fq(c["ledger"]["net"]), "1.54")
        self.assertEqual((c["ledger_verdict"], c["chain"]["verdict"], c["overall"]), ("HOLDS", "HOLDS", "HOLDS"))
        self.assertEqual(out["flags"], [])

    # -- WO-FIXCLAIM1 GPT return (PR 1123, 2026-12-23), NOTE-1 N2-N4 and S1; each fails at f1c4a2a2
    def _all_units(self, u, unit_map=None):
        case = base_case()
        case["measurands"]["E"]["unit"] = u
        for k in case["constants"].values():
            k["unit"] = u
        if unit_map:
            case["unit_map"] = unit_map
        return run(case)

    def test_money_case_never_prints_a_physical_verdict(self):
        """N3: USD/gal and GBP were flagged but ledger, chain and overall all printed HOLDS. Now the ledger and overall
        say NOT_PHYSICAL; the chain is still printed on its own (it is about evidence, not units)."""
        for u in ("GBP", "JPY", "USD/gal", "$/h", "AED"):
            c = claim(self._all_units(u))
            self.assertEqual(c["ledger_verdict"], "NOT_PHYSICAL", u)
            self.assertEqual(c["overall"], "NOT_PHYSICAL", u)
            self.assertNotIn("HOLDS", c["possible"], u)
            self.assertEqual(c["chain"]["verdict"], "NOT_SCORED", u)          # Grok NOTE-2 B-CHAIN
            self.assertEqual(c["chain"]["evidence_verdict"], "HOLDS", u)
            self.assertNotIn("HOLDS", fca.report(self._all_units(u)), u)

    def test_currency_missing_from_the_set_still_gets_no_verdict(self):
        """N4: AED had no flag and printed HOLDS. A currency not in MONEY_TOKENS is also not a physical token."""
        out = self._all_units("XAU")              # gold, troy ounce, an ISO code deliberately not in either table
        self.assertEqual(claim(out)["overall"], "UNIT_UNMAPPED")
        self.assertIn("UNIT_UNMAPPED", codes(out))
        self.assertEqual(claim(self._all_units("XOF"))["overall"], "NOT_PHYSICAL")   # ISO 4217, now in the code table

    def test_ambiguous_unit_asks_and_a_mapping_answers(self):
        """N4: COP was read as money though it can be a coefficient of performance; pound passed as nothing.
        Both now ask; a unit_map entry answers, and money can never be mapped away."""
        for u in ("COP", "pound", "ton"):
            out = self._all_units(u)
            self.assertEqual(claim(out)["overall"], "UNIT_AMBIGUOUS", u)
            self.assertIn("UNIT_AMBIGUOUS", codes(out), u)
        self.assertEqual(claim(self._all_units("COP", {"COP": "dimensionless coefficient of performance"}))["overall"],
                         "HOLDS")
        self.assertEqual(claim(self._all_units("GBP", {"GBP": "energy"}))["overall"], "NOT_PHYSICAL")

    def test_unknown_token_gets_no_verdict(self):
        """an unknown word asks; mapped by the case it is still the case's own word (Vibe NOTE-3 V4): no verdict."""
        self.assertEqual(claim(self._all_units("widget"))["overall"], "UNIT_UNMAPPED")
        self.assertEqual(claim(self._all_units("widget", {"widget": "count of widgets"}))["overall"],
                         "UNIT_UNCONFIRMED")
        self.assertEqual(claim(self._all_units("items"))["overall"], "HOLDS")   # the known count word scores

    def test_bad_unit_map_is_refused(self):
        case = base_case()
        case["unit_map"] = {"widget": ""}
        with self.assertRaises(fca.AuditError):
            run(case)

    def test_line_in_another_unit_blocks_the_verdict(self):
        """same gate: a line summed into the ledger in another unit used to be relabelled and could give HOLDS."""
        case = base_case()
        case["constants"]["haul"] = obs(2, "MJ")
        out = run(case)
        self.assertIn("UNIT_MISMATCH", codes(out))
        self.assertEqual(claim(out)["overall"], "UNIT_MISMATCH")

    def test_zero_claim_guard_at_both_entry_points(self):
        """N2: Audit.outcomes(Q(0,0), Q(0,0)) called on its own still returned HOLDS."""
        z = fca.Q(0.0, 0.0, {})
        self.assertEqual(fca.Audit.outcomes(z, z, False, False), ["NOT_A_GAIN_CLAIM"])
        self.assertEqual(fca.Audit.outcomes(z, fca.Q(-2.0, -2.0, {}), False, False), ["NOT_A_GAIN_CLAIM"])
        self.assertEqual(fca.Audit.outcomes(z, fca.Q(None, None, {}, True), False, False), ["UNMEASURED_CLAIM"])
        self.assertEqual(fca.Audit.outcomes(fca.Q(95.0, 95.0, {}), fca.Q(90.0, 90.0, {}), False, False), ["HOLDS"])

    def test_shared_variable_is_flagged(self):
        """S1: saved = [100, 110], line calc "saved - saved + claim" is exactly the claim (90), net 85, FALLS_SHORT;
        interval arithmetic treats the two uses as independent and prints UNRESOLVED. The enclosure is valid, so the
        verdict stays as computed; the flag says why it is wider than exact."""
        case = base_case()
        case["constants"]["saved"] = obs(None, "MJ yr^-1", 100, 110)
        case["lines"][0]["calc"] = "saved - saved + claim"
        out = run(case)
        self.assertEqual(claim(out)["ledger_verdict"], "UNRESOLVED")
        self.assertIn("INTERVAL_DEPENDENCY", codes(out))
        case["lines"][0]["calc"] = "claim"
        self.assertNotIn("INTERVAL_DEPENDENCY", codes(run(case)))
        self.assertEqual(claim(run(case))["ledger_verdict"], "FALLS_SHORT")

    # -- WO-FIXCLAIM1 Grok NOTE-2 return (PR 1128, 2026-12-23) and the same class elsewhere; each fails at 29b8a6a3
    def _refused(self, case, word="BAD_"):
        with self.assertRaises(fca.AuditError) as e:
            run(case)
        self.assertIn(word, str(e.exception))

    def test_non_finite_or_non_number_scope_ends_are_refused(self):
        """B-NaN: claimed [0, nan] gave HOLDS with terminal gap nan; demonstrated [nan, 1] gave gap 0, HOLDS. NaN
        compares False with everything, so it passed the lo > hi check. A null crashed with a bare TypeError."""
        nan, inf = float("nan"), float("inf")
        bad = [([0, nan], [0, 1]), ([nan, 0], [0, 1]), ([nan, nan], [0, 1]), ([0, 1], [nan, 1]), ([0, inf], [0, 1]),
               ([0, None], [0, 1]), (["0", 1], [0, 1]), ([0, 1], [0, None]), ([0, 1, 2], [0, 1]), ([True, 1], [0, 1])]
        for cl, dm in bad:
            case = base_case()
            case["nodes"]["T"]["scope"] = {"room_F": {"claimed": cl, "demonstrated": dm}}
            self._refused(case)

    def test_non_finite_or_non_number_constants_are_refused(self):
        nan, inf = float("nan"), float("inf")
        for spec in ({"value": nan}, {"value": inf}, {"value": None}, {"value": "100"}, {"value": True},
                     {"lo": 0, "hi": nan}, {"lo": nan, "hi": 1}, {"lo": -inf, "hi": 1}):
            case = base_case()
            case["constants"]["saved"] = dict({"unit": "MJ yr^-1", "tag": "OBSERVED", "source": "fixture"}, **spec)
            self._refused(case)

    def test_calc_cannot_make_a_non_finite_number(self):
        for calc in ("saved * 1e999", "saved ** 13", "saved * 1e308 * 10"):
            case = base_case()
            case["lines"][0]["calc"] = calc
            self._refused(case)
        case = base_case()
        case["constants"]["big"] = obs(1e200, "MJ yr^-1")
        case["constants"]["big2"] = obs(1e200, "1")
        case["lines"][0]["calc"] = "big * big2"
        self._refused(case)

    def test_tolerances_must_be_shares(self):
        for k, v in (("terminal_tol", float("nan")), ("chain_tol", 2), ("terminal_tol", -0.1), ("chain_tol", "0.15")):
            case = base_case()
            case[k] = v
            self._refused(case)

    def test_demonstrated_word_must_be_yes_no_or_void(self):
        case = base_case()
        case["nodes"]["A"]["demonstrated"] = "maybe"
        self._refused(case, "BAD_DEMONSTRATED")

    def test_bad_unit_exponent_is_a_clean_refusal(self):
        case = base_case()
        case["measurands"]["E"]["unit"] = "MJ yr^x"
        self._refused(case, "BAD_UNIT")

    def test_unit_map_cannot_launder_money(self):
        """B-MAP: {"COP": "Colombian peso"}, {"BTC": "energy"}, {"XOF": "count"} all gave overall HOLDS."""
        for u, m in (("COP", "Colombian peso"), ("BTC", "energy"), ("XOF", "count"), ("COP", "count of pesos"),
                     ("widget", "energy worth $2")):
            self.assertEqual(claim(self._all_units(u, {u: m}))["overall"], "NOT_PHYSICAL", (u, m))
        for u in ("kUSD", "usdgal", "GBPgal^-1", "USDT", "\u20bf", "\u0e3f", "\uff04MJ", "\u20a6"):
            self.assertEqual(claim(self._all_units(u))["overall"], "NOT_PHYSICAL", u)

    def test_unit_map_answer_must_name_a_dimension(self):
        case = base_case()
        case["unit_map"] = {"widget": "thing"}
        self._refused(case, "BAD_UNIT_MAP")
        self.assertEqual(claim(self._all_units("pound", {"pound": "mass, lb"}))["overall"], "HOLDS")

    def test_ambiguous_piece_inside_a_compound_asks(self):
        """COP/h came out UNIT_UNMAPPED; the ambiguous piece now asks, and a map of the whole token answers."""
        self.assertEqual(claim(self._all_units("COP/h"))["overall"], "UNIT_AMBIGUOUS")
        self.assertEqual(claim(self._all_units("COP/h", {"COP/h": "dimensionless coefficient per hour"}))["overall"],
                         "HOLDS")

    def test_no_holds_word_on_a_gated_or_no_gain_case(self):
        """B-CHAIN: a GBP case printed CHAIN HOLDS beside ledger and overall NOT_PHYSICAL."""
        for u in ("GBP", "pound", "widget"):
            out = self._all_units(u)
            self.assertNotIn("HOLDS", fca.report(out), u)
            self.assertEqual(claim(out)["chain"]["not_scored_because"], claim(out)["ledger_verdict"])
        case = base_case()
        case["constants"]["saved"] = obs(5, "MJ yr^-1")
        case["constants"]["claim"] = obs(0, "MJ yr^-1")
        out = run(case)
        self.assertNotIn("HOLDS", fca.report(out))
        self.assertIn("NOT_SCORED (NOT_A_GAIN_CLAIM)", fca.report(out))

    def test_case_mapping_is_shown_beside_the_verdict(self):
        """an answer to a token the tool asked about scores, and the verdict carries the answer and the flag
        UNIT_MAPPED_BY_CASE, so a reader sees what the HOLDS rests on."""
        out = self._all_units("COP", {"COP": "dimensionless coefficient of performance"})
        self.assertEqual(claim(out)["overall"], "HOLDS")
        self.assertIn("UNIT_MAPPED_BY_CASE", codes(out))
        self.assertIn("unit map     COP = dimensionless coefficient of performance", fca.report(out))
        self.assertNotIn("UNIT_MAPPED_BY_CASE", codes(run(base_case())))

    # -- WO-FIXCLAIM1 Vibe NOTE-3 return (Slack #bus-relay 2026-12-27, filed in PR 1194); each fails at c59a920f
    def test_mapped_unknown_word_gets_no_unqualified_verdict(self):
        """V4: {'loonie': 'energy'} gave HOLDS with only a flag. The tool cannot check a word it does not know."""
        out = self._all_units("loonie", {"loonie": "energy"})
        self.assertEqual(claim(out)["overall"], "UNIT_UNCONFIRMED")
        self.assertIn("UNIT_UNCONFIRMED", codes(out))
        self.assertNotIn("HOLDS", fca.report(out))
        self.assertEqual(claim(out)["chain"]["not_scored_because"], "UNIT_UNCONFIRMED")
        self.assertIn("evidence_verdict", claim(out)["chain"])

    def test_currency_code_in_a_mapped_or_glued_token_is_money(self):
        """F12: lowercase xof / btc and glued kAED, AEDgal, BTCgal mapped to energy gave HOLDS."""
        for u in ("xof", "btc", "kAED", "AEDgal", "BTCgal"):
            self.assertEqual(claim(self._all_units(u, {u: "energy"}))["overall"], "NOT_PHYSICAL", u)
        for u in ("kAED", "AEDgal", "BTCgal"):
            self.assertEqual(claim(self._all_units(u))["overall"], "NOT_PHYSICAL", u)

    def test_every_unicode_currency_sign_is_money(self):
        """F12: 18 Unicode Sc signs (U+00A4, U+058F, U+FDFC, U+FFE6, U+1E2FF ...) mapped to energy gave HOLDS."""
        import unicodedata
        signs = [chr(c) for c in range(0x110000) if unicodedata.category(chr(c)) == "Sc"]
        self.assertGreaterEqual(len(signs), 63)
        for ch in signs:
            self.assertTrue(fca.text_has_money(ch), hex(ord(ch)))
        for ch in ("\u00a4", "\u058f", "\ufdfc", "\uffe6", "\U0001e2ff"):
            self.assertEqual(claim(self._all_units(ch, {ch: "energy"}))["overall"], "NOT_PHYSICAL", hex(ord(ch)))

    def test_huge_integers_are_a_clean_refusal(self):
        """F11: a huge integer in a node range or a tolerance raised a raw OverflowError."""
        case = base_case()
        case["nodes"]["T"]["scope"]["room_F"]["claimed"] = [40, 10 ** 400]
        self._refused(case, "BAD_NUMBER")
        case = base_case()
        case["terminal_tol"] = 10 ** 400
        self._refused(case, "BAD_NUMBER")
        case = base_case()
        case["constants"]["saved"] = obs(10 ** 400, "MJ yr^-1")
        self._refused(case, "BAD_NUMBER")

    def test_finite_numbers_cannot_add_up_to_infinity(self):
        """F11: two 1e308 removal lines gave a net of inf and HOLDS; a node range [-1e308, 1e308] gave HOLDS."""
        case = base_case()
        case["constants"]["saved"] = obs(1e308, "MJ yr^-1")
        case["lines"].append(dict(case["lines"][0], id="use_heat_kept_2"))
        self._refused(case, "BAD_NUMBER")
        case = base_case()
        case["nodes"]["T"]["scope"]["room_F"] = {"claimed": [-1e308, 1e308], "demonstrated": [-1e308, 1e308]}
        self._refused(case, "BAD_INTERVAL")
        with self.assertRaises(fca.AuditError):
            fca.q_mul(fca.Q(1e200, 1e200, {}), fca.Q(1e200, 1e200, {}))

    def test_unit_exponent_keeps_the_calc_limit(self):
        """F15: 'MJ yr^999' scored though calc exponents stop at 12."""
        case = base_case()
        for k in case["constants"]:
            case["constants"][k]["unit"] = "MJ yr^999"
        case["measurands"]["E"]["unit"] = "MJ yr^999"
        self._refused(case, "BAD_UNIT")
        self.assertEqual(fca.parse_unit("MJ yr^-12"), {"MJ": 1, "yr": -12})

    def test_physical_units_still_score(self):
        for u in ("MJ", "kWh", "MMBtu", "J s^-1", "g bhphr^-1"):
            self.assertEqual(claim(self._all_units(u))["overall"], "HOLDS", u)

    def test_non_energy_claim_needs_energy_ledger(self):
        case = base_case()
        case["measurands"]["P"] = {"unit": "g yr^-1", "kind": "emission", "fu": "other-unit"}
        case["constants"]["pm"] = obs(10, "g yr^-1")
        case["claims"].append({"id": "C2", "measurand": "P", "calc": "pm", "text": "cuts soot"})
        case["lines"].append({"id": "soot_cut", "measurand": "P", "stage": "use", "flow": "emission",
                              "effect": "removes", "calc": "pm", "tag": "OBSERVED", "source": "f"})
        out = run(case)
        self.assertIn("GAIN_WITHOUT_ENERGY_ACCOUNT", codes(out))
        self.assertIn("NO_DISPLACEMENT_COUNTED", codes(out))

    def test_energy_price_of_a_non_energy_claim(self):
        case = base_case()
        case["measurands"]["P"] = {"unit": "g yr^-1", "kind": "emission", "fu": "heater-year"}
        case["constants"]["pm"] = obs(10, "g yr^-1")
        case["claims"].append({"id": "C2", "measurand": "P", "calc": "pm", "text": "cuts soot"})
        case["lines"] += [
            {"id": "soot_cut", "measurand": "P", "stage": "use", "flow": "emission", "effect": "removes",
             "calc": "pm", "tag": "OBSERVED", "source": "f"},
            {"id": "soot_made", "measurand": "P", "stage": "manufacture", "flow": "emission", "effect": "adds",
             "calc": "pm * 0", "tag": "OBSERVED", "source": "f"}]
        c = [c for c in run(case)["claims"] if c["id"] == "C2"][0]
        # energy ledger: removes 100, adds 5 -> cost -95 MJ per 10 g -> -9.5 MJ/g (the wrap pays for itself)
        self.assertAlmostEqual(c["energy_price"]["price"].lo, -9.5)

    def test_void_must_be_named(self):
        case = base_case()
        case["constants"]["x"] = {"unit": "MJ yr^-1", "tag": "VOID"}
        case["lines"].append({"id": "lx", "measurand": "E", "stage": "body", "flow": "body_load", "effect": "adds",
                              "calc": "x", "tag": "DERIVED"})
        self.assertIn("VOID_UNNAMED", codes(run(case)))

    def test_observed_needs_source_and_derived_needs_calc(self):
        case = base_case()
        case["constants"]["make"] = {"value": 3, "unit": "MJ yr^-1", "tag": "OBSERVED"}
        case["constants"]["haul"] = {"value": 2, "unit": "MJ yr^-1", "tag": "DERIVED"}
        cs = codes(run(case))
        self.assertIn("NO_SOURCE", cs)
        self.assertIn("NO_BASIS", cs)

    def test_derived_constants_and_cycles(self):
        case = base_case()
        case["constants"]["half"] = {"calc": "saved / 2", "unit": "MJ yr^-1", "tag": "DERIVED"}
        case["claims"][0]["calc"] = "half"
        self.assertAlmostEqual(claim(run(case))["claim"].lo, 50.0)
        case["constants"]["p"] = {"calc": "q", "unit": "1", "tag": "DERIVED"}
        case["constants"]["q"] = {"calc": "p", "unit": "1", "tag": "DERIVED"}
        case["claims"][0]["calc"] = "saved * p"
        with self.assertRaises(fca.AuditError) as e:
            run(case)
        self.assertIn("CONST_CYCLE", str(e.exception))

    def test_calc_is_sandboxed(self):
        for bad in ("__import__('os')", "saved.real", "[saved]", "saved ** saved", "lambda: 1"):
            case = base_case()
            case["claims"][0]["calc"] = bad
            with self.assertRaises(fca.AuditError):
                run(case)

    def test_interval_arithmetic(self):
        u = {}
        a, b = fca.Q(1, 2, u), fca.Q(-3, 4, u)
        m = fca.q_mul(a, b)
        self.assertEqual((m.lo, m.hi), (-6, 8))
        s = fca.q_add(a, b, -1)
        self.assertEqual((s.lo, s.hi), (-3, 5))
        with self.assertRaises(fca.AuditError):
            fca.q_div(a, b)
        p = fca.q_pow(fca.Q(-2, 3, u), 2)
        self.assertEqual((p.lo, p.hi), (0, 9))

    def test_division_carries_units(self):
        q = fca.eval_calc("a / b", lambda n: {"a": fca.Q(10, 10, {"MJ": 1}), "b": fca.Q(2, 5, {"MJ": 1, "gal": -1})}[n])
        self.assertEqual(q.unit, {"gal": 1})
        self.assertEqual((q.lo, q.hi), (2, 5))

    def test_energy_price_counts_only_lines_serving_the_claim(self):
        case = base_case()
        case["measurands"]["P"] = {"unit": "g yr^-1", "kind": "emission", "fu": "heater-year"}
        case["constants"]["pm"] = obs(10, "g yr^-1")
        case["claims"].append({"id": "C2", "measurand": "P", "calc": "pm", "text": "cuts soot"})
        case["lines"] += [
            {"id": "soot_cut", "measurand": "P", "stage": "use", "flow": "emission", "effect": "removes",
             "calc": "pm", "tag": "OBSERVED", "source": "f"},
            {"id": "soot_made", "measurand": "P", "stage": "manufacture", "flow": "emission", "effect": "adds",
             "calc": "pm * 0", "tag": "OBSERVED", "source": "f"}]
        for ln in case["lines"]:
            if ln["id"] == "wrap_make":
                ln["serves"] = ["C2"]
            elif ln["measurand"] == "E":
                ln["serves"] = ["C1"]
        c = [c for c in run(case)["claims"] if c["id"] == "C2"][0]
        self.assertAlmostEqual(c["energy_price"]["price"].lo, 0.3)   # 3 MJ / 10 g, only the line serving C2

    def test_units(self):
        self.assertEqual(fca.parse_unit("J gal^-1 gal h^-1"), {"J": 1, "h": -1})
        self.assertEqual(fca.unit_str(fca.parse_unit("1")), "1")


def run_safe(case):
    return fca.audit(case)


class WorkedCases(unittest.TestCase):
    """Structure and pinned verdicts for the two worked cases (inputs to test, not conclusions)."""
    FILES = {"anti_idling": "anti_idling_rule.json", "dpf_def": "dpf_def_mandate.json"}

    def load(self, key):
        with open(os.path.join(HERE, "cases", self.FILES[key]), encoding="utf-8") as f:
            return json.load(f)

    def all_runs(self, case):
        return [fca.audit(case, s) for s in [None] + list(case.get("scenarios", {}))]

    def test_cases_load_and_carry_no_hard_flags(self):
        hard = {"UNIT_MISMATCH", "DROPPED_BOUNDARY", "BOUNDARY_NARROWED", "NO_SOURCE", "NO_BASIS", "VOID_UNNAMED",
                "MONEY_DENOMINATOR", "MONEY_UNIT", "BAD_TAG", "BAD_FLOW", "BAD_EFFECT", "TRANSPORT_LEGS_UNNAMED",
                "GAIN_WITHOUT_ENERGY_ACCOUNT", "NO_DISPLACEMENT_COUNTED", "CONTRADICTION_NO_BASIS"}
        for key in self.FILES:
            for out in self.all_runs(self.load(key)):
                self.assertEqual(codes(out) & hard, set(), (key, out["scenario"], out["flags"]))

    def test_every_value_is_tagged(self):
        for key in self.FILES:
            case = self.load(key)
            for cid, c in case["constants"].items():
                self.assertIn(c.get("tag"), fca.TAGS, (key, cid))
            for ln in case["lines"]:
                self.assertIn(ln.get("tag"), fca.TAGS, (key, ln["id"]))
            for nid, n in case["nodes"].items():
                self.assertIn(n.get("tag"), fca.TAGS, (key, nid))

    def test_anti_idling_pinned(self):
        case = self.load("anti_idling")
        got = {(o["scenario"], c["id"]): (c["ledger_verdict"], c["chain"]["verdict"], c["overall"])
               for o in self.all_runs(case) for c in o["claims"]}
        with open(os.path.join(HERE, "cases", "pinned_verdicts.json"), encoding="utf-8") as f:
            pinned = json.load(f)["anti_idling"]
        self.assertEqual({"%s|%s" % k: list(v) for k, v in got.items()}, pinned)

    def test_dpf_def_pinned(self):
        case = self.load("dpf_def")
        got = {(o["scenario"], c["id"]): (c["ledger_verdict"], c["chain"]["verdict"], c["overall"])
               for o in self.all_runs(case) for c in o["claims"]}
        with open(os.path.join(HERE, "cases", "pinned_verdicts.json"), encoding="utf-8") as f:
            pinned = json.load(f)["dpf_def"]
        self.assertEqual({"%s|%s" % k: list(v) for k, v in got.items()}, pinned)

    def test_cli_runs(self):
        for key, fn in self.FILES.items():
            p = subprocess.run([sys.executable, os.path.join(HERE, "fix_claim_audit.py"),
                                os.path.join(HERE, "cases", fn)], capture_output=True, text=True)
            self.assertEqual(p.returncode, 0, p.stderr)
            self.assertIn("OVERALL", p.stdout)


if __name__ == "__main__":
    unittest.main()
