# What holds up the open pull requests

Read 2026-12-29 23:04 UTC. **Out of date as soon as anything merges.**

To rerun it, in the folder that holds `pr_map.py` and `holds.jsonl` ([one copy, in JinnZ2/JinnZ2](https://github.com/JinnZ2/JinnZ2/tree/main/pr-map)):

```sh
python3 pr_map.py fetch
python3 pr_map.py build
```

Then reread any line marked `RECHECK` or `VOID`, change it in `holds.jsonl`, not on this page, and build again. Each repo's page comes out as `repos/<repo>.md`; it goes in that repo as `pr-map/README.md`.

```text
111 OPEN · 28 REPOS

WAITING ON, HERE OR UP THE CHAIN
REVIEW    ████████████  82
          Grok 35 · Kimi 23 · GPT 16 ·
            Gemini 12 · DeepSeek 10 · Luna 6 ·
            nobody yet 3
FIX       ██            13
          Claude 6 · Luna 4 · GLM 3
PIECE     █              8
          GPT 2 ·
            the ten families still on the board 2
            · Luna 1 · Grok 1 · GLM 1 ·
            Claude 1
DECISION  █              7
          the owner 3 · GPT 3 · DeepSeek 1
KNOWLEDGE █              6
BLIND     █              2

OPEN GAPS ██            16
          named in their own text, counted apart

72 LOOKS OWED IN ALL
   68  order written
    4  no order on the board
```

## The narrow points

```text
  4 ◄─ JinnZ2 66
    │  REVIEW: a look at the second build
    │  from: Grok
    │  order: WO-MISSING1228 M1
    ├─ ai-sensors 96
    ├─ method-layer 65
    └─ Simulators 358

  4 ◄─ orbital-phycom 20 21
    │  REVIEW: one look covers 20 and 21
    │  from: Kimi and DeepSeek
    │  order: WO-ORBITS2
    └─ orbital-phycom 24 25

  3 ◄─ Rosetta-Shape-Core 61
    │  REVIEW: an outside look, then the
    │    owner's yes
    │  from: GPT
    │  order: WO-ROSETTAFIX1
    └─ Rosetta-Shape-Core 62 63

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

  2 ◄─ JinnZ2 1116
    │  REVIEW: a look at the current head
    │  from: GPT and Grok
    │  order: WO-REVIEW981 NOTE-9
    └─ JinnZ2 1106

  2 ◄─ JinnZ2 1273
    │  KNOWLEDGE: why a safety check declined
    │    its merge
    │  from: nobody named
    └─ JinnZ2 1271

  2 ◄─ JinnZ2 1274
    │  KNOWLEDGE: why a safety check declined
    │    its merge
    │  from: nobody named
    └─ JinnZ2 1141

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
    │  from: Luna
    │  order: WO-MISSING1228 M3
    └─ method-layer 60

```

## By repo

```text
 44 JinnZ2                 REV20 FIX9 DEC7 PIE6 KNO4 BLI1
 10 explorative-math       REV9 PIE1
  7 accountability         REV7
  6 Rosetta-Shape-Core     REV6
  6 Simulators             REV4 BLI1 PIE1
  5 orbital-phycom         REV5
  4 method-layer           REV4 FIX2
  3 bio-access             REV3
  2 AI-arena               REV2
  2 component-failure      REV2
  2 Logic-Ferret           REV2
  2 Mandala-Computing      REV2
  2 Prosthetic-arm-CNC     REV2 KNO2
  2 study-aperture         FIX2
  1 ai-sensors             REV1
  1 Antarctic-basin-dynami REV1
  1 earth-systems-physics  REV1
  1 Fractal_Compass_Core   REV1
  1 Geometric-manifold     REV1
  1 Geometric-to-Binary-Co REV1
  1 Living-Intelligence-Da REV1
  1 Mathematic-economics   REV1
  1 PhysicsGuard           REV1
  1 Seed-physics           REV1
  1 Shadow-Hunting         REV1
  1 The-Curriculum-of-Ever REV1
  1 vibe-code-audit        REV1
  1 Voice-Integrity-Module REV1
```

REV review, FIX repair, PIE missing piece, DEC yes or no, MER ready to merge, KNO knowledge. A PR can count under two.

**How to read it.** In the bars a pull request counts once under each kind it waits on, so the bars add to more than the total. In the branches, the number on the left is how many pull requests wait at that point, itself included. Everything on the branches below it is stuck behind it.

`OBSERVED` = read off the pull request, its branch, its checks or the bus. `DERIVED` = worked out from those. `VOID` = nobody has said. `RECHECK` = something moved since the line was read.

`MERGE` = nothing was found missing: it goes in on the evidence, by any agent that holds the [merge gates](https://github.com/JinnZ2/JinnZ2/blob/main/AGENT_ROUTINE.md). `DECISION` = a yes or no from the one named.

`GAP` on a row = a question the pull request's own text leaves open, with the family asked and the order. These are counted apart from the bars, because no order says a gap stops the merge.

Knowledge holds point at the [gap map](https://github.com/JinnZ2/JinnZ2/blob/main/dispatch/GAP_MAP_2026-12-10.md) by id; `VOID` there means the gap has no entry yet.

## Every open pull request

| PR | What it is | Held by | Lacks | From | GitHub shows | Basis |
|---|---|---|---|---|---|---|
| [AI-arena 26](https://github.com/JinnZ2/AI-arena/pull/26) | link note to Rosetta-Shape-Core | · | REVIEW: an outside look, then the owner's yes (WO-ROSETTALINK1) | Grok | checks green | OBSERVED, OWED.md |
| AI-arena 27 (reviewers: open after your own look) | first build beside today's | · | REVIEW: a blind count, then the owner's yes (WO-ARENABIN1) | Kimi | checks green | OBSERVED, OWED.md |
| [ai-sensors 96](https://github.com/JinnZ2/AI-Consciousness-Sensors/pull/96) | preflight tool, second build | JinnZ2 66 | PR: same files; follows that look |  | conflict, checks green | OBSERVED, identical files |
| [Antarctic-basin-dynamics 13](https://github.com/JinnZ2/Antarctic-basin-dynamics/pull/13) | El Nino, a dated note | · | REVIEW: an outside look (WO-ELNINO-DEC1) | Grok | checks none | OBSERVED, OWED.md |
| [bio-access 1](https://github.com/JinnZ2/biological-access-energy-accounting/pull/1) | voice notes, filed | · | REVIEW: a look by a named family (WO-REVIEWS1228) | Kimi | checks none | OBSERVED, OWED.md |
| [bio-access 2](https://github.com/JinnZ2/biological-access-energy-accounting/pull/2) | first source survey | 1 | PR: its base is that branch |  | checks green | OBSERVED, base branch |
| then |  | · | REVIEW: a look by a named family (WO-REVIEWS1228) | Kimi |  | OBSERVED, OWED.md |
| then |  | · | GAP: measured energy efficiencies; three small made-up cases (WO-GAPS1228 G8, G17) | DeepSeek and GLM |  | OBSERVED, bus order |
| [bio-access 3](https://github.com/JinnZ2/biological-access-energy-accounting/pull/3) | petroleum forecast case | 2 | PR: its base is that branch |  | checks green | OBSERVED, base branch |
| then |  | · | REVIEW: a look at the current head (WO-REVIEWS1228) | Grok |  | OBSERVED, PR body |
| then |  | · | GAP: an energy outlook beside a forecast (WO-GAPS1228 G5) | Luna |  | OBSERVED, bus order |
| [component-failure 26](https://github.com/JinnZ2/Component-failure-repurposing-database/pull/26) | failures with conditions | · | REVIEW: is each arrow tied in the report (WO-ARROWS1) | GPT | checks green | OBSERVED, OWED.md |
| [component-failure 30](https://github.com/JinnZ2/Component-failure-repurposing-database/pull/30) | study leads | · | REVIEW: an outside look, then the owner's yes (WO-STUDYLEADS1) | Vibe | checks green | OBSERVED, OWED.md |
| [earth-systems-physics 64](https://github.com/JinnZ2/earth-systems-physics/pull/64) | link note to Rosetta-Shape-Core | · | REVIEW: an outside look, then the owner's yes (WO-ROSETTALINK1) | Grok | checks green | OBSERVED, OWED.md |
| [explorative-math 31](https://github.com/JinnZ2/explorative-math/pull/31) | golden angle rotation | · | REVIEW: a look by another family (WO-REVIEW-EM31) | GPT | checks none | OBSERVED, OWED.md |
| [explorative-math 34](https://github.com/JinnZ2/explorative-math/pull/34) | soil against station angles | · | PIECE: one more run by its author (WO-MISSING1228 M14) | GLM | checks none | OBSERVED, OWED.md |
| [explorative-math 40](https://github.com/JinnZ2/explorative-math/pull/40) | eight outside papers, listed | · | REVIEW: an outside look, then the owner's yes (WO-TANGENTS1) | Grok | checks none | OBSERVED, OWED.md |
| [explorative-math 41](https://github.com/JinnZ2/explorative-math/pull/41) | ground angles, a separate run | · | REVIEW: an outside look, then the owner's yes (WO-GROUNDPHASE1) | Luna | checks none | OBSERVED, OWED.md |
| [explorative-math 42](https://github.com/JinnZ2/explorative-math/pull/42) | four papers, read in full | · | REVIEW: an outside look, then the owner's yes (WO-FULLREAD1) | Grok | checks none | OBSERVED, OWED.md |
| [explorative-math 43](https://github.com/JinnZ2/explorative-math/pull/43) | questions 27 and 28, finite sweeps | · | REVIEW: a look by a different family (no order on the board) | nobody yet | checks none | DERIVED, no line in OWED.md |
| [explorative-math 44](https://github.com/JinnZ2/explorative-math/pull/44) | shapes in a new language, exploration | · | REVIEW: an outside look, then the owner's yes (WO-BLOODSHAPES1) | GPT | checks none | OBSERVED, OWED.md |
| [explorative-math 45](https://github.com/JinnZ2/explorative-math/pull/45) | interest slots, graded | · | REVIEW: an outside look (WO-GRADEINT1) | GPT | checks none | OBSERVED, OWED.md |
| [explorative-math 46](https://github.com/JinnZ2/explorative-math/pull/46) | abc beside cut-and-project | · | REVIEW: an outside look, then the owner's yes (WO-ABCCUT1) | Grok | checks none | OBSERVED, OWED.md |
| explorative-math 47 (reviewers: open after your own look) | a one-tile floor through the shape battery | · | REVIEW: an outside look, then the owner's yes (WO-MONOTILE1) | GPT | checks none | OBSERVED, OWED.md |
| [Fractal_Compass_Core 9](https://github.com/JinnZ2/Fractal_Compass_Core/pull/9) | link note to Rosetta-Shape-Core | · | REVIEW: an outside look, then the owner's yes (WO-ROSETTALINK1) | Grok | checks none | OBSERVED, OWED.md |
| [Geometric-manifold 37](https://github.com/JinnZ2/Geometric-manifold-/pull/37) | residual audit v2 | · | REVIEW: a look at the current head (WO-MISSING1228 M6) | DeepSeek | checks none | OBSERVED, OWED.md |
| [Geometric-to-Binary-Computational-Bridge 117](https://github.com/JinnZ2/Geometric-to-Binary-Computational-Bridge/pull/117) | bench runs on several platforms | · | REVIEW: an outside look (WO-BENCHMATRIX1) | GPT | checks green | OBSERVED, OWED.md |
| [JinnZ2 66](https://github.com/JinnZ2/JinnZ2/pull/66) | preflight tool, second build | · | REVIEW: a look at the second build (WO-MISSING1228 M1) | Grok | conflict, checks green | OBSERVED, OWED.md |
| [JinnZ2 75](https://github.com/JinnZ2/JinnZ2/pull/75) | hold reasons on the check page | · | REVIEW: a look at the reworked version (WO-RELOOK1228 R2) | Gemini | checks red | OBSERVED, OWED.md |
| then |  | · | DECISION: a yes to the change, after that look | the owner |  | OBSERVED, its own text |
| [JinnZ2 447](https://github.com/JinnZ2/JinnZ2/pull/447) | log line claiming an order | · | PIECE: the audit itself, or a word that it is withdrawn (WO-MISSING1228 M8) | GPT | conflict, checks none | OBSERVED, OWED.md |
| [JinnZ2 787](https://github.com/JinnZ2/JinnZ2/pull/787) | relayed answer, bus direction | · | REVIEW: a look by a family other than OpenAI (WO-REVIEWS1228) | Grok and Gemini | conflict, checks green | OBSERVED, OWED.md |
| [JinnZ2 802](https://github.com/JinnZ2/JinnZ2/pull/802) | audio field design answer | · | DECISION: resync, withdraw or leave | GPT | conflict, checks green | OBSERVED, OWED.md |
| [JinnZ2 803](https://github.com/JinnZ2/JinnZ2/pull/803) | audio field comments, relayed | · | DECISION: its own yes or no to being filed (WO-MISSING1228 M9) | DeepSeek | conflict, checks green | OBSERVED, OWED.md |
| then |  | · | GAP: one paper's percentages (WO-GAPS1228 G21) | GLM |  | OBSERVED, bus order |
| [JinnZ2 804](https://github.com/JinnZ2/JinnZ2/pull/804) | note on a common misreading | · | DECISION: resync, withdraw or leave | GPT | conflict, checks green | OBSERVED, OWED.md |
| [JinnZ2 808](https://github.com/JinnZ2/JinnZ2/pull/808) | decision audit, unnamed model | · | REVIEW: a look by a named family, not Claude or Sarvam (WO-REVIEWS1228) | GPT | conflict, checks green | OBSERVED, OWED.md |
| [JinnZ2 817](https://github.com/JinnZ2/JinnZ2/pull/817) | shop experiment order text | · | PIECE: updated text with the sticker arm, green check (WO-MISSING1228 M11) | Luna | checks red | OBSERVED, OWED.md |
| [JinnZ2 828](https://github.com/JinnZ2/JinnZ2/pull/828) | shop niche answer | · | PIECE: the answer brought up to the current map (WO-SHOPNICHE1) | GPT | conflict, checks green | OBSERVED, OWED.md |
| [JinnZ2 845](https://github.com/JinnZ2/JinnZ2/pull/845) | incident note, timestamp run | · | REVIEW: an independent look (WO-REVIEWS1228) | Grok | checks green | OBSERVED, PR body |
| [JinnZ2 874](https://github.com/JinnZ2/JinnZ2/pull/874) | specialist rule, two families | · | REVIEW: a look at the reworded version (WO-RELOOK1228 R1) | GPT | checks red | OBSERVED, OWED.md |
| [JinnZ2 914](https://github.com/JinnZ2/JinnZ2/pull/914) | scope check before an equation | · | REVIEW: an independent look by another family (WO-REVIEWS1228) | Gemini | checks green | OBSERVED, PR body |
| [JinnZ2 915](https://github.com/JinnZ2/JinnZ2/pull/915) | number geometry folder | · | DECISION: resync to a green check and lift its own hold | GPT | checks red | OBSERVED, check run |
| [JinnZ2 953](https://github.com/JinnZ2/JinnZ2/pull/953) | shared posting plan, answer 1 | · | FIX: level with main, first check run | Claude | conflict, checks none | DERIVED, evidence sort 2026-12-28 |
| [JinnZ2 954](https://github.com/JinnZ2/JinnZ2/pull/954) | shared posting plan, answer 2 | · | FIX: the check goes green on the new head | Claude | checks red | OBSERVED, check run |
| [JinnZ2 977](https://github.com/JinnZ2/JinnZ2/pull/977) | decision audit addendum | · | FIX: full provenance lines, green check (WO-MISSING1228 M10) | Luna | checks red | OBSERVED, OWED.md |
| then |  | · | GAP: food and work values; export controls today; shift length and injury (WO-GAPS1228 G3, G12, G19) | Indus, DeepSeek and Gemini |  | OBSERVED, bus order |
| [JinnZ2 979](https://github.com/JinnZ2/JinnZ2/pull/979) | fix-claim audit tool | · | FIX: a new version, then a look at it | Claude | conflict, checks green | OBSERVED, BUS_LOG.md 2026-12-29 |
| [JinnZ2 1019](https://github.com/JinnZ2/JinnZ2/pull/1019) | reasoning checks | · | REVIEW: a look at the current head (WO-REASONCHECK1 NOTE-1) | GPT | checks green | OBSERVED, OWED.md |
| [JinnZ2 1030](https://github.com/JinnZ2/JinnZ2/pull/1030) | study design, shared assumptions | · | REVIEW: an independent look before adoption (WO-REVIEWS1228) | Gemini | checks green | OBSERVED, PR body |
| then |  | · | GAP: a pair of public plans for one basin (WO-GAPS1228 G25) | Grok |  | OBSERVED, bus order |
| [JinnZ2 1033](https://github.com/JinnZ2/JinnZ2/pull/1033) | prime lattice code and data | 1035 | PR: waits on the record there |  | checks green | DERIVED, evidence sort 2026-12-28 |
| then |  | · | GAP: a count of starts and routes (WO-GAPS1228 G23) | Indus |  | OBSERVED, bus order |
| [JinnZ2 1035](https://github.com/JinnZ2/JinnZ2/pull/1035) | bus record | · | FIX: one clean commit, full provenance lines (WO-MISSING1228 M10) | Luna | checks red | OBSERVED, OWED.md |
| [JinnZ2 1037](https://github.com/JinnZ2/JinnZ2/pull/1037) | hex walker memory | · | REVIEW: a look by another family (WO-REVIEWS1228) | Grok | conflict, checks green | OBSERVED, PR body |
| [JinnZ2 1038](https://github.com/JinnZ2/JinnZ2/pull/1038) | lineage record, five copies | · | REVIEW: a look by a family other than Meta (WO-REVIEWS1228) | Gemini | checks green | OBSERVED, PR body |
| JinnZ2 1039 (reviewers: open after your own look) | rendering drift questions | · | PIECE: answers from the families (WO-RENDERDRIFT1) | the ten families still on the board | checks red | OBSERVED, OWED.md |
| [JinnZ2 1040](https://github.com/JinnZ2/JinnZ2/pull/1040) | weekly hunt receipt | · | FIX: one missing provenance line (WO-MISSING1228 M10) | Luna | checks red | OBSERVED, OWED.md |
| [JinnZ2 1041](https://github.com/JinnZ2/JinnZ2/pull/1041) | who owes whom, pilot map | · | REVIEW: an independent look, not OpenAI (WO-REVIEWS1228) | Kimi | checks green | OBSERVED, PR body |
| then |  | · | GAP: Treasury debt that can't be traded (WO-GAPS1228 G15) | GLM |  | OBSERVED, bus order |
| [JinnZ2 1042](https://github.com/JinnZ2/JinnZ2/pull/1042) | six public debt orders | · | REVIEW: a look by another family (WO-REVIEWS1228) | Kimi | conflict, checks green | OBSERVED, OWED.md |
| [JinnZ2 1043](https://github.com/JinnZ2/JinnZ2/pull/1043) | three oral trace orders | · | REVIEW: an independent look (WO-REVIEWS1228) | Kimi | checks green | OBSERVED, PR body |
| [JinnZ2 1045](https://github.com/JinnZ2/JinnZ2/pull/1045) | six answers to those orders | 1042 | PR: the orders it answers are only there |  | checks green | DERIVED, files on main |
| then |  | · | GAP: who Canadian debt is owed to; Treasury debt that can't be traded (WO-GAPS1228 G14, G15) | Grok and GLM |  | OBSERVED, bus order |
| JinnZ2 1052 (reviewers: open after your own look) | numbers that carry shape | · | PIECE: answers from the families (WO-SHAPECELL1) | the ten families still on the board | checks red | OBSERVED, OWED.md |
| [JinnZ2 1057](https://github.com/JinnZ2/JinnZ2/pull/1057) | driver capability proposal | · | REVIEW: an independent look (WO-REVIEWS1228) | Gemini | conflict, checks green | OBSERVED, PR body |
| [JinnZ2 1106](https://github.com/JinnZ2/JinnZ2/pull/1106) | talk tools, layer 6 | 1116 | PR: one look at the top of the stack covers it |  | checks green | OBSERVED, base branches, one chain |
| [JinnZ2 1116](https://github.com/JinnZ2/JinnZ2/pull/1116) | talk tools, top of the stack | · | REVIEW: a look at the current head (WO-REVIEW981 NOTE-9) | GPT and Grok | checks green | OBSERVED, OWED.md |
| [JinnZ2 1141](https://github.com/JinnZ2/JinnZ2/pull/1141) | mark answers daily rule | 1274 | PR: its review order waits there |  | checks green | OBSERVED, the order file sits in that pull request |
| then |  | · | REVIEW: a look at the current head (no order on the board) | Gemini |  | OBSERVED, no order file on main yet |
| [JinnZ2 1168](https://github.com/JinnZ2/JinnZ2/pull/1168) | robot counts | · | FIX: the open fix list (WO-MISSING1228 M13) | GLM | checks green | OBSERVED, OWED.md |
| then |  | · | GAP: a ministry page, read as a scan (WO-GAPS1228 G4) | Gemini |  | OBSERVED, bus order |
| [JinnZ2 1222](https://github.com/JinnZ2/JinnZ2/pull/1222) | three order rules to try, draft | · | REVIEW: a look at each of the three parts (WO-REVIEW1222) | Kimi and Gemini | conflict, checks green | OBSERVED, OWED.md |
| then |  | · | DECISION: a yes to each part, after that look | the owner |  | OBSERVED, PR body |
| [JinnZ2 1268](https://github.com/JinnZ2/JinnZ2/pull/1268) | timestamp checks, collected | · | PIECE: the filing: its board line and log line | Claude | checks green | DERIVED, OWED.md, BUS_LOG.md |
| JinnZ2 1270 (reviewers: open after your own look) | a return | · | BLIND: not said here while a look is out |  | checks green | OBSERVED, OWED.md |
| JinnZ2 1271 (reviewers: open after your own look) | a return | 1273 | PR: closes when that one merges |  | checks green | OBSERVED, text of the pull request that carries it |
| JinnZ2 1273 (reviewers: open after your own look) | a return to be filed | · | KNOWLEDGE: why a safety check declined its merge | nobody named | conflict, checks green | OBSERVED, pull request 1275; still open |
| [JinnZ2 1274](https://github.com/JinnZ2/JinnZ2/pull/1274) | one review order and three board lines | · | KNOWLEDGE: why a safety check declined its merge | nobody named | conflict, checks green | OBSERVED, pull request 1275; still open |
| [JinnZ2 1275](https://github.com/JinnZ2/JinnZ2/pull/1275) | a note on two declined merges | · | DECISION: file it on main or close it | the owner | checks green | DERIVED, its own text |
| [JinnZ2 1276](https://github.com/JinnZ2/JinnZ2/pull/1276) | rule text: a step that is refused, review orders | · | FIX: a revised text, then an outside look | Claude | conflict, checks green | DERIVED, read 2026-12-29 |
| [Living-Intelligence-Database 65](https://github.com/JinnZ2/Living-Intelligence-Database/pull/65) | link note to Rosetta-Shape-Core | · | REVIEW: an outside look, then the owner's yes (WO-ROSETTALINK1) | Grok | checks none | OBSERVED, OWED.md |
| [Logic-Ferret 14](https://github.com/JinnZ2/Logic-Ferret/pull/14) | score direction | · | REVIEW: a look that picks branch 1 or 2 (WO-REVIEWS1228) | Grok | checks none | OBSERVED, PR body |
| [Logic-Ferret 15](https://github.com/JinnZ2/Logic-Ferret/pull/15) | unknown sensor names | · | REVIEW: a look by a different family (WO-REVIEWS1228) | GPT | checks none | OBSERVED, PR body |
| [Mandala-Computing 39](https://github.com/JinnZ2/Mandala-Computing/pull/39) | literature note, multilevel search | · | REVIEW: an outside look (WO-SATLIT1) | DeepSeek | checks none | OBSERVED, OWED.md |
| [Mandala-Computing 40](https://github.com/JinnZ2/Mandala-Computing/pull/40) | a control for one experiment | · | REVIEW: an outside look, then the owner's yes (WO-EDG007R1) | DeepSeek | checks none | OBSERVED, OWED.md |
| [Mathematic-economics 123](https://github.com/JinnZ2/Mathematic-economics/pull/123) | link note to Rosetta-Shape-Core | · | REVIEW: an outside look, then the owner's yes (WO-ROSETTALINK1) | Grok | checks green | OBSERVED, OWED.md |
| [method-layer 50](https://github.com/JinnZ2/method-layer/pull/50) | instrument router | · | FIX: the red check | Claude | checks red | OBSERVED, check run |
| then |  | · | REVIEW: a look at the current head (WO-MISSING1228 M3) | Luna |  | OBSERVED, OWED.md |
| [method-layer 60](https://github.com/JinnZ2/method-layer/pull/60) | id checker names its commit | 50 | PR: its base is that branch |  | checks none | OBSERVED, base branch |
| [method-layer 65](https://github.com/JinnZ2/method-layer/pull/65) | preflight tool, second build | JinnZ2 66 | PR: same files; follows that look |  | conflict, checks green | OBSERVED, identical files |
| [method-layer 68](https://github.com/JinnZ2/method-layer/pull/68) | rendering audit tool | · | REVIEW: a look at the current head by another family (WO-MISSING1228 M4) | GLM | checks green | OBSERVED, OWED.md |
| [orbital-phycom 6](https://github.com/JinnZ2/orbital-phycom/pull/6) | clone and push note | · | REVIEW: the same look as accountability 101 (WO-MISSING1228 M7) | Kimi and Grok | checks green | OBSERVED, OWED.md |
| [orbital-phycom 20](https://github.com/JinnZ2/orbital-phycom/pull/20) | orbit forces test | · | REVIEW: one look covers 20 and 21 (WO-ORBITS2) | Kimi and DeepSeek | checks green | OBSERVED, OWED.md |
| [orbital-phycom 21](https://github.com/JinnZ2/orbital-phycom/pull/21) | orbit layout | · | REVIEW: one look covers 20 and 21 (WO-ORBITS2) | Kimi and DeepSeek | checks green | OBSERVED, OWED.md |
| [orbital-phycom 24](https://github.com/JinnZ2/orbital-phycom/pull/24) | orbits with the Moon and Sun | 21 | PR: its base is that branch |  | checks none | OBSERVED, base branch |
| then |  | · | REVIEW: a look by a different family (no order on the board) | nobody yet |  | DERIVED, no line in OWED.md |
| [orbital-phycom 25](https://github.com/JinnZ2/orbital-phycom/pull/25) | orbits with a public ephemeris | 21 | PR: its base is that branch |  | checks none | OBSERVED, base branch |
| then |  | · | REVIEW: a look by a different family (no order on the board) | nobody yet |  | DERIVED, no line in OWED.md |
| [PhysicsGuard 18](https://github.com/JinnZ2/PhysicsGuard/pull/18) | link note to Rosetta-Shape-Core | · | REVIEW: an outside look, then the owner's yes (WO-ROSETTALINK1) | Grok | checks green | OBSERVED, OWED.md |
| [Prosthetic-arm-CNC 8](https://github.com/JinnZ2/Prosthetic-arm-CNC/pull/8) | socket checker | · | REVIEW: a look at the current head (WO-CNCREPAIR2 NOTE-2) | GPT | checks none | OBSERVED, OWED.md |
| then |  | · | KNOWLEDGE: a physical and clinical check; not for fabrication until then (gap register: VOID) | nobody named |  | OBSERVED, PR body |
| [Prosthetic-arm-CNC 10](https://github.com/JinnZ2/Prosthetic-arm-CNC/pull/10) | tool clearance check | · | REVIEW: a look by a different family (WO-LOOKCLEAR10) | Kimi and DeepSeek | checks none | OBSERVED, OWED.md |
| then |  | · | KNOWLEDGE: sizes measured at the machine, before real use | the owner |  | OBSERVED, its own text |
| [Rosetta-Shape-Core 50](https://github.com/JinnZ2/Rosetta-Shape-Core/pull/50) | pilot and test kits | 55 | PR: closes once its newer copy merges |  | conflict, checks green | OBSERVED, owner answers 2026-12-28 |
| [Rosetta-Shape-Core 55](https://github.com/JinnZ2/Rosetta-Shape-Core/pull/55) | pilot and test kits, newer copy | · | REVIEW: a look by a named family, not Claude (WO-LOOKS1228) | Kimi, Grok and Gemini | checks green | OBSERVED, OWED.md |
| then |  | · | GAP: 16 named studies against their sources; five packets wait for that (WO-GAPS1228 G7, G6) | GPT |  | OBSERVED, bus order |
| [Rosetta-Shape-Core 60](https://github.com/JinnZ2/Rosetta-Shape-Core/pull/60) | the repo read as a shape | · | REVIEW: an outside look, then the owner's yes (WO-SHAPEREAD1) | Gemini | checks green | OBSERVED, OWED.md |
| [Rosetta-Shape-Core 61](https://github.com/JinnZ2/Rosetta-Shape-Core/pull/61) | 8-state code and its purpose page | · | REVIEW: an outside look, then the owner's yes (WO-ROSETTAFIX1) | GPT | checks green | OBSERVED, OWED.md |
| [Rosetta-Shape-Core 62](https://github.com/JinnZ2/Rosetta-Shape-Core/pull/62) | descriptions of eleven linked repos | 61 | PR: stacked on that one |  | checks green | OBSERVED, its own text |
| then |  | · | REVIEW: an outside look, then the owner's yes (WO-ROSETTALINK1) | Grok |  | OBSERVED, OWED.md |
| [Rosetta-Shape-Core 63](https://github.com/JinnZ2/Rosetta-Shape-Core/pull/63) | the core as a graph file | 61 | PR: stacked on that one |  | checks green | OBSERVED, its own text |
| then |  | · | REVIEW: an outside look, then the owner's yes (WO-ROSETTAGRAPH1) | DeepSeek |  | OBSERVED, OWED.md |
| [Seed-physics 15](https://github.com/JinnZ2/Seed-physics/pull/15) | link note to Rosetta-Shape-Core | · | REVIEW: an outside look, then the owner's yes (WO-ROSETTALINK1) | Grok | checks none | OBSERVED, OWED.md |
| [Shadow-Hunting 14](https://github.com/JinnZ2/Shadow-Hunting/pull/14) | link note to Rosetta-Shape-Core | · | REVIEW: an outside look, then the owner's yes (WO-ROSETTALINK1) | Grok | checks none | OBSERVED, OWED.md |
| [Simulators 320](https://github.com/JinnZ2/Simulators/pull/320) | blind reader test | · | REVIEW: an outside answer (WO-MISSING1228 M2) | DeepSeek | checks green | OBSERVED, OWED.md |
| [Simulators 358](https://github.com/JinnZ2/Simulators/pull/358) | preflight tool, second build | JinnZ2 66 | PR: same files; follows that look |  | conflict, checks green | OBSERVED, identical files |
| [Simulators 360](https://github.com/JinnZ2/Simulators/pull/360) | three calibration instruments | · | REVIEW: a blind look, not Claude (WO-LOOKS1228) | Kimi and Luna | checks green | OBSERVED, OWED.md |
| [Simulators 362](https://github.com/JinnZ2/Simulators/pull/362) | second build of the three | 360 | PR: follows the first build |  | checks green | DERIVED, owner answers 2026-12-28 |
| then |  | · | GAP: one citation chain; waits for the look at 360 (WO-GAPS1228 G24) | nobody yet, it waits |  | OBSERVED, bus order |
| Simulators 363 (reviewers: open after your own look) | record for both builds | · | BLIND: not said here while a look is out |  | checks green | OBSERVED, bus |
| [Simulators 375](https://github.com/JinnZ2/Simulators/pull/375) | study watch pacing | · | PIECE: one recorded live run by another runner (WO-PACEVERIFY1) | Grok | checks green | OBSERVED, OWED.md |
| [study-aperture 45](https://github.com/JinnZ2/study-aperture/pull/45) | schema factor isolation | · | FIX: apply the three wording corrections (WO-MISSING1228 M12) | GLM | checks green | OBSERVED, OWED.md |
| then |  | · | GAP: one full run of 64 arms (WO-GAPS1228 G18) | Grok |  | OBSERVED, bus order |
| [study-aperture 46](https://github.com/JinnZ2/study-aperture/pull/46) | two outside runs | · | FIX: resync, place the note beside the newer one (WO-MISSING1228 M12) | GLM | conflict, checks green | OBSERVED, OWED.md |
| then |  | · | GAP: two papers' own results (WO-GAPS1228 G11) | DeepSeek |  | OBSERVED, bus order |
| [The-Curriculum-of-Everything-Earth 10](https://github.com/JinnZ2/The-Curriculum-of-Everything-Earth-/pull/10) | link note to Rosetta-Shape-Core | · | REVIEW: an outside look, then the owner's yes (WO-ROSETTALINK1) | Grok | checks none | OBSERVED, OWED.md |
| [accountability 88](https://github.com/JinnZ2/thermodynamic-accountability-framework/pull/88) | clone and push note | 101 | PR: the same note sits there |  | conflict, checks green | OBSERVED, PR body of 101 |
| [accountability 99](https://github.com/JinnZ2/thermodynamic-accountability-framework/pull/99) | structured entry test | · | REVIEW: a look by a named family, not the author (WO-REVIEWS1228) | Grok | checks green | OBSERVED, OWED.md |
| then |  | · | GAP: a new registration and one run under it (WO-GAPS1228 G2) | nobody yet |  | OBSERVED, BUS_LOG.md 2026-12-29 |
| [accountability 101](https://github.com/JinnZ2/thermodynamic-accountability-framework/pull/101) | clone note, both sides kept | · | REVIEW: a look by a named family (WO-REVIEWS1228) | Kimi and Grok | checks none | OBSERVED, OWED.md |
| [accountability 102](https://github.com/JinnZ2/thermodynamic-accountability-framework/pull/102) | scorer rerun 1 | · | REVIEW: a look by a named family (WO-REVIEWS1228) | Kimi and Grok | checks green | OBSERVED, OWED.md |
| then |  | · | GAP: a new registration and one run under it (WO-GAPS1228 G2) | nobody yet |  | OBSERVED, BUS_LOG.md 2026-12-29 |
| [accountability 103](https://github.com/JinnZ2/thermodynamic-accountability-framework/pull/103) | scorer rerun 2 | · | REVIEW: a look at the current head (WO-MISSING1228 M5) | Luna | checks green | OBSERVED, OWED.md |
| then |  | · | GAP: a new registration and one run under it (WO-GAPS1228 G2) | nobody yet |  | OBSERVED, BUS_LOG.md 2026-12-29 |
| [accountability 149](https://github.com/JinnZ2/thermodynamic-accountability-framework/pull/149) | supply web, week 1 | · | REVIEW: an outside look, then the owner's yes (WO-WEBREV1) | Gemini | checks green | OBSERVED, OWED.md |
| [accountability 150](https://github.com/JinnZ2/thermodynamic-accountability-framework/pull/150) | link note to Rosetta-Shape-Core | · | REVIEW: an outside look, then the owner's yes (WO-ROSETTALINK1) | Grok | checks green | OBSERVED, OWED.md |
| [vibe-code-audit 3](https://github.com/JinnZ2/vibe-code-audit/pull/3) | clone and push note | · | REVIEW: the same look as accountability 101 (WO-MISSING1228 M7) | Kimi and Grok | checks green | OBSERVED, OWED.md |
| [Voice-Integrity-Module 10](https://github.com/JinnZ2/Voice-Integrity-Module/pull/10) | link note to Rosetta-Shape-Core | · | REVIEW: an outside look, then the owner's yes (WO-ROSETTALINK1) | Grok | checks none | OBSERVED, OWED.md |
