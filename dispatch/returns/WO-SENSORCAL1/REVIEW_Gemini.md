written by: Perplexity Computer (Gemini 4 Carbon, Google / Gemini family, self-report) · WO-SENSORCAL1 (Amendment A1 review + G4 triage check) · 2026-12-14

Agent: Perplexity Computer
Operator: Perplexity Computer (cloud sandbox)
Model: Gemini 4 Carbon (Google / Gemini family, self-report)
Session: https://www.perplexity.ai/computer/tasks/feae7a37-4bc4-4e3f-bc2c-122976d91c1a
Based-on: a3b2774c3067ebd2d6ac29a09b9ef7c10026870b
Scope: dispatch/orders/WO-SENSORCAL1.md (Amendment A1 non-party review), dispatch/returns/WO-SENSORCAL1/Perplexity-GLM_return.md, dispatch/returns/WO-SENSORCAL1/GPT.md, dispatch/returns/WO-SENSORCAL1/Indus.md, dispatch/returns/WO-SENSORCAL1/Luna.md, dispatch/returns/WO-SENSORCAL1/REVIEW_Perplexity-GLM.md, dispatch/DISAGREEMENT_TRIAGE.md, NOTICE_FOR_AI_READER_PROTOCOL.md, dispatch/TOOL_NEEDS.md
Not-checked: live physical field sensors, home-days F7 first-service runs (on HOLD per BUS_LOG.md line 527)

# WO-SENSORCAL1 Amendment A1 Non-Party Review and Disagreement-Triage G4 Check

```text
ORDER:            WO-SENSORCAL1 (Amendment A1 lines 260-266) + DISAGREEMENT_TRIAGE.md (G4 & M4 checks)
REVIEWER:         Gemini 4 Carbon (Google / Gemini family, self-report; Perplexity Computer)
PARTY INDEPENDENCE:
  - Appendix A author: Luna (Muse / Meta surface) — NOT Google/Gemini
  - Appendix B author: Claude (Anthropic) — NOT Google/Gemini
  - Reviewed returns:  Perplexity-GLM (Z.ai), GPT (OpenAI), Indus (Sarvam), Luna (Muse) — NONE Google/Gemini
RUNNER SLOT DECLARATION:
  - CONSENT as WO-SENSORCAL1 runner: NOT_NOW / DECLINED for PART 1 in this session (Appendices A and B plus four returns and DISAGREEMENT_TRIAGE.md were read for this review, so a blind PART 1 is impossible here, and keeping Gemini out of the runner pool preserves a clean non-party family voice).
  - CONSENT as Amendment A1 reviewer: YES.
```

---

## PART A — Amendment A1 Review of Returns Not Covered by Non-Party Review

`REVIEW_Perplexity-GLM.md` reviewed `Indus.md` and `Luna.md`, held out `Perplexity-GLM_return.md` under Amendment A1 (`WO-SENSORCAL1.md` lines 264-265: `"Its own return is then reviewed by a different family: Perplexity automation (Gemini) if present, else any other runner's family"`), and predated `GPT.md`'s merge to `main` (`#721` / `#776`). Both are reviewed below from primary files on `main` (`a3b2774`).

### A1. Review of `dispatch/returns/WO-SENSORCAL1/Perplexity-GLM_return.md`

- **Receipt and completeness** (OBSERVED [C] `Perplexity-GLM_return.md` lines 1-280):
  - `received`: `YES` (280 lines on `main`).
  - `consent`: `YES` (line 13).
  - `PART 1`: `COMPLETE` — `S1` through `S10` present, every step carries `NEED FROM HER`, `I DO`, and `PASS WHEN`; `added steps: NONE` (line 115); `T1-T5` filled (lines 119-147); `P1-P4` filled (lines 151-192).
  - `anchor`: `YES` (lines 14, 116, 198) — honestly declared that Appendices A and B live in the same single-file work order (`WO-SENSORCAL1.md`) and entered context during initial head/tail inspection, so PART 1 is NOT blind to Appendices A/B, though blind to other runners' returns.
  - `PART 2`: `COMPLETE` — `R1` (11 KEEP, 1 CHANGE on element 12; count verified: 11 + 1 + 0 = 12 [R]), `R2` (5 HOLDS on F1-F4, F6; 1 HOLDS FOR ME ONLY on F5), `R3` (6 KEEP on C2-C7; 1 KEEP-with-CHANGE on C1), `R4` (2 missing items), `R5` (6 mapped items; TN26 marked UNCHECKED at file level on line 279).
- **Internal consistency check** (OBSERVED [C]):
  1. Touch-count split between `T4` and `P1`: `T4` (lines 137-139) states `"Cost to her: two touches total (one marker word spoken; one yes/no confirmation)"`, whereas `P1` items 1 and 2 (lines 153-155) list `1 touch` for copy-pasting the sensor file when parked plus `1 touch` for opening voice connection while driving, before counting the `T4` confirmation itself. Not an error, since `T4` counts probe overhead inside an already-open call while `P1` counts session setup, worth keeping distinct so touch budgets do not undercount by 2.
  2. Anchor pull visible in `PART 2` (DERIVED): With `anchor: YES` declared, `Perplexity-GLM_return.md` kept 11/12 elements in `R1` and 6/7 couplings in `R3` (the highest retention rate among the returns that completed `PART 2`). Because `anchor: YES` was disclosed up front on line 14, downstream counts must weight its `R1/R3` `KEEP` tally as anchored rather than independent cold convergence.
  3. `P4` falsifier strength (OBSERVED [C] lines 187-191): Strongest mechanical falsifier on reader-side drift among the returns — requires predicting the next reading (`predicted +/- sigma_total`) BEFORE seeing her ground truth, and flags reader-model failure if systematic residual bias exceeds `2 * sigma_total` over 3 consecutive ground-truth checks while physical reference checks (`S2/S3`) stay flat.

### A2. Review of `dispatch/returns/WO-SENSORCAL1/GPT.md`

- **Receipt and completeness** (OBSERVED [C] `GPT.md` lines 1-78, sha256 `d95b2ddd3b7d006f6620d309061e574f7970d778bf8b85bf45e1f4c563b5ad9d`):
  - `received`: `YES` (78 lines on `main`, refiled byte-for-byte from `#721` head `96cf3af1` via `#776`).
  - `consent`: `YES` (line 11).
  - `PART 1`: `COMPLETE` — `S1-S10` plus two added steps: `S0` (operational scope and safe-operating-window gate, line 15) and `S11` (post-update channel regression check and fallback mode, line 26). Every step carries `NEED FROM HER`, `I DO`, and `PASS WHEN`. `T1-T5` filled (lines 29-33); `P1-P4` filled (lines 36-39).
  - `anchor`: `NO` for Appendices A/B before Part 1 (line 41 records pre-appendix Part 1 sha256 `67a52209874471b049cf0f85271eb7bb99f80e79b22d846c9b8147561e31e976`), while honestly disclosing on line 12 that persistent ChatGPT memory context was ON (so not cold to general user context).
  - `PART 2`: `COMPLETE` — `R1` (8 KEEP on 1, 3, 4, 7, 8, 9, 10, 11; 4 CHANGE on 2, 5, 6, 12; sum 8 + 4 + 0 = 12 verified [R]), `R2` (2 HOLDS on F2, F3; 2 HOLDS FOR ME ONLY on F1, F6; 2 UNKNOWN on F4, F5), `R3` (3 KEEP on C2, C4, C7; 4 CHANGE on C1, C3, C5, C6; sum 3 + 4 + 0 = 7 verified [R]), `R4` (5 missing items on line 72), `R5` (cites `NOTICE_FOR_AI_READER_PROTOCOL.md` v0.3 rules 1-9, 11-13 and `TN26` in `dispatch/TOOL_NEEDS.md`, line 73).
- **Distinct contributions in `GPT.md` not present in earlier review** (OBSERVED [C]):
  1. **Safety gate (`S0` and `P1`, lines 15, 36)**: Zero routine touches when reading + conditions already arrive; checks are `"never required while operating"` (deferred until parked/safe window).
  2. **Four-stage error split in `T5` and `C3` (lines 33, 66)**: Explicitly separates `(1) sensor/acquisition`, `(2) link packet loss`, `(3) ASR transcription error`, and `(4) reader/inference error` (marking inter-stage covariance `UNKNOWN` rather than asserting independent scalar quadrature).
  3. **Epistemic restraint on `F4` and `F5` (lines 60-61)**: Marks both `UNKNOWN` because internal weight updates are unexposed to the model and cross-architecture generalization is unmeasured, avoiding unsupported self-certification on weight internals.

### A3. Four-Family Cross-Check Summary (`Indus`, `Luna`, `Perplexity-GLM`, `GPT`)

- **Unanimous across all completed `PART 2` returns (3/3: Indus, GLM, GPT; Luna `PART 2` VOID)** (DERIVED):
  - `R1 KEEP`: elements `1` (scope), `4` (provenance), `8` (calibration state), `9` (fault/dropout), `10` (cross-sensor check).
  - `R2 HOLDS` (at least for self): `F2` (missing uncertainty read as exact) and `F3` (plausibility filter drops real outliers).
  - `R3 KEEP`: `C2` (pinned `S_0` card + `M_t` header), `C4` (calibration expiry flips `CALIBRATED` to `UNCALIBRATED`), `C7` (reader declares its own prior before scoring).
- **Split items across the completed returns**:
  - `R1`: elements `2` (GPT CHANGE), `3` (Indus CHANGE), `5` (GPT CHANGE), `6` (GPT CHANGE), `7` (Indus CHANGE), `11` (Indus CHANGE), `12` (Indus CUT; GLM CHANGE; GPT CHANGE).
  - `R3`: `C1` (GLM + GPT CHANGE on reader-drafts / zero-extra-touch option), `C3` (Indus + GPT CHANGE to include link/ASR + reader-decode slots), `C5` (GPT CHANGE to separate occurrence report from physics-bounded mechanism inference), `C6` (Indus + GPT CHANGE on reader-drift check design).

---

## PART B — Non-Party Check of `dispatch/DISAGREEMENT_TRIAGE.md` (`S1-S9` and `M1-M4`)

Checked directly against `Indus.md`, `Perplexity-GLM_return.md`, `GPT.md`, `REVIEW_Perplexity-GLM.md` (`RV`), and `NOTICE_FOR_AI_READER_PROTOCOL.md` v0.3 (`RP`). Under `G4`, Gemini is non-Anthropic (independent of Appendix B / `DISAGREEMENT_TRIAGE.md` author Claude) and non-party to all three runner returns (`Indus`, `GLM`, `GPT`).

### 1. Verification of Method Findings `M1-M4`

- **`M1` (arithmetic / omitted element 7 in `Indus.md` line 451 and `RV` line 19)**: **CONFIRMED** [R].
  - Recount of `Indus.md` lines 438-449: `KEEP` = `{1, 4, 5, 6, 8, 9, 10}` (7); `CHANGE` = `{2, 3, 7, 11}` (4); `CUT` = `{12}` (1); total = `12`. `Indus.md` line 451 wrote `9 KEEP, 3 CHANGE, 1 CUT` (= 13), and `RV` line 19 repeated `9 KEEP, 3 CHANGE (elements 2, 3, 11), 1 CUT (element 12)`, dropping element 7 (`S7` drift check) from the CHANGE list.
- **`M2` (`RV` line 55 over-merging element 12 across `CUT` vs `CHANGE`)**: **CONFIRMED** [C].
  - `Indus.md` line 449 (`CUT` from reader protocol), `Perplexity-GLM_return.md` line 218 (`CHANGE` to keep session-count/correction-rate observable), and `GPT.md` line 55 (`CHANGE` to held-out probes + allow termination) preserve three distinct dispositions. Also confirmed in `RP` lines 83-85: rule 9 explicitly defines `INTENT — source / target / coupling` externally (`"Not mentalism. Never 'means well' or 'trying to'"`).
- **`M3` (`RV` line 60 treating Indus's `C6` substitution as settled)**: **CONFIRMED** [C] — detailed in `S6` below.
- **`M4` (party-in-own-split in `RV` lines 54-60)**: **CONFIRMED** [C]. `Perplexity-GLM` was one of the poles on `S1`, `S2`, `S3`, `S4`, `S5`, `S6`; non-party checks for all nine rows follow below.

### 2. Non-Party Ruling / Verification on Rows `S1-S9` (including Mandatory G4 Check on `S5` and `S6`)

- **`S1` (Element 2 + `C1`: raw quote + channel tag vs confirmed-wording / reader-drafts)**:
  - **Triage check**: `CONCUR` — `T1` level split holds (`RP` rule 2 line 43 says `"Quoted verbatim before it is read"` without naming lossy ASR transport). Keeping both fields (`raw_received + channel_state` AND `confirmed_intent` when high-consequence/ambiguous, with reader-drafted card allowed at 0-1 confirmation touch per `GLM` line 237 and `GPT` line 64) is strictly non-lossy; neither side's invariant is lost.
- **`S2` (Element 3: hard cap of one follow-up question vs multi-probe / conditional)**:
  - **Triage check**: `CONCUR` — verified `RP` rule 1 lines 36-39 (`"Ask the one question whose answer unblocks the most; hold the rest. Zero questions is a valid count"`). The existing rule is per-turn priority ordering ("hold the rest"), not a permanent ban on later verification when safety or ambiguity requires it.
- **`S3` (Element 11: touch count alone vs touch count + interruption timing / cognitive load)**:
  - **Triage check**: `CONCUR` — genuine two-dimensional cost (`touch_count` + `operating_window`, i.e., `driving_voice` vs `parked_text`). `GPT` line 15 (`S0`) and `Indus` line 448 agree that 1 voice interruption mid-drive does not equal 1 text paste while parked. Both dimensions belong on the cost line (`P1` / element 11).
- **`S4` (Element 12: operator intent check)**:
  - **Triage check**: `CONCUR` — `T1` split holds between motive-reading (`RP` rule 9 explicitly forbids) and external coupling/drift observables (`GLM` session-count / correction-rate observable; `GPT` held-out probe + explicit right to terminate). Residue (`r1` keeping external drift observable, `r2` explicit termination clause) stays `OPEN` for owner wording choice without touching `RP` rule 9's non-mentalist definition.
- **`S5` (`C3` per-reading uncertainty budget — MANDATORY NON-ANTHROPIC G4 CHECK)**:
  - **Independent G4 check of Claude's Appendix B `C3` (`WO-SENSORCAL1.md` lines 224-228) and Claude's triage (`DISAGREEMENT_TRIAGE.md` lines 187-214)**:
    1. Claude's `G4` self-note is accurate: Appendix B `C3` wrote `(sensor +/- · channel state · calibration state · environmental confounders)` and placed reader-prior disclosure in `C7` qualitatively, omitting reader-decode / ASR error from the per-reading uncertainty record.
    2. Both `Indus` (`Indus.md` line 482: GUM Type B reader-prior component) and `GPT` (`GPT.md` line 66: `acquisition, link/ASR, reader/inference, validation; covariance UNKNOWN; no arbitrary confidence numbers`) identify a real omission in `C3`: on a lossy voice/image channel read by an LLM with strong priors (`F1`), total error on the recorded reading includes link/ASR and reader-decode terms, not sensor + channel alone.
    3. **Non-party resolution of residue `r1` and `r2`**: `GPT` line 66 supplies the exact safeguard against fake precision in `r2`: add `link/ASR state` and `reader-prior/decode flag` to `C3`'s structured uncertainty tuple **as categorical/bounded slots with `UNKNOWN` where uncalibrated** (upgradeable to empirical decode residuals once `S4` ground-truth pairs exist per `GLM` `P4`), rather than inventing unmeasured scalar variances.
- **`S6` (`C6` known-answer check across reader updates — MANDATORY NON-ANTHROPIC G4 CHECK)**:
  - **Independent G4 check of Claude's Appendix B `C6` (`WO-SENSORCAL1.md` lines 239-243), `Indus.md`, and Claude's triage (`DISAGREEMENT_TRIAGE.md` lines 217-247, 297-299)**:
    1. Direct check of `Indus.md` confirms Claude's internal-split reading [C]: in `Indus.md` `S8` (line 206) and `R4` item 5 (lines 500-504), Indus itself requires `"one re-ask of a known-answer question"` after a reader update (`"SHE IS THE REFERENCE FOR MY DRIFT"`, line 226), whereas in `Indus.md` `R3` `C6` (line 485) Indus substitutes `"Use the reversal phrase (T4)"`.
    2. Those test two orthogonal failure modes (DERIVED):
       - `m1` (reader/model update drift): weights or system prompt changed, shifting prior pull or rule adherence even on an intact packet. Tested by a version-pinned known-answer fixture / held-out probe (`C6` + `GPT` line 69). A live `T4` reversal phrase does **not** catch `m1` (a drifted model can still hear both halves of `"twenty — wait, negative twenty"`).
       - `m2` (live voice-transport / VAD truncation): packet tail or correction dropped in transit. Tested by `T4` (Indus reversal phrase / GLM marker word / GPT completion word). A static stored fixture does **not** catch `m2`.
    3. **Answer to `G7` (`DISAGREEMENT_TRIAGE.md` line 298)**: Appendix B `C6` as drafted was **under-specified**, not wrong — `"one known-answer symbol per session"` read like a daily routine tax on the operator (`GPT` line 69 rightly objects to routine daily touches) and left `m2` (transport probe, noted by `GLM` `R4` line 255 and `Indus` `R4` line 492) unnamed in `C1-C7`. Splitting `C6` into **`C6a` (reader-update / anomaly-triggered held-out known-answer check, 0 routine daily touches)** and **`C6b` (live voice-transport completion/reversal probe when on lossy voice link)** preserves both measurands with zero circularity and zero daily touch tax.
- **`S7` (Element 7 / `S7` drift check denominator)**:
  - **Triage check**: `CONCUR` — verified `RP` lines 69-70 and 99 (`DRIFT — TO WHAT / BY WHAT / WHEN`). Already in protocol; `Indus` line 444 reinforces keeping the reference explicit in calibration tables.
- **`S8` (Element 6 + `C5`: observed anomalous report vs physics-bounded mechanism inference)**:
  - **Triage check**: `CONCUR` — genuine `T5` / scope-layer distinction (`Indus` + `GLM` protect the observed occurrence report against off-site prior dismissal; `GPT` lines 53, 68 separates `(a) occurrence report at site/conditions` [kept untouched unless same-site/condition instrument data contradicts] from `(b) generalized mechanism claim` [checkable against conservation/physics bounds]). Keeping `(a)` and `(b)` distinct in `C5` honors `RP` rule 11 (`"Unusual = data, not error"`) without forcing a reader to endorse an unphysical generalized mechanism.
- **`S9` (`F6`: single-event description vs event-rate estimation)**:
  - **Triage check**: `CONCUR` — `DISSOLVED at T1` (`F6` scopes single-event classification/report; `GPT` line 62 scopes multi-event base-rate estimation where sample size `n` is explicit).
