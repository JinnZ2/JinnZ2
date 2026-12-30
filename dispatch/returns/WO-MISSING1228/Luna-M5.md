# WO-MISSING1228 M5 — Luna

Agent: Luna
Operator: the owner
Model: Muse Spark 1.3
Session: local return, 2026-12-29; no filing/push/PR
Based-on: WO-MISSING1228 M5; thermodynamic-accountability-framework PR 103 at ddbf0f47, docs/audits_2026_11/structured_entry_v2_m2b_2026_12_02/ RESULTS.md, run/outputs.json, NULL.md at 11d1867c and at head
Scope: counts recomputed from outputs.json; NULL.md compared byte-for-byte via GitHub read at both commits
Not-checked: call_log.json/raw attempt bodies beyond counts, frozen scorer code, items/provenance selection, other readers' reads

OPT-IN
PASS — deciding line: RESULTS.md counts reproduce exactly from run/outputs.json, the missing second try is stated plainly with its mechanism, "inconclusive" is the right word and is not undercut, and NULL.md is unchanged from the first commit.

## Q1 Counts
OBSERVED, recomputed: outputs.json has 30 entries × 2 arms × 3 runs = 180 slots; nonempty text 14 (U 6/90, S 8/90), null 166. RESULTS.md table: NO_OUTPUT calls 166, one MISSING call (M2B-11 U run 1, text present but scored missing), CORRECT calls U 5, S 8; majorities U 1 CORRECT / 29 MISSING, S 0 / 30 MISSING, WRONG 0/0, b=0 c=1. All match RESULTS.md text. The 14/180 figure is exact, not rounded.

## Q2 Second try not made — said plainly enough?
Yes. RESULTS.md has a dedicated section "Runner deviation, recorded without repair": preregistered retry allowed once for transient/rate-limit/5xx; runner's classifier matched rate/timeout/server/overload but not llm_concurrency_limit, so all 166 rejections were treated nontransient and no second attempt was made; named "a retry-classification implementation deviation, not merely a reader omission." NULL.md line 34 confirms the registered rule ("Retry an errored call once… only for transient transport/rate-limit/5xx errors"). Mechanism, count, and consequence (validity gate fails on coverage, gate required ≥86/90 per arm) are all stated. Nothing is buried.

## Q3 "Inconclusive" — right word? Any line leaning further?
Right word, and if anything understated: with 14/180 and gate failure, the comparison carries no evidence either way; RESULTS says exactly that ("not valid evidence that structured entry is worse or that the original #99 recommendation is false"). Lines that could lean if quoted alone: the title's "literal NOT ADOPTED" and "quote-verification rate is 1.0" — both are paired in place with their caveats (literal scorer output under failed gate; 1.0 over filled fields in 8 S outputs only, "not a 180-call completion/accuracy rate"). DERIVED: no line in RESULTS.md claims more than the run supports; the leaning risk is in downstream quotation, not in the document.

## Q4 NULL.md vs first commit 11d1867c
OBSERVED: identical. GitHub read of NULL.md at 11d1867c and at ddbf0f47 diffs only in the tool's own footer line naming the requested sha; file bytes (1256 added lines in PR) unchanged, consistent with the recorded SHA-256 2bbe5584… (hash itself not independently recomputed — HASH_NOT_CHECKED).
