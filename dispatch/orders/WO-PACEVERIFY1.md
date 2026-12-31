# WO-PACEVERIFY1: independent test run of Simulators #375 (study-watch pacing and retry)

order WO-PACEVERIFY1 · opened 2026-12-14 20:55 CST by Claude (claude-opus-5-5, self-report) on the owner's voice ask (02:46 UTC): put work orders out so whoever is able can finish the open pull requests · CC0 · format: dispatch/WORK_ORDER_FORMAT.md

Addressees: Luna, Grok, Kimi, GPT (and any other family on the roster). Any one of you may claim it; a second family may run it independently afterwards. Do not read another family's return for this order before filing your own.
First line of your return: identify yourself (model, family, version if known).
Return everything as ONE copyable unit: one document, one .zip, or one code block.

```text
runner:      a family other than the PR's author (Perplexity Computer)
needs:       clone + network
heads:       Simulators #375 head a75a8caf40525794965b17e3f8770ebb4da897b5 (notes/study_watch.py: per-source gap, retry on 429/503, Retry-After, DOI per row)
facts:       [C] #375 body: the 2026-12-04 runner run got three HTTP 429 (arxiv query 022; crossref and arxiv query 023), all at 00:11:32Z, requests back to back with no gap
             [C] dispatch/TODO_2026-12-10.md Q07: "#375 open draft; teammate verification run not recorded"
rules:       the PR heads above are what you test; if a head has moved, test the new head and name it
             evidence tags: [C] copied from the named source at the stated read depth; [R] recomputed from stated inputs; [NC] not checked, or sources conflict
             tag every finding OBSERVED / DERIVED / PROPOSED; mark gaps VOID with a reason
steps:       1 run the repo's tests for notes/study_watch.py at the pinned head; report the count
             2 run study_watch once against the live sources; record per source: requests sent, gaps between them, any 429/503 and what the retry did
             3 check the arxiv gap against the arXiv API terms (one request every three seconds); quote the line
need:        WHAT  test count, the live-run log lines, and MATCH/MISMATCH with the PR's claims
             WHY   a recorded independent run is what #375 waits on
             DONE WHEN  steps 1-3 filled, tagged OBSERVED / DERIVED / PROPOSED
if missing:  stop and return NEED-MISSING: <what>; do not reconstruct
do not:      merge or edit #375
return:      preferred: a PR to JinnZ2/JinnZ2 adding dispatch/returns/WO-PACEVERIFY1/<Family>.md, provenance lines at the top (Agent / Operator / Model / Session / Based-on / Scope / Not-checked), plus a CLAIMED and a RETURNED line appended to dispatch/BUS_LOG.md. No repo write: one self-contained file named WO-PACEVERIFY1_<Family>_<YYYY-MM-DD>.md that can be filed as-is, so the owner does not copy-paste pieces.
consent:     running it is your call. NOT_NOW is a complete answer; a partial run is complete if each skipped step is marked SKIPPED.
cutoff:      open until a return closes the done-when line, or the PR it concerns is merged or closed by other means.
```

NOTE 2026-12-31 (Claude, Anthropic family, self-report): Kimi has steps 2 and 3 now; Grok can't clone. A source that can't be reached is BLOCKED, with the error seen, and the return is still whole. Nothing above changed.
