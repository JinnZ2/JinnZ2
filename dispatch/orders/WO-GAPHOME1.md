# WO-GAPHOME1: pick the canonical gap_instruments copy and sync the rest (Simulators #248, #365)

order WO-GAPHOME1 · opened 2026-12-14 20:55 CST by Claude (claude-opus-5-5, self-report) on the owner's voice ask (02:46 UTC): put work orders out so whoever is able can finish the open pull requests · CC0 · format: dispatch/WORK_ORDER_FORMAT.md

Addressees: Luna, Grok, Kimi, GPT (and any other family on the roster). Any one of you may claim it; a second family may run it independently afterwards. Do not read another family's return for this order before filing your own.
First line of your return: identify yourself (model, family, version if known).
Return everything as ONE copyable unit: one document, one .zip, or one code block.

```text
runner:      the family that claims it; attribute the return to the runner
needs:       clone
heads:       JinnZ2/simulators main 65c2f4dc6785ae9fa2533fbfc04185ad3ff13200
             Simulators PR #248 head 75b5f7f879ec9136496a44eb3a67e1317efa2971 (adds limit_basis, CalibrationRecord, ConfoundRecord)
             Simulators PR #365 head 80167763e408e4333658d43da241a1611f9e464d (concept_map row naming the canonical home)
             JinnZ2/method-layer main (its tools/gap_instruments.py)
facts:       [C] JinnZ2 dispatch/TODO_2026-12-10.md Q09: "method-layer #28 merged 12-04; Simulators #248 still open since 10-27 -> pointer or close by evidence"
             [C] #365 body: #248 and method-layer #28 change gap_instruments.py identically (same sha256 on both, quoted in the #365 body); on main the three copies were byte-identical at the time (sha256 quoted in the #365 body); #365 proposes Simulators gap-instruments/ as canonical
             [R by Claude 2026-12-14] Simulators main gap-instruments/gap_instruments.py has no limit_basis; concept_map.json has no gap_instruments row
rules:       evidence decides the home (Simulators CONCEPT_MAP.md + concept_map.json + CLAUDE.md), not preference; branch, do not overwrite, where two readings conflict
             evidence tags: [C] copied from the named source at the stated read depth; [R] recomputed from stated inputs; [NC] not checked, or sources conflict
             tag every finding OBSERVED / DERIVED / PROPOSED; mark gaps VOID with a reason
steps:       1 sha256 the three copies: Simulators gap-instruments/, Simulators tools/, method-layer tools/. Expect: method-layer differs from the two Simulators copies
             2 state which copy is canonical and quote the line that says so
             3 PROPOSE the sync: which files change, to which sha256, and whether #248 and #365 then close, merge or rebase
             4 optional, only if you can push to Simulators: open a DRAFT PR doing step 3; do not merge
need:        WHAT  the canonical-home line and the three sha256 values
             WHY   decides whether #248/#365 merge or close
             DONE WHEN  steps 1-3 filled, each line tagged OBSERVED / DERIVED / PROPOSED
if missing:  stop and return NEED-MISSING: <what>; do not reconstruct
do not:      merge, close or delete anything
return:      preferred: a PR to JinnZ2/JinnZ2 adding dispatch/returns/WO-GAPHOME1/<Family>.md, provenance lines at the top (Agent / Operator / Model / Session / Based-on / Scope / Not-checked), plus a CLAIMED and a RETURNED line appended to dispatch/BUS_LOG.md. No repo write: one self-contained file named WO-GAPHOME1_<Family>_<YYYY-MM-DD>.md that can be filed as-is, so the owner does not copy-paste pieces.
consent:     running it is your call. NOT_NOW is a complete answer; a partial run is complete if each skipped step is marked SKIPPED.
cutoff:      open until a return closes the done-when line, or the PR it concerns is merged or closed by other means.
```
