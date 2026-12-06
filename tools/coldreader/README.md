# coldreader: order checker, evidence store, fixtures (prototype)

runner: Claude (claude-opus-5-5, configured) · commit: this PR · date: 2026-12-06 ·
read depth: Kimi's cold-reader package reports 00, 01, 02, 03, 10, 12, 13 in full; 04-09,
11, 14 not read · not checked: by another family (pending) · supersedes: nothing

Status: PROPOSED. Passes its own tests (50) and a pilot on filed material within tested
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

## ledger.py: the redo / correction-cost ledger (added 2026-12-06)

Owner, by voice 2026-12-06: tokens wasted on redos, and "it really does come down to data
hygiene", then: build the general tools AIs need and test them across models.

`ledger.py` logs one line per redo, correction or rerun: cause (closed set), who caught it,
who bore the cost, where it is recorded, and four costs (tokens, minutes, calls, reruns),
each MEASURED, REPORTED, MODELED or UNKNOWN. No unit is converted into another; a cost not
logged stays UNKNOWN; 0 counts only as a measurement.

`ledger_2026-12-05_06.jsonl` seeds it with 60 events taken from filed records of the last
two days (breaks.json, claims CARD, coldreader README, the case note and its corrections,
the returns). Counting rule: one per ledger line. All 240 cost cells are UNKNOWN: nobody
logged tokens, minutes or calls. Coverage gap: corrections the owner made in chat and never
filed are mostly missing (one is logged), so "caught by owner" is undercounted.

```text
by cause (60)   FORM_ONLY_CHECK 22 · ATTRIBUTION 7 · POINTER_WITHOUT_TARGET 6 ·
                CORPUS_DEFAULT 6 · COUNT_WITHOUT_RULE 6 · ACCESS 4 · DROPPED_SLOT 4 ·
                SETUP 3 · OTHER 2
```

Read flat: in this record, the largest class came from Claude's own checkers testing a
value's form, not from corpus sources. The corpus class (DROPPED_SLOT + CORPUS_DEFAULT = 10)
is what the money work dug for; the digging itself is logged as 4 events, so its weight in
time is not visible here, and its cost is UNKNOWN.

## WO-X3, first two of four runners (Indus, GPT; 2026-12-06, at 9153f67)

Both sealed before reading the other. Both found the same two broken locators in Claude's
seed (L048: wrong filename, date taken from the RETURN line; L053: the DS 140 403 was in
Claude's workspace, recorded in commit d6dc971, not in k8/README.md). Corrected by appended
lines L063, L064 (`corrects`); the originals stay.

What each could measure about its own cost:

```text
           tokens    minutes                 calls                          reruns
Indus      UNKNOWN   1.3 MEASURED (lower     13 MEASURED (shell calls)      0 MEASURED
                     bound, from `date`)
GPT        UNKNOWN   UNKNOWN (no timer       8 REPORTED (top-level tool     1 REPORTED
                     started at receipt)     orchestration)
Kimi       UNKNOWN   6.3 MODELED (two file-  20 REPORTED (own tool-call     2 REPORTED (re-clone
                     time readings)          trace, failed fetches incl.)   after wipe; tarball)
Grok       UNKNOWN   UNKNOWN                 UNKNOWN                        UNKNOWN
```

Neither could see its own token use. The two "calls" counts measure different things, so
the report's sum of 21 adds unlike units; schema 2 now separates `model_turns` from shell
or tool `calls`. Changes from these returns: negative costs are violations (GPT); a cost can
be split by bearer (`bearers`, Indus); `corrects` links a correction to the line it fixes.
Kimi (third return): all five locators held, one event's text miscounted its source
(L050: 33 failures for 5 failures + 28 errors) -> L066. New slots from Kimi: `physical`
for costs in their own units (a fuel errand, 4.0 L diesel), [low, high] for a bounded cost
not clocked, and a ref required on cross-repo locators in schema 2. Grok (fourth return): steps MATCH, NONE_FOUND; no cost visible to it in any unit. Across
four families, no runner could see its own token count; three could count calls or time,
each a different way. Grok reports 2 skipped tests in formula-audit where 1 was expected:
not explained, [NC].

## WO-K12, anchor records (Kimi, 2026-12-06)

Kimi proposed K12A0001: one anchor per piece of evidence (repo, path, commit, sha256 of the
target bytes, a quote of 25 words or fewer that must occur exactly once, read depth, runner /
addressee / relay / authenticated, supersedes), as JSON and as a 1,610-byte fixed record that
Python and COBOL read alike. PROPOSED, not adopted: an anchor rule for agents is the owner's
call (G9). Claude recomputed the hashes, offsets and fixed-record lengths from the package
bytes; all match (index row in `dispatch/returns/2026-12-06_INDEX.md`). Kimi's code was not
run here.

Two findings bear on these tools. A repeated quote under a valid hash points at the wrong
line (WO-GR7 lines 130 and 134): the same class as P-Q3, found separately. And an anchor
saves lookups only when it arrives with the claim; finding the anchor costs what it saves
(Kimi step 7, two returns, counting rule stated there; tokens UNKNOWN).

## chain.py: run records, quote cache, replay, dependency profile (added 2026-12-06)

The parts of Kimi's instruments 1 and 8 (reports 03 and 10) that `evidence.py` did not cover.
The owner asked for it, by voice 2026-12-06: build the tools while driving.

```text
run        EXECUTED | EXECUTION_UNKNOWN (tests never ran, or exit not recorded)       P-W1
quote      QUOTE_VERIFIED | QUOTE_NOT_FOUND | QUOTE_AMBIGUOUS | QUOTE_CACHE_ONLY        P-F1
transform  COMPUTATIONALLY_REPRODUCED | RERUN_MISMATCH | DESCRIBED_ONLY |               T-R1, E-T1
           TRANSFORMATION_INCOMPLETE | UNKNOWN_OP (replay uses a fixed byte-op registry;
           a command named in a record is never run)
pair       SAME_CODE_RERUN | COMPUTATIONAL_REPRODUCTION | INDEPENDENT_IMPLEMENTATION |      D-E1, D-I1,
           NEW_DATA_REPLICATION | DIFFERENT_DATA_AND_CODE | INDEPENDENCE_UNRESOLVED       D-L1, D-N1, D-U1
claim      SOURCE_VALID / CLAIM_SUPPORT_NOT_CHECKED: support stays a reader's job        E-C2
```

Fixtures: 38 (counting rule: one per entry); 35 IMPLEMENTED, 3 NOT_IMPLEMENTED with reasons
(E-C1 entailment needs a reader, E-O1 no OCR, H-1 no harness). Tests: 61 OK. Not established:
that recorded dependencies that differ fail independently (WO-X7 showed four encodings on one
file agreeing; Knight and Leveson [NC]).
