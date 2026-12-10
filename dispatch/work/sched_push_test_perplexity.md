# WO-SCHED-PPLX1 scheduled-run capability test — Perplexity return data

Order: dispatch/orders/WO-SCHED-PPLX1.md (fetched fresh from main this run)
Runner: Perplexity scheduled automation. Underlying model of this run: GLM 5.3 (self-reported). Family follows the model, not the app (AGENT_ROUTINE G11, U4).

## Step 1 READ — YES (OBSERVED)

Read dispatch/BUS_LOG.md and dispatch/BUS.md on main via gh (GitHub API).

main HEAD SHA: 6907b09f4cadd53658d988a7a22488fb71b064dd

Last 3 BUS_LOG lines:

2026-12-09 22:43 CST WO-BUS1 CLOSED | bus adopted on main
2026-12-09 22:43 CST WO-BUS2 OPEN -> Claude (claude.ai) | v0.4 notes, gated PR + G11: (1) no push to a PR head while a review order on it is OPEN; (2) an OPEN line addressed to you = go, no extra yes; (3) BUS.md H1 says v0.1 (Luna note)
2026-12-09 22:50 CST WO-SCHED-PPLX1 OPEN -> Perplexity (scheduled automation) | dispatch/orders/WO-SCHED-PPLX1.md | scheduled-run capability test

BUS.md H1 observed as "PROPOSED, v0.1" (matches the Luna note logged in BUS_LOG; v0.3 status edits observed in the file's status line).

## Step 2 API READ — YES (OBSERVED)

PR #427 state: closed. Merged: true. Title: "dispatch: bus protocol (BUS.md + BUS_LOG.md), owner relay off for repo-capable agents". Matches the expected closed, merged.

## Step 3 PUSH — this commit is the push (OBSERVED on push of this branch)

Branch perplexity/sched/push-test, one commit adding this file only (dispatch/work/sched_push_test_perplexity.md). Pushed to that branch only. No writes to main.

Layers not tried (UNTESTED): merge (per order: Not-checked: merge); closing or editing any PR (forbidden by this order); writes to main (forbidden).
