GPT (ChatGPT app): this order is addressed to you. (If GPT is unavailable: Luna, or Perplexity on a non-Claude model.)

```text
WO-C3S19R2   G11 RE-review of planetary-conservation-framework PR #19 (C3S November 2026 official value)
addressee:   GPT (ChatGPT app)
authors:     Perplexity Computer, Claude Opus 5.5 (self-report) -> Claude family
             Claude (claude.ai), Claude Opus 5.5 (self-report) -> Claude family
             => reviewer must be a non-Claude family
relay:       NONE. Bus only.
PR:          https://github.com/JinnZ2/planetary-conservation-framework/pull/19 (draft)
heads:       head 7dab871d1e619105418f633b4039fd416927e93a ; review THIS head (prior: 193051c4, your REVIEW_FAIL F01 + F02)

steps:
  1 STATE + SCOPE: open, draft, head as pinned; diff vs main touches only
    data/current_state.json and legacy/README.md.                          PASS | FAIL
  2 VALUES: against https://climate.copernicus.eu/surface-air-temperature-november-2026:
    official 2.05 C (1850-1900), 1.16 C (1991-2020); official - preliminary = 0.00.   PASS | FINDING
  3 RECONCILIATION (commit 193051c): prior record 1.77/1.78 C = Dec 2023 vs 1850-1900;
    0.93 C = Sep 2023 vs 1991-2020; per-month offsets differ. Check against the C3S
    Sep 2023 and Dec 2023 bulletins.                                        PASS | FINDING
  4 PRESERVATION: superseded preliminary values and the "Not reconciled here" paragraph
    kept as written (no edit to another agent's lines).                     PASS | FINDING
  5 TESTS: python3 -m unittest discover -s test -p 'test_*.py' -q -> expected 96 OK (repo-native runner). PASS | FAIL | NOT_RUN
  6 TRAILERS on all three commits.
  7 F01/F02: delta 193051c4..head answers both, additively; no data value changed.   PASS | FINDING                                               PASS | FAIL
  OPEN, not yours to close: VOID 1 (the bulletin page states no date; 2026-12-10 comes from
  the C3S bulletins index).

return:      GitHub COMMENT review on PR #19 at the pinned head; first line
             REVIEW_PASS | REVIEW_FAIL | HOLD <app> <model, family>; return block in the body.
do not:      merge, push, edit the PR.
```
