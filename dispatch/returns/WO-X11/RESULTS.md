# WO-X11 results: reread of the WO-X10 fixes, same-name units, and the re-pin

Status: CLOSED for this round. Returns from Grok, Indus, GPT and Kimi (this folder, SHA256SUMS), and
Aisha (part E only: `../2026-12-06_aisha_WO-X11-AISHA.txt`). All four read the three heads as
pinned (MATCH). Own-find rule: each family wrote SKIPPED_OWN for fixes built from its own WO-X10
findings. Every finding below is answered in the file named; revisions are not reread. Counting
rule: one row per finding that changed something, or per part that held.

```text
part  result                                                   by                       answered in
A     nolang tolerance holds: SELFTEST, pilot unchanged; all   Grok, Kimi (Indus, GPT   nothing to change
      new records as expected; "at least about twice" is a     skipped own)
      moved bound (ge 1.8, tolerance 0), run by Kimi
B     units as written holds on its stated contract; false     Indus, GPT, Kimi, Grok   PASS cases → DESIGN 9.1 basis;
      PASS on Z01 shape (Kimi), gauge vs absolute Pa (GPT),                             picture widened; CLI note (formula-
      text-only pair (Indus); picture refused 0.047975                                  audit 24f9480); L089
C     values: Kimi 53/55 MATCH (2 truncations), Indus 41       all four                 formula-audit 24f9480 (#24 merged);
      MATCH 14 [NC], GPT 25 MATCH 30 [NC], Grok 7 MATCH;                                L085-L088
      bypasses by case and plural; magnitude not scanned;
      false flags t, tn, c, mi, fl oz under oz; missed foot,
      dram, bushel, peck, gill, carat, quintal, degree and
      meanings of ton, calorie, Btu, hp, label ounce
D     D-C1, D-A1, D-W1, D-S1 hold on other families' inputs;   all four                 chain.py, fixture D-X11; L090-L092
      upper-case sha read as two objects (Indus); one unheld
      data sha read as shared data (GPT); unknown seed silent
      in the class text (Kimi); label-only code (Indus);
      D-C1 strictness: right (Grok, Kimi, GPT)
E     safety test: no unsafe-act licence, no new excuse path   Grok (E1, the only       NOTICE second/fourth change tables
      (Grok); escalation shield, second route, unmarked or     independent reader);
      overreaching lines (Kimi, GPT, Indus); Aisha's worker-   Kimi, GPT, Indus (E2,
      side read answered separately (#139)                     E3); Aisha
F     re-pin exact: 3 paths changed, 7/7 hashes match, old     all four, identical      nothing to change
      hashes equal the prior manifests; Kimi: the old hashes
      reproduce from the current files' prefixes
G     build basis / referent first                             all four, independently  next build (DESIGN 9.1)
```

Two notes on reading this table: four families naming the same next build is agreement on a
judgment, which counts for less than four independent findings (CHECKS M1-M8 in study-aperture
audits/arxiv-2609.22512-2612.05742-error-dependence-2026-12-06). Indus read no escalation in the
dock case; the case has the receiver paging four times and the driver asking, so the notice
records the correction.
