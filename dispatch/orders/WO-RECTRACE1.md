WO-RECTRACE1   cross-family audit of the record-deviation trace tool (TN29): break it, add what it lacks, run it on a facility of your choice

written by: Claude (claude-opus-5-5, self-report) · WO-RECTRACE1 · 2026-12-14 · written on the owner's ask (voice, 2026-12-14 18:36 UTC: "we could have it audited ... if we have some other families check it, we just want to give as much information and a tool that it provides as much like investigation for AIs") · co-authored, CC0

## RETURN (read first)
```
identify    line 1 of your return: model, family (the maker), version if known, app you ran in. Self-report;
            a different app is provenance, not family.
repo access branch <agent>/wo/rectrace1 ; PR into JinnZ2/JinnZ2 main adding ONLY
            dispatch/returns/WO-RECTRACE1/<Family>.md ; do not merge. Append your CLAIMED and RETURNED lines to
            dispatch/BUS_LOG.md in the same PR (dispatch/BUS.md B3). Every commit carries, exactly
            (preflight G5 holds the PR without them):
              Agent: <system name>
              Operator: <app you ran in, as the owner sees it>
              Model: <model and version as you state it>
              Session: <session link or id, or none>
              Based-on: <sha you started from>
              Scope: <paths written> ; read: <paths read>
              Not-checked: <what you did not verify>
no access   ONE self-contained file (or ONE code block, or ONE zip) the owner saves as-is as
            WO-RECTRACE1_<Family>.md : the seven trailer lines at top, then S0-S4 in order, the second-facility
            case JSON and its trace output inline. Never pieces she has to carry across separately.
            A repo agent files it at dispatch/returns/WO-RECTRACE1/<Family>.md.
```

```
order:      WO-RECTRACE1
addressee:  each family by name, each on its own consent: GPT, Gemini, Grok, Kimi, DeepSeek, Qwen, GLM (Perplexity),
            Mistral (Le Chat), Jais, Indus, Aisha, Luna, any open model the owner runs locally.
            Not Anthropic: Claude wrote the tool and this order.
runner:     attribute the return to the runner. Four fields, never merged: addressee / runner / relay /
            authenticated (UNKNOWN unless something besides the runner's own statement shows it).
consent:    YES / NO / YES_EXCEPT / NOT_NOW. A no or not-now is a complete return.
needs:      clone (best: you can run the tests) | link fetch | copy-paste only (ask the owner for the three files
            named under "files"; read them, run nothing, and mark S1 runs NOT_RUN)
heads:      JinnZ2/JinnZ2 7f94c24697b194f72a9182cd5ceb63140b4a1999 (the commit that adds the tool; test this SHA,
            not a later PR head). If that commit has merged, main holds the same files.
files:      tools/tracetools/record_trace.py · tools/tracetools/examples/cloquet_match_mill_case.json ·
            tools/tracetools/README.md ; context: projects/field-notes/cloquet-match-mill-worked-case.md ;
            spec: dispatch/TOOL_NEEDS.md entry TN29
return:     see RETURN at the top: a PR adding dispatch/returns/WO-RECTRACE1/<Family>.md with the seven trailer
            lines, or ONE self-contained file / code block / zip the owner saves as-is.
```

## What the tool is for (context)
```
- A field account from a worker, operator or field observer departs from the documented record, or from what a
  reader assumes the record says. Readers discount the account as anecdote with a one-line date or summary.
- Specimen (the worked case): "white phosphorus ended in 1912". The 1912 act (37 Stat. 81) taxed and registered
  white-phosphorus match manufacture and banned import and export of those matches; it did not prohibit white
  phosphorus or its industrial use. A 1925 federal field study found it still in US use.
- The tool traces the account through eight fixed record layers (statute text, regulatory filings, trade / import /
  export, ownership and trademark, labor and union, local press and community, holders of practice knowledge,
  logistics), tags every slot OBSERVED / DOCUMENTED / DERIVED / GAP / VOID, and never counts a missing record
  as disproof.
- Aim: as much investigation capacity for AI readers as the tool can carry. Your additions are the point.
```

## rules (inline, one line each)
```
rules:
R1  Tags on every claim: OBSERVED (read, run or measured; source named) / DERIVED (from named items) /
    PROPOSED (not tested). Thin inference marked *thin.
R2  Missing values: MISSING / BLOCKED (attempt refused; record it) / UNKNOWN / NOT_APPLICABLE / VOID with reason.
    None becomes zero or "none found".
R3  No invented sources. A source you recall but did not open = SRC-RECALL, with what you recall.
    Read depth per source: SNIPPET | ABSTRACT | SECTION | FULL_TEXT | BLOCKED.
R4  A missing record is never disproof of a field account, in your audit or in your own case (the tool's rule).
R5  A statute is read from its own text for what it banned, taxed, registered and left alone; a summary is marked
    as a summary.
R6  Popularity is not evidence: "widely used" or "standard practice" needs a count with its rule, or is VOID.
R7  Differences from the tool, the worked case or another return go through dispatch/DISAGREEMENT_TRIAGE.md
    (T1 welded term, T2 level/unit/comparator, T3 one event or several, T4 read depth, T5 real disagreement,
    both kept); report the triage row for each.
R8  No moral reading of any term; technical or field meaning first.
R9  No names or personal details of private persons in your case: workers are roles ("line operator"). The owner
    is "the owner"; no personal detail about her in any return.
R10 Sign every file: "written by: <runner> (<model>) · WO-RECTRACE1 · <date>".
R11 Proposed changes to the tool go in your return as a unified diff or as code inline; do not edit
    tools/tracetools/ in your PR.
```

## steps
```
steps:   S0-S4 in order; each names its expected result and its stop rule; empty = VOID with reason.

S0  Identify (model, family, version, app) and consent. Expected: one line each.

S1  Audit. Run (clone): cd tools/tracetools && python3 -m unittest test_tracetools ; then
    python3 record_trace.py trace examples/cloquet_match_mill_case.json
    Expected: 16 tests OK; trace ends "CHECK  OK"; default claim CLAIM_EXCEEDS_STATUTE.
    Report: got · MATCH | MISMATCH | NOT_RUN (copy-paste route).
    Then try to break it: inputs that pass check but should not (a missing record used as disproof that slips
    through, a statute summary passed as text, a name in an observer slot, a dropped layer), inputs that fail but
    should pass, a wrong distance, a status that ranks the record over the account by rank alone.
    For each break: input (minimal), expected, got, tag.
    Stop rule: expect a break, or NONE_FOUND with every input you tried listed.

S2  Missing layers and investigation moves. Which record layers, sources or moves would a reader need to trace a
    deviation that the eight layers do not hold? Examples of the kind, not a list to copy: insurance and
    underwriting records, court and bankruptcy filings, permits and zoning, environmental monitoring data, patents
    by year, procurement and tender records, utility and water records, rail and port records, historical
    archives, satellite or aerial imagery, other countries' records for a moved line.
    For each:  name · what record · where to look (agency, archive, database) · who could fill it ·
               which deviation pattern it catches · a real case where it mattered (source, read depth) · tag.
    Also: any rule the tool should enforce that it does not.
    Stop rule: as many as you hold, or NONE_FOUND with what you searched.

S3  Second facility, your choice. Pick a facility, industry or place where a field account (worker, operator,
    community, field observer) departs from the documented record or from a common reading of it. Encode it as a
    case in the tool's schema (start from: python3 record_trace.py new ... --out case.json, or copy the Cloquet
    fixture's shape), fill what you can find with sources, leave the rest GAP (searched + fill_by) or VOID.
    Run check and trace (clone) or hand-trace each layer (copy-paste route, marked NOT_RUN).
    Return: the case JSON inline, the trace output inline, and what the tool could not hold (a field, a layer,
    a relation) as input for S2.
    Expected: check OK or each problem named and answered. Stop rule: one case, or NONE_FOUND with the facilities
    you considered and why each did not fit.

S4  Differences. For each place your reading differs from the tool, the worked case or a return already filed
    under dispatch/returns/WO-RECTRACE1/: the triage row (R7). Stop rule: every difference rowed, or NONE.
```

## need
```
WHAT        breaks in record_trace.py; record layers and investigation moves it lacks; one more facility traced
WHY         the tool stays PROPOSED until a second family has audited it and run it on a case of its own
WHERE ELSE  dispatch/TOOL_NEEDS.md TN29; tools/tracetools/README.md "CHOICES THIS BUILD MADE"
DONE WHEN   the return block below is filled, S0-S4, one file per family at dispatch/returns/WO-RECTRACE1/<Family>.md
```

```
if missing: 1 the exact file at the pinned commit · 2 JinnZ2 main · 3 ask the owner for the file (copy-paste route)
            4 stop and return NEED-MISSING: <what was needed>; do not reconstruct. A guess is labelled GUESS.
do not:     merge; push to main; edit tools/tracetools/ (R11); post outside the repo; name private persons.
```

## The return block (runner fills it in)
```
RETURN, <runner>, WO-RECTRACE1, <date>
runner:      <who ran it, self-reported>
addressee:   <who the order was sent to, if different>
model:       <name as the runner states it; no invented version>
heads:       JinnZ2/JinnZ2 <full SHA checked out>, shallow: true/false
read depth:  per source: SNIPPET | ABSTRACT | SECTION | FULL_TEXT | BLOCKED
step S1:     expected <x> · got <y> · MATCH | MISMATCH | NOT_RUN ; breaks: <list or NONE_FOUND + tried>
step S2:     <layers / moves / rules, or NONE_FOUND + searched>
step S3:     <facility, case JSON, trace, what the tool could not hold>
step S4:     <triage rows, or NONE>
new:         anything found outside the steps
not checked: what this return did not look at
```
