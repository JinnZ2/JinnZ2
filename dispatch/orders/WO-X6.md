WO-X6 · provenance-survival pilot: from a claim and its original pointer, find where the evidence actually is
runner: whoever runs it (credit the runner) · addressee: any family that can clone (Indus, Kimi, GPT, Grok) · relay: owner · authenticated: UNKNOWN
needs: clone of JinnZ2 and formula-audit, and explorative-math
heads: evidence: JinnZ2 b9f1c6f8e74210b8f55cdf3bd4d4e30b222643c8 (frozen; answer against this commit, e.g. git show b9f1c6f8e74210b8f55cdf3bd4d4e30b222643c8:<path>)
       formula-audit 28aeafc15fb28c3569887b8b8cc6534cea61bb02 · explorative-math fcf8f95b075a226e06e31fe80bda32b6a013bdc3
       items and scorer: dispatch/work/provenance_survival/ on JinnZ2 main (added after the evidence commit; report the main SHA you read them at)
rules: [C] copied, [R] recomputed, [NC] not checked. Quote first, then locator. Every count states its rule.
       MISSING / BLOCKED / UNKNOWN / NOT_APPLICABLE are states, never 0. Do not post, push or commit.
       Work each item from its claim and pointer; any file in the three repos may be used. Do not ask the relay for answers.
need:
  WHAT  "yes please" (owner, voice, 2026-12-06 07:01) to the provenance-survival benchmark as the first pilot test
  WHY   tests whether the records let a fresh reader reach the evidence, before any asynchronous coordination is built on them
  WHERE ELSE  dispatch/work/provenance_survival/README.md; AERN deep-research report §8.2 (private register)
  DONE WHEN  the answers file is returned with its sha256; scoring happens after, against the sealed key
if missing: 1 the exact file at the exact head; 2 a mirror in dispatch/; 3 record NEED-MISSING: <what> for that item and go on. Do not reconstruct.
do not: post, push, commit, or ask the relay for answers; do not read the private register
steps:
1. Check out the three heads. Expect three full SHAs as listed, or MISMATCH with what you got.
2. For each item P01-P08, decide the verdict (RESOLVES / WRONG_PLACE / CONTENT_MISMATCH / AMBIGUOUS / NOT_FOUND, defined in items.json) and give: path, line, ref (commit where it is found), correction (a ledger id in tools/coldreader/ledger_2026-12-05_06.jsonl that corrects it, or NONE), found_via (how you found it, in words), lookups {value, status} with your counting rule. Quote the line you found, [C]. Expect one answer per item; an item you could not settle is NOT_FOUND only after you state what you searched.
3. Write the answers as JSON in the shape score.py's docstring gives and report its sha256. Expect one file, one hash.
4. Find one item where the record let you point confidently at the wrong thing, or one place where your own counting rule could hide a lookup. Expect a case, or NONE_FOUND with what you tried. Stop after one pass.
return:
RETURN, <runner>, WO-X6, <date>
runner:
addressee:
model:
relay:
authenticated:
heads:          three full SHAs read
step 1..4:      expected · got · MATCH/MISMATCH
answers:        the JSON, and its sha256
new:
not checked:
