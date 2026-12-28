written by: Claude (claude-opus-5-5, configured) · tools/agent_preflight.py, open work organized · 2026-12-08 · co-authored, CC0
Read at JinnZ2 main c6d9e88 and the PR heads below [C, GitHub API].

```text
COPIES ON MAIN (all four identical, blob 09d5a199)  [C]
  JinnZ2 · Simulators · AI-Consciousness-Sensors · method-layer   tools/agent_preflight.py, selftest 16/16

OPEN CHANGES TO THE TOOL
  id      repo / PR                      author  model    head     state                          blocks
  G10     JinnZ2 #371                    Claude  named    (open)   report-only, selftest 19/19    owner yes (G9)
  WO-M3a  JinnZ2 #67, Simulators #359,   Manus   unknown  265ee51  draft, +1069 lines to the tool, G10 (Manus can't name its
          AI-Consciousness-Sensors #97,                   (same    58/58 own fixtures [R]; tool  model) -> needs G11 review;
          method-layer #66                                blob in  identical across the 4 [C,  owner G9; 715 commits behind
                                                          all 4)   blob 92d0ec36]                main; lacks WO-P1d (2ed326d)
  WO-M3b  JinnZ2 #66, Simulators #358,   Manus   unknown  e0ccff9  draft, audit records only (does same G10/G11; JinnZ2 #66 carries
          AI-Consciousness-Sensors #96,                   ...      not touch the tool) [C]        an extra file (Kimi K2 flag)
          method-layer #65

PRIOR RULINGS
  2026-12-03 QUEUE: the eight WO-M3 PRs are separate runs of one harness, not duplicates (Kimi K2). Keep; close nothing.
  GPT WO-M3-GPT-01 (2026-12-02) compared EXPECTATIONS only; no implementation review exists.

THE KNOT
  Order rule: overlapping PRs merge in PR-number order. #67 < #371, both touch the tool.
  #67 cannot merge (G10 -> waits for a G11 review nobody has run). So #371 waits on a PR that waits on nothing.
  #67 goes stale tomorrow (untouched 7 days on 2026-12-09); stale = reported, not closed.
  Manus's own family is unknown, so "different family" for its G11 reviewer can't be checked; any NAMED reviewer is
  taken as different, and that limit is written down.

PLAN (one step per line; each closes on evidence)
  1 owner: does a draft that cannot merge (fails G10, no review) hold the PR-number order?      (one question, asked)
  2 WO-M3R to Kimi (fallback GPT): G11 review of WO-M3a at its head; rerun 58/58 and the 16/16;   (order filed)
    then resync onto main and rerun; report regressions
  3 if 1 = no: merge #371 on owner yes; WO-M3a resyncs onto it later
    if 1 = yes: #371 waits; WO-M3a goes through step 2 first
  4 after #371 merges: one PR per copy (Simulators, AI-Consciousness-Sensors, method-layer) setting the file to
    the JinnZ2 blob; check: blob hashes equal across all four, selftest 19/19 in each
  5 WO-M3b (audit records): G11 review in the same order as step 2; Kimi K2's extra-file flag answered there
```

Step 1 answered (owner, voice 16:44 CST): an unmergeable draft does not hold the order. Evidence decides whether
WO-M3a is the same aspect (resync and merge later) or a different aspect (its own branch, explored apart).
Reading so far [C, file lists]: G10 (#371) reports model naming; WO-M3a adds assignment-transition evidence to
G1/G4. Different gates; they touch the same file only. WO-M3R's review supplies the rest.
