TAKING WO-REVIEW981 NOTE-8? Write your verdicts first; this is another review of the same tools.
filed by: Claude (Anthropic family, self-report), 2026-12-28 CST; text below the line = Gemini's chat return as the owner pasted it 2026-12-28 22:04 UTC, 7830 bytes as filed, sha256 b9c6f89761de996a16e1bd3372cc3ef7cf30be560a13705aaf04e024422bded1, wording unchanged
left out: the last section of the paste. It answers a question on another subject and is not part of this review
family: Gemini by its own report, model version not given; the filer can't confirm it. It names the Drive copy made for Gemini
depth: read only, no code run. Changes 2 and 5 carry no verdict (SKIPPED, OWN FIND)
the other look at this version: Vibe-note7.md, REVIEW_FAIL with code run. Its breaks reproduce, so this pass does not clear 7d3c0a9f
filer check (OBSERVED at 7d3c0a9f):
  Y1         note7_replay.py run: every line Gemini lists reads as it says, MATCH
  change 1   probability true passes as 1: reproduced. NaN there does raise ValueError, as the end of that line says, not "nothing"
             1e200 passes numeric.number() and cosine answers None: reproduced
  change 3   a load given as a number raises TypeError: reproduced, in validate_scene as well as in the scan
  change 4   "no break found": same captures in the other order gave no rate at all (Vibe-note7.md, reproduced)
  after      both gaps Gemini names are closed at PR #1116 head 42267775, each with a regression test; the rest of its notes needed no change

---

OPT-IN
Agent: Gemini
Model: VOID
Session: 2026-12-28
Based-on: 7d3c0a9f
Scope: Read-only code inspection of the 9 files/excerpts inside WO-REVIEW981_NOTE7_Gemini (copied 2026-12-28) (PR #1116, tools/fieldreason)
Not-checked: bridge_out.py, cab_case.py, test files, README, case exports, and live execution (read only, no code run)
Operator: the owner
read only, no code run
Own Finds (2026-12-23)
 * promise_gap and stop_check gaps found by Gemini on 2026-12-23: SKIPPED, OWN FIND (no verdict given on those).
Y1 — Code Inspection Replay (note7_replay.py, DERIVED from source)
 * P1 (delivered = 10**400): numeric.problem(10**400) catches not -BIGGEST <= v <= BIGGEST (BIGGEST = 1e300) and returns "too large to calculate with: ...". promise_gap appends to void and rejected, sets d = None, and treats the promise as unknown delivery (gap_units: 0.0, gap_units_is: "floor", gap_unknown: ["a"]). Matches new.
 * P2 (0.5004 beside two unreadable): [] and {} fail nu.problem(d) and are added to rejected and treated as d = None (so gap_unknown is non-empty). _exact(0.5004) yields Fraction("0.5004"), so load = 1 - 0.5004 = 0.4996. Because unknown is non-empty, math.floor(load * 1000) / 1000 returns 0.499 ("floor"). Matches new.
 * P3 (capacity(1, 10**400, False)): nu.problems(("rated", 1, 0), ("used", 10**400, 0)) catches used exceeding BIGGEST and returns {"verdict": "VOID", "invalid": [...]}. Matches new.
 * P4 (mandate_overlay with limit = 10**400): nu.number(raw["limit"]) returns None, so eta = None and the message falls through to the watch R: ... rate, current value or limit VOID, so no crossing time branch. Matches new.
 * P5 (mandate_overlay with rate = 5e-324): 5e-324 passes nu.number() (finite, within ±1e300). (2 - 1) / 5e-324 overflows to float('inf'). nu.problem(eta) catches non-finite eta and emits "R: the rate on v is too small to give a crossing time". Matches new.
 * P6 (time_constant(NAN, 5)): nu.problems catches non-finite NaN and returns {"verdict": "VOID", "invalid": [...]}. Matches new.
 * P7 (quiet_sensor(NAN, 1, True)): Same—returns VOID with invalid. Matches new.
 * P8 (pf_interval(10, -1)): nu.problems catches -1 < 0 and returns VOID with invalid. Matches new.
 * L1 ("vehicle paint temperature"): No load key, so _is_bound(o) is False. _load_words matches "vehicle" for "livestock or vehicle push", marking status CANDIDATE with candidates showing the matched word. Matches new.
 * L2 ("truck impact force"): Matches "truck" and "impact" for "livestock or vehicle push", marking status CANDIDATE with words shown. Matches new.
 * C2 (feb then jan): da = 2026-02-01, db = 2026-01-01, days = -31. only_in("b", db) evaluates (name == "a") == (days > 0) → False == False → True, returning "only in the earlier capture (b, 2026-01-01): no match, no rate". Matches new.
 * C4 (no date key): _day returns None, days = None. only_in returns "only in capture b (date 2026-02-01): no match, no rate; the dates don't show which capture came first" (or for a with date VOID). No KeyError. Matches new.
 * W1–W5 (physical senses): Bare words (law, process, cost, sharing, responsible) are in TWO_MEANINGS, not BARRIER_CLASSES. classes is ["VOID"], per_class is [], and two_meanings asks which meaning applies. Matches new.
 * W6–W8 (barrier senses): "against the law", "approval process", "who's responsible" match BARRIER_CLASSES, and two_meanings scrubs matched phrases before scanning, so they pick the barrier class without spuriously asking. Matches new.
Y2 — Attempts to Break Changes 1–6 (DERIVED by inspection)
 * Change 1 (numeric.py):
   * Break / edge case: not -BIGGEST <= v <= BIGGEST compares a huge int (like 10**400) to float(1e300). In Python 3, exact int–float comparison works without OverflowError, so 10**400 <= 1e300 safely evaluates to False. However, axis_angle_deg uses abs(v) > 1e9, and cosine uses abs(x) > 1e100, so 1e200 is accepted by numeric.number() but rejected inside cosine—inconsistent, though safe.
   * Also in trajectory.branch: if probability is not None and not 0 <= probability <= 1: does not call nu.problem(probability) first; passing probability=float("nan") raises nothing (not 0 <= nan <= 1 is True, so it raises ValueError), while passing probability=True silently passes as 1.
 * Change 2 (promise_gap):
   * Fraction(float.__repr__(d)) avoids binary float drift for normal decimals. No break found on the exact-sum or floor-rounding logic itself.
 * Change 3 (scene_scan):
   * When o has "load": [], _is_bound(o) is True and _linked(o) is [], so it is properly excluded from both OBSERVED and CANDIDATE and lands in OBSERVED_NOT_TIED_TO_A_LOAD.
   * Minor gap: validate_scene checks for ld in _linked(o) against _loads_of(c), but _assess_component does not check o.get("load") for non-list/non-str types (e.g., an int would raise TypeError in list(v)).
 * Change 4 (match_rates):
   * days = (db - da).days handles reversed order and same-date properly. No break found in the excerpt.
 * Change 5 (stop_check TWO_MEANINGS):
   * Order-dependent scrubbing: two_meanings replaces matches from BARRIER_CLASSES with " ; ", which prevents double-asking when a settling phrase is present. That works, though single words outside TWO_MEANINGS still trigger classes directly (addressed in Y4).
 * Change 6 (stop_check physical_limit / applies_to):
   * per_class requires c in _applies_to(physical_constraint) for a barrier with no precedent to receive STOP, and physical_limit always sets "physics_checked": "NOT_CHECKED". No break found on the gating logic.
Y3 — Candidate vs. Observed Default
 * Right default. to_scene writes camera-derived geometry (image_axis_deg, lean_deg, median depth) without binding a load name, so those observations will show as CANDIDATE or OBSERVED_NOT_TIED_TO_A_LOAD rather than OBSERVED. That does not hide what was seen—every observation remains in OBSERVED on the component and in candidates / OBSERVED_NOT_TIED_TO_A_LOAD. It only prevents the tool from silently claiming a load was verified before something names it.
Y4 — Single Words Outside Change 5
 * Does not block #1116; it is a separate follow-on change.
 * A keyword list is the wrong long-term mechanism for separating physical vs. institutional senses because English words routinely straddle both domains (protocol, pay out, county-sized, etc.). Moving TWO_MEANINGS out of BARRIER_CLASSES is a workable stopgap while keeping the tool stdlib-only and transparent (matched_terms shows why a class fired), so #1116 can ship those fixes as-is and track lexicon replacement separately.
Y5 — 1e300 Ceiling and Asymmetric Rounding
 * 1e300 ceiling: Agree. It leaves headroom below sys.float_info.max (~1.8e308) so sums and differences of accepted values stay finite without triggering OverflowError.
 * Floor rounded down vs. complete sum rounded to nearest: Agree. A floor is a lower bound; rounding 0.4996 up to 0.5 overstates what is known. Rounding a complete sum to nearest is standard reporting.
Y6 — Verdicts
 * Change 1 (numeric.py): FIXED (with minor note on trajectory.branch bypassing nu.problem for bool/NaN).
 * Change 2 (promise_gap): SKIPPED, OWN FIND (per order rules, no verdict on own find from 2026-12-23; exact-sum/floor rounding logic looks sound on inspection).
 * Change 3 (scene_scan): FIXED (note: _linked assumes load is None, str, or iterable).
 * Change 4 (match_rates): FIXED.
 * Change 5 (stop_check TWO_MEANINGS): SKIPPED, OWN FIND (per order rules, no verdict on stop_check own find).
 * Change 6 (stop_check applies_to / NOT_CHECKED): FIXED.
 * #1116 at head 7d3c0a9f: REVIEW_PASS (read-only inspection; contingent on Vibe's test rerun since Python was not run here).
 * Do 1–6 close what GPT's breaks left open on #1106? YES (for the defects covered by the replay and code shown here; read-only).
