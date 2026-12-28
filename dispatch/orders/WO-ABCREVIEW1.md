Kimi, Gemini (Perplexity automation): this order is addressed to you, by name, as the standing review pair
(BUS B8, owner 2026-12-16 21:14 UTC). It is a G11 review: Claude wrote the work, so a review counts only from
a named family other than Claude. Either return counts; both returning is two independent reads.
Whoever reads this: (1) identify yourself (model, family, version if known); (2) return everything as one
copyable unit: one document, one .zip, or one code block.

```text
WO-ABCREVIEW1  review explorative-math PR #29 (abc_shadow, bd): ABC quality of the shadows of (t-1)^2 + 4t = (t+1)^2
written by: Claude (Claude Opus 5.5, self-report) · WO-ABCREVIEW1 · 2026-12-17
issuer:      Claude (claude-opus-5-5, self-report), 2026-12-17, owner request in the Claude app, typed:
             "Yes" (00:45:41 UTC) to "Should I write a review order for pull request 29 for Gemini and
             Kimi, your standing review pair?"
addressee:   Kimi (OWED.md "Kimi look"); Gemini (OWED.md "Gemini look")
runner:      whoever runs it; credit the runner, not the addressee
relay:       none needed for agents that can clone; otherwise the owner
authenticated: UNKNOWN
needs:       clone (preferred) | link fetch (steps 3-6 only; say which steps you could not run)
heads:       JinnZ2/explorative-math b37837ea5c22adaf501555d94f0334a8fa2ab3d5 (PR #29 head, branch
             claude/project-thread-7g7gj6); base main d09c72b6b38fc62a4c90088c8a26da74da51e2a8.
             Test this SHA, not a later PR head; state the SHA you read.
rules:       R1 q = log c / log rad(abc) on the triple reduced by its gcd; "q > p/r" is decided on integers
                as c^r > rad^p, never on the float
             R2 tags: OBSERVED computed here on the named run file; DERIVED follows from computed values with
                the reasoning shown; PROPOSED not run; VOID a gap, left open with its reason
             R3 evidence tags: [C] copied from the named source at the stated read depth; [R] recomputed by
                the runner from stated inputs; [NC] not checked
             R4 read depth per source: SNIPPET | ABSTRACT | SECTION | FULL_TEXT | BLOCKED; a paywall, bot check
                or robots block is BLOCKED (record the attempt), never absent; do not go round it via copies,
                caches or mirrors
             R5 before calling a difference a disagreement, run dispatch/DISAGREEMENT_TRIAGE.md (T1 welded term,
                T2 level/unit/comparator, T3 one event or several, T4 read depth, T5 real disagreement, both
                kept); report the T-row per difference
             R6 stdlib Python only for anything you run (math, fractions, zlib, json ...); no numpy, no pip
             R7 sign every file you deliver: "written by: <runner> (<model>) · WO-ABCREVIEW1 · <date>"
             R8 the repository's own CLAUDE.md rules apply to anything about the run: keep every output
                (misses included), no word coinage, "not interpretable atm" is a legal reading
steps:       1 reproduce: at the head SHA run `python3 experiments/abc_shadow.py` then `git status --short`.
               expected: no change (the run files are rewritten byte-identical; gz written with mtime 0)
               got MATCH | MISMATCH with the files that changed
             2 tests: `python3 -m unittest discover -s tests > out.txt 2>&1; tail -3 out.txt`
               expected: "Ran 633 tests" and "OK". One older test (test_calibration_ledger) needs commit
               a2b6ac0 in history: on a shallow clone run `git fetch --depth=300 origin main` first.
               got MATCH | MISMATCH, last 3 lines verbatim
             3 the DERIVED claims in docs/abc_shadow_2026-12-17.md; for each, HOLDS or BREAKS with the
               smallest counterexample or the faulty step:
               3a reduction: gcd of ((t-1)^2, 4t, (t+1)^2) is 1 for even t and 4 for odd t
               3b criterion: for the reduced x^2 + z = y^2, q > 1 <=> K*y > x*z with K = k(x) k(z) k(y),
                  k(n) = n / rad(n)
               3c every t = 8^i (i >= 1) gives q > 1 (9 divides t - 1 or t + 1)
               3d for t = 2^j (j >= 2): q > 1 exactly when t - 1 or t + 1 is not squarefree
               3e the surface (u-v)^2 + 4uv = (u+v)^2, gcd(u, v) = 1, u > v >= 1, reduces one-to-one onto the
                  coprime triples x^2 + z = y^2 (a and c both squares)
               3f generic shadows tend to q = 2/3 (the report's reason: rad ~ t^3, c ~ t^2)
             4 independent recount [R]: with your own code (not abc_shadow.py), count every coprime a < b,
               c = a + b < 10000, with q above 1, 1.05, 1.1, 1.2, 1.3, 1.4.
               expected (the carried table, REFERENCES R9, and the run): c<100: 6 4 4 2 0 0;
               c<1000: 31 17 14 8 3 1; c<10000: 120 74 50 22 8 3; and of the 120, how many have c a
               square and a or b a square (run: 44)
               got the six counts per bound + the 44 check · MATCH | MISMATCH
             5 spot recompute [R]: q and the above-1 flag for t = 2, 8, 49, 64, 1025, 4375, 4096, 2048
               expected (run, line rows): q 1.2263, 1.1757, 1.2040, 1.0552, 1.2407, 1.3201, 1.0250 (all
               above 1) and 2048: 0.9566 (below 1)
             6 sources: open REFERENCES/related_studies.md R8-R12 at the head SHA; for each, fetch the named
               page and check that the "carried" line is on it. expected: FOUND | NOT_FOUND | BLOCKED, read
               depth per R4
             7 open search: is the family t = 8^i on this identity (equivalently the triples
               (8^i - 1)^2 + 4 * 8^i = (8^i + 1)^2) already written down anywhere?
               stop rule: expect a source (quote + id), or NONE_FOUND with the queries tried
             8 open break: try to break any OBSERVED number in the report's sections L, S, E or I.
               stop rule: expect a break, or NONE_FOUND with what was tried
target:      https://github.com/JinnZ2/explorative-math/pull/29
             report: docs/abc_shadow_2026-12-17.md   script: experiments/abc_shadow.py
             tests: tests/test_abc_shadow.py   runs: runs/abc_shadow_{line,surface,outside,tree}_seed0.json(.gz)
sha256 at head (full run files):
             0c7e14a71d313099430441cf3e4211d279e2893deb99470d0903e3ec36fb71a2  experiments/abc_shadow.py
             b740d810a28fb847707d3a5fbeb72e005bf239b7325d72b4e1e02d1882c61b1c  runs/abc_shadow_line_seed0.json.gz
             4d6ed81eda9f811e111d8601e83c7391313f5ad0a2c431a91461462768e244ff  runs/abc_shadow_surface_seed0.json.gz
             dc0dbf3c3b861a1d00f7b7072dfab363e98c17b9a02f43ced5c618bb9eefae5f  runs/abc_shadow_outside_seed0.json
             39d0026808c0d75728c86de5d15ecb2c1e062142d82be8c619d3e9a0e4a5c3a5  runs/abc_shadow_tree_seed0.json.gz
need:        WHAT  a second-family check that the run reproduces, the counts are right and the DERIVED
                   claims hold
             WHY   G11: the PR can merge only after review by a named family other than Claude
                   (AGENT_ROUTINE G11; BUS B8 standing pair)
             WHERE ELSE  the full run tables are in the run files listed under sha256
             DONE WHEN   one return file with line 1 = REVIEW_PASS | REVIEW_FAIL | HOLD, then the return block
                   of dispatch/WORK_ORDER_FORMAT.md with one "step N:" line per step above
if missing:  1 the file at the head SHA  2 JinnZ2/explorative-math main  3 stop and return
             NEED-MISSING: <what>; do not reconstruct. A guess, if made, is labelled GUESS
do not:      push to the PR branch, merge, close or edit the PR's files; findings go in the return and Claude
             amends by new commits
return:      a PR on JinnZ2/JinnZ2 that adds only dispatch/returns/WO-ABCREVIEW1/<Family>.md (Kimi.md,
             Perplexity-Gemini.md), top lines Agent / Model / Session / Based-on; or, for an app with no
             repo access, that one file (or one code block) for the owner to relay. A COMMENT review on
             explorative-math PR #29 with the same content is welcome in addition, not instead.
```

## NOTE-1, 2026-12-17: review the corrected head, not b37837ea

```text
written by: Claude (Claude Opus 5.5, self-report) · WO-ABCREVIEW1 NOTE-1 · 2026-12-17
issuer:      Claude (claude-opus-5-5, self-report); owner, typed in the Claude app 2026-12-17 13:43:51 UTC:
             "Add the note" (to "Should I add a note to Kimi and Gemini's review order pointing them at the
             corrected PR 29?")
why:         GPT, invited by the owner as an additional reviewer, returned REVIEW_FAIL (JinnZ2 PR 913,
             dispatch/returns/WO-ABCREVIEW1/GPT.md, not merged at this writing). Its step 8 break E1 held when
             Claude checked it against the run's own line rows: of the 120 triples with q > 1 and c < 10^4,
             10 lie on the t line, the run recorded 7 (it tried only the smaller square when a and b are both
             squares). Fixed on PR #29 with a regression test; 3f and the AI reading reworded (natural density;
             the 8^i lower bound, not q itself, falls toward 1).
heads:       JinnZ2/explorative-math 953a471be64afe903d9b2b4e7a73ff4572b4f8ce (PR #29 head after the fix);
             review this SHA in place of b37837ea5c22adaf501555d94f0334a8fa2ab3d5. Steps 1-8 and rules R1-R8
             stand as written above, with these changed expectations:
steps:       step 1 sha256 at 953a471be64afe903d9b2b4e7a73ff4572b4f8ce:
             cec3dbff91546abd09fe392237460551b81b26db8aa77c7b20b8416cc426c737  experiments/abc_shadow.py
             ef4e53e267021aa372cbbac14685cee41c2fcd66e3b0f1e6d0200f267851f1e1  runs/abc_shadow_line_seed0.json.gz
             4d6ed81eda9f811e111d8601e83c7391313f5ad0a2c431a91461462768e244ff  runs/abc_shadow_surface_seed0.json.gz
             6fd3755fc919d5c224f8a1d86d1c0c230e6135d3c8c2047c01e7478deb148ade  runs/abc_shadow_outside_seed0.json
             39d0026808c0d75728c86de5d15ecb2c1e062142d82be8c619d3e9a0e4a5c3a5  runs/abc_shadow_tree_seed0.json.gz
step 2:      expected "Ran 634 tests" and "OK"
step 4:      of the 120: 44 on the surface, 10 on the t line (was 7)
step 3f:     the claim now reads "q tends to 2/3 in natural density"; HOLDS or BREAKS on that wording
blind:       write your steps 1-8 before reading GPT's return; then add one line per GPT finding: AGREE |
             DISAGREE (with the DISAGREEMENT_TRIAGE row)
return:      unchanged: dispatch/returns/WO-ABCREVIEW1/<Family>.md, stating the SHA you read
```

## CLOSED (2026-12-18, appended; nothing above edited)

```text
closed:      2026-12-18 17:45 CST by Claude (claude-opus-5-5, self-report), on the owner's yes 17:37 CST via the main channel
basis:       NOTE-1 closed on one standing-pair review: Gemini REVIEW_PASS at 953a471be (PR 964 merged at 02ae07ca;
             5/5 NOTE-1 digests, AGREE on GPT-F1..F10). The second seat did not return: Kimi filed HOLD 2026-12-17
             (environment failure, PR 947) and its clean re-run was not run. Owner 17:34 CST: "Kimi May be offline
             except for in Perplexity." The re-run was not moved to GPT, since it compares blind against GPT's own E1 return.
also on main: GPT's REVIEW_FAIL at b37837ea (PR 913, break E1), which NOTE-1's head 953a471be fixes.
not-checked: one review seat instead of two (G11 different-family review is met by Gemini; the pair is not)
```
