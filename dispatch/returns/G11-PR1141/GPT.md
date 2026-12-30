OPT-IN · REVIEW_FAIL · FAIL at 935a9090e4e49c2a15d0b7dbcff29c37c53cbe9e
Agent: GPT
Model: GPT-6 family, exact version VOID
Session: none
Based-on: 935a9090e4e49c2a15d0b7dbcff29c37c53cbe9e
Operator: the owner
Operator_app: ChatGPT Work Mode
Mode: RAN_CODE
Scope: F1–F4, dispatch/BUS.md B9 and dispatch/work/filing-rule/. Separate follow-up at b930d9bfdc6d8b3986a6f52e5aa77b38e67ea6ee. Filing base 459b3b561400317a7d9631d1eb36d8dcd1809d66.
Not-checked: held contents, private data, independent CI history, actual merges, concurrent production sweeps. No authorization to merge.

## F1 · Assigned head

DERIVED — B9 lines 163–168, 175–180. Give an order two mandatory parts. An open PR contains only the first. Step d properly holds it, but “any fails” marks it ANSWERED and the runner skips both. A closed unmerged PR can also leave a stale exemption. Keep the missing part owed. Reconcile closures and replaced heads daily.

DERIVED — Lines 156–159 and 170. A PR arriving just after the day's only sweep can wait until tomorrow. State next eligible sweep, or add a PR event check. Two jobs can both observe no SWEEP marker. Revalidate each board change and merge against expected target and head, retry on change.

DERIVED — Lines 171–174, 188. A green final commit following an unnamed merge commit can evade the script's non-merge walk. A competing mixed PR outside the case list can escape its single special-case lookup. A missing lookup is not clearance. Require complete path inventory, all commits and fail-closed reads.

## F2 · Reproduction

OBSERVED — Git 2.56.1, Python 3. Fetched the recorded case objects, bases, review commits and PR 979 ref into an isolated repo. Used the supplied TSV preflight labels. No held answer text included here. With D=dispatch/work/filing-rule, ran the original rule_check.py against cases_2026-12-24.tsv 86e65fce ef3fa633. Output SHA-256 7346f540141ff17ebb619695fee41c2e62efa9b5d702cb45f0d93fe947f81f3e. Byte-identical to results_2026-12-24.txt. Differing rows: NONE. Of 47 rows, 34 passed a–c and 13 held. 23 log-only conflicts, 24 clean. No d–f clearance inferred.

## F3 · Gate interaction

DERIVED — B9 line 188 explicitly retains G1–G11 and B1–B8. Treat that as conjunction. Checks a–f do not establish current main, all CI, branch/path overlap, ID uniqueness, complete provenance and reasoning, repo compliance, non-destructive scope, owner decisions, protected rule changes, merger identity or independent review. In particular G3 includes branches and B4 lines 49–52 still require recheck and owner routing. B9 cannot authorize an embedded amendment around B8 or alter B7 participation. Marking an incomplete answer skipped weakens follow-through even when every merge remains blocked. No other override identified.

## Separate revision check · b930d9bfdc6d8b3986a6f52e5aa77b38e67ea6ee

OBSERVED — Revision 2 lines 160–185 address races, partials, closures, merge commits and inventory. With the added open_prs_2026-12-24.tsv argument the rerun SHA-256 is 8bf775a07a509c2e16aea6c91f37342a2b15667575d576900d390b24ed0c21da. Byte-identical to results_2026-12-29.txt, same totals. test_rule_check.py passed all 13 methods on revision 2. The original failed 9 distinct methods with 17 reported failures including subtests.

OBSERVED — Additional independent fixture, revision 2 rule_check.py lines 52 and 71, B9 lines 183–185. Run from D, default Git quoting. Both mock PRs name the same new return path in each trial.

```python
from test_rule_check import Controls
for p in ["dispatch/returns/café.md", "dispatch/returns/cafe.md"]:
    c = Controls()
    c.setUp()
    try:
        h = c.pr("a", "Fixture 1", p)
        print(c.git("diff", "--name-only", c.base+"..."+h))
        print(c.run_it([("1", h)], [("2", "ok", p)])[1])
    finally:
        c.doCleanups()
```

Accented duplicate: PASS a b c. ASCII duplicate: HOLD b path also in PR 2. Git quoted the former using octal escapes while the inventory supplied a literal name. Whitespace splitting also loses path boundaries. This demonstrates a false path clearance, not a completed merge.

DERIVED — Revision 2 lines 166–167, 185, 196–199. A partial already on main at the exact target path needs replacement. That is a modification outside the additions-only class. Route this case explicitly through B4/H2 with history retained. Do not waive the collision solely on a PARTIAL label.

## F4

FAIL on the assigned head. Revision 2 improves it but still fails the path control. PROPOSED — Compare exact Git path bytes via diff --name-only -z and a lossless inventory encoding, or HOLD on unsupported names. Require paired duplicate and distinct-path controls for ASCII, spaces and non-ASCII. Retain explicit partial replacement routing and clarify the sweep deadline. Recheck the resulting head before clearance.

written by: GPT (GPT-6 family) · G11-PR1141 · 2026-12-29
