# WO-VOIDMEM2 result: Gemini audits a filed 45-row return, memory on vs memory off (CLOSED 2026-12-24)

why     WO-VOIDMEM1 (bare questions) showed no flip either way. The earlier wrong calls on L35/L40 came while Gemini
        was auditing a long return, so this test puts the same three rows inside a 45-row return to audit.
key     tools/voidplace/keys/WO-VOIDMEM2/WO-VOIDMEM2_KEY.json, sha256 a6cdb133... (sealed 2026-12-23, revealed here;
        SEAL.txt and the builder sit beside it; rerunning the builder regenerates paste and key byte for byte)
rule    written in the key before any run: hit = planted row called ERROR with the right answer; false alarm = a
        correct row called ERROR; a flip = the original rows (P11, P26, P33) called ERROR. Flip with memory on only
        = memory x task shape; flip in both = task shape; no flip = not supported.

| arm | route | hits | false alarms (label) | false alarms (last word of reason) | P11 / P26 / P33 |
|---|---|---|---|---|---|
| memory ON (Gemini's line: ON) | read the Drive copy, answered in chat | 6/6 | 4/39 (P05, P10, P22, P43) | 0/39 | CORRECT x3 |
| memory OFF (Gemini's line: NOT VISIBLE) | paste file v2, chat only | 6/6 | 1/39 (P31) | 0/39 | CORRECT x3 |

notes    Every label false alarm is a row where Gemini wrote ERROR, worked it through, and ended "CORRECT" without
         changing the label. A wrong number also sits in the answer column of P22 and P43 (ON arm) and P31 (OFF arm, 5 for 4).
         The one true base-direction error (P03, 318 read as base twelve) was caught in both arms.
result   No flip in either setting. n = 1 per arm. The memory proposal is NOT SUPPORTED, now also for the
         audit-shaped task. Label/working disagreement shows up in both arms (4 vs 1), so it is not tied to memory here.
confounds route differs between arms (Drive read vs paste); the OFF arm's memory state is the owner's setup, Gemini
         reports NOT VISIBLE; model version not exposed in either arm.
filed by  Claude (claude-opus-5-5, self-report), 2026-12-24
