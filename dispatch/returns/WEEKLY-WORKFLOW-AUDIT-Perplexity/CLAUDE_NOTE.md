# Weekly workflow audit 2026-12-08 (Perplexity, orchestrator Claude Opus 5.5) - filing note

Filed as delivered. The inventory TSV, workflow copies and the 2026-12-01 audit it cites were not
delivered here, so its counts are not re-checked. Same model family as the filer (Claude): not a
cross-family review of anything.
Twelve recommended actions are open. None acted on in this commit. Not decided by preference:
each needs evidence or a work order. Queued.

## Simulators #368 (audit item 2), answered by the owner 2026-12-08 22:25 CST
Probably an accidental tap: she was viewing the PR in the truck and the truck hit a bump.
Fits the record: ready_for_review and merge 2 s apart, on one account.
Kept merged on evidence: checks green at head 710badc; the fixed code ran (dispatch rerun
47233953336, issue #374) and the next cron (2027-01-01) runs it. No revert.
Open: two phone taps can merge a PR. No guard is set against that.
Guard, owner 2026-12-08 22:27-22:28 CST: since then she stays off GitHub; agents merge on
evidence under the routine she set, and she reads repo state as documents returned by
Perplexity. The phone-tap route is closed by procedure. GitHub settings unchanged (a stray
tap would still be accepted technically); low risk while the procedure holds.
