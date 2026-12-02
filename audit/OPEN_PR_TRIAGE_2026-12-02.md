# Open PR triage — 2026-12-02 (PROPOSED)

Snapshot of every open pull request in the JinnZ2 org at 17:05Z, sorted by what it is waiting on. States change as PRs move; the JSON beside this file is the record. Work orders below are addressed to whichever agent picks them up under AGENT_ROUTINE.md.

Counts (updated 17:40Z): BLOCKED 1, CI_FAILING 2, CONFLICT 6, DECIDED_HOLD 1, DRAFT 25, MERGED_TODAY 11, NEEDS_USER 17, NOT_FOR_MERGE 3, STACKED 6

| state | repo | PR | draft | updated | title | why | work order |
|---|---|---|---|---|---|---|---|
| HELD_AS_BRANCH | study-aperture | [#27](https://github.com/JinnZ2/study-aperture/pull/27) |  | 2026-11-11 | Add isolated assessor-reliability pilot: capture, perturbation, blinded review | owner 2026-12-02: hold as a separate independent branch and investigate the schema drift (study-aperture/1 -> /2) with the tools; not merged to main. Earlier: after resync 40/114 pilot tests fail, each side alone passes (Perplexity). | WO-P2 |
| CI_FAILING | Keystone-Codex | [#12](https://github.com/JinnZ2/Keystone-Codex/pull/12) |  | 2026-11-14 | READING_PROTOCOL.md: add "How to read this repo"; README pointer | 2-file docs PR; CI fails on Python 3.8 (3.10/3.12 cancelled); floor decision 2026-11-10 is 3.10 | WO-C2 |
| CI_FAILING | vibe-code-audit | [#3](https://github.com/JinnZ2/vibe-code-audit/pull/3) |  | 2026-11-11 | CLAUDE.md: clone-refspec note | 1-file docs PR; CI fails (1 failure, 2 cancelled); check main | WO-C2 |
| CONFLICT | Living-Intelligence-Database | [#25](https://github.com/JinnZ2/Living-Intelligence-Database/pull/25) |  | 2026-11-24 | Process form (dX/dt), adopted Kimi schemas, reference trace v0.4-v0.6, bee corre | 38 files, 20 commits | WO-C1 |
| CONFLICT | Mathematic-economics | [#46](https://github.com/JinnZ2/Mathematic-economics/pull/46) |  | 2026-11-11 | Remove author characterization; the handle replaces the person | remove author characterization; handle replaces the person | WO-C1 |
| CONFLICT | Rosetta-Shape-Core | [#50](https://github.com/JinnZ2/Rosetta-Shape-Core/pull/50) |  | 2026-11-02 | bin-landing: round-1 PILOT, round 2, scope-stamp test; glyph example 2; weekly t | 40 files, 12 commits | WO-C1 |
| CONFLICT | Simulators | [#249](https://github.com/JinnZ2/Simulators/pull/249) |  | 2026-10-28 | scope-audit-lab + optical-switching: nine work orders (SAL-WO1..5, OSC-WO1..4) | 86 files, 20 commits | WO-C1 |
| CONFLICT | orbital-phycom | [#6](https://github.com/JinnZ2/orbital-phycom/pull/6) |  | 2026-11-11 | CLAUDE.md: clone-refspec note | 1-file clone-refspec note; main may already carry it; main CI failing since 2026-04 (recorded 2026-11-10) | WO-C1 |
| CONFLICT | thermodynamic-accountability-framework | [#88](https://github.com/JinnZ2/thermodynamic-accountability-framework/pull/88) |  | 2026-11-11 | CLAUDE.md: clone-refspec note | 1-file clone-refspec note; main may already carry it | WO-C1 |
| DECIDED_HOLD | orbital-phycom | [#8](https://github.com/JinnZ2/orbital-phycom/pull/8) | y | 2026-11-11 | Relicense to CC0-1.0 (flagged for Kavik: main LICENSE is MIT) | relicense MIT->CC0 held 2026-11-11 until people who downloaded under MIT answer |  |
| DRAFT | JinnZ2 | [#49](https://github.com/JinnZ2/JinnZ2/pull/49) | y | 2026-12-02 | Symbolic-sensor-suite: draft anchor packet (PROPOSED) | draft; author has not marked it ready |  |
| DRAFT | JinnZ2 | [#51](https://github.com/JinnZ2/JinnZ2/pull/51) | y | 2026-12-02 | Queue #2 and #3: draft anchor packets (PROPOSED) | draft; author has not marked it ready |  |
| DRAFT | Logic-Ferret | [#14](https://github.com/JinnZ2/Logic-Ferret/pull/14) | y | 2026-11-20 | C3: invert positive sensors, guard empty scores; fallacy_overlay.assess (needs R | repo attached 2026-12-02 (owner: WO-A1 yes) |  |
| DRAFT | Logic-Ferret | [#15](https://github.com/JinnZ2/Logic-Ferret/pull/15) | y | 2026-11-20 | C3: weight-key table; unknown sensor name raises instead of weight 1.0 | repo attached 2026-12-02 (owner: WO-A1 yes) |  |
| DRAFT | Mathematical-collapse-prevention-model | [#16](https://github.com/JinnZ2/Mathematical-collapse-prevention-model/pull/16) | y | 2026-11-30 | Docs: stated Python floor 3.9 -> 3.10 | repo attached 2026-12-02 (owner: WO-A1 yes) |  |
| DRAFT | PhysicsGuard | [#13](https://github.com/JinnZ2/PhysicsGuard/pull/13) | y | 2026-11-30 | Docs: stated Python floor 3.9 -> 3.10 | repo attached 2026-12-02 (owner: WO-A1 yes) |  |
| DRAFT | Resilience-indigenous-worldwide | [#24](https://github.com/JinnZ2/Resilience-indigenous-worldwide/pull/24) | y | 2026-11-30 | Mark GAP RSA-INTENT-01: undeclared intent read as True (label only) | repo attached 2026-12-02 (owner: WO-A1 yes) |  |
| DRAFT | Simulators | [#260](https://github.com/JinnZ2/Simulators/pull/260) | y | 2026-11-11 | meander-ledger (8-commit branch, opened during cleanup) | draft; author has not marked it ready |  |
| DRAFT | Simulators | [#261](https://github.com/JinnZ2/Simulators/pull/261) | y | 2026-11-12 | divergence-playground C5/C6 (opened during cleanup) | draft; author has not marked it ready |  |
| DRAFT | Simulators | [#262](https://github.com/JinnZ2/Simulators/pull/262) | y | 2026-11-12 | forest-model-ledger: support_match case e (first-hand, not author-written) -- ru | draft; author has not marked it ready |  |
| DRAFT | Simulators | [#320](https://github.com/JinnZ2/Simulators/pull/320) | y | 2026-11-19 | blind-reader-void12: M02 fixture rule includes on-path wrappers under D2 (KC11) | draft; author has not marked it ready |  |
| DRAFT | Simulators | [#342](https://github.com/JinnZ2/Simulators/pull/342) | y | 2026-11-30 | Pre-existing test breaks: cause per failure, local ones repaired | draft; author has not marked it ready |  |
| DRAFT | Simulators | [#343](https://github.com/JinnZ2/Simulators/pull/343) | y | 2026-11-30 | warnings-label-inversion: historical gradient table (power-over <-> get-better) | draft; author has not marked it ready |  |
| DRAFT | independent-audit-private-register | [#2](https://github.com/JinnZ2/independent-audit-private-register/pull/2) | y | 2026-12-02 | Symbolic-sensor-suite precursor session ids (private) | draft; author has not marked it ready |  |
| DRAFT | infrastructure-stability-model | [#11](https://github.com/JinnZ2/infrastructure-stability-model/pull/11) | y | 2026-11-30 | Mark GAP RSA-INTENT-01: undeclared intent read as True (label only) | repo attached 2026-12-02 (owner: WO-A1 yes) |  |
| DRAFT | method-layer | [#45](https://github.com/JinnZ2/method-layer/pull/45) | y | 2026-11-30 | gap-organization: manual 3-month evidence pass + pull.py (PROPOSED lane) | draft; author has not marked it ready |  |
| DRAFT | method-layer | [#46](https://github.com/JinnZ2/method-layer/pull/46) | y | 2026-11-30 | experimental/default-sweep: rerun of the 2026-11-10 default sweep (inventory onl | draft; author has not marked it ready |  |
| DRAFT | method-layer | [#48](https://github.com/JinnZ2/method-layer/pull/48) | y | 2026-11-30 | gap-organization: harvest rerun (5,245 rows) + template fill records for tiers B | draft; author has not marked it ready |  |
| DRAFT | method-layer | [#50](https://github.com/JinnZ2/method-layer/pull/50) | y | 2026-12-02 | instrument-dispatch: event routing over existing instruments + assumption revali | draft; author has not marked it ready |  |
| DRAFT | method-layer | [#51](https://github.com/JinnZ2/method-layer/pull/51) | y | 2026-12-02 | gap-organization: import number-provenance registers (834 searchable rows) | draft; author has not marked it ready |  |
| DRAFT | study-aperture | [#29](https://github.com/JinnZ2/study-aperture/pull/29) | y | 2026-11-11 | Preserve Kimi frontier sweep (2026-11-11) verbatim with citation ledger | draft; author has not marked it ready |  |
| DRAFT | thermodynamic-accountability-framework | [#74](https://github.com/JinnZ2/thermodynamic-accountability-framework/pull/74) | y | 2026-11-10 | Undeclared scope: A/B/C switch crossed with intent switch (branch experiment, de | draft; author has not marked it ready |  |
| DRAFT | thermodynamic-accountability-framework | [#83](https://github.com/JinnZ2/thermodynamic-accountability-framework/pull/83) | y | 2026-11-11 | Silent fills: #77 stage-1 + #81 register + follow-up (collapsed chain, base main | draft; author has not marked it ready |  |
| DRAFT | thermodynamic-accountability-framework | [#87](https://github.com/JinnZ2/thermodynamic-accountability-framework/pull/87) | y | 2026-11-11 | drop-electrification-corrosion (opened from branch during cleanup) | draft; author has not marked it ready |  |
| DRAFT | vibe-code-audit | [#6](https://github.com/JinnZ2/vibe-code-audit/pull/6) | y | 2026-11-30 | Docs: stated Python floor 3.9 -> 3.10 | repo attached 2026-12-02 (owner: WO-A1 yes) |  |
| MERGED_TODAY | Hardware-Store | [#4](https://github.com/JinnZ2/Hardware-Store/pull/4) |  | 2026-10-15 | docs: add clone refspec guidance | clone-refspec note; merged ba6bcc9 |  |
| MERGED_TODAY | JinnZ2 | [#54](https://github.com/JinnZ2/JinnZ2/pull/54) |  | 2026-12-02 | Number provenance index: study-aperture HELD -> REGISTER_MERGED | tier A, merged 2026-12-02 |  |
| MERGED_TODAY | Mathematic-economics | [#47](https://github.com/JinnZ2/Mathematic-economics/pull/47) |  | 2026-11-11 | CLAUDE.md: clone-refspec note | clone-refspec note; merged 6a10214 |  |
| MERGED_TODAY | Mathematical-collapse-prevention-model | [#13](https://github.com/JinnZ2/Mathematical-collapse-prevention-model/pull/13) |  | 2026-11-11 | CLAUDE.md: clone-refspec note | clone-refspec note; merged 5c255a0 |  |
| MERGED_TODAY | PhysicsGuard | [#10](https://github.com/JinnZ2/PhysicsGuard/pull/10) |  | 2026-11-11 | CLAUDE.md: clone-refspec note | clone-refspec note; merged 6956186 |  |
| MERGED_TODAY | Simulators | [#338](https://github.com/JinnZ2/Simulators/pull/338) |  | 2026-12-02 | known_answer.py: docstring count matches the two pinned failing cases | tier A, merged 2026-12-02 |  |
| MERGED_TODAY | decision-aperture | [#4](https://github.com/JinnZ2/decision-aperture/pull/4) |  | 2026-12-02 | README TOOL_FINDER pointer + CI floor 3.10 (3.10 / 3.12 / current) | tier A, merged 2026-12-02 |  |
| MERGED_TODAY | infrastructure-stability-model | [#7](https://github.com/JinnZ2/infrastructure-stability-model/pull/7) |  | 2026-10-15 | docs: add clone refspec guidance | clone-refspec note; merged 6f1fa94 |  |
| MERGED_TODAY | interdisciplinary-studies | [#6](https://github.com/JinnZ2/interdisciplinary-studies/pull/6) |  | 2026-10-15 | Add approved clone refspec note | clone-refspec note; merged 74ec309 |  |
| MERGED_TODAY | simulation | [#37](https://github.com/JinnZ2/simulation/pull/37) |  | 2026-12-02 | CLAUDE.md: clone-refspec note | tier A, merged 2026-12-02 |  |
| MERGED_TODAY | substrate-phycom | [#6](https://github.com/JinnZ2/substrate-phycom/pull/6) |  | 2026-11-11 | CLAUDE.md: clone-refspec note | clone-refspec note; merged 4ec90a9 |  |
| NEEDS_USER | Geometric-manifold- | [#37](https://github.com/JinnZ2/Geometric-manifold-/pull/37) |  | 2026-11-20 | residual-audit: residual_audit_v2.py (ra.manifest hash chain + channel_scope); n | residual_audit_v2; #39/#40 file sources that #23 links to; order matters | WO-R1 |
| NEEDS_USER | Geometric-manifold- | [#38](https://github.com/JinnZ2/Geometric-manifold-/pull/38) |  | 2026-11-24 | docs/research/deviations: catch matrix + planted-defect spec as received; §12 ap | deviations catch matrix | WO-R1 |
| NEEDS_USER | Geometric-manifold- | [#39](https://github.com/JinnZ2/Geometric-manifold-/pull/39) |  | 2026-11-21 | File the cited sources: Kimi lineage (tool-selection), review2-harness-run, chat | files cited sources | WO-R1 |
| NEEDS_USER | Geometric-manifold- | [#40](https://github.com/JinnZ2/Geometric-manifold-/pull/40) |  | 2026-11-21 | File chat Kimi's 2026-11-21 delivery, the canonical PC response, and chat Claude | files Kimi 11-21 delivery | WO-R1 |
| NEEDS_USER | Mandala-Computing | [#34](https://github.com/JinnZ2/Mandala-Computing/pull/34) |  | 2026-10-27 | Edge-4 3-SAT scaling run + dated scope notes on P=NP claims | 3-SAT scaling run + dated scope notes on P=NP claims | WO-R1 |
| NEEDS_USER | Simulators | [#246](https://github.com/JinnZ2/Simulators/pull/246) |  | 2026-10-27 | reasoning-gate §12: claim() does not read claim text (limit, pinned) | reasoning-gate limit pinned | WO-R1 |
| NEEDS_USER | Simulators | [#248](https://github.com/JinnZ2/Simulators/pull/248) |  | 2026-10-27 | gap_instruments: add limit_basis, CalibrationRecord, ConfoundRecord (co-authored | mirror of method-layer#28 | WO-R1 |
| NEEDS_USER | Simulators | [#329](https://github.com/JinnZ2/Simulators/pull/329) |  | 2026-11-24 | tools: density_vs_closure_sampling.md (PROPOSED method doc) | mirror of method-layer#36 | WO-R1 |
| NEEDS_USER | Simulators | [#330](https://github.com/JinnZ2/Simulators/pull/330) |  | 2026-11-22 | forest-model-ledger/holdout: Phase A (fetch, split, seal) | forest holdout phase A; base of a stacked chain 331-335 | WO-R1 |
| NEEDS_USER | Simulators | [#336](https://github.com/JinnZ2/Simulators/pull/336) |  | 2026-11-24 | audit/gpt_register_2026-11-23: reproduction of R01-R04 (read-only; no merge orde | GPT register R01-R04 reproduction (read-only) | WO-R1 |
| NEEDS_USER | Simulators | [#339](https://github.com/JinnZ2/Simulators/pull/339) |  | 2026-11-24 | forest-model-ledger: toolkit gate for the finder and the sorter (numbers only; n | forest-ledger toolkit gate | WO-R1 |
| NEEDS_USER | biological-access-energy-accounting | [#1](https://github.com/JinnZ2/biological-access-energy-accounting/pull/1) |  | 2026-11-30 | Preserve ChatGPT voice-mode design notes (2026-11-30) | ChatGPT voice-mode notes + 8 screenshots; #2 and #3 are stacked on it | WO-R1 |
| NEEDS_USER | drift-archive-audit | [#11](https://github.com/JinnZ2/drift-archive-audit/pull/11) |  | 2026-11-16 | oral-record case 01 (PROPOSED): reconstruction, holder corrections, rebuild, del | oral-record case 01; publication is under the owner's consent terms, so the owner reads it before merge | WO-R1 |
| NEEDS_USER | method-layer | [#28](https://github.com/JinnZ2/method-layer/pull/28) |  | 2026-10-27 | gap_instruments: add limit_basis, CalibrationRecord, ConfoundRecord to the tools | gap_instruments additions, mirrored with Simulators#248 | WO-R1 |
| NEEDS_USER | method-layer | [#36](https://github.com/JinnZ2/method-layer/pull/36) |  | 2026-11-24 | tools: density_vs_closure_sampling.md (PROPOSED method doc) | method doc, mirrored with Simulators#329; merge as a pair or not at all | WO-R1 |
| NEEDS_USER | study-aperture | [#36](https://github.com/JinnZ2/study-aperture/pull/36) |  | 2026-11-16 | protocols/: explain-then-do protocol (PROPOSED) and 2026-11-16 design note | explain-then-do protocol; repo home was 'not chosen yet' (2026-11-16) | WO-R1 |
| NEEDS_USER | thermodynamic-accountability-framework | [#99](https://github.com/JinnZ2/thermodynamic-accountability-framework/pull/99) |  | 2026-11-30 | Structured-entry v2: registration, run, results (RECOMMEND) | structured-entry v2, labelled RECOMMEND | WO-R1 |
| NOT_FOR_MERGE | Simulators | [#331](https://github.com/JinnZ2/Simulators/pull/331) |  | 2026-11-22 | forest-model-ledger holdout Phase B: predict + seal (not for merge) | holdout seal; title says not for merge |  |
| NOT_FOR_MERGE | Simulators | [#337](https://github.com/JinnZ2/Simulators/pull/337) |  | 2026-11-24 | tools: sensor_coupling_skeleton.md, mirror of method-layer (PROPOSED skeleton; n | mirror of method-layer#37 skeleton |  |
| NOT_FOR_MERGE | method-layer | [#37](https://github.com/JinnZ2/method-layer/pull/37) |  | 2026-11-24 | tools: sensor_coupling_skeleton.md (PROPOSED skeleton; not for merge) | title says not for merge |  |
| STACKED | Simulators | [#332](https://github.com/JinnZ2/Simulators/pull/332) |  | 2026-11-24 | forest-model-ledger/holdout: Phase C (reveal + score) | base claude/forest-holdout-phase-b |  |
| STACKED | Simulators | [#333](https://github.com/JinnZ2/Simulators/pull/333) |  | 2026-11-22 | forest-model-ledger: missing_column_finder (exploratory) | base claude/forest-holdout-phase-c |  |
| STACKED | Simulators | [#334](https://github.com/JinnZ2/Simulators/pull/334) |  | 2026-11-22 | forest-model-ledger: denominator_sorter (exploratory) | base claude/forest-holdout-phase-c |  |
| STACKED | Simulators | [#335](https://github.com/JinnZ2/Simulators/pull/335) |  | 2026-11-24 | forest-model-ledger: B1 climate coverage, next-holdout design (exploratory; not  | base claude/denominator-sorter |  |
| STACKED | biological-access-energy-accounting | [#2](https://github.com/JinnZ2/biological-access-energy-accounting/pull/2) |  | 2026-11-30 | BAEA-001 discovery pass 1 and BAEA-002 measurement invariance | base intake/chatgpt-voice-2026-11-30 (#1) |  |
| STACKED | biological-access-energy-accounting | [#3](https://github.com/JinnZ2/biological-access-energy-accounting/pull/3) |  | 2026-12-01 | BAEA-003 case study: petroleum forecast 2027 (phase 1, A–E; F pending) | base discovery/BAEA-001 (#2) |  |

## Work orders

**WO-P1 (Perplexity, study-aperture #27).** Owner decision 2026-11-11: merge `experimental/assessor-reliability-pilot` as-is; additions in a later, separate PR. Resync on main, run CI, confirm the diff is the pilot only, then merge. Record the merge SHA here.

**WO-P2 (Perplexity, study-aperture #27, owner decision 2026-12-02).** Hold the pilot as an independent branch; do not merge to main. Investigate the schema drift as an experiment: arm A pilot as-is against the validator it was written for (study-aperture/1), arm B fixtures moved to study-aperture/2 against the current validator, arm C pilot as-is against the current validator (the 40 failures). Write the null before running: requiring sources and read depths does not change the pilot's reliability readings between A and B. Record per-claim which arm passes and why; status PROPOSED; results stay on the branch.

**WO-C1 (any agent with access, one PR at a time, one branch each).** Conflicted PRs: Living-Intelligence-Database#25, TAF#88, Rosetta-Shape-Core#50, Simulators#249. For each: list the conflicting paths and what changed on each side since the merge base. Where main already carries the same change (likely TAF#88, the clone-refspec note), report it as SUPERSEDED with the commit that carries it; do not close. Otherwise resolve on a new branch, keeping both sides where they differ (standing rule: branch, don't overwrite), and open it as a draft naming the original PR. No force-push; the original branch stays as it is.

**WO-C2 (any agent, Keystone-Codex#12).** CI fails on Python 3.8; 3.10 and 3.12 were cancelled by fail-fast. Check whether main fails the same way. If it does, the failure is pre-existing: record it and propose the 3.10 floor (owner decision 2026-11-10) as its own PR. Do not change the docs PR.

**WO-R1 (reader, any model; report, change nothing).** For each NEEDS_USER and UNTRIAGED row: five lines — what it changes, what it depends on, its paired PR if any, what the owner must decide, and whether anything newer supersedes it. Mirrored pairs are read together. Output a table the owner can answer one row at a time.

**WO-A1 (done 2026-12-02).** Owner said yes; the 14 repos were attached and their PRs triaged into the states above.

## Work-order execution — 2026-12-02

Manus claims WO-C1, WO-C2 and WO-R1 under the user's work order received at `2026-12-02T11:12:23-06:00`. The four conflict PRs are processed one at a time, in the requested sequence, on distinct new branches. Keystone's docs PR is not modified. The 14 NEEDS_USER rows are reader-only; mirrored pairs are read together. Original snapshot states remain until outcomes are recorded. No owner decision or merge is inferred. Model: unknown.

Execution state: **CLAIMED**. This is a pure index/claim update, not a technical finding or permission to merge the original PRs.
