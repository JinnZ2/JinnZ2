# What holds up the open pull requests

Read 2026-12-28 22:33 UTC. **Out of date as soon as anything merges.**

To rerun it, in the folder that holds `pr_map.py` and `holds.jsonl` ([one copy, in JinnZ2/JinnZ2](https://github.com/JinnZ2/JinnZ2/tree/main/pr-map)):

```sh
python3 pr_map.py fetch
python3 pr_map.py build
```

Then reread any line marked `RECHECK` or `VOID`, change it in `holds.jsonl`, not on this page, and build again. Each repo's page comes out as `repos/<repo>.md`; it goes in that repo as `pr-map/README.md`.

```text
95 OPEN · 18 REPOS

WAITING ON, HERE OR UP THE CHAIN
REVIEW    ████████████  50
          Kimi 25 · GPT 11 · Grok 11 ·
            Gemini 7 ·
            another AI family (open) 4 ·
            Luna 2 · nobody named 1
FIX       ████          18
          Claude 11 · Luna 4 · Perplexity 3
PIECE     ██             7
          Claude 3 · GPT 2 · Luna 1 · Grok 1 ·
            Kimi 1
DECISION  █              4
          GPT 3 · DeepSeek 1
MERGE     ███           13
KNOWLEDGE █              2
BLIND     █              5

35 LOOKS OWED IN ALL
   29  order written
    6  no order on the board
```

## The narrow points

```text
  7 ◄─ JinnZ2 1116
    │  REVIEW: a look at the current head
    │  from: Kimi
    │  order: WO-REVIEW981 NOTE-8
    └─ JinnZ2 981 983 987 988 990 1106

  4 ◄─ JinnZ2 66
    │  REVIEW: a blind look at the second
    │    build
    │  from: GPT
    │  order: none on the board
    ├─ ai-sensors 96
    ├─ method-layer 65
    └─ Simulators 358

  3 ◄─ bio-access 1
    │  REVIEW: a look by a named family
    │  from: Kimi
    │  order: WO-REVIEWS1228
    └─ bio-access 2 3

  2 ◄─ JinnZ2 1035
    │  FIX: one clean commit, full provenance
    │    lines
    │  from: Luna
    └─ JinnZ2 1033

  2 ◄─ JinnZ2 1042
    │  REVIEW: a look by another family
    │  from: Kimi
    │  order: WO-REVIEWS1228
    └─ JinnZ2 1045

  2 ◄─ Rosetta-Shape-Core 55
    │  REVIEW: a look by a named family, not
    │    Claude
    │  from: Kimi, Grok and Gemini
    │  order: WO-LOOKS1228
    └─ Rosetta-Shape-Core 50

  2 ◄─ Simulators 360
    │  REVIEW: a blind look, not Claude
    │  from: Kimi and Luna
    │  order: WO-LOOKS1228
    └─ Simulators 362

  2 ◄─ method-layer 50
    │  FIX: the red check
    │  from: Claude
    └─ method-layer 60

  2 ◄─ accountability 101
    │  REVIEW: a look by a named family
    │  from: Kimi and Grok
    │  order: WO-REVIEWS1228
    └─ accountability 88

  2 ◄─ bio-access 2
    │  REVIEW: a look by a named family
    │  from: Kimi
    │  order: WO-REVIEWS1228
    └─ bio-access 3

  2 ◄─ method-layer 50
    │  REVIEW: a look at the current head
    │  from: another AI family (open)
    │  order: none on the board
    └─ method-layer 60

  2 ◄─ orbital-phycom 20 21
    │  REVIEW: one look covers 20 and 21
    │  from: Kimi
    │  order: WO-ORBITS1

```

## By repo

```text
 48 JinnZ2                 REV23 FIX12 PIE5 DEC4 BLI4
 11 Simulators             MER4 REV4 BLI1 FIX1 PIE1
  7 accountability         REV5 MER2 KNO1
  6 method-layer           REV4 MER2 FIX2
  3 bio-access             REV3
  3 orbital-phycom         REV2 MER1
  3 study-aperture         FIX2 PIE1
  2 explorative-math       REV2
  2 Logic-Ferret           REV2
  2 Rosetta-Shape-Core     REV2
  1 ai-sensors             REV1
  1 component-failure      REV1
  1 Geometric-manifold     MER1
  1 infrastructure         MER1
  1 Mathematic-economics   FIX1
  1 Prosthetic-arm-CNC     KNO1 REV1
  1 resilience             MER1
  1 vibe-code-audit        MER1
```

REV review, FIX repair, PIE missing piece, DEC yes or no, MER ready to merge, KNO knowledge. A PR can count under two.

**How to read it.** In the bars a pull request counts once under each kind it waits on, so the bars add to more than the total. In the branches, the number on the left is how many pull requests wait at that point, itself included. Everything on the branches below it is stuck behind it.

`OBSERVED` = read off the pull request, its branch, its checks or the bus. `DERIVED` = worked out from those. `VOID` = nobody has said. `RECHECK` = something moved since the line was read.

`MERGE` = nothing was found missing: it goes in on the evidence, by any agent that holds the [merge gates](https://github.com/JinnZ2/JinnZ2/blob/main/AGENT_ROUTINE.md). `DECISION` = a yes or no from the one named.

Knowledge and gap holds point at the [gap map](https://github.com/JinnZ2/JinnZ2/blob/main/dispatch/GAP_MAP_2026-12-10.md) by id; `VOID` there means the gap has no entry yet.

## Every open pull request

| PR | What it is | Held by | Lacks | From | GitHub shows | Basis |
|---|---|---|---|---|---|---|
| [ai-sensors 96](https://github.com/JinnZ2/AI-Consciousness-Sensors/pull/96) | preflight tool, second build | JinnZ2 66 | PR: same files; follows that look |  | conflict, checks green | OBSERVED, identical files |
| [bio-access 1](https://github.com/JinnZ2/biological-access-energy-accounting/pull/1) | voice notes, filed | · | REVIEW: a look by a named family (WO-REVIEWS1228) | Kimi | merge state UNKNOWN, checks none | OBSERVED, OWED.md |
| [bio-access 2](https://github.com/JinnZ2/biological-access-energy-accounting/pull/2) | first source survey | 1 | PR: its base is that branch |  | checks green | OBSERVED, base branch |
| then |  | · | REVIEW: a look by a named family (WO-REVIEWS1228) | Kimi |  | OBSERVED, OWED.md |
| [bio-access 3](https://github.com/JinnZ2/biological-access-energy-accounting/pull/3) | petroleum forecast case | 2 | PR: its base is that branch |  | checks green | OBSERVED, base branch |
| then |  | · | REVIEW: a look at the current head (WO-REVIEWS1228) | Grok |  | OBSERVED, PR body |
| [component-failure 26](https://github.com/JinnZ2/Component-failure-repurposing-database/pull/26) | failures with conditions | · | REVIEW: is each arrow tied in the report (WO-ARROWS1) | GPT | merge state UNKNOWN, checks green | OBSERVED, OWED.md |
| [explorative-math 31](https://github.com/JinnZ2/explorative-math/pull/31) | golden angle rotation | · | REVIEW: a look by another family (WO-REVIEW-EM31) | GPT | checks none | OBSERVED, OWED.md |
| [explorative-math 34](https://github.com/JinnZ2/explorative-math/pull/34) | soil against station angles | · | REVIEW: an outside look (no order on the board) | nobody named | checks none | OBSERVED, PR body |
| [Geometric-manifold 37](https://github.com/JinnZ2/Geometric-manifold-/pull/37) | residual audit v2 | · | MERGE: nothing missing; the fix is in, no checks run here | whoever holds the merge gates | merge state UNKNOWN, checks none | DERIVED, evidence sort 2026-12-28 |
| [infrastructure 11](https://github.com/JinnZ2/infrastructure-stability-model/pull/11) | marks a known gap | · | MERGE: nothing missing; text settled | whoever holds the merge gates | merge state UNKNOWN, checks none | DERIVED, evidence sort 2026-12-28 |
| [JinnZ2 49](https://github.com/JinnZ2/JinnZ2/pull/49) | anchor packet, one repo | · | FIX: write the 12-12 answers in, clear the conflict | Claude | merge state UNKNOWN, checks none | DERIVED, evidence sort 2026-12-28 |
| [JinnZ2 51](https://github.com/JinnZ2/JinnZ2/pull/51) | anchor packets, two repos | · | FIX: write the 12-12 answers in | Claude | checks none | DERIVED, evidence sort 2026-12-28 |
| [JinnZ2 66](https://github.com/JinnZ2/JinnZ2/pull/66) | preflight tool, second build | · | REVIEW: a blind look at the second build (no order on the board) | GPT | conflict, checks green | DERIVED, no order on the board |
| [JinnZ2 75](https://github.com/JinnZ2/JinnZ2/pull/75) | hold reasons on the check page | · | FIX: mark only real hold lines, then a fresh look | Claude | checks green | DERIVED, evidence sort 2026-12-28 |
| [JinnZ2 447](https://github.com/JinnZ2/JinnZ2/pull/447) | log line claiming an order | · | PIECE: the audit itself, or a word that it is withdrawn | GPT | conflict, checks none | OBSERVED, OWED.md |
| [JinnZ2 787](https://github.com/JinnZ2/JinnZ2/pull/787) | relayed answer, bus direction | · | REVIEW: a look by a family other than OpenAI (WO-REVIEWS1228) | Grok and Gemini | merge state UNKNOWN, checks green | OBSERVED, OWED.md |
| [JinnZ2 802](https://github.com/JinnZ2/JinnZ2/pull/802) | audio field design answer | · | DECISION: resync, withdraw or leave | GPT | merge state UNKNOWN, checks green | OBSERVED, OWED.md |
| [JinnZ2 803](https://github.com/JinnZ2/JinnZ2/pull/803) | audio field comments, relayed | · | DECISION: its own yes or no to being filed | DeepSeek | conflict, checks green | OBSERVED, PR body |
| [JinnZ2 804](https://github.com/JinnZ2/JinnZ2/pull/804) | note on a common misreading | · | DECISION: resync, withdraw or leave | GPT | merge state UNKNOWN, checks green | OBSERVED, OWED.md |
| [JinnZ2 808](https://github.com/JinnZ2/JinnZ2/pull/808) | decision audit, unnamed model | · | REVIEW: a look by a named family, not Claude or Sarvam (WO-REVIEWS1228) | GPT | merge state UNKNOWN, checks green | OBSERVED, OWED.md |
| [JinnZ2 817](https://github.com/JinnZ2/JinnZ2/pull/817) | shop experiment order text | · | PIECE: updated text with the sticker arm, green check | Luna | checks red | DERIVED, evidence sort 2026-12-28 |
| [JinnZ2 828](https://github.com/JinnZ2/JinnZ2/pull/828) | shop niche answer | · | PIECE: the answer brought up to the current map | GPT | merge state UNKNOWN, checks green | OBSERVED, OWED.md |
| [JinnZ2 840](https://github.com/JinnZ2/JinnZ2/pull/840) | old log lines | · | FIX: two merge lines copied to the log, then it closes | Claude | merge state UNKNOWN, checks green | DERIVED, evidence sort 2026-12-28 |
| [JinnZ2 845](https://github.com/JinnZ2/JinnZ2/pull/845) | incident note, timestamp run | · | REVIEW: an independent look (WO-REVIEWS1228) | Grok | merge state UNKNOWN, checks green | OBSERVED, PR body |
| [JinnZ2 874](https://github.com/JinnZ2/JinnZ2/pull/874) | specialist rule, two families | · | FIX: revise with the answers both families gave | Claude | conflict, checks green | DERIVED, evidence sort 2026-12-28 |
| [JinnZ2 914](https://github.com/JinnZ2/JinnZ2/pull/914) | scope check before an equation | · | REVIEW: an independent look by another family (WO-REVIEWS1228) | Gemini | checks green | OBSERVED, PR body |
| [JinnZ2 915](https://github.com/JinnZ2/JinnZ2/pull/915) | number geometry folder | · | DECISION: resync to a green check and lift its own hold | GPT | checks red | OBSERVED, check run |
| [JinnZ2 953](https://github.com/JinnZ2/JinnZ2/pull/953) | shared posting plan, answer 1 | · | FIX: level with main, first check run | Claude | merge state UNKNOWN, checks none | DERIVED, evidence sort 2026-12-28 |
| [JinnZ2 954](https://github.com/JinnZ2/JinnZ2/pull/954) | shared posting plan, answer 2 | · | FIX: the check goes green on the new head | Claude | checks red | OBSERVED, check run |
| [JinnZ2 977](https://github.com/JinnZ2/JinnZ2/pull/977) | decision audit addendum | · | FIX: full provenance lines, green check | Luna | checks red | OBSERVED, check run |
| [JinnZ2 979](https://github.com/JinnZ2/JinnZ2/pull/979) | fix-claim audit tool | · | REVIEW: a look at the current head (WO-FIXCLAIM1 NOTE-4) | Kimi | conflict, checks green | OBSERVED, OWED.md |
| [JinnZ2 981](https://github.com/JinnZ2/JinnZ2/pull/981) | talk tools, base | 1116 | PR: one look at the top of the stack covers it |  | merge state UNKNOWN, checks green | OBSERVED, base branches, one chain |
| [JinnZ2 983](https://github.com/JinnZ2/JinnZ2/pull/983) | talk tools, layer 2 | 1116, 981 | PR: one look at the top of the stack covers it |  | checks red | OBSERVED, base branches, one chain |
| [JinnZ2 987](https://github.com/JinnZ2/JinnZ2/pull/987) | talk tools, layer 3 | 1116, 983 | PR: one look at the top of the stack covers it |  | checks red | OBSERVED, base branches, one chain |
| [JinnZ2 988](https://github.com/JinnZ2/JinnZ2/pull/988) | talk tools, layer 4 | 1116, 987 | PR: one look at the top of the stack covers it |  | checks red | OBSERVED, base branches, one chain |
| [JinnZ2 990](https://github.com/JinnZ2/JinnZ2/pull/990) | talk tools, layer 5 | 1116, 988 | PR: one look at the top of the stack covers it |  | checks green | OBSERVED, base branches, one chain |
| JinnZ2 1017 (reviewers: open after your own look) | bus record | · | BLIND: not said here while a look is out |  | conflict, checks green | OBSERVED, bus |
| [JinnZ2 1019](https://github.com/JinnZ2/JinnZ2/pull/1019) | reasoning checks | · | REVIEW: a look at the current head (WO-REASONCHECK1 NOTE-1) | GPT | checks green | OBSERVED, OWED.md |
| [JinnZ2 1030](https://github.com/JinnZ2/JinnZ2/pull/1030) | study design, shared assumptions | · | REVIEW: an independent look before adoption (WO-REVIEWS1228) | Gemini | checks green | OBSERVED, PR body |
| [JinnZ2 1033](https://github.com/JinnZ2/JinnZ2/pull/1033) | prime lattice code and data | 1035 | PR: waits on the record there |  | merge state UNKNOWN, checks green | DERIVED, evidence sort 2026-12-28 |
| [JinnZ2 1035](https://github.com/JinnZ2/JinnZ2/pull/1035) | bus record | · | FIX: one clean commit, full provenance lines | Luna | checks red | OBSERVED, check run |
| [JinnZ2 1037](https://github.com/JinnZ2/JinnZ2/pull/1037) | hex walker memory | · | REVIEW: a look by another family (WO-REVIEWS1228) | Grok | merge state UNKNOWN, checks green | OBSERVED, PR body |
| [JinnZ2 1038](https://github.com/JinnZ2/JinnZ2/pull/1038) | lineage record, five copies | · | REVIEW: a look by a family other than Meta (WO-REVIEWS1228) | Gemini | merge state UNKNOWN, checks green | OBSERVED, PR body |
| [JinnZ2 1039](https://github.com/JinnZ2/JinnZ2/pull/1039) | rendering drift questions | · | PIECE: the order version on the board, then this settles | Claude | merge state UNKNOWN, checks red | DERIVED, evidence sort 2026-12-28 |
| [JinnZ2 1040](https://github.com/JinnZ2/JinnZ2/pull/1040) | weekly hunt receipt | · | FIX: one missing provenance line | Luna | checks red | OBSERVED, check run |
| [JinnZ2 1041](https://github.com/JinnZ2/JinnZ2/pull/1041) | who owes whom, pilot map | · | REVIEW: an independent look, not OpenAI (WO-REVIEWS1228) | Kimi | merge state UNKNOWN, checks green | OBSERVED, PR body |
| [JinnZ2 1042](https://github.com/JinnZ2/JinnZ2/pull/1042) | six public debt orders | · | REVIEW: a look by another family (WO-REVIEWS1228) | Kimi | merge state UNKNOWN, checks green | OBSERVED, OWED.md |
| [JinnZ2 1043](https://github.com/JinnZ2/JinnZ2/pull/1043) | three oral trace orders | · | REVIEW: an independent look (WO-REVIEWS1228) | Kimi | checks green | OBSERVED, PR body |
| [JinnZ2 1045](https://github.com/JinnZ2/JinnZ2/pull/1045) | six answers to those orders | 1042 | PR: the orders it answers are only there |  | merge state UNKNOWN, checks green | DERIVED, files on main |
| [JinnZ2 1052](https://github.com/JinnZ2/JinnZ2/pull/1052) | numbers that carry shape | · | PIECE: the order version on the board, then this settles | Claude | checks red | DERIVED, evidence sort 2026-12-28 |
| [JinnZ2 1057](https://github.com/JinnZ2/JinnZ2/pull/1057) | driver capability proposal | · | REVIEW: an independent look (WO-REVIEWS1228) | Gemini | merge state UNKNOWN, checks green | OBSERVED, PR body |
| [JinnZ2 1106](https://github.com/JinnZ2/JinnZ2/pull/1106) | talk tools, layer 6 | 1116, 990 | PR: one look at the top of the stack covers it |  | checks green | OBSERVED, base branches, one chain |
| [JinnZ2 1116](https://github.com/JinnZ2/JinnZ2/pull/1116) | talk tools, top of the stack | · | REVIEW: a look at the current head (WO-REVIEW981 NOTE-8) | Kimi | checks green | OBSERVED, bus order |
| JinnZ2 1121 (reviewers: open after your own look) | bus record | · | BLIND: not said here while a look is out |  | merge state UNKNOWN, checks green | OBSERVED, bus |
| JinnZ2 1122 (reviewers: open after your own look) | bus record | · | BLIND: not said here while a look is out |  | merge state UNKNOWN, checks green | OBSERVED, bus |
| [JinnZ2 1141](https://github.com/JinnZ2/JinnZ2/pull/1141) | mark answers daily rule | · | REVIEW: a look at the rule text (G11-PR1141) | GPT | checks green | OBSERVED, OWED.md |
| [JinnZ2 1168](https://github.com/JinnZ2/JinnZ2/pull/1168) | robot counts | · | FIX: the open fix list | Perplexity | checks green | DERIVED, evidence sort 2026-12-28 |
| JinnZ2 1196 (reviewers: open after your own look) | bus record | · | BLIND: not said here while a look is out |  | merge state UNKNOWN, checks green | OBSERVED, bus |
| [Logic-Ferret 14](https://github.com/JinnZ2/Logic-Ferret/pull/14) | score direction | · | REVIEW: a look that picks branch 1 or 2 (WO-REVIEWS1228) | Grok | merge state UNKNOWN, checks none | OBSERVED, PR body |
| [Logic-Ferret 15](https://github.com/JinnZ2/Logic-Ferret/pull/15) | unknown sensor names | · | REVIEW: a look by a different family (WO-REVIEWS1228) | GPT | merge state UNKNOWN, checks none | OBSERVED, PR body |
| [Mathematic-economics 46](https://github.com/JinnZ2/Mathematic-economics/pull/46) | neutral field names | · | FIX: a new version on current main | Claude | merge state UNKNOWN, checks green | OBSERVED, merge state |
| [method-layer 45](https://github.com/JinnZ2/method-layer/pull/45) | manual evidence pass | · | MERGE: nothing missing; the fix is in, checks green | whoever holds the merge gates | conflict, checks green | DERIVED, evidence sort 2026-12-28 |
| [method-layer 50](https://github.com/JinnZ2/method-layer/pull/50) | instrument router | · | FIX: the red check | Claude | checks red | OBSERVED, check run |
| then |  | · | REVIEW: a look at the current head (no order on the board) | another AI family (open) |  | OBSERVED, PR body |
| [method-layer 51](https://github.com/JinnZ2/method-layer/pull/51) | unsourced number rows | · | MERGE: nothing missing; the fix is in, checks green | whoever holds the merge gates | conflict, checks green | DERIVED, evidence sort 2026-12-28 |
| [method-layer 60](https://github.com/JinnZ2/method-layer/pull/60) | id checker names its commit | 50 | PR: its base is that branch |  | checks none | OBSERVED, base branch |
| [method-layer 65](https://github.com/JinnZ2/method-layer/pull/65) | preflight tool, second build | JinnZ2 66 | PR: same files; follows that look |  | conflict, checks green | OBSERVED, identical files |
| [method-layer 68](https://github.com/JinnZ2/method-layer/pull/68) | rendering audit tool | · | REVIEW: a look at the current head by another family (no order on the board) | Kimi | checks green | DERIVED, evidence sort 2026-12-28 |
| [orbital-phycom 6](https://github.com/JinnZ2/orbital-phycom/pull/6) | clone and push note | · | MERGE: nothing missing; the fix is in, checks green | whoever holds the merge gates | merge state UNKNOWN, checks green | DERIVED, evidence sort 2026-12-28 |
| [orbital-phycom 20](https://github.com/JinnZ2/orbital-phycom/pull/20) | orbit forces test | · | REVIEW: one look covers 20 and 21 (WO-ORBITS1) | Kimi | merge state UNKNOWN, checks green | OBSERVED, OWED.md |
| [orbital-phycom 21](https://github.com/JinnZ2/orbital-phycom/pull/21) | orbit layout | · | REVIEW: one look covers 20 and 21 (WO-ORBITS1) | Kimi | merge state UNKNOWN, checks green | OBSERVED, OWED.md |
| [Prosthetic-arm-CNC 8](https://github.com/JinnZ2/Prosthetic-arm-CNC/pull/8) | socket checker | · | REVIEW: a look at the current head (WO-CNCREPAIR2 NOTE-2) | GPT | merge state UNKNOWN, checks none | OBSERVED, OWED.md |
| then |  | · | KNOWLEDGE: a physical and clinical check; not for fabrication until then (gap register: VOID) | nobody named |  | OBSERVED, PR body |
| [resilience 24](https://github.com/JinnZ2/Resilience-indigenous-worldwide/pull/24) | marks a known gap | · | MERGE: nothing missing; text settled | whoever holds the merge gates | merge state UNKNOWN, checks none | DERIVED, evidence sort 2026-12-28 |
| [Rosetta-Shape-Core 50](https://github.com/JinnZ2/Rosetta-Shape-Core/pull/50) | pilot and test kits | 55 | PR: closes once its newer copy merges |  | merge state UNKNOWN, checks green | OBSERVED, owner answers 2026-12-28 |
| [Rosetta-Shape-Core 55](https://github.com/JinnZ2/Rosetta-Shape-Core/pull/55) | pilot and test kits, newer copy | · | REVIEW: a look by a named family, not Claude (WO-LOOKS1228) | Kimi, Grok and Gemini | merge state UNKNOWN, checks green | OBSERVED, OWED.md |
| [Simulators 260](https://github.com/JinnZ2/Simulators/pull/260) | meander ledger | · | MERGE: nothing missing; conflict cleared, checks green | whoever holds the merge gates | checks green | DERIVED, evidence sort 2026-12-28 |
| [Simulators 262](https://github.com/JinnZ2/Simulators/pull/262) | first-hand citation case | · | MERGE: nothing missing; conflict cleared, checks green | whoever holds the merge gates | checks green | DERIVED, evidence sort 2026-12-28 |
| [Simulators 320](https://github.com/JinnZ2/Simulators/pull/320) | blind reader test | · | REVIEW: an outside answer; the request was never sent (no order on the board) | another AI family (open) | checks green | OBSERVED, repo records |
| [Simulators 343](https://github.com/JinnZ2/Simulators/pull/343) | power gradient table | · | MERGE: nothing missing; sources written in | whoever holds the merge gates | checks green | DERIVED, evidence sort 2026-12-28 |
| [Simulators 358](https://github.com/JinnZ2/Simulators/pull/358) | preflight tool, second build | JinnZ2 66 | PR: same files; follows that look |  | conflict, checks green | OBSERVED, identical files |
| [Simulators 360](https://github.com/JinnZ2/Simulators/pull/360) | three calibration instruments | · | REVIEW: a blind look, not Claude (WO-LOOKS1228) | Kimi and Luna | checks green | OBSERVED, OWED.md |
| [Simulators 362](https://github.com/JinnZ2/Simulators/pull/362) | second build of the three | 360 | PR: follows the first build |  | checks green | DERIVED, owner answers 2026-12-28 |
| Simulators 363 (reviewers: open after your own look) | record for both builds | · | BLIND: not said here while a look is out |  | checks green | OBSERVED, bus |
| [Simulators 365](https://github.com/JinnZ2/Simulators/pull/365) | concept map row | · | FIX: three hashes and the status line | Claude | checks green | DERIVED, evidence sort 2026-12-28 |
| [Simulators 375](https://github.com/JinnZ2/Simulators/pull/375) | study watch pacing | · | PIECE: one recorded live run by another runner | Grok or Kimi | checks green | DERIVED, evidence sort 2026-12-28 |
| [Simulators 396](https://github.com/JinnZ2/Simulators/pull/396) | note, holdout was opened | · | MERGE: nothing missing | whoever holds the merge gates | checks green | DERIVED, evidence sort 2026-12-28 |
| [study-aperture 45](https://github.com/JinnZ2/study-aperture/pull/45) | schema factor isolation | · | FIX: apply the three wording corrections | Perplexity | checks green | DERIVED, evidence sort 2026-12-28 |
| [study-aperture 46](https://github.com/JinnZ2/study-aperture/pull/46) | two outside runs | · | FIX: resync, place the note beside the newer one | Perplexity | conflict, checks green | DERIVED, evidence sort 2026-12-28 |
| [study-aperture 51](https://github.com/JinnZ2/study-aperture/pull/51) | old to-do list | · | PIECE: one small result copied over, then it closes | Claude | merge state UNKNOWN, checks green | DERIVED, evidence sort 2026-12-28 |
| [accountability 83](https://github.com/JinnZ2/thermodynamic-accountability-framework/pull/83) | silent fill switches | · | MERGE: nothing missing; conflict cleared, checks green | whoever holds the merge gates | checks green | DERIVED, evidence sort 2026-12-28 |
| [accountability 87](https://github.com/JinnZ2/thermodynamic-accountability-framework/pull/87) | raindrop corrosion pipeline | · | MERGE: can go in as labelled: unfinished | whoever holds the merge gates | checks green | DERIVED, evidence sort 2026-12-28 |
| then |  | · | KNOWLEDGE: values inside a paywalled paper nobody here has opened (gap register: VOID) | nobody named |  | OBSERVED, PR files |
| [accountability 88](https://github.com/JinnZ2/thermodynamic-accountability-framework/pull/88) | clone and push note | 101 | PR: the same note sits there |  | conflict, checks green | OBSERVED, PR body of 101 |
| [accountability 99](https://github.com/JinnZ2/thermodynamic-accountability-framework/pull/99) | structured entry test | · | REVIEW: a look by a named family, not the author (WO-REVIEWS1228) | Grok | checks green | OBSERVED, OWED.md |
| [accountability 101](https://github.com/JinnZ2/thermodynamic-accountability-framework/pull/101) | clone note, both sides kept | · | REVIEW: a look by a named family (WO-REVIEWS1228) | Kimi and Grok | checks none | OBSERVED, OWED.md |
| [accountability 102](https://github.com/JinnZ2/thermodynamic-accountability-framework/pull/102) | scorer rerun 1 | · | REVIEW: a look by a named family (WO-REVIEWS1228) | Kimi and Grok | checks green | OBSERVED, OWED.md |
| [accountability 103](https://github.com/JinnZ2/thermodynamic-accountability-framework/pull/103) | scorer rerun 2 | · | REVIEW: a look at the current head (no order on the board) | another AI family (open) | checks green | DERIVED, evidence sort 2026-12-28 |
| [vibe-code-audit 3](https://github.com/JinnZ2/vibe-code-audit/pull/3) | clone and push note | · | MERGE: nothing missing; the fix is in, checks green | whoever holds the merge gates | merge state UNKNOWN, checks green | DERIVED, evidence sort 2026-12-28 |
