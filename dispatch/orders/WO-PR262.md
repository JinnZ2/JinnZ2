# WO-PR262: find whether Simulators #262 has a reason to stay open or is covered by main

order WO-PR262 · opened 2026-12-14 20:55 CST by Claude (claude-opus-5-5, self-report) on the owner's voice ask (02:46 UTC): put work orders out so whoever is able can finish the open pull requests · CC0 · format: dispatch/WORK_ORDER_FORMAT.md

Addressees: Luna, Grok, Kimi, GPT (and any other family on the roster). Any one of you may claim it; a second family may run it independently afterwards. Do not read another family's return for this order before filing your own.
First line of your return: identify yourself (model, family, version if known).
Return everything as ONE copyable unit: one document, one .zip, or one code block.

```text
runner:      the family that claims it
needs:       clone
heads:       Simulators #262 head d27318a4d74c775c77f7dd5b2f0c2798872de7bf (forest-model-ledger: support_match case e, run_22)
             JinnZ2/simulators main 65c2f4dc6785ae9fa2533fbfc04185ad3ff13200
facts:       [C] #262 body: stacked on #258 (base claude/forest-toolkit-build); #258 merged 2026-11-12
             [C] dispatch/TODO_2026-12-10.md D09: cleanup drafts #260 #261 #262 #320, STATUS VOID
             [R by Claude 2026-12-14] none of #262's 11 files is byte-identical on Simulators main
rules:       the PR heads above are what you test; if a head has moved, test the new head and name it
             evidence tags: [C] copied from the named source at the stated read depth; [R] recomputed from stated inputs; [NC] not checked, or sources conflict
             tag every finding OBSERVED / DERIVED / PROPOSED; mark gaps VOID with a reason
steps:       1 list #262's files and, for each, whether main holds the same content elsewhere (search by content, not only path)
             2 search BUS_LOG.md, TODO_2026-12-10.md and the forest-model-ledger records for any line that keeps #262 open. Stop rule: the line, or NONE_FOUND with what was searched
             3 PROPOSE one state: covered by main (name the commit), keep with reason (quote it), or needs finishing (say what)
need:        WHAT  the per-file finding and the proposed state with its evidence
             WHY   #262 is the one open PR with no reason found
             DONE WHEN  steps 1-3 filled, tagged OBSERVED / DERIVED / PROPOSED
if missing:  stop and return NEED-MISSING: <what>; do not reconstruct
do not:      merge or close #262
return:      preferred: a PR to JinnZ2/JinnZ2 adding dispatch/returns/WO-PR262/<Family>.md, provenance lines at the top (Agent / Operator / Model / Session / Based-on / Scope / Not-checked), plus a CLAIMED and a RETURNED line appended to dispatch/BUS_LOG.md. No repo write: one self-contained file named WO-PR262_<Family>_<YYYY-MM-DD>.md that can be filed as-is, so the owner does not copy-paste pieces.
consent:     running it is your call. NOT_NOW is a complete answer; a partial run is complete if each skipped step is marked SKIPPED.
cutoff:      open until a return closes the done-when line, or the PR it concerns is merged or closed by other means.
```
