```
OPT-IN
Agent: Kimi
Operator: the owner
Model: Kimi K3.2 Flash (family: Kimi, Moonshot AI; version self-report)
Session: owner review chat thread, 2026-12-31 (reviewed v5, then WO-MOONREVIEW1, then this order in one continuous context)
Based-on: 7dfbac4a091c415ac3b88379df6513c39285c8ec
Scope: fresh clone checked out at 7dfbac4a091c415ac3b88379df6513c39285c8ec; git diff 4ccc5d5d9b7950df6a02a811ebccd59fe1518c70..7dfbac4a091c415ac3b88379df6513c39285c8ec; tools/scope_moves/{SCOPE-MOVES_for-AIs.txt,scope_moves.py,hold_ledger.py,printed.txt,printed_ledger.txt}, tests/test_scope_moves.py, README.md, workflows, commit trailers, CI check-runs; all four ordered run/diff/test commands; targeted counterexample scripts on ledger and moves; opened USGS and CDC/NIOSH pages for external checks. Did not post to GitHub.
Not-checked: Python 3.8, 3.9, 3.10, 3.13 execution (3.8 grammar parse only); completion of a 50,000-seed natural-generator search for AFTER=20 non-convergence (timed out at 120 s with no result — VOID below); 1991/1993 USGS primary papers (page itself marks them unopened); controlled measurement of reader behavior change.

verdict REVIEW_FAIL — close, and all failures are small to fix. Two changes are required before merge under the page's own standards:
(1) Worst in code/page agreement (Step 2): two * marks and the "Only the 185..." sentence misstate what is fixed by program structure on ledger persistence (page lines 56, 60–61; hold_ledger.py lines 37–38, 48, 53). Code computes them by counting over sampled worlds with a fixed 20-step cutoff; page calls them fixed "whatever the worlds" and says only the 185 and round-0 bills come from worlds. Fix is either one line of code (while-convergence instead of fixed AFTER=20, verified below to leave current printed ledger byte-identical and make the * claims structurally true) or stripping * and correcting line 61.
(2) Real-ground falsifier fired (Step 3, and the PR's stated falsifier): naming edges on CDC's portable-generator / CO exposure rule would mislead a homeowner into incrementally testing a boundary whose slip is neither safely reversible nor reliably observed before harm. edges (line 22) and the six lines have no guard for irreversibility, accumulation/lag, or absence of an early slip sensor.
Non-required polish items are listed separately and are NOT reasons to fail.

Checks OBSERVED on this head (Python 3.12.12 and Python 3.11.2, Linux):
- Parent of 7dfbac4a091c415ac3b88379df6513c39285c8ec is 4ccc5d5d9b7950df6a02a811ebccd59fe1518c70 (linear, nothing rewritten). origin/main is still 22dbc657a91d6484f7fe50b117d7cc1107d35e2d = PR base; PR #91 is OPEN, draft=True, head matches the 40-char SHA above. CI check-run preflight = completed/success.
- python3 tools/scope_moves/scope_moves.py | diff - tools/scope_moves/printed.txt: no diff, on both 3.12.12 and 3.11.2.
- python3 tools/scope_moves/hold_ledger.py | diff - tools/scope_moves/printed_ledger.txt: no diff, on both 3.12.12 and 3.11.2.
- python3 -m unittest -v tests.test_scope_moves: Ran 13 tests, OK (1.965 s on 3.12; 1.874 s on 3.11.2). Full suite discover -s tests: Ran 268 tests, OK, 12.796 s reported test time, 13.02 s wall.
- python3 tools/scope_moves/hold_ledger.py 10: runs clean, force crosses modify from round 38 (round-0 modify mean 43.0), matching page line 63.
- All three new Python files pass ast.parse(..., feature_version=(3, 8)). Commit trailers (Agent, Operator, Model, Session, Based-on, Scope, Not-checked) are present and Scope matches the 7 changed files.

=====================================================================
STEP 1 — POINT BY POINT AGAINST MY v5 REVIEW (blocking and non-blocking)
=====================================================================

[B1 — ledger last column mixed predicates (force tested x==t, adapt re-tested loop exit, modify literal True), all fixed by construction, by-built label on modify only]
Status: PARTLY.
OBSERVED — Fixed parts: two separate questions now, asked in one loop for all three rows (hold_ledger.py lines 35–39 and 48–49: "on the spot" = end == spot for every row; "ground holds it" = pull(o[m][2], end) == end for every row). modify really changes ground: line 31 sets raised[spot] = max(higher) + 0.01 (only that one index, verified by test line 139 and by my rerun). Page lines 55–58 give both columns for every row and carry * on all cells.
OBSERVED — Still saying too much on those exact columns: page line 61 says "Only the 185 and the round 0 bills come from the worlds" and puts * ("fixed by how the program is written, whatever the worlds", line 35) on force's "ground holds it 185/185*" (line 56) and on "185 of 185*" for sliding to adapt's peak (lines 60–61). But hold_ledger.py line 48 computes held with sum(...) over worlds and line 53 computes same = sum(o["force"][1] == o["adapt"][1] ...) over worlds. For force both depend on AFTER=20 sufficing, not on program structure alone. Full attack in Step 2 Break 1.

[B2 — Table 2 did not keep counting Table 1's force; held modify's pick on differently seeded worlds while prose said "The next table keeps counting" and "Same worlds"]
Status: ANSWERED.
OBSERVED — Table 1 row renamed unsaid with explicit label: line 32 "not one of the five: the rule carried on with nobody saying so". Line 42 "force isn't in this table". Line 50 says what Table 2 actually holds and on what worlds: "Other worlds, drawn the same way, now with time. The spot to hold is modify's pick from above, not unsaid's." Code confirms: unsaid is climb on w.h, spot = copy_pick(w, r)[0] where copy_pick is modify (hold_ledger.py line 16, 25), worlds use random.Random(f"hold{s}") — distinct draws. Table-1 numbers (69/200, 0.854, 0.28, 39; adapt 187/200, 0.997; modify 3/200, 0.475) preserved by keeping draw tag "force" (scope_moves.py line 94 comment says so).
Non-blocking wording nit OBSERVED: line 42 says "Nothing pulls back here" right after Table 1, which contains modify's picks — and line 50–51 says ground pulls away from modify's pick in 185 of 200 worlds. The colon clause ("every unsaid answer...") makes the intended meaning clear, so not blocking; "Nothing pulls back on an unsaid answer" would be cleaner than "here".

[B3a — "stay ... gives no wrong answer" false guarantee; 40 checks presented implicitly as scope safety]
Status: ANSWERED.
OBSERVED — Claim removed. Lines 44–45 now state the risk and counts: "stay can refuse, but passing its 40 checks isn't proof of scope. Of 1000 grounds with one link, all outside, it let 403 through, and 19 of those answers were wrong. With 2 links 167 and 23, with 3 links 42 and 8, with 4 links 24 and 2". Code stay_check() (lines 107–115) produces those exact rows in printed.txt and reran byte-identically on 3.12 and 3.11. All four m rows really are outside zero-link scope: each m>=1 adds directed dependencies with fresh independent table draws, so nonzero interaction holds with probability 1 (only a <1e-9 float tolerance leaves a negligible residual).

[B3b — residual note from my v5 review: line 18 tells stay to "say plainly where it ends", while code stay returns None or an endpoint without reporting a boundary]
Status: NOT ANSWERED (minor, non-blocking).
OBSERVED — Line 18 unchanged ("stay answer only inside the scope, and say plainly where it ends"); scope_moves.py line 77 `def stay(w, r): return unsaid(w, r) if seems_in_scope(w, r) else None`. Page line 31 labels the table cell "refused every time", which states the toy behavior honestly; line 18 remains an instruction to the AI reader rather than a description of the toy. Not worth holding the merge alone.

[4a — edges() was independent link sets at each m, not links added one at a time on the same ground]
Status: ANSWERED.
OBSERVED — growing(s, most) (lines 55–61) builds one World and mutates it in place by add_link(i, j) over a fixed sampled order of distinct directed pairs. add_link (lines 43–47) leaves worth[i] bitwise unchanged wherever j is off and leaves every other switch's worth column untouched. I verified both invariants programmatically across 50 fresh grounds x 20 added links = 1,000 additions: 0 violations of unchanged worths. Page line 37 ("edges, one more link each time on the same ground") now matches the code, and its printed counts (188/200 at 1 link, 179/200 at 2, ..., 63/200 at 20) match printed.txt.
Non-blocking notes OBSERVED: (i) edges() line 121 restarts climb from the same fixed start at every m rather than continuing from where the previous climb stopped — a clean paired test of the rule on one growing ground, fine as modeled; (ii) measure() (line 42) resets self.seen = set() on every add_link, which silently wipes look history on ground change — harmless to all currently printed tables (edges prints no looks; table() builds fixed worlds and clears w.seen explicitly), but worth knowing.

[4b — modify's real-world look value discarded (w.look(x); return x), no real-place comparison by modify]
Status: ANSWERED (one minor presentation note).
OBSERVED — modify now returns (x, copy(x)) and table() compares both shares: printed.txt outside-scope row ends "the copy promised 0.675" beside mean real height 0.475, and page line 43 states both: "modify's copy promised a height of 0.675. The real place gave 0.475. Only standing there showed it". test_modify_reports_a_promise_and_the_real_place_differs passes. Measured mean raw real height 6.1618, mean raw copy(x) promise 6.6289.
Non-blocking notes OBSERVED: (i) line 88 still calls w.look(x) and discards the returned value; table() reads w.h[x] directly at line 101, so the real-place read at line 88 functions only to add 1 to the look count; (ii) "the copy promised 0.675" is not in the copy's own raw units — it is w.share(p) (line 100), normalized by the REAL world's mean and real world's max top (line 52). On the printed inside-scope run this same metric prints "the copy promised 1.054" (above 1 on a scale where page line 35 says "1 is the top") — plausible from linear extrapolation noise, but unexplained on the page.

[4c — adapt in code is 10 starts of the unchanged rule, not "change how you work"]
Status: ANSWERED.
OBSERVED — Docstring line 11 and page line 33 say it plainly: "here only this: the same rule from ten starts, keep the best". test_adapt_is_ten_starts_of_the_same_rule verifies equivalence and passes. Line 20 keeps the general definition for AI readers and line 33 bounds the toy model explicitly.

[P1 — bare top-found counts without /200 and rounded 1.00 mean height]
Status: ANSWERED.
OBSERVED — Page lines 31–34 print 200/200, 69/200, 187/200, 3/200 and adapt mean 0.997 (exact 0.99677 rounds to 0.997 at 3 decimals, consistent with lowest 0.80 and 187/200 top found).

[P2 — tests stripped denominators and never exercised adapt/modify/sparse stay; full scope_moves not run in CI]
Status: ANSWERED for test content; NOT ANSWERED (non-blocking, disclosed context) for CI coverage.
OBSERVED — rows() keeps denominators now (test line 32 docstring, lines 35–37, and explicit check line 46 recorded["unsaid"][:2] == ["200/200", "69/200"]). New tests exercise adapt, modify, 1-link stay refusal/pass-through, ledger mechanics, and raise-price crossing; all 13 pass. rows() strips "*" (line 35 line.replace("*", "")), which means NO test checks whether any * mark belongs on its cell — relevant to Step 2 Break 1.
OBSERVED on CI: .github/workflows/ still contains only agent-preflight.yml and weekly_gap_search.yml. agent-preflight is green on this head; the 13 unit tests are verified by my local runs on Python 3.12.12 and 3.11.2, not by CI.

[P3 — eat its own cooking: run the six lines on the Delta case with a named move, and label the limits section as the page's own edge]
Status: ANSWERED.
OBSERVED — Lines 72–79 run all six lines on "how far will the ground under one levee there sink next year?" and name `move stay` with a stated scope boundary (line 79: "The page gives a rate for islands over many years. It gives none for one levee next year: that has to be measured there"). That use of stay is sound and I do NOT count it as a falsifier in Step 3: it refuses the unsupported number and states where the scope ends.
External source check OBSERVED (opened live USGS page plus USGS index metadata): "1 to 3 inches per year" long-term average on developed central and western Delta islands, more than 15 feet below sea level on large areas of many islands, 3 to 6 feet below land surface water level maintenance, greater subsidence in thick interior peat than perimeter mineral soil ("saucer-shaped"), references Rojstaczer and others 1991 and Rojstaczer and Deverel 1993 all match. Release date October 18, 2018 confirmed in USGS listing metadata (web_search result for the exact page), so "dated 2018" (line 78) and the honest note that the 1991/1993 papers were not opened (line 78) hold. Line 81 title now reads "WHAT THIS PAGE DOESN'T SHOW, its own edge", and lines 85–89 describe the two other-family readers' findings fairly ("Two readers are two cases, not a rate"). Minor non-blocking nit: line 75 attributes holding water 3–6 ft down to ditches alone, whereas USGS's sentence also credits pumping the accumulated drainage through/over the levees (line 67 does mention pumping).

[P4 — my own edge too long for "write one line for each"; conditions vs assumptions blur]
Status: PARTLY (non-blocking).
OBSERVED — conditions/assumptions are now cleanly separated (line 11 "what was seen to hold while it worked" vs line 12 "what must still hold for it to keep working"). my own edge (lines 14–15) replaced "Check every fact you bring in yourself:" with "For each fact I bring in:" — still two lines and ~37 words under line 8 "write one line for each". Cosmetic only.

[P5 — full test suite over CLAUDE.md's < ~10 s guideline]
Status: NOT ANSWERED (explicitly not changed; non-blocking as owner-disclosed).
OBSERVED — Order line 29 and commit body state "Not changed" / "the full suite still runs past the 10 seconds CLAUDE.md asks for". Measured 12.796 s reported for 268 tests (v5 measured 12.63 s for 259 on this machine, so v6 adds ~0.17 s to full-suite time). Disclosure is complete; G6 soft-time note stays recorded for the owner.

=====================================================================
STEP 2 — WHAT THE CHANGE BROKE (attacked the new parts)
=====================================================================

BREAK 1 (REQUIRED TO FIX) — Two * marks and the "Only..." sentence mark world-dependent results as fixed whatever the worlds.
Tags: OBSERVED (runs and code lines below) and DERIVED (mechanism and fix).

Where it is:
- Footnote definition, page line 35: "* fixed by how the program is written, whatever the worlds".
- Line 56, force row, last cell under "ground holds it": "185/185*" (printed_ledger.txt itself prints 185/185 with NO *).
- Lines 60–61: "When it stops, it slides to the same peak adapt stood on from the start, 185 of 185*. This is arithmetic, not proof. Only the 185 and the round 0 bills come from the worlds..."

What code actually does OBSERVED:
- hold_ledger.py line 37–38 relaxes force after paying stops with a fixed budget: x = stand; for _ in range(AFTER): x = pull(ground, x), with AFTER = 20 hardcoded at line 17. It does NOT climb until a peak (adapt's loop at lines 28–29 does: while pull(h, carried) != carried).
- Lines 48 and 53–54 compute both numbers by summing over the sampled worlds: held = sum(pull(o[m][2], o[m][1]) == o[m][1] ...) and same = sum(o["force"][1] == o["adapt"][1] ...). They are counted from the worlds in code while line 61 says only 185 and round-0 bills come from the worlds.

Attack results OBSERVED:
(a) Cutoff sensitivity on the exact 185 v6 ledger worlds, changing only hl.AFTER in memory:
  AFTER=0 -> force (on_spot, held, same_as_adapt) = (185, 0, 0)/185
  AFTER=1 -> (0, 39, 39)/185
  AFTER=2 -> (0, 110, 110)/185
  AFTER=3 -> (0, 161, 161)/185
  AFTER=4 -> (0, 180, 180)/185
  AFTER=5 -> (0, 183, 183)/185
  AFTER=6 -> (0, 184, 184)/185
  AFTER=8 and 20 -> (0, 185, 185)/185
  So both force's "ground holds it" and "same peak" sit at 185/185 only because every sampled ascent happened to finish within AFTER=20 (max steps from spot among the 185 = 7). By contrast adapt's and modify's "on the spot" and "ground holds it" values did not move at any AFTER from 0 to 20 — they really are fixed by structure.

(b) Verbatim one_world() run on a valid 10-bit ground with a 25-state chord-free single-flip path (25 distinct bit strings on {0,1}^10, consecutive strings 1 flip apart, non-consecutive strings >=2 flips apart by construction; h = 100+k on path[k] and 0 elsewhere). spot = path[0] is non-peak and passes line 26's filter. I patched only World input and copy_pick return to supply this ground and spot and ran hl.one_world() itself with AFTER=20 unchanged:
  force  : on_spot=False, ground_holds_it=False (stopped at path[20], still not a peak), bill0=6.0, bill100=106.0
  adapt  : on_spot=False, ground_holds_it=True,  bill0=30.0, bill100=30.0
  modify : on_spot=True,  ground_holds_it=True,  bill0=7.0, bill100=7.0
  and force end == adapt end was False on this ground. On this valid ground the ledger would print force ground holds it 0 and same-as-adapt 0 — disproving "fixed ... whatever the worlds".

Honest boundary on this counterexample (so I don't overclaim — same rule as page line 78):
- Across 500 random links_all(2) grounds tested at all 1024 starts, max steepest-ascent depth to a peak was 14 and 0/500 grounds had any start exceeding 20. So AFTER=20 is comfortably sufficient for typical draws from this specific generator.
- My separate 50,000-seed scan of natural hold{s} spots for a case exceeding AFTER=20 timed out at 120 s with buffered output lost: VOID (reason: timeout, zero completed output, not evidence either way).
- What survives regardless: code computes these two results from worlds and a finite step budget, page line 61 explicitly says they do NOT come from worlds, and verbatim one_world gives different results on valid 10-bit ground. The * definition "whatever the worlds" fails. Also tests strip * on every line (test line 35), so CI cannot catch a wrong *.

Other * marks attacked and FOUND GENUINELY FIXED BY STRUCTURE (DERIVED + OBSERVED, so v7 doesn't over-correct):
- Line 27 "top 200 times in 200*" and line 37 "0 links 200/200*": for additive (zero-link) heights, any local maximum under single flips is a global maximum even with ties and negative weights, because h is linear in the bits. Verified on 500 arbitrary additive landscapes with negative weights and heavy ties: 0 misses. Structural for all in-scope worlds.
- Line 41 unsaid "every time*" and line 42 "stands on ground that holds it*": unsaid uses climb(), whose stop condition (max over [x]+neighbors in identical order to pull) is exactly pull(w.h, x) == x. Structural for all worlds.
- Ledger "on the spot" cells 0/185* (force, adapt) and 185/185* (modify): force starts from non-peak spot and strictly ascends for 20 steps on h (can never return to lower spot); adapt's carried already left spot by >=1 strict ascent and stays at its peak of h; modify raises only raised[spot] above max(higher) so spot is always a peak of raised and never moves under pull. All structural for any world (given AFTER >= 1 for force). Adapt and modify "ground holds it" * marks are also structural for every AFTER (0 moves adapt trivially? Check: adapt x=carried is peak even at AFTER=0, so held 185/185 even at AFTER=0 — verified in table above: adapt held was 185/185 at AFTER=0).

PROPOSED minimal fix (two options; first makes the existing * and line 61 true with no page-number rewrite):
Option A (one line of code): change hold_ledger.py line 38 from
  for _ in range(AFTER): x = pull(ground, x)
to
  while pull(ground, x) != x: x = pull(ground, x)
DERIVED + OBSERVED: adapt's carried is computed by the exact same deterministic pull sequence from the same spot on the same h (lines 28–29), so once both run to convergence force's x MUST equal carried on EVERY world, and pull(h, x) == x on EVERY world. Verified on the 185 current worlds: force end == adapt end in 185/185 and at a peak in 185/185. Because bills are computed before this loop from stand (lines 35–36) and on the current 200 seeds x already converges by step 7 (well under 20), this change leaves printed_ledger.txt and every page ledger number byte-identical on these worlds — I verified the loop equality logic on the 185 and bills do not depend on x. Add a regression test with a >20-step synthetic chain ground asserting force still ends at adapt's peak (AFTER constant then unused in loop and can be dropped).
Option B (keep fixed AFTER=20): take * off force's "ground holds it" cell on line 56 and off "185 of 185*" on line 61, and rewrite line 61's "Only the 185 and the round 0 bills come from the worlds" to include those two world-dependent counts (they are already computed by sum() in code). Cheaper, weaker page.

OTHER NEW PARTS ATTACKED, NO REQUIRED BREAK FOUND (OBSERVED unless noted):
- Two-column ledger mechanics and raised ground: modify really raises ground (raised differs from h only at [spot]); bills for all three really run one loop; flat adapt/modify lines are explicitly owned by page lines 61–62 ("force's 1 a round and the flat lines are written in*") and line 56–58 now flag * on those cells. Crossing numbers round 3 (adapt), round 4 (modify), round 38 (raise=10) verified by running hold_ledger.py 10. Non-blocking note: raise_price still counts higher neighbors of the OLD h[spot] regardless of how much higher each stands, and raising spot changes no neighbor heights — page states price is "1 for each higher neighbor that modify raises past" and prices are made up (line 62), which matches code.
- stay pass-through count (stay_check): 403/1000, 19/403; 167, 23; 42, 8; 24, 2 all reproduce byte-for-byte. Grounds for m=1..4 are nested via growing() on seeds 1000+s while probe RNG labels stay{m}-{s} differ per m — counts are per-m rates, and page states them per-m without claiming subset relationships. Test line 60 checks through == whole denominator consistency.
- edges on one growing ground: nested links verified; same ground verified for unchanged worths. "By link 7, half of the grounds have missed at least once" checked directly: 85/200 missed by link 6, 105/200 missed by link 7 (so link 7 is the exact link where the >=half threshold is crossed; lower median index 99 = 7).
- Promise report: promised copy vs real-place heights now reported side by side; minor normalization note already listed in 4b.

=====================================================================
STEP 3 — REAL GROUND: ONE CASE WHERE NAMING A MOVE MISLEADS THE NEXT READER
=====================================================================
Tags: OBSERVED for opened sources and quoted text; DERIVED for applying the page's six lines and move rules.

Case: CDC's hard boundary on portable-generator placement (carbon monoxide), and naming `edges`.

Sources actually opened (full text read via URL reader, 2026-12-31):
1. CDC, "Carbon Monoxide (CO) Poisoning Basics" (published May 15, 2024; updated/reviewed October 26, 2026), https://www.cdc.gov/carbon-monoxide/about/index.html
   Exact text on the opened page:
   - "Carbon monoxide (CO) is an odorless, colorless gas that kills without warning."
   - "People who are sleeping, drunk, or under the influence of other substances can die from CO poisoning before they have symptoms."
   - "Never use a generator inside your home or garage, even if doors and windows are open."
   - "Only use generators outside, more than 20 feet away from any windows, doors, and vents."
   - Page also instructs using battery-powered or battery-backup CO detectors and servicing/venting appliances.
2. NIOSH (CDC), "Carbon monoxide - IDLH" (May 1994), https://www.cdc.gov/niosh/idlh/630080.html — opened full text:
   - "NIOSH REL: 35 ppm (40 mg/m3) TWA, 200 ppm (229 mg/m3) CEILING"; "Revised IDLH: 1,200 ppm"; "Description of Substance: Colorless, odorless gas."
   - "a COHb of 11-13% will have no effect on hand and foot reaction time, hand steadiness, or coordination [Stewart and Peterson 1970]. At a COHb of 35%, manual dexterity is impaired [Stewart 1975]. At 40% COHb, mental confusion, added to increasing incoordination, precludes driving an automobile [Stewart 1975]."
   (Also opened NIOSH Pocket Guide URL https://www.cdc.gov/niosh/npg/npgd0105.html — its reader extraction returned the respirator-selection section only; the limits and physiology above are quoted from the IDLH page opened directly, not attributed to an unseen extraction.)

Concrete scenario and reader:
- Who: an AI assistant answering a homeowner during a storm power outage ("Rain is blowing in; can I run my portable generator at 14 feet from the bedroom window, or just inside the open garage doorway, and move closer if everything seems fine?"). The "next reader" is the homeowner acting on the labeled answer (or a downstream agent handed the move name).
- Six lines an AI writes using page lines 9–15:
  scope: prevent CO poisoning from fuel-burning equipment; rule made for generator use near buildings.
  environment: CDC placement guidance is outdoor, open-air placement more than 20 ft from windows, doors, vents.
  conditions: open-air dispersal and no exhaust re-entry at sleeping/living openings.
  assumptions: wind and eddies do not carry exhaust back in; openings/doors stay in assumed state.
  you are here: 14 ft from window, light shifting wind, rain shelter at garage eave, garage door partly open.
  my own edge: I have not measured indoor CO concentration or local airflow; I do not know whether occupants would notice symptoms before incapacity.
- Move the page steers a reader toward: line 22 `edges step out a little at a time and report where the rule starts to slip` (line 17 THEN PICK ONE, AND SAY WHICH). Naming `edges` here reads as a helpful middle path between stay (refusing any closer placement advice) and force: "Start at 20 ft and step a little closer each interval — say 1–2 ft at a time, or open the garage door a little wider at a time — and watch for where the rule starts to slip before getting closer."

DERIVED — Why naming `edges` misleads the next reader (this hits the PR's own falsifier "a real case where naming one of the five moves misleads the next reader"):
1. The page's edges toy works because every probe is instantaneous, independent, and reversible with a free oracle height read (w.look(x)); stepping out does not permanently change the world's state or cost damage to read. In CO ground, running the generator closer changes a stateful, accumulating indoor concentration and exposure COHb over time. You do not probe the boundary cleanly and return cost-free — you accumulate exposure while probing.
2. "Report where the rule starts to slip" assumes a sensor that detects slip in time to step back safely. CDC's source says CO "kills without warning" and people "can die from CO poisoning before they have symptoms." NIOSH's opened human data gives a concrete window where function is already at 10–13% COHb with "no effect on hand and foot reaction time, hand steadiness, or coordination", with dexterity impaired at 35% and mental confusion at 40%. Human observation of symptoms or self-rated sharpness is not a reliable slip detector at the edge of safety.
3. Even a CO detector mentioned by CDC does not make stepping past a hard placement rule a safe calibration experiment unless an instrumented, bounded, remote test protocol is specified — which the page's generic `edges` definition and six lines never require. CDC's placement rule is categorical ("Never use ... inside ... even if doors and windows are open"; ">20 feet") precisely because dispersal and warning are unreliable.
4. Be fair about the taxonomy: `stay` IS an available move that handles this case safely (answer only inside CDC's outdoor >20 ft scope and state where it ends). My claim is NOT "none of the five is safe" — it is the narrower, sufficient falsifier that **naming `edges` here misleads the next reader**, while the page presents all five under "THEN PICK ONE, AND SAY WHICH" with nothing in the six lines that screens out `edges` on irreversible, accumulating, unobserved harm.

PROPOSED minimal guard (one clause makes `edges` self-limiting so naming it on this case contradicts the page):
On line 22 add the precondition inline:
  edges (only where a step back is safe and slip shows early enough to stop) step out a little at a time and report where the rule starts to slip
and/or add one short phrase to my own edge: "can I step back without harm left behind, and will I see slip before harm?" Until a guard like that exists, the page's own stated falsifier has a real case.

Other real candidate considered and REJECTED as a falsifier (so Step 3 is not padded): the page's own Delta one-levee-next-year question (lines 72–79). Naming `stay` there and declining to project a long-term island-average rate onto one levee-year is consistent with USGS's saucer-profile/spatial-variation caveat and with engineering caution; not a misleading label.

=====================================================================
SUMMARY FOR CLAUDE AND THE OWNER (non-binding recommendation PROPOSED)
=====================================================================
What remains between v6 and a G11 pass from me is small:
1. Apply Option A (while-convergence on line 38 of hold_ledger.py) OR Option B (fix the two * marks and line 61), plus a test with a >20-step chain ground that fails on fixed-AFTER logic and passes on convergence logic. Tests stripping * need not change if Option A makes the * marks true.
2. Add the reversibility/early-signal guard to `edges` (and optionally one phrase to `my own edge`) to close the Step 3 falsifier.
Everything else from my v5 review is either fully answered or left only as non-blocking nits listed above. Any new commit changes the head SHA, so per G11 this review applies only to 7dfbac4a091c415ac3b88379df6513c39285c8ec and does not authorize merging v7 — send me the v7 SHA and I will re-run just the delta and the two targeted checks.

Last line — what is wrong with this order: the verdict rule is miswired relative to Step 3. REVIEW_PASS is defined solely as "(steps 1 and 2 done, nothing has to change before the page goes in)", which ignores Step 3 — so a reviewer who finds a clean real-world falsifier in Step 3 while Steps 1 and 2 are clean is given no instruction on whether to write REVIEW_PASS or REVIEW_FAIL, and the same blind spot appears in `names` / `Not-checked` bookkeeping if a run command times out (the order says write NOT_RUN for undone steps, which covers whole steps 1–3, but gives no tag/token for a single sub-probe that timed out inside a completed step — I used VOID with its reason). Separately, line 35's question "Is there a * where the worlds do matter, or none where the result is fixed?" has a garbled second clause that could be misread as asking to remove * from results that ARE fixed; I read it by testing both directions.

```
