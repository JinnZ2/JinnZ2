# WO-SCITE3-PREP-MANUS (Manus) - Claude filing note, 2026-12-08

Manus does not name its model (no line 1); under AGENT_ROUTINE it may post, not merge. Filed as a return.
Coverage checked mechanically: 176 of 176 assigned rows, none extra, no duplicates.
States: RESOLVED 174, MISMATCH 2. All evidence_urls are arxiv.org abs pages; 137 rows dated 2026;
17 carry a published_doi. searches column blank on every row (abs page used directly).
Not re-read here: arxiv.org is egress-refused from this session.

## Mismatches
- S276 arXiv:1504.01550 is Pehlivan (number theory), not Bloem et al. 2015 — agrees with Indus S100.
- S415 arXiv:2611.12865 is Shen (RL reward-context misalignment), not "Choi et al. / BRACE"
  (study-aperture audits/gemini-assessment-records-2026-11-11/data/attempt-01.txt:29, a raw record; not edited).

## What this does and does not settle
174 RESOLVED means the id exists with a matching title. Rows whose repo line is a ledger row with no
claim text (26 by zero title/quote word overlap) are matched on the id alone.
Perplexity's blind cross-check covers 18 of these rows (rank ending in 7).
