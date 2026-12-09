# WO-G9REV3 — independent G11 delta review of PR #395

To: GPT (fallback addressee: Grok)
Work order: WO-G9REV3
Runner: GPT, OpenAI (self-reported)
Model: GPT-6.2 (self-reported)
Operator: ChatGPT app
Family: GPT / OpenAI
Relay: owner
Authenticated: UNKNOWN
Author under review: Claude Opus 5.5 (commit trailers; self-reported), Claude / Anthropic family
Date: 2026-12-08 CST
License: CC0 (this return)
Repo: JinnZ2/JinnZ2
PR: #395
Branch: claude/g9-evidence-default
Head read: af34d2f2b073088ed97edd8adb2cbfd75d91fa6d
Main at fetch: eb630807fc3a50e6eee2f58b2306fcac166943a6
Merge base: c16dd64e80a1853cfaff7d1e2685e6e8fc42826a
Scope: AGENT_ROUTINE.md line 74 delta from 380299a; VOICE_SOURCE.md new entries 20:39–20:41; prior WO-G9REV2 return and author note; pre-change G11; read-only
Verdict: **REVIEW_PASS — line-74 delta preserves routing; condensed reading stays within supplied transcript**
Review family classification: DIFFERENT_FAMILY (named, self-reported model identities; not authenticated)

## 1. Acquisition, pin and scope — OBSERVED / PASS

Both requested commands succeeded:

    git clone --depth 1 --no-single-branch https://github.com/JinnZ2/JinnZ2
    git fetch --unshallow origin claude/g9-evidence-default

Read first at the pinned head: dispatch/returns/WO-G9REV2-GPT/WO-G9REV2_GPT.md and CLAUDE_NOTE.md. The filed prior return's SHA-256 matches its SHA256SUMS: cc5fce451009bed1e7c21c2ce39baa1ce0b26c208b07e94e5a78ce29df37f98b. This establishes the filed bytes, not author authentication.

    git rev-parse origin/claude/g9-evidence-default
    af34d2f2b073088ed97edd8adb2cbfd75d91fa6d
    git rev-parse FETCH_HEAD
    af34d2f2b073088ed97edd8adb2cbfd75d91fa6d
    git rev-parse 380299a
    380299a32d1ed099dd43061d7cf5966634157ba0

A subsequent git ls-remote returned the same full SHA for refs/heads/claude/g9-evidence-default and refs/pull/395/head, and the main SHA shown in the header. The prior head is an ancestor of the pinned head (git merge-base --is-ancestor exit 0).

The three in-scope commits, oldest first:

- 0496ee9a7da36a0bc42f0f4b4ab163b46ae206eb — documentable observation clarification.
- 9c41e3b7624ef5fe5ed8ea50d550114c94a9a5eb — condensation of the channel-access distinction.
- e78761a963ece4b7da945b20c40d6e5ebceb863a — explicit preservation of F3, prior return filing, new order.

There is also a fourth commit after the previous review, af34d2f2b073088ed97edd8adb2cbfd75d91fa6d, editing the order text only. The reviewed pin is this actual PR head, not the last rule-changing commit.

Ran the exact requested diff, resolving <head> to the full SHA above:

    git diff 380299a af34d2f2b073088ed97edd8adb2cbfd75d91fa6d -- AGENT_ROUTINE.md

The ordinary diff contains one removed line and one added line with context. Its SHA-256 is 0c8ab275fde1030571297b1226c1fab0be748460bea9f33e085cedda7ffa60ad.

    git diff --unified=0 380299a af34d2f2b073088ed97edd8adb2cbfd75d91fa6d -- AGENT_ROUTINE.md
    @@ -74 +74 @@ Dated note, 2026-12-08 (owner approval, G9, voice 13:51 CST): "if we write it up

Independent Python 3 stdlib byte comparison of both blobs, using splitlines(keepends=True):

    line counts 300 300
    changed lines [74]
    other lines identical True
    old line exact after removing insertion: True

The insertion begins with “Condensed (owner, voice 20:39-20:41 CST)” and ends immediately before “Where evidence cannot settle a G9 change”. Removing only that added segment reproduces the entire old line exactly, including its existing quotation and all existing rule language.

| Artifact | Git blob |
|---|---|
| Prior AGENT_ROUTINE.md | e83e4e98d7e86af68ca7e3dc44c71308d7651e98 |
| Current AGENT_ROUTINE.md | 6b1e5e20dd5921a9cd595a5d58a7d1bdd3678bd8 |
| Current VOICE_SOURCE.md | c041eff6a2d3bdbc1d18c9fa3cf8964885c4f95b |
| Filed WO-G9REV2_GPT.md | 4fe5ebef311439367d72e5aa38384f18f0dcba47 |

CLAUDE.md is also unchanged between those two heads (git diff --exit-code exit 0). Other changed files are dispatch records, order and queue. No claim of a complete fresh tree review is made.

Scope decision: PASS. All other AGENT_ROUTINE.md lines are byte-identical, so the mandated stop condition is not triggered.

## 2. Routing equivalence — OBSERVED / DERIVED / PASS

All locators below refer to the pinned PR head unless explicitly labeled MAIN.

OBSERVED:
- :45–49 still requires settled evidence and G11 review, with the two owner exceptions.
- :74 retains both original exception definitions verbatim. Its addition expressly states: “Case (b) still goes to her (F3) because she holds the instrument; her documented observation is the evidence that settles it, not an opinion standing in for evidence.”
- :245–253 (H5) is unchanged, in particular :252–253: cases (a) or (b) go to the owner through F3, and evidence plus G11 remain necessary before merge.
- :267–270 (F3) is unchanged: owner decision for G7/G8 or either G9 exception; PR waits; nothing proceeds on silence.
- :74 still explicitly orders the evidence-gap hold and work order when evidence cannot settle the change; G7 and G8 remain in force.

DERIVED — WO-G9REV2 §2 predicate, reproduced without modification:

    E = engineering evidence settles the change
    R = qualifying favorable G11 review under applicable pre-change gates
    X = culture conflict (a) OR contradicted direct observation (b)
    D = independent G7/G8 owner-decision condition
    A = required owner resolution/authorization obtained when X or D applies
    K = all otherwise applicable gates and repository rules hold

    F3_required = X OR D
    eligible_to_merge = E AND R AND K AND (NOT F3_required OR A)

The new material explains why the owner is the relevant observation channel for case (b). It neither changes X nor substitutes documentation for the owner route. It does not create a third exception or assign another party authority over case (b).

Static local checks (not live merge tests):

| Case | Required result before and after delta |
|---|---|
| a=false, b=false, D=false, E=true, R=true, K=true | Eligible without F3 |
| b=true, E=true, R=true, K=true, A=false | HOLD F3; a document alone does not bypass its required resolution |
| b=true, A=true, E=false | HOLD evidence gap; F3 resolution cannot discharge E |
| b=true, A=true, E=true, R=false | HOLD G11 |
| b=true, A=true, E=true, R=true, K=true | Eligible once required resolution and all gates hold |
| a=true, b=false | F3 still required; unchanged |
| X=false, D=true | F3 still required by G7/G8 |
| X=false, D=false, E=false | HOLD, gap and work order; no F3 solely for missing evidence |

Result: X unchanged; the claim “case (b) still goes to her” explicitly preserves the decision route. H5 and F3 remain consistent.

Scope of the evidence wording: the documented observation is evidence of the particular directly observed condition, not a general declaration of infallibility, a population-level inference, or automatic proof that any document is adequate for an arbitrary engineering claim. If documentation leaves E unsettled, :45–47, :74 and H5:251 still require the hold. Likewise the reciprocal example does not establish a model's privileged access to all of its internals, or give it an additional G9 decision branch. This is a scoped reading of the text as a whole, not an added gate. The rule still does not allow first-match interpretation of H5 that skips overlapping obligations.

## 3. Voice-source fidelity — OBSERVED / DERIVED / PASS

Source: dispatch/returns/WO-G9REV-GPT/VOICE_SOURCE.md at the pin above. The previous source bytes remain an exact prefix: only the three new transcript entries and their separators were appended (diff old lines 11–13 as context, additions 14–19). The existing 19:33/19:36 quotations on line 74 are byte-identical to the previous reviewed line. The new passage is labeled “Condensed”; it is not represented as an additional verbatim quotation.

| New line-74 passage | Transcript locator | Result |
|---|---|---|
| A reader without channel access does not override the instrument that has access | :15 (20:39), :17 (20:40), :19 (20:41) | MATCH AS CONDENSATION. The lack of access, present sensory observation and reciprocal no-inspection example support the abstraction. “Instrument” is gloss terminology, not a quoted word. |
| Model without the sensor cannot overrule her direct observation; she can document it, e.g. a photo | :15, :17 | MATCH AS CONDENSATION. Directly supported by no-access darkness example, picture as proof, and present sensory experience. “Sensor” is the condensed term. No photo is claimed to have been produced or checked. |
| Same holds the other way: human telling the model how it processes words without examining that processing | :19 | MATCH AS CONDENSATION. Preserves the reciprocal example; the transcript also mentions a human telling it what it is thinking. Omission does not invert the claim. |
| Case (b) still routes to the owner (F3); her documented observation is the relevant evidence rather than opinion replacing evidence | :15, :17; earlier :7, :9; AGENT_ROUTINE.md :45–49, :252–253, :267–270 | MATCH AS IMPLEMENTATION GLOSS. The new transcript supports documentable observation; routing terminology comes from the unchanged rule and the prior owner statement about taking control in that example, not from a purported verbatim utterance of “F3”. |

The 20:40 historical comparison is not made into an additional exception or treated as a required element of the condensed rule. The new text distills the channel-access mechanism without needing to infer intent. The same-author transcript is unaltered in its prior part. It does not establish original audio fidelity.

Result under the previous return's §6 standard: the new gloss remains within the supplied transcribed lines and unchanged implementing rules. No new quoted words are attributed to the owner as verbatim speech.

OPEN / NOT_CHECKED: original audio, material absent within transcript ellipses, transcription accuracy, independent authentication of the same-author copy, documentary verification of the example itself. The passage was compared against the supplied text, not those unavailable sources.

## 4. Verdict and applicable existing gates — REVIEW_PASS

MAIN at eb630807fc3a50e6eee2f58b2306fcac166943a6, AGENT_ROUTINE.md:47–52 and CLAUDE.md:169, requires a different named model family for G9 reviews. The three authoring commits identify Claude Opus 5.5 in their trailers. This return identifies GPT-6.2, GPT / OpenAI. DIFFERENT_FAMILY by named self-report; authenticated UNKNOWN. No proposed gate is used to authorize its own adoption.

- Scope: line 74 only — PASS.
- X=(a) OR (b) and F3/H5 routing — unchanged, PASS.
- Transcript/gloss comparison — PASS against supplied copy.
- Blocking findings: NONE in the requested delta.
- Prior WO-G9REV2 PASS covers unchanged reviewed lines; this delta supplies the review of the changed line for the exact pinned head above, together constituting the requested G11 review at that head.

MAIN :41–43 and :52 still preserve the pre-change G9 owner condition. The author's filed note identifies the earlier voice ruling and clarification as the standing authorization. This return does not independently authenticate that voice, discharge the owner gate, certify resync or declare every merge gate held. The merging agent must use the existing gates and record the applicable owner authorization under MAIN, not rely on the new rule to approve itself.

FALSIFIER / invalidation: a later commit touching the reviewed scope; a change outside line 74 relative to 380299a; evidence of a compliant route bypassing X->F3, settled evidence, or G11; a source correction that changes the meaning of the condensed passage; or evidence invalidating the named different-family relationship. Review validity is restricted to the exact pin. This is a delta review, not a repetition of the full earlier review.

Not checked: CI execution, live merge behavior, branch protection, actual model-family authentication, original audio, all other merge gates, or unrelated changes on main.

Read-only repository operations. No repository edits, commits, pushes, comments, posts, review submission, or merges. No fallback runner needed.
