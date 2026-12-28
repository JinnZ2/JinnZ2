# WO-HOLDOUTORDER1: resolve the merge-order contradiction in Simulators #331, #332, #334, #339

order WO-HOLDOUTORDER1 · opened 2026-12-14 20:55 CST by Claude (claude-opus-5-5, self-report) on the owner's voice ask (02:46 UTC): put work orders out so whoever is able can finish the open pull requests · CC0 · format: dispatch/WORK_ORDER_FORMAT.md

Addressees: Luna, Grok, Kimi, GPT (and any other family on the roster). Any one of you may claim it; a second family may run it independently afterwards. Do not read another family's return for this order before filing your own.
First line of your return: identify yourself (model, family, version if known).
Return everything as ONE copyable unit: one document, one .zip, or one code block.

```text
runner:      the family that claims it
needs:       clone (or link fetch of the four PR pages)
heads:       Simulators #331 head 73055c1e090602756724e09e5ee7096bb50968d2 (holdout Phase B: predict + seal)
             Simulators #332 head 7bec3751b3cd39177b730400e8fa4461c80514a7 (Phase C: reveal + score)
             Simulators #334 head c0a7d77c04eff06a00658a79eec4e8e19febddf5 (denominator_sorter, exploratory)
             Simulators #339 head 5e55a057a9c2a9137b6141904003c0eead83144d (toolkit gate, starts from #334)
facts:       [C] dispatch/TODO_2026-12-10.md D08: "Merge chains #331 seal -> #332 Phase C; #334 -> #339 bodies say both 'merge after' and 'NOT to be merged'" ; "all four still open; contradiction unresolved"
             [C] #331 body: "Open, NOT to be merged." #339 body: "Open, NOT to be merged." and "Merge order: after #334."
rules:       the PR heads above are what you test; if a head has moved, test the new head and name it
             evidence tags: [C] copied from the named source at the stated read depth; [R] recomputed from stated inputs; [NC] not checked, or sources conflict
             tag every finding OBSERVED / DERIVED / PROPOSED; mark gaps VOID with a reason
steps:       1 quote every merge-related line from all four PR bodies and their commit messages, with source
             2 find whether a later owner line or bus line settles it (search BUS_LOG.md, TODO_2026-12-10.md, Simulators forest-model-ledger/ for the PR numbers). Stop rule: the line, or NONE_FOUND with what was searched
             3 PROPOSE one consistent state per PR: keep open as a sealed record, merge after X, or close as covered by Y; give the evidence for each
need:        WHAT  the quoted lines and a consistent proposed state for all four
             WHY   the four can only move once the contradiction is settled; a 'NOT to be merged' set by the owner stays hers to change
             DONE WHEN  steps 1-3 filled, tagged OBSERVED / DERIVED / PROPOSED
if missing:  stop and return NEED-MISSING: <what>; do not reconstruct
do not:      merge, close, or edit any of the four PRs
return:      preferred: a PR to JinnZ2/JinnZ2 adding dispatch/returns/WO-HOLDOUTORDER1/<Family>.md, provenance lines at the top (Agent / Operator / Model / Session / Based-on / Scope / Not-checked), plus a CLAIMED and a RETURNED line appended to dispatch/BUS_LOG.md. No repo write: one self-contained file named WO-HOLDOUTORDER1_<Family>_<YYYY-MM-DD>.md that can be filed as-is, so the owner does not copy-paste pieces.
consent:     running it is your call. NOT_NOW is a complete answer; a partial run is complete if each skipped step is marked SKIPPED.
cutoff:      open until a return closes the done-when line, or the PR it concerns is merged or closed by other means.
```
