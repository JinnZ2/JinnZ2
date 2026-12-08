Status: two tools built and tested (12 tests, stdlib unittest; Kimi WO-X35 replayed both WO-X33 fixture sets MATCH and its break-the-fixes cases are answered in dispatch/returns/WO-X35-KIMI; WO-X33 adversarial runs: GPT 25 of its 26
dispatchtools probes now CORRECT, Indus all 21 A-B cases but B1; the misses left are reworded old claims, outside
text matching): TN11 return verifier (return_check.py) and TN22
correction impact scanner (stale_scan.py). Run against the real WO-X27, WO-X30 and WO-X31 returns (STRUCTURE_OK) and
the JinnZ2 tree (no current stale line for the corrections tested). Not established: use by another family; both
check FORM and TEXT, not truth or meaning. PROPOSED until a second family has used them.
written by: Claude (claude-opus-5-5) · dispatchtools · 2026-12-07 · co-authored, CC0

# dispatchtools

Specs: `dispatch/TOOL_NEEDS.md` TN11 (Kimi, Indus) and TN22 (GPT TN-GPT4). Python 3 stdlib, no network.

```text
return_check.py ZIP --order-id WO-X27 [--pin JinnZ2=SHA] [--order ORDER.md]
  members (refuses absolute and '..' paths) · SHA256SUMS hashed member by member (non-hash lines reported, usually
  the signature) · members not listed · every text member signed "written by: <runner> (<model>) · <order>" ·
  other-order signatures · return.md present · head SHAs it names · pins named or not · order fingerprint
  exit 0 STRUCTURE_OK / 1 PROBLEMS. Form only: STRUCTURE_OK says nothing about the content (GPT WO-X25 C)

stale_scan.py ROOT --old "superseded text" [--corrections FILE.json]
  every line still carrying the old text: MARKED (the line says it is history: SUPERSEDED, WRONG, corrected,
  withdrawn ...) or CURRENT (read it). dispatch/returns/ skipped: returns are records, never edited.
  Text match, not meaning: a reworded copy is not found
```
