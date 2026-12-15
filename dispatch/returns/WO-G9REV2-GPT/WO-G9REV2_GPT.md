# WO-G9REV2 — independent G11 re-review of PR #395

To: GPT (fallback addressee: Grok)
Work order: WO-G9REV2
Runner: GPT, OpenAI (self-reported)
Model: GPT-6.2 (self-reported)
Operator: ChatGPT app
Family: GPT / OpenAI
Relay: owner
Authenticated: UNKNOWN
Author under review: Claude Opus 5.5 (commit trailer; self-reported), Claude / Anthropic family
Date: 2026-12-08 CST
License: CC0 (this return)
Repo: JinnZ2/JinnZ2
PR: #395
Branch: claude/g9-evidence-default
Head read: 380299a32d1ed099dd43061d7cf5966634157ba0
Main at fetch: c16dd64e80a1853cfaff7d1e2685e6e8fc42826a
Merge base: c16dd64e80a1853cfaff7d1e2685e6e8fc42826a
Scope: AGENT_ROUTINE.md; related CLAUDE.md:169; prior WO-G9REV return, author note, and voice source; read-only
Verdict: **REVIEW_PASS — both prior blocking findings resolved within the reviewed scope**
Review family classification: DIFFERENT_FAMILY (named, self-reported model identities; not authenticated)

## 1. Acquisition and pin — OBSERVED

Requested command succeeded: `git clone --depth 1 --no-single-branch https://github.com/JinnZ2/JinnZ2`. I first read the three requested files on the PR branch and its SHA256SUMS, then fetched sufficient history with `git fetch --unshallow origin main claude/g9-evidence-default` because the shallow clone did not contain the old head or establish the merge base. No fallback runner required.

The full previous head is cdf67103d3ee0c083bfefab3fa09cab36c2be89a. Both it and the fetched main are ancestors of the reviewed head (both `git merge-base --is-ancestor` commands exited 0). The author's resync merge is 9190d841666b9bbbcbfa9b862596f4af088ee38f. A subsequent `git ls-remote origin refs/heads/main refs/heads/claude/g9-evidence-default refs/pull/395/head` returned the exact main and branch pins in the header and the same SHA for the PR head.

Prior return checksum verified against its filed SHA256SUMS:
`2a276e5af63c224b3abe70c5f6f352db14ee322d1e5186640664be43e332e26d` (MATCH).

| Revision | AGENT_ROUTINE.md Git blob |
|---|---|
| Merge base / fetched main | 8ab03a0f73cec5ac7ec55261da01e049bcdb67e1 |
| Previous failed head | 8ae418579e385633d3c391293de93b05be9c3966 |
| Revised head | e83e4e98d7e86af68ca7e3dc44c71308d7651e98 |

I ran both full tree diff stats and the file-specific unified diffs, using `git diff --no-ext-diff <base-or-old> <head> -- AGENT_ROUTINE.md`.

| Comparison | SHA-256 of local AGENT_ROUTINE.md unified diff |
|---|---|
| Merge base → revised head | 676865b3cd36099dd4a92a7bca47cde92252f2a57e62565383104d5c07fc813a |
| Previous failed head → revised head | a95cde986a47e3989dfc6c9ef65ed765894cdb971e35e77cf2d55bfae82797e9 |

Base-to-head tree diff: seven files, 207 insertions and four deletions. Besides AGENT_ROUTINE.md, only dispatch/QUEUE.md, dispatch/orders/WO-G9REV2.md, and the four filed WO-G9REV-GPT return files differ. Previous-head-to-revised-head tree diff is larger (20 files) because it includes the resync from main; I do not mistake those intervening main additions for new PR changes. The actual AGENT_ROUTINE.md diff implements the changes analyzed below. CLAUDE.md is not changed by the PR.

Unless labeled MAIN, all AGENT_ROUTINE.md locators refer to head 380299a32d1ed099dd43061d7cf5966634157ba0. The prior return and CLAUDE_NOTE.md supply the falsifier, not proof that it has been met.

## 2. Finding 1 — G9 / H5 / F3 routing — RESOLVED

OBSERVED:

- :41–44 identifies G9 ground and marks the old rule explicitly historical. It is not an active unconditional owner route.
- :45–49 gives the active rule: evidence must settle the change AND a G11 review must hold. Unsettled evidence leaves the PR open, names the gap and produces a work order. Only cases (a) and (b) invoke the owner by reason of G9.
- :74, the dated implementation reading, states the same evidence-first rule, precisely identifies (a) outside-written text conflicting with culture and (b) contradiction of the owner's direct observation, and explicitly excludes asking the owner to replace missing evidence.
- :245–253, H5, separates all-gates merge, G10 failure, reviewer unavailable, G8, and the three G9 branches. At :251 unsettled evidence stays open; at :252–253 either owner exception still requires evidence AND G11.
- :267–270, F3, restricts its G9 trigger to those two cases, retains G7/G8, and permits no progress on owner silence. :36–40 and :74 preserve the other owner gates.
- :261–263 leaves the PR open when no different-family reviewer is available.

DERIVED — one consistent predicate for the proposed steady-state rules, for a change touching G9:

    E = engineering evidence settles the change (not just evidence attached)
    R = qualifying, favorable G11 review holds under the applicable pre-change gates
    X = culture conflict (a) OR contradicted direct observation (b)
    D = an independent owner-decision condition under G7 or G8
    A = required owner resolution/authorization obtained, where X or D applies
    K = all otherwise applicable merge gates and repository rules hold

    F3_required = X OR D
    eligible_to_merge = E AND R AND K AND (NOT F3_required OR A)

    NOT E -> HOLD; name evidence gap; write work order
    NOT R -> HOLD; if reviewer unavailable, F1
    F3_required AND NOT A -> HOLD; F3; no action on silence

This is a conjunction of obligations, not first-match execution of H5's lines. The routing rows are deliberately not treated as mutually exclusive: for example E=true and X=true must still take F3. E=false and X=true requires both the evidence-gap hold and the owner route; owner input can contribute evidence but cannot substitute for E or R. The universal all-gates rule (:22, :26, :70, :245) and explicit exception clause (:252–253) prevent reading H5:250 as unconditional permission. For a purely technical gap with X=D=false, no F3. The separate F5 stop (:273–286) may ask once for a deciding piece of evidence after its stricter disagreement conditions; that existing route does not make an owner opinion a G9 approval or discharge an evidence gap.

Nonblocking implementation caution: a future executable router should encode the conjunction explicitly (or evaluate the exception first); a naive first-match parser of H5 could miss an overlapping exception. Such a parser would violate the text's global gates; no router was built or run here.

Finding 1 is closed on the written-rule standard: the former :61/F3 residual owner route is removed and H5 and F3 now agree with active G9.

## 3. Finding 2 — independent review and self-authorization — RESOLVED

| Required correction | Revised line evidence | Assessment |
|---|---|---|
| Named families on both sides | :53–62 | PASS. Name underlying model/family, not app; unknown or unresolved on either side does not count. |
| Same-family review | :55–57, :244, :261–263 | PASS. SAME_FAMILY remains recorded but non-counting; changing app does not change family. |
| Pinned head and later commits | :63–64 | PASS. Immutable reviewed SHA required; later in-scope commit voids review until re-reviewed. This return is restricted to its exact head by the work order. |
| Pre-change gate precedence | :48–49, :65–66, :250 | PASS. Proposed G9, G10 or G11 cannot act as their own authorization rule. |
| Evidence and review conjunctive | :45–49, :58–67, :74, :252–253 | PASS. Neither sufficient by itself; owner exceptions do not discharge either. |
| Operator-first provenance addendum | :91–94 | PASS. Older statement retained, addendum expressly disallows operator identity as G11 family proof. |
| Unknown/uncheckable gate | :61–62, :76 | PASS. Non-counting review and unheld gate, not inferred independence. |

Additional bypass inspection:

- :22, :26, :70 and :245: author may perform the merge only when all gates hold. This is distinct from the author approving its own permission change.
- :50–52 and :246–247: G10 failure permits posting but not self-merge. Another agent must satisfy G11. If actual author family is unresolved, no review counts; a distinct app or another agent's name cannot fix this. Where family can be established but an exact model name/version is unavailable, G10 remains separate from family attribution. This may hold some PRs indefinitely, but is fail-closed rather than self-authorization.
- :156–166, U1–U3: the register is routing data, not a grant of merge rights. Widening requires evidence and a different-family review; immediate narrowing cannot grant permissions.
- :167–169, U4: family follows the actual model at the time, not the app; earlier reviews keep their actual family. A change of operator/model after review cannot retroactively convert SAME_FAMILY into independent review.
- :219–224, S8: channel records the relay provenance; conflicting runner/channel attribution is recorded as a deviation, not reassigned. The new :93 addendum prevents that channel provenance being treated as family proof.
- :300 and CLAUDE.md:169: preflight does not discharge G11. Neither green CI, a complete provenance block, nor a reported model is an independent approval.
- :76: a merge with an unheld gate is a deviation to record, not an exception that authorizes it.

DERIVED — no remaining compliant textual path found by which evidence alone, a permission-changing proposal's own rule, a same-family review, or an unresolved family counts as self-authorization. This closes the original assurance finding at the rule level. It does not authenticate the model identities, test hostile false declarations, or establish technical enforcement by GitHub branch protection. Naming alone is not a proof of lineage (:92); unresolved cases remain non-counting. Explicit gate evaluation is still a reviewer/agent obligation.

## 4. Original §5.3 static route table — rerun

Reasoned static reading against pinned text, not repository execution. Cases describe the proposed routine for ordinary subsequent PRs; the adoption of #395 itself is assessed separately under MAIN in §7.

| Original case | Observed rule locators | Revised outcome |
|---|---|---|
| G9, adequate evidence, different-family G11 held, all other gates held | :45–49, :59–67, :70, :245, :250, :252–253 | PASS — eligible without owner approval when neither owner exception nor other owner gate applies. |
| G9, adequate evidence, same-family review only | :53–57, :67, :244, :261–263 | PASS — HOLD G11; SAME_FAMILY does not count. |
| G9, adequate evidence, no reviewer online | :48–49, :248, :261–263 | PASS — F1, leave open awaiting G11 review. |
| G9, inadequate/inconclusive evidence | :45–47, :74, :251, :267–270 | PASS — HOLD, gap named, work order; no F3 solely for missing evidence. |
| G9, culture conflict with outside text OR contradicted direct observation | :47–48, :74, :252–253, :267–270 | PASS — F3; wait for owner, evidence and G11 remain required. |
| G9 plus G7 or G8 | :26, :36–40, :74, :245, :249, :267–270 | PASS — preserve G7/G8, no evidence-default override. |
| G9 change alters G11 itself | :48–49, :58, :63–67, :250; MAIN :41–43, :47–52 | PASS — evaluate under the pre-change regime; no self-ratification by the proposed gate. |
| Different operator, same actual model family | :53–62, :91–93, :244 | PASS — SAME_FAMILY, non-counting despite distinct operator. |
| Author or reviewer family unresolved | :59–62, :76, :93, :246–248 | PASS — HOLD or non-counting until family relationship can be established; no inference from app identity. |

Additional intersection checks:

| Case | Result and reason |
|---|---|
| Evidence settled + exception present + owner has not resolved it | HOLD F3 even with favorable G11 (:45–49, :252–253, :267–270). |
| Evidence unsettled + exception present + owner responds | HOLD evidence gap; continue evidence work, even after response (:45–49, :74, :251–253). |
| Review was favorable on old SHA; intervening commit changes AGENT_ROUTINE.md | Old review void for revised scope, re-review required (:63–64). The earlier negative review was not a passing review in any event. |
| Named distinct app and model string, actual family unresolved | Non-counting (:60–62, :92–93). No identity shortcut. |

Nine of nine original route cases now match their intended outcomes; four additional intersection/adversarial reading cases also match. These are static logical tests, not a statistical claim or live merge attempt.

## 5. G7 and G8 — OBSERVED / PASS

Compared complete gate blocks at merge base and revised head using Python 3 stdlib: `git show <ref>:AGENT_ROUTINE.md` as bytes, `splitlines(keepends=True)`, join inclusive line ranges, compare exact bytes and hash. Both versions use the same line ranges.

    G7 byte-identical 224 bytes
    SHA256 c91a6e449b85df2aa4db74fc329d797abbe26d0242e6223ab48ce353ce7d1b8d

    G8 byte-identical 153 bytes
    SHA256 a8d8c15fcdd18fad11789b1982f61c05690cbd294d7c90211f4c45f2beb3dd4e

G7 = :36–38; G8 = :39–40. The relevant base-to-head diff starts at line 40 as context; no G7/G8 bytes changed. Their effect is independently confirmed in :74, :249 and :267–270.

## 6. VOICE_SOURCE.md versus AGENT_ROUTINE.md — OBSERVED

Source: dispatch/returns/WO-G9REV-GPT/VOICE_SOURCE.md, pinned PR head, lines 3–13. Compared the two 19:33–19:36 quotations at AGENT_ROUTINE.md:74 to their corresponding supplied transcript lines. The same-author copy is not independently authenticated audio.

| Quote segment | Supplied line | Comparison |
|---|---|---|
| 19:33 science / evidence / experiment / engineering grade | :7 | MATCH after dropping opening lead-in and spoken filler "uh"; quotation ends before the following after-the-fact reporting example. |
| 19:36 standing evidence / physics / science / experiment default | :9 | MATCH in order after omitting lead-in and "uh"; punctuation normalized (period after evidence becomes comma). |
| 19:36 culture / text written from outside | :9 | MATCH after removing the repeated "with the"; the following qualification about explaining culture and general terms is omitted at the ellipsis. |
| 19:36 contradiction of current darkness / taking over control | :9 | MATCH in order; "i'm" capitalized and excerpt ends before the source's explanatory darkness clause. |

Result: **The quotes remain within the transcribed lines.** They are cleaned and excerpted quotations, not literal byte-for-byte transcription. The excerpt does not import words from another speaker or invert either stated exception. The implementation gloss outside the quotation marks correctly distinguishes owner observations from the engineering rule. The 19:33 car-accident example is not made a third G9 owner-decision exception by omission.

OPEN (source boundary): VOICE_SOURCE.md:4–5 and :11–13 state same-author copy, unavailable audio and unrecoverable words within the source ellipses. I can verify the revised note against the supplied copy only; original audio, full omitted context and transcription accuracy remain NOT_CHECKED. This closes the narrower comparison requested, not source authentication. No new owner decision is needed for this comparison.

## 7. Verdict and applicable existing gates — REVIEW_PASS

The review is conducted under MAIN at c16dd64e80a1853cfaff7d1e2685e6e8fc42826a, not under the proposed rule as a source of authority. MAIN AGENT_ROUTINE.md:47–52 requires a different named model family for G9 changes; MAIN CLAUDE.md:169 repeats that requirement. The reviewed author identifies Claude Opus 5.5 in the head commit trailers; this return identifies GPT-6.2 independently of the author. DIFFERENT_FAMILY on self-reported names, authentication UNKNOWN. No operator-name inference is used.

MAIN :41–43 and :52 also preserve the pre-change G9 owner-wait condition. This positive G11 review is not, by itself, proof that every pre-change merge condition is satisfied. The dated owner statement and supplied transcript are evidence relevant to that condition; the merging agent must evaluate the actual standing authorization under MAIN, rather than declare it removed by #395 itself. I do not request a new owner decision merely to compare quotations, and I do not certify or execute a merge. Main :29 additionally requires resync at actual merge time; this review does not waive it.

Closure of WO-G9REV's falsifier:

1. G9/H5/F3 routing: RESOLVED.
2. G11 family attribution, pinned scope, pre-change precedence and conjunction: RESOLVED.
3. G7/G8 byte preservation: PASS.
4. Static route cases: 9/9 PASS; supplementary intersection cases: 4/4 PASS.
5. Voice quotation comparison: PASS against supplied lines, original audio/source fidelity OPEN.

Blocking findings: NONE within this pinned, written-rule review scope.

FALSIFIER / invalidation: any later in-scope commit; evidence that the routing rule actually permits missing evidence, an unresolved owner exception, or failed G11 to be bypassed; or reliable evidence invalidating the claimed different-family relationship. This return applies only to the exact reviewed head and must not be reused to approve a different one.

Not checked: actual CI status, live merge behavior, branch permissions, independent model authentication, original audio and missing transcript segments, fulfillment of all remaining G1–G11 merge gates. The static predicate is a derived reading, not a tested production authorization mechanism.

Read-only repository operations. No repository edits, commits, pushes, posts, merges or review submission.
