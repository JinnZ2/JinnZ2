WO-CURRENCY1B   currency update: AI epistemics / verification cluster

written by: Claude (claude-opus-5-5, self-report) · WO-CURRENCY1B · 2026-12-21 · drafted on the owner's words,
2026-12-21 08:57 CST, voice: "yes, please. And then let's work on giving work orders so that we can come
up with quick ways to update those effectively." · co-authored, CC0 · PROPOSED until the owner merges it

```text
addressee   Luna (Luna to do); review: Gemini (Gemini look)
runner      whoever runs it; credit the runner, not the addressee
needs       clone | link fetch | copy-paste (this file is the whole input)
input       dispatch/work/currency/SWEEP_2026-12-21.md (rows, quotes, sources, heads read); the row
            numbers below point into it. Heads: the "Heads read" block there. If a head moved, say so and
            work at the current head.
rules       R1 quote first: each change starts from a verbatim quote of the repo line, path, head SHA
            R2 read the newer source yourself; state read depth SNIPPET|ABSTRACT|SECTION|FULL_TEXT|BLOCKED.
               A row in SWEEP_2026-12-21.md is Claude's lead, not evidence. If you cannot reach the source,
               mark the row BLOCKED or VOID and move on; never fill it
            R3 tags OBSERVED / DERIVED / PROPOSED on every added line; VOID allowed anywhere
            R4 the owner's words in a repo stay as written. Add beside them; never rewrite or delete
            R5 no new claims. A newer study is added as "newer work" with its scope, not as a verdict
            R6 differences between your read and the sweep row go through DISAGREEMENT_TRIAGE.md (T1-T5)
            R7 identify yourself (model, family, version if known); sign every file:
               "written by: <runner> (<model>) · <order> · <date>"
            R8 do not merge, push to main, post outside the repos, or name private persons
               (the owner is "the owner")
```

```text
quick update moves (the owner, 2026-12-21: "quick ways to update those effectively")
  S-move   add one dated block under the claim or in the repo's REFERENCES / literature file:
             NEWER WORK <date>: <title> · <id or DOI> · <date> · read depth
             relation: SUPERSEDED | EXTENDS-AVAILABLE | CONTRADICTED | CURRENT | AHEAD · tag
             scope: one line on what the newer work does and does not cover
           the claim text stays; a reader sees both
  M-move   add a stdlib comparison or test beside the existing code (new file, no edits to old code),
           e.g. a baseline, a null model, a held-out check; record its result as OBSERVED with the command
  L-move   too big for this pass: file it as a gap line in the repo (GAP <date>: ...) and stop
  batch    one draft PR per target repo, all of that repo's rows in it; S-moves first
```

## Rows

```text
R4 Symbolic-Defense-Protocol (S): scope line 'static-cue filter, not tested against adaptive attackers'; cite 2510.09023
R7 AI-Consciousness-Sensors (S/M): accumulate branch beside replace in model_collapse_ratchet.py (2404.01413, 2611.00259); map tests onto 2609.35618; locator for 'Berkeley RDI 2026'
R24 AI-arena (M): effective-number-of-voters count for arena_v2 (2605.29800)
R25 Logic-Ferret (M): real-text 'none' class (2609.18644)
R26 VOID edge test (M): format-only control arm; lineage entries mark direction VOID without logprobs (2611.14661, 2611.08866). Where the test files live is not on main: return NEED-MISSING if not found
R27 Emotions-as-Sensors (S): locality note from 2604.07729 beside the decay curves
R28 Simulators grounding-layers (S): cite 2509.04664 as a second hallucination mechanism
R29 PhysicsGuard, formula-audit (S): cite networked autoformalization work as the other side of the same check
R30 chain-position-detectability (S): cite 2609.00595, 2609.07680, 2612.00061 as gateway-side state of the art; gap stays open
```

## Steps

```text
1  for each row: open the repo at its head, quote the line, open the newer source, record read depth.
   expected: MATCH with the sweep row, or MISMATCH with what you found
2  apply the cheapest move that fits (S before M); L only as a gap line
3  one draft PR per target repo; then the return file
stop rule   a row you cannot check is returned VOID or BLOCKED with what was tried; NONE_FOUND is a result
```

## Return

```text
return      repo access: one draft PR per target repo (branch <agent>/wo/wo-currency1b), then a PR into
            JinnZ2/JinnZ2 adding ONLY dispatch/returns/WO-CURRENCY1B/<Family>.md listing each target PR, row by row:
            row · move · PR link · read depth · MATCH/MISMATCH with the sweep row · not checked.
            Every commit carries:
              Agent: <system name>
              Model: <model and version as you state it>
              Session: <session link or id, or none>
              Based-on: <sha you started from>
              Operator: the owner
no access   ONE self-contained file the owner saves as WO-CURRENCY1B_<Family>.md: the five lines above at top,
            then per row the exact text you would add and where. A repo agent files it.
            Everything comes back as one copyable unit: one document, one .zip, or one code block.
review      Gemini look: check each target PR against R1-R5 and its row; REVIEW_PASS / REVIEW_FAIL per PR in
            dispatch/returns/WO-CURRENCY1B/REVIEW-<Family>.md
```
