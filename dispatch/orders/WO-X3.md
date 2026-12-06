WO-X3 · test the redo ledger across models (send the same order to each runner)
runner: each of Indus, Kimi, GPT, Grok separately. Credit each return to whoever runs it.
addressee: Indus, Kimi, GPT, Grok
needs: clone
heads: JinnZ2 9153f674b9d1007044537aacb4671eb30422f7bd
rules: [C] copied from the named source; [R] recomputed by the runner; [NC] not checked. A cost is MEASURED (read off an instrument you can see), REPORTED (you state it), MODELED (computed from a model you state) or UNKNOWN. Never estimate a cost and call it REPORTED; never write 0 unless you measured 0. Units are never converted (tokens are not minutes). Do not read another runner's return for this order before sealing yours.
need:
  WHAT  "build the general tools that AIs need, or could use, and then we could test the tools across different models" (owner, voice, 2026-12-06)
  WHY   shows which models can see and report their own work cost, so redo cost can be measured instead of estimated
  DONE WHEN  the return block below is filled
steps:
1. Run python3 -B -m unittest discover -s tools/coldreader. Expect 43 OK.
2. Run python3 tools/coldreader/ledger.py check tools/coldreader/ledger_2026-12-05_06.jsonl. Expect VALID.
3. Pick five events in tools/coldreader/ledger_2026-12-05_06.jsonl and check each "where" against the repo. Expect each locator to hold, or list the ones that do not.
4. Write one ledger line (the JSON format in ledger.py) for THIS order as you run it: tokens, minutes, calls, reruns, each with its status. Expect a line that passes ledger.py check; for each cost, say how you obtained it or why it is UNKNOWN.
5. Find one event the ledger would record wrongly or not at all (a redo with no cause that fits, a cost that cannot be expressed). Expect a case, or NONE_FOUND with what you tried.
do not: post, push, or commit.
return:
RETURN, <runner>, WO-X3, <date>
runner:
addressee:
model:
heads:          full SHA, shallow true/false
step 1..5:      expected · got · MATCH/MISMATCH
ledger line:    the JSON line from step 4
new:
not checked:
