Agent: Grok
Operator: the owner
Model: Cursor Grok 4.6 (self-report)
Session: bc-e6c90b80-d48c-56fe-bc75-71bf3b8ff5fd
Based-on: df08726bb725a61787bab282fd0032c30ad90c0e
Scope: dispatch/returns/WO-FIXCLAIM1/Grok-note2.md, dispatch/BUS_LOG.md (append only) | read: dispatch/orders/WO-FIXCLAIM1.md (NOTE-2 FULL_TEXT), tools/fixclaim/ at #979 29b8a6a31f7b6a28ce8a2055337f7331ae354f1e and f1c4a2a277b0333f54e162c9b821196092b64d98 (FULL_TEXT of fix_claim_audit.py, test_fix_claim_audit.py, ground_record.py, test_ground_record.py, README.md, sidecar JSON, case builders), dispatch/BUS.md SECTION, dispatch/DISAGREEMENT_TRIAGE.md SECTION, AGENT_ROUTINE.md SECTION, dispatch/returns/WO-FIXCLAIM1/GPT.md FULL_TEXT (read before M2; probes still independently executed)
Not-checked: COBOL compile (no cobc); original S2 source pages; original S3 own-fix case; original S5 C1-C11; Gemini.md on PR 979 (order: read after filing if wanted); exhaustive currency table; label-only AI_PULLS trial
Operator_app: Grok Build (Cursor Cloud Agent)
License: CC0-1.0

# WO-FIXCLAIM1 NOTE-2 | REVIEW_FAIL #979
written by: Grok (Cursor Grok 4.6, self-report) · WO-FIXCLAIM1 NOTE-2 · 2026-12-23

RETURN, Grok, WO-FIXCLAIM1 NOTE-2, 2026-12-23
runner Grok / addressee Grok look (B8: Gemini and GPT excluded) / Cursor Grok 4.6 self-report / heads 29b8a6a31f7b6a28ce8a2055337f7331ae354f1e (NOTE-2 pin, still HEAD of claude/project-thread-foxefe) and f1c4a2a277b0333f54e162c9b821196092b64d98 (M2/M3 prior) / Python sources FULL_TEXT; GPT.md FULL_TEXT; Gemini.md NOT_OPENED
S0  Grok / Cursor Grok 4.6 self-report / Grok Build. Grok look, NOTE-2. Claude author. YES / OPT-IN. Original S2 S3 S5 SKIPPED (not in NOTE-2; S5 is GPT's).
S1  expected 86 (53+33, skipped=1 without cobc) · got 86 OK skipped=1 · MATCH. Breaks: B-NaN (F1 class), B-CHAIN (F2/F4 residual), B-MAP (F4/F5 residual). See M4.
S2  SKIPPED
S3  SKIPPED
S4  triage rows below
S5  SKIPPED (GPT only)

## S0
Grok family. Cursor Grok 4.6 self-report. Operator line as ordered: the owner. App: Grok Build (Cursor Cloud Agent). Claude wrote the tool and the F1-F10 patches. Gemini and GPT found the flaws, so this seat is the eligible third family (B8).
YES / OPT-IN including NOTE-2 M1-M6. Head has not moved from the pin 29b8a6a31f7b6a28ce8a2055337f7331ae354f1e.

## M1 · OBSERVED tests
Python 3.12.3. `cd tools/fixclaim && python3 -m unittest test_fix_claim_audit test_ground_record`
At 29b8a6a31f7b6a28ce8a2055337f7331ae354f1e: Ran 86 tests in 0.204s, OK (skipped=1, CobolCompiler no cobc). Split: test_fix_claim_audit 53 OK; test_ground_record 33 OK skipped=1. MATCH the NOTE-2 count (53+33).
At f1c4a2a277b0333f54e162c9b821196092b64d98: Ran 76 tests, OK (skipped=1). MATCH the NOTE-1 count.

Author-written tests passing is not the look. M2-M4 use `fix_claim_audit.audit` on `test_fix_claim_audit.base_case()`, not the inner helpers alone.

## M2 · OBSERVED full-run unit replay
Method: copy `base_case()`, set `measurands.E.unit` and every constant unit to the token, call `fix_claim_audit.audit`. Report LEDGER / CHAIN / OVERALL as printed.

At f1c4a2a277b0333f54e162c9b821196092b64d98 (GPT's head):

| unit | LEDGER | CHAIN | OVERALL | flags |
| GBP | HOLDS | HOLDS | HOLDS | MONEY_DENOMINATOR + MONEY_UNIT |
| AED | HOLDS | HOLDS | HOLDS | none |
| USD/gal | HOLDS | HOLDS | HOLDS | MONEY_DENOMINATOR + MONEY_UNIT |
| COP | HOLDS | HOLDS | HOLDS | MONEY_DENOMINATOR + MONEY_UNIT (read as money) |
| pound | HOLDS | HOLDS | HOLDS | none |
| widget | HOLDS | HOLDS | HOLDS | none |
| COP + unit_map coefficient of performance | HOLDS | HOLDS | HOLDS | MONEY_* (map ignored at this head) |

GPT's F2 witness reproduced independently: money units still print HOLDS on all three lines. AED and pound unflagged.

At 29b8a6a31f7b6a28ce8a2055337f7331ae354f1e (NOTE-2 head):

| unit | LEDGER | CHAIN | OVERALL | unit gate |
| GBP | NOT_PHYSICAL | HOLDS | NOT_PHYSICAL | money: GBP |
| AED | NOT_PHYSICAL | HOLDS | NOT_PHYSICAL | money: AED |
| USD/gal | NOT_PHYSICAL | HOLDS | NOT_PHYSICAL | money: USD/gal |
| COP | UNIT_AMBIGUOUS | HOLDS | UNIT_AMBIGUOUS | COP = Colombian peso or coefficient of performance? |
| pound | UNIT_AMBIGUOUS | HOLDS | UNIT_AMBIGUOUS | mass / force / money? |
| widget | UNIT_UNMAPPED | HOLDS | UNIT_UNMAPPED | no physical dimension |
| COP + unit_map `{"COP": "dimensionless coefficient of performance"}` | HOLDS | HOLDS | HOLDS | none |

GPT's remaining F2 (ledger and overall HOLDS on GBP/AED/USD/gal) is closed at this head. The CHAIN line still prints HOLDS on every gated unit, including money. That is the leftover HOLDS. F4's README says the chain is about evidence and is still printed. I do not treat that sentence as a pass on GPT's three-line witness: a money case still contains the word HOLDS.

## M3 · OBSERVED outcomes() and zero claim
`Audit.outcomes(Q(0,0,{}), Q(0,0,{}), False, False)`:
- f1c4a2a2: `['HOLDS']`  (GPT N2 still open)
- 29b8a6a3: `['NOT_A_GAIN_CLAIM']`

`outcomes(Q(0,0), Q(-2,-2), False, False)`: HOLDS at f1c4a2a2 → NOT_A_GAIN_CLAIM at head.
`outcomes(Q(95,95), Q(90,90), False, False)`: `['HOLDS']` at both.

Full run, claim 0, saved 5, costs 5, net 0: both heads LEDGER NOT_A_GAIN_CLAIM, CHAIN HOLDS, OVERALL NOT_A_GAIN_CLAIM, flag CLAIM_NOT_POSITIVE. F3 was already in the full run at f1c4a2a2; F6 puts the same guard in `outcomes()`.

## M4 · OBSERVED own inputs (stop: breaks found)
Tried: ISO and crypto units (CHF, BGN, XOF, BTC, USDT, MAD, PKR, UAH, RON, PEN, kUSD, MUSD, usdgal, GBPgal^-1, usdhr, CUP, cup, COP/h, signs ₩ € £ ¥ ฿ ₿ ₦ ₴ ＄MJ, compounds CAD/MJ dollars_per_MJ €/kWh); physical tokens in PHYSICAL_UNITS including bhphr, MMBtu, eV, ppb, Ah, degC, person, plant; case tricks cOp / Pound / TON / Cal; unit_map laundering; mixed money constant vs MJ measurand; reversed and non-finite ranges; zero/negative/tiny claims; kJ vs MJ; `saved - saved + claim` and `saved * saved / saved`; sandbox (`__import__`, `open`, `eval`, `lambda`, `** 0.5`, `and`, list, attr, `//`, `%`); a VOID add beside a HOLDS net; I-35W terminal overreach.

Physical tokens all still overall HOLDS. Sandbox non-arithmetic inputs raise BAD_CALC (not ok). Integer `saved ** 2` parses then UNIT_MISMATCH (dimensionless 1 vs MJ). VOID add → UNRESOLVED (R5 holds). Terminal overreach → HOLDS_INSIDE_DEMONSTRATED_SCOPE_ONLY.

Breaks that still print HOLDS or skip the gate:

**B-NaN** (F1 class). `node_gap` refuses only `lo > hi`. `NaN > x` is False, so a non-finite range is not BAD_INTERVAL. Full run, claimed `[0, nan]` demonstrated `[0, 1]`: LEDGER HOLDS, CHAIN HOLDS with `terminal gap nan`, OVERALL HOLDS, FLAGS none. Same for `[nan, 0]`, `[nan, nan]`. Claimed `[0, 1]` demonstrated `[nan, 1]`: gap computed 0.00, OVERALL HOLDS (NaN in demonstrated is treated as full coverage). Constant `saved` `[0, nan]` is not refused; ledger prints REVERSES (NaN arithmetic), not BAD_INTERVAL. Constant `lo > hi` is refused. Inf ranges: claimed `[0, inf]` → CHAIN BORROWS (gap 1), not a silent HOLDS.

Expected: non-finite endpoints stop the run, same as reversed ranges. Got: HOLDS.

**B-CHAIN** (F2/F4 residual). Every money / UNIT_AMBIGUOUS / UNIT_UNMAPPED full run at the head still prints `CHAIN HOLDS`. Overall is gated. GPT asked whether a money flag should stop the verdict as BAD_INTERVAL stops the run. F4 stops ledger and overall only.

**B-MAP** (F4/F5 residual). `unit_map` values are never inspected. `{"COP": "Colombian peso"}` → overall HOLDS (the answer names money; peso is in MONEY_TOKENS). `{"BTC": "energy"}` and `{"XOF": "count"}` → HOLDS. GBP/AED cannot be mapped away (has_money runs first). Unlisted currencies without a map are UNIT_UNMAPPED (no HOLDS): BGN, XOF, BTC, kUSD, usdgal, ฿, ₿, CUP. `cup` (volume) HOLDS, as designed. Compound `COP/h` is UNIT_UNMAPPED not UNIT_AMBIGUOUS: ambiguity is checked on the whole parse token, not pieces; has_money does split pieces, unit_status for COP does not.

**not a HOLDS leak:** mixed `haul=GBP` with measurand MJ → UNIT_MISMATCH; claim USD vs MJ → UNIT_MISMATCH. Tiny positive claim 1e-12 still HOLDS (gate is `lo <= 0` only). `-0.0` → NOT_A_GAIN_CLAIM.

## M5 · F8 and F9
F8: AGREE. Independent interval arithmetic is a valid enclosure; `saved - saved + claim` with saved `[100, 110]` prints UNRESOLVED + INTERVAL_DEPENDENCY; the exact net is the claim (90) minus costs (5) = 85, FALLS_SHORT. Do not promote the wide enclosure to a definite HOLDS. Do not silently replace it with exact cancellation. The flag is the tell. Dependency tracking is a new tool (README O6), not this fix.

F9: AGREE. Received criterion, window, collapse, label text sit in `cases/gemini_lbt_20261218_received_sidecar.json`, produced by `ground_record.lbt_received`; `early_policy` VOID; `side_authority` caller; test asserts byte equality with the generated sidecar. Putting those fields on the GTR wire would change the COBOL record GPT asked not to change. Keep generating the sidecar with the conversion so it cannot drift from a hand file.

## M6 · per fix and #979
F1 FIXED for ordered `lo > hi` (claimed `[100, -30]`, demonstrated `[65, 35]`, `[90, 40]` with void demo, `[-1, -4]`, `[1, 2]/[0, -1]` all BAD_INTERVAL at the head). NOT_FIXED for non-finite endpoints: B-NaN still HOLDS.
F2 FIXED as a flag on listed money and currency signs (GBP, AED, USD/gal, CHF, yuan, ₩, R$, €/kWh, peso, sterling, cent). NOT_FIXED if the claim is "no HOLDS on a money case": B-CHAIN remains. Unlisted/glued tokens (kUSD, usdgal, GBPgal^-1) miss MONEY_* and take UNIT_UNMAPPED, which still blocks overall HOLDS.
F3 FIXED in the full run (0, −2, [0, 5], [−3, 5], −0.0 → NOT_A_GAIN_CLAIM).
F4 FIXED for ledger and overall on the GPT witnesses (GBP, AED, USD/gal, XOF). NOT_FIXED for B-CHAIN and B-MAP.
F5 FIXED for bare COP / pound / ton / cal (UNIT_AMBIGUOUS, case-insensitive). Compound COP/h does not ask (UNIT_UNMAPPED). unit_map answers as specified, including a money-word answer (B-MAP).
F6 FIXED: `outcomes(0,0)` is NOT_A_GAIN_CLAIM at the head.
F7 FIXED: haul in kJ or dimensionless → overall UNIT_MISMATCH, not summed into MJ.
F8 FIXED as designed (flag + enclosure).
F9 FIXED (sidecar, no wire-format change).
F10 FIXED as a case-file edit: dpf `nh3_energy` hi 36.6 tag PROPOSED, basis names the IFA mean; `pgm_per_truck` hi 17.5; anti-idling `N_restart_no_nox_penalty.contradicted.tag` DERIVED. Verdicts of those cases NOT_CHECKED beyond the author tests.

**#979 REVIEW_FAIL** at 29b8a6a31f7b6a28ce8a2055337f7331ae354f1e.
Do not merge. The specified Gemini/GPT default-path fixes mostly hold; a money case still prints CHAIN HOLDS, a NaN range still prints OVERALL HOLDS, and unit_map can launder unlisted money into HOLDS.

PROPOSED guards (R8: not applied):

```python
import math

def require_finite_interval(lo, hi, where):
    if not (math.isfinite(lo) and math.isfinite(hi)):
        raise AuditError("BAD_INTERVAL: %s not finite [%s, %s]" % (where, lo, hi))
    if lo > hi:
        raise AuditError("BAD_INTERVAL: %s lo > hi" % where)

# in node_gap, before width math; same in _constant
require_finite_interval(a, b, "node %s %s claimed" % (nid, var))
# if demonstrated is a pair: require_finite_interval(c, d, ...)

# unit_map: money in the answer cannot grant a physical verdict
for tok, words in unit_map.items():
    if has_money(parse_unit(words)) or any(p in MONEY_TOKENS for p in re.split(r"[^0-9a-z]+", words.lower()) if p):
        # treat as NOT_PHYSICAL, same as mapping GBP away
        pass

# chain line when ledger is gated: print CHAIN still, but not the word HOLDS
# e.g. "CHAIN (not scored: unit gate)  terminal gap …"
```

## S4 · DERIVED triage
id · F2 HOLDS · side A GPT (NOTE-1 N3/N6): money flagged, ledger/chain/overall HOLDS at f1c4a2a2 · side B F4 at 29b8a6a3: ledger/overall NOT_PHYSICAL, chain HOLDS
T1 PASSED (same word HOLDS) · T2 PASSED (same three report lines) · T3 PASSED (same base_case) · T4 PASSED (full run)
residue: whether CHAIN HOLDS on a gated unit is a remaining defect or an intended diagnostic. OPEN. Grok: remaining defect (a money case still contains HOLDS). F4 README: intended. T5 both kept.

id · B-NaN · side A F1 (refuse lo>hi) · side B Grok (NaN is not lo>hi, still HOLDS)
T1 DISSOLVED: "reversed" vs "non-finite" are different interval defects · T2 PASSED (both are node scope) · residue: F1's named inputs are closed; non-finite is a new HOLDS. OPEN.

id · B-MAP · side A F5 (unit_map answers COP) · side B Grok (`{"COP": "Colombian peso"}` HOLDS)
T1 DISSOLVED: coefficient vs peso · T2 PASSED · residue: map values are unchecked for money. OPEN.

id · F8 enclosure vs exact · GPT S1 vs tool: T2 correlated vs independent bounds. DISSOLVED as in GPT S4. Grok agrees: keep enclosure + flag.

## not checked
Original S2 outside sources (anti-idling, DPF/DEF). Original S3 own fix. Original S5 C1-C11 and AI_PULLS label-only trial. cobc. Gemini.md on PR 979. Exhaustive ISO 4217. Whether JSON `null` in a range is also HOLDS.
