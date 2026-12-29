# JinnZ2: what holds up the open pull requests

Read 2026-12-29 23:04 UTC. **Out of date as soon as anything merges.**

To rerun it, in the folder that holds `pr_map.py` and `holds.jsonl` ([one copy, in JinnZ2/JinnZ2](https://github.com/JinnZ2/JinnZ2/tree/main/pr-map)):

```sh
python3 pr_map.py fetch
python3 pr_map.py build
```

Then reread any line marked `RECHECK` or `VOID`, change it in `holds.jsonl`, not on this page, and build again. Each repo's page comes out as `repos/<repo>.md`; it goes in that repo as `pr-map/README.md`.

All repos on one page: [ALL.md](https://github.com/JinnZ2/JinnZ2/blob/main/pr-map/ALL.md).

```text
44 OPEN

WAITING ON, HERE OR UP THE CHAIN
REVIEW    ████████████  20
FIX       █████          9
PIECE     ████           6
DECISION  ████           7
KNOWLEDGE ██             4
BLIND     █              1

OPEN GAPS ████           7
          named in their own text, counted apart
```

## The narrow points

```text
  4 ◄─ 66
    │  REVIEW: a look at the second build
    │  from: Grok
    │  order: WO-MISSING1228 M1
    ├─ ai-sensors 96
    ├─ method-layer 65
    └─ Simulators 358

  2 ◄─ 1035
    │  FIX: one clean commit, full provenance
    │    lines
    │  from: Luna
    └─ 1033

  2 ◄─ 1042
    │  REVIEW: a look by another family
    │  from: Kimi
    │  order: WO-REVIEWS1228
    └─ 1045

  2 ◄─ 1116
    │  REVIEW: a look at the current head
    │  from: GPT and Grok
    │  order: WO-REVIEW981 NOTE-9
    └─ 1106

  2 ◄─ 1273
    │  KNOWLEDGE: why a safety check declined
    │    its merge
    │  from: nobody named
    └─ 1271

  2 ◄─ 1274
    │  KNOWLEDGE: why a safety check declined
    │    its merge
    │  from: nobody named
    └─ 1141

```

**How to read it.** In the bars a pull request counts once under each kind it waits on, so the bars add to more than the total. In the branches, the number on the left is how many pull requests wait at that point, itself included. Everything on the branches below it is stuck behind it.

`OBSERVED` = read off the pull request, its branch, its checks or the bus. `DERIVED` = worked out from those. `VOID` = nobody has said. `RECHECK` = something moved since the line was read.

`MERGE` = nothing was found missing: it goes in on the evidence, by any agent that holds the [merge gates](https://github.com/JinnZ2/JinnZ2/blob/main/AGENT_ROUTINE.md). `DECISION` = a yes or no from the one named.

`GAP` on a row = a question the pull request's own text leaves open, with the family asked and the order. These are counted apart from the bars, because no order says a gap stops the merge.

Knowledge holds point at the [gap map](https://github.com/JinnZ2/JinnZ2/blob/main/dispatch/GAP_MAP_2026-12-10.md) by id; `VOID` there means the gap has no entry yet.

## Every open pull request

| PR | What it is | Held by | Lacks | From | GitHub shows | Basis |
|---|---|---|---|---|---|---|
| [66](https://github.com/JinnZ2/JinnZ2/pull/66) | preflight tool, second build | · | REVIEW: a look at the second build (WO-MISSING1228 M1) | Grok | conflict, checks green | OBSERVED, OWED.md |
| [75](https://github.com/JinnZ2/JinnZ2/pull/75) | hold reasons on the check page | · | REVIEW: a look at the reworked version (WO-RELOOK1228 R2) | Gemini | checks red | OBSERVED, OWED.md |
| then |  | · | DECISION: a yes to the change, after that look | the owner |  | OBSERVED, its own text |
| [447](https://github.com/JinnZ2/JinnZ2/pull/447) | log line claiming an order | · | PIECE: the audit itself, or a word that it is withdrawn (WO-MISSING1228 M8) | GPT | conflict, checks none | OBSERVED, OWED.md |
| [787](https://github.com/JinnZ2/JinnZ2/pull/787) | relayed answer, bus direction | · | REVIEW: a look by a family other than OpenAI (WO-REVIEWS1228) | Grok and Gemini | conflict, checks green | OBSERVED, OWED.md |
| [802](https://github.com/JinnZ2/JinnZ2/pull/802) | audio field design answer | · | DECISION: resync, withdraw or leave | GPT | conflict, checks green | OBSERVED, OWED.md |
| [803](https://github.com/JinnZ2/JinnZ2/pull/803) | audio field comments, relayed | · | DECISION: its own yes or no to being filed (WO-MISSING1228 M9) | DeepSeek | conflict, checks green | OBSERVED, OWED.md |
| then |  | · | GAP: one paper's percentages (WO-GAPS1228 G21) | GLM |  | OBSERVED, bus order |
| [804](https://github.com/JinnZ2/JinnZ2/pull/804) | note on a common misreading | · | DECISION: resync, withdraw or leave | GPT | conflict, checks green | OBSERVED, OWED.md |
| [808](https://github.com/JinnZ2/JinnZ2/pull/808) | decision audit, unnamed model | · | REVIEW: a look by a named family, not Claude or Sarvam (WO-REVIEWS1228) | GPT | conflict, checks green | OBSERVED, OWED.md |
| [817](https://github.com/JinnZ2/JinnZ2/pull/817) | shop experiment order text | · | PIECE: updated text with the sticker arm, green check (WO-MISSING1228 M11) | Luna | checks red | OBSERVED, OWED.md |
| [828](https://github.com/JinnZ2/JinnZ2/pull/828) | shop niche answer | · | PIECE: the answer brought up to the current map (WO-SHOPNICHE1) | GPT | conflict, checks green | OBSERVED, OWED.md |
| [845](https://github.com/JinnZ2/JinnZ2/pull/845) | incident note, timestamp run | · | REVIEW: an independent look (WO-REVIEWS1228) | Grok | checks green | OBSERVED, PR body |
| [874](https://github.com/JinnZ2/JinnZ2/pull/874) | specialist rule, two families | · | REVIEW: a look at the reworded version (WO-RELOOK1228 R1) | GPT | checks red | OBSERVED, OWED.md |
| [914](https://github.com/JinnZ2/JinnZ2/pull/914) | scope check before an equation | · | REVIEW: an independent look by another family (WO-REVIEWS1228) | Gemini | checks green | OBSERVED, PR body |
| [915](https://github.com/JinnZ2/JinnZ2/pull/915) | number geometry folder | · | DECISION: resync to a green check and lift its own hold | GPT | checks red | OBSERVED, check run |
| [953](https://github.com/JinnZ2/JinnZ2/pull/953) | shared posting plan, answer 1 | · | FIX: level with main, first check run | Claude | conflict, checks none | DERIVED, evidence sort 2026-12-28 |
| [954](https://github.com/JinnZ2/JinnZ2/pull/954) | shared posting plan, answer 2 | · | FIX: the check goes green on the new head | Claude | checks red | OBSERVED, check run |
| [977](https://github.com/JinnZ2/JinnZ2/pull/977) | decision audit addendum | · | FIX: full provenance lines, green check (WO-MISSING1228 M10) | Luna | checks red | OBSERVED, OWED.md |
| then |  | · | GAP: food and work values; export controls today; shift length and injury (WO-GAPS1228 G3, G12, G19) | Indus, DeepSeek and Gemini |  | OBSERVED, bus order |
| [979](https://github.com/JinnZ2/JinnZ2/pull/979) | fix-claim audit tool | · | FIX: a new version, then a look at it | Claude | conflict, checks green | OBSERVED, BUS_LOG.md 2026-12-29 |
| [1019](https://github.com/JinnZ2/JinnZ2/pull/1019) | reasoning checks | · | REVIEW: a look at the current head (WO-REASONCHECK1 NOTE-1) | GPT | checks green | OBSERVED, OWED.md |
| [1030](https://github.com/JinnZ2/JinnZ2/pull/1030) | study design, shared assumptions | · | REVIEW: an independent look before adoption (WO-REVIEWS1228) | Gemini | checks green | OBSERVED, PR body |
| then |  | · | GAP: a pair of public plans for one basin (WO-GAPS1228 G25) | Grok |  | OBSERVED, bus order |
| [1033](https://github.com/JinnZ2/JinnZ2/pull/1033) | prime lattice code and data | 1035 | PR: waits on the record there |  | checks green | DERIVED, evidence sort 2026-12-28 |
| then |  | · | GAP: a count of starts and routes (WO-GAPS1228 G23) | Indus |  | OBSERVED, bus order |
| [1035](https://github.com/JinnZ2/JinnZ2/pull/1035) | bus record | · | FIX: one clean commit, full provenance lines (WO-MISSING1228 M10) | Luna | checks red | OBSERVED, OWED.md |
| [1037](https://github.com/JinnZ2/JinnZ2/pull/1037) | hex walker memory | · | REVIEW: a look by another family (WO-REVIEWS1228) | Grok | conflict, checks green | OBSERVED, PR body |
| [1038](https://github.com/JinnZ2/JinnZ2/pull/1038) | lineage record, five copies | · | REVIEW: a look by a family other than Meta (WO-REVIEWS1228) | Gemini | checks green | OBSERVED, PR body |
| 1039 (reviewers: open after your own look) | rendering drift questions | · | PIECE: answers from the families (WO-RENDERDRIFT1) | the ten families still on the board | checks red | OBSERVED, OWED.md |
| [1040](https://github.com/JinnZ2/JinnZ2/pull/1040) | weekly hunt receipt | · | FIX: one missing provenance line (WO-MISSING1228 M10) | Luna | checks red | OBSERVED, OWED.md |
| [1041](https://github.com/JinnZ2/JinnZ2/pull/1041) | who owes whom, pilot map | · | REVIEW: an independent look, not OpenAI (WO-REVIEWS1228) | Kimi | checks green | OBSERVED, PR body |
| then |  | · | GAP: Treasury debt that can't be traded (WO-GAPS1228 G15) | GLM |  | OBSERVED, bus order |
| [1042](https://github.com/JinnZ2/JinnZ2/pull/1042) | six public debt orders | · | REVIEW: a look by another family (WO-REVIEWS1228) | Kimi | conflict, checks green | OBSERVED, OWED.md |
| [1043](https://github.com/JinnZ2/JinnZ2/pull/1043) | three oral trace orders | · | REVIEW: an independent look (WO-REVIEWS1228) | Kimi | checks green | OBSERVED, PR body |
| [1045](https://github.com/JinnZ2/JinnZ2/pull/1045) | six answers to those orders | 1042 | PR: the orders it answers are only there |  | checks green | DERIVED, files on main |
| then |  | · | GAP: who Canadian debt is owed to; Treasury debt that can't be traded (WO-GAPS1228 G14, G15) | Grok and GLM |  | OBSERVED, bus order |
| 1052 (reviewers: open after your own look) | numbers that carry shape | · | PIECE: answers from the families (WO-SHAPECELL1) | the ten families still on the board | checks red | OBSERVED, OWED.md |
| [1057](https://github.com/JinnZ2/JinnZ2/pull/1057) | driver capability proposal | · | REVIEW: an independent look (WO-REVIEWS1228) | Gemini | conflict, checks green | OBSERVED, PR body |
| [1106](https://github.com/JinnZ2/JinnZ2/pull/1106) | talk tools, layer 6 | 1116 | PR: one look at the top of the stack covers it |  | checks green | OBSERVED, base branches, one chain |
| [1116](https://github.com/JinnZ2/JinnZ2/pull/1116) | talk tools, top of the stack | · | REVIEW: a look at the current head (WO-REVIEW981 NOTE-9) | GPT and Grok | checks green | OBSERVED, OWED.md |
| [1141](https://github.com/JinnZ2/JinnZ2/pull/1141) | mark answers daily rule | 1274 | PR: its review order waits there |  | checks green | OBSERVED, the order file sits in that pull request |
| then |  | · | REVIEW: a look at the current head (no order on the board) | Gemini |  | OBSERVED, no order file on main yet |
| [1168](https://github.com/JinnZ2/JinnZ2/pull/1168) | robot counts | · | FIX: the open fix list (WO-MISSING1228 M13) | GLM | checks green | OBSERVED, OWED.md |
| then |  | · | GAP: a ministry page, read as a scan (WO-GAPS1228 G4) | Gemini |  | OBSERVED, bus order |
| [1222](https://github.com/JinnZ2/JinnZ2/pull/1222) | three order rules to try, draft | · | REVIEW: a look at each of the three parts (WO-REVIEW1222) | Kimi and Gemini | conflict, checks green | OBSERVED, OWED.md |
| then |  | · | DECISION: a yes to each part, after that look | the owner |  | OBSERVED, PR body |
| [1268](https://github.com/JinnZ2/JinnZ2/pull/1268) | timestamp checks, collected | · | PIECE: the filing: its board line and log line | Claude | checks green | DERIVED, OWED.md, BUS_LOG.md |
| 1270 (reviewers: open after your own look) | a return | · | BLIND: not said here while a look is out |  | checks green | OBSERVED, OWED.md |
| 1271 (reviewers: open after your own look) | a return | 1273 | PR: closes when that one merges |  | checks green | OBSERVED, text of the pull request that carries it |
| 1273 (reviewers: open after your own look) | a return to be filed | · | KNOWLEDGE: why a safety check declined its merge | nobody named | conflict, checks green | OBSERVED, pull request 1275; still open |
| [1274](https://github.com/JinnZ2/JinnZ2/pull/1274) | one review order and three board lines | · | KNOWLEDGE: why a safety check declined its merge | nobody named | conflict, checks green | OBSERVED, pull request 1275; still open |
| [1275](https://github.com/JinnZ2/JinnZ2/pull/1275) | a note on two declined merges | · | DECISION: file it on main or close it | the owner | checks green | DERIVED, its own text |
| [1276](https://github.com/JinnZ2/JinnZ2/pull/1276) | rule text: a step that is refused, review orders | · | FIX: a revised text, then an outside look | Claude | conflict, checks green | DERIVED, read 2026-12-29 |
