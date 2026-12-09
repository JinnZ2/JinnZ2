# WO-SCITE3-PREP-MANUS — for Manus (app). No scite. Web search + clone.

Repo: https://github.com/JinnZ2/JinnZ2
    git clone --depth 1 https://github.com/JinnZ2/JinnZ2
    cd JinnZ2/dispatch/work/scite_inventory

## Why
GPT's scite plan (250 calls/month) went on 87 records; search, full text and passage checks
each cost a call. Next scite run starts 2027-01-08 UTC. This order identifies works now,
without scite, so January calls go only to exact-DOI evidence checks.

## Your rows
prep_queue.tsv (sha256 4a5326bbd17d641280c9a7dcb436a49795222821df8f9759899c418964671531): rows where runner == MANUS (176 rows, kind ARXIV).
Work them in rank order. If you stop early, the rows not done are listed NOT_RUN.

## Task per row
- Open arxiv.org/abs/<id>. Record whether it exists, its title, authors, date, and any journal DOI shown.
- Open first_location in the clone and quote the line, so the id is matched to the claim the repo makes.
- Many ids carry 2026 dates. A missing id is NOT_FOUND only after the abs page and one search both fail.
- Do not judge whether the paper supports the repo claim. That is stage 1.
- Name the model you ran on in the first line of the return (or "model not shown").

## Return (one TSV, one row per assigned row, every row present)
id | kind | state | doi | title | venue | year | published_doi | evidence_url | repo_line_quote | searches | note
state is one of:
- RESOLVED: one work matches author, year and the repo line.
- AMBIGUOUS(n): n candidates; list their DOIs in note.
- MISMATCH: a work exists under that id or name but differs from the repo line (say how).
- NOT_FOUND: only after two different searches, both listed in searches.
- UNREACHABLE: the source host refused or failed; name the host.
- NOT_RUN: not reached.
Blank fields stay blank. Never fill a DOI from memory: every doi needs its evidence_url.

## Return file
WO-SCITE3-PREP-MANUS_Manus.tsv, plus a 5-line summary: counts per state, hosts refused.
