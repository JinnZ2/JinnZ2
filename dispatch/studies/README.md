# dispatch/studies · per-study state records (STUDYTRACK1, PROPOSED)

```text
ST-<slug>.json        one study: function, elements (ANCHORED/CANDIDATE/EXPLORING/GAP/LEAD/MORE_INFO/PARKED/DEAD)
finds/<date>_*.jsonl  find rows for triage (weekly review, study watch, returns)
CLAIM_TABLE.jsonl     append-only scoped claims that passed the anchor gate (empty until a review pair passes)
check                 python3 -I tools/dispatchtools/study_tracker.py check dispatch/studies/ST-*.json
spec                  dispatch/proposals/STUDYTRACK1/SPEC.md
```
Root `CLAIM_TABLE.json` is the CLAIM_SCHEMA codec lookup table, a different thing.
Operator: the owner
