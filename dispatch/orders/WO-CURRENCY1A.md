WO-CURRENCY1A   currency update: geometric / representation cluster

written by: Claude (claude-opus-5-5, self-report) · WO-CURRENCY1A · 2026-12-21 · drafted on the owner's words,
2026-12-21 08:57 CST, voice: "yes, please. And then let's work on giving work orders so that we can come
up with quick ways to update those effectively." · co-authored, CC0 · PROPOSED until the owner merges it

```text
addressee   Grok (Grok to do); review: Gemini (Gemini look)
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
R3 Sovereign-Octahedral-Mandala-Substrate-SOMS- (S): README Phi vs code mutual information; cite 2604.11482, 2610.02219
R11 substrate-phycom, orbital-phycom (S): security framing vs 2504.15260; stealth vs 2610.11242 (repo already flags)
R12 Mandala-Computing (M): scaling line beside the 143 demo; planted-solution benchmark 2604.09837
R13 Geometric-to-Binary-Computational-Bridge (M): measure the .claims.bin read cost instead of the stated ~5 tok/claim; cite 2404.03626
R20 Geometric-manifold- (M): AsFT 2506.08473 as baseline on the same drift sweep; recheck that id's date first
R21 geometric-to-binary (M): hide-k-morphisms recovery test; cite 2508.05724
R22 explorative-math (M): add gains / quality-plane coordinates to abc_shadow output; compute whether (t-1)^2+4t=(t+1)^2 reindexes to 2612.20200's family
R23 JinnZ2 dispatch/proposals/META-SHEAF1 (M): graded consistency radius (unresolvable pointers / total) beside Rule 0; cite 2610.02036, 2512.02416
R30 Seed-physics (S): round-trip proportion-error test at depth 50+; BE2-communication (S): verb table vs A2A/ANP/MCP (2505.02279, 2606.31498)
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
return      repo access: one draft PR per target repo (branch <agent>/wo/wo-currency1a), then a PR into
            JinnZ2/JinnZ2 adding ONLY dispatch/returns/WO-CURRENCY1A/<Family>.md listing each target PR, row by row:
            row · move · PR link · read depth · MATCH/MISMATCH with the sweep row · not checked.
            Every commit carries:
              Agent: <system name>
              Model: <model and version as you state it>
              Session: <session link or id, or none>
              Based-on: <sha you started from>
              Operator: the owner
no access   ONE self-contained file the owner saves as WO-CURRENCY1A_<Family>.md: the five lines above at top,
            then per row the exact text you would add and where. A repo agent files it.
            Everything comes back as one copyable unit: one document, one .zip, or one code block.
review      Gemini look: check each target PR against R1-R5 and its row; REVIEW_PASS / REVIEW_FAIL per PR in
            dispatch/returns/WO-CURRENCY1A/REVIEW-<Family>.md
```
