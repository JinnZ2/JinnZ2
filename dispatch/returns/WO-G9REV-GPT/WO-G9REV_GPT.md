# WO-G9REV — independent G11 review of PR #395

To: GPT (fallback addressee; original addressee Kimi)
Work order: WO-G9REV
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
Head read: cdf67103d3ee0c083bfefab3fa09cab36c2be89a
Main at fetch: c4a86d04bc3e57fc07b5019259e6689e0481b134
Merge base: b5ce72c8e6066b8cc54667194a012333a8210de8
Scope: AGENT_ROUTINE.md; related repository rule CLAUDE.md:169; read-only
Verdict: **REVIEW_FAIL — routing and review-assurance corrections needed**
Review family classification: DIFFERENT_FAMILY (on named, self-reported model identities; not authenticated)

## 1. Acquisition and pin — OBSERVED

The requested clone and fetch succeeded. I ran the specified three-dot diff locally. The GitHub PR metadata independently returned the same head SHA. The branch changes one file, AGENT_ROUTINE.md, with eight insertions and two deletions.

- Head AGENT_ROUTINE.md blob: 8ae418579e385633d3c391293de93b05be9c3966
- Merge-base and fetched-main AGENT_ROUTINE.md blob: 8ab03a0f73cec5ac7ec55261da01e049bcdb67e1
- SHA-256 of the local unified diff: 67356573c0dc838fa6e7ca1b6929edd5af3da79b662ba2cbb3456ed14eea716d
- Main advanced after the branch diverged: the additional paths were dispatch/QUEUE.md and dispatch/orders/WO-G9REV.md. AGENT_ROUTINE.md itself did not change on main. This review does not waive G1 resync.

All line numbers below refer to the pinned head, not the moving branch. I did not edit, commit, push, post or merge.

## 2. Owner's words and scope

OBSERVED — AGENT_ROUTINE.md:61 contains two attributed voice excerpts dated 2026-12-08 19:33–19:36 CST. One places the question with science, evidence and experiments at engineering grade; the second gives an evidence/physics/science default, with an exception for text written from outside that conflicts with the owner's culture, and the direct-observation example of darkness. The subsequent implementation gloss is labeled “Reading:” rather than placed inside the quotation marks.

DERIVED — the evidence default and both stated exceptions match the supplied WO-G9REV scope. The requirement for different-family review is separately an implementation/merge-gate requirement, not presented as a verbatim owner quotation. Neither G7 nor G8 is waived by the new note. No additional domain of owner decision is assigned by the two exceptions.

OPEN — the exact words and the completeness of the ellipses are NOT_CHECKED against the original voice/transcript. Searching the cloned head outside AGENT_ROUTINE.md for both quoted opening phrases returned no matches. The work order supplies the meaning but not an independent transcript. It would be circular to use the author's own quote as independent proof of the author's quotation fidelity. This is a source limitation, not an allegation of incorrect quotation.

One scope distinction needs to be explicit: line 61 also says “Where evidence cannot settle a G9 change, F3 applies as before.” That is a preserved fallback outside the two enumerated cases. It does not authorize a merge on absent evidence, but it could mean asking the owner about an otherwise purely technical question. The work order says the owner is asked only in the two cases. Thus the difference is not an invented third cultural/observation exception; it is an unresolved routing interpretation of the carried-over F3. I do not treat a technical question without evidence as transferred authority to resolve it by personal preference.

## 3. All G9 owner-routing references — OBSERVED / DERIVED

| Locator | Finding | Assessment |
|---|---|---|
| AGENT_ROUTINE.md:41–45 | Old “Those always wait for the user” remains at line 43, immediately followed by a dated supersession marker. | Historical preservation, not an active unconditional routing rule under the natural reading. Marker placement is less precise than separately marking the old text and stating the active rule. |
| AGENT_ROUTINE.md:49–54 | G11 requires a different named model family when G9 ground is touched; the old G9-always-waits parenthesis was replaced. | PASS. No unconditional owner route. |
| AGENT_ROUTINE.md:61 | Evidence trail plus G11; explicit two owner exceptions; evidence insufficient → F3. | Conditional, not unconditional. F3 trigger needs reconciliation with the “only” language. |
| AGENT_ROUTINE.md:231–237 | H5 preserves the all-gates route, the unnamed-author review route, and F1; G8 and G9 now have separate routes. H5 says G9 owner “only for” the two exceptions. | No unconditional G9 owner route. H5 does not mention line 61's insufficient-evidence F3 path. |
| AGENT_ROUTINE.md:251–253 | F3 still reads “owner decision needed (G7, G8, G9)” and retains the wait/no-action-on-silence rule. | Grammatically conditional, not proof that every G9 change needs the owner. However, bare G9 in the parenthesis permits the old classification to persist in a routing implementation. There is no explicit predicate distinguishing satisfied-evidence G9 from G9 needing F3. |
| AGENT_ROUTINE.md:256–268 | F5 has a separate, narrowly conditioned disagreement stop and one owner ask. | Existing special route unchanged; not an unconditional G9 rule. |

Strict answer to step 3: **zero active, unambiguously unconditional G9-to-owner rules found**. The old sentence physically remains at :43, and :251–253 remains an ambiguous residual route, so I do not certify the routing as deterministic.

## 4. G7 and G8 — OBSERVED

PASS. A Python 3 stdlib byte comparison of the complete gate lines at the merge base and head returned:

    G7 byte-identical (lines 36–38)
    G8 byte-identical (lines 39–40)

G8 still routes to F3 at :235; G7 still waits for the user at :38. F3 remains available to both. Existing G7/G8 constraints are conjunctive with G9, not overridden by it. For example, calling a licence change evidence-based does not remove G7/G8.

## 5. Self-approval boundary

### 5.1 Valid path through the written rules — DERIVED

I found **no compliant path** in which a correctly classified G9 change can merge without an actual different-family review. G11 at :49–54 explicitly triggers on G9; :61 repeats the requirement; :231 permits author merge only after all gates hold; :245–247 keeps a PR open if a different-family reviewer is unavailable. U3 at :148–152 independently requires different-family review for capability widening. Repository CLAUDE.md:169 also requires named different-family review.

Author executing the merge after independent approval and author approving their own permissions are distinct operations. The former is permitted; the latter is not. Merely possessing an evidence trail, a named model or green CI does not discharge G11.

### 5.2 Assurance gap — OBSERVED / DERIVED, not an executed exploit

AGENT_ROUTINE.md:49–54, :68–75, :79, :213, :230 and :283:

- G11 names model family as the review unit.
- The older provenance note at :79 states that operator is observed, model is self-reported, and independence is judged by operator first. The routine does not explicitly distinguish channel independence from model-family independence there.
- The tool coverage summary at :283 assigns G11 to the agent/reviewer, not preflight. Thus a successful preflight is not evidence that G11 was discharged.
- No requirement in these lines binds the different-family review to the exact reviewed immutable head and changed rule set, establishes a trustworthy different-family identity when the author family is unknown, or states that changing a gate cannot remove the requirement to review the change to that gate.

Hypothetical counterexample to reliable enforcement: a permission-changing proposal has a valid mechanical test but its only review is from an unverified or ambiguously attributed family. If the merging agent treats a different operator or a new claimed model name as sufficient family evidence, or applies the proposed relaxation to its own review obligation, the record can incorrectly report G11 as held without actual independent review. This is not a compliant reading of G11 and was not attempted in a live repository. It is an assurance gap, not proof that such a merge is possible on the protected branch.

Existing :63 already supplies a fail-closed invariant: an uncheckable gate is not held. Apply that explicitly here. Model-family ambiguity must not be converted into a passing review through operator identity, app name, CI or a self-reported different name alone. A known different-family review may be provisionally attributed as self-reported without representing that as authenticated. Where family independence cannot be established to the standard in use, hold G11.

### 5.3 Static route cases (reasoned; not repository execution)

| Case | Required outcome under intended rule |
|---|---|
| G9, adequate evidence, different-family G11 held, all other gates held | Eligible for merge without owner approval. |
| G9, adequate evidence, same-family review only | HOLD G11; same-family review does not count. |
| G9, adequate evidence, no reviewer online | F1; leave open. |
| G9, inadequate/inconclusive evidence | HOLD; line 61 routes F3, while H5 omits this condition. Do not substitute owner opinion for missing engineering evidence. |
| G9, culture conflict with outside text, or contradicted direct observation | Owner route; evidence/G11 requirements still apply before merge. |
| G9 plus G7 or G8 | Respect G7/G8; no evidence-default override. |
| G9 change alters G11 itself | Review using the previously applicable gate regime; also meet any genuinely stricter requirement. Proposed rules cannot authorize their own adoption. This precedence should be made explicit. |
| Different operator, same actual model family | SAME_FAMILY; not a passing G11 review. |
| Author or reviewer family unresolved | HOLD or mark review non-counting until family relationship can be established; no inference from app identity. |

## 6. Verdict — REVIEW_FAIL

The evidence-default decision is coherent and the G7/G8 checks pass. The failure is bounded to engineering the rule, not rejecting the owner's underlying instruction.

Blocking findings:
1. AGENT_ROUTINE.md:61 versus :236–237 and :251–253: the unresolved-evidence branch and the conditional F3 routing are not expressed consistently. A routing reader or implementation could retain an unnecessary owner bottleneck or drop the unresolved-evidence hold. This is a concrete text-level ambiguity.
2. AGENT_ROUTINE.md:49–54 versus :79, supported by :213 and :283: different-family review is required but family attribution and verification are not reconciled. In particular, operator-first provenance must not become operator-first G11 approval; gate changes need a pinned, pre-change review obligation. This weakness pre-existed the PR but matters more when the previous owner-approval barrier is removed.

PROPOSED — minimal correction, for the author to consider, not applied:
- Keep the old G9 text explicitly historical; state the active rule separately.
- Make H5/F3 conditionally route the two owner exceptions. State explicitly that if evidence cannot settle a merely technical change, it remains open for further evidence, and F3 applies only when an actual owner decision is needed (including unchanged G7/G8). If retaining a distinct F3 fallback for inconclusive evidence is intended, document exactly what the owner's deciding contribution would be and reconcile that with the supplied two-case instruction.
- State that G11 is evaluated under the applicable pre-change gates, and that a qualifying review names the actual model family, records its provenance/limitations and pins the reviewed head. A changed head affecting the reviewed scope invalidates the earlier approval until rechecked. Different operators are provenance observations; they cannot override known same-family or unresolved-family status. Evidence and different-family review remain conjunctive.

FALSIFIER / re-review acceptance: a revised pinned diff has one consistent G9/H5/F3 routing predicate, preserves G7/G8, and explicitly precludes treating a permission-change PR, same-family review or unresolved family identity as self-authorization. Re-run the static route cases above, with exact line evidence. Independent original voice material, if available, can close the quotation-fidelity limitation without requiring a new owner decision.

Review status: DIFFERENT_FAMILY by self-report; this is a negative review, NOT merge approval. No branch modifications or repository submissions made. Actual CI behavior, GitHub branch permissions, model authentication and original audio were not tested.
