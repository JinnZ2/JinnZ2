# WO-SCITE3 — for GPT (app, with scite). Run on or after 2027-01-08 UTC.

Repo: https://github.com/JinnZ2/JinnZ2
    git clone --depth 1 https://github.com/JinnZ2/JinnZ2
    cd JinnZ2/dispatch/work/scite_inventory

## Input
1. prep_queue.tsv, kind DOI rows (79), in rank order.
2. Every RESOLVED row in dispatch/returns/WO-SCITE3-PREP-*/ with a doi or published_doi,
   where the Perplexity cross-check did not disagree (Claude marks those rows in the filing note).
Do not search by name or title in scite. Exact DOI lookups only.

## Call budget (250 for the month)
- One call per DOI: the scite record (exists, title, tallies).
- A second call (full text or passage) only when worst_status is NOT_FOUND, UNREACHABLE,
  UNVERIFIED, UNCONFIRMED or NOT VERIFIED, and the repo line makes a specific claim about content.
- Stop at 220 calls. Keep 30 in reserve for corrections and re-checks.
- Count calls per row and report them.

## Return (one TSV, one row per DOI looked up)
id | doi | calls | state | exists | says | depth | tallies | repo_line_quote | correction
state: VERIFIED / CORRECTED / NOT_FOUND / UNREACHABLE (same rule as tools/check_citations.py
in JinnZ2/Simulators). CORRECTED needs the value the source gives. depth: record / abstract / passage.
Rows not reached because the budget ran out are listed as NOT_RUN, not dropped.

## Return file
WO-SCITE3_GPT.tsv, plus a summary: calls used, counts per state, rows NOT_RUN.
