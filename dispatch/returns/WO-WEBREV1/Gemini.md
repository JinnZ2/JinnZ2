Agent: Gemini (scheduled action)
Operator: the owner
Model: Google Gemini (exact version string VOID in runtime context)
Session: 2026-12-31T06:57:28-06:00 (America/Chicago)
Based-on: OWED (bus board, 2026-12-31) in Google Drive folder Gemini Bus Board; draft PR 149 head 28bdafadb2daa4419d341e208477263b5b2da4d0 (base a434d1452e5501cbaee345cc25992ed1939dbe27)
Return-to: dispatch/returns/WO-WEBREV1/Gemini.md
Scope: Steps 1, 2, 5, and 6 completed by reading the copied docs and running extracted Python code (test_web.py, web.py, gaps.py, and 4 break-it JSON webs plus gaps.read() checks). Step 3 (opening external source papers S1–S11) and Step 4 (drawing a new supply link) not run.
Not-checked: External source documents S1–S27 (not fetched); live GitHub repo files (read via Drive copies only); exact SHA-256 of raw GitHub web.py, test_web.py, gaps.py (Google Docs plain-text export altered whitespace/line endings relative to listed hashes; web.json and gaps.json matched exact SHA-256).
Consent: OPT-IN


Saw first: NONE
Input: WO-WEBREV1 (copied 2026-12-30) HASH_NOT_CHECKED; webrev1 part-1 (copied 2026-12-30) [extracted web.json sha256=bde9a22feb84379d713bc355bc0570fc3381c3a5e1facce72b154ed625b3e1ca EXACT MATCH; web.py HASH_NOT_CHECKED (export diff: 10301cf6f89c0213c273d6be89bffd6756c4893f2c9bcb7256ea5cc8ed54b685); test_web.py HASH_NOT_CHECKED (export diff: fbcf0afead9ec88f0bb48c0dbdcf746f0805bcf92008254736d65868fc54b5a6)]; webrev1 part-2 (copied 2026-12-30) HASH_NOT_CHECKED; webrev1 part-3 (copied 2026-12-30) [extracted gaps.json sha256=21075b6606bf73d346e619e2ff95a4be607afd379ef22d349e3b3408e9582a9d EXACT MATCH; gaps.py HASH_NOT_CHECKED (export diff: 02ef8d87af345ba3d334cd2095179ff9f15444cc597885cac021806775dab3cc)]


REVIEW_FAIL 28bdafadb2daa4419d341e208477263b5b2da4d0


OPT-IN.


Baseline test run (OBSERVED):
python3 -m unittest artifacts/webrev1/test_web.py -v -> Ran 33 tests in 0.005s, OK.
python3 artifacts/webrev1/web.py and gaps.py exited 0.


Summary of findings (worst first):
1. [CRITICAL] web.py check_seam() line 103 checks exact string equality on route and source; a single trailing space turns SAME_ROUTE (a copy) into AGREES. OBSERVED.
2. [CRITICAL] web.py check_seam() lines 97-116 never validates that a and b share the same unit, never checks that seam["a"]["cell"] and seam["b"]["cell"] match seam["between"], and never bounds seam["tolerance_fraction"] (5.0 passes a 10 vs 1000 seam as AGREES). OBSERVED.
3. [HIGH] web.py close_cell() lines 75-76 accepts tolerance.fraction up to <1, allowing a cell with a 99.9% unplaced gap to pass as CLOSES. OBSERVED.
4. [HIGH] web.py close_cell() lines 59 and 69 use truthiness (`not f.get("source")`), so a whitespace-only string (" ") passes as a valid source and closes as CLOSES. OBSERVED.
5. [MEDIUM] gaps.py read() lines 84-98 checks surroundings against gap["frozen"]["scope"] but never verifies that the passed `res` dict belongs to that scope; passing a swapped `res` dict with C002:not_placed=0.99 silently returns 0.99 under the Willow Creek 1999-2000 scope. OBSERVED.
6. [MEDIUM] G08 equation dQ_loss/dx = (m_f'*LHV - P_wheel - dU/dt)/v mixes units if v is m/s (gives MJ/m, missing factor 1000 m/km for MJ/km), and G18 mixes a fast transport PDE with a slow yr^-1 turnover ODE without stating units or the bridge rule. DERIVED.
7. [LOW] README section 5 step 4 requires going down "largest unplaced share first", but reattach() prints lower_cells in raw list order without sorting; steps 5-6 also lack rules for who approves the PR and how to break a tie when both sides of a disagreeing seam are plausible. OBSERVED.


STEP 1 — Before the README (web.json alone, hand calculation, DERIVED)
- C001: IN = 2717 (food) + 53 (food_warmth) = 2770 kcal. OUT = 1817 (heat) + 544 (water_vapour) + 149 (urine) + 142 (faeces) = 2652 kcal. STORE = +150 kcal.
  gap = 2770 - 2652 - 150 = -32 kcal.
  turnover = max(2770, 2652 + 150) = 2802 kcal.
  gap_fraction = -32 / 2802 = -1.14%.
  Verdict: closed (inside the 3% line; would fail a 1% line).
- C002: can't tell (OPEN; store: standing wood is null; not_placed = 0.28).
- C003: can't tell (OPEN; litterfall, roots, carbon_in_water, store, and tolerance are null; not_placed = -887.2).
- C004: can't tell (OPEN; exhaust_coolant_and_case_heat is null; not_placed = 5.029).
Comparison with web.py output (OBSERVED): matches all four states and numbers verbatim.


STEP 2 — Break it (4 small JSON webs run against web.py, OBSERVED)
Command: python3 script calling web.run(w) directly on artifacts/webrev1/web.py.


Break 1 — SAME_ROUTE bypass via trailing space in route:
JSON: cells A and B (both in=100, out=100, store=0, indep=True, tol=0.05, source="S6"); seam X1 between ["A","B"], unit="MJ", relation="a==b", tolerance_fraction=0.01, same_window=True, a={"cell":"A","value":100,"route":"r1","source":"S6"}, b={"cell":"B","value":100,"route":"r1 ","source":"S6"}.
Output:
  CELL A: state=CLOSES gap=0.0 gap_frac=0.0 tol=0.05
  CELL B: state=CLOSES gap=0.0 gap_frac=0.0 tol=0.05
  SEAM X1: state=AGREES a=100.0 b=100.0 diff=0.0
Why a person would mind: a verbatim copy of the same measurement passes as an independent check because line 103 does not normalize/strip strings or compare canonical source/route IDs.


Break 2 — 99.9% unplaced gap passes as CLOSES:
JSON: cell C_GAP99 (in=1000, out=1, store=0, indep=True, tol=0.999, source="S1").
Output:
  CELL C_GAP99: state=CLOSES gap=999.0 gap_frac=0.999 tol=0.999
Why a person would mind: line 75 allows any tolerance in [0, 1), so nearly the entire energy/mass flow can be missing and still print CLOSES.


Break 3 — Whitespace-only source bypasses provenance check:
JSON: cell C_NOSRC (in=500, out=500, store=0, indep=True, tol=0.01, all source fields set to " ").
Output:
  CELL C_NOSRC: state=CLOSES gap=0.0 gap_frac=0.0 tol=0.01
Why a person would mind: lines 59 and 69 check `not f.get("source")` without `.strip()`, letting completely unsourced numbers pass as verified.


Break 4 — Seam tolerance_fraction=5.0 + mismatched cell IDs + unvalidated units:
JSON: cells A (in=10, out=10) and B (in=1000, out=1000); seam X_BADTOL between ["A","B"], unit="MJ vs kcal", relation="a==b", tolerance_fraction=5.0, same_window=False, a={"cell":"WRONG_A","value":10,"route":"r1","source":"S1"}, b={"cell":"WRONG_B","value":1000,"route":"r3","source":"S2"}.
Output:
  CELL A: state=CLOSES gap=0.0 gap_frac=0.0 tol=0.05
  CELL B: state=CLOSES gap=0.0 gap_frac=0.0 tol=0.05
  SEAM X_BADTOL: state=AGREES a=10.0 b=1000.0 diff=-990.0
Why a person would mind: a 100x discrepancy between unrelated units and wrong cell IDs passes as AGREES because check_seam() neither bounds tolerance_fraction nor validates unit/cell consistency.


STEP 3 — The numbers
VOID (not run: external source documents S1–S11 were not opened in this run).


STEP 4 — The frame
VOID (not run in this session; Steps 1, 2, 5, and 6 completed whole).


STEP 5 — The re-attach rule (OBSERVED from README section 5 and web.py)
Verbatim lines from README section 5:
  1 FLAG     the cell, or both cells at a disagreeing seam
  2 KEEP     every other cell's number, state and place. Ids are never reused or renumbered
  3 LIST     what leans on the flagged cell, at any distance. Marked, not changed
  4 GO DOWN  one layer, to the cells listed under it, largest unplaced share first
  5 ATTACH   the corrected number, with a new source and date. The old one stays beside it, crossed out
  6 RERUN    only then may a leaning cell change state
  `web.py` does 1 to 4. Steps 5 and 6 are done by hand, in a pull request.


Breaking C002 on paper:
- C003 leans on C002 (`leans_on: {"C003": ["C002"]}`), so C003 is listed under `leaning_on_it` and kept unchanged until steps 5 and 6.
- C004 does NOT lean on C002 (`C004` is absent from C002's dependents), so C004 is untouched.
What is missing in Section 5:
- Does not specify who approves/merges the PR in steps 5-6.
- Does not specify what to do when a disagreeing seam has two plausible independent routes and neither cell is clearly wrong.
- Step 4 says "largest unplaced share first", but web.py's reattach() outputs `lower_cells` in raw list order and does not sort them (and lower_cells entries are plain strings with no unplaced-share field).


STEP 6 — The gaps (G01, G08, G18; OBSERVED + DERIVED)
1. G01 (Res(t), W/m2):
   - Units: R_n, G, S_a, H, LE, S_w, A, e are all W/m2; share Res / (R_n - G - S_a) is dimensionless. Consistent.
   - Missing driver (>=10%): season is lumped in the 1999-2000 Willow Creek record, and S10 (other sites) shows the closure slope shifts from 0.66 (Jan-Feb) to 0.80 (Jul-Aug) — a ~14 percentage-point (~50% relative) swing in the gap.
2. G08 (dQ_loss/dx, MJ/km):
   - Units: (m_f' * LHV - P_wheel - dU/dt) / v yields MJ/m if m_f' is kg/s, LHV is MJ/kg, P_wheel/dU/dt are MW, and v is m/s — missing a factor of 1000 m/km (unless v is defined in km/s, which is not stated).
   - Missing driver (>=10%): accessories/parasitics (alternator, cooling fan, air conditioning, charge cooler) and grade/headwind/cold-start transient heat are acknowledged as unsplit or VOID.
3. G18 (q_c(t), share 0 to 1):
   - Units: e_a * dC/dt = div(D_e(w) * grad C) + S(x,t) - k*C is dimensionally consistent if e_a is dimensionless, C is mol/m3, D_e is m2/s, S is mol/m3/s, and k is s^-1; dq/dt = b*(1-q) - h*q is consistent if b, h are yr^-1. However, gaps.json omits units for those symbols and gives no coupling equation linking the fast transport PDE (seconds/hours) to the slow turnover ODE (years).
   - Is a percolation threshold the right form? Partially, as a hypothesis: lab evidence cited (S16, S17) shows sharp limits (spacing or participation fraction), whereas field evidence cited (S18, pine islands in California) shows gradual decline with distance and no sharp threshold. Both forms should stay open until field measurements distinguish them.
   - Documented Wisconsin cutover clump with soil measured: RECALL/VOID — none known beyond the near-miss studies already listed in gaps.json (S22–S27).
4. Can gaps.read() hand out a frozen number away from where it was measured? (OBSERVED)
   - With `gaps.json` intact, scope mismatch raises ScopeMismatchError (e.g., passing mass_t=True for G08 raised ScopeMismatchError).
   - However, two structural holes exist in gaps.read():
     (a) If `res` is swapped with a different run's dict while passing the original `surroundings`, gaps.read() silently returns the swapped number: G.read(g01, {"site":"Willow Creek","years":"1999-2000","season":"all lumped"}, {"cells":[{"id":"C002","not_placed":0.99}],"seams":[]}) -> 0.99.
     (b) If a gap entry's `frozen.scope` is `{}` (empty dict), G.read(g01_empty_scope, {}, res) -> 0.28 without requiring any site/time/season match.


Recommended fixes (PROPOSED):
- Strip and normalize (casefold) `route` and `source` before comparing in check_seam(); compare canonical IDs rather than free-text strings.
- Require `f["source"].strip()` and `store["source"].strip()` to be non-empty in close_cell().
- Validate `seam["tolerance_fraction"]` is in [0, 1) (and cap default/policy max tolerance below 0.99), verify `a["cell"]`/`b["cell"]` are in `seam["between"]`, and require matching units across seam sides.
- Bind `gaps.read()` to the run metadata/hash of `web.json` so a swapped `res` dict cannot return under another site's scope, and refuse empty `frozen.scope`.
- Clarify units of v (km/s vs m/s * 1000) in G08 and state the units and time-scale bridge in G18.
- Define PR approval and tie-breaking rules for README section 5 steps 5-6, and sort `lower_cells` or remove "largest unplaced share first" from the code description.


What is wrong with this order?
- Step 3 requires opening external source papers S1–S11, which cannot be fetched offline in a Drive-only sandbox run; Step 1 asks to avoid reading the README until after C001-C004 are worked out, which works well, though placing the README summary inside part-2 helps enforce it. The `web.py` / `gaps.py` Google Docs exports alter minor whitespace relative to the listed GitHub SHA-256s (whereas `web.json` and `gaps.json` matched exactly).

Seal: NOT COMPUTED
Board-line: WO-WEBREV1
Route: DRIVE
