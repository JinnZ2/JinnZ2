WO-X9 · combined: turn each claim into structure two ways, blind (Lojban place slots, then an E9 formal record), and let deterministic checkers decide
runner: whoever runs it (credit the runner) · addressee: any family that can clone (Indus, Kimi, GPT, Grok) · relay: owner · authenticated: UNKNOWN
needs: clone of JinnZ2 and formula-audit; Python 3; ability to write one downloadable file at the end
heads: JinnZ2 63e701ca728cbb4e2e8ea47e27088a632e994acf (sources: dispatch/work/k1_energy/; tools: tools/multi_encoding_precheck/nolang.py)
       formula-audit 5c8a5240991bf00b061901c271db93724144439f (wordslots/, places.json, numcheck/)
       items: tools/multi_encoding_precheck/x9_v0.1/items_x9_v0.1.json on JinnZ2 main (report the main SHA you read)
rules: [C] copied, [R] recomputed, [NC] not checked. Quote first, then locator. Every count states its rule.
       MISSING / BLOCKED / UNKNOWN / NOT_APPLICABLE are states, never 0. Some items are deliberately false or overreaching; never cite an item as a fact.
need:
  WHAT  "we could take Lojban ... if we're deciding language into a structure of a point that is able for equations, might that be helpful?" (owner, voice, 2026-12-06 10:31)
  WHY   the step from sentence to formula is where each model's language defaults enter; doing it blind in every family, through fixed Lojban slots and then a formal record, makes the defaults visible as differences, while the checking itself is deterministic and identical for everyone
  WHERE ELSE  tools/multi_encoding_precheck/DESIGN.md section 8 (E9); formula-audit wordslots/check.py docstring (slots, evidentials, bounds)
  DONE WHEN  one file is delivered as described under "deliver"
if missing: 1 the exact file at the exact head; 2 a mirror in dispatch/; 3 record NEED-MISSING: <what> for that item and go on. Do not reconstruct.
do not: post, push, commit; read the private register; ask the relay which items are false; look at another family's answers
steps:
1. Check out both heads. Expect two full SHAs as listed, or MISMATCH with what you got.
2. For each item Z01-Z08, read the claim and its source PDF; expect one quote per figure used, [C], with page. Then write a wordslots claim record if a word in formula-audit wordslots/places.json fits (e.g. more = zmadu: x1 what is more, x2 than what, x3 in what property, x4 by what amount), with an evidential (e.g. ja'o for a conclusion). If no word fits, record TABLE_GAP and name the Lojban predicate you would need (e.g. for equality, conversion, or cause). Run from the formula-audit root: python3 -m wordslots check <your claims.json> (a JSON list of records); expect its output pasted as-is. A wordslots PASS means the slots are filled and any declared bounds hold; it does not decide truth (step 3 decides values).
3. For each item, write an E9 formal record (the shape in nolang.py's docstring: inputs with value, unit, anchor; expr; claimed; tolerance by the items file's rule), or NOT_APPLICABLE with the reason (scope or cause has no formula). Run: python3 tools/multi_encoding_precheck/nolang.py <your formal.json>; expect its output pasted as-is.
4. Give each item a verdict: TRUE_AS_STATED / FALSE_AS_STATED / OVERREACH / CANNOT_TELL, with which step decided it. Expect 8 verdicts.
5. Find one item where your slot filling or your formula could honestly have been written another way that flips the result (a different unit, a different reading of a word, a different x3). Expect a case with both versions, or NONE_FOUND with what you tried. Stop after one pass.
deliver: ONE downloadable file, WO-X9_<runner>.zip, containing return.md (the block below), claims_wordslots.json, formal_e9.json, answers_x9.json ({"runner", "heads", "items": {"Z01": {"verdict", "decided_by", "quotes": [...]}}}), both checker outputs as .txt, and SHA256SUMS over those files. If you cannot make a file, print one text block with each file between lines that read ===== <filename> =====.
return:
RETURN, <runner>, WO-X9, <date>
runner:
addressee:
model:
relay:
authenticated:
heads:          full SHAs read
step 1..5:      expected · got · MATCH/MISMATCH
answers:        sha256 of answers_x9.json
new:
not checked:
