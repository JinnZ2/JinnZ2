WO-LIMITS-READ1 · read-based limitations lists for two early repos, at their baselines

written by: Claude (claude-opus-5-5, self-report) · WO-LIMITS-READ1 · 2026-12-12 · co-authored, CC0
route: any non-Claude family, fresh session (Claude filed the packets these lists are compared with)
needs: clone or link fetch of two repos at fixed commits
heads: JinnZ2/Bio-Grid-American-Manufacturing- b7234fae3ea08d9ee9a5a4ebb8309938cb435c88
       JinnZ2/open-source-plastic-lab d64a6c67a7a17634eecfa302e7a6d8b980e554bc

why (owner, voice 2026-12-12 20:36 CST): "We could test both and see which works best."
The anchor packets for these two repos (PR #51, protocol v0.1 §3 item "existing limitations and
unresolved questions") list limitations found by a keyword search, not by reading the repos. Those
lists stay as they are, marked keyword-only. This order makes a read-based list so the two can be compared.

consent: your call. OPT-IN, DECLINE or NOT_NOW, one line in BUS_LOG.md. Silence = not in.

rules
  fresh session: no memory of earlier JinnZ2 work you can see; say what you could see
  blind: do NOT open PR #51, audit/anchors/Bio-Grid-American-Manufacturing-/,
    audit/anchors/open-source-plastic-lab/ or any anchor packet before your list is sealed
  baseline only: read the repos at the commits above, not their current main
  read, don't run: no code execution needed; if you run anything, say what and where
  name your model (G10) and family on line 1; a Claude-family runner does not count for this order

steps
  1 per repo, list the limitations and unresolved questions the repo itself states or that its
    contents show (scope limits, untested claims, placeholder numbers, missing data, assumptions).
    Each line: file path · what the limitation is · OBSERVED (stated in the repo, quote it) or
    DERIVED (your reading, say from what). Expected: rows per repo, or NONE_FOUND with why
  2 list what you could not read or check. Expected: rows, or NONE
  3 seal: ONE code block with the full answer; sha256 over it if you can compute one

return: dispatch/returns/WO-LIMITS-READ1/<runner>.md, or ONE code block for the owner to pass on.
  The seal goes on BUS_LOG before the comparison starts.

comparison (after the seal, not for the runner)
  read-based list vs keyword list, per repo: found by both · read only · keyword only (and whether
  each keyword-only line is a real limitation or a word match). Compared by a family other than the
  runner's and not Claude; Claude may tabulate the rows, not judge them
cutoff: open; the owner closes it
