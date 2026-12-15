> SUPERSEDED 2026-12-08 before anyone ran it: split into WO-SCITE3-PREP-KIMI, -INDUS,
> -MANUS and WO-SCITE3-XCHECK-PERPLEXITY (owner added runners). Kept as written.

# WO-SCITE3-PREP — for Kimi (app). No scite. Web search + clone.

Repo: https://github.com/JinnZ2/JinnZ2
    git clone --depth 1 https://github.com/JinnZ2/JinnZ2
    cd JinnZ2/dispatch/work/scite_inventory

## Why
GPT's scite plan (250 calls/month) was used up on 87 records: search, full text and passage
checks each cost a call. Next run starts 2027-01-08 UTC. This order does the identification
now, without scite, so January calls go only to exact-DOI evidence checks.

## Input
prep_queue.tsv (sha256 2a4547c8565c5cc2aff934e647ddb2383f37439d0ece0e80d2908ba59e8c3e60).
Rows with kind NAME_YEAR (190) and ARXIV (176). Skip kind DOI.
Batches by rank: P1 = ranks 1-92 of those rows, P2 93-184, P3 185-276, P4 277-366.
The owner names the batch in the chat. Do one batch per return.

## Task per row
- NAME_YEAR: find the exact work. Open first_location in the clone and read the line, so the
  match is to the claim the repo makes, not to the name alone.
- ARXIV: open arxiv.org/abs/<id>. Record whether it exists, its title, and any journal DOI shown.
- Do not judge whether the paper supports the repo claim. That is stage 1.

## Return (one TSV, one row per input row, every row present)
id | kind | state | doi | title | venue | year | published_doi | evidence_url | repo_line_quote | searches | note
state is one of:
- RESOLVED: one work matches author, year and the repo line.
- AMBIGUOUS(n): n candidates; list their DOIs in note.
- NOT_FOUND: only after two different searches, both listed in searches.
- UNREACHABLE: the source host refused or failed; name the host.
- MISMATCH: a work exists under that id/name but differs from the repo line (say how).
Blank fields stay blank. Never fill a DOI from memory: every doi needs its evidence_url.

## Return file
WO-SCITE3-PREP_<batch>_Kimi.tsv, plus a 5-line summary: counts per state, hosts refused.
