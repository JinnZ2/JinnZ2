# WO-SCITE3-XCHECK — for Perplexity (app). No scite. Web search + clone.

Set Perplexity to a non-Claude model if the switch is available, and name the model in line 1
of the return. (Default Perplexity runs Claude, the same family as the writer of these orders.)

Repo: https://github.com/JinnZ2/JinnZ2
    git clone --depth 1 https://github.com/JinnZ2/JinnZ2
    cd JinnZ2/dispatch/work/scite_inventory

## Your rows
prep_queue.tsv (sha256 4a5326bbd17d641280c9a7dcb436a49795222821df8f9759899c418964671531): rows where crosscheck == PERPLEXITY (36 rows: Kimi, Indus and
Manus rows with rank ending in 7, fixed before anyone ran).
Resolve each one blind: do not open any WO-SCITE3-PREP return before your own TSV is saved.

## Task per row
Same as the runners: open first_location, quote the line, find the exact work (DOI, title,
venue, year; for arXiv ids, the abs page and any journal DOI). Do not judge support.

## Return (one TSV, every row present)
id | kind | runner | state | doi | title | venue | year | published_doi | evidence_url | repo_line_quote | searches | note
Same state list as the runner orders: RESOLVED, AMBIGUOUS(n), MISMATCH, NOT_FOUND (two searches
listed), UNREACHABLE (host named), NOT_RUN.

## Return file
WO-SCITE3-XCHECK_Perplexity.tsv, plus counts per state. Claude compares it to the runner returns.
