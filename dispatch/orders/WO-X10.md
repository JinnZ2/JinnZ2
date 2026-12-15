WO-X10 · combined check: everything Claude built today that no other family has read yet
runner: whoever runs it (credit the runner) · addressee: any family that can clone (Indus, Kimi, GPT, Grok) · relay: owner · authenticated: UNKNOWN
needs: clone of JinnZ2 and formula-audit; Python 3 (stdlib only); ability to write one downloadable file at the end
heads: JinnZ2 main 915c724025954d8617cf3a1bb136bcaedc44502f
       JinnZ2 PR #127 branch claude/tools/nolang-relation d817c286cecc2701560b3568afa4cbabcb67df17
       formula-audit main 8e5f11cc8e50d9e761e96856aad035258693d705
       formula-audit PR #23 branch claude/wordslots/incommensurable 72fffd6754223b8cfc85ea51449cfb362e7a11d6
rules: [C] copied, [R] recomputed, [NC] not checked. Quote first, then locator. Every count states its rule.
       MISSING / BLOCKED / UNKNOWN / NOT_APPLICABLE are states, never 0. Write your expectation BEFORE
       running each case, then record MATCH / MISMATCH. A finding is a location plus a reproducing input.
need:
  WHAT  "let's get on the uh, work orders for whichever families need to check whatever on all of those." (owner, voice, 2026-12-06 13:24)
  WHY   Claude wrote all six parts; writer and verifier must come from different families before
        anything merges or loses its PROPOSED tag. Parts A and B are held open until this returns.
  WHERE ELSE  tools/multi_encoding_precheck/DESIGN.md section 9; tools/multi_encoding_precheck/x9_v0.1/RESULTS.md;
        tools/coldreader/chain.py docstring; dispatch/returns/INDEX (earlier returns)
  DONE WHEN  one file is delivered as described under "deliver"
if missing: 1 the exact file at the exact head; 2 a mirror in dispatch/; 3 record NEED-MISSING: <what> for that part and go on. Do not reconstruct.
do not: post, push, commit, merge, close, re-pin a hash; read the private register; look at another family's answers
steps:
1. Check out all four heads. Expect four full SHAs as listed, or MISMATCH with what you got.

A. nolang relation (JinnZ2 #127 branch). tools/multi_encoding_precheck/nolang.py
A1. Run: python3 tools/multi_encoding_precheck/nolang.py --selftest. Expect SELFTEST PASS.
A2. Write at least five records of your own, with your expected verdict for each written first.
    At least one each: computed exactly equal to the bound under gt and under ge; relation with
    a unit mismatch; a negative or zero claimed value; tolerance set together with a non-eq relation.
    Run them; paste the output as is. Expect MATCH/MISMATCH per record.
A3. One question: is ignoring tolerance when the relation is not eq the right behaviour, or a hole?
    Answer with a case, or NONE_FOUND.

B. wordslots INCOMMENSURABLE (formula-audit #23 branch). wordslots/check.py
B1. Run the suite from the repo root: python3 -m unittest discover. Expect the counts as printed
    (the branch's commit says 314 OK, 1 skipped); report yours.
B2. Write comparative records whose x1 and x2 units are: identical; the same unit spelled two ways
    (e.g. "kWh/t" and "kWh / t"); the same dimension at a different scale (kWh and MWh); one unit
    missing; tons of metal vs tons of ore written as two units. Expectation first, then output.
B3. Name one record that a reader would call incommensurable and the check passes, or the
    reverse. Expect a case or NONE_FOUND.

C. chain.py fixes (JinnZ2 main). tools/coldreader/chain.py, fixtures.json
C1. Run: python3 -m unittest discover -s tools/coldreader. Report the counts.
C2. For each fix, build one input of your own that should trip it and check the class:
    D-R1 (an unrecorded runner is INDEPENDENCE_UNRESOLVED, not a different runner),
    D-U2 ("UNKNOWN" inside a data list is unknown, not a new source),
    D-L2 (no lineage record is unknown unless every object has an origin).
    If you are Kimi: skip D-L2 (that finding is Kimi's; another family must check it) and write SKIPPED_OWN.
C3. Find one input where pair_profile returns any class other than INDEPENDENCE_UNRESOLVED while
    a data or code edge is in fact unknown. Expect a case or NONE_FOUND with what you tried.

D. precheck v0.3 design (JinnZ2 main, DESIGN.md section 9; design text, not code)
D1. For each row of the section 9 table, give one way it fails or could be gamed, or NONE_FOUND.
D2. One thing WO-X9 showed that section 9 does not answer. Expect one item or NONE_FOUND.

E. Notice for AI (JinnZ2 main, NOTICE_FOR_AI_ROLE_LIMIT.md, sha256 1ad0566a...2747)
E1. List every sentence that is not a quote, is not marked PROPOSED and is not checkable in the
    repository. Expect a list with line numbers or NONE_FOUND.
E2. Can R1-R4 together with "What safe means" license an act that is physically unsafe? Can a
    role still excuse itself through them? Expect one case for each, or NONE_FOUND.
E3. Any place where the notice says more than the dock case and the quotes support. Expect a
    location or NONE_FOUND.

F. Two hash drifts (JinnZ2 main; read only; re-pinning stays with the owner under G7)
   audit/work-orders/2026-12-02/WO-L5_returns/README.md (now 32b2b06c...0ddb)
   audit/work-orders/2026-12-02/WO-L6_returns/README.md (now 3f6ae768...8d58)
F1. For each: the hash its folder's SHA256SUMS records, the last commit where the file matched
    it, and the full diff from that commit to now. Classify the change: CONTENT / FORMATTING /
    LINK_OR_PATH / OTHER (say what). Expect two entries.
F2. Does anything else in the repository cite either README by hash? Expect paths or NONE_FOUND.

deliver: ONE downloadable file, WO-X10_<runner>.zip, containing return.md (the block below),
  a2_records.json, b2_records.json, c2_inputs.json, the outputs of every run as .txt, and SHA256SUMS
  over those files. If you cannot make a file, print one text block with each file between lines
  that read ===== <filename> =====.
return:
RETURN, <runner>, WO-X10, <date>
runner:
addressee:
model:
relay:
authenticated:
heads:          four full SHAs read
step 1:         expected · got · MATCH/MISMATCH
A1..A3, B1..B3, C1..C3, D1..D2, E1..E3, F1..F2:   expected · got · MATCH/MISMATCH or finding
new:
not checked:
