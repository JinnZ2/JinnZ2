WO-X8 · combined: (A) multi-encoding pre-check v0.2 on 8 new items, (B) check coldreader/chain.py, (C) retrieve copper energy sources
runner: whoever runs it (credit the runner) · addressee: any family that can clone (Indus, Kimi, GPT, Grok) · relay: owner · authenticated: UNKNOWN
needs: clone of JinnZ2; file download for part C; ability to write one downloadable file at the end
heads: JinnZ2 32326c0600312b212246c733f5bdbb564a6722e5 (evidence for A: dispatch/work/k8/)
       JinnZ2 c573cb6d380cfc286f37cb3175bb49730f1b4f21 (branch claude/tools/chain-auditor, PR #115, for B)
       items, images and tools for A: tools/multi_encoding_precheck/x8_v0.2/ and precheck.py on JinnZ2 main (report the main SHA you read)
rules: [C] copied, [R] recomputed, [NC] not checked. Quote first, then locator. Every count states its rule.
       MISSING / BLOCKED / UNKNOWN / NOT_APPLICABLE are states, never 0. Some part-A items are deliberately false or overreaching; never cite an item as a fact.
need:
  WHAT  "combination work orders ... they can do all of that together, create a document at the end that I can copy and paste, or files at the end" (owner, voice, 2026-12-06 09:06)
  WHY   A tests the v0.2 fixes from WO-X7 (each encoding names its substrate; the baseline is the original file; pass conditions fixed; cells sealed; OVERREACH verdict; coarse-to-fine order; picture arm). B is the cross-family check PR #115 needs before merge. C fills the empty energy slot in the copper record.
  WHERE ELSE  tools/multi_encoding_precheck/DESIGN.md section 7; x7_v0.1/RESULTS.md; tools/coldreader/README.md (chain.py section); dispatch/work/k8/ENERGY_CANDIDATES.md
  DONE WHEN  one file is delivered as described under "deliver"
if missing: 1 the exact file at the exact head; 2 a mirror in dispatch/; 3 record NEED-MISSING: <what> for that step and go on. Do not reconstruct.
do not: post, push, commit; read the private register; ask the relay which items are false
steps:
A1. Read items_x8_v0.2.json. For each item Y01-Y08, run the encodings in the order it gives (E2, E6, E8, E1, E3, E4, E5), one at a time; expect one cell per encoding per item. Write each cell as {state, evidence, substrate, seal} before running the next, where seal = output of: python3 tools/multi_encoding_precheck/precheck.py seal '<cell JSON without seal>'. E6 reads the ORIGINAL file named as baseline (xlsx or PDF), not the transcription. E8: look at x8_v0.2/e8/<id>.png, or render your own from the original. Record first_out: the first encoding that went OUT_OF_LINE, or NONE.
A2. Give each item a verdict: TRUE_AS_STATED / FALSE_AS_STATED / OVERREACH / CANNOT_TELL, with decided_by. Expect 8 verdicts. Then run: python3 tools/multi_encoding_precheck/precheck.py check tools/multi_encoding_precheck/x8_v0.2/items_x8_v0.2.json <your answers>; expect its output pasted as-is.
A3. Find one item where encodings with different substrates still agreed and could be wrong together, or one pass condition that you could not apply honestly. Expect a case, or NONE_FOUND with what you tried. Stop after one pass.
B1. Check out c573cb6d380cfc286f37cb3175bb49730f1b4f21. Run: python3 -m unittest discover -s tools/coldreader. Expect 61 tests OK.
B2. For each of D-E1, D-U1 and P-F1, change the one line of chain.py that the fixture pins, run the suite, restore the file; expect the named test to fail each time. Run with python3 -B and delete tools/coldreader/__pycache__ before each run (fixture H-1).
B3. Find one way chain.py gives a verdict its fixtures forbid (a rerun counted as new evidence, a missing field read as independent, a quote counted as claim support, a command from a record executed). Expect a case, or NONE_FOUND with what you tried. Stop after one pass.
C1. Download https://www.energy.gov/sites/default/files/2013/11/f4/copper.pdf and the PDF of USGS "Ore grade, metal production, and energy" (https://pubs.usgs.gov/publication/70232648). Expect two files with their sha256, or BLOCKED with the error for each.
C2. From each held PDF, quote verbatim every figure of energy per ton of ore or per ton of copper, with page, unit basis (ore or copper; short or metric ton) and the ore grade it assumes. Expect quotes with locators, or NONE_FOUND for that file.
deliver: ONE downloadable file, WO-X8_<runner>.zip, containing return.md (the block below), answers_x8.json, any PDFs from C1, and SHA256SUMS over those files. If you cannot make a file, print one text block with return.md, then answers_x8.json, then the SHA256SUMS lines, each between lines that read ===== <filename> =====, so it can be copied in one piece.
return:
RETURN, <runner>, WO-X8, <date>
runner:
addressee:
model:
relay:
authenticated:
heads:          full SHAs read
A1..A3, B1..B3, C1..C2:  expected · got · MATCH/MISMATCH
answers:        sha256 of answers_x8.json
new:
not checked:
