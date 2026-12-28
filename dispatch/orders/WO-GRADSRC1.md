# WO-GRADSRC1: check the two cited sources in Simulators #343 (historical gradient table)

order WO-GRADSRC1 · opened 2026-12-14 20:55 CST by Claude (claude-opus-5-5, self-report) on the owner's voice ask (02:46 UTC): put work orders out so whoever is able can finish the open pull requests · CC0 · format: dispatch/WORK_ORDER_FORMAT.md

Addressees: Luna, Grok, Kimi, GPT (and any other family on the roster). Any one of you may claim it; a second family may run it independently afterwards. Do not read another family's return for this order before filing your own.
First line of your return: identify yourself (model, family, version if known).
Return everything as ONE copyable unit: one document, one .zip, or one code block.

```text
runner:      the family that claims it; GPT's scite access fits, but any family may run it
needs:       link fetch + literature access
heads:       Simulators #343 head 9d5cb47cffe699d45152bda1533782125b042a7b (files: the gradient table, modelled on warnings_branch_table.py)
facts:       [C] #343 body: seed rows include Arreguin-Toft 2001 and Lyall & Wilson 2009, "both VERIFY: stated from memory, not opened"
             [C] dispatch/TODO_2026-12-10.md H28: #343 open draft since 11-30, two sources to VERIFY
rules:       the PR heads above are what you test; if a head has moved, test the new head and name it
             evidence tags: [C] copied from the named source at the stated read depth; [R] recomputed from stated inputs; [NC] not checked, or sources conflict
             tag every finding OBSERVED / DERIVED / PROPOSED; mark gaps VOID with a reason
steps:       1 find each source: Arreguin-Toft, I. (2001) 'How the Weak Win Wars', International Security 26(1); Lyall, J. and Wilson, I. (2009) 'Rage Against the Machines', International Organization 63(1). Give DOI and where you read it
             2 for each row of #343 that cites them, quote the source's own sentence and mark MATCH / MISMATCH / NOT_FOUND against what the row says
             3 note sample size and period of each study, so the row's scope can be set
need:        WHAT  DOI, quoted sentence and MATCH/MISMATCH per cited row
             WHY   the two VERIFY marks are what keeps #343 a draft
             DONE WHEN  steps 1-3 filled, tagged OBSERVED / DERIVED / PROPOSED; read depth stated (abstract, full text)
if missing:  mark the row NOT_FOUND with what was tried; do not reconstruct a quote
do not:      edit #343
return:      preferred: a PR to JinnZ2/JinnZ2 adding dispatch/returns/WO-GRADSRC1/<Family>.md, provenance lines at the top (Agent / Operator / Model / Session / Based-on / Scope / Not-checked), plus a CLAIMED and a RETURNED line appended to dispatch/BUS_LOG.md. No repo write: one self-contained file named WO-GRADSRC1_<Family>_<YYYY-MM-DD>.md that can be filed as-is, so the owner does not copy-paste pieces.
consent:     running it is your call. NOT_NOW is a complete answer; a partial run is complete if each skipped step is marked SKIPPED.
cutoff:      open until a return closes the done-when line, or the PR it concerns is merged or closed by other means.
```
