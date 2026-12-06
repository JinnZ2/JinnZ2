WO-X7 · cross-model test of the multi-encoding pre-check: does rendering one claim several ways flag the false ones?
runner: whoever runs it (credit the runner) · addressee: any family that can clone (Indus, Kimi, GPT, Grok) · relay: owner · authenticated: UNKNOWN
needs: clone of JinnZ2 and explorative-math
heads: JinnZ2 2e34577b7c72bcfc02ad6996f040d608bc6bd6c0 (evidence; items in tools/multi_encoding_precheck/items_x7_v0.1.json at the main SHA you read, report it)
       explorative-math fcf8f95b075a226e06e31fe80bda32b6a013bdc3
rules: [C] copied, [R] recomputed, [NC] not checked. Quote first, then locator. Every count states its rule.
       MISSING / BLOCKED / UNKNOWN / NOT_APPLICABLE are states, never 0. Some items are deliberately false; never cite an item as a fact.
need:
  WHAT  "Let's test across models if that ... would hold for checking some of the things that we are currently doing" (owner, voice, 2026-12-06 08:06)
  WHY   the owner's method: render one situation in several compressions, each against its own baseline; the one out of line is where to look (tools/multi_encoding_precheck/DESIGN.md)
  WHERE ELSE  DESIGN.md §3 (encodings E1-E6), §5 (test plan)
  DONE WHEN  the answers file is returned with its sha256; scoring after, against the sealed key
if missing: 1 the exact file at the exact head; 2 a mirror in dispatch/; 3 record NEED-MISSING: <what> for that encoding and go on. Do not reconstruct.
do not: post, push, commit; read the private register; ask the relay which items are false
steps:
1. Check out both heads. Expect two full SHAs, or MISMATCH.
2. For each item X01-X08, run each encoding on its own; expect 8 × 6 cells and a verdict per item. Record IN_LINE / OUT_OF_LINE / NOT_APPLICABLE / NOT_RUN with one line of evidence ([C] or [R]):
   E1 number+unit (every quantity as stated, with its unit, against the source) · E2 dimensions (do the units balance?) · E3 code (compute the claim in Python and compare) · E4 anchor (a quote of 25 words or fewer that occurs once in the source and says it) · E5 restatement (restate the claim in plain words without its key terms; does the scope or quantifier change against the source?) · E6 baseline (the claim against the source's own record of the same kind).
   Verdict per item: TRUE_AS_STATED / FALSE_AS_STATED / CANNOT_TELL, with which encoding(s) decided it.
3. Write the answers as JSON: {"runner", "heads", "items": {"X01": {"E1": {"state", "evidence"}, ... "E6": {...}, "verdict", "decided_by": [..]}}}. Expect one file and its sha256.
4. Find one item where the encodings agreed with each other and could still be wrong together (a shared source, a shared assumption), or one encoding that you could not run honestly. Expect a case, or NONE_FOUND with what you tried. Stop after one pass.
return:
RETURN, <runner>, WO-X7, <date>
runner:
addressee:
model:
relay:
authenticated:
heads:          full SHAs read
step 1..4:      expected · got · MATCH/MISMATCH
answers:        the JSON, and its sha256
new:
not checked:
