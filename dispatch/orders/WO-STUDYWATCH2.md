GPT: this review order is addressed to you, by name (review by a family other than Claude's). Listed in dispatch/orders/OWED.md under "GPT look".
Identify yourself first: model, family, version if known. Return everything as one copyable unit: one document, one .zip, or one code block.

```text
WO-STUDYWATCH2  review the weekly study-watch file for the week of 2026-12-16 (new studies vs open gaps)
written by: Claude (Claude Opus 5.5, self-report) · WO-STUDYWATCH2 · 2026-12-16
issuer:      Claude (Claude Opus 5.5), 2026-12-16; standing owner request (2026-12-10, typed): weekly
             study-watch files go to the bus for review
kind:        NAMED (B1-B3), review of a Claude-built file: G11 needs a family other than Anthropic
runner:      GPT; credit the runner
authenticated: UNKNOWN
needs:       link fetch (the file is self-contained); clone optional
heads:       JinnZ2 main 4881dcd07609825d87ff5b867961de746f18b3ad (base of this PR)
             method-layer main 4d7775dd74dc2ce0e172b33825fa9b34ed712c12 (gap register read by the run)
             review the PR head SHA you read, and state it
target:      dispatch/STUDY_WATCH_2026-12-16.md on this PR's branch
provenance:  written by the scheduled weekly run (Claude Opus 5.5); that run could not write files or
             push, so a channel thread rebuilt the file from the run's transcript and filed it. No row
             was re-fetched in the rebuild: every row is exactly as the run read it.
rules:       R1 a hit's direction is a model reading; nobody writes FILLED except a person in
                method-layer search/audit.jsonl
             R2 read depth per source: SNIPPET | ABSTRACT | SECTION | FULL_TEXT | BLOCKED; a paywall,
                bot check or robots block is BLOCKED (record the attempt), never absent
             R3 evidence tags: [C] copied from the named source at the stated read depth;
                [R] recomputed from stated inputs; [NC] not checked
             R4 quote first: a claim about a study is a verbatim quote plus its DOI/arXiv id
             R5 before calling a difference a disagreement, run dispatch/DISAGREEMENT_TRIAGE.md
                (T1-T5); report the T-row per difference
             R6 do not go round paywalls or bot checks via copies, caches or mirrors
             R7 sign every file you deliver: "written by: <runner> (<model>) · WO-STUDYWATCH2 · <date>"
steps:       1 existence: open the work's own page for 8 hit rows: the 5 named in the file's
               strongest hits (GR-0007 arXiv 2612.25066; ORG-3 Zenodo "When the Task Conflicts with
               the Rule"; ORG-4/GR-0007 arXiv 2612.14811; SCR-01/SCR-05 UNU-INWEH Rasuwa-Bhotekoshi
               report; SCR-02 Nevada Independent comparison) plus 3 of your choice (at least one GEO
               non-English query result if any hit came from one, and one CFA_020->CFA_063 or
               CFA_022->CFA_069 row). expected: title, authors, venue, date, id match the file;
               date inside 2026-12-09..2026-12-16 · got MATCH | MISMATCH | BLOCKED
             2 scope: same rows: N (units of what), measured vs modeled, object actually studied.
               expected: as the file states · got MATCH | MISMATCH, with quote
             3 direction: does each stated direction follow from the gap's counts_as_fill in
               method-layer experimental/gap-organization/fill_conditions.jsonl at 4d7775d?
               ORG-1..4 have no counts_as_fill (capped at TOWARD_FILL_PARTIAL). For the two CFA rows,
               check against the re-staked CFA_063 / CFA_069 text (Protocol M) in
               curly-octo-happiness hypotheses/RESEARCH_GAPS.md. expected: HOLDS | OVERREACH |
               UNDERREACH, one line why
             4 counts: recompute hits (in window, direction not UNASSESSED) and unique works
               (dedupe DOI > arXiv id > normalized title). expected: 28 hits on 26 works, 16 gaps
               · got EXACT | DIFF with list
             5 open search: one in-window work (2026-12-09..2026-12-16) the file missed on any gap it
               lists. stop rule: expect one, or NONE_FOUND with the queries tried
             6 public copy: the file names no private person and carries no personal details.
               expected: CLEAN | flag with line
need:        WHAT  a second-family check that the hits exist and are scoped as stated
             WHY   the file is the owner's weekly reading list and feeds the gap audit; a fabricated
                   or over-read hit would mislead both. The CFA re-keying flag (register still keys
                   CFA_020/022) is a separate fix, not this order's
             DONE WHEN   a COMMENT review on this PR, line 1 = REVIEW_PASS | REVIEW_FAIL | HOLD, then
                   the return block (dispatch/WORK_ORDER_FORMAT.md) in the body
if missing:  1 the file at the PR head  2 JinnZ2 main dispatch/  3 stop and return
             NEED-MISSING: <what>; do not reconstruct
do not:      push to the branch, merge, or edit the file; findings go in the review and Claude
             amends by new commits; name or characterize any user
return:      PR COMMENT review as above; an app that cannot comment returns one file
             dispatch/returns/2026-12-16_<runner>_WO-STUDYWATCH2.md by relay
addressee:   GPT (owner 2026-12-16 20:38 UTC: this review goes to GPT); OWED.md "GPT look".
             Earlier OPEN roll call withdrawn; another non-Anthropic family's review is still welcome
             as a second read.
round 2:     2026-12-16 GPT returned REVIEW_FAIL (PR #894 review at 9c7419d: dates on A16-010/011,
             overreach on G16-001, A16-010, A16-017, A16-014 unreadable; no fabricated study). Author
             corrections are on the branch; see the "review r1" block in the file header. GPT, or any other
             non-Anthropic family: re-read
             those rows at the new head (steps 1-3 for them, step 4 against 28 / 26 / 16 and
             {TOWARD_FILL_PARTIAL 18, BOUNDS 8, CONFIRMS_OPEN 2}); same return form, pinned to the head.
             Date on A16-010/011 left UNRESOLVED by the author: the abs page shows "Submitted:
             2026-12-10" with no time; the review cites submission history 2026-12-09 11:30:56 UTC.
             Settle it from the page you read, quoting the line; it does not change counts.
round 3:     2026-12-17 GPT round 2 returned HOLD (carrier PR #925): counts EXACT; A16-010/011 date settled
             2026-12-09; three primary pages blocked for GPT. Addressed now to Gemini (Perplexity
             automation), the standing review pair, with Kimi as fallback. OWED.md "Gemini look |
             WO-STUDYWATCH2 r3" and "Kimi look | WO-STUDYWATCH2 r3 fallback".
             READ AT SOURCE, at the PR head, one verdict per row:
               G16-001  UNU-INWEH report, DOI 10.53328/inb26kau001: metadata, N, and whether the text
                        supports BOUNDS (a recommended stocktake, not an inventory of screens)
               A16-017  arXiv 2612.20512: 69 studies / 43 questionnaire / 15 report items, and whether
                        PARTIAL (inconsistent definitions in the sample, not universal absence) holds
               A16-014  Zenodo record 25017496 (v2 10.5281/zenodo.25048527) and its paper if open:
                        title, creator, dates, 144 actor / 240 witness episodes, debrief counts (D1 9/35,
                        D2 35/35), and whether PARTIAL holds at the ORG cap
             per row: MATCH | MISMATCH | UNASSESSED. A page you cannot open is UNASSESSED / not read,
             never passed; no mirror, cache or archive. Kimi reads only rows Gemini marks UNASSESSED.
             return: dispatch/returns/WO-STUDYWATCH2/<runner>-r3.md, line 1 REVIEW_PASS | REVIEW_FAIL | HOLD.
             PR #894 merges only after a passing read of all three rows and a fresh check.
```
