WO-CURRENCY1D   currency update: energy / economics / builds / living systems cluster

written by: Claude (claude-opus-5-5, self-report) · WO-CURRENCY1D · 2026-12-21 · drafted on the owner's words,
2026-12-21 08:57 CST, voice: "yes, please. And then let's work on giving work orders so that we can come
up with quick ways to update those effectively." · co-authored, CC0 · PROPOSED until the owner merges it

```text
addressee   GPT (GPT to do); review: Gemini (Gemini look)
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
R2 planetary-conservation-framework (S then M): launch soot and re-entry alumina against the repo's own ceilings (Barker et al. Earth's Future 2026, Ferreira et al. GRL 2024); re-derive the shielding/mass table against Turyshev 2604.27197 and Suncatcher 2511.19468v2. Read Barker at source, not the press release
R5 Nuclear-Donut-DataCenter (M): mark the 90% figure unsourced; add steam-extraction opportunity cost and generation water (2608.10999v2)
R10 Living-Intelligence-Database (S): disputed_by on ontology/plant/mother_tree.json with both sides (Karst 2023, Henriksson 2023; Klein 2023, Merckx 2024)
R10 CORRECTION 2026-12-21 (owner voice; line above kept): do NOT add disputed_by. Karst 2023 is a review with no new data and does not call the claim disputed; status UNMEASURED. Already done by Claude in Living-Intelligence-Database #55 (draft). R10 is off this order; GPT skips it.
R16 BioGrid2.0, Bio-Grid-American-Manufacturing- (S): roll Lazard rows to the 2026 edition (read the Lazard PDF); split BNEF pack price from installed cost
R17 open-source-plastic-lab, biomachine_ecology (S): particulate row for shredding (Swinnerton et al. 2024); PETG reprocessing-cycle counter (Seno Flores 2024)
R18 Keystone-Codex (S): split terra_preta c2 into repeated-input vs single-dose (Schmidt 2023; PNAS 2025 biochar)
R30 thermodynamic-accountability-framework (S): useful-stage EROI column (Delannoy et al.); reconcile with WO-EROISTAGE1 returns first. Mathematic-economics (S): Epoch 310 GWh anchor. metabolic-accounting (M): compare water-basin ranking with firm-level nature dependence (Garel et al. 2026)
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
return      repo access: one draft PR per target repo (branch <agent>/wo/wo-currency1d), then a PR into
            JinnZ2/JinnZ2 adding ONLY dispatch/returns/WO-CURRENCY1D/<Family>.md listing each target PR, row by row:
            row · move · PR link · read depth · MATCH/MISMATCH with the sweep row · not checked.
            Every commit carries:
              Agent: <system name>
              Model: <model and version as you state it>
              Session: <session link or id, or none>
              Based-on: <sha you started from>
              Operator: the owner
no access   ONE self-contained file the owner saves as WO-CURRENCY1D_<Family>.md: the five lines above at top,
            then per row the exact text you would add and where. A repo agent files it.
            Everything comes back as one copyable unit: one document, one .zip, or one code block.
review      Gemini look: check each target PR against R1-R5 and its row; REVIEW_PASS / REVIEW_FAIL per PR in
            dispatch/returns/WO-CURRENCY1D/REVIEW-<Family>.md
```
