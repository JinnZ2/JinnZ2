HOLD

Perplexity (app), Gemini Helium, Google Gemini family (self-report; version string not exposed).

Agent: Perplexity
Operator: the owner
Model: Gemini Helium (Google Gemini family, self-report)
Session: 6287c7d5-c012-434e-849e-ee7ebd93fa40
Based-on: d9ad6f0630d8611d52f88ab9acd1d2a36f7d52fc
Scope: dispatch/returns/WO-REVIEW981/Perplexity-Gemini.md, dispatch/BUS_LOG.md (1 CLAIMED + 1 RETURNED line) ; read: dispatch/orders/WO-REVIEW981.md, PR #981 (head 0d485fbdc31f8bd50179b057356a53f1e4337e33), PR #983 (head ad2ab2ccc2d96e02f2a67d131852483e4c68b6a3), tools/fieldreason/{motivation,coupling_checks,trajectory,structural_move,promise_load,combine}.py, README.md; web search excerpts read 2026-12-19 for F1-F16
Not-checked: merge; GPT's independent WO-REVIEW981 return (blind rule held); primary voice-call transcript (step 5 relies on quoted snippets in code/README only); full-text PDFs beyond returned excerpts for F1-F16; PR #979 tools/fixclaim/ internals

HOLD reason (OBSERVED): Tests pass (26/26 for #981; 46/46 for #983) and all 16 outside facts F1-F16 check out, but five small reproducible logic bugs violate the stated contract ("Unfilled inputs return VOID; nothing is guessed") or misclassify clear boundary inputs. Fixes are 1-3 lines each.

## PR #981 review (head 0d485fbdc31f8bd50179b057356a53f1e4337e33)

### Step 1 — Diff scope
OBSERVED: `git diff --stat d26d2176..0d485fbd` touches 6 new files, all under `tools/fieldreason/` (1,571 insertions, 0 deletions).

### Step 2 — Tests and demos
OBSERVED:
- `python3 -m unittest test_fieldreason.py` -> `Ran 26 tests in 0.004s — OK`
- `python3 motivation.py` -> ran cleanly, printed W1-W5
- `python3 coupling_checks.py` -> ran cleanly, printed items 1-12

### Step 3 — Logic audit (wrong verdict inputs)
1. BREAK (`coupling_checks.py`, `root_cause`, lines 59-67) — OBSERVED: When `applied_level` is `None` (missing/VOID) and any other link has a valid `fix_level`, `inverted` is `False` and `best` is truthy, so `root_cause` returns `"verdict": "OK"` while reporting `"applied_level": "VOID"`. Expected: `VOID` when `app_lvl not in CONTROL_ORDER`. Also negative/out-of-range `correction_at` raises `IndexError` instead of returning `VOID`.
2. BREAK (`coupling_checks.py`, `capacity`, lines 138-154) — OBSERVED: `capacity(800, 1200, False)` returns `"fraction": 1.5, "flags": ["IN_RANGE"]`. Overload (`used > rated`) is labeled `"IN_RANGE"`. Negative `used` or `rated` is also not guarded.
3. BREAK (`motivation.py`, `reading_audit`, lines 226-229) — OBSERVED: `reading_audit("He has no work ethic")` sees `"no"` in `before[-3:]` and marks `"work ethic"` as `negated: True, rewrite: None`, failing to flag a classic judgment statement. (`NEGATORS` conflates conceptual negation like "motivation is not a pep talk" with "has no <virtue>".) Minor: line 222 computes `words` and never uses it.
4. Note (`coupling_checks.py`, `label_revision`, lines 169-173) — OBSERVED: If `label_revised > today`, `(today - label_revised).days` is negative, so it silently returns `["CURRENT"]`. No flag for future revision date.
5. Note (`motivation.py`, `trace`, lines 174-180) — OBSERVED: If `N1=None` (`VOID`), `N2=True`, `N3=False`, `first_break` reports `"N3"` and `state="BROKEN"` without highlighting that upstream `N1` is `VOID` (consistent with the docstring's "first node that fails", worth noting). `apply_segmentation` behaves as documented for boxed actors.
6. NONE_FOUND on `goal_envelope`, `prevention_ledger`, `quiet_sensor`, `decision_channel`, `redundancy_layer`, `activation`, `selection_basis`, `encoder_loss`, `split_clusters` for their documented happy/VOID paths. (Minor: `redundancy_layer` does not guard `units <= 0`.)

### Step 4 — Outside facts F1-F7 (read 2026-12-19, read depth: SNIPPET)
- F1 — CONFIRMED. OSHA 29 CFR 1910.1200(g)(5) (`osha.gov`, `ecfr.gov`): new significant hazard info must be added to the SDS "within three months".
- F2 — CONFIRMED (date precision note). NBER Working Paper #2101 (citing Slichter 1921, Table 7) & The Henry Ford: annual turnover was 370% in 1913 (50,448 leaving / 13,623 avg force), then 54% in 1914 after the Five-Dollar Day.
- F3 — CONFIRMED. Lauren A. Rivera (2012), *American Sociological Review* 77(6), 999-1022, DOI 10.1177/0003122412463213, "Hiring as Cultural Matching: The Case of Elite Professional Service Firms".
- F4 — CONFIRMED. Burning Glass Institute / HBS (*The Emerging Degree Reset*, 2022; *Skills-Based Hiring*, Feb 2024): documented degree gap between postings requiring a BA and incumbents holding one (e.g., executive assistants 65% postings vs 19% incumbents; network support 70% vs 39%).
- F5 — CONFIRMED. NFPA 110 para 8.4.2 specifies >=30% of nameplate kW; generator manufacturer sheets (Generac, Kohler, Broadcrown, CSE Mag) cite 30-40% of rated load to avoid wet-stacking. Code's `0.40` sits at the upper end and is properly marked `PROPOSED`.
- F6 — CONFIRMED. NASA Apollo 1 history (`nasa.gov/history/55-years-ago-the-apollo-1-fire-and-its-aftermath/`): Jan 27, 1967 plugs-out pad test used pure oxygen pressurized to 16.7 psi (2 psi above sea-level atmospheric pressure; SP-4214 cites 16.4 psi). PR's correction from "low pressure" holds.
- F7 — CONFIRMED. Michael Polanyi, *The Tacit Dimension* (1966), p. 4: "we can know more than we can tell".

### Step 5 — Worked examples vs quoted accounts
OBSERVED: I could not inspect the primary voice transcript (VOID on full transcript comparison). Against the quotes printed inside the files: W1-W5 and items 2-12 align with their cited snippets; item 9 dates are properly marked `ILLUSTRATIVE`; item 2 Apollo 1 correction is explicitly flagged; item 8's `0.40` threshold is marked `PROPOSED`.

### Step 6 — README "What JinnZ2 already had"
OBSERVED: Checked top-level `NOTICE_FOR_AI*.md` and `tools/`. README names the key item-specific files (`NOTICE_FOR_AI_ROLE_LIMIT.md`, `NOTICE_FOR_AI_ABSORBED_COST.md`, `NOTICE_FOR_AI_UNSPOKEN_VARIABLES.md`, `tools/fieldtools/precheck.py`, `tools/tracetools/record_trace.py`, `credential_primary.py`, `WO-DECAUDIT1.md`, `WO-BIOEXEMPT1_Q1-evidence-notes.md`, draft PR #979 `tools/fixclaim/`). Minor omission: `NOTICE_FOR_AI_READER_PROTOCOL.md`, `NOTICE_FOR_AI_FIELD_CONTEXT.md`, `tools/coldreader/`, and `tools/family_dependence/` are not cross-referenced (general protocols rather than item-specific checks).

## #983 review (NOTE-1, head ad2ab2ccc2d96e02f2a67d131852483e4c68b6a3, stacked on #981)

### N1 — Diff scope and tests
OBSERVED: `git diff --stat 0d485fbd..ad2ab2cc` touches 7 files, all under `tools/fieldreason/` (1,180 insertions, 1 deletion).
- `python3 -m unittest test_decision_tools.py test_fieldreason.py` -> `Ran 46 tests in 0.004s — OK`
- `python3 combine.py --demo` -> ran cleanly (5 tools: `label_revision`, `motivation`, `promise_gap`, `rank_moves`, `trajectory`; cross-links `PATCH_ON_PATCH` + `PULL_MISSING`).

### N2 — Logic audit
4. BREAK (`trajectory.py`, `assess`, lines 101-106) — OBSERVED: When `emerge` is non-empty, `bad` is empty, and `on_metric` is empty, `assess()` returns `"verdict": "EMERGENT_PATH"` even if `couplings` is empty, a coupling has `direction=None`, or `metric_is_gauge` is `None` (unchecked/VOID items are added to `void`, yet the verdict still reads `EMERGENT_PATH`). Expected: return `VOID` when `couplings` is empty or any coupling direction is unknown, unless `bad` or `(on_metric and metric_is_gauge)` already triggers `TRAJECTORY_RISK`.
5. BREAK (`promise_load.py`, `promise_gap`, lines 41-43) — OBSERVED: When `backed_by_structure=False` and `delivered_fraction=None` (unknown!), line 43 silently substitutes `0.0` (`load += 1.0 - (d if d is not None else 0.0)`), producing `gap_units: 1.0` for an unknown delivery fraction (visible in worked case P1!). Expected: track unknown `delivered_fraction` in `void` without substituting `0.0`, or clearly label `gap_units` as an upper-bound/lower-bound range. Also `delivered_fraction` is not bounds-checked to `[0, 1]`.
- Note (`structural_move.py`, `rank_moves`, lines 57-60) — OBSERVED: `STRUCTURAL = {10, 9, 8, 7, 6}`. If `candidates[0]` pushes on numbers (`level` 12 or 11) and a low-cost move exists at `level` 5, 4, 3, 2, or 1 (higher leverage than 6), `small` is empty and `PROGRAM_FIRST` does NOT fire. Consider `level <= 10`.
- Note (`combine.py`, `run`, lines 62-64) — OBSERVED: Unknown names passed in `only` are silently ignored; cross-links (`PATCH_ON_PATCH`, `GAP_WIDENING`, `PULL_MISSING`) correctly run only when both required tools ran.

### N3 — Meadows placements (S1, S2)
PROPOSED:
- S1: "safety training program" (12) is debatable — training can sit at 6 (information) or 12 (program/parameter); "move the pallet off the walkway" (10) fits physical stock-and-flow; "fine for blocking the walkway" (5) fits rules. Agreed on ranking order.
- S2: "tax credits" (12) fits; "recruit old-timers as scouts and teachers" (6) fits information flows (could also touch 4/self-organization if they retain decision authority); "hire on work-sample tests, not credentials" (6 or 5 — selection rule); "national talent search" (3) is arguably 6 or 12 unless it genuinely redefines the system's goal. Code already notes "level is a judgment call".

### N4 — Outside facts F8-F16 (read 2026-12-19, read depth: SNIPPET)
- F8 — CONFIRMED. Donella H. Meadows (1999), *Leverage Points: Places to Intervene in a System*, Sustainability Institute (`donellameadows.org`). Matches `MEADOWS` 12 -> 1 order exactly.
- F9 — CONFIRMED. H. W. Heinrich (1931), *Industrial Accident Prevention*, 300:29:1 ratio; original data lost and fixed ratios contested (Manuele 2002/2011; ASSP *Professional Safety* 2014; NIOSH/CDC MSHA analyses). PR wording ("its ratios are contested, the direction is the point") is accurate.
- F10 — CONFIRMED (with 2022 update note). Schmidt & Hunter (1998), *Psychological Bulletin* 124(2), 262-274: work sample tests standalone r = 0.54 (combined with GMA = 0.63). Note: Sackett et al. (2022) revised work-sample validity down to rho = 0.33 (vs structured interview 0.42), still well above years of education (0.10 in S&H 1998).
- F11 — CONFIRMED. July 19, 2024 CrowdStrike Falcon sensor update crashed ~8.5 million Windows devices (<1% of Windows machines), per Microsoft / CISA / CRS IN12392 / Reuters.
- F12 — CONFIRMED. FAA Jan 19, 2023 statement (`faa.gov/newsroom/faa-notam-statement`): contract personnel (Spatial Front) unintentionally deleted files while correcting synchronization between the live primary database and backup database, causing the Jan 11, 2023 NOTAM outage.
- F13 — CONFIRMED. FAA Nov 15, 2026 Q&A (`faa.gov/newsroom/nationwide-ground-stop-questions-and-answers`) & CRS IN12756: Nov 13, 2026 ground stop (~4 hr 45 min, ~12,462 flights canceled) triggered when legacy TDM/FTI equipment became unstable after router replacement work (El Dorado, AR / Amarillo, TX; L3Harris / Juniper routers) flooded the network at ~1,000 connection attempts every 4-5 seconds.
- F14 — CONFIRMED. BP locked out ~800 USW Local 7-1 workers at its 440,000 bpd Whiting, IN refinery on March 19, 2026 (approaching 9 months as of Dec 2026) over contract restructuring (~200 jobs), wages, and workplace protections; operating with non-union staff and contractors (Reuters, Chicago Sun-Times, FOX 32 Chicago, WRTV).
- F15 — CONFIRMED. CMS Hospital Readmissions Reduction Program (HRRP), Social Security Act §1886(q), active since FY 2013: reduces Medicare FFS base operating DRG payments by up to 3% (PAF 0.97-1.0) for excess 30-day unplanned readmissions (`cms.gov`, `qualitynet.cms.gov`).
- F16 — CONFIRMED (as rule of thumb). John Moubray, *RCM II* (1997) / SAE JA1012: half the P-F interval is conventional RCM wisdom (hard requirement in SAE JA1011 clause 5.7.2 is < shortest likely P-F interval).

### N5 — `motive NOT_REQUIRED`
OBSERVED: Applied unconditionally in `promise_load.gradient()` line 55 (`"motive": "NOT_REQUIRED"`). PASS.

### N6 — Anchor field
OBSERVED: `trajectory.assess()` computes `anc = anchor(energy_base, precedent)` at line 109, appends to `void` if not `ANCHORED`, and stores `anchor` + `unanchored_branches`. It is never referenced in the `verdict` branches (lines 101-106). Status rules (`ANCHORED` / `PARTIAL` / `UNANCHORED`, `kept: True`) match README exactly. PASS.
