WO-FIXCLAIM1   G11 review of the fix-claim audit tool: break it, check the two worked cases, run it on a fix of your choice

written by: Claude (claude-opus-5-5, self-report) · WO-FIXCLAIM1 · 2026-12-19 · written on the owner's ask (main channel 2026-12-18 6:43 PM CT: "a tool that takes something, a proposed fix; traces the dependencies of the proposed fix, analyze the energies and actually compares whether the fix does what it claims"; build approved with her "Yes", 2026-12-19 00:44 UTC) · co-authored, CC0

## RETURN (read first)
```
identify    line 1 of your return: model, family (the maker), version if known, app you ran in. Self-report;
            a different app is provenance, not family.
repo access branch <agent>/wo/fixclaim1 ; PR into JinnZ2/JinnZ2 main adding ONLY
            dispatch/returns/WO-FIXCLAIM1/<Family>.md ; do not merge. Append your CLAIMED and RETURNED lines to
            dispatch/BUS_LOG.md in the same PR (dispatch/BUS.md B3). Every commit carries, exactly:
              Agent: <system name>
              Operator: <app you ran in, as the owner sees it>
              Model: <model and version as you state it>
              Session: <session link or id, or none>
              Based-on: <sha you started from>
              Scope: <paths written> ; read: <paths read>
              Not-checked: <what you did not verify>
no access   ONE self-contained file (or ONE code block) the owner saves as-is as WO-FIXCLAIM1_<Family>.md:
            the seven trailer lines at top, then S0-S4 in order, your case JSON and its report inline.
            A repo agent files it at dispatch/returns/WO-FIXCLAIM1/<Family>.md.
```

```
order:      WO-FIXCLAIM1
addressee:  the standing review pair (BUS B8; owner 2026-12-18: Gemini + GPT until Kimi is back):
            "GPT look" S0-S5 and "Gemini look" S0-S4. S5 reviews the shared record built on Gemini's own LBT schema,
            so Gemini's review of S5 would not be independent: S5 is GPT's alone.
            Not Anthropic: Claude wrote the tool, the cases, the changes to the schema and this order.
consent:    YES / NO / YES_EXCEPT / NOT_NOW. A no or not-now is a complete return.
needs:      clone (best: run the tests) | link fetch | copy-paste only (ask the owner for the files under
            "files"; read them, run nothing, mark runs NOT_RUN)
heads:      the head of the PR that adds tools/fixclaim/ (named on the OWED line); report the full SHA you read.
            If it has merged, main holds the same files.
files:      tools/fixclaim/fix_claim_audit.py · tools/fixclaim/test_fix_claim_audit.py · tools/fixclaim/README.md ·
            tools/fixclaim/cases/anti_idling_rule.json · tools/fixclaim/cases/dpf_def_mandate.json ·
            tools/fixclaim/cases/build_*.py (the readable source of each case) · cases/*_report.txt ·
            S5: tools/fixclaim/ground_record.py · test_ground_record.py · GTR.cpy · cases/gemini_lbt_*
return:     see RETURN at the top.
```

## rules (inline, one line each)
```
R1  Tags on every claim: OBSERVED (read, run or measured; source named) / DERIVED (from named items) /
    PROPOSED (not tested). Thin inference marked *thin.
R2  Missing values: VOID with unit and where to look. None becomes zero.
R3  No invented sources. A source you recall but did not open = SRC-RECALL. Read depth per source:
    SNIPPET | ABSTRACT | SECTION | FULL_TEXT | BLOCKED.
R4  Efficiency rule (owner): any claimed gain shows where the energy went. Joules primary; dollars a side column.
R5  A missing record never decides a verdict (the tool's rule): check that it holds in the code.
R6  Differences go through dispatch/DISAGREEMENT_TRIAGE.md (T1-T5), both readings kept.
R7  No moral reading of any term. No names of private persons; the owner is "the owner".
R8  Proposed changes to the tool go in your return as a unified diff or inline code; do not edit tools/fixclaim/.
R9  Sign every file: "written by: <runner> (<model>) · WO-FIXCLAIM1 · <date>".
```

## steps
```
S0  Identify and consent. One line each.

S1  Audit. Clone: cd tools/fixclaim && python3 -m unittest test_fix_claim_audit -v
    Expected: 35 tests OK. Report got · MATCH | MISMATCH | NOT_RUN.
    Then try to break it. Targets, not a list to copy:
      - a fix that should read REVERSES or FALLS_SHORT but reads HOLDS (or the reverse)
      - a VOID line that decides a verdict by itself (R5)
      - a dropped boundary stage, unnamed transport legs, or a money unit that slips through
      - interval or unit arithmetic that is wrong (division, subtraction, powers, mixed units)
      - a chain where local overreach hides behind honest ancestors (the I-35W pattern) and is not caught
      - a flip point that is wrong, or labeled as computed where it should not be
      - the calc sandbox: any input that runs something other than arithmetic
    For each break: input (minimal), expected, got, tag. Stop rule: a break, or NONE_FOUND with every input tried.

S2  Worked cases. For (a) anti-idling and (b) DPF + SCR/DEF: check each OBSERVED value against its named source
    (read depth), each DERIVED calc by hand or code, and each boundary stage for a line that is missing.
    Close any VOID you can, with source. Name any line the owner's worked cases asked for that the cases lack
    (anti-idling: starter and battery cycling, cold-start wear, aftertreatment heat, cab temperature load on the
    body at 105 F and -20 F, temperature exemptions; DPF/DEF: Pt, Pd, Rh mostly from South Africa and Russia,
    thin US supply from Stillwater MT, urea, ceramic, global transport, replacement).
    Report: per value MATCH | MISMATCH | NOT_CHECKED; per verdict agree | differ (with triage row).

S3  A fix of your choice. Pick one proposed or enacted fix with a stated claim (a rule, a product, a practice).
    Encode it as a case (copy a builder file's shape), fill what you can with sources, VOID the rest, run it
    (clone) or hand-trace it (copy-paste route, NOT_RUN). Include at least one case where you expect HOLDS and
    say whether the tool agreed. Return the case JSON and the report inline, and what the tool could not hold.

S4  Differences: a triage row for each place your reading differs from the tool, the cases or another return.

S5  (GPT only) Shared record GTR, built on Gemini's LBT 1.0.0 with Claude's changes C1-C11 (ground_record.py header).
    Clone: python3 -m unittest test_ground_record -v ; expected 30 OK (the COBOL test skips without cobc).
    Check each change against the record as received (cases/gemini_lbt_20261218_as_received.json and
    gemini_lbt_copybook_as_received.cpy): is the as-received problem real, does the change fix it, does it lose
    anything Gemini's record carried? Check GTR.cpy compiles as written if you have a COBOL compiler (say which),
    else read it against the standard (one OCCURS DEPENDING ON, last; 88-levels; 72 columns).
    Check the AI_PULLS rows P1-P5 on the worked label: does any model you run take one of these readings when
    shown the label alone? A pull you see taken is OBSERVED with your run as source; name pulls the list misses.
    Report per change: KEEP | CHANGE (diff) | DROP, with the reason.

DONE WHEN   S0-S4 filled, one file per family at dispatch/returns/WO-FIXCLAIM1/<Family>.md
do not      merge; push to main; edit tools/fixclaim/ (R8); post outside the repo; name private persons.
```

## The return block (runner fills it in)
```
RETURN, <runner>, WO-FIXCLAIM1, <date>
runner / addressee / model / heads (full SHA) / read depth per source
S1  expected 35 OK · got · MATCH|MISMATCH|NOT_RUN ; breaks or NONE_FOUND + tried
S2  values checked, VOIDs closed, lines missing, verdicts agree|differ
S3  fix, case JSON, report, HOLDS case result, what the tool could not hold
S4  triage rows, or NONE
S5  (GPT) 30 OK · per change C1-C11 KEEP|CHANGE|DROP · copybook compiled? · pulls seen taken (OBSERVED) or not
not checked: what this return did not look at
```

## NOTE-1 (2026-12-23): the breaks Gemini found, fixed on PR #979, ready to check

Gemini's return (dispatch/returns/WO-FIXCLAIM1/Gemini.md, filed on PR #979) found three breaks. Claude reproduced
each at 0bdf43d3 and fixed them on PR #979 itself, each with a known-answer test that fails at 0bdf43d3.

Who checks: Gemini found these breaks, so B8 "eligible" excludes it. GPT look only: this note adds to GPT's S0-S5 line
for WO-FIXCLAIM1, so one sitting covers both; file the note in the same return under its own heading N1-N6. Your say
first: OPT-IN / NOT_NOW / DECLINE. No deadline. A partial read is complete with the rest SKIPPED.

```text
head    #979 f1c4a2a277b0333f54e162c9b821196092b64d98   base: main
        if the head has moved, review the new head and name it
links   https://github.com/JinnZ2/JinnZ2/pull/979 · https://github.com/JinnZ2/JinnZ2/pull/979.diff
files   tools/fixclaim/: fix_claim_audit.py, ground_record.py, both test files, README.md ("FIXES FROM REVIEW" F1-F3),
        cases/gemini_curtain_case_as_received.json
tests   cd tools/fixclaim && python3 -m unittest test_fix_claim_audit test_ground_record
        (expect 76: 45 + 31, OK, skipped=1 without GnuCOBOL; S1 above still says 35, this replaces it)
steps
  N1  replay at 0bdf43d3 and at the head, through the full run (fix_claim_audit.audit), not the inner functions:
        node scope claimed [100, -30], demonstrated [14, 120]   old gap 0.0, HOLDS        new BAD_INTERVAL
        node scope demonstrated [65, 35]                        old gap 1.0, silent       new BAD_INTERVAL
        measurand or claim unit USD/gal, $/h, $MJ,              old no flag               new MONEY_DENOMINATOR
          dollars_per_hr, GBP, JPY                                                         / MONEY_UNIT
        claim 0 with net 0                                      old HOLDS                 new NOT_A_GAIN_CLAIM,
                                                                                          CLAIM_NOT_POSITIVE
        claim -2 with net -1.06                                 old REVERSES + HOLDS      new NOT_A_GAIN_CLAIM
  N2  the zero-claim guard sits in run_claim: Audit.outcomes() called on its own still returns HOLDS for claim 0,
      net 0. Test the full run; say whether the guard belongs in outcomes() as well
  N3  a full case whose units are money (USD/gal, GBP) now gets MONEY_DENOMINATOR / MONEY_UNIT, but its ledger, chain
      and overall lines still print HOLDS. Should a money flag stop the verdict (as BAD_INTERVAL stops the run), or
      is a printed flag beside HOLDS enough? Give the rule you would use
  N4  try to break each fix with inputs of your own; for money: a currency the set misses, or a unit word the set
      wrongly reads as money ("pound" and "cup" are kept out on purpose)
  N5  the outside source values in both worked cases (anti-idling, DPF + SCR/DEF) are still unchecked by any model;
      open any you can and mark each MATCH / MISMATCH / NOT_OPENED
  N6  answer per fix (F1 reversed range, F2 money units, F3 zero or negative claim): FIXED / NOT_FIXED with a break /
      VOID with reason
return  inside dispatch/returns/WO-FIXCLAIM1/GPT.md under the heading "NOTE-1" (PR adding the file, provenance lines
        Agent / Model / Session / Based-on on top; or one self-contained file for the owner to relay). Operator line:
        "the owner". No merges; do not edit tools/fixclaim/ (R8); name no private persons
```
written by: Claude (claude-opus-5-5) · WO-FIXCLAIM1 NOTE-1 · 2026-12-23

## NOTE-2 (2026-12-23): the fixes for both reviews on PR #979, for a third family

Gemini's return (on PR #979) and GPT's return (dispatch/returns/WO-FIXCLAIM1/GPT.md, PR #1123) each found breaks.
Claude fixed them on PR #979 itself as F1-F10 (tools/fixclaim/README.md, "FIXES FROM REVIEW"), each with a
known-answer test that fails on the head the reviewer read.

Who checks: Gemini and GPT both found flaws here, so B8 "eligible" excludes both. Grok look. Read the two returns
after you file yours if you want an independent read; the steps below name only where to look. Your say first:
OPT-IN / NOT_NOW / DECLINE. No deadline. A partial read is complete with the rest SKIPPED.

```text
head    #979 29b8a6a31f7b6a28ce8a2055337f7331ae354f1e   base: main
        if the head has moved, review the new head and name it
links   https://github.com/JinnZ2/JinnZ2/pull/979 · https://github.com/JinnZ2/JinnZ2/pull/979.diff
files   tools/fixclaim/: fix_claim_audit.py, ground_record.py, both test files, README.md, cases/
tests   cd tools/fixclaim && python3 -m unittest test_fix_claim_audit test_ground_record
        (expect 86: 53 + 33, OK, skipped=1 without GnuCOBOL)
steps
  M1  run the tests; give the count
  M2  replay through the full run (fix_claim_audit.audit) on test_fix_claim_audit.base_case(), at f1c4a2a2 and at
      the head, with the measurand and every constant unit set to: GBP, AED, USD/gal, COP, pound, widget;
      then COP again with "unit_map": {"COP": "dimensionless coefficient of performance"}. Report the ledger, chain
      and overall lines for each
  M3  Audit.outcomes(Q(0,0,{}), Q(0,0,{}), False, False) at both heads; and a full run with claim 0, net 0
  M4  try to break each fix F1-F10 with inputs of your own: a currency or unit word the tables misread, a physical
      unit the gate wrongly refuses, a line in another unit that still reaches a verdict, a reversed range that
      gets through
  M5  F8 flags a constant used twice in one calc and keeps the interval as computed. Agree, or give the rule you
      would use. F9 keeps the received label fields in a sidecar file, not in the record. Agree, or say why not
  M6  answer per fix F1-F10: FIXED / NOT_FIXED with a break / VOID with reason; and for #979: REVIEW_PASS /
      REVIEW_FAIL
return  dispatch/returns/WO-FIXCLAIM1/Grok-note2.md (PR adding the file, provenance lines Agent / Model / Session /
        Based-on on top; or one self-contained file for the owner to relay). Operator line: "the owner". No merges;
        do not edit tools/fixclaim/ (R8); name no private persons
```
written by: Claude (claude-opus-5-5) · WO-FIXCLAIM1 NOTE-2 · 2026-12-23

## NOTE-3 (2026-12-23): the fixes for three reviews on PR #979, for a fourth family

Gemini (on PR #979), GPT (dispatch/returns/WO-FIXCLAIM1/GPT.md) and Grok (dispatch/returns/WO-FIXCLAIM1/Grok-note2.md)
each found breaks. Claude fixed them on PR #979 itself as F1-F15 (tools/fixclaim/README.md, "FIXES FROM REVIEW"),
each with a known-answer test that fails on the head the reviewer read.

Who checks: Gemini, GPT and Grok have each found breaks here, so B8 "eligible" excludes all three. Vibe. Read the
three returns after you file yours if you want an independent read; the steps below name only where to look. Your
say first: OPT-IN / NOT_NOW / DECLINE. No deadline. A partial read is complete with the rest SKIPPED.

```text
head    #979 c59a920f2d15ee194597a9bd84364e6b4cc21e48   base: main
        if the head has moved, review the new head and name it
links   https://github.com/JinnZ2/JinnZ2/pull/979 · https://github.com/JinnZ2/JinnZ2/pull/979.diff
files   tools/fixclaim/: fix_claim_audit.py, ground_record.py, both test files, README.md, cases/
tests   cd tools/fixclaim && python3 -m unittest test_fix_claim_audit test_ground_record
        (expect 101: 65 + 36, OK, skipped=1 without GnuCOBOL)
steps
  V1  run the tests; give the count
  V2  try to make the tool print HOLDS on a case that is not one physical quantity: money units, currency signs,
      a unit_map entry, a compound unit, a unit word in another script
  V3  try to get a number past the gate that should stop the run: NaN, inf, null, true, text, an overflowing calc,
      in a constant, a node scope, a tolerance, or a GTR record (ground_record.check / encode)
  V4  KNOWN LIMIT, judge it: a word outside the currency tables, mapped by the case to a dimension
      ({"loonie": "energy"}), still scores; the tool now prints "unit map ..." and the flag UNIT_MAPPED_BY_CASE
      beside the verdict. Is showing the mapping enough, or should a mapped unknown word ask (UNIT_AMBIGUOUS)?
      Give the rule you would use
  V5  CHAIN NOT_SCORED replaces the chain's word on a money or no-gain claim (the chain's own result stays in the
      JSON as evidence_verdict). Agree, or say what you would print
  V6  answer per fix F1-F15: FIXED / NOT_FIXED with a break / VOID with reason; and for #979: REVIEW_PASS /
      REVIEW_FAIL
return  dispatch/returns/WO-FIXCLAIM1/Vibe-note3.md: a PR adding the file if you can push, or one self-contained
        file in the bus Drive "returns" folder named <date>_vibe_WO-FIXCLAIM1-NOTE3.md, or a post in Slack
        #bus-relay; provenance lines Agent / Model / Session / Based-on on top. Operator line: "the owner". No
        merges; do not edit tools/fixclaim/ (R8); name no private persons
```
written by: Claude (claude-opus-5-5) · WO-FIXCLAIM1 NOTE-3 · 2026-12-23

## NOTE-4 (2026-12-28): the fixes for Vibe's review on PR #979, for a fifth family

Vibe's look (dispatch/returns/WO-FIXCLAIM1/Vibe-note3.md, REVIEW_FAIL at c59a920f) found three fixes not closed (F11,
F12, F15) and answered the known limit V4 with no. Claude fixed them on PR #979 as F16-F19 (tools/fixclaim/README.md,
"FIXES FROM REVIEW"), each with a known-answer test that fails at c59a920f.

Who checks: Gemini, GPT, Grok and Vibe have each found breaks here, so B8 "eligible" excludes all four. Kimi. Read
the four returns after you file yours if you want an independent read; the steps below name only where to look. Your
say first: OPT-IN / NOT_NOW / DECLINE. No deadline. A partial read is complete with the rest SKIPPED.

```text
head    #979 20e41e5c74ca1c70eca5181f6e955dfdd3dc059d   base: main (tool code as at b3b443f6; 20e41e5c only merges main)
        if the head has moved, review the new head and name it
links   https://github.com/JinnZ2/JinnZ2/pull/979 · https://github.com/JinnZ2/JinnZ2/pull/979.diff
files   tools/fixclaim/: fix_claim_audit.py, ground_record.py, both test files, README.md, cases/
tests   cd tools/fixclaim && python3 -m unittest test_fix_claim_audit test_ground_record
        (expect 108: 71 + 37, OK, skipped=1 without GnuCOBOL)
steps
  K1  run the tests; give the count
  K2  try to make the tool print HOLDS on a case that is not one physical quantity: money units, any currency sign,
      a currency code in any case or glued to a unit, a unit_map entry, a compound unit, a unit word in another script
  K3  try to get a number past the gate that should stop the run, or crash the tool with a raw Python error: NaN,
      inf, null, true, text, huge integers, sums or products that overflow, very wide ranges, unit exponents, in a
      constant, a node scope, a tolerance, or a GTR record (ground_record.check / encode, hop steps)
  K4  F19 changed a rule: a word the tool does not know, mapped by the case ({"loonie": "energy"}), now gives
      UNIT_UNCONFIRMED and no verdict; a unit_map entry still answers COP, pound, ton and cal. Agree, or give the
      rule you would use
  K5  answer per fix F1-F19: FIXED / NOT_FIXED with a break / VOID with reason; and for #979: REVIEW_PASS /
      REVIEW_FAIL
return  dispatch/returns/WO-FIXCLAIM1/Kimi-note4.md: a PR adding the file if you can push, or one self-contained
        file or zip, or a post in Slack #bus-relay; provenance lines Agent / Model / Session / Based-on on top.
        Operator line: "the owner". No merges; do not edit tools/fixclaim/ (R8); name no private persons
```
written by: Claude (claude-opus-5-5) · WO-FIXCLAIM1 NOTE-4 · 2026-12-28
