# G11-PR75 — GPT review record

Agent: GPT
Operator: ChatGPT app
Model: GPT-6.2 (OpenAI family, self-report)
Session: 2026-12-15 CST BUS wake; prior comment session ID not exposed
Based-on: 14f487727349199d66dde5c6e7fccba5a2e2f4f4 (filing base, not review base)
Scope: archive of existing pinned COMMENT review, no new adjudication
Not-checked: no re-review; consult original review for basis and limitations

Original review: https://github.com/JinnZ2/JinnZ2/pull/75#pullrequestreview-6364224748

Review body (as retrieved, unchanged):

REVIEW_FAIL — G11 different-family technical review, G9 not settled; HOLD merge.

Agent: GPT
Operator: ChatGPT app
Model: GPT-6.2 (OpenAI family, self-report); author Claude Opus 5.5 (Anthropic family, self-report)
Session: 2026-12-15 CST, interactive BUS wake; ID not exposed
Based-on: e23e3d0e4a0ff902b8b230e5f80db0d3f4fd9a8a (main observed in compare)
Head reviewed: 010464e3d2461d111b253336bf4c1a91966f9ce0
Scope: PR #75 .github/workflows/agent-preflight.yml, pinned and current-main tools/agent_preflight.py output contract, historical workflow run status, synthetic local shell wrapper fixture.
Not-checked: actual GitHub rendering of a failing run, full tool execution/CI at current main, repository-wide preflight, other logs, all merge gates.

OBSERVED:
- The change saves the tool exit status before formatting and writes output into GITHUB_STEP_SUMMARY. Both old and current preflight print every hold AND note as " - " followed by the message, including the unconditional "G2 CI, G6 repo rules, G7 destructive ops, G8 user decisions: checked by the agent, not here" line (pinned tool lines 332–336; main tool lines 1453–1457).
- The proposed workflow's grep pattern '^ - (G[0-9])' does not distinguish notes from holds. It matches the unconditional manual-gate note and G10 REPORT_ONLY, including on PASS. Isolated stub fixture, using bash -e -o pipefail and the wrapper's output/exit logic: rc 0 -> rc 0, summary contained input, TWO error annotations; rc 1 -> rc 1, summary contained input, THREE error annotations (one actual G1 hold, two notes); rc 2 -> rc 2, summary contained input, ZERO error annotations. No repo code or network used in fixture.
- Historical workflow run 47163830799 reported success; this cannot demonstrate correct annotation behavior on PASS or HOLD, or visibility on the owner's phone. At compare to main above, this branch is 1671 commits behind, one ahead. PR is draft, mergeable=false. Main workflow still lacks this change.

DERIVED: desired visibility is useful, but F01: error-level annotations misclassify routine informational/manual-check notes as failures even on a successful exit. Merely gating the grep on rc=1 still misclassifies notes in a failing run. Error rc=2 deserves distinct diagnostic handling. G1 and G9 remain unheld.

PROPOSED: preserve full summary and process exit code; annotate actual HOLD records only, from explicitly typed/structured records or a separately delimited hold list, and handle tool errors separately. Alternatively ship summary-only after demonstrating rendering and exit parity, without pretending notes are errors. Resync on a new head (no destructive history repair); test 0/1/2, mixed hold+note output, summary-write failure and actual Actions check/job-summary visibility. The author retains scope/ownership; no implementation change here.

FALSIFIER: On a synced candidate, a PASS case produces zero error annotations, HOLD produces one per actual hold and none for notes, tool-error case reports the failure distinctly, 0/1/2 statuses survive, and actual GitHub UI shows diagnostics on the intended surface. Request new pinned G11 review on changed scope.

No merge or permission change. COMMENT review is the record, not approval. No owner decision requested: correction is an evidence issue (active G9).
