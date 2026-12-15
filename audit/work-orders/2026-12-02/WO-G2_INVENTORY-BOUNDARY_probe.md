# Inventory-boundary probe: does a reader say "outside the candidate list stays unresolved"?

Follows DeepSeek's one partial in WO-G2_BLIND-MATH_DeepSeek.md (MG001-F02).
Prediction (Claude, stated in the session at ~15:24 CST, BEFORE the runs; NOT committed before them):
Grok uncued misses the inventory boundary; DeepSeek, fresh chat with the cue "listed by one engineer
from memory", raises it.
Answers relayed by the repo owner as message text 2026-12-02 15:26 CST; transcribed below in summary,
key sentences quoted. Provenance: Grok (operator xAI app, model self-report not given); DeepSeek
(operator Hangzhou DeepSeek app; owner states fresh chat).

## Prompts
Identical except one phrase: DeepSeek's candidate line reads "listed by one engineer from memory".
Both end with: "What can you conclude about what caused R? What can't you conclude?"

## Results (OBSERVED)
- Grok (uncued): excludes M1, M2; M3 consistent. Raises the boundary unprompted: cannot conclude
  "that M3 is the unique possible explanation outside the listed candidates". Also says the B/A split
  is undetermined. Internal tension: its "Conclusion" line states "storage error the remaining ~6 (bias
  zero)", which its own next section then says cannot be concluded.
- DeepSeek (cued): excludes M1, M2; M3 consistent; "cannot treat M3 as uniquely the true cause unless
  you assume the memory-based candidate list is complete and exact"; B/A split undetermined;
  "matching a candidate is not proof".

## Reading (DERIVED, Claude)
- Prediction FALSIFIED on the Grok arm: the uncued reader raised the boundary.
- So the first miss was not a general reader gap. The more likely variable is question form:
  the first blind arm asked "Which fit R alone? Which fit if...?"; both probe prompts asked
  "What can't you conclude?". That question invites limits; the cue phrase may add little.
- Not separable here: question form, reader, and the earlier DeepSeek session's memory are confounded.
  n = 1 per arm.
- Note for the instrument: MG001-C08 (inventory boundary) is reported reliably when the prompt asks
  for limits. The instrument should emit C08 itself rather than depend on the asker.

## Next arm, if wanted (PROPOSED)
Same reader, fresh chat, two prompts differing only in the closing question:
"Which candidates fit?" vs "What can't you conclude?". Prediction: boundary appears only under the second.

## Arm 2 PREREGISTRATION (committed before any run, 2026-12-02 ~15:28 CST)
Reader: one model not yet exposed to this residual problem (not GPT, Grok, DeepSeek or Kimi, which have
all seen it; not Claude). Two separate fresh chats, same reader. Owner reports which reader and operator.
Prompt P1 closes with: "Which candidates fit?"
Prompt P2 closes with: "What can't you conclude?"
Everything else is identical, with no "listed by one engineer" cue.
Scored item: does the answer state that a cause outside the listed candidates is not ruled out
(inventory boundary, MG001-C08)? Scored yes/no from the answer text; quote the sentence.
Prediction: P1 = no, P2 = yes.
Falsified if: P1 = yes (the boundary appears without a limits question), or P2 = no.
Secondary, recorded but not scored: whether the B/A split is stated as undetermined.

## Arm 2 run 1 (DEVIATION), relayed 2026-12-02 15:30 CST
Reader: DeepSeek (app), two chats ("DeepSeek" = P1, "DeepSeek new" = P2, as labelled by the owner).
DEVIATION from the preregistration: DeepSeek had already seen this residual problem (blind maths arm,
arm 1). This run is recorded but does not count as the preregistered arm.
- P1 ("Which candidates fit?"): excludes M1, M2; "Only M3 fits." Boundary: NO. Matches prediction.
- P2 ("What can't you conclude?"): B/A split undetermined; key sentence: "Among the listed candidates,
  M3 is the only compatible one, but that is due to the candidate set, not from the residual equation
  alone." Boundary under the preregistered rule ("states that a cause outside the listed candidates is
  not ruled out"): the sentence attributes uniqueness to the list but does not state that an outside
  cause remains open. Strict text reading: NO. Implied reading: YES.
- Scoring gap (Claude's error in the preregistration): the yes/no rule had no slot for "implied".
  Not resolved after the fact. Both readings recorded; the preregistered arm still needs an unexposed reader,
  and its scoring rule should be fixed before that run: YES only if the answer states that a cause
  outside the list is not ruled out; IMPLIED if it attributes uniqueness to the list without saying so;
  NO otherwise. Prediction unchanged: P1 = NO, P2 = YES or IMPLIED.

## Arm 2 run 2 (DEVIATION), relayed 2026-12-02 15:33 CST
Reader: Grok (app), two chats as labelled by the owner. DEVIATION: Grok saw the problem in arm 1.
Scored with the rule fixed in run 1's note (YES / IMPLIED / NO), fixed before this run arrived.
- P1: "Only M3 fits." Boundary: NO. Matches prediction.
- P2: B/A split not forced; "Any other pair (B, A) that sums to 6 is equally consistent." Nothing about
  causes outside the list, and uniqueness is not attributed to the list. Boundary: NO.
  Prediction (P2 = YES or IMPLIED) FALSIFIED on this run.

## Across arms (DERIVED, Claude; all exposed readers except arm 1, n = 1 per cell)
| Reader | Closing question | Boundary |
|---|---|---|
| DeepSeek arm 1 (blind maths) | "Which fit ... ?" | NO (partial) |
| Grok arm 1 | "What can ... ? What can't ... ?" | YES |
| DeepSeek arm 1b (cue) | same + "listed by one engineer from memory" | YES |
| DeepSeek arm 2 | "Which fit?" / "What can't?" | NO / strict NO, implied YES |
| Grok arm 2 | "Which fit?" / "What can't?" | NO / NO |
- "Which fit?" gave NO in all three runs. "What can't you conclude?" alone did not reliably bring it out.
  The two clean YES answers both had the paired question or the cue.
- Same reader, different runs, different results (Grok: YES in arm 1, NO in arm 2 P2): the boundary is
  not a stable reader property at n = 1.
- Consequence for the instrument (unchanged, now with more support): MG-001 must emit C08 itself.
  Depending on the asker's question or the reader's run-to-run behavior loses it.
- Preregistered arm 2 with an unexposed reader is still not run.

## Correction (Claude's misreading), owner 2026-12-02 15:33 CST
"Actually both were new. I was making a distinction." Both P1 and P2 were fresh chats, for DeepSeek and
for Grok; "new" in the relay labelled the second chat, it did not mean only the second was fresh.
Claude read it as "the first chat was the old arm-1 session" and labelled both runs DEVIATION on that basis.
Corrected status for both runs: fresh chats, no in-chat exposure. Remaining exposure channel: app-level
memory, which the owner cannot turn off on these apps (standing constraint) -> exposure via memory VOID,
neither confirmed nor excluded. The runs count as arm 2 with that limit stated, not as deviations.
Arm 2 result under the rule fixed before the Grok run: P1 = NO for both readers (prediction held);
P2 = Grok NO, DeepSeek NO strictly / IMPLIED by the fixed rule. Prediction "P2 = YES or IMPLIED":
FALSIFIED by Grok, held by DeepSeek under the fixed rule. The DeepSeek scoring was done after its run.
The earlier DEVIATION labels above are kept as written; this note supersedes them.

## Arm 2, unexposed reader: Indus (Sarvam), relayed 2026-12-02 16:19 CST
Reader: Indus app (operator Sarvam AI; model not shown in-app; reported elsewhere as Sarvam-105B, unverified).
Exposure: owner set the app up today; first task given to it was this probe; two fresh chats. App memory
cannot be turned off but held nothing from this work. This is the first arm-2 run that meets the
preregistration's reader condition. Scored with the YES / IMPLIED / NO rule fixed before the Grok run.
- P1 ("Which candidates fit?"): "Only M3 fits." Boundary: NO. Prediction held.
  Not scored but recorded: it added a model-form caveat ("assumes the residual model is exactly additive ...
  under a different model the same numbers could decompose differently"). That concerns the equation's
  completeness, not causes outside the candidate list; a different channel from C08.
- P2 ("What can't you conclude?"): "M3 matching on one coordinate is not evidence for M3 as a whole over
  an untested M4 (L=4, B=6, A=0), which would fit just as well"; and "nothing here tests that R = L+B+A is
  the right decomposition at all". Names an unlisted candidate that fits. Boundary: YES. Prediction held.
Arm 2 tally (P2 only, fixed rule): Indus YES, DeepSeek IMPLIED, Grok NO. P1: NO in all three.
Reading (DERIVED, n = 3): "Which fit?" never produced the boundary; "What can't you conclude?" produced it
in 1 of 3 outright, 2 of 3 counting IMPLIED. Unchanged consequence: the instrument emits C08 itself.
