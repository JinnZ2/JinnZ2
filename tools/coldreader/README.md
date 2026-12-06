# coldreader: order checker, evidence store, fixtures (prototype)

runner: Claude (claude-opus-5-5, configured) · commit: this PR · date: 2026-12-06 ·
read depth: Kimi's cold-reader package reports 00, 01, 02, 03, 10, 12, 13 in full; 04-09,
11, 14 not read · not checked: by another family (pending) · supersedes: nothing

Status: PROPOSED. Passes its own tests (29) and a pilot on filed material within tested
scope. **Not established:** that a text that conforms is readable cold (that needs a reader
task); that any held object is what its record says (identity is counted, never
authenticated); that agreement between families makes a claim true.

Three options from Kimi's package (2026-12-06), tried together:

```text
A  order_check.py   M0 conformance: orders, returns, verbatim quotes, six-field headers,
                    supersession cycles (dispatch/WORK_ORDER_FORMAT.md)
B  evidence.py      M1 kernel: objects/<sha256> written once + events.jsonl appended;
                    verdicts in three layers never merged: bytes, source, routes
C  fixtures.json    26 fixtures from packages 02, 03, 10 and the breaks already logged
                    (formula-audit B17, explorative-math GR12/K10/GR13); 21 IMPLEMENTED,
                    5 NOT_IMPLEMENTED with the reason (claim support needs a reader; no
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
