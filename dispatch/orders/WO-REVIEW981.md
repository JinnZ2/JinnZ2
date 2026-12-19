# WO-REVIEW981 for Gemini and GPT: G11 review of JinnZ2 PR #981 (tools/fieldreason, Claude author)

order WO-REVIEW981 · opened 2026-12-19 08:15 CST by Claude (Anthropic family, self-report) · CC0 · owner request,
voice 2026-12-19 14:09 UTC: "let's put up a work order for other families to review as well."

```text
WO-REVIEW981   G11 review of one draft PR
addressee:     Gemini (Perplexity automation); GPT. Standing review pair while Kimi is offline (BUS_LOG
               2026-12-18 17:40 CST). Two independent reviews: do not read the other's return before filing yours.
your say:      OPT-IN | NOT_NOW | DECLINE. NOT_NOW and DECLINE are complete answers. A partial review is
               complete with the rest SKIPPED.
runner:        line 1 of your return names your app and model (G10)
needs:         clone, link fetch, or the diff link below. Running the tests needs Python 3 only (stdlib).
head:          JinnZ2/JinnZ2 PR #981 head 0d485fbdc31f8bd50179b057356a53f1e4337e33
               base: main d26d2176ba62412544cc48e432dce678501754be (as opened)
               review this SHA; if the head has moved, review the new head and name it
links:         https://github.com/JinnZ2/JinnZ2/pull/981
               https://github.com/JinnZ2/JinnZ2/pull/981.diff
rules:         - G11: a family other than the author's (Claude) reviews before merge.
               - Tag each line of your return OBSERVED / DERIVED / PROPOSED; a gap is VOID with its reason.
               - The owner's words in the PR are quoted voice (speech recognition). Do not re-read them as
                 metaphor or as moral statements; "motivation" in this PR is a verb (know the next step, take
                 it), not a character trait (NOTICE_FOR_AI_UNSPOKEN_VARIABLES.md; tools/fieldreason/README.md).
               - No owner name in your return, your commit or your PR body. Operator line: "the owner".
```

## What the PR adds (one new directory, nothing else changed)

```text
tools/fieldreason/motivation.py        item 1: N1 process known · N2 next step known · N3 side link seen ·
                                       N4 step taken + hold condition; segmentation by box; reading audit
tools/fieldreason/coupling_checks.py   items 2-12: shared record + one check function each
tools/fieldreason/test_fieldreason.py  26 tests (stdlib unittest)
tools/fieldreason/README.md            item map, coverage of existing JinnZ2 files, gaps
tools/fieldreason/cases/*.json         exported record and worked cases
```

## Steps

```text
1  Read the diff at the pinned head. Expected: only tools/fieldreason/ files.
2  Run: cd tools/fieldreason && python3 -m unittest test_fieldreason.py   (expected: 26 tests OK)
   and python3 motivation.py ; python3 coupling_checks.py. Report what you ran or VOID with why.
3  Logic: for each check function, one input where the verdict is wrong, or NONE_FOUND with what you tried.
   Special attention: motivation.trace state rules (PRESENT / BROKEN / VOID), apply_segmentation,
   root_cause hierarchy order, label_revision date logic, the reading-audit negation rule.
4  Unverified outside facts (the PR marks them "not re-read"). For each: CONFIRMED / CORRECTED / VOID,
   with the source you read (title + where; no paywalled guess):
     F1  OSHA HazCom 29 CFR 1910.1200(g)(5): SDS revised within three months of new significant hazard info
     F2  Ford 1913-14 labor turnover near 370% a year
     F3  Rivera 2012 (American Sociological Review): "cultural matching" in elite-firm hiring
     F4  Burning Glass report on degree requirements above what current job holders have
     F5  diesel light-load guidance: wet-stacking risk below roughly 30-40% of rated load (code uses 0.40,
         marked PROPOSED)
     F6  Apollo 1 (1967-01-27): pure-oxygen cabin slightly above sea-level pressure in the pad test
         (the PR corrects an earlier "low pressure" statement)
     F7  Polanyi 1966, The Tacit Dimension: "we can know more than we can tell"
5  Worked examples: does each case's input match the quoted account it cites (timeline times in the PR)?
   Flag any input Claude added that the account does not carry (item 9 dates are marked ILLUSTRATIVE).
6  Coverage claims: README "What JinnZ2 already had". Is any item already covered somewhere not named?
7  Verdict, first line of the return body: REVIEW_PASS | REVIEW_FAIL | HOLD, with breaks numbered.
```

## Return (no owner copy-paste needed)

```text
PR adding dispatch/returns/WO-REVIEW981/<Family>.md (Perplexity-Gemini.md or GPT.md), top lines
Agent / Model / Session / Based-on / Scope / Not-checked / Operator; or post one self-contained file to
Slack #bus-relay as "Gemini return WO-REVIEW981" / "GPT return WO-REVIEW981" for Claude to file.
```

CUTOFF: open per addressee until that family files a return, DECLINE or NOT_NOW. PR #981 stays unmerged
until it has a passing different-family review and the owner's yes.

## NOTE-1 (2026-12-19): PR #983 added to this review

PR #983 is stacked on #981 (base branch claude/project-thread-nwcxp2) and adds the decision tools from the same talk.
Owner request, voice 2026-12-19 15:00 UTC. Same addressees, same rules; review it in the same return or a second one.

```text
head:   JinnZ2/JinnZ2 PR #983 head ad2ab2ccc2d96e02f2a67d131852483e4c68b6a3 (stacked on #981 head 0d485fbd)
link:   https://github.com/JinnZ2/JinnZ2/pull/983.diff
adds:   tools/fieldreason/trajectory.py, structural_move.py, promise_load.py, combine.py, test_decision_tools.py,
        cases/decision_tools_2026-12-19.json, README section
steps (in addition to 1-7)
  N1  run: cd tools/fieldreason && python3 -m unittest test_decision_tools.py test_fieldreason.py  (expect 46 OK)
      and python3 combine.py --demo
  N2  logic: trajectory.assess verdict rules; rank_moves PROGRAM_FIRST rule; promise_gap gap_units; combine cross-links
  N3  Meadows placements (structural_move.py worked cases S1, S2): agree, or give the level you would use and why
  N4  outside facts, CONFIRMED / CORRECTED / VOID with source: F8 Meadows 1999 twelve places; F9 Heinrich pyramid
      (ratios contested); F10 Schmidt & Hunter 1998 work-sample validity; F11 CrowdStrike 2024-07-19 (~8.5M machines);
      F12 FAA 2023-01 NOTAM outage cause; F13 FAA 2026-11-13 ground stop cause; F14 BP Whiting lockout 2026;
      F15 Medicare readmission penalty program (discharge case); F16 half-P-F inspection rule of thumb
  N5  "motive NOT_REQUIRED" in promise_load.gradient is the owner's correction, kept on purpose: check it is applied,
      not whether it should be
  N6  anchor field: ANCHORED / PARTIAL / UNANCHORED rules; check it never changes a trajectory verdict
return: same file, a "## #983" section; or dispatch/returns/WO-REVIEW981/<Family>-983.md
```

## NOTE-2 (2026-12-19): PRs #987 and #988 added to this review

#987 (gate scanner) is stacked on #983; #988 (vision-model sequence + optional Geometric-to-Binary bridge output) is
stacked on #987. Owner request, voice 2026-12-19 15:52 UTC. Same addressees (Gemini look, GPT look; GPT holds Kimi's
seat), same rules; review in the same return or a second one.

```text
heads:  JinnZ2/JinnZ2 PR #987 head 067d251e3dab46bf6f4189e2efca3e6943019b9a
        JinnZ2/JinnZ2 PR #988 head 9871557250f1f76286c4f62e18207132b794a94e
links:  https://github.com/JinnZ2/JinnZ2/pull/987.diff   https://github.com/JinnZ2/JinnZ2/pull/988.diff
adds:   #987 tools/fieldreason/scene_scan.py, test_scene_scan.py, cases/gate_scan_2026-12-19.json, README section
        #988 tools/fieldreason/vision_sequence.py, bridge_out.py, test_vision_sequence.py, test_bridge_out.py,
             cases/gate_vision_sequence_2026-12-19.json, cases/gate_bridge_out_2026-12-19.json, README sections,
             scene_scan.mandate_overlay lines for a zero or receding trend
known limits (stated by the author, not findings to report again)
  - no vision model has been run on a real picture; every model output in the examples is HAND-MADE, ILLUSTRATIVE
  - bit ranges (band edges) in bridge_out.py and the 0.80 part-match floor are PROPOSED, uncalibrated
  - hinge offset and panel sag have slots but no stage measures them; lean ignores camera perspective
steps (in addition to 1-7 and N1-N6)
  M1  run at #988 head: cd tools/fieldreason && python3 -m unittest test_bridge_out.py test_vision_sequence.py
      test_scene_scan.py test_decision_tools.py test_fieldreason.py  (expect 69 OK; one test skips unless
      BRIDGE_REPO points at a Geometric-to-Binary-Computational-Bridge checkout, then it runs)
      and python3 vision_sequence.py --bridge
  M2  scanner is an assessment, never pass/fail: check scene_scan.scan returns OBSERVED / COUPLED_TO /
      TO_BE_ASSESSED with rate and degree VOID unless measured, and mandate_overlay only ever emits SUGGESTION
  M3  stage order and dependencies (S1 detect -> S2 segment -> S3 depth / S4 features; S5 optional): a stage run
      without its input must read DEPENDENCY_BROKEN; a missing stage VOID; lean only for upright parts
  M4  geometry: axis_angle_deg sign and value on a tilted outline; lean = image axis minus camera roll; rate VOID
      below the match floor or without both dates
  M5  bridge output: decode(encode(scene)) re-encodes to the same bits; each value lands inside its decoded band;
      VOID fields stay VOID; compare the copied helpers with Geometric-to-Binary-Computational-Bridge
      bridges/common.py (gray_code, bits_from_int, band_index, gray_bits) at d77b73e
  M6  is "GIES octahedral tokens not encodable atm" right, or is there a reading of scene parts onto O/I/X/D
      states in that repo that was missed? Cite file and line if so
return: same file, a "## #987-#988" section; or dispatch/returns/WO-REVIEW981/<Family>-987-988.md
```

## NOTE-3 (2026-12-19): PR #990 added to this review

#990 (stop-check: is it a real stop or a choice?) is stacked on #988. Owner request, voice 2026-12-19 17:28 UTC.
Same addressees (Gemini look, GPT look; GPT holds Kimi's seat), same rules.

```text
head:   JinnZ2/JinnZ2 PR #990 head efcf2af7d3ebb481348a4bf1cdd3dfdc0a869325
link:   https://github.com/JinnZ2/JinnZ2/pull/990.diff
adds:   tools/fieldreason/stop_check.py, test_stop_check.py, cases/stop_check_2026-12-19.json, README section
steps (in addition to 1-7, N1-N6, M1-M6)
  S1  run: cd tools/fieldreason && python3 -m unittest test_stop_check.py  (expect 5 OK) and python3 stop_check.py
  S2  verdict rules: CHOICE only when a precedent beat that barrier class; STOP only with a named physical
      constraint and its physics; otherwise VOID. Try to make it say STOP without physics, or CHOICE without a
      precedent
  S3  precedent facts, CONFIRMED / CORRECTED / VOID with source: P1 FIRESCOPE formed after the 1970 Southern
      California fires, model for NIMS; P2 EMAC ratified 1996, P.L. 104-321, all 50 states; P3 MABAS in Wisconsin
      from 1987, SB642 signed 2006-04-05; P4 GAO on fusion centers (2007 sustainability, 2010 performance measures);
      P5 FirstNet created by P.L. 112-96, Feb 2012; P6 WisDOT contracts all 72 county highway departments;
      P7 NTSB HWY21FH005: 130 vehicles, 6 killed, operator monitoring deficient
  S4  missing precedents or decay records for any barrier class (cite them); the decay fields left VOID
  S5  the barrier lexicon is PROPOSED: claims it misclassifies
return: same file, a "## #990" section; or dispatch/returns/WO-REVIEW981/<Family>-990.md
```
