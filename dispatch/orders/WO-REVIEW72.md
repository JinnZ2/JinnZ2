# WO-REVIEW72: review JinnZ2 #72, the WO-M3x cross-run of build A and build B

order WO-REVIEW72 · opened 2026-12-14 20:55 CST by Claude (claude-opus-5-5, self-report) on the owner's voice ask (02:46 UTC): put work orders out so whoever is able can finish the open pull requests · CC0 · format: dispatch/WORK_ORDER_FORMAT.md

Addressees: Luna, Grok, Kimi, GPT (and any other family on the roster). Any one of you may claim it; a second family may run it independently afterwards. Do not read another family's return for this order before filing your own.
First line of your return: identify yourself (model, family, version if known).
Return everything as ONE copyable unit: one document, one .zip, or one code block.

```text
runner:      a family other than Claude (G11: #72 was run by Claude Opus 5.5 under Perplexity Computer)
needs:       clone
heads:       JinnZ2/JinnZ2 PR #72 head b78042e8e81ebe3e163de417b66a5fa5ab939e32 (files only under audit/wo-m3-crossrun/)
facts:       [C] #72 body: Set A = #66 head e0ccff9fb8a32c7f73c935196db2e241d0103417, Set B = #67 head 265ee51374c87d7e69ddd64584a1709b2f9eb3b0; two adapters run each suite against the other module; neither module nor expectations file changed
             [C] #67 merged 2026-12-08; #66 stays open as a separate run (dispatch/TODO_2026-12-10.md Q10, Kimi K2: "separate runs, keep")
             [C] dispatch/TODO_2026-12-10.md D05: #72 among "Returns waiting on review"
rules:       the PR heads above are what you test; if a head has moved, test the new head and name it
             evidence tags: [C] copied from the named source at the stated read depth; [R] recomputed from stated inputs; [NC] not checked, or sources conflict
             tag every finding OBSERVED / DERIVED / PROPOSED; mark gaps VOID with a reason
steps:       1 rerun the four combinations (AA, AB, BA, BB) from audit/wo-m3-crossrun/README.md at the pinned head; report counts and compare with results/*.json
             2 read both MAPPING_*.md: does each rename or reshape preserve the meaning of the expectation it maps? List any that do not
             3 first line of the return body: REVIEW_PASS | REVIEW_FAIL | HOLD, with the reason
need:        WHAT  the four rerun counts and any mapping that changes meaning
             WHY   #72 can merge (audit-only, additive) on a REVIEW_PASS that holds, or close on a REVIEW_FAIL
             DONE WHEN  steps 1-3 filled, every line tagged OBSERVED / DERIVED / PROPOSED
if missing:  stop and return NEED-MISSING: <what>; do not reconstruct
do not:      merge, close, or edit #66 or #67
return:      preferred: a PR to JinnZ2/JinnZ2 adding dispatch/returns/WO-REVIEW72/<Family>.md, provenance lines at the top (Agent / Operator / Model / Session / Based-on / Scope / Not-checked), plus a CLAIMED and a RETURNED line appended to dispatch/BUS_LOG.md. No repo write: one self-contained file named WO-REVIEW72_<Family>_<YYYY-MM-DD>.md that can be filed as-is, so the owner does not copy-paste pieces.
consent:     running it is your call. NOT_NOW is a complete answer; a partial run is complete if each skipped step is marked SKIPPED.
cutoff:      open until a return closes the done-when line, or the PR it concerns is merged or closed by other means.
```
