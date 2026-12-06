# coldreader: order checker, evidence store, fixtures (prototype)

runner: Claude (claude-opus-5-5, configured) · commit: this PR · date: 2026-12-06 ·
read depth: Kimi's cold-reader package reports 00, 01, 02, 03, 10, 12, 13 in full; 04-09,
11, 14 not read · not checked: by another family (pending) · supersedes: nothing

Status: PROPOSED. Passes its own tests (35) and a pilot on filed material within tested
scope. **Not established:** that a text that conforms is readable cold (that needs a reader
task); that any held object is what its record says (identity is counted, never
authenticated); that agreement between families makes a claim true.

Three options from Kimi's package (2026-12-06), tried together:

```text
A  order_check.py   M0 conformance: orders, returns, verbatim quotes, six-field headers,
                    supersession cycles (dispatch/WORK_ORDER_FORMAT.md)
B  evidence.py      M1 kernel: objects/<sha256> written once + events.jsonl appended;
                    verdicts in three layers never merged: bytes, source, routes
C  fixtures.json    31 fixtures (26 at first commit) from packages 02, 03, 10 and the breaks already logged
                    (formula-audit B17, explorative-math GR12/K10/GR13); 25 IMPLEMENTED,
                    6 NOT_IMPLEMENTED with the reason (claim support needs a reader; no
                    OCR, run records or quote cache yet)
```

## Pilot on filed material (`pilot.py`; inputs in `pilot_inputs/`)

Run 1 (`pilot_output_run1.txt`) found three defects in the tools and two in Claude's orders:

```text
tool    Kimi's WO-K10 return wrote "heads" and "not checked" as headings  -> false FIELD_MISSING
tool    "it should PASS" not read as an expected result                    -> false STEP_EXPECTATION
tool    PP 820 extract read SELF_SUPPLIED though derived from an acquired PDF -> wrong source verdict
input   Claude's K10 extract stopped at "not checked" and cut its contents -> fixed, rerun
orders  WO-GR13 step 5, WO-K10 step 4 ("find one new way"): no stop rule  -> TRUE: Claude's
format  the return block had no "runner:" line, so GPT's WO-GR13 return could not separate
        runner from addressee                                             -> format amended
```

Run 2 (`pilot_output_run2.txt`) after the fixes:

```text
DS 140 xlsx            BYTE_PASS · RETRIEVED_BY_2_FAMILIES (MOONSHOT, OPENAI)
PP 820 pages           BYTE_PASS · DERIVED_FROM_ACQUIRED (full PDF: MIRROR_SOURCE, ORIGINAL_MISSING here)
explorative-math C1    route 1 SARVAM: ELIGIBLE_AND_COUNTED (self-reported, not authenticated)
                       route 2 XAI: INVALID_RETURN (not held)  -- agrees with claims/check.py
orders                 the two missing stop rules remain: they are Claude's, kept as found
```

## Run

```sh
python3 -m unittest discover -s tools/coldreader
python3 tools/coldreader/pilot.py
python3 tools/coldreader/order_check.py order FILE     # exit 0 conforms, 1 violation
```

## Checked by Indus, WO-I18 (2026-12-06, at c5c6075)

29 tests, pilot byte-identical, and 21 of 21 implemented fixtures turned red under a mutation
of the rule each pins. Found: numbered step lines ("1:") escaped every step check, so a
`got 0` passed; a short head passed beside a full SHA elsewhere in the field; "Model name:"
read as a missing field. All three fixed, pinned (P-N1, P-H2, P-SY). Also found: the
mutation run first showed 20 of 21, because a stale `.pyc` from the previous mutation ran
instead of the edited source. Recorded as H-1 (NOT_IMPLEMENTED): any mutation harness runs
with `python -B` and a cleared `__pycache__`. Return: `dispatch/returns/2026-12-06_indus_WO-I18.txt`.

## Checked by Grok (WO-I18, at c5c6075) and Kimi (WO-K11, at 0a2929d)

Grok: 29 OK, pilot identical, 21/21 mutations red, NONE_FOUND. Kimi: 32 OK, pilot identical
(sha256 a589e83a...), Indus's three cases MATCH. Kimi found: a locator that itself repeats
(or leaves the quote twice after it) was accepted. Fixed (LOCATOR_AMBIGUOUS, QUOTE_AMBIGUOUS
after locator), pinned as P-Q3. 35 tests OK; pilot output unchanged.
