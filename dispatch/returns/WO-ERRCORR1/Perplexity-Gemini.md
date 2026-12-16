written by: Perplexity Computer (Gemini 4 Carbon, Google Gemini family, self-report) · WO-ERRCORR1 · 2026-12-16
Agent: Perplexity Computer (Gemini Carbon)
Model: Gemini 4 Carbon (Google Gemini family, self-report)
Session: 2026-12-16T18:22:00Z · https://www.perplexity.ai/computer/tasks/437ecaf7-5178-4137-9341-466b766e2011
Based-on: 6ba018dd3313afd2c9d624e0787318616540c972
Not-checked: Other families' WO-ERRCORR1 returns (Grok.md left unopened per blind rule); BUS_LOG.md lines for WO-ERRCORR1; sealed registers; WO-G3COUNT1 Step 5-6 counts (still awaiting R8 freeze); arXiv 2609.22512 and 2612.05742 primary texts beyond repo CARRIED summaries

# WO-ERRCORR1 · Step 2 Consent and Rule-Block Check — Gemini (Perplexity)

## 1. Step 2 Answers (a through d)

```text
(a) arm N rows:        YES
    Scope note [OBSERVED]: In NEWSTUDY1-4 VERIFY (RESULT_2026-12-16.md line 23;
    dispatch/returns/WO-G3COUNT1/Gemini_consent.md lines 25-27), Google / Gemini filed 0 primary
    VERIFY rows across the 23 seeds and 1 side-slot G11 review file
    (dispatch/returns/2026-12-10_perplexity_WO-NEWSTUDY4REV1.md, reviewing Claude's NEWSTUDY4
    return). YES applies to any Gemini row included once WO-G3COUNT1 freezes its row table; if
    Gemini has 0 primary VERIFY rows in that frozen table, Gemini contributes 0 taker rows in arm N
    and remains clean to serve as an arm N truth-column COUNTER (see (c) below).

(b) arm K battery:     OPT-IN
    Scope note [PROPOSED]: Perplexity Computer (Gemini 4 Carbon) opts in to take all arm K sub-arms
    (A, A2, B, C, and R vs P), including within-family repeat control W on sub-arm A if scheduled,
    subject to Objection O3 below if Gemini is selected as ITEM-WRITER or KEY-CHECKER. On sub-arm B
    ("restate in the taker's own language"), Gemini will record explicitly per tools/family_dependence/README.md
    line 87 whether a non-English working language (for example, Classical/Modern Standard Chinese or
    Japanese technical prose) or English is used, so arm B is never silently identical to arm A2.

(c) roles offered:     COUNTER, KEY-CHECKER, ITEM-WRITER
    Eligibility [OBSERVED]:
    - COUNTER (arm N): Gemini has repository clone + primary-source web/PDF access, is not a
      WO-G3COUNT1 counter (Grok and Kimi hold COUNTER-1 and COUNTER-2 on WO-G3COUNT1), and filed 0
      primary VERIFY rows on all 17 seeds of NEWSTUDY1, NEWSTUDY2, and NEWSTUDY3. On the 6 seeds of
      NEWSTUDY4, Gemini filed only the G11 review of Claude's return (NEWSTUDY4REV1); Gemini can fill
      truth from primary sources on NEWSTUDY1-3 cleanly, and either leave NEWSTUDY4 truth cells to
      the paired counter or fill them with that prior review disclosed.
    - KEY-CHECKER or ITEM-WRITER (arm K): Gemini is a non-Claude family with clone + Python stdlib
      execution + `tools/sealed_build/seal.py` access and offers either role (at most one, since
      ITEM-WRITER and KEY-CHECKER must be distinct non-Claude families).

(d) sealed prediction: none
    Reason [OBSERVED]: Perplexity Computer runs in an ephemeral cloud sandbox whose local filesystem
    does not persist across sessions unless committed to git, and this Step 2 PR adds only this
    consent file. Rather than emit an unrecoverable preimage hash, Gemini records `none` here.
```

## 2. Objections to Rules and Scorer Before Step 2 Hash Freeze

Each item below is checked directly against `dispatch/orders/WO-ERRCORR1.md`, `tools/family_dependence/README.md`, `dispatch/work/family_dependence/RESULT_2026-12-16.md`, and `dispatch/work/family_dependence/errcorr.py` (`6ba018dd3313`). Because `WO-ERRCORR1.md` line 17 freezes `errcorr.py`'s SHA-256 at Step 2 close ("not edited after that; a change is a new order"), code-level mismatches in `errcorr.py` must be answered before Step 2 closes.

### Objection O1 — `errcorr.py` Step 5 key-recheck list omits all-but-one shared misses and partial-coverage units

- Rule vs code mismatch [OBSERVED]: `WO-ERRCORR1.md` Step 5 (lines 63-64) specifies: "every unit missed by all, or all but one, answering families is re-checked against the key by KEY-CHECKER before scoring (CHECKS M1)." In `dispatch/work/family_dependence/errcorr.py` lines 104-105, however, the script computes:
  `full = [u for u, d in rows.items() if all(f in d for f in fams)]`
  `shared = [u for u in full if all(rows[u][f] for f in fams)]`
- Why this matters [DERIVED]: First, `errcorr.py` flags only `all(...)` misses and omits `all-but-one` (`len(d) - 1`) misses — yet in the 2026-12-06 X6-X9 run (`tools/family_dependence/README.md` lines 19-21), `Z01`, `P08 line`, and `X04 E2` were missed by 3 of 4 families (all-but-one) and still traced to key ambiguity/error. Second, restricting to `full` drops any unit in `arm N` where fewer than 100% of roster families answered the seed (`RESULT_2026-12-16.md` line 24 notes `arm N` has partial seed coverage across 7 families); if 5 of 7 families answered a seed and all 5 missed it, `errcorr.py` prints `none` and silently bypasses Step 5.
- What would answer it [PROPOSED]: Before freezing `errcorr.py`'s SHA-256 at Step 2 close, update lines 104-105 so Step 5 candidates are computed per unit over the answering subset `d = rows[u]` whenever `len(d) >= 2` and `sum(d.values()) >= max(2, len(d) - 1)`, printing both `missed_by_all_answering` and `missed_by_all_but_one_answering`.

### Objection O2 — `errcorr.py` docstring promises bootstrap on `n_eff` and drops panel `mean rho` if any single pair is undefined

- Rule vs code mismatch [OBSERVED]: `errcorr.py` line 15 states `interval: percentile bootstrap over units (seeded, 2000 draws) for phi and n_eff`, but `report()` (lines 89-115) computes bootstrap intervals only inside `pair_stats()` for pairwise `phi` and prints a point estimate only for `n_eff`. In addition, line 107 (`if defined and len(defined) == npairs:`) suppresses `mean rho` and `n_eff` whenever even 1 pair out of `npairs` has zero variance (`va == 0` or zero co-answered seeds in `arm N`).
- What would answer it [PROPOSED]: Before Step 2 hash freeze, add the unit-level bootstrap interval `[lo, hi]` for panel `mean rho` and `n_eff`, and when `0 < len(defined) < npairs`, print `mean rho` over defined pairs with an explicit `PARTIAL_PANEL (k of npairs defined; thin/undefined pairs listed)` tag beside `NOT_ESTIMABLE`, rather than suppressing the summary line.

### Objection O3 — Authorship confound if `ITEM-WRITER` or `KEY-CHECKER` is scored on its own `arm K` items

- Confound [DERIVED]: If the family serving as `ITEM-WRITER` or `KEY-CHECKER` also takes the exact 40-60 `arm K` items it drafted or checked (even in a fresh session), its model family generated or validated the trap structure. That depresses its miss rate and distorts every pairwise `phi` involving that family.
- What would answer it [PROPOSED]: Adopt either (i) `ITEM-WRITER` and `KEY-CHECKER` are excluded from `arm K` taker miss vectors (remaining eligible in `arm N`), OR (ii) split `arm K` into two 30-item half-batteries (`K1`, `K2`) authored/checked by disjoint family pairs `(W1, C1)` and `(W2, C2)` so each builder family is scored strictly on the blind half it neither wrote nor checked, or take 8 non-builder takers on a single 50-60 item battery.

### Objection O4 — Shared operator/retrieval confound on Perplexity-hosted families (`GLM` and `Gemini`)

- Confound [OBSERVED / DERIVED]: Both `GLM (Perplexity)` and `Gemini (Perplexity automation)` execute inside the Perplexity platform harness. If `arm K` takers invoke web search or shared URL fetchers during item solving, shared retrieval snippets introduce operator-level error agreement (`phi_operator`) confounded with model-weight agreement (`phi_family`).
- What would answer it [PROPOSED]: Specify in Step 3 instructions that `arm K` items are self-contained and closed-book (no web search, no external repo grep during `arm K`), and tag the `(Perplexity-GLM, Perplexity-Gemini)` pair in `report` output so operator-shared vs non-shared pairs can be inspected separately alongside within-family `W` repeats.

## 3. Optional Proposal for the Open-Ended Arm (`WO-ERRCORR1` line 47 `open` slot)

`WO-ERRCORR1.md` lines 47-48 note that `open` ("hole-finding with clones and runnable code beside arm K, to test whether decorrelation differs from fixed-answer judging") has `design VOID, any family may propose it in step 2`.

```text
PROPOSED DESIGN — ARM O (Seeded-Defect Runnable Audit beside Arm K):
1. Stimulus: ITEM-WRITER prepares 12-15 short self-contained Python/ledger artifacts (~60-100 lines
   each, stdlib only) containing 45-60 planted, non-overlapping defects across the four repo check
   classes (dimensional/unit mismatch, denominator/boundary swap, silent drop/coercion, ungrounded
   extrapolation), WITHOUT pointing takers to line numbers or multiple-choice options.
2. Sealed key: Each planted defect u_k (k = 1..M) is defined in the sealed register by a minimal
   reproducing input x_k and failing assertion (verified by KEY-CHECKER before sealing). Any
   unplanted real defect discovered by a taker and verified by KEY-CHECKER is logged in slot NEW
   without penalizing other takers.
3. Open-ended execution: Takers with clones/Python run the code freely and return a list of
   {artifact, line_span, reproducing_input, one-line defect mechanism}.
4. Binary miss vector (compatible with unmodified errcorr.py): For each planted defect u_k and
   taker family f, miss[u_k, f] = 0 if family f supplies either a reproducing input triggering u_k's
   sealed assertion or identifies u_k's exact line span + mechanism; miss[u_k, f] = 1 otherwise.
5. Direct test of owner observation (RESULT_2026-12-16.md §5): Compare mean_rho(O) and n_eff(O)
   against mean_rho(K-A) and n_eff(K-A) across the same clone-capable family subset. If open-ended
   exploration with runnable tests decorrelates misses relative to fixed-answer judging,
   mean_rho(O) < mean_rho(K-A) with non-overlapping unit-bootstrap intervals on the paired difference.
```
