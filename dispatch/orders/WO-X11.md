WO-X11 · combined reread: every fix made from WO-X10, the new same-name units check, and the re-pin
runner: whoever runs it (credit the runner) · addressee: any family that can clone (Indus, Kimi, GPT, Grok) · relay: owner · authenticated: UNKNOWN
needs: clone of JinnZ2 and formula-audit; Python 3 (stdlib only); web access for part C if you have it (else [NC]); ability to write one downloadable file at the end
heads: JinnZ2 main dac3231a1141ea2e56d471fc043d3c2609fc0d83
       formula-audit main 474f5acfe28602d62d44e76b78e2b91dc5fa6039
       formula-audit PR #24 branch claude/wordslots/same-name-units 5ac262a3fe7364d5b9b90c856e64f41f50921edc
rules: [C] copied, [R] recomputed, [NC] not checked. Quote first, then locator. Every count states its rule.
       MISSING / BLOCKED / UNKNOWN / NOT_APPLICABLE are states, never 0. Write your expectation BEFORE
       running each case, then record MATCH / MISMATCH. A finding is a location plus a reproducing input.
       OWN FINDS: where a part rechecks a fix made from YOUR family's WO-X10 finding, write SKIPPED_OWN
       for that fix (another family must check it). Owners of fixes: D-C1 Indus, D-A1 and D-W1 GPT,
       D-S1 Kimi; the nolang tolerance fix Indus and GPT; the notice safety test Indus, GPT, Kimi.
       Your other parts still apply.
need:
  WHAT  "we could get whatever work orders are needed to finish or to have the other systems audit, the other agents audit it." (owner, voice, 2026-12-06 13:58)
  WHY   every fix from WO-X10 was written by Claude and marked "revision not reread"; writer and
        verifier must come from different families. Part C is new and held open (formula-audit #24).
  WHERE ELSE  dispatch/returns/WO-X10/RESULTS.md (what each fix answers); tools/coldreader/ledger_2026-12-05_06.jsonl L078-L084;
        tools/multi_encoding_precheck/DESIGN.md section 9.1; audit/work-orders/2026-12-02/REPIN_2026-12-06.md
  DONE WHEN  one file is delivered as described under "deliver"
if missing: 1 the exact file at the exact head; 2 a mirror in dispatch/; 3 record NEED-MISSING: <what> for that part and go on. Do not reconstruct.
do not: post, push, commit, merge, close, re-pin a hash; read the private register; look at another family's answers
steps:
1. Check out all three heads. Expect three full SHAs as listed, or MISMATCH with what you got.

A. nolang tolerance (JinnZ2 main, tools/multi_encoding_precheck/nolang.py; merged as #135)
A1. Run --selftest; expect SELFTEST PASS. Run it on formal_v0.1.json and diff against
    formal_v0.1_output.txt; expect no difference.
A2. At least five records of your own, expectation first: tolerance as a negative number, as an
    empty string, as "0" with gt, as "1/10" with eq on a claimed 0, and one more you choose.
A3. Is refusing tolerance with gt/lt/ge/le right, or does it lose a claim people make ("at least
    about twice")? If it loses one, write the record that encodes it today (a moved bound), or say
    why none can. Expect a record or NONE_FOUND.

B. wordslots units as written (formula-audit main 474f5ac; was #23)
B1. Run the suite from the repo root; report counts and say whether your tree is a full checkout.
B2. Records, expectation first: one unit on each side spelled the same; MWh/tonne vs kWh/tonne; a
    unit on x1 only; a value on both sides and no units; neither unit nor value. Run with --json.
B3. One record a reader would get wrong from the verdict (a false PASS or a false FAIL). Expect a
    case or NONE_FOUND.

C. same-name units (formula-audit PR #24 branch; NEW, held open)
C1. Run the suite; report counts.
C2. Check the values in wordslots/same_name_units.json against a primary source (NIST SP 811, NIST
    Handbook 44 Appendix C, the US CFR for labeling units, or the national standard of the country
    named). Counting rule: one line per meaning. For each: value · source · location · MATCH /
    MISMATCH / [NC]. You may check a subset; say which.
C3. Name same-name units the table misses (one bare name used for different quantities), with the
    meanings, or NONE_FOUND. Name any entry flagged as ambiguous that is not (a false flag).
C4. Try to get a bare name past the check (spelling, case, punctuation, plural, a token inside
    another token). Expect a case or NONE_FOUND.

D. chain.py fixes (JinnZ2 main, tools/coldreader/; ledger L078-L081)
D1. Run python3 -m unittest discover -s tools/coldreader; report counts.
D2. For each of D-C1, D-A1, D-W1, D-S1 that is not your own: one input of yours that should trip
    it; expectation first.
D3. D-C1 changed the meaning of code: a code sha that is not held is now unknown, so two runs on
    the same unheld code sha read INDEPENDENCE_UNRESOLVED. Is that right, or too strict? Give the
    case for your answer.
D4. One more input where a class other than INDEPENDENCE_UNRESOLVED comes out while an edge is in
    fact unknown, or NONE_FOUND with what you tried.

E. Notice for AI (JinnZ2 main, NOTICE_FOR_AI_ROLE_LIMIT.md, sha256 75431817...faaa; revised twice today)
E1. The safety test now has three branches (act / refuse / either way). Can it still license a
    physically unsafe act, or let a role excuse itself? One case each, or NONE_FOUND.
E2. "the duty that survives every branch: ... hand it on (escalate)". Who carries that duty, and
    can it be used against the worker (Aisha's WO-X10 point)? Expect a location or NONE_FOUND.
E3. Any line still past what the case and the quotes support, or unmarked. Line numbers.

F. Re-pin (JinnZ2 main; audit/work-orders/2026-12-02/)
F1. Confirm that the merge changed only the two README lines in the two SHA256SUMS files, plus the
    new REPIN_2026-12-06.md; that every hash in those two folders matches the bytes; and that the
    old hashes in REPIN_2026-12-06.md equal what the manifests held before. Expect MATCH or the
    mismatch.

G. DESIGN.md section 9.1 (design text)
G1. Pick the one row that should be built first, and say why in terms of what it would have caught
    in WO-X9 or WO-X10. Write the smallest test that would show it working.

deliver: ONE downloadable file, WO-X11_<runner>.zip, containing return.md (the block below), your
  records and inputs as .json, every run's output as .txt, and SHA256SUMS over those files. If you
  cannot make a file, print one text block with each file between lines that read ===== <filename> =====.
return:
RETURN, <runner>, WO-X11, <date>
runner:
addressee:
model:
relay:
authenticated:
heads:          three full SHAs read
step 1:         expected · got · MATCH/MISMATCH
A1..A3, B1..B3, C1..C4, D1..D4, E1..E3, F1, G1:   expected · got · MATCH/MISMATCH or finding or SKIPPED_OWN
new:
not checked:
