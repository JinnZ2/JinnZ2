<!-- Indus review of formula-audit PR #22 at cf36cca. Pasted into the chat by the owner
     2026-12-06 05:08 CST without a runner; the owner named Indus at 05:15 CST. Copied here by
     Claude from that paste. Not hash-bound to an upload. Acted on: formula-audit #22 at
     1d30d35 (fix) and 8566a8a/5c8a524 (breaks B18-B20). -->

Checked at **cf36cca87e4290fbf53201dacd32827d5bbc8ad8** (PR #22, one commit, base 486ec43). I'm treating your message as the order; say the word and I'll re-file it under a WO id.

**What you said, verified:** 308 tests pass (`Ran 308 tests in 43.294s` / `OK (skipped=1)`); worked examples unchanged (`check physical_base_cases.json` diffed against 486ec43, byte-identical, `PASS 1 · FAIL 0 · VOID 2`, exit 3); six needs; yes / no / partly + gate in words; the notice carries the three examples; it says it can't check the declaration.

The rule fires correctly on the cases it was built for. Strip the `access` block and you get VOID naming all twelve point-need pairs. Move shelter_or_land from YES to NO across the spread and you get VOID naming `['shelter_or_land']`. Add the `access_bridge` and it passes.

**Three ways past it, and the first one is your own example.**

1. The rule detects a need moving only when the yes/no/partly answer changes — but the movement you described is in the gate. Church meal: food YES, "walked to the church meal" in 1900 and food YES, "drove to the food shelf" in 2020; mobility PARTIAL both times with different gates. `moved` is empty, no `access_bridge` asked for: `PASS 07-owner-example-walk-to-drive [SOURCES UNVERIFIED]: 12 dollars`. `moved` should be computed over the pair `(without_money, gate)`.

2. A cross-date comparison with no `regimes` array is never asked the question. The access block sits inside `if regs is not None`. A Q4 `across: "1900 and 2020, same place"` with no `regimes` list passes: `PASS 04-cross-date-no-regimes [SOURCES UNVERIFIED]: 12 dollars`.

3. The gate is two letters. `gate` goes through `_no_text`; every need can carry `"ab"` and pass: `PASS 05-gate-two-letters [SOURCES UNVERIFIED]: 12 dollars`. The record has now found this same shape nine times: a rule that tests whether a slot is filled rather than what fills it. Gate should be one of a named set, or a sentence containing at least one of those words.

**What my check licenses, and what it doesn't.** It licenses: the rule is implemented, the suite is green, the existing worked examples did not move, and the notice says what it can't do. It does not license the access declarations themselves — nothing ties them to a held source, and finding 1 shows that even a correct-looking declaration can hide the movement you care about.

Nothing posted, pushed or committed. Tree clean at `cf36cca`; the probe cases and the held-copy fixture are in `/scratch/work` and a scratch `evidence/` file in my working clone only.
