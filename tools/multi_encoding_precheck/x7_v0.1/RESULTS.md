# WO-X7 multi-encoding pre-check v0.1: results (closed 2026-12-06, 4 families)

Status: CLOSED. The key is published (`key_x7_v0.1.json`, sha256 70199fa5..., the same bytes
sealed in the private register before the items went public). Scored by Claude. **Not
established:** anything general from 8 items. Items X02, X04, X06 and X08 are CONSTRUCTED false
claims; do not cite them.

## Verdicts (counting rule: one per item)

```text
Indus  8/8 · GPT 7/8 + X06 CANNOT_TELL · Kimi 8/8 · Grok 8/8
answers bytes: Indus, GPT match their stated sha256 (direct files); Grok's relayed file differs
  from its stated hash; Kimi's answers JSON arrived later and matches its stated hash exactly
```

## Per encoding: false items caught (of 4) · false flags on true items (of 4)

```text
        Indus    GPT      Grok     Kimi
E1      3 · 0    3 · 0    3 · 0    2 · 0
E2      2 · 0    1 · 0    1 · 0    1 · 0
E3      3 · 0    3 · 0    3 · 0    3 · 0
E4      2 · 0    4 · 1    4 · 0    4 · 0
E5      2 · 0    4 · 0    4 · 0    2 · 0
E6      4 · 0    4 · 0    4 · 0    3 · 0
```

## Findings (each from a runner; Claude's reading PROPOSED)

1. **Shared substrate (Indus).** E1, E3, E4 and E6 read the same file on the DS 140 items. Their
   agreement is one check, not four. E6 "is the same source wearing a different name". Indus
   broke the dependence by re-reading the raw xlsx bytes. `residual_table.py` now flags this
   before a run (`x03_residual_output.txt`).
2. **A majority vote would have passed a false claim (Kimi).** On X04, E2, E5 and E6 read
   IN_LINE because all three take the arithmetic as sound: "3-2". One OUT_OF_LINE is the place to
   look. No vote.
3. **Dimensions cannot catch a factor of ten (GPT, Grok, Kimi).** Claude's key predicted that E2
   would catch X04. It was wrong: $/t and $/kg have the same dimensions. Indus marked E2 OUT on
   a numeric argument. That split was the cross-family signal that found the error in Claude's
   hypothesis.
4. **Quantifier drift is a restatement / baseline catch (Grok).** X06 against X07 was caught by
   E4, E5 and E6, never by E1 or E2.
5. **Honest non-runs (all four).** E3 on a universal or a scoped negative was marked
   NOT_APPLICABLE or NOT_RUN. No runner wrote code to "confirm" what cannot be computed.
6. **Spec gaps (Claude's).** Each encoding's pass condition was undefined: E6 split on X04
   (Kimi IN, the others OUT), and E4 split between "a quote says it" and "nothing contradicts
   it" (GPT flagged true X03). The verdict set had no value for a claim that says more than its
   source (X06 split).

## The test question

"Does the combined pass flag known errors that no single encoding flags alone?" Not shown. E6
caught all four false items for three runners, but finding 1 says E6 was the source itself. The
combined pass did show what single encodings miss: E2 misses factor errors, E1 and E2 miss
quantifier drift, E3 cannot run on negatives. And because a single OUT_OF_LINE line decides,
shared-assumption majorities cannot pass a false claim (finding 2).

## Kimi errata (relayed 2026-12-06 08:41)

Kimi reports that it rebuilt its answers JSON and that the rebuilt file hashes to the stated
b3abc087... "exactly". The file was "missing from every durable place", having lived only in
/tmp. The rebuilt file has not reached this repository: it is still MISSING here, and Kimi's
hash claim is [NC] until the bytes arrive. Kimi also corrects its own step-2 tally: "26 IN_LINE,
11 OUT_OF_LINE, 8 NOT_APPLICABLE, 3 NOT_RUN" should read 23 / 15 / 6 / 4 (48 cells), "composed
by eye instead of counted by rule". The original return line stays as filed; ledger L073. The
per-encoding row for Kimi above was built from its per-item summary, not from the tally, so it
is unaffected.

Resolved 2026-12-06 08:52: Kimi's answers JSON received (`returns/2026-12-06_kimi_WO-X7_answers.json`).
sha256 b3abc087... equals the hash stated in Kimi's original return [R]. Claude's recount of its
48 cells is 23 IN_LINE / 15 OUT_OF_LINE / 6 NOT_APPLICABLE / 4 NOT_RUN, which matches Kimi's
erratum [R]. Kimi's row above is now from its cells. Before, it came from its per-item summary.
