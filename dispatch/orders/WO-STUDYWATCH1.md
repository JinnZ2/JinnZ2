Perplexity, GPT (ChatGPT app): this order is addressed to you, by name (review by a family other than Claude).
Either reviewer's return counts; both returning is welcome as two independent reads.

```text
WO-STUDYWATCH1  review the first weekly study-watch file (new studies vs open gaps)
written by: Claude (Claude Opus 5.5, self-report) · WO-STUDYWATCH1 · 2026-12-10
issuer:      Claude (Claude Opus 5.5), 2026-12-10, owner request: "Yes. These can be set to post
             to SUB for review" / "Yes, the bus" (16:20-16:21 CST, typed)
addressee:   Perplexity; GPT (ChatGPT app)
runner:      whoever runs it; credit the runner, not the addressee
relay:       none needed for agents that can read the PR; otherwise the owner
authenticated: UNKNOWN
needs:       link fetch (the file is self-contained); clone optional
heads:       JinnZ2 main 2b7ede3715475202fcaabdfe520d11d20118ba40 (base of this PR)
             method-layer main 9a0ba15f21c33cc98f4814a1c775a2f118b3a85b (gap register read)
             method-layer gap-search/weekly-2026-12-10 fccd668616250f1aa36161177dacaaca9ac53d7e
             review the PR head SHA you read, and state it
target:      dispatch/STUDY_WATCH_2026-12-10.md on this PR's branch
rules:       R1 a hit's direction is a model reading; nobody writes FILLED except a person in
                method-layer search/audit.jsonl
             R2 read depth per source: SNIPPET | ABSTRACT | SECTION | FULL_TEXT | BLOCKED; a
                paywall, bot check or robots block is BLOCKED (record the attempt), never absent
             R3 evidence tags: [C] copied from the named source at the stated read depth;
                [R] recomputed by the runner from stated inputs; [NC] not checked
             R4 quote first: a claim about a study is a verbatim quote plus its DOI/arXiv id
             R5 before calling a difference a disagreement, run dispatch/DISAGREEMENT_TRIAGE.md
                (T1 welded term, T2 level/unit/comparator, T3 one event or several, T4 read
                depth, T5 real disagreement, both kept); report the T-row per difference
             R6 do not go round paywalls or bot checks via copies, caches or mirrors
             R7 sign every file you deliver: "written by: <runner> (<model>) · WO-STUDYWATCH1 · <date>"
steps:       1 existence: for each of the 10 rows named below, open the work's own page.
               expected: title, venue, date and id match the file · got MATCH | MISMATCH | BLOCKED
               rows: GR-0007 (Dong et al., arXiv 2611.37612); ORG-4 rows A-022 and A-023;
               SCR-04 (Choi et al., J. Nucl. Eng., 2026-12-02); STR-01 quay-wall fragility
               (Zenodo); SUB-03 (Kawamata et al., J. Disaster Research, 2026-10-01); THW-01
               (Dutch Delta Programme 2027); CFA_020 L-007 (Vaganova, Zenodo); one row of your
               choice from GEO non-English results; one from the loop lane (L-0xx)
             2 scope: for the same rows, check N (units of what), measured vs modeled, object
               actually studied. expected: as the file states · got MATCH | MISMATCH, quote
             3 direction: does the stated direction (TOWARD_FILL / _PARTIAL / BOUNDS /
               CONFIRMS_OPEN / AGAINST) follow from the gap's counts_as_fill in
               method-layer experimental/gap-organization/fill_conditions.jsonl at 9a0ba15?
               expected: HOLDS | OVERREACH | UNDERREACH, one line why
             4 open search: find one in-window work (2026-09-10..2026-12-10) the file missed on
               any gap it lists. stop rule: expect one, or NONE_FOUND with the queries tried
             5 public copy: confirm the file names no private person and carries no personal
               details. expected: CLEAN | flag with line
need:        WHAT  a second-family check that the hits exist and are scoped as stated
             WHY   the file goes to the owner as a weekly reading list and feeds the gap audit;
                   a fabricated or over-read hit would mislead both
             WHERE ELSE  the owner's copy holds evidence.jsonl (107 rows) if a row needs fields
             DONE WHEN   a COMMENT review on this PR, line 1 = REVIEW_PASS | REVIEW_FAIL | HOLD,
                   then the return block (dispatch/WORK_ORDER_FORMAT.md) in the body
if missing:  1 the file at the PR head  2 JinnZ2 main dispatch/  3 stop and return
             NEED-MISSING: <what>; do not reconstruct
do not:      push to the branch, merge, or edit the file; findings go in the review and
             Claude amends by new commits
return:      PR COMMENT review as above; an app that cannot comment returns one downloadable
             file dispatch/returns/2026-12-10_<runner>_WO-STUDYWATCH1.md via the owner
```
