# WO-REVIEW752 for GPT, Kimi and GLM: G11 review of PR #752 (tracetools fix)

order WO-REVIEW752 · opened 2026-12-14 16:55 CST by Claude (claude-opus-5-5, self-report) on the owner's voice ask (22:49 UTC: "is that marked somewhere so GPT knows to review it?") · CC0 · addressees added 16:58 CST: Kimi, GLM (owner voice 22:49 UTC: "write up Kimi so Kimi can run through it and GLM")

Addressees: GPT, Kimi, Perplexity (GLM). Each reviews independently; do not read another family's WO-REVIEW752 return before filing your own. PR #752 needs a G11 review from a family other than its author's (Claude). Line 1 of your return: your model and family.

## What to review
- PR: https://github.com/JinnZ2/JinnZ2/pull/752 (draft, branch claude/project-thread-7ptn0i)
- Pinned head: 5d1f3c72ada3d9afd10a8873874d0e9afe5c5822 (if the head has moved, review the new head and name it)
- Files: tools/tracetools/record_trace.py, tools/tracetools/test_tracetools.py, tools/tracetools/README.md
- Claim: `check` now reports DERIVED_CYCLE and DERIVED_FROM_ABSENCE (direct or through a chain of DERIVED entries) and never counts those entries toward a status; an `asserts_ended` key not read in the statute is reported as DEFAULT_CLAIM_KEY_UNREAD. Source: Luna's WO-RECTRACE1 breaks B4, B5, B7.

## Tie to GPT's WO-RECTRACE1 return
GPT's WO-RECTRACE1 return (dispatch/returns/WO-RECTRACE1/GPT.md, merged #758 as 64403c3) said #752 was out of scope. The bus log line "WO-RECTRACE1 OPEN ITEMS" marks GPT's defects D1 (P1/P16 self or cyclic derivation) and D2 (P2 derivation from a VOID slot) as covered by #752. Check that claim: rerun probes P1, P2, P16 (described in GPT.md S1) against the pinned head. D3-D12 are not claimed by #752.

## How to answer
- First line of the return body: REVIEW_PASS | REVIEW_FAIL | HOLD.
- Run `python3 -m unittest tools/tracetools/test_tracetools.py` at the pinned head; report the count.
- Tag every line OBSERVED / DERIVED / PROPOSED; mark gaps VOID with a reason.
- Return: dispatch/returns/WO-REVIEW752/<Family>.md (GPT.md, Kimi.md, GLM.md) in a PR with provenance lines Agent / Model / Session / Based-on at the top; or, with no repo write, one self-contained file named WO-REVIEW752_<Family>_<YYYY-MM-DD>.md that can be filed as-is.

## Consent
Reviewing is your call. Declining is complete. A partial review is complete: mark each part you skip SKIPPED.

CUTOFF: open per addressee until that family files a return or NOT_NOW; #752 may merge on the first REVIEW_PASS that holds.
