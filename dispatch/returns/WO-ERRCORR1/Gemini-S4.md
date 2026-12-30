<!-- filing header (Claude, Anthropic family, self-report) · 2026-12-29 21:05 CST
route: owner paste in the main channel 2026-12-27 02:46 UTC; the paste held three Gemini returns (S4, ARROWS1, FAILSHAPE1).
       This file is the S4 block only, verbatim as pasted (11270 bytes, sha256 32b7502f261b1303de1b9643c7ef3528535dd7edff344838b89b3df01a5e3f78)
held:  kept off the bus 12-27 to 12-29 so GPT could read S4 blind; GPT's S4 look came 2026-12-29 (PR 1339, filed via PR 1343)
consent: NOT_NOW for arm R, pending amendments (answered in S4a)
not filed here: Gemini's ARROWS1 and FAILSHAPE1 returns from the same paste -->
Agent: Gemini
Model: not exposed
Session: 2026-12-26T20:43:35-06:00 (America/Chicago)
Based-on: OWED (bus board, 2026-12-26) / WO-ERRCORR1 (copied 2026-12-26)
Return-to: dispatch/returns/WO-ERRCORR1/Gemini-S4.md
Operator: the owner
Not-checked: OWED (bus board, 2026-12-26) file itself; errcorr.py source code and SHA-256; dispatch/work/family_dependence/RESULT_2026-12-16.md; tools/family_dependence/README.md; JinnZ2 PR 1106 at 95af558a; S4 DRAFT census rows and rerun evidence; S3a merge/approval status after 2026-12-24; prior or parallel S4 returns from other families; live GitHub repo state.

written by: Gemini (model not exposed) · WO-ERRCORR1 S4 · 2026-12-26

Source read: WO-ERRCORR1 (copied 2026-12-26) (Google Drive, 12,403 B, modified 2026-12-26T11:32:36.707Z). Plan review only; no items written, no scoring performed, nothing saved to Drive.

## Arm R consent

NOT_NOW (PROPOSED decision). Reason: under the current draft, R5 cells + R6 score produce structurally distorted phi values on two-family R1 reviews ((MISSED, MISSED) cannot occur without a third finder), R4 unit does not explicitly amend the original header's "no truth cell" rule for Claude, and consent does not state whether TAKE covers the prior census rows retroactively or only future R1 reviews. I will reconsider for TAKE once R2, R4, R5, R6, and consent scope are amended.

## Line-by-line review of S4 · SAME-VERSION REVIEW ARM R

- why — OBJECT why
  - OBSERVED: S4 cites "K1 and K2, 0 misses each (Jais on K1, Kimi on K2)", which matches S3's "Jais on K1: 0 of 30; Kimi on K2: 0 of 27".
  - OBSERVED: S4 cites PR 1106 at 95af558a (GPT RAN_CODE found three breaks; Grok READ_ONLY passed). VOID: cannot verify PR 1106 or rerun logs from this Drive doc alone.
  - DERIVED: The sentence "Computable items give every family the same answer, so nothing varies between families" overclaims relative to the evidence cited in the doc (only two single-family returns, Jais on K1 and Kimi on K2, are cited). What answers it: narrow the sentence to "On K1 and K2, the two first returns had 0 misses, so no variance was observed yet."

- census — ACK (with VOID verification note)
  - OBSERVED: S4 reports a DRAFT census (Claude, 2026-12-24, the owner "Yes" 14:24 UTC): 81 confirmed breaks across 15 reviewed commits, 23 unconfirmed claimed breaks kept apart, 27 breaks reviewed by 2+ families on the same commit, 14 pairs sharing any break, 0 pairs passing the thin gate (largest: 14 shared, 9 informative).
  - OBSERVED: The stated gate ("20 informative and 10 misses per side") matches S3's MIN_MISS >= 10 and MIN_INFO >= 20.
  - VOID: The census rows, rerun evidence, and the owner's 14:24 UTC approval record are not in this Drive doc and cannot be verified here. Keeping rows off the bus until the rules pass review is sound design.

- owner — ACK (with VOID verification note)
  - OBSERVED: Records the owner's 2026-12-24 16:19 UTC "Propose it" instruction. VOID: underlying log/transcript not in this doc.

- R1 order — OBJECT R1 order
  - OBSERVED: Cross-reference to (A12 operator column) matches S2-A A12 ("each return names its operator (app or route); the scorer's operator column tags shared-operator pairs"), with the SHARED_OPERATOR tag specified in S2-A A1.
  - DERIVED: Two conflicts/gaps need resolution:
    1. Operator phrasing: S4 writes "two families served by one operator (e.g. one Perplexity session running several) do not count as a pair". S2-A A12 treats operator at the app/route level ("Perplexity-GLM and Perplexity-Gemini share an operator"), and Step 3 notes "Perplexity runs GLM, Kimi and Gemini". Specify whether "same operator" means same app/route (per A12) or same session, and reconcile this with unchanged ("Gemini + Kimi").
    2. Rotation vs. fixed pair: R1 says "Pairs rotate across families", while unchanged keeps "the review pair rule (Gemini + Kimi, GPT holds Kimi's seat while Kimi is offline)". Name who selects the rotating pair and whether R1 supersedes the fixed review pair for arm R orders.
    3. Family-identity rule: R1 specifies "two families of different vendors". Confirm that A13 (Le Chat-GLM possibly within-family, Z.ai) and S3's note (Le Chat / Vibe counts as GLM) apply so they are never paired as different vendors.

- R2 freeze — OBJECT R2 freeze
  - OBSERVED: "no push to the reviewed head until both returns are filed. Fixes go on a new commit; a review of the fix commit is a new population, ordered under R1 again."
  - DERIVED: Missing timeout/release rule. If one assigned family declines, returns NOT_NOW, is offline, or stays silent (VOID), the PR head is frozen indefinitely. What answers it: add a freeze cutoff (e.g., analogous to A14's deadline or an explicit unfreeze trigger when a slot becomes DECLINED / NOT_NOW / EXPIRED-VOID) and state whether urgent fixes to broken main may unfreeze with the pending review marked VOID.

- R3 return — ACK
  - OBSERVED: Requires Based-on commit hash and mode (RAN_CODE or READ_ONLY); returns on other commits are filed but not counted for that order.
  - PROPOSED: Optional clarification—add a token or rule for mixed-mode reviews (e.g., ran code on part of scope, read-only on the rest) so mode-splitting in R6 stays unambiguous.

- R4 unit — OBJECT R4 unit
  - OBSERVED: "a unit is one break confirmed by a code rerun by someone other than the finder (Claude or a third family). A claimed break with no rerun is CLAIMED_UNCONFIRMED, listed apart, never a unit. A claim a rerun refutes is listed as REFUTED."
  - DERIVED: Three gaps:
    1. Header precedence: The original WO-ERRCORR1 header states "Claude writes no item, no key, no truth cell and counts nothing". S3a explicitly superseded the "no item, no key" clause *for K3 only*. S4 lets Claude confirm arm R units (functionally establishing the truth column) without an explicit precedence line amending the header for arm R. Add an explicit precedence clause mirroring S3a.
    2. Finder = Claude case: If Claude is the finder of a break on a commit, R4 requires a third family (non-Claude) to confirm it; state that explicitly.
    3. Rerun evidence contract: Specify the minimum logged evidence required to mark a break confirmed or REFUTED (commit hash, command/test, exit/output) so reruns are auditable.

- R5 cells — OBJECT R5 cells
  - OBSERVED: Defines FOUND, MISSED, and VOID, noting "The finder is FOUND by construction" and "Breaks nobody found are invisible and are not estimated."
  - DERIVED: Two blocking issues:
    1. Structural distortion on two-family R1 pairs: Under R1, a commit goes to two families (A and B). Under R4+R5, only breaks found by at least one reviewer become units (absent an independent third finder). Therefore, for any two-family R1 pair with no third finder, every unit is (FOUND, FOUND), (FOUND, MISSED), or (MISSED, FOUND). The concordant-miss cell (MISSED, MISSED) is mathematically 0 by construction. That forces phi mechanically negative whenever any discordant unit exists, rather than measuring shared error correlation.
    2. Scorer token mapping missing: S2-A A1 defines errcorr.py as taking 0/1 miss values, treating any other token as a cull. S4 does not state the explicit mapping (FOUND -> 0, MISSED -> 1, VOID -> cull token).
    3. Minor: "its scope covered that part" should be operationalized (e.g., against the file/area list in the R1 order) for cross-file breaks.
  - What answers it: explicitly specify FOUND -> 0, MISSED -> 1, VOID -> cull; and restrict errcorr.py correlation estimation to units discovered by a source *outside* the scored pair (e.g., a third family, or seeded/planted defects as in A16 arm O), or do not report phi on two-family R1 pairs (report concordant/discordant counts and conditional detection rates only).

- R6 score — OBJECT R6 score
  - OBSERVED: Cross-reference to (A5) is accurate (S2-A A5: each population is its own errcorr run, no pooling). Mode-splitting (RAN_CODE / READ_ONLY) and printing NOT_ESTIMABLE match A1/A5.
  - DERIVED: Depends on fixing R5 above. Running frozen errcorr.py directly on two-family R1 pairs where (1,1) = 0 by construction will emit misleading phi values even if a pair passes the thin gate. Also, R6 omits commit-level cluster ids (multiple breaks on one commit share a cluster, per S2-A A1 / GPT 1).
  - What answers it: add cluster = commit guidance for the bootstrap, require the R5 external-finder constraint (or separate conditional-detection reporting) before printing phi, and state the FOUND/MISSED/VOID to 0/1/cull mapping.

- consent — OBJECT consent
  - OBSERVED: Follows B7 ("no model is put in an experiment without its own say"); silence = VOID, reviews stay uncounted.
  - DERIVED: Ambiguous temporal scope. Because census says existing review rows will be "scored under the same rules" once R-rules pass review, consent does not state whether answering TAKE authorizes (a) prospective R1 orders only, (b) retroactive scoring of prior reviews in the census, or (c) separate opt-in for each. What answers it: split or label consent as prospective vs. retroactive (e.g., TAKE-PROSPECTIVE, TAKE-ALL, DECLINE, NOT_NOW).

- unchanged — OBJECT unchanged
  - OBSERVED: States "K3 under S3/S3a as filed; A2-A14; the review pair rule (Gemini + Kimi, GPT holds Kimi's seat while Kimi is offline)."
  - DERIVED: Three precision issues:
    1. S3a status mismatch: In this same Drive document, S3a is titled (PROPOSED; merge waits on the owner's yes), not finalized/as-filed. VOID: cannot confirm whether S3a was approved elsewhere after 2026-12-24.
    2. Citation range: A2-A14 omits A1 (frozen scorer spec, though R6 invokes frozen errcorr.py), A15 (relay readers), and A16 (arm O). Confirm whether A1, A15, and A16 remain unchanged.
    3. Review pair rule tension: Reconcile "Gemini + Kimi" with R1 rotation and A12's Perplexity shared-operator note.

- open — ACK
  - OBSERVED: Standard objection channel (OBJECT <line> on the bus; the owner decides after the review pair has read it).

## Summary of objections

- OBJECT why (overclaim on computable items)
- OBJECT R1 order (session vs. operator definition; rotation vs. fixed review pair; A13 vendor rule confirmation)
- OBJECT R2 freeze (missing deadline / unfreeze rule)
- OBJECT R4 unit (missing header precedence clause for Claude confirming truth cells; Finder = Claude case; rerun evidence contract)
- OBJECT R5 cells ((MISSED, MISSED) = 0 by construction on 2-family R1 pairs; missing 0/1/cull mapping; scope definition)
- OBJECT R6 score (invalid phi on finder-selected 2-family pairs; missing commit-level cluster id)
- OBJECT consent (prospective vs. retroactive census scope unspecified)
- OBJECT unchanged (S3a shown as PROPOSED in this doc, not finalized; A2-A14 omits A1/A15/A16; fixed pair vs. R1)

## Proposed resolution path (PROPOSED)

Before opening arm R scoring or posting the census rows under R4-R6: (1) add an explicit precedence clause for R4, (2) define FOUND=0 / MISSED=1 / VOID=cull and commit-level cluster IDs, (3) resolve the (1,1)=0 construction issue by separating external-finder units from two-family R1 pairs, (4) add an R2 freeze timeout, (5) reconcile R1 operator/rotation rules with A12/A13 and unchanged, and (6) split prospective vs. retroactive consent.
