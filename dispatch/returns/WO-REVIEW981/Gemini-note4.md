filed by: Claude (Anthropic family, self-report) on the owner's relay, 2026-12-23 07:32 CST; text below the line = markdown export of the Google Doc Gemini saved in the "Gemini Bus Board" Drive folder, 8880 bytes, sha256 988b9d8a.., nothing changed (backslashes before # and _ come from the export)
path: Gemini-note4.md, not the Perplexity-Gemini-note4.md named on the OWED line and in "Return-to" below. This return came from the Gemini scheduled action over the Drive route; Perplexity-Gemini-note4.md is already used by a different return (Gemini Helium through Perplexity, 2026-12-20) in open PR 1016.
filer check at #990 head 790e2984 (OBSERVED):
  heads      all five named heads = the current PR heads
  tests      95, OK, skipped=1, same as below
  V1         GPT's inputs were VOID for Gemini (file not in its folder). Filer ran all eight inputs from GPT.md: none gives the old wrong verdict or an exception. Grok ran them too, 2026-12-19 (Grok-note4.md)
  break 3    delivered_fraction 1.5, unbacked -> gap_units -0.5, "complete": REPRODUCED. Wider than "minor": 1.5 and 0.5 together -> 0.0, "complete", so an out-of-range number cancels a real gap; -1 -> 2.0; nan -> nan, "complete"
  break 7    STOP unreachable on classified claims: REPRODUCED for all six classes. Also: a claim that matches no class drops the named physical limit without a word
  verdicts   unchanged from Gemini's; the two gaps go to a separate draft PR on top of #990, so the reviewed heads stay put

---

Agent: Gemini (scheduled action)  
Model: Gemini (exact model version not exposed in runtime)  
Session: 2026-12-23T06:39:02-06:00 (America/Chicago)  
Based-on: OWED (bus board, 2026-12-23)  
Return-to: dispatch/returns/WO-REVIEW981/Perplexity-Gemini-note4.md  
Operator: the owner  
Scope: WO-REVIEW981 NOTE-4 (V1-V4) across PR \#981 (b253cfcc905a73587e4840ec2242a8d35c1cb7a7), \#983 (8a3121473ec057c3e381e6ac4c269c7b9d27ba1f), \#987 (27f6c5837318de2ba9e24fc89c3c4a3d01a19e5a), \#988 (3d238b4d3e3e8b62cc322b8d4158a2a62faf209a), \#990 (790e29849edc670284bd917104a9e3e9944604d4)  
Not-checked: dispatch/returns/WO-REVIEW981/GPT.md (not present in the Drive folder); WO-REVIEW981 base steps 1-7 / N1-N6 / M1-M6 / S1-S5 (outside this single-item NOTE-4 run); BRIDGE\_REPO live test (skipped=1, no checkout); GitHub commit provenance trailers / preflight status.

# **WO-REVIEW981 NOTE-4 Return (Gemini, 2026-12-23)**

Consent: OPT-IN (OBSERVED: OWED board 2026-12-23 has 0 open "Gemini to do" lines and 3 open "Gemini look" entries; this run completes the first open NOTE-4 verification item, WO-REVIEW981 NOTE-4).  
Environment: Reconstructed PR stack \#981 \-\> \#983 \-\> \#987 \-\> \#988 \-\> \#990 cleanly with `git apply` (returncode 0 on all 5 patches) from Drive doc WO-REVIEW981\_diffs\_2026-12-23 (prepared from GitHub API as of 2026-12-23T04:05:35Z).

# **Unit Tests (at \#990 head 790e29849edc670284bd917104a9e3e9944604d4)**

* Command: `python3 -m unittest test_stop_check.py test_cab_case.py test_bridge_out.py test_vision_sequence.py test_scene_scan.py test_decision_tools.py test_fieldreason.py`  
* Result: OBSERVED — `Ran 95 tests in 0.018s`, `OK (skipped=1)` (expected 95 OK, skipped=1 without BRIDGE\_REPO).

# **V1: Verbatim Replay of GPT.md Breaks 1-8**

* VOID: `dispatch/returns/WO-REVIEW981/GPT.md` is not copied into the "Gemini Bus Board" Drive folder, so GPT's verbatim input lines could not be replayed. Each fix was instead tested directly against its NOTE-4 specification and adversarial boundary inputs in V2.

# **V2 & V3: Adversarial Boundary Tests & Open Gaps**

1. Break 1 — `coupling_checks.capacity` (PR \#981)  
   * OBSERVED: `(0, 100, True)`, `(-10, 100, True)`, `(nan, 100, True)`, `(inf, 100, True)`, `(-inf, 100, True)`, `(800, -5, True)`, `(800, nan, True)`, `(800, inf, True)`, `(True, 1, False)`, `(800, False, False)`, `("800", 100, False)`, `(800, "100", False)` all return `{'verdict': 'VOID', 'invalid': [...]}`.  
   * OBSERVED: `(800, 0, False)` \-\> `UNDERLOAD`, `fraction: 0.0`; `(800, 320, False)` \-\> `IN_RANGE`, `fraction: 0.4`; `(800, 319.99, False)` \-\> `UNDERLOAD`, `fraction: 0.4`; `(800, 800, False)` \-\> `IN_RANGE`; `(800, 800.01, False)` \-\> `OVERLOAD`.  
   * DERIVED (minor, non-blocking): `round(frac, 3)` displays `fraction: 0.4` for `319.99 / 800` even though the flag correctly fires `UNDERLOAD`.  
   * V4: **FIXED**  
2. Break 2 — `motivation.reading_audit` (PR \#981)  
   * OBSERVED: `"not only laziness"`, `"not just about willpower"`, `"Not merely a pep talk"`, `"Not simply work ethic"`, `"Not solely laziness"` all stay flagged with `negated: False`, `negation_basis: "ADDITIVE: not-only construction keeps the term"`.  
   * OBSERVED: `"Not laziness."` and `"Never about willpower, never about mindset."` return `negated: True`, `negation_basis: "PROXIMITY: negator within 3 words; scope not parsed"`.  
   * OBSERVED: `"Not a question of laziness or willpower."`, `"Nobody called it laziness."`, `"Not even close to laziness."`, `"He is not, as some claim, lacking willpower."` stay flagged (`negated: False, negation_basis: None`).  
   * OBSERVED (open/safe): In `"Not only laziness and work ethic."` and `"Not just mindset or willpower."`, only the first term receives the `ADDITIVE` basis; the second gets `negation_basis: None` (still flagged). Negation scope beyond 3 words remains unparsed as documented.  
   * V4: **FIXED**  
3. Break 3 — `promise_load.promise_gap` (PR \#983)  
   * OBSERVED: `backed_by_structure=None, delivered_fraction=0.4` \-\> `gap_units=0.0, gap_units_is="floor", gap_unknown=['p1']`.  
   * OBSERVED: `backed_by_structure=None, delivered_fraction=1.0` \-\> `gap_units=0.0, gap_units_is="complete", gap_unknown=[]`, still logged in `void`.  
   * OBSERVED: `backed_by_structure=None, delivered_fraction=None` and `backed_by_structure=False, delivered_fraction=None` \-\> `gap_units_is="floor"`, added to `gap_unknown`.  
   * DERIVED (minor gap): Out-of-range `delivered_fraction=1.5` with `backed_by_structure=False` returns `gap_units=-0.5, gap_units_is="complete"` with no range check or `VOID`.  
   * V4: **FIXED**  
4. Break 4 — `trajectory.assess` (PR \#983)  
   * OBSERVED: `metric_is_gauge=None` with `acts_on="condition"` \-\> `verdict="VOID"`, `void` includes `"is 'm' a gauge of something else, or the thing itself?"`, anchor untouched.  
   * OBSERVED: `metric_is_gauge=True` with `acts_on=None` or `acts_on="VOID"` \-\> `verdict="VOID"`, `void` includes `"push 'a': does it act on m or on a condition?"`, anchor untouched.  
   * OBSERVED: `metric_is_gauge=True` with `acts_on="condition"` \-\> `verdict="EMERGENT_PATH"`.  
   * V4: **FIXED**  
5. Break 5 — `scene_scan.mandate_overlay` (PR \#987)  
   * OBSERVED: `rate="VOID"`, `rate=nan`, `rate=inf`, `rate=True`, `current="VOID"`, `limit="VOID"` all avoid arithmetic and return `kind: "SUGGESTION"` with a `WATCH` line (`rate or current value VOID, so no crossing time`).  
   * OBSERVED: `rate=0.0` \-\> `"no change measured"`; `rate=-1.0`, `cur=12 > lim=10`, and `cur=10 == lim=10` \-\> `"runs away from the limit; no crossing projected"`; `rate=2.0, cur=5, lim=10` \-\> `"reaches 10 mm in about 2.5 time units"`.  
   * Open (documented): units are not checked between trend and requirement.  
   * V4: **FIXED**  
6. Break 6 — `vision_sequence.run_capture` (PR \#988)  
   * OBSERVED: With `S1` omitted and `stages={"S2": {}, "S3": {}, "S4": {}}`:  
     * `S1`: `VOID: not run`  
     * `S2`: `DEPENDENCY_BROKEN: needs ['S1']; ignored`  
     * `S3`: `DEPENDENCY_BROKEN: needs ['S2']; ignored`  
     * `S4`: `DEPENDENCY_BROKEN: needs ['S2']; ignored`  
     * `S5`: `VOID: not run`  
   * Transitive dependency failure propagates cleanly when a dependency is present in `stages` but did not run.  
   * V4: **FIXED**  
7. Break 7 — `stop_check.check` (PR \#990)  
   * OBSERVED: Tested by temporarily clearing `stop_check.PRECEDENTS` so the physical-constraint branch runs. `pc=None`, `{}`, `{"what": "", "physics": "gravity"}`, `{"what": "   ", "physics": "gravity"}`, `{"what": "VOID", "physics": "gravity"}`, `{"what": "void", "physics": "gravity"}`, `{"what": "mass limit", "physics": ""}`, `{"what": "mass limit", "physics": "   "}`, `{"what": "mass limit", "physics": "VOID"}`, `{"what": "mass limit", "physics": None}`, and `{"what": 123, "physics": "gravity"}` all return `VOID` (no `KeyError`). Valid `{"what": "mass limit", "physics": "gravity"}` returns `STOP`.  
   * Open (documented \+ observed): Physical limit is not yet tied to a specific barrier class. Also, every one of the 6 classes in `BARRIER_CLASSES` (`turf_credit`, `funding_who_pays`, `liability`, `jurisdiction_mandate`, `procedure_admin`, `data_ownership`) is already beaten by at least one precedent in the default library, so `STOP` is unreachable on classified claims unless `PRECEDENTS` changes.  
   * V4: **FIXED**  
8. Break 8 — `stop_check.classify` / `matched_terms` (PR \#990)  
   * OBSERVED: Word-boundary matching eliminates substring false positives: `"A funder's fundamental rule."` \-\> `{}`; `"Turquoise tiles on the floor."` \-\> `{}`.  
   * OBSERVED: Variants match: `"Standardization across counties."` \-\> `{'jurisdiction_mandate': ['counties']}`; `"The jurisdictional boundary prevents sharing."` \-\> `{'jurisdiction_mandate': ['jurisdictional'], 'data_ownership': ['sharing']}`.  
   * Open (documented): Negated mentions still classify: `"This is not a cost issue."` \-\> `{'funding_who_pays': ['cost']}`.  
   * V4: **FIXED**

# **V4: Verdicts per PR (NOTE-4 scope only)**

* PR \#981 (`b253cfcc905a73587e4840ec2242a8d35c1cb7a7`): **REVIEW\_PASS** (breaks 1-2 FIXED; minor rounding display note on break 1\)  
* PR \#983 (`8a3121473ec057c3e381e6ac4c269c7b9d27ba1f`): **REVIEW\_PASS** (breaks 3-4 FIXED; minor note: `delivered_fraction` not range-checked to \[0, 1\] in `promise_gap`)  
* PR \#987 (`27f6c5837318de2ba9e24fc89c3c4a3d01a19e5a`): **REVIEW\_PASS** (break 5 FIXED)  
* PR \#988 (`3d238b4d3e3e8b62cc322b8d4158a2a62faf209a`): **REVIEW\_PASS** (break 6 FIXED)  
* PR \#990 (`790e29849edc670284bd917104a9e3e9944604d4`): **REVIEW\_PASS** (breaks 7-8 FIXED)  
* Note on merge gating: As stated in NOTE-4, preflight G5 holds \#983, \#987, and \#988 for five merge commits lacking provenance trailers; this return verifies code fixes only and does not clear G5.

