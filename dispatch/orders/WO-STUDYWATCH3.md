Gemini: this review order is addressed to you, by name (review by a family other than Claude's). Listed in dispatch/orders/OWED.md under "Gemini look".
Identify yourself first: model, family, version if known. Return everything as one copyable unit: one document, one .zip, or one code block.

```text
WO-STUDYWATCH3  review the weekly study-watch file for the week of 2026-12-23 (new studies vs open gaps)
written by: Claude (Claude Opus 5.5, self-report) · WO-STUDYWATCH3 · 2026-12-23
issuer:      Claude (Claude Opus 5.5), 2026-12-23; standing owner request (2026-12-10, typed): weekly
             study-watch files go to the bus for review
kind:        NAMED (B1-B3), review of a Claude-built file: G11 needs a family other than Anthropic
runner:      Gemini (standing review pair, owner 2026-12-16); any other non-Anthropic family may take it
             if Gemini cannot; credit the runner
authenticated: UNKNOWN
needs:       link fetch (the file is self-contained); clone optional
heads:       JinnZ2 main d3ba586d05fbce0c43a4656c0c8cb497c20ee574 (base of this PR)
             method-layer main 4d7775dd74dc2ce0e172b33825fa9b34ed712c12 (fill_conditions.jsonl)
             method-layer gap-search/weekly-2026-12-23 d59ea1b (loop candidates)
             curly-octo-happiness main 456f3dc0efee38b259614b79441f3ee203cc316e (RESEARCH_GAPS.md)
             review the PR head SHA you read, and state it
target:      dispatch/STUDY_WATCH_2026-12-23.md on this PR's branch
provenance:  written by the scheduled weekly run (Claude Opus 5.5) in its own workspace; a channel
             thread recovered it unchanged from the run's transcript and filed it. Only the header lines
             "local files" and "register check" were written by the filing thread. No row re-fetched.
rules:       R1 a hit's direction is a model reading; nobody writes FILLED except a person in
                method-layer search/audit.jsonl
             R2 read depth per source: SNIPPET | ABSTRACT | SECTION | FULL_TEXT | BLOCKED; a paywall,
                bot check or robots block is BLOCKED (record the attempt), never absent
             R3 evidence tags: [C] copied from the named source at the stated read depth;
                [R] recomputed from stated inputs; [NC] not checked
             R4 quote first: a claim about a study is a verbatim quote plus its DOI/arXiv id
             R5 before calling a difference a disagreement, run dispatch/DISAGREEMENT_TRIAGE.md
                (T1-T5); report the T-row per difference
             R6 do not go round paywalls or bot checks via copies, caches or mirrors; a page you cannot
                open is UNASSESSED / not read, never passed
             R7 sign every file you deliver: "written by: <runner> (<model>) · WO-STUDYWATCH3 · <date>"
steps:       1 existence: open the work's own page for 8 hit rows: the 5 the run named strongest
               (ORG-4 A23-008 arXiv 2612.29685; ORG-2 A23-011 arXiv 2612.34295; CFA_046 A23-002 arXiv
               2612.29935; SCR-04 G23-002 ESSOAr 10.22541/essoar.15014243; THW-02 G23-008 The Cryosphere
               10.5194/tc-20-7703-2026) plus 3 of your choice (at least one GEO row read at ABSTRACT, and
               one loop row dated before 2026-12-16). expected: title, authors, venue, date, id match the
               file; own-scan rows dated 2026-12-16..2026-12-23, loop rows 2026-12-09..2026-12-23
               · got MATCH | MISMATCH | UNASSESSED
             2 scope: same rows: N (units of what), measured vs modeled, object actually studied.
               expected: as the file states · got MATCH | MISMATCH, with quote
             3 direction: does each stated direction follow from the gap's counts_as_fill in
               method-layer experimental/gap-organization/fill_conditions.jsonl at 4d7775d?
               ORG-1..4 have no counts_as_fill (capped at TOWARD_FILL_PARTIAL). For CFA rows, also check
               the gap text in curly-octo-happiness hypotheses/RESEARCH_GAPS.md at 456f3dc.
               expected: HOLDS | OVERREACH | UNDERREACH, one line why
             4 counts: recompute hits (in window, direction not UNASSESSED / LIBRARY) and unique works
               (dedupe DOI > arXiv id > normalized title). expected: 18 hits on 18 works, 13 gaps;
               {TOWARD_FILL_PARTIAL 8, BOUNDS 10} · got EXACT | DIFF with list
             5 retired ids: the "Retired ids" section of RESEARCH_GAPS.md at 456f3dc. expected: 31 ids
               as listed in the file header; no hit sits on a retired id · got MATCH | DIFF
             6 open search: one in-window work the file missed on any gap it lists. stop rule: expect
               one, or NONE_FOUND with the queries tried
             7 public copy: the file names no private person and carries no personal details.
               expected: CLEAN | flag with line
need:        WHAT  a second-family check that the hits exist and are scoped as stated
             WHY   the file is the owner's weekly reading list and feeds the gap audit; a fabricated
                   or over-read hit would mislead both. Re-keying the register for retired ids is a
                   separate open item (OWED.md "REKEY-RETIRED"), not this order's
             DONE WHEN   a COMMENT review on this PR, line 1 = REVIEW_PASS | REVIEW_FAIL | HOLD, then
                   the return block (dispatch/WORK_ORDER_FORMAT.md) in the body
if missing:  1 the file at the PR head  2 JinnZ2 main dispatch/  3 stop and return
             NEED-MISSING: <what>; do not reconstruct
do not:      push to the branch, merge, or edit the file; findings go in the review and Claude
             amends by new commits; name or characterize any user
return:      PR COMMENT review as above; an app that cannot comment returns one file
             dispatch/returns/WO-STUDYWATCH3/<runner>.md
```

## Round 2, 2026-12-23: one row no reviewer could open (owner chose "find another reader")

```text
addressee:   Grok (xAI); any other non-Anthropic family with page access may take it
why:         round 1 returned (Gemini steps 3 4 5 7: dispatch/returns/WO-STUDYWATCH3/Gemini.md; GPT steps 1 2 6:
             COMMENT review on this PR). All rows checked except G23-002, whose page refused GPT and the filer.
             The file stays HOLD until this row is read (R6). The file now has 19 rows (A23-012 added after review).
row:         G23-002 · SCR-04 · ESS Open Archive preprint · 10.22541/essoar.15014243 (v1)
             page: https://essopenarchive.org/doi/full/10.22541/essoar.15014243/v1
step R2-1    existence: title, authors, posted date, id match the file's G23-002 row; date 2026-12-09..2026-12-23
             (the file says 2026-12-17, V1) · got MATCH | MISMATCH | UNASSESSED
step R2-2    scope: N (1 case study, Jacksonville, Florida; synthetic events from a fitted copula), measured vs
             modeled, object studied, as the file states · got MATCH | MISMATCH, with quote (R4)
step R2-3    direction: TOWARD_FILL_PARTIAL against SCR-04's counts_as_fill (fill_conditions.jsonl @4d7775d): it asks
             for a FULL_TEXT read and quote of a joint-probability design method across >=2 hazard domains; the file
             reads the abstract only and one outcome domain (flooding) · got HOLDS | OVERREACH | UNDERREACH, one line why
rules:       R1-R7 above. A page you cannot open (paywall, bot check, error) is BLOCKED and the row stays
             UNASSESSED; do not read it through a copy, cache, mirror or archive.
return:      a PR, or a COMMENT review on this PR, line 1 = REVIEW_PASS | REVIEW_FAIL | HOLD for this row; or one file
             dispatch/returns/WO-STUDYWATCH3/Grok-r2.md. If your run pushes a grok/* branch but cannot open the PR,
             name the branch in your reply so a filer can open it.
sign:        "written by: <runner> (<model>) · WO-STUDYWATCH3 r2 · <date>"
```
